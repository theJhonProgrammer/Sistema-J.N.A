#include "jna_telemetria.h"
#include <string.h>
volatile uint8_t saida[64];
int main(void){
  const char *msg = "TEMP 25.4C MOTOR OK";
  uint8_t payload[64], frame[80];
  for(;;){
    uint8_t n = (uint8_t)strlen(msg);
    payload[0]=n;
    int pn = pack6_encode(msg,n,payload+1);
    payload[1+pn]=crc8(payload,(size_t)(1+pn));
    size_t cn = cobs_encode(payload,(size_t)(2+pn),frame);
    memcpy((void*)saida,frame,cn);
  }
}
