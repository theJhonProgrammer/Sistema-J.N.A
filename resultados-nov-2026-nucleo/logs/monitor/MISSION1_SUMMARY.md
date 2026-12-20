# Missão 1 — Sintetizar o monitor de afinidade (checkpoint)

Nota de nome (2026-12-10): Jhonny PIZU é o agente; método PIZU é o algoritmo do Jhonatan.

Data: 2026-12-10
Arquivo: `affine_monitor.v` (neste diretório)
Comando, um circuito por vez, `ulimit -v 1048576`:
`yosys -p "read_verilog affine_monitor.v; chparam -set N <N> affine_monitor; synth_ice40 -top affine_monitor; stat"`
Yosys 0.33 (git sha1 2584903a060), iverilog 12.0, verilator 5.020 — reinstalados em 2026-12-10 via `bash /home/hatch/pizu/setup.sh install` (exit 0) após troca da VM; mesmas versões de 2026-12-06.
Contador E é EXTERNO, não conta nos FFs. Sem RAM inferida: `Number of memories: 0` nos três.

## Saída bruta (stat final, `synth_ice40`)

N=8:
```
   Number of cells:                 63
     SB_CARRY                        8
     SB_DFFESR                      10
     SB_LUT4                        45
```

N=12:
```
   Number of cells:                 99
     SB_CARRY                       13
     SB_DFFESR                      14
     SB_LUT4                        72
```

N=16:
```
   Number of cells:                128
     SB_CARRY                       17
     SB_DFFESR                      18
     SB_LUT4                        93
```

Logs completos: `affine_monitor_N8.yosys.log`, `affine_monitor_N12.yosys.log`, `affine_monitor_N16.yosys.log`.

## Comparação com armazenar a tabela

| N | FFs do monitor (SB_DFFESR) | previsto N+2 | tabela 2^N bits | SB_LUT4 | SB_CARRY |
|---:|---:|---:|---:|---:|---:|
| 8 | 10 | 10 | 256 | 45 | 8 |
| 12 | 14 | 14 | 4096 | 72 | 13 |
| 16 | 18 | 18 | 65536 | 93 | 17 |

Previsão de FFs CONFIRMADA nos três: N+2 exato (b=1, a=N, bad=1).
A tabela cresce exponencialmente (256 → 4096 → 65536 bits); o monitor cresce linearmente em FFs (10 → 14 → 18) e devagar em LUTs (45 → 72 → 93).

## CORREÇÃO (2026-12-10, Correção A) — a comparação acima é injusta

Comparar "FFs do monitor" com "bits da tabela" mistura duas coisas diferentes:
a tabela é uma **ROM combinacional** — `wire tt + assign y = tt[a]` — com **0 FFs**,
e o custo dela se mede em **LUTs**, não em bits armazenados. O custo certo é
LUTs da tabela vs LUTs do monitor, medido em `results/crossover/` (seed 20261210):

| N | tabela SB_LUT4 (0 FFs) | monitor SB_LUT4 | monitor SB_DFFESR | quem ganha em LUTs |
|---:|---:|---:|---:|---|
| 8 | 26 | 45 | 10 | tabela |
| 9 | 53 | 56 | 11 | tabela, por 3 |
| 10 | 116 | 60 | 12 | monitor |
| 12 | 498 | 72 | 14 | monitor |
| 16 | **não concluída** — Yosys abortou com `std::bad_alloc` em TECHMAP após ~20 min, com `ulimit -v 1048576` (ver `rand16_1bit.yosys.log`) | 93 | 18 | monitor (por escala: 498 já em N=12) |

Razões tabela/monitor (LUTs): N=8: 0,58; N=9: 0,95; N=10: 1,93; N=12: 6,92.
N=16 tabela: **não sintetizável sob `ulimit -v 1048576`** — registrado como resultado, não como lacuna; não tentar de novo.
Nota de escopo: este crossover é para **tabela aleatória**. Para função estruturada a tabela pode ser muito menor — `parity8` deu 3 LUTs.

**Crossover entre N=9 e N=10**, como previsto: em N=9 a tabela ainda ganha por 3 LUTs
(53 vs 56); em N=10 o monitor ganha por quase 2× (60 vs 116). A tabela dobra
(mais que dobra) a cada entrada extra; o monitor cresce ~6N.

**LUTs do monitor ≈ 6N, não 1–3N.** Medido: 45/8=5,6; 56/9=6,2; 60/10=6,0;
72/12=6,0; 93/16=5,8. A previsão de 1–3N estava errada; corrijo para ≈6N.

**SB_CARRY — de onde vem?** Medido: 8/10/11/13/17 para N=8/9/10/12/16 (≈N+1,
exceto N=8, que dá 8). Ablação em N=12 (`results/monitor/ablation/`):
- sem o `E−1` do teste de potência de 2: CARRY 13 → **3**, LUTs 72 → 56, FFs 14.
- sem `E−1` e sem o cálculo de ctz: CARRY fica em **3**, LUTs 56 → 53.
Inspeção do JSON (`monitor_N12.json`, `write_json` após `synth_ice40`):
- **10 das 13 células** têm `src = affine_monitor.v:22.47-22.55`, ou seja, a
  subexpressão `E - 1` da linha do `is_pow2`. Formam uma cadeia de borrow:
  I0 = E[1]..E[10], I1 = 1, CI encadeado a partir de E[0]; a saída final
  (net 104) avaliada na netlist vale 1 exatamente quando E[10:0] ≠ 0
  (4094 de 4096 valores; faltam E=0 e E=2048) — é o "não-borrow" da subtração.
  Bits E[0] e E[11] são resolvidos em LUTs, não na cadeia.
- **As 3 restantes** têm `src = 0.0-0.0`: são mapeamento do ABC, sem linha de
  origem no RTL. Avaliando a netlist, a saída da cadeia (net 44) vale 1
  exatamente quando **E ∈ {0, 1}** (E < 2), independente do estado (b, a).
  É um AND largo dos bits E[11:1] invertidos, compartilhado pelas LUTs de
  próximo estado de a e b — em contexto, o sinal que distingue os dois
  primeiros ciclos (E=0 escreve b, E=1 escreve a0) dos demais. Não é um
  sinal nomeado no RTL; é subexpressão compartilhada criada pelo ABC.
  Registrado como **controle, não aritmética**: `first_two = ~|E[11:1]`.
Ou seja: o `E−1` explica 10 dos 13 carries (cadeia de borrow, com origem
declarada no JSON); os 3 restantes são um AND largo (E<2) do ABC, não do `E−1`.
