/* test_qm.c — bancada da Fase 1 (host). A biblioteca nao usa float;
 * o teste usa double so como referencia independente. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "jna_qm.h"

static int falhas = 0;
#define CHECK(cond, ...) do { if (!(cond)) { \
    printf("FALHA %s:%d: ", __FILE__, __LINE__); printf(__VA_ARGS__); \
    printf("\n"); falhas++; } } while (0)

static double q2d(q16_t x) { return (double)x / 65536.0; }

int main(void) {
    /* Bordas declaradas */
    CHECK(q16_add_sat(Q16_MAX, Q16_ONE) == Q16_MAX, "add satura em cima");
    CHECK(q16_sub_sat(Q16_MIN, Q16_ONE) == Q16_MIN, "sub satura embaixo");
    CHECK(q16_mul_sat(q16_from_int(200), q16_from_int(200)) == Q16_MAX,
          "mul 200*200 satura");
    CHECK(q16_div_sat(Q16_ONE, 0) == Q16_MAX, "div por zero +");
    CHECK(q16_div_sat(-Q16_ONE, 0) == Q16_MIN, "div por zero -");
    CHECK(q16_div_sat(0, 0) == 0, "0/0 = 0");
    CHECK(q16_to_int_round(q16_from_int(-3)) == -3, "round -3");
    CHECK(q16_to_int_round(Q16_MIN) == -32768, "round Q16_MIN");

    /* ADC: exaustivo 0..1023 contra a razao exata adc*5/1023 */
    double max_erro_adc = 0.0;
    for (int adc = 0; adc <= 1023; adc++) {
        double exato = adc * 5.0 / 1023.0;
        double erro = fabs(q2d(q16_from_adc10_5v((int16_t)adc)) - exato);
        if (erro > max_erro_adc) max_erro_adc = erro;
    }
    printf("ADC 0..1023 exaustivo: erro maximo = %.3g V (%.3f LSB Q16.16)\n",
           max_erro_adc, max_erro_adc * 65536.0);
    CHECK(max_erro_adc <= 0.5 / 65536.0 + 1e-12, "ADC dentro de meio LSB");
    CHECK(q16_from_adc10_5v(-5) == 0, "ADC clamp embaixo");
    CHECK(q16_from_adc10_5v(2000) == q16_from_adc10_5v(1023),
          "ADC clamp em cima");

    /* Amostra deterministica (LCG, seed fixa) de add/mul/div */
    uint32_t s = 20261215u;
    double max_mul = 0.0, max_div = 0.0;
    long n_mul = 0, n_div = 0;
    for (long i = 0; i < 200000; i++) {
        s = s * 1664525u + 1013904223u;
        q16_t a = (q16_t)(s >> 8) - (1 << 23);       /* aprox. -128..128 */
        s = s * 1664525u + 1013904223u;
        q16_t b = (q16_t)(s >> 8) - (1 << 23);
        double da = q2d(a), db = q2d(b);

        q16_t soma = q16_add_sat(a, b);
        CHECK(fabs(q2d(soma) - (da + db)) < 1e-9, "add exato na faixa");

        if (fabs(da * db) < 30000.0) {
            double e = fabs(q2d(q16_mul_sat(a, b)) - da * db);
            if (e > max_mul) max_mul = e;
            n_mul++;
        }
        if (fabs(db) > 0.01 && fabs(da / db) < 30000.0) {
            double e = fabs(q2d(q16_div_sat(a, b)) - da / db);
            if (e > max_div) max_div = e;
            n_div++;
        }
    }
    printf("mul: %ld casos, erro maximo = %.3f LSB\n",
           n_mul, max_mul * 65536.0);
    printf("div: %ld casos, erro maximo = %.3f LSB\n",
           n_div, max_div * 65536.0);
    CHECK(max_mul <= 0.51 / 65536.0, "mul dentro de meio LSB");
    CHECK(max_div <= 1.01 / 65536.0, "div dentro de um LSB");

    printf(falhas == 0 ? "TODOS OS TESTES PASSARAM\n" : "%d FALHAS\n",
           falhas);
    return falhas != 0;
}
