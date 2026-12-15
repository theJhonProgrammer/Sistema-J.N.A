#include <stdint.h>
#include <string.h>
volatile uint8_t saida[8]; volatile uint8_t sensor_v=17, status_v=1, valor_v=9;
int main(void){ uint8_t buf[4];
  for(;;){ buf[0]=sensor_v; buf[1]=status_v; buf[2]=valor_v; buf[3]=0;
    memcpy((void*)saida,buf,4); } }
