# Missão 3 — Atividade por nó interno (checkpoint)

Nota de nome (2026-12-10): Jhonny PIZU é o agente; método PIZU é o algoritmo do Jhonatan.

Data: 2026-12-10. Icarus Verilog 12.0. Um circuito por vez, `ulimit -v 1048576`.
Arquivos: `ripple4.v`, `tb_activity.v` (neste diretório).

## Método

Somador ripple de 4 bits, estrutural, portas explícitas. X[8:0] = {A[3:0], B[3:0], Cin},
512 vetores, 511 passos entre consecutivos.
- Nós primários (5): S[3:0] + Cout.
- Nós internos contados (12): por full-adder, x1=a^b, a1=a&b, a2=x1&cin.
- A cada passo, conta quantos nós primários e quantos internos trocaram de valor.

Sobre o Verilator: `--coverage-toggle` dá agregado por sinal, não pico por passo.
Como a missão pede o pico de nós mudando no mesmo passo, a contagem foi feita
por traço (iverilog), como a própria missão permite. O modelo foi conferido
independentemente em Python (mesmos totais e picos, passo a passo).
Nota: `verilator --lint-only -Wall ripple4.v` dá só o aviso cosmético
DECLFILENAME (o arquivo chama-se ripple4.v e o primeiro módulo é `fa`);
não é erro de projeto e não afeta a simulação.

## Saída bruta

```
RESULT ACT ORDER=0 steps=511 total_prim=537 total_int=1166 total_all=1703 peak_prim=5 at_step=31 peak_int=9 at_step=272 peak_tot=9 at_step=31 peak_tot_prim=5 peak_tot_int=4
RESULT ACT ORDER=1 steps=511 total_prim=959 total_int=887 total_all=1846 peak_prim=5 at_step=21 peak_int=5 at_step=22 peak_tot=10 at_step=22 peak_tot_prim=5 peak_tot_int=5
```

## Tabela

| ordem | total primária | total interna | total | pico primária | pico interna | pico total |
|---|---|---|---|---|---|---|
| natural | 537 | **1166** | 1703 | 5 @ passo 31 | **9 @ passo 272** | 9 @ passo 31 (5+4) |
| Gray | **959** | 887 | 1846 | 5 @ passo 21 | 5 @ passo 22 | 10 @ passo 22 (5+5) |

## Vereditos

- **Interna > saída: confirmada na ordem natural** (1166 vs 537, ~2,2×),
  **refutada na ordem Gray nos totais** (887 vs 959 — a primária passa a interna).
  A previsão valia para a ordem natural, não em geral.
- **Pico interno não coincide com o pico da saída: confirmado nas duas.**
  Natural: pico interno no passo 272, pico da saída no 31. Gray: pico interno
  no 22, pico da saída no 21 (passos adjacentes, mas diferentes; o pico total
  fica no 22, com 5+5).
- **Gray não reduz a atividade total — aumenta:** 1846 vs 1703, apesar de mudar
  só 1 bit de entrada por passo (na natural, mudam ~2 por passo em média).
  O motivo medido é a ordem de visitação: em Gray, o bit que muda é com
  frequência um bit alto (A3/B3), e uma mudança de bit alto vira muitas
  transições na saída; na natural, a maioria dos passos muda só Cin e bits
  baixos. Ou seja: "mudar menos bits de entrada" não implica "menos transições" —
  depende de *quais* bits mudam. Isso estende o simulador, que só media a saída
  primária: medir só a saída esconderia tanto o pico interno (passo 272) quanto
  essa inversão em Gray.

## ADENDO (2026-12-10) — a explicação do Gray acima estava invertida; corrigida aqui

### Declarações

- **Mapeamento original (MAP=0):** X[8:0] = {A[3:0], B[3:0], Cin} com
  E0=Cin, E1=B0, E2=B1, E3=B2, E4=B3, E5=A0, E6=A1, E7=A2, E8=A3.
