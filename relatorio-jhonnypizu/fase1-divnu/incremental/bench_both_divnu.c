#include <stdint.h>
#include "jna_divnu.h"
volatile uint16_t sink; volatile uint16_t in;
int main(void){uint16_t x=in; sink=div255_u16(x)+div1023_u16(x); for(;;){}}
