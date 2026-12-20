# Missões 4–7 — Conversor PIZU generalizado, monitor, pinout do teste, blocos (2026-12-10)

Ferramentas: Yosys 0.33, Icarus 12.0, Verilator 5.020. `ulimit -v 1048576`,
um circuito por vez. Arquivos em `results/converter/`:
`pizu_pow2.v`, `double_dabble.v`, `tb_monitor_bit.v`, `tb_activity_dd.v`,
`sweep_m4.sh`, `run_m5.sh`, `run_m6.sh`, `m4_results.tsv`, `m5_results.tsv`.
Lógica do PIZU conferida em Python: direto→inverso volta N para todos os
N em K=1,2,3,4,5,8 × W=8,12,16.

## Missão 4 — Conversor PIZU parametrizado por K (síntese, synth_ice40)

`pizu_direct`: shift register, 1 dígito/ciclo, NDIG ciclos.
`pizu_inverse`: acumulador, 1 dígito/ciclo. `pizu_comb`: fatias de N (fiacão).
`double_dabble`: bin→BCD combinacional, W→3/4/5 dígitos.

| W | pizu_direct LUTs (K=1..8) | pizu_inverse LUTs | pizu_comb | double_dabble LUTs |
|---:|---:|---:|---:|---:|
| 8 | 17, 15, 14, 14, 14, 13 | 9, 8, 6, 6, 6, 5 | 0 | 47 |
| 12 | 21, 19, 19, 18, 18, 18 | 9, 8, 8, 6, 6, 6 | 0 | 115 |
| 16 | 26, 25, 23, 23, 23, 22 | 11, 9, 8, 8, 8, 6 | 0 | 244 |

FFs (ESR+SR, medidos): direct = W2+K+cnt+done, ex. K=4,W=8: 15 (8+4+2+1);
K=1,W=16: 23; K=8,W=16: 27. Inverse: K=1,W=16: 37; K=8,W=8: 10
(Yosys fundiu acc e R, que valem o mesmo ao final). Direct tem ~2× as LUTs
do inverso (mux de load no registrador largo). CARRY: direct/inverse 0–3;
double dabble 14/36/69.
Previsões confirmadas: PIZU sequencial é quase só shift register (LUTs
crescem devagar com K e W); combinacional é 0 LUTs em todos os casos
(agrupamento, não aritmética); decimal custa 47/115/244 LUTs e cresce
~quadrático (W estágios × D dígitos) — em W=16, 244 vs 23 do PIZU direto
K=4 (10,6×).

## Missão 5 — Monitor de afinidade nos bits de saída (W=8)

Monitor N=8, E ascendente 0..255, 1 bit por vez (`tb_monitor_bit.v`).

**PIZU (MODE 0), K=1,2,4,8, BIT 0..7 — todos afins (bad=0, 32/32):**
b=0, a = 1 bit só (01, 02, 04, 08, 10, 20, 40, 80 conforme o BIT).
Cada bit de saída é uma projeção: suporte 1. Previsão confirmada.

**Double dabble (MODE 1), BIT 0..11 — 9 de 12 não-afins (bad=1):**
afins só BIT 0 (a=01: unidades LSB = N0, projeção), BIT 10 e BIT 11
(a=00: constantes 0 — centena ∈ {0,1,2}, bits 2 e 3 sempre 0).
Não-afins: BITs 1–9 (incluindo BIT 8 e 9, centena = 1 e = 2).
O monitor distingue agrupamento de aritmética só pela função — com a
ressalva honesta de que bits constantes são trivialmente afins.

## Missão 6 — Pinout do teste do conversor (double dabble W=8)

PRIM = BCD (12 bits); INT = estágios st[1..7] (84 bits, exclui saída).
Pesos fanout: todos 1 aqui (cada bit de estágio alimenta 1 consumidor),
então ponderado = prim+int, declarado.

**Custo isolado por flip (média sobre 256 estados, tot = prim+int):**
N0 1,000; N1 2,781; N2 5,031; N3 8,000; N4 11,531; N5 15,625; N6 17,781;
N7 20,562. Monótono no peso do bit: o MSB entra primeiro e propaga por
todos os estágios; o LSB entra no último estágio.

**Gray, previsto (Σ custo·flips) vs medido:**

