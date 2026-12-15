#include <stdio.h>
#include <math.h>
#include "jna_qm.h"
int main(void){
 double maxerr=0; int argmax=0, falhas=0;
 for(int adc=0; adc<=1023; adc++){
   double v = q8_from_adc10_5v((int16_t)adc)/256.0;
   double ref = adc*5.0/1023.0;
   double e = fabs(v-ref);
   if(e>maxerr){maxerr=e; argmax=adc;}
   if(e > 0.5/256.0 + 1e-12) falhas++;
 }
 printf("adc 0..1023 erro_max=%.6f V (%.3f mV) em adc=%d limite=%.6f V falhas=%d\n", maxerr, maxerr*1000, argmax, 0.5/256.0, falhas);
 if(q8_from_adc10_5v(-5)!=0) falhas++;
 if(q8_from_adc10_5v(2000)!=q8_from_adc10_5v(1023)) falhas++;
 if(q8_from_adc10_5v(1023)!=1280) falhas++;
 printf("clamp -5 -> %d (esperado 0)\n", q8_from_adc10_5v(-5));
 printf("clamp 2000 -> %d ; 1023 -> %d (%.3f V)\n", q8_from_adc10_5v(2000), q8_from_adc10_5v(1023), q8_from_adc10_5v(1023)/256.0);
 return falhas?1:0;
}
