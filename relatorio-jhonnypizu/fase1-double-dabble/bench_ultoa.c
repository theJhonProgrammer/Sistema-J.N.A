#include <stdint.h>
#include <stdlib.h>
#include <string.h>
volatile uint32_t entrada=123456789u; volatile char saida[11];
int main(void){ char buf[11]; for(;;){ ultoa(entrada,buf,10); memcpy((void*)saida,buf,11);} }
