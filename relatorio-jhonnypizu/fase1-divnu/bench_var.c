#include <stdint.h>
volatile uint16_t entrada; volatile uint16_t saida;
volatile uint16_t d1=255,d2=127,d3=1023;
int main(void){ for(;;){ saida = entrada/d1 + entrada/d2 + entrada/d3;} }
