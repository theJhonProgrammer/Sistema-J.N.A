# M-Q412 — custo do estado Q4.12 no ATmega328P (2026-12-15 09:53)

Fecha o aberto dos relatórios 26/27: o estado Q4.12 terminava o degrau
a 0,98 mV do alvo [26-resposta2-auditoria-qwen-mestre.md:19-26], mas
flash/ciclos no alvo não eram medidos. Medidos agora, mesma carga
(ler ADC, converter, filtro `y += (x-y)*0,1`, guardar), mesmas flags
(`avr-gcc -mmcu=atmega328p -Os`), baselines remedidos na mesma sessão.

## Achado antes do número: bug de cast no Q8.8 (corrigido)

A bancada nova pegou o próprio bug na primeira versão — e o mesmo bug
existia em `fase1-qm/jna_qm.h`: `return (q8_t)(((a*5)<<8)+511) / 1023;`
O cast trunca para `int16_t` **antes** da divisão. Medido no host:
ADC 1023 → 0 V, ADC 341 → −0,082 V (correto: 5,000 V e 1,667 V). O
Q16.16 escapava porque `q16_t` é `int32_t`. Causa de ter escapado:
`test_qm.c` cobria Q16.16, não a conversão Q8.8. Correção (parênteses,
cast depois da divisão) aplicada em `fase1-qm/jna_qm.h` com comentário
datado. Consequência: flash/ciclos antigos do Q8.8 (560 B, ~332
ciclos) mediam a conversão quebrada — divisão de 16 bits sobre valor
truncado. Números corrigidos abaixo; relatórios 19, 27 e
`m-ciclos/RESULTADO.md` citam os antigos e ganharam nota de correção.

## Exatidão (host, `test_q412.c`, saída bruta)

```
ADC 0..1023 exaustivo: erro maximo = 0.122 mV (0.500 LSB Q4.12)
degrau 0->5V alfa 410/4096: final 4.9990 V, erro 0.98 mV, 79 iteracoes
TODOS OS TESTES PASSARAM
```

Reproduz o 0,98 mV do relatório 26 com o código que vai para o alvo,
não só com a conta solta. Alfa declarado: 410/4096 ≈ 0,1001.

## Flash/SRAM (avr-size, mesma sessão)

```
bench_q412   text 612  data 0  bss 4
bench_q8     text 604  data 0  bss 4   (corrigido; era 560 quebrado)
bench_float  text 1200 data 0  bss 6
bench_qm     text 1130 data 0  bss 6   (Q16.16, inalterado)
```

## Ciclos simulados (simavr, método M-CICLOS, saída bruta)

```
calib_1000nop_mais_laco 1409
laco_vazio 11017
q8_filtro 725413
q412_filtro 809516
float_filtro 1265482
```

Calibração, laço vazio e float batem **exatamente** com o M-CICLOS
(1409 / 11017 / 1265482) — o instrumento é o mesmo; só o Q8.8 mudou,
porque o código dele mudou. Líquido por iteração (total/1000 − 11):
Q8.8 ~714, **Q4.12 ~799**, float ~1254.

## Veredito

- Q4.12 custa **+8 B de flash e +85 ciclos/iteração (+12%)** sobre o
  Q8.8 corrigido, e compra erro estacionário de 0,98 mV contra
  15,62 mV. Continua ~metade do flash do float e 1,57× mais rápido
  em ciclos simulados. Promovido de "medição de erro" a peça com
  custo declarado: entra como estado de filtro com orçamento ≤1 LSB
  do ADC, como o relatório 26 propôs.
- Q8.8 corrigido continua ganhando do float, mas por **1,76× em
  ciclos, não 3,8×** — o 3,8× era artefato do bug. A divisão 32 bits
  por 1023 na conversão domina o custo dos dois formatos; hipótese
  declarada (não medida): trocar `/1023` por multiplicação mágica
  via divNu ou escala 5/1024 derrubaria esse custo, ao preço de erro
  de escala declarado.
- Fronteira Q4.12: faixa −8..+7,99976 V. Sinal acima disso satura;
  para ADC 0..5 V sobra, para sensor de faixa maior, não serve.
- Limites: ciclos simulados (simavr 1.6), não silício; custo
  incremental em firmware completo não medido; nada ligado em placa.