- **Gray:** refletido padrão, g(i) = i ^ (i>>1).
- **511 passos = 9 entradas**, Cin incluído (X tem 9 bits, 512 vetores).
- **"Interna" EXCLUI a saída:** INT = x1,a1,a2 por FA (12 nós); PRIM = S+Cout
  (5 nós). Os carries intermediários c1,c2,c3 são um terceiro conjunto,
  reportado separadamente (não entram em PRIM nem INT).
- **Fanout (pesos):** x1 alimenta xor2 e and2 (peso 2); a1/a2 alimentam or (1);
  S/Cout são saída (1); carry alimenta o cin do próximo FA, que alimenta xor2
  e and2 (2). Total ponderado = Σ PRIM×1 + Σ x1×2 + Σ (a1,a2)×1 + Σ carry×2.

### Correção: no Gray refletido, o bit BAIXO muda mais, não o alto

Flips por bit de E em 511 passos, Gray refletido: E0=256, E1=128, E2=64, E3=32,
E4=16, E5=8, E6=4, E7=2, E8=1. A frase "Gray muda bit alto frequentemente"
está errada — e a atribuição por bit (Gray, onde cada passo muda exatamente
1 bit, então a atribuição é limpa) mostra o contrário do que eu disse:

| bit de E (MAP=0) | flips em Gray | toggles médios (prim+int) por flip desse bit |
|---|---:|---:|
| E0 = Cin | 256 | 2,88 |
| E1 = B0 | 128 | **4,88** |
| E2 = B1 | 64 | 4,25 |
| E3 = B2 | 32 | 4,00 |
| E4 = B3 | 16 | 3,50 |
| E5–E8 = A0–A3 | 8, 4, 2, 1 | 2,00 cada |

Os flips mais frequentes em Gray são os bits **baixos** (Cin, B0), e o flip
isolado mais caro é o de B0 (4,88 toggles) — porque um bit baixo isolado
propaga pela cadeia de carry. Os bits altos custam só 2,00 por flip.

### Atividade por flip de entrada

Flips de entrada medidos no testbench (não só no Python): natural 1013,
Gray 511. Totais (prim+int, 17 nós):

| ordem | total | flips | total por flip |
|---|---:|---:|---:|
| natural | 1703 | 1013 | **1,68** |
| Gray | 1846 | 511 | **3,61** |

Gray muda metade dos bits, mas cada mudança custa ~2,1× mais. Isso é métrica
de **influência**, não de ordem: em Gray cada flip é isolado e paga a
propagação completa; na natural, vários flips de entrada acontecem no mesmo
passo e compartilham os toggles resultantes (um nó troca uma vez só, mesmo
que 3 entradas mudem). Com peso por fanout, o ranking inverte: MAP=0 ponderado
natural 3043 vs Gray 2901 — os toggles extras do Gray são maioria saída
(peso 1), enquanto a natural tem mais toggles de x1 e carry (peso 2).

### Sweep de pinout (tb_activity2.v, ripple4.v com saída CARRY)

| mapa | natural prim/int/carry/total/pond. | Gray prim/int/carry/total/pond. |
|---|---|---|
| 0 orig | 537 / 1166 / 445 / 1703 / 3043 | 959 / 887 / 400 / 1846 / 2901 |
| 1 identity (E0=A0…E8=Cin) | 1013 / 1980 / 557 / 2993 / 5007 | 949 / 1230 / 372 / 2179 / 3433 |
| 2 reverse (E0=Cin, E1=B3…E8=A0) | 1289 / 1342 / 509 / 2631 / 4099 | **907 / 755 / 294 / 1662 / 2505** |
| 3 interleave (E0=A0, E1=B0…) | 649 / 1028 / 445 / 1677 / 2907 | 1011 / 1298 / 448 / 2309 / 3715 |

Picos por mapa (prim/int): orig nat 5@31 / 9@272, Gray 5@21 / 5@22;
identity nat 5@31 / 12@504, Gray 5@21 / 5@21; reverse nat 5@31 / 12@496,
Gray 5@21 / 5@432; interleave nat 5@87 / 6@192, Gray 5@69 / 5@69.
Os 8 resultados foram reproduzidos exatamente por um modelo independente em
Python (prim, int, carry, ponderado, picos e passos). Logs `act_m<MAP>_<ord>.log`.

