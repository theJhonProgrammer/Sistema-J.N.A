#include <stdint.h>
volatile uint16_t entrada; volatile uint16_t saida;
int main(void){ for(;;){ saida = entrada/255 + entrada/127 + entrada/1023;} }