| mapa | previsto | medido | erro |
|---|---:|---:|---:|
| 0 identidade (E_j=N_j) | 805,9 | 798 | −1,0% |
| 1 reverso (E_j=N_{7−j}) | 4545,2 | 4633 | +1,9% |

Aqui o mapa "original" (identidade) **já é** o rearranjo ótimo: custo cresce
com j e flips de Gray caem com j, então custos desc × flips asc é a própria
identidade. O reverso custa 5,8× mais em Gray (4633 vs 798). Atribuição exata
em Gray (tot por entrada): identidade N0=128, N1=178, N2=160, N3=128, N4=90,
N5=58, N6=32, N7=24; reverso N0=1, N1=4, N2=16, N3=54, N4=158, N5=480,
N6=1288, N7=2632.

**Totais e cancelamento (255 passos, 502 flips natural / 255 Gray):**

| mapa | ordem | prim/int/total | pico tot | razão cancelamento |
|---|---|---:|---:|---:|
| 0 | natural | 505/473/978 | 23@160 | 0,639 |
| 0 | Gray | 421/377/798 | 24@128 | 0,990 |
| 1 | natural | 1125/4047/5172 | 28@126 | 0,574 |
| 1 | Gray | 1231/3402/4633 | 26@37 | 1,019 |

Gray ganha em total nos dois mapas (0,82 e 0,90 do natural), mas no mapa 0 o
pico do Gray (24) é marginalmente maior que o da natural (23) — pico e total
não andam juntos. Cancelamento < 1 na natural nos dois mapas; ~1 em Gray.
Tudo conferido exatamente por modelo Python independente.

## Missão 7 — Conversão hierárquica por blocos (análise, limb 64 bits)

D = dígitos decimais de 2^W−1; (a) divisão repetida por 10; (b) double dabble;
(c) blocos 10^k, big divs = ceil(D/k)−1, small divs = D.

| W | D | (a) divs / limb-ops | (b) digit-ops / mem | (c) k=9: big divs / total limb-ops | (c) k=3: big / total |
|---:|---:|---:|---:|---:|---:|
| 32 | 10 | 10 / 10 | 320 / 72 b | 1 / 11 | 3 / 13 |
| 64 | 20 | 20 / 20 | 1280 / 144 b | 2 / 22 | 6 / 26 |
| 128 | 39 | 39 / 59 | 4992 / 284 b | 4 / 46 | 12 / 58 |

**Correção à previsão:** com limbs de 64 bits, (c) só passa a ganhar em
W=128 (59→46). Em W=32 e 64, (c) é pior que (a), porque cada bloco ainda
precisa de D divisões pequenas por 10 — e com 1 limb só, divisão grande e
pequena custam o mesmo. O ganho de 9× vale para a parte multi-limb, que só
domina quando W cresce (assintótico: (c)/(a) → 1/9 nos limb-ops). (b) não
usa divisão: em hardware são W ciclos com dígitos em paralelo; em série são
W·D digit-ops — melhor quando não há divisor, pior em contagem de operações
para W grande.

**Adendo — sequência de big divs (k=9):** big = ceil(D/9)−1, D =
floor(W·log10 2)+1. W=32,64,128,256,512,1024,2048,4096 → 1, 2, 4, 8, **17**,
**34**, **68**, **137**. Dobra em média, mas não exato: 17 e 137 quebram a
dobra (16 e 136 seriam o dobro de 8 e 68). Motivo: D não dobra exato
(155 ≠ 2×78) e o ceil(D/9) arredonda. Não extrapolar [8,16,32].

## Missão 8 — Cena no simulador

Pendente: não existe `simulador-saltos.html` no disco (busca em /home/hatch
e ~/workspace não achou; só há os espaços somador/robótica/semente).
Fazer como espaço novo "PIZU em bases" com os números das Missões 4–7,
não como edição de arquivo inexistente.

## O que NÃO foi feito / não afirmado

- (B^k)^n tratado como regra de expoente conhecida, não teorema novo.
- Rearranjo confirmado no somador e no conversor; é heurística medida,
  não ótimo provado para todo circuito.
- "Gray reduz atividade" nunca escrito sem pinout/peso/métrica.
- Sem hyp/EPFL; W máximo sintetizado 16 (sem W gigante sob 1 GiB).
- Algoritmo de conversão ≠ ordem/fiação do teste: o rearranjo otimiza o
  segundo.
