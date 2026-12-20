#include <stdint.h>
#include "jna_divnu.h"
volatile uint16_t sink; volatile uint16_t in;
int main(void){uint16_t x=in; sink=(x/255)+(x/1023); for(;;){}}
