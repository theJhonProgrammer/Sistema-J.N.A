# Missão 2 — BIST completo + falhas (checkpoint)

Nota de nome (2026-12-10): Jhonny PIZU é o agente; método PIZU é o algoritmo do Jhonatan.

Data: 2026-12-10
Arquivos: `bist.v`, `tb_bist.v` (neste diretório)
CUT: parity8. Monitor: `../monitor/affine_monitor.v`, N=8. Contador natural E=0..255.
Golden parity8: b=0, a=ff. `detected` (só vale em done=1) = bad | golden_mismatch.
Compilação, um caso por vez, `ulimit -v 1048576`:
`iverilog -DFAULT=<n> -DGOLDEN_MODE=<0|1> -o bist_f<n>.vvp tb_bist.v bist.v ../monitor/affine_monitor.v && vvp bist_f<n>.vvp`
Icarus Verilog 12.0. Yosys 0.33 (Missão 1).

## Saída bruta — linhas RESULT (logs completos em bist_f0..f5.log)

```
RESULT FAULT=0 GOLDEN_MODE=1 done=1 learned_b=0 learned_a=ff golden_b=0 golden_a=ff bad=0 first_bad_valid=0 first_bad_E=0 golden_mismatch=0 detected=0
RESULT FAULT=1 GOLDEN_MODE=1 done=1 learned_b=0 learned_a=f7 golden_b=0 golden_a=ff bad=0 first_bad_valid=0 first_bad_E=0 golden_mismatch=1 detected=1
RESULT FAULT=2 GOLDEN_MODE=1 done=1 learned_b=0 learned_a=df golden_b=0 golden_a=ff bad=0 first_bad_valid=0 first_bad_E=0 golden_mismatch=1 detected=1
RESULT FAULT=3 GOLDEN_MODE=1 done=1 learned_b=0 learned_a=ff golden_b=0 golden_a=ff bad=1 first_bad_valid=1 first_bad_E=3 golden_mismatch=0 detected=1
RESULT FAULT=4 GOLDEN_MODE=0 done=1 learned_b=1 learned_a=ff golden_b=0 golden_a=ff bad=0 first_bad_valid=0 first_bad_E=0 golden_mismatch=0 detected=0
RESULT FAULT=5 GOLDEN_MODE=1 done=1 learned_b=1 learned_a=ff golden_b=0 golden_a=ff bad=0 first_bad_valid=0 first_bad_E=0 golden_mismatch=1 detected=1
```

## Tabela

| caso | falha | learned b,a | bad | 1º bad em E | golden_mismatch | detected | previsão |
|---|---|---|---|---|---|---|---|
| 0 controle | nenhuma | 0, ff | 0 | — | 0 | 0 | passa limpo |
| (a) FAULT=1 | a3 stuck-at-0 | 0, **f7** (bit3=0) | 0 | — | 1 | **1** | muda coeficiente — confirmada, via golden, não via bad |
| (b) FAULT=2 | a5 removida (=0) | 0, **df** (bit5=0) | 0 | — | 1 | **1** | muda coeficiente — confirmada, via golden, não via bad |
| (c) FAULT=3 | f=parity^(a0&a1) | 0, ff | 1 | **3** | 0 | **1** | rejeita cedo — confirmada, em E=3 (pred 0, f 1) |
| (d) FAULT=4 | XNOR, golden só a_j | **1**, ff | 0 | — | 0 | **0** | NÃO detecta — confirmada (furo do golden) |
| (e) FAULT=5 | XNOR, golden b+a_j | **1**, ff | 0 | — | 1 | **1** | detecta — confirmada, via b |

## Observações

- (a)(b): a função continua afim, então o monitor não levanta `bad` — ele aprende o coeficiente errado (f7/df). A detecção vem só da comparação com o golden. Sem golden, passaria.
- **Correção (2026-12-10, Correção B):** a frase "nenhum dos dois sozinho pegaria todos" vale para o **golden de coeficientes** (o da Missão 2). O **golden direto**, que compara a saída esperada, detecta as 5 falhas sozinho e custa 3 LUTs + 1 FF (ver `results/corrections/CORRECTIONS_AB_SUMMARY.md`). O monitor não é o detector mais barato; é o classificador de estrutura — `monitor_bad=1` só no caso não-afim (c). Tabela de pares (golden, monitor): (0,0) limpo; (1,0) afim errada; (1,1) não-afim; (0,1) investigar se aparecer ao final.
- (c): os coeficientes aprendidos nas potências de 2 continuam ff, então o golden sozinho não detectaria; a detecção vem só do `bad`, em E=3. Nota: depois que `bad` sobe, o traço em `bist_f3.log` imprime todos os E restantes com bad=1 — é ruído de log, não novos eventos; o primeiro é E=3, capturado no próprio ciclo.
- (d)(e): mesmo CUT (XNOR8), mesmo `learned_b=1, learned_a=ff`, mesmo `bad=0`. Só muda o golden: sem f(0) não detecta; com f(0)+a_j detecta. É o furo do golden, agora medido em hardware simulado, não só em Python.
