#include "jna_divnu.h"
volatile uint16_t entrada; volatile uint16_t saida;
int main(void){ for(;;){ saida = div255_u16(entrada) + div127_u16(entrada) + div1023_u16(entrada);} }