**Pinout decide:** inverter o mapeamento derruba a atividade total em Gray
de 1846 (orig) para 1662 (reverse), a menor de todas — e em identity o Gray
já era mais barato que o natural (2179 vs 2993). Não há "Gray é mais caro"
nem "Gray é mais barato" em geral; há um par (ordem, pinout).

### Pico, média e alinhamento (MAP=0)

| ordem | média interna | pico interna | pico/média | média saída | pico saída | pico/média |
|---|---:|---:|---:|---:|---:|---:|
| natural | 2,28 | 9 | 3,94 | 1,05 | 5 | 4,76 |
| Gray | 1,74 | 5 | 2,88 | 1,88 | 5 | 2,66 |

**Gray suaviza o pico, mas aumenta a média.** Distância entre picos:
natural 272−31 = **241 passos**; Gray 22−21 = **1 passo**.
Medir só a saída perde o pico interno na ordem natural; na Gray eles quase
coincidem.

### Reconciliação com o simulador

O simulador diz que uma **ordem que preserva localidade** reduz atividade na
aritmética. Isso não é "Gray reduz atividade". Gray reduz flips de entrada e
o pico interno aqui, mas pode aumentar a atividade de saída — depende do
pinout. A largura do botão diz o quanto é possível mudar, não qual ordem é
melhor. Não generalizar "Gray reduz atividade".

## FECHAMENTO COM MECANISMO (2026-12-10, tb_activity3.v — tudo conferido por modelo Python independente, exato)

**Headline: pinout e peso decidem; a ordem pode ajudar ou atrapalhar conforme
o mapeamento; o mínimo medido foi reverse+Gray. Não existe "Gray melhor" sem
(pinout, modelo de peso, métrica).**

### 1. Vetor de custo isolado

Custo médio por flip isolado (toggles, média sobre os 512 estados, cada par
contado 2× — média inalterada). Simétrico em A/B, como esperado: o bit baixo
custa mais, porque um flip isolado de bit baixo propaga pela cadeia de carry.

| entrada | prim | int | carry | tot17 (prim+int) | ponderado |
|---|---:|---:|---:|---:|---:|
| Cin | 1,938 | 0,938 | 0,875 | **2,875** | 4,625 |
| B0 / A0 | 1,938 | 2,438 | 0,875 | **4,375** | 7,125 |
| B1 / A1 | 1,875 | 2,375 | 0,750 | **4,250** | 6,750 |
| B2 / A2 | 1,750 | 2,250 | 0,500 | **4,000** | 6,000 |
| B3 / A3 | 1,500 | 2,000 | 0,000 | **3,500** | 4,500 |

### 2. Atribuição exata em Gray (tot17 por entrada, por mapa)

Em Gray cada passo vira 1 bit, então a atribuição é exata (soma = total do mapa).

| entrada | orig | identity | reverse | interleave |
|---|---:|---:|---:|---:|
| Cin | 736 | 1 | 736 | 1 |
| B0 | 624 | 62 | 62 | 624 |
| B1 | 272 | 30 | 128 | 176 |
| B2 | 128 | 8 | 248 | 40 |
| B3 | 56 | 4 | 456 | 8 |
| A0 | 16 | 1120 | 2 | 1120 |
| A1 | 8 | 576 | 4 | 272 |
| A2 | 4 | 264 | 8 | 56 |
| A3 | 2 | 114 | 18 | 12 |
| **total** | **1846** | **2179** | **1662** | **2309** |

### 3. Regra do rearranjo — confirmada em circuito não-afim

Total previsto em Gray = Σ custo(entrada em E_j) · 2^{8−j}, com flips
256,128,64,32,16,8,4,2,1. Ótimo previsto (custos desc × flips asc): **1664,1**;
pior previsto: 2207,9.

| mapa | previsto | medido | erro | Gray/natural |
|---|---:|---:|---:|---:|
| orig | 1815,5 | 1846 | +1,7% | 1,08 |
| identity | 2161,9 | 2179 | +0,8% | 0,73 |
| reverse | 1702,9 | 1662 | −2,4% | **0,63** |
| interleave | 2207,9 | 2309 | +4,6% | 1,38 |

