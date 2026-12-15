/* jna_qm.h — Fase 1 da arquitetura hibrida Uno + J.N.A
 * Ponto fixo Qm sem float, para MCU sem FPU (ATmega328P / Arduino Uno).
 *
 * Formato principal: Q16.16 em int32_t.
 *   valor_real = bruto / 65536
 *   faixa: -32768.0 ate +32767.99998...
 *   resolucao: 1/65536 = 0.0000152587890625 (exata, potencia de 2)
 *
 * Fronteira declarada:
 *   - soma/subtracao saturam (clamp) em vez de dar a volta (wrap);
 *   - multiplicacao usa int64_t intermediario e satura;
 *   - divisao por zero satura pelo sinal do numerador (0/0 = 0);
 *   - conversao de ADC assume referencia de 5.0 V e 10 bits (0..1023),
 *     como no Uno; outra referencia exige outra constante.
 *
 * Sem float, sem malloc, sem biblioteca matematica. C99.
 */
#ifndef JNA_QM_H
#define JNA_QM_H

#include <stdint.h>

typedef int32_t q16_t; /* Q16.16 */

#define Q16_ONE   ((q16_t)65536)
#define Q16_MAX   ((q16_t)2147483647)
#define Q16_MIN   ((q16_t)(-2147483647 - 1))

static inline q16_t q16_from_int(int16_t x) {
    return (q16_t)((int32_t)x << 16);
}

/* Arredonda para o inteiro mais proximo (metade para longe de zero). */
static inline int32_t q16_to_int_round(q16_t x) {
    if (x >= 0) return (int32_t)(((int64_t)x + 32768) >> 16);
    return -(int32_t)(((-(int64_t)x) + 32768) >> 16);
}

static inline q16_t q16_add_sat(q16_t a, q16_t b) {
    int64_t r = (int64_t)a + (int64_t)b;
    if (r > Q16_MAX) return Q16_MAX;
    if (r < Q16_MIN) return Q16_MIN;
    return (q16_t)r;
}

static inline q16_t q16_sub_sat(q16_t a, q16_t b) {
    int64_t r = (int64_t)a - (int64_t)b;
    if (r > Q16_MAX) return Q16_MAX;
    if (r < Q16_MIN) return Q16_MIN;
    return (q16_t)r;
}

/* (a * b) >> 16 com arredondamento para o mais proximo. */
static inline q16_t q16_mul_sat(q16_t a, q16_t b) {
    int64_t p = (int64_t)a * (int64_t)b; /* Q32.32 */
    int64_t r;
    if (p >= 0) r = (p + 32768) >> 16;
    else        r = -(((-p) + 32768) >> 16);
    if (r > Q16_MAX) return Q16_MAX;
    if (r < Q16_MIN) return Q16_MIN;
    return (q16_t)r;
}

/* (a << 16) / b com arredondamento para o mais proximo. */
static inline q16_t q16_div_sat(q16_t a, q16_t b) {
    int64_t num, den, r;
    if (b == 0) {
        if (a > 0) return Q16_MAX;
        if (a < 0) return Q16_MIN;
        return 0;
    }
    num = (int64_t)a << 16;
    den = (int64_t)b;
    if ((num >= 0) == (den >= 0)) r = (num + den / 2) / den;
    else                          r = (num - den / 2) / den;
    if (r > Q16_MAX) return Q16_MAX;
    if (r < Q16_MIN) return Q16_MIN;
    return (q16_t)r;
}

/* ADC 10 bits (0..1023), referencia 5.0 V -> tensao em Q16.16.
 * tensao = adc * 5 / 1023. Sem float: (adc * 5 * 65536 + 511) / 1023.
 * adc fora de 0..1023 e limitado (clamp) na fronteira. */
static inline q16_t q16_from_adc10_5v(int16_t adc) {
    int32_t a = adc;
    if (a < 0) a = 0;
    if (a > 1023) a = 1023;
    return (q16_t)(((a * 5) << 16) + 511) / 1023;
}

#endif /* JNA_QM_H */
