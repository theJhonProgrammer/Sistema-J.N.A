/* bench_qm.c — carga de trabalho identica em Q16.16 (sem float).
 * Le ADC (volatil, simula registrador), converte para tensao, aplica
 * filtro passa-baixa y += (x - y) * 0.1 e guarda o resultado.
 * Compilar: avr-gcc -mmcu=atmega328p -Os -o bench_qm.elf bench_qm.c */
#include "jna_qm.h"

volatile int16_t adc_bruto;
volatile q16_t saida_qm;

int main(void) {
    q16_t y = 0;
    const q16_t alfa = 6554; /* 0.1 em Q16.16 (6553.6 arredondado) */
    for (;;) {
        q16_t x = q16_from_adc10_5v(adc_bruto);
        y = q16_add_sat(y, q16_mul_sat(q16_sub_sat(x, y), alfa));
        saida_qm = y;
    }
    return 0;
}
