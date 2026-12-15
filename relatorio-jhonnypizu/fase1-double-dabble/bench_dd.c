#include "jna_dd.h"
#include <string.h>
volatile uint32_t entrada=123456789u; volatile char saida[11];
int main(void){ char buf[11]; for(;;){ dd_u32_texto(entrada,buf); memcpy((void*)saida,buf,11);} }