O ranking previsto é igual ao medido, e o mínimo medido (reverse+Gray, 1662)
está a 0,1% do ótimo previsto pelo rearranjo (1664,1) — o reverse já é quase
o mapeamento ótimo, mesmo sem ser exatamente a atribuição do rearranjo
(o reverse põe B0, custo 4,375, em E4/16 flips, não em E7/2 flips; a
diferença some porque os custos por estado variam em torno da média).
É a mesma regra do pinout derivada para cones afins, agora medida num
somador não-afim.

Pinout é alavanca maior que ordem: natural varia 1677–2993 (**1,78×**),
Gray varia 1662–2309 (**1,39×**). O mínimo global é reverse+Gray = 1662,
mas o melhor natural é interleave = 1677 — **diferença de 15 toggles, 0,9%**.
O ganho grande está em não usar o pinout errado.

### 4. Cancelamento na natural — medido, não só hipótese

Previsto do passo = soma dos custos isolados médios dos bits que mudaram;
real = toggles do passo. Razão agregada = Σ real / Σ previsto.

| mapa | razão agregada | bins (<0,5 / 0,5–0,9 / 0,9–1,1 / >1,1) |
|---|---:|---|
| orig | **0,474** | 383 / 0 / 64 / 64 |
| identity | 0,698 | 177 / 92 / 164 / 78 |
| reverse | 0,781 | 184 / 131 / 112 / 84 |
| interleave | **0,383** | 319 / 0 / 128 / 64 |

Média < 1 em todos os mapas: na natural, vários flips no mesmo passo se
sobrepõem e se cancelam (ex.: inverter Cin e B0 juntos pode deixar sum0
inalterado — cancelamento XOR). Em Gray a razão fica ~1 (0,976–1,046),
porque cada passo vira 1 bit só — o custo isolado médio prevê bem o passo.
Isso explica 1,68 vs 3,61 por flip: Gray paga a propagação inteira por flip;
a natural divide o custo entre flips simultâneos. Em orig e interleave a
distribuição é bimodal (bin do meio vazio): o passo ou é fortemente
subaditivo, ou ~1, quase nada no meio.

### 5. Declarações

- **"Interna" EXCLUI a saída:** INT = x1,a1,a2 por FA (12 nós); PRIM = S+Cout
  (5 nós); CARRY = c1,c2,c3, conjunto separado (3 nós).
- **Modelo de peso por fanout:** w = prim×1 + x1×2 + (a1,a2)×1 + carry×2.
  x1 alimenta xor2 e and2 (2); carry alimenta o cin do próximo FA (2);
  a1/a2 alimentam or (1); saída primária (1). Fanout é proxy de carga, não
  capacitância medida — "não é potência em watts". A escolha do peso muda o
  sinal: sem peso (orig) Gray pior (1846 vs 1703); com fanout Gray melhor
  (2901 vs 3043). Headline honesto: depende de (pinout, peso, métrica).
- **Pico/média por mapa e por peso** (média = total/511; pico_w = pico do
  total ponderado por passo):

| mapa | ordem | média prim/int/w | pico prim/int/w |
|---|---|---|---|
| orig | natural | 1,05 / 2,28 / 5,96 | 5@31 / 9@272 / 19@272 |
| orig | Gray | 1,88 / 1,74 / 5,68 | 5@21 / 5@22 / 17@22 |
| identity | natural | 1,98 / 3,88 / 9,80 | 5@31 / 12@504 / 20@152 |
| identity | Gray | 1,86 / 2,41 / 6,72 | 5@21 / 5@21 / 17@21 |
| reverse | natural | 2,52 / 2,63 / 8,02 | 5@31 / 12@496 / 19@272 |
| reverse | Gray | 1,78 / 1,48 / 4,90 | 5@21 / 5@432 / 17@432 |
| interleave | natural | 1,27 / 2,01 / 5,69 | 5@87 / 6@192 / 17@87 |
| interleave | Gray | 1,98 / 2,54 / 7,27 | 5@69 / 5@69 / 17@69 |
