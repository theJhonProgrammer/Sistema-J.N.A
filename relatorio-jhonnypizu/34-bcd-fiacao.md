# 34 — BCD→binário e ordem/fiação (missão ClaudeAI, 2026-12-30)

Estatuto: funcional MEDIDO; custo MEDIDO em ferramenta
(atraso estimado, não silício); veredito combinacional de
1 ciclo; heurística viva, não ótima. Scripts e dados em
`bcd-fiacao/`.

## Teste 1 — BCD→binário, 5 variantes
Exaustivo 000–999 e 0000–9999: 0 erros nas cinco (A *, B somas/
deslocamentos, C Horner, D odômetro, E double dabble invertido).
O odômetro está correto; perde em custo, não em correção.
iCE40 HX8K, entradas/saídas registradas, yosys 0.33,
nextpnr-ice40 0.6, 5 seeds para B×D:
3 dig: B 27 LUT/4,59 ns; D 31/6,75 ns média (6,52–7,08).
4 dig: B 55 LUT/6,46 ns média (6,26–6,82); D 56/7,71 (7,06–8,24).
B domina D em atraso em toda seed, sem sobreposição; área é
síntese determinística (seed não muda LUT), margem de 1 LUT
em 4 dig. D só vence C e E. Odômetro aposentado como
otimização de hardware, mantido como decomposição/pedagogia;
B é o baseline combinacional de 1 ciclo. E sequencial é outro
trade-off área×ciclos, não medido.

## Teste 2 — ordem e fiação (c17, c432)
Contador sobre entradas; nós de porta incl. internos por passo;
sem watts; semente 20261230; c17 exaustivo, c432 8×4096 mesmos
trechos; 300 aleatórias; heurística = menor influência
individual nos bits rápidos.
c17: original 1,90/pico5; heurística 1,77/pico6; mediana
aleatória 2,16; melhor aleatória 1,52.
c432: original 11,62/pico63; heurística 7,02/pico50; mediana
10,74; melhor aleatória 4,73.
Heurística supera a mediana (−18%, −35%) mas não é ótima:
melhor aleatória vence nos dois; gap ≈15%/33% é headroom das
interações não-afins (guloso por influência é ótimo no afim,
aproximado aqui). Pico do c17 piora: média×pico, eixos separados.
