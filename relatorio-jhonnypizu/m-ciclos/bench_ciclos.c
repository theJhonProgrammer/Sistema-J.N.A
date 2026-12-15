/* bench_ciclos.c — M-CICLOS: ciclos simulados (simavr), nao silicio.
 * Timer1 prescaler 1 + interrupcao de overflow = contador de 32 bits.
 * Cada carga roda 1000x com entrada variando; overhead do laco vazio
 * medido na mesma estrutura. Saida por UART0. */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include "../fase1-qm/jna_qm.h"
#include "../fase1-divnu/jna_divnu.h"
#include "../fase1-double-dabble/jna_dd.h"
#include "../fase1-telemetria/jna_telemetria.h"

static volatile uint16_t estouros;
ISR(TIMER1_OVF_vect){ estouros++; }

static void tx(char c){ while(!(UCSR0A&(1<<UDRE0))); UDR0=c; }
static void txs(const char*s){ while(*s) tx(*s++); }
static void txu(uint32_t v){ char rev[11]; int r=0;
    if(!v){ tx('0'); return; }
    while(v){ rev[r++]='0'+v%10; v/=10; } while(r) tx(rev[--r]); }

volatile uint32_t sink32;
volatile uint16_t sink16;
#define N 1000

static uint32_t mede(void (*carga)(void)){
    cli(); estouros = 0; TCNT1 = 0; sei();
    carga();
    cli();
    uint32_t total = ((uint32_t)estouros << 16) | TCNT1;
    sei();
    return total;
}
static void linha(const char*nome, void (*carga)(void)){
    txs(nome); tx(' '); txu(mede(carga)); tx('\n');
}

static void c_vazio(void){ for(uint16_t i=0;i<N;i++) sink16=i; }
static void c_q8(void){ q8_t y=0;
    for(uint16_t i=0;i<N;i++){ q8_t x=q8_from_adc10_5v(i&1023);
        y=q8_add_sat(y,q8_mul_sat(q8_sub_sat(x,y),26)); sink16=(uint16_t)y; } }
static void c_float(void){ float y=0;
    for(uint16_t i=0;i<N;i++){ float x=(i&1023)*5.0f/1023.0f;
        y+=(x-y)*0.1f; sink32=(uint32_t)(y*1000); } }
static void c_adcint(void){ int16_t y=0;
    for(uint16_t i=0;i<N;i++){ y+=((int16_t)(i&1023)-y)>>3; sink16=(uint16_t)y; } }
static void c_d255n(void){ for(uint16_t i=0;i<N;i++) sink16=div255_u16(i*37); }
static void c_d255c(void){ for(uint16_t i=0;i<N;i++) sink16=(uint16_t)(i*37)/255; }
static void c_d127n(void){ for(uint16_t i=0;i<N;i++) sink16=div127_u16(i*37); }
static void c_d127c(void){ for(uint16_t i=0;i<N;i++) sink16=(uint16_t)(i*37)/127; }
static void c_d1023n(void){ for(uint16_t i=0;i<N;i++) sink16=div1023_u16(i*37); }
static void c_d1023c(void){ for(uint16_t i=0;i<N;i++) sink16=(uint16_t)(i*37)/1023; }
static void c_dd(void){ char buf[11];
    for(uint16_t i=0;i<N;i++){ dd_u32_texto(i*1234567UL,buf); sink16=(uint8_t)buf[9]; } }
static void c_ultoa(void){ char buf[11];
    for(uint16_t i=0;i<N;i++){ ultoa(i*1234567UL,buf,10); sink16=(uint8_t)buf[0]; } }
static void c_ultoa_pad(void){ char buf[11],out[11];
    for(uint16_t i=0;i<N;i++){ ultoa(i*1234567UL,buf,10);
        uint8_t n=strlen(buf); memset(out,'0',10-n);
        memcpy(out+10-n,buf,n); out[10]=0; sink16=(uint8_t)out[9]; } }
static void c_pack6(void){ const char*m="TEMP 25.4C MOTOR OK";
    uint8_t p[32],f[40];
    for(uint16_t i=0;i<N;i++){ p[0]=19; int pn=pack6_encode(m,19,p+1);
        p[1+pn]=crc8(p,1+pn); sink16=(uint16_t)cobs_encode(p,2+pn,f); } }
static void c_rawcrc(void){ const char*m="TEMP 25.4C MOTOR OK";
    uint8_t p[32],f[40];
    for(uint16_t i=0;i<N;i++){ memcpy(p,m,19); p[19]=crc8(p,19);
        sink16=(uint16_t)cobs_encode(p,20,f); } }

int main(void){
    UBRR0 = 103; UCSR0B = (1<<TXEN0);
    TCCR1B = (1<<CS10); TIMSK1 = (1<<TOIE1); sei();

    /* Calibracao: 1000 NOPs desenrolados */
    cli(); estouros=0; TCNT1=0; sei();
    for(uint16_t i=0;i<100;i++)
        asm volatile("nop\nnop\nnop\nnop\nnop\nnop\nnop\nnop\nnop\nnop");
    cli(); uint32_t cal=((uint32_t)estouros<<16)|TCNT1; sei();
    txs("calib_1000nop_mais_laco "); txu(cal); tx('\n');

    linha("laco_vazio", c_vazio);
    linha("q8_filtro", c_q8);
    linha("float_filtro", c_float);
    linha("adc_int_filtro", c_adcint);
    linha("div255_divnu", c_d255n);
    linha("div255_const", c_d255c);
    linha("div127_divnu", c_d127n);
    linha("div127_const", c_d127c);
    linha("div1023_divnu", c_d1023n);
    linha("div1023_const", c_d1023c);
    linha("dd_u32", c_dd);
    linha("ultoa", c_ultoa);
    linha("ultoa_pad", c_ultoa_pad);
    linha("pack6_frame", c_pack6);
    linha("raw_crc_frame", c_rawcrc);
    txs("FIM\n");
    for(;;) asm volatile("sleep");
    return 0;
}
