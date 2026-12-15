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
