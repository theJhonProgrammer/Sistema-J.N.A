#include "jna_jctm.h"
#include <string.h>
volatile uint8_t saida[8]; volatile uint8_t sensor_v=17, status_v=1, valor_v=9;
int main(void){ uint8_t frame[5];
  for(;;){ jctm_leitura_t l={sensor_v,status_v,valor_v};
    int fn=jctm_frame_encode(l,frame); memcpy((void*)saida,frame,(size_t)fn); } }
