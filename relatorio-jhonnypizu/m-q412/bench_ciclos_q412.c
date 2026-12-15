/* bench_ciclos_q412.c — ciclos simulados (simavr), nao silicio.
 * Mesmo metodo do M-CICLOS: Timer1 prescaler 1 + overflow, 1000x,
 * entrada variando, sink volatil, calibracao 1000 NOP. */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
#include "../fase1-qm/jna_qm.h"
#include "jna_q412.h"
static volatile uint16_t estouros;
ISR(TIMER1_OVF_vect){ estouros++; }
static void tx(char c){ while(!(UCSR0A&(1<<UDRE0))); UDR0=c; }
static void txs(const char*s){ while(*s) tx(*s++); }
static void txu(uint32_t v){ char rev[11]; int r=0;
    if(!v){ tx('0'); return; }
    while(v){ rev[r++]='0'+v%10; v/=10; } while(r) tx(rev[--r]); }
volatile uint32_t sink32; volatile uint16_t sink16;
#define N 1000
static uint32_t mede(void (*carga)(void)){
    cli(); estouros=0; TCNT1=0; sei(); carga(); cli();
    uint32_t t=((uint32_t)estouros<<16)|TCNT1; sei(); return t; }
static void linha(const char*n,void (*c)(void)){ txs(n);tx(' ');txu(mede(c));tx('\n'); }
static void c_vazio(void){ for(uint16_t i=0;i<N;i++) sink16=i; }
static void c_q8(void){ q8_t y=0;
    for(uint16_t i=0;i<N;i++){ q8_t x=q8_from_adc10_5v(i&1023);
        y=q8_add_sat(y,q8_mul_sat(q8_sub_sat(x,y),26)); sink16=(uint16_t)y; } }
static void c_q412(void){ q412_t y=0;
    for(uint16_t i=0;i<N;i++){ q412_t x=q412_from_adc10_5v(i&1023);
        y=q412_add_sat(y,q412_mul_sat(q412_sub_sat(x,y),410)); sink16=(uint16_t)y; } }
static void c_float(void){ float y=0;
    for(uint16_t i=0;i<N;i++){ float x=(i&1023)*5.0f/1023.0f;
        y+=(x-y)*0.1f; sink32=(uint32_t)(y*1000); } }
int main(void){
    UBRR0=103; UCSR0B=(1<<TXEN0);
    TCCR1B=(1<<CS10); TIMSK1=(1<<TOIE1); sei();
    cli(); estouros=0; TCNT1=0; sei();
    for(uint16_t i=0;i<100;i++)
        asm volatile("nop\nnop\nnop\nnop\nnop\nnop\nnop\nnop\nnop\nnop");
    cli(); uint32_t cal=((uint32_t)estouros<<16)|TCNT1; sei();
    txs("calib_1000nop_mais_laco "); txu(cal); tx('\n');
    linha("laco_vazio",c_vazio);
    linha("q8_filtro",c_q8);
    linha("q412_filtro",c_q412);
    linha("float_filtro",c_float);
    txs("FIM\n");
    for(;;) asm volatile("sleep");
    return 0;
}
