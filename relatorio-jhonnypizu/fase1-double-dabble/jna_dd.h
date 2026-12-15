/* jna_dd.h — Fase 1, peca 5: double dabble em software (binario -> decimal).
 *
 * Algoritmo classico (prior art): desloca o binario bit a bit para
 * dentro dos digitos BCD; antes de cada deslocamento, digito >= 5
 * recebe +3. No ledger nov/dez, a versao sequencial em hardware mediu
 * 94 LUTs/80 FF/32 ciclos em W=32. Aqui e a versao em software para
 * display decimal sem sprintf.
 *
 * Fronteira: somente sem sinal. u16 -> 5 digitos, u32 -> 10 digitos,
 * sempre com zeros a esquerda (largura fixa, boa para display);
 * quem quer sem zeros pula os '0' iniciais. Sem malloc. C99. */
#ifndef JNA_DD_H
#define JNA_DD_H

#include <stdint.h>

/* Escreve 5 caracteres '0'..'9' + '\0' em out[6]. */
static inline void dd_u16_texto(uint16_t n, char out[6]) {
    uint8_t bcd[5] = {0, 0, 0, 0, 0};
    for (int i = 0; i < 16; i++) {
        for (int d = 0; d < 5; d++)
            if (bcd[d] >= 5) bcd[d] = (uint8_t)(bcd[d] + 3);
        uint8_t carry = (uint8_t)(n >> 15);
        n = (uint16_t)(n << 1);
        for (int d = 0; d < 5; d++) {
            uint8_t novo_carry = (uint8_t)(bcd[d] >> 3);
            bcd[d] = (uint8_t)(((bcd[d] << 1) & 0xFu) | carry);
            carry = novo_carry;
        }
    }
    for (int d = 0; d < 5; d++) out[d] = (char)('0' + bcd[4 - d]);
    out[5] = '\0';
}

/* Escreve 10 caracteres '0'..'9' + '\0' em out[11]. */
static inline void dd_u32_texto(uint32_t n, char out[11]) {
    uint8_t bcd[10] = {0};
    for (int i = 0; i < 32; i++) {
        for (int d = 0; d < 10; d++)
            if (bcd[d] >= 5) bcd[d] = (uint8_t)(bcd[d] + 3);
        uint8_t carry = (uint8_t)(n >> 31);
        n = n << 1;
        for (int d = 0; d < 10; d++) {
            uint8_t novo_carry = (uint8_t)(bcd[d] >> 3);
            bcd[d] = (uint8_t)(((bcd[d] << 1) & 0xFu) | carry);
            carry = novo_carry;
        }
    }
    for (int d = 0; d < 10; d++) out[d] = (char)('0' + bcd[9 - d]);
    out[10] = '\0';
}

#endif /* JNA_DD_H */
