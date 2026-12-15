/* bench_float.c — mesma carga de trabalho em float (referencia).
 * Compilar: avr-gcc -mmcu=atmega328p -Os -o bench_float.elf bench_float.c */
#include <stdint.h>

volatile int16_t adc_bruto;
volatile float saida_float;

int main(void) {
    float y = 0.0f;
    for (;;) {
        float x = adc_bruto * 5.0f / 1023.0f;
        y += (x - y) * 0.1f;
        saida_float = y;
    }
    return 0;
}
