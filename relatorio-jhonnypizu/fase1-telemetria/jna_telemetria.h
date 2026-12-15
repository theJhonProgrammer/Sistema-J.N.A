/* jna_telemetria.h — Fase 1, peca 3: Pack6 + CRC-8 + COBS.
 *
 * Pack6: ASCII 32..95 em 6 bits/caractere (corte k=6 do projeto).
 * CRC-8: polinomio 0x07, inicial 0x00 (CRC-8/SMBUS), integridade.
 * COBS: frame sem byte zero, delimitador 0x00 = hard reset do receptor.
 * Prior art declarado: COBS (Cheshire & Baker), CRC, empacotamento 6 bits.
 * O do projeto e a composicao e a fronteira declarada.
 *
 * Fronteira: texto fora de ASCII 32..95 e rejeitado (retorna -1), nunca
 * truncado em silencio. Buffers sao do chamador; sem malloc. C99. */
#ifndef JNA_TELEMETRIA_H
#define JNA_TELEMETRIA_H

#include <stdint.h>
#include <stddef.h>

/* Empacota n caracteres (32..95) em ceil(n*6/8) bytes.
 * Retorna bytes escritos, ou -1 se algum caractere estiver fora da faixa. */
static inline int pack6_encode(const char *texto, uint8_t n, uint8_t *out) {
    uint32_t acc = 0;
    uint8_t nb = 0;
    int escritos = 0;
    for (uint8_t i = 0; i < n; i++) {
        uint8_t c = (uint8_t)texto[i];
        if (c < 32 || c > 95) return -1;
        acc = (acc << 6) | (uint32_t)(c - 32);
        nb = (uint8_t)(nb + 6);
        while (nb >= 8) {
            nb = (uint8_t)(nb - 8);
            out[escritos++] = (uint8_t)(acc >> nb);
        }
        acc &= (nb == 0) ? 0u : ((1u << nb) - 1u);
    }
    if (nb > 0) out[escritos++] = (uint8_t)(acc << (8 - nb));
    return escritos;
}

/* Desempacota n caracteres de bytes empacotados. Retorna n. */
static inline int pack6_decode(const uint8_t *in, uint8_t n, char *out) {
    uint32_t acc = 0;
    uint8_t nb = 0;
    int lidos = 0;
    for (uint8_t i = 0; i < n; i++) {
        while (nb < 6) {
            acc = (acc << 8) | in[lidos++];
            nb = (uint8_t)(nb + 8);
        }
        nb = (uint8_t)(nb - 6);
        out[i] = (char)(((acc >> nb) & 0x3Fu) + 32);
        acc &= (nb == 0) ? 0u : ((1u << nb) - 1u);
    }
    return n;
}

static inline uint8_t crc8(const uint8_t *dados, size_t n) {
    uint8_t crc = 0;
    for (size_t i = 0; i < n; i++) {
        crc = (uint8_t)(crc ^ dados[i]);
        for (uint8_t b = 0; b < 8; b++)
            crc = (crc & 0x80u) ? (uint8_t)((crc << 1) ^ 0x07u)
                                : (uint8_t)(crc << 1);
    }
    return crc;
}

/* COBS: codifica n bytes (podem conter zero) sem gerar zero.
 * out precisa de n + n/254 + 2 bytes. Retorna bytes escritos
 * (sem o delimitador 0x00, que o chamador envia depois). */
static inline size_t cobs_encode(const uint8_t *in, size_t n, uint8_t *out) {
    size_t leitura = 0, escrita = 1, codigo_pos = 0;
    uint8_t codigo = 1;
    while (leitura < n) {
        if (in[leitura] == 0) {
            out[codigo_pos] = codigo;
            codigo_pos = escrita++;
            codigo = 1;
            leitura++;
        } else {
            out[escrita++] = in[leitura++];
            if (++codigo == 0xFF) {
                out[codigo_pos] = codigo;
                codigo_pos = escrita++;
                codigo = 1;
            }
        }
    }
    out[codigo_pos] = codigo;
    return escrita;
}

/* Decodifica frame COBS (sem delimitador). Retorna bytes escritos,
 * ou -1 se o frame estiver truncado/invalido. */
static inline int cobs_decode(const uint8_t *in, size_t n, uint8_t *out) {
    size_t leitura = 0;
    int escrita = 0;
    while (leitura < n) {
        uint8_t codigo = in[leitura++];
        if (codigo == 0 || leitura + (size_t)(codigo - 1) > n) return -1;
        for (uint8_t i = 1; i < codigo; i++) out[escrita++] = in[leitura++];
        if (codigo < 0xFF && leitura < n) out[escrita++] = 0;
    }
    return escrita;
}

#endif /* JNA_TELEMETRIA_H */
