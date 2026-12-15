/* test_divnu.c — bancada exaustiva: todo uint16_t, tres divisores. */
#include <stdio.h>
#include "jna_divnu.h"

int main(void) {
    long falhas = 0;
    for (long n = 0; n <= 65535; n++) {
        if (div255_u16((uint16_t)n) != n / 255) falhas++;
        if (div127_u16((uint16_t)n) != n / 127) falhas++;
        if (div1023_u16((uint16_t)n) != n / 1023) falhas++;
    }
    printf("65536 entradas x 3 divisores (255, 127, 1023): %ld falhas\n",
           falhas);
    printf(falhas == 0 ? "EXAUSTIVO OK\n" : "FALHOU\n");
    return falhas != 0;
}
