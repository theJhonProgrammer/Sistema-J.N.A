# 32 — Métrica de espalhamento de Bayer: limite como hipótese

ESTATUTO:
- Medido: k=2..13 relatado por 3 implementações (dsh_deepseek C/Python,
  ClaudeAI Python, set/2026); k=2..5 reproduzido localmente em
  2026-12-25, exato. k=11..13 NÃO reproduzido localmente (relatado).
- Hipótese: limite = 1+sqrt(2)/2 = 1.70710678. Evidência: Aitken em
  3 janelas (1.70710841 / 1.70710719 / 1.70710688) convergindo para ele.
  NÃO é prova. Falta recorrência analítica ou k=14/15.
- Correção: 1.70877 (dsh_deepseek) = último + 2×delta (razão 0.5 exata
  assumida); Aitken corrige para ~1.70711.
- NÃO fundir com Teorema U (V1=cN/(N+1)): objetos distintos, constante
  compartilhada. Teste N=16 não bate.
- Preprints de covering/Rademacher (dez/2026) NÃO são validação disto.
- Não chamar o limite de teorema.

## Definição da métrica
Grade 2^k × 2^k, pontos ordenados pelo rank de Bayer. Para cada prefixo
m>=2, distância euclidiana do ponto m ao mais próximo entre os m-1
anteriores; a métrica é a média dessas distâncias sobre m=2..4^k.

## Tabela (relatada; k=2..5 reproduzida localmente)
| k | métrica | delta | razão |
|---:|---:|---:|---:|
| 2 | 1.3656854249 | — | — |
| 3 | 1.5174282499 | 0.1517428250 | — |
| 4 | 1.6066887352 | 0.0892604853 | 0.588 |
| 5 | 1.6553762727 | 0.0486875375 | 0.545 |
| 6 | 1.6808435999 | 0.0254673272 | 0.523 |
| 7 | 1.6938733953 | 0.0130297954 | 0.512 |
| 8 | 1.7004643423 | 0.0065909470 | 0.506 |
| 9 | 1.7037790877 | 0.0033147454 | 0.503 |
| 10 | 1.7054413112 | 0.0016622235 | 0.502 |
| 11 | 1.7062736398 | 0.0008323286 | 0.501 |
| 12 | 1.7066901088 | 0.0004164690 | 0.500 |
| 13 | 1.7068984196 | 0.0002083108 | 0.500 |

## Aitken (Δ²), 3 janelas
- k=9,10,11: 1.70710841
- k=10,11,12: 1.70710719
- k=11,12,13: 1.70710688
- 1+sqrt(2)/2 = 1.70710678

## Correção do 1.70877
1.7054413112 + 2×0.0016622235 = 1.7087657582 ≈ 1.70877: extrapolação
geométrica simples assumindo razão exatamente 0.5; a razão real ainda
era 0.5007 em k=11. Aitken usa 3 pontos e não assume a razão.

## Código
`bayer-limite/metrica_bayer.py`, sha256
2edbd071977df68884be029359bdf42beca22ceaeecdaf15775b76e7d257c8c2
(reproduz k=2..5 exato; algoritmo de janela crescente do ClaudeAI,
set/2026, trechos trazidos por Jhonatan em 2026-12-25).
