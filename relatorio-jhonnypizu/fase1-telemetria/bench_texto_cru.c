#include <stdint.h>
#include <string.h>
volatile uint8_t saida[64];
int main(void){
  const char *msg = "TEMP 25.4C MOTOR OK\n";
  for(;;){ memcpy((void*)saida,msg,strlen(msg)); }
}
