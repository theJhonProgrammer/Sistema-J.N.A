/* jna_q412.h — M-Q412: estado de filtro em Q4.12 (2026-12-15).
 * Motivacao medida (relatorio 26): filtro com estado Q8.8 para a
 * 15,62 mV do alvo; estado Q4.12 termina a 0,98 mV. Faltava o custo
 * em flash/ciclos no ATmega328P, medido nesta pasta.
 *   valor_real = bruto / 4096; faixa -8,0..+7,99976; resolucao
 *   1/4096 = 0,244 mV. Cobre tensao de ADC 0..5 V com folga de faixa
 *   pequena: sinal acima de 7,99976 V satura (declarado, nao wrap).
 * Sem float, sem malloc, sem libm. C99. Intermediario int32_t. */
#ifndef JNA_Q412_H
#define JNA_Q412_H
#include <stdint.h>
typedef int16_t q412_t; /* Q4.12 */
#define Q412_ONE ((q412_t)4096)
#define Q412_MAX ((q412_t)32767)
#define Q412_MIN ((q412_t)(-32767 - 1))
static inline q412_t q412_add_sat(q412_t a, q412_t b) {
    int32_t r = (int32_t)a + (int32_t)b;
    if (r > Q412_MAX) return Q412_MAX;
    if (r < Q412_MIN) return Q412_MIN;
    return (q412_t)r;
}
static inline q412_t q412_sub_sat(q412_t a, q412_t b) {
    int32_t r = (int32_t)a - (int32_t)b;
    if (r > Q412_MAX) return Q412_MAX;
    if (r < Q412_MIN) return Q412_MIN;
    return (q412_t)r;
}
static inline q412_t q412_mul_sat(q412_t a, q412_t b) {
    int32_t p = (int32_t)a * (int32_t)b; /* Q8.24 em 32 bits */
    int32_t r = (p >= 0) ? ((p + 2048) >> 12) : -(((-p) + 2048) >> 12);
    if (r > Q412_MAX) return Q412_MAX;
    if (r < Q412_MIN) return Q412_MIN;
    return (q412_t)r;
}
/* ADC 10 bits, referencia 5,0 V -> tensao Q4.12: (adc*5*4096 + 511)/1023. */
static inline q412_t q412_from_adc10_5v(int16_t adc) {
    int32_t a = adc;
    if (a < 0) a = 0;
    if (a > 1023) a = 1023;
    return (q412_t)((((a * 5) << 12) + 511) / 1023); /* parenteses: cast DEPOIS da divisao */
}
#endif
