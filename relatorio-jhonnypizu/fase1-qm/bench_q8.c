/* bench_q8.c — mesma carga de trabalho em Q8.8.
 * Compilar: avr-gcc -mmcu=atmega328p -Os -o bench_q8.elf bench_q8.c */
#include "jna_qm.h"

volatile int16_t adc_bruto;
volatile q8_t saida_q8;

int main(void) {
    q8_t y = 0;
    const q8_t alfa = 26; /* 0.1 em Q8.8 (25.6 arredondado) */
    for (;;) {
        q8_t x = q8_from_adc10_5v(adc_bruto);
        y = q8_add_sat(y, q8_mul_sat(q8_sub_sat(x, y), alfa));
        saida_q8 = y;
    }
    return 0;
}
