/* jna_divnu.h — Fase 1, peca 2: divisao por 2^w - 1 sem divisor generico.
 *
 * Mecanismo (forma fechada verificada no cruzamento nov/dez 2026):
 * com B = 2^w, d = B - 1, S = soma de floor(n / B^k) para k >= 1 e
 * D = soma dos digitos de n na base B:
 *     n = d*S + D,  q = S + floor(D / d),  r = D mod d.
 * Prior art: casting-out-nines / reducao de Mersenne. O do projeto e a
 * parametrizacao divNu e a medicao no alvo.
 *
 * Fronteira declarada: entrada uint16_t (0..65535), divisor fixo da forma
 * 2^w - 1. Para divisor variavel ou outra forma, usar a divisao comum.
 * Sem float, sem malloc. C99. */
#ifndef JNA_DIVNU_H
#define JNA_DIVNU_H

#include <stdint.h>

/* n / 255: B=256, digitos sao os bytes. S = n>>8, D = (n&255) + (n>>8).
 * D maximo = 255+255 = 510; floor(D/255) e 0, 1 ou 2. */
static inline uint16_t div255_u16(uint16_t n) {
    uint16_t s = (uint16_t)(n >> 8);
    uint16_t d = (uint16_t)((n & 0xFFu) + s);
    return (uint16_t)(s + (d >= 510 ? 2 : (d >= 255 ? 1 : 0)));
}

/* n / 127: B=128, digitos de 7 bits: n = d0 + 128*d1 + 16384*d2.
 * S = (n>>7) + (n>>14); D = d0 + d1 + d2 (max 127+127+3 = 257). */
static inline uint16_t div127_u16(uint16_t n) {
    uint16_t s = (uint16_t)((n >> 7) + (n >> 14));
    uint16_t d = (uint16_t)((n & 0x7Fu) + ((n >> 7) & 0x7Fu) + (n >> 14));
    return (uint16_t)(s + (d >= 254 ? 2 : (d >= 127 ? 1 : 0)));
}

/* n / 1023: B=1024, digitos de 10 bits: n = d0 + 1024*d1.
 * S = n>>10; D = d0 + d1 (max 1023+63 = 1086). */
static inline uint16_t div1023_u16(uint16_t n) {
    uint16_t s = (uint16_t)(n >> 10);
    uint16_t d = (uint16_t)((n & 0x3FFu) + s);
    return (uint16_t)(s + (d >= 1023 ? 1 : 0));
}

#endif /* JNA_DIVNU_H */
