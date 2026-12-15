/* test_q412.c — bancada no host; double so como referencia. */
#include <stdio.h>
#include <math.h>
#include "jna_q412.h"
int main(void){
    double maxerr=0; int falhas=0;
    for(int adc=0;adc<=1023;adc++){
        double v=q412_from_adc10_5v((int16_t)adc)/4096.0;
        double ref=adc*5.0/1023.0; double e=fabs(v-ref);
        if(e>maxerr)maxerr=e;
    }
    printf("ADC 0..1023 exaustivo: erro maximo = %.3f mV (%.3f LSB Q4.12)\n",
           maxerr*1000, maxerr*4096);
    /* Degrau 0 -> 5 V, alfa 410/4096, ate estabilizar (relatorio 26). */
    q412_t y=0; const q412_t x=q412_from_adc10_5v(1023); int n=0;
    for(;;){ q412_t yn=q412_add_sat(y,q412_mul_sat(q412_sub_sat(x,y),410));
             n++; if(yn==y)break; y=yn; if(n>100000){falhas++;break;} }
    printf("degrau 0->5V alfa 410/4096: final %.4f V, erro %.2f mV, %d iteracoes\n",
           y/4096.0,(5.0-y/4096.0)*1000,n);
    /* Bordas */
    if(q412_add_sat(Q412_MAX,1)!=Q412_MAX)falhas++;
    if(q412_sub_sat(Q412_MIN,1)!=Q412_MIN)falhas++;
    if(q412_mul_sat(Q412_MAX,Q412_MAX)!=Q412_MAX)falhas++;
    if(q412_from_adc10_5v(-5)!=0)falhas++;
    if(q412_from_adc10_5v(5000)!=q412_from_adc10_5v(1023))falhas++;
    printf(falhas?"FALHAS: %d\n":"TODOS OS TESTES PASSARAM\n",falhas);
    return falhas!=0;
}
