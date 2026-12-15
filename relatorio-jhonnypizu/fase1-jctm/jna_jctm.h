/* jna_jctm.h — Fase 1, peca 4: JCTM [5|1|4] + CRC-8/MAXIM + COBS.
 *
 * Leitura de telemetria em 10 bits: sensor 0..31 (5 bits),
 * status 0..1 (1 bit), valor 0..15 (4 bits) — formato do projeto
 * [jctm/README.md:9]. Frame: [2 bytes empacotados][CRC-8/MAXIM],
 * codificado em COBS com delimitador 0x00 do chamador.
 *
 * Atencao a fronteira: o CRC aqui e o MAXIM (polinomio 0x31 refletido,
 * inicial 0x00), como no JCTM original — diferente do CRC-8/SMBUS
 * (0x07) da peca 3. Misturar os dois lados reprova no CRC, como deve ser.
 *
 * Campo fora da faixa retorna -1 (rejeicao declarada), nunca mascara
 * em silencio. Sem malloc. C99. Reusa COBS da peca 3. */
#ifndef JNA_JCTM_H
#define JNA_JCTM_H

#include <stdint.h>
#include <stddef.h>
#include "../fase1-telemetria/jna_telemetria.h" /* cobs_encode/decode */

typedef struct {
    uint8_t sensor; /* 0..31 */
    uint8_t status; /* 0..1  */
    uint8_t valor;  /* 0..15 */
} jctm_leitura_t;

static inline uint8_t crc8_maxim(const uint8_t *dados, size_t n) {
    uint8_t crc = 0;
    for (size_t i = 0; i < n; i++) {
        crc = (uint8_t)(crc ^ dados[i]);
        for (uint8_t b = 0; b < 8; b++)
            crc = (crc & 0x01u) ? (uint8_t)((crc >> 1) ^ 0x8Cu)
                                : (uint8_t)(crc >> 1);
    }
    return crc;
}

/* Empacota [5|1|4] em 2 bytes: [sensor(5)|status(1)|valor alto(2)]
 * [valor baixo(2)|000000]. Retorna 0 ok, -1 fora da faixa. */
static inline int jctm_pack(jctm_leitura_t l, uint8_t out[2]) {
    if (l.sensor > 31 || l.status > 1 || l.valor > 15) return -1;
    uint16_t bits = (uint16_t)((l.sensor << 5) | (l.status << 4) | l.valor);
    out[0] = (uint8_t)(bits >> 2);
    out[1] = (uint8_t)(bits << 6);
    return 0;
}

static inline jctm_leitura_t jctm_unpack(const uint8_t in[2]) {
    uint16_t bits = (uint16_t)(((uint16_t)in[0] << 2) | (in[1] >> 6));
    jctm_leitura_t l;
    l.sensor = (uint8_t)(bits >> 5);
    l.status = (uint8_t)((bits >> 4) & 1u);
    l.valor  = (uint8_t)(bits & 0xFu);
    return l;
}

/* Frame completo: COBS([pack 2B][crc 1B]). out precisa de 5 bytes.
 * Retorna bytes do frame (sem delimitador) ou -1. */
static inline int jctm_frame_encode(jctm_leitura_t l, uint8_t out[5]) {
    uint8_t payload[3];
    if (jctm_pack(l, payload) != 0) return -1;
    payload[2] = crc8_maxim(payload, 2);
    return (int)cobs_encode(payload, 3, out);
}

/* Decodifica e confere CRC. Retorna 0 ok, -1 frame/CRC invalido. */
static inline int jctm_frame_decode(const uint8_t *frame, size_t n,
                                    jctm_leitura_t *l) {
    uint8_t payload[3];
    int dn = cobs_decode(frame, n, payload);
    if (dn != 3) return -1;
    if (crc8_maxim(payload, 2) != payload[2]) return -1;
    *l = jctm_unpack(payload);
    return 0;
}

#endif /* JNA_JCTM_H */
