# Cadeia ISCAS85 + cruzamento Yosys — resumo
Data: 2026-12-06. Pré-registro em PREREGISTRATION.md, antes de medir.
Yosys 0.33 (git sha1 2584903a060), script `synth_ice40 -top top; stat`.
Convenção: x_0 = LSB do índice E. Unidade: cone de nó, suporte <= 16.
Afim por coeficientes f(0) e a_j. Um cone por vez, ulimit -v 1048576.

## FASE 1 — downloads
Fonte: sportlab.usc.edu/~msabrishami/files/bench/<nome>.bench
Lista dizia "10", mas continha 11 nomes; baixados os 11.
sha256 em bench_sha256.txt:
- c17 3e43bf3224362a11970f819f5aef04248f60e883c88f8bac37e6120d39be7dae
- c432 ae2b18d14d544ab5739419ea74b31b3156ba5ff7b84e2498a759ee43060a96d1
- c499 76d9c8584add3643b24b8cfd52fc0fce693487577d9576970b1a9ee29868be5c
- c880 df84f82bdbff1d08d6c05025e3c1dd2c7fb3d39fb1d3030d639b7a5cedf10b0d
- c1355 5bc0dcff362d03133d34102be5cf0364adbefb746688caaa4b7e325b430476c5
- c1908 bed261c599a9a50e3a585386d47f6a82a67556ffa87745b0e941cca4c6ddf52e
- c2670 f720fe65dde4dd4e925cd3e9919a74e920ab048766b727ccdda677753f3f7b57
- c3540 71782f76fdb9cff469dcc55542b225208dc4d8490b24de33a337844c67bbc9e0
- c5315 9fae6a614d7f46adc64a4c8bd5beae989b80c71f2676c0ce87c10413a705d7ba
- c6288 f6dbbe3e50c13d5b271b0c8e3b1c39a0d0bf5430f7080965548ae556f0982d53
- c7552 03b24e7d60d9035b73dff439fec40e32ea9e557604bc0e11008399c9e4768c51

Nota: contagem de portas no .bench (parser próprio) difere dos comentários
de cabeçalho do arquivo; a contagem usada é a do parser. Ex.: c432 160
portas parseadas, c1908 880, c5315 2307, c7552 3512.

## FASE 2/3 — cadeia (total = cones suporte <= 16)

| circuito | total | afins | % afins | maximais | max >=3 | max >=8 |
|---|---|---|---|---|---|---|
| c17 | 6 | 0 | 0.00% | 0 | 0 | 0 |
| c432 | 45 | 18 | 40.00% | 18 | 0 | 0 |
| c499 | 120 | 56 | 46.67% | 16 | 16 | 8 |
| c880 | 230 | 35 | 15.22% | 4 | 2 | 2 |
| c1355 | 336 | 56 | 16.67% | 16 | 16 | 8 |
| c1908 | 681 | 364 | 53.45% | 65 | 14 | 8 |
| c2670 | 924 | 217 | 23.48% | 59 | 6 | 3 |
| c3540 | 1042 | 202 | 19.39% | 74 | 3 | 2 |
| c5315 | 2012 | 389 | 19.33% | 180 | 5 | 4 |
| c6288 | 1418 | 16 | 1.13% | 15 | 1 | 0 |
| c7552 | 3092 | 298 | 9.64% | 156 | 2 | 0 |
| TOTAL | 9906 | 1651 | 16.7% | 603 | 65 | 35 |

Soma das linhas conferida (correção 2026-12-06; valor anterior errado: 9856 / 16.75%):
```
total:  6 + 45 + 120 + 230 + 336 + 681 + 924 + 1042 + 2012 + 1418 + 3092 = 9906
afins:  0 + 18 + 56 + 35 + 56 + 364 + 217 + 202 + 389 + 16 + 298 = 1651
maximais: 0 + 18 + 16 + 4 + 16 + 65 + 59 + 74 + 180 + 15 + 156 = 603
max >=3:  0 + 0 + 16 + 2 + 16 + 14 + 6 + 3 + 5 + 1 + 2 = 65
max >=8:  0 + 0 + 8 + 2 + 8 + 8 + 3 + 2 + 4 + 0 + 0 = 35
fração afim: 1651/9906 = 1/6 = 0.166666... ≈ 16.7%
(não truncar em 16.66%; correção 2026-12-06)
```

Âncoras — todas PASS, antes de reportar como resultado:
- c432: 40.00% < 50% PASS
- c6288: 1.13% < 5% PASS
- c1908: 53.45% > 40% PASS

Observação: muitos afins são suporte 1 (NOT/BUFF). Ex.: c432 afins só
suporte 1 (18/18); c5315 352/389 suporte 1; c7552 296/298 suporte 1.
Isso explica os maximais >=3 baixos em vários circuitos.

Maximais >=8 (35): c499 8 (suporte 8), c880 2 (10), c1355 8 (8),
c1908 8 (8/9), c2670 3 (8/10), c3540 2 (8), c5315 4 (9/10).

