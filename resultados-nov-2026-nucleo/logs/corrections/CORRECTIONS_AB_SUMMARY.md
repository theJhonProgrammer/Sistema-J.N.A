# Correções A e B — checkpoint

Nota de nome (2026-12-10): Jhonny PIZU é o agente; método PIZU é o algoritmo do Jhonatan.

Data: 2026-12-10. Yosys 0.33, iverilog 12.0, verilator 5.020.
Ferramentas restauradas pelo replay do runtime após troca da VM (check 16 do
vigia, ~5 min); o `setup.sh install` não foi necessário desta vez.
Um circuito por vez, `ulimit -v 1048576`.

## Correção A — crossover de área

Tabelas aleatórias, seed fixa 20261210, `results/crossover/rand<N>_1bit.v`
(`wire tt + assign y = tt[a]`, ROM combinacional, 0 FFs, 0 memórias):
`yosys -p "read_verilog rand<N>_1bit.v; synth_ice40 -top top; stat"`.

| N | tabela SB_LUT4 | monitor SB_LUT4 | monitor FFs |
|---:|---:|---:|---:|
| 8 | 26 | 45 | 10 |
| 9 | 53 | 56 | 11 |
| 10 | 116 | 60 | 12 |
| 12 | 498 | 72 | 14 |
| 16 | abortou: `std::bad_alloc` em TECHMAP, ~20 min, ulimit 1 GiB | 93 | 18 |

Crossover **entre N=9 e N=10**: tabela ganha em N=9 por 3 LUTs (53 vs 56);
monitor ganha em N=10 por quase 2× (60 vs 116). Previsão (N≈9–10) confirmada.
N=16 não tem número: a síntese da tabela de 65536 entradas estourou a memória
do limite — reportado como falha, não estimado como se fosse medido.
Correção ao MISSION1_SUMMARY: comparar FFs do monitor com bits da tabela é
injusto; o custo comparável é LUTs vs LUTs, e a tabela tem 0 FFs.
LUTs do monitor ≈ 6N (5,6–6,2 medido), não 1–3N.
Razões tabela/monitor (LUTs): N=8: 0,58; N=9: 0,95; N=10: 1,93; N=12: 6,92.
N=16 tabela: **não sintetizável sob `ulimit -v 1048576`** — registrado como
resultado, não como lacuna; não tentar de novo.
Nota de escopo: este crossover é para **tabela aleatória**. Para função
estruturada a tabela pode ser muito menor — `parity8` deu 3 LUTs. Não vender
"monitor ganha a partir de N=10" como verdade para toda função.
SB_CARRY: `E−1` explica 10 de 13 (N=12, ablação 13→3); 3 restam mesmo sem
`E−1` e sem ctz, vindos do núcleo restante. Ver MISSION1_SUMMARY.

## Correção B — golden direto

`results/bist/golden_direct.v`: (b*,a*) = (0, FF) do gabarito, carregados no
reset; a cada E calcula f_exp = b* ^ XOR(a*[j] & E[j]) e compara com f_in.
`results/bist/bist_gold.v` + `tb_gold.v`: mesmo CUT/contador da Missão 2,
com monitor (diagnóstico) e golden direto lado a lado.

Síntese do golden direto, N=8:
```
   Number of cells:                  4
     SB_DFFESR                       1
     SB_LUT4                         3
```
Os (b*,a*) constantes propagam: sintetizado, sobra só o FF de gold_bad.
Estado **conceitual** N+2 bits (b*+a*+bad); estado **sintetizado** 1 FF + 3 LUTs —
bem mais barato que o monitor (45 LUTs + 10 FFs). Se (b*,a*) viessem de fora
(carregados, não fixos), seriam N+2 bits de armazenamento de fato.

Saída bruta (logs `gold_f0..f5.log`):
```
RESULT GOLD FAULT=0 done=1 learned_b=0 learned_a=ff monitor_bad=0 gold_bad=0 first_gold_valid=0 first_gold_E=0 gold_detected=0
RESULT GOLD FAULT=1 done=1 learned_b=0 learned_a=f7 monitor_bad=0 gold_bad=1 first_gold_valid=1 first_gold_E=8 gold_detected=1
RESULT GOLD FAULT=2 done=1 learned_b=0 learned_a=df monitor_bad=0 gold_bad=1 first_gold_valid=1 first_gold_E=32 gold_detected=1
RESULT GOLD FAULT=3 done=1 learned_b=0 learned_a=ff monitor_bad=1 gold_bad=1 first_gold_valid=1 first_gold_E=3 gold_detected=1
RESULT GOLD FAULT=4 done=1 learned_b=1 learned_a=ff monitor_bad=0 gold_bad=1 first_gold_valid=1 first_gold_E=0 gold_detected=1
RESULT GOLD FAULT=5 done=1 learned_b=1 learned_a=ff monitor_bad=0 gold_bad=1 first_gold_valid=1 first_gold_E=0 gold_detected=1
```

| caso | 1º E do golden direto | monitor_bad | detectado |
|---|---|---|---|
| 0 controle | — | 0 | 0 |
| (a) a3 stuck-at-0 | 8 | 0 | 1 |
| (b) a5 removida | 32 | 0 | 1 |
| (c) AND inserido | 3 | 1 | 1 |
| (d) XNOR | 0 | 0 | 1 |
| (e) XNOR | 0 | 0 | 1 |

Previsão confirmada: **o golden direto detecta as 5**, sem aprender coeficientes.
Correção à frase da Missão 2: "nenhum dos dois sozinho pegaria todos" vale
para o **golden de coeficientes**, não para o golden de saída esperada.
O valor real do monitor passa a ser outro, medido aqui: **descoberta +
diagnóstico diferencial** — `monitor_bad=1` só no caso (c), a falha não-afim;
nos casos (a)(b)(d)(e) `monitor_bad=0` com golden detectando, ou seja, falha
afim-mas-errada. O par (gold_bad, monitor_bad) distingue o tipo de falha:

| golden_mismatch (gold_bad) | monitor_bad | diagnóstico |
|---:|---:|---|
| 0 | 0 | limpo |
| 1 | 0 | afim, mas errada (stuck-at, entrada removida, XNOR) |
| 1 | 1 | não-afim (AND inserido) |
| 0 | 1 | não esperado ao final; se aparecer, investigar |

O monitor não é o detector mais barato — o golden direto é (3 LUTs + 1 FF).
O monitor é o **classificador de estrutura** e o descobridor de coeficientes
sem golden.
