# Fase 1, peça 1 — biblioteca Qm mínima: resultado (2026-12-15)

Pedido de Jhonatan: "Fase 1" (2026-12-15 03:28 -03), executando o próximo
passo sugerido no relatório 14.

## O que foi construído

- `jna_qm.h` — ponto fixo Q16.16 sem float, sem malloc, sem libm:
  soma/subtração com saturação, multiplicação e divisão com saturação e
  arredondamento para o mais próximo, conversão de inteiro, e conversão
  de ADC de 10 bits com referência de 5,0 V (Uno) para tensão em Q16.16.
- `test_qm.c` — bancada no host; a biblioteca não usa float, o teste usa
  `double` só como referência independente.

Fronteiras declaradas no cabeçalho: saturação em vez de wrap, divisão por
zero saturando pelo sinal (0/0 = 0), clamp de ADC fora de 0..1023,
referência de 5,0 V assumida.

## Medição (host, gcc 13.3.0, -O2) — saída bruta

```
ADC 0..1023 exaustivo: erro maximo = 7.62e-06 V (0.500 LSB Q16.16)
mul: 200000 casos, erro maximo = 0.500 LSB
div: 199979 casos, erro maximo = 0.500 LSB
TODOS OS TESTES PASSARAM
```

- ADC: exaustivo nos 1024 valores; erro máximo de meio LSB do Q16.16
  (7,62 µV), ou seja, a conversão é tão exata quanto o formato permite.
- Multiplicação/divisão: 200 mil pares determinísticos (LCG, seed
  20261215) na faixa aproximada −128..128; erro máximo de meio LSB.
- Bordas testadas: saturação em cima/embaixo, 200×200 saturando, divisão
  por zero nos três sinais, arredondamento de Q16_MIN, clamp de ADC.

Tamanho no host (x86-64, -Os, todas as funções usadas): text = 460 bytes.
**Isto não é o tamanho no ATmega328P** — é só um sinal de que a biblioteca
é pequena; o número que vale exige compilar para AVR.

## O que falta para o critério de aceite da Fase 1

O relatório 14 pede, por peça: bytes de flash, bytes de SRAM, ciclos por
chamada e exatidão nas bordas, comparados contra a versão float. Exatidão
está fechada acima. Flash/SRAM/ciclos no alvo exigem o compilador AVR
(`gcc-avr`, repositório oficial do Ubuntu) e, para ciclos reais, simulação
ou placa. Instalar pacote exige aprovação explícita de Jhonatan para esse
passo; nada foi instalado nesta rodada.

## Limites honestos

- Q16.16 tem faixa ±32768 e resolução 1/65536; sensor fora dessa faixa
  satura (declarado), não dá a volta.
- Escala potência de 2 desperdiça faixa quando o máximo real não é
  potência de 2 — o projeto já mediu ~22% em int8. Aqui o ganho buscado é
  ciclo/flash sem FPU, não acurácia.
- Conversão de ADC assume referência de 5,0 V; referência diferente pede
  outra constante, não reaproveitar esta.

## Medição no alvo ATmega328P (2026-12-15, após aprovação de Jhonatan)

Instalados somente do repositório oficial do Ubuntu (noble/universe, com
quarentena de fontes terceiras): gcc-avr 1:7.3.0+Atmel3.7.0-1,
avr-libc 1:2.0.0+Atmel3.7.0-1, binutils-avr (dependência).

Carga de trabalho idêntica nos três programas (`bench_float.c`,
`bench_qm.c`, `bench_q8.c`): ler ADC, converter para tensão, filtro
passa-baixa `y += (x - y) * 0.1`, guardar saída. Compilação:
`avr-gcc -mmcu=atmega328p -Os`. Saída bruta do `avr-size`:

```
== q8 ==    text 560 [SUPERADO 2026-12-15: bug de cast; corrigido 604 B, ver regressão no fim e m-q412/]   data 0   bss 4
== qm ==    text 1130  data 0   bss 6
== float == text 1200  data 0   bss 6
```

Achado principal: **Q16.16 quase empata com float** (1130 contra 1200
bytes de flash) porque puxa rotinas de 64 bits (`__muldi3`, `__adddi3`,
`__ashrdi3`...). O formato largo demais para um MCU de 8 bits come o
ganho. **Q8.8** (intermediário de 32 bits, sem rotina de 64 bits) cai
para **560 bytes [superado: 604 B corrigido] de flash — menos da metade do float** — e 4 bytes de
SRAM contra 6. Para tensão de ADC 0..5 V, a faixa ±128 sobra e a
resolução de 1/256 (3,9 mV) é mais fina que o passo do ADC (4,9 mV).

Regra que fica: em MCU de 8 bits, escolher o menor Qm cuja faixa e
resolução cobrem o sinal com folga declarada; Q16.16 só onde a faixa
exigir. Fronteira declarada vale para largura também.

Falta ainda: ciclos por iteração medidos (simulador ou placa com pino de
depuração). Flash e SRAM estão fechados; exatidão estava fechada na
bancada. Nenhum número de ciclo é afirmado sem medição.

## Correção 2026-12-15 (M-Q412)

`q8_from_adc10_5v` tinha bug de cast (truncava para int16 antes de
dividir; ADC 1023 → 0 V). Corrigido em `jna_qm.h`. Flash corrigido do
Q8.8: **604 B** (não 560 B); ciclos corrigidos em `m-q412/RESULTADO.md`
(~714/iteração, não ~332). Q16.16 e float inalterados.

## Regressão Q8.8 pós-correção do cast (2026-12-15, auditoria de encerramento)

`test_q8_adc.c`, host, ADC 0..1023 exaustivo contra `adc*5.0/1023.0`:

```text
adc 0..1023 erro_max=0.001951 V (1.951 mV) em adc=205 limite=0.001953 V falhas=0
clamp -5 -> 0 (esperado 0)
clamp 2000 -> 1280 ; 1023 -> 1280 (5.000 V)
```

Erro máximo dentro de 0,5 LSB Q8.8. A versão quebrada daria ADC 1023 -> 0 bruto (0,0 V): a regressão falharia nela.
