#include <stdint.h>
#include <stdio.h>
#include <string.h>
volatile uint32_t entrada=123456789u; volatile char saida[11];
int main(void){ char buf[11]; for(;;){ snprintf(buf,sizeof buf,"%010lu",(unsigned long)entrada); memcpy((void*)saida,buf,11);} }
