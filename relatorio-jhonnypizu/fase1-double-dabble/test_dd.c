/* test_dd.c — bancada: u16 exaustivo, u32 bordas + amostra. */
#include <stdio.h>
#include <string.h>
#include "jna_dd.h"

int main(void) {
    long falhas = 0;
    char obtido[11], esperado[11];

    for (long n = 0; n <= 65535; n++) {
        dd_u16_texto((uint16_t)n, obtido);
        snprintf(esperado, sizeof esperado, "%05ld", n);
        if (strcmp(obtido, esperado) != 0) falhas++;
    }
    printf("u16 exaustivo 0..65535: %ld falhas\n", falhas);

    uint32_t bordas[] = {0, 1, 9, 10, 99, 100, 999999999u, 1000000000u,
                         4294967295u, 2147483648u, 123456789u};
    for (size_t i = 0; i < sizeof bordas / sizeof bordas[0]; i++) {
        dd_u32_texto(bordas[i], obtido);
        snprintf(esperado, sizeof esperado, "%010lu",
                 (unsigned long)bordas[i]);
        if (strcmp(obtido, esperado) != 0) falhas++;
    }
    uint32_t s = 20261215u;
    for (long i = 0; i < 200000; i++) {
        s = s * 1664525u + 1013904223u;
        dd_u32_texto(s, obtido);
        snprintf(esperado, sizeof esperado, "%010lu", (unsigned long)s);
        if (strcmp(obtido, esperado) != 0) falhas++;
    }
    printf("u32 bordas + 200000 amostras: total %ld falhas\n", falhas);
    printf(falhas == 0 ? "OK\n" : "FALHOU\n");
    return falhas != 0;
}
