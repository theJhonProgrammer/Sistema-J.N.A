# Fase 1, peça 4 — JCTM [5|1|4]: resultado (2026-12-15)

Pedido de Jhonatan: "Próximo passo" (2026-12-15 03:37 -03).

## O que foi construído

- `jna_jctm.h` — leitura [5|1|4] (sensor 0..31, status 0..1, valor
  0..15, formato do projeto) empacotada em 2 bytes, CRC-8/MAXIM
  (polinômio 0x31 refletido, como no JCTM original — diferente do
  CRC-8/SMBUS da peça 3; misturar os lados reprova no CRC), frame COBS
  reusando a peça 3. Campo fora da faixa retorna -1.
- `test_jctm.c` — bancada exaustiva; `bench_jctm.c` /
  `bench_tres_bytes.c` — mesma leitura, com pacote e crua.

Nota de fronteira: este frame tem 3 bytes de payload (2 + CRC) e até
5 bytes no fio com delimitador. O frame do experimento original do
repo é descrito com 7 bytes no fio — campos extras dele não foram
replicados aqui; o núcleo [5|1|4] + CRC + COBS é o que está medido.

## Bancada (host, saída bruta)

```
1024 combinacoes [5|1|4] ida/volta: 0 falhas
flips de 1 bit detectados: 32768/32768
EXAUSTIVO OK
```

Todas as 1024 leituras possíveis vão e voltam íntegras, e **todo** flip
de 1 bit no frame (32.768 casos) é detectado — CRC reprova, COBS
reprova ou o tamanho muda. CRC-8/MAXIM conferido pelo valor conhecido
de "123456789" = 0xA1.

## Flash/SRAM no alvo (`avr-gcc -mmcu=atmega328p -Os`)

```
== jctm       == text 474  data 4  bss 8
== tres_bytes == text 208  data 4  bss 8
```

## Veredito honesto

Custou 266 bytes de flash a mais que mandar 3 bytes crus + delimitador,
e o frame no fio é até 1 byte maior (5 contra 4). Em troca: integridade
provada exaustivamente contra flip de 1 bit, fronteira de frame sem
ambiguidade (byte zero nunca aparece dentro) e rejeição declarada de
campo fora da faixa. Três bytes crus não têm nada disso: um bit virado
vira outra leitura válida e silenciosa.

Entra como peça de **confiabilidade de telemetria**, mesmo veredito da
peça 3. Para o mini robô: leitura de sensor entre placas é exatamente o
caso em que bit virado não pode virar decisão.
