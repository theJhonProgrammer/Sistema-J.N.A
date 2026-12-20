# Pre-registro — reprodução independente ISCAS85 + cruzamento Yosys
Data: 2026-12-06, antes de medir qualquer cone ISCAS85
Autor: Jhonny PIZU, a partir da especificação do Jhonatan. Não usa código do DSH.
Nota de nome (2026-12-10): Jhonny PIZU é o agente; método PIZU é o algoritmo de conversão por paridade/LSB do Jhonatan. "Jhonny" deriva de Jhonatan.

## FASE 0 — declarado antes de medir

- Yosys: `Yosys 0.33 (git sha1 2584903a060)` — verificado por `yosys -V` em 2026-12-06
- Icarus Verilog: `Icarus Verilog version 12.0 (stable) ()` — verificado por `iverilog -V` em 2026-12-06
- Script de síntese: `synth_ice40 -top top; stat`, contar `SB_LUT4`
- Convenção de bits: x_0 = LSB do índice E. E = 0..2^n-1 em ordem natural.
  Suporte ordenado pela ordem de declaração INPUT no .bench, preservada.
  Bit j de E corresponde ao j-ésimo input do suporte.
- Unidade de contagem: cone de nó (não saída primária).
  Nó = saída de uma porta (gate) no .bench. Inputs primários não são nós.
  Um cone é o nó + todo o seu fanin transitivo.
- Suporte = entradas primárias de que o cone depende (tamanho = |suporte|).
- Só entram cones com suporte <= 16.
- Um cone por vez, tabela liberada antes do próximo cone, `ulimit -v 1048576`.
- Monitor afim por coeficientes: guardar f(0) E a_j, onde a_j = f(e_j) XOR f(0),
  e_j = vetor unitário da j-ésima entrada do suporte.
  Afim se, para todo E, f(E) == f(0) XOR XOR_j a_j * bit_j(E).
  Passos até rejeição = número de E testados até o primeiro mismatch (E+1),
  ou 2^suporte se afim (nenhuma rejeição).
- Maximais afins: cone afim que NÃO é sub-cone estrito de outro cone afim.
  Sub-cone: nó A está no fanin transitivo (estrito) do nó B.
  Colapsar sub-cones de outro afim.

## ÂNCORAS DE SANITY (pré-registradas)

- c432  -> afins < 50% dos cones
- c6288 -> afins < 5%
- c1908 -> afins > 40%
- Se qualquer âncora for violada, PARAR e reportar.
- Suspeita principal: ordem de bits invertida.

Percentual = afins / total de cones com suporte <= 16, por circuito.

## FASE 1 — lista

O pedido diz "10 .bench", mas lista 11 nomes:
c17 c432 c499 c880 c1355 c1908 c2670 c3540 c5315 c6288 c7552
Serão baixados os 11, da fonte:
sportlab.usc.edu/~msabrishami/files/bench/<nome>.bench
Salvar em /home/hatch/pizu/bench/, registrar sha256 de cada arquivo.

## FASE 4 — cruzamento Yosys, pareado (pré-registrado)

- Todos os maximais afins com suporte >= 8.
- Amostra de não-afins com o MESMO suporte e 1 saída:
  AMOSTRA DETERMINÍSTICA por ordem do .bench — os 5 primeiros
  não-afins em ordem do .bench por circuito+suporte, ou todos se
  houver menos de 5. NÃO é amostra aleatória; não há seed.
  Não escolher por SB_LUT4.
  (Correção de rótulo 2026-12-06: declarar explicitamente
  determinística, sem misturar com "aleatória".)
- Para cada cone: gerar Verilog a partir das portas originais do cone
  (não a partir da tabela-verdade), módulo `top` com entradas = suporte,
  saída = nó do cone, 1 saída. Depois `synth_ice40 -top top; stat`.
- Reportar por suporte, com mediana e faixa (min-max).
- Declarar versão do Yosys e script (acima).

## FASE 5 — experimento LUT (pré-registrado)

n=8, 1 saída:
- parity8: y = ^a
- parity8 ^ (a0&a1) ^ (a2&a3) — não-linearidade em 4 bits
- parity8 ^ (a0&a4) ^ (a2&a6) — não-linearidade espalhada
Previsão pré-registrada: a confinada em <=4 bits custa o mesmo que parity8;
a espalhada custa mais. Reportar SB_LUT4 dos três.

## FASE 5b — união do suporte não-linear (registrado antes de medir, 2026-12-06)

n=8, 1 saída, synth_ice40:
- parity8
- parity8 ^ (a0&a4) ^ (a2&a6) — união 4
- parity8 ^ (a0&a4) ^ (a1&a5) ^ (a2&a6) — união 6
- parity8 ^ (a0&a4) ^ (a1&a5) ^ (a2&a6) ^ (a3&a7) — união 8
Previsão refinada: união 4 → 3; união 6/8 → pode custar mais.
Se união 8 ainda der 3, o mecanismo é outro; reportar sem forçar.

## Correções 2026-12-06 (após a cadeia, antes da FASE 5b)

- Total de cones: 9856 (errado) → 9906 (correto, soma das linhas conferida).
  6+45+120+230+336+681+924+1042+2012+1418+3092 = 9906.
- Porcentagem afins: 16.75% (errada) → 16.7% (correta, aproximada).
  1651/9906 = 1/6 = 0.166666... ≈ 16.7% (não truncar em 16.66%;
  correção 2026-12-06).
- Amostra não-afim: rótulo corrigido para determinística por ordem
  do .bench, sem seed, sem misturar com aleatória. n por suporte:
  suporte 8: n=20; suporte 9: n=10; suporte 10: n=15.
  A ordem do .bench agrupa nós relacionados, então a amostra é
  agrupada, não independente.
- Afinidade NÃO é vulnerabilidade em ECC/CRC; é o objetivo do bloco.
  Só é alarme onde o bloco deveria ser não-linear.
- Furo do golden: é sobre coeficientes sem f(0), não sobre
  "só olhar entrada". Parity e XNOR têm os mesmos a_j e diferem
  só em f(0).
- FASE 5c adicionada (2026-12-06): ambos os contraexemplos deram
  SB_LUT4 4, previsão > 3 confirmada.

## Regras

- Um circuito/cone por vez, memória liberada entre eles.
- Nada de hyp/mem_ctrl/multiplier/log2/sqrt.
- Nada de EPFL ainda.
- Salvar tudo em /home/hatch/pizu/results/ com checkpoint.
- Se a VM trocar, rodar setup.sh e continuar do checkpoint.
- Não subir arquivos não publicados.