## FASE 4 — cruzamento Yosys, pareado
80 cones: 35 afins maximais >=8 + 45 não-afins.
Amostra não-afim: DETERMINÍSTICA por ordem do .bench — os 5 primeiros
por circuito+suporte, em ordem do .bench. NÃO é amostra aleatória;
não há seed. (Correção de rótulo 2026-12-06: declarar explicitamente
determinística, sem misturar com "aleatória".)
n por suporte (não-afins): suporte 8: n=20; suporte 9: n=10;
suporte 10: n=15; total 45.
Por circuito+suporte: c880 5@10; c1355 5@8; c1908 5@8 + 5@9;
c2670 5@8 + 5@10; c3540 5@8; c5315 5@9 + 5@10; c499 0@8.
Atenção: a ordem do .bench agrupa nós relacionados — os 5 primeiros
são vizinhos no arquivo e, em geral, no mesmo subcircuito
(ex.: c880 502, 504, 506, 508, 511; c1355 666, 669, 672, 675, 678).
A amostra é, portanto, agrupada, não independente: mediana/faixa
podem refletir poucas estruturas relacionadas, não a população toda.
c499 suporte 8 não tinha não-afim — todos os nós suporte 8 lá são afins.
Verilog a partir das portas originais do cone, 1 saída.
Por suporte, SB_LUT4:

| suporte | afim n | afim mediana | afim faixa | não-afim n | não-afim mediana | não-afim faixa |
|---|---|---|---|---|---|---|
| 8 | 23 | 3 | 3-3 | 20 | 3 | 3-4 |
| 9 | 6 | 4 | 3-4 | 10 | 4 | 3-4 |
| 10 | 6 | 3 | 3-3 | 15 | 5 | 3-8 |

Por circuito+suporte, destaques:
- c880 suporte 10: afim 3,3; não-afim 5,5,5,5,5
- c5315 suporte 10: afim 3,3; não-afim 4,4,4,7,8
- c2670 suporte 10: afim 3,3; não-afim 3,3,5,5,5
- suporte 8 e 9: afim e não-afim praticamente iguais (3-4 LUTs).
Diferença afim vs não-afim aparece no suporte 10, não no 8-9.

## FASE 5 — mecanismo LUT, n=8, 1 saída
- parity8: SB_LUT4 3
- parity8 ^ (a0&a1) ^ (a2&a3) [confinada em 4 bits]: SB_LUT4 3
- parity8 ^ (a0&a4) ^ (a2&a6) [espalhada]: SB_LUT4 3
Previsão pré-registrada: confinada custa o mesmo que parity8 — CONFIRMADA (3=3).
Espalhada custa mais — NÃO CONFIRMADA (3, igual). Em n=8/LUT4, os
termos de grau 2 são absorvidos nas LUTs do primeiro nível.

## FASE 5b — união do suporte não-linear, n=8, 1 saída
Previsão refinada, registrada antes de medir (2026-12-06):
união 4 → 3; união 6/8 → pode custar mais.
- parity8: SB_LUT4 3 (união 0)
- parity8 ^ (a0&a4) ^ (a2&a6): SB_LUT4 3 (união 4)
- parity8 ^ (a0&a4) ^ (a1&a5) ^ (a2&a6): SB_LUT4 3 (união 6)
- parity8 ^ (a0&a4) ^ (a1&a5) ^ (a2&a6) ^ (a3&a7): SB_LUT4 3 (união 8)
Resultado: união 4 → 3 CONFIRMADA. União 6/8 custar mais — NÃO CONFIRMADA.
União 8 ainda dá 3; o mecanismo é outro, sem forçar: em n=8/LUT4,
mesmo com a não-linearidade espalhada por todos os 8 bits, a função
cabe em 3 SB_LUT4, como parity8 pura.

## FASE 5c — contraexemplos de decomposição, n=8, 1 saída
Previsão, registrada antes de medir (2026-12-06): ambos > 3.
- (a) parity8 ^ (a0&a1)^(a1&a2)^(a2&a3)^(a3&a4)^(a4&a5)^(a5&a6)^(a6&a7)^(a7&a0)
  [cadeia cíclica de ANDs de grau 2]: SB_LUT4 4
- (b) parity8 ^ (a0&a1&a2&a3&a4) [termo único de grau 5]: SB_LUT4 4
Resultado: ambos > 3 — previsão CONFIRMADA nos dois.
Ao contrário da FASE 5/5b (2-4 termos de grau 2, sempre 3 LUTs),
8 termos de grau 2 encadeados, ou 1 termo de grau 5, custam 4 LUTs.
Primeiros contraexemplos que de fato custam mais que parity8.

## Notas de leitura (correções 2026-12-06)

- Afinidade NÃO é vulnerabilidade em si. Em ECC/CRC, ser afim é o
  objetivo do bloco (ex.: c499/c1355, XOR-heavy, 32 saídas) — afim
  alto ali é esperado, não alarme. Só é alarme onde o bloco deveria
  ser não-linear (ex.: um multiplicador como c6288, ou um S-box):
  afim alto lá indicaria linearidade indevida.
- Furo do golden: é sobre coeficientes sem f(0), não sobre
  "só olhar entrada". Parity e XNOR têm os mesmos coeficientes
  a_j (todos 1) e diferem só em f(0): parity f(0)=0, XNOR f(0)=1.
  Um comparador que usa só a_j, sem f(0), não detecta a troca;
  comparar f(0) + a_j detecta. Em `golden_hole.py`, "comparar só a"
  é a forma abreviada dessa comparação só de coeficientes.

## Arquivos
- PREREGISTRATION.md, analyze_cones.py, compute_maximals.py, yosys_cross.py
- <circuito>_cones.jsonl, <circuito>_maximals.jsonl, chain_summary.json
- yosys_cross.jsonl, yosys/<circuito>_<nó>_{aff,non}.v + .yosys.log
- fase5/*.v + *.yosys.log
- fase5b/*.v + *.yosys.log
- fase5c/*.v + *.yosys.log
- bench_sha256.txt
Nada de EPFL. Nada de hyp/mem_ctrl/multiplier/log2/sqrt.
