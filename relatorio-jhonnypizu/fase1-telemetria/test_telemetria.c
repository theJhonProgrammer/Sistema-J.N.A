/* test_telemetria.c — bancada da peca 3. */
#include <stdio.h>
#include <string.h>
#include "jna_telemetria.h"

static int falhas = 0;
#define CHECK(c, ...) do { if (!(c)) { printf("FALHA: "); \
    printf(__VA_ARGS__); printf("\n"); falhas++; } } while (0)

int main(void) {
    /* Pack6 ida e volta em todos os tamanhos 0..64, alfabeto inteiro */
    char texto[65], volta[65];
    uint8_t pack[64];
    for (int i = 0; i < 64; i++) texto[i] = (char)(32 + i); /* 32..95 */
    texto[64] = 0;
    for (int n = 0; n <= 64; n++) {
        int escritos = pack6_encode(texto, (uint8_t)n, pack);
        CHECK(escritos == (n * 6 + 7) / 8, "pack6 tamanho n=%d", n);
        pack6_decode(pack, (uint8_t)n, volta);
        CHECK(memcmp(texto, volta, (size_t)n) == 0, "pack6 volta n=%d", n);
    }
    CHECK(pack6_encode("abc\x01", 4, pack) == -1, "pack6 rejeita fora");
    CHECK(pack6_encode("~", 1, pack) == -1, "pack6 rejeita 126");

    /* CRC-8/SMBUS: valor de conferencia conhecido de "123456789" = 0xF4 */
    CHECK(crc8((const uint8_t *)"123456789", 9) == 0xF4, "crc8 check");

    /* COBS ida e volta com zeros, vazio e bloco longo (>254) */
    uint8_t dados[600], cod[620], dec[600];
    for (int i = 0; i < 600; i++) dados[i] = (uint8_t)(i % 7 == 0 ? 0 : i);
    size_t cn = cobs_encode(dados, 600, cod);
    for (size_t i = 0; i < cn; i++) CHECK(cod[i] != 0, "cobs sem zero");
    int dn = cobs_decode(cod, cn, dec);
    CHECK(dn == 600 && memcmp(dados, dec, 600) == 0, "cobs volta 600");
    cn = cobs_encode(dados, 0, cod);
    CHECK(cn == 1 && cod[0] == 1, "cobs vazio");
    CHECK(cobs_decode(cod, cn, dec) == 0, "cobs vazio volta");
    uint8_t truncado[2] = {5, 'a'};
    CHECK(cobs_decode(truncado, 2, dec) == -1, "cobs truncado rejeita");

    /* Frame completo: [n][pack6][crc8] -> COBS -> volta e confere */
    const char *msg = "TEMP 25.4C MOTOR OK";
    uint8_t n = (uint8_t)strlen(msg);
    uint8_t payload[64], frame[80], payload2[64];
    payload[0] = n;
    int pn = pack6_encode(msg, n, payload + 1);
    payload[1 + pn] = crc8(payload, (size_t)(1 + pn));
    cn = cobs_encode(payload, (size_t)(2 + pn), frame);
    dn = cobs_decode(frame, cn, payload2);
    CHECK(dn == 2 + pn, "frame tamanho");
    CHECK(crc8(payload2, (size_t)(dn - 1)) == payload2[dn - 1],
          "frame crc confere");
    pack6_decode(payload2 + 1, payload2[0], volta);
    volta[payload2[0]] = 0;
    CHECK(strcmp(volta, msg) == 0, "frame mensagem volta: %s", volta);
    printf("mensagem %u chars -> payload %d bytes -> frame COBS %zu bytes"
           " (+1 delimitador)\n", n, 2 + pn, cn);

    printf(falhas == 0 ? "TODOS OS TESTES PASSARAM\n" : "%d FALHAS\n",
           falhas);
    return falhas != 0;
}
