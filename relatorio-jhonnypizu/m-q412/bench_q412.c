/* bench_q412.c — mesma carga de bench_q8.c/bench_float.c, estado Q4.12.
 * Compilar: avr-gcc -mmcu=atmega328p -Os -o bench_q412.elf bench_q412.c */
#include "jna_q412.h"
volatile int16_t adc_bruto;
volatile q412_t saida_q412;
int main(void){
    q412_t y=0;
    const q412_t alfa=410; /* 0,1 em Q4.12 (409,6 arredondado) */
    for(;;){
        q412_t x=q412_from_adc10_5v(adc_bruto);
        y=q412_add_sat(y,q412_mul_sat(q412_sub_sat(x,y),alfa));
        saida_q412=y;
    }
    return 0;
}
