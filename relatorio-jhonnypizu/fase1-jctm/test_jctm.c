/* test_jctm.c — bancada exaustiva da peca 4: 1024 combinacoes. */
#include <stdio.h>
#include <string.h>
#include "jna_jctm.h"

int main(void) {
    long falhas = 0, flips_detectados = 0, flips_total = 0;

    /* CRC-8/MAXIM: valor de conferencia de "123456789" = 0xA1 */
    if (crc8_maxim((const uint8_t *)"123456789", 9) != 0xA1) falhas++;

    for (int sensor = 0; sensor < 32; sensor++)
    for (int status = 0; status < 2; status++)
    for (int valor = 0; valor < 16; valor++) {
        jctm_leitura_t l = {(uint8_t)sensor, (uint8_t)status,
                            (uint8_t)valor};
        uint8_t frame[5];
        int fn = jctm_frame_encode(l, frame);
        if (fn <= 0) { falhas++; continue; }
        for (int i = 0; i < fn; i++) if (frame[i] == 0) falhas++;
        jctm_leitura_t volta;
        if (jctm_frame_decode(frame, (size_t)fn, &volta) != 0) falhas++;
        else if (volta.sensor != sensor || volta.status != status ||
                 volta.valor != valor) falhas++;

        /* Todo flip de 1 bit no frame tem que ser detectado
         * (CRC reprova, COBS reprova ou tamanho muda). */
        for (int byte = 0; byte < fn; byte++)
        for (int bit = 0; bit < 8; bit++) {
            uint8_t corrompido[5];
            memcpy(corrompido, frame, (size_t)fn);
            corrompido[byte] = (uint8_t)(corrompido[byte] ^ (1u << bit));
            jctm_leitura_t lixo;
            flips_total++;
            if (jctm_frame_decode(corrompido, (size_t)fn, &lixo) != 0)
                flips_detectados++;
        }
    }

    /* Rejeicao declarada fora da faixa */
    uint8_t tmp[2];
    jctm_leitura_t fora = {32, 0, 0};
    if (jctm_pack(fora, tmp) != -1) falhas++;
    fora.sensor = 0; fora.valor = 16;
    if (jctm_pack(fora, tmp) != -1) falhas++;

    printf("1024 combinacoes [5|1|4] ida/volta: %ld falhas\n", falhas);
    printf("flips de 1 bit detectados: %ld/%ld\n",
           flips_detectados, flips_total);
    printf(falhas == 0 && flips_detectados == flips_total
           ? "EXAUSTIVO OK\n" : "FALHOU\n");
    return !(falhas == 0 && flips_detectados == flips_total);
}
