# Missões 9 e 10 — previsor exato e remedição com k=19

Data: 2026-12-11 (madrugada). Origem: mensagem do Qwen-Mestre repassada por Jhonatan.
Regras: sem ponto flutuante no previsor; um circuito por vez, `ulimit -v 1048576`;
não rodar W que estoure 1 GiB. Missão 11 (página) e 12 (híbrido) em andamento
separadamente — ver final deste arquivo.

## Verificação prévia das afirmações do Qwen

Fórmula exata, conferida contra `ceil(D/k)−1` (contagem de dígitos exata via
`str(2**W-1)`, W=32..2^21, k=9 e k=19): **OK em todos**.

    big_k(W) = floor(W·log10(2)/k)

Constante: c = 32·log10(2)/9 = 1,07032887347…, f = {c} = 0,07032887347…
Bits de f (24): 0.000100100000000100010010
Regra periódica (1/14): 0.000100100100100100100100
1/14 − f = 0,0010997. Erro esperado (1/14−f)·2^j: j=10 → 1,13 (real +1);
j=13 → 9,01 (real +9). **Confere.**

eps_j (1 se {c·2^j} ≥ 0,5; big_{j+1} = 2·big_j + eps_j), k=9, j=0..16:
eps=1 em j=3, 6, 15 — ou seja, +1 reais em W=512, 4096, 2097152.
Bits b4, b7, b16 de f = 1. A regra periódica teria 1 também em b10, b13
(j=9, 12) — é ali que ela erra.

## Missão 9 — previsor big_k(W), dois modos

Referência: floor(W·a/k) com Decimal de 90 dígitos (a irracional, nunca
inteiro exato); amostra conferida também por contagem exata de dígitos.

(a) Ponto fixo: C = floor(2^P·a/k), big = (W·C)>>P.
    k=9 e k=19, P=64 e P=128, **todos os W de 32 a 2^20: 100% de acerto**.
(b) Recorrência Bresenham: F = frac(c)·2^P; a cada dobra, F dobra,
    eps = bit de topo de F (carry), big = 2·big + eps.
    k=9 e k=19, P=64 e P=128, j=0..15 (W=32·2^j até 2^20): **100% de acerto**.
    eps=1: k=9 → j=3,6,15; k=19 → j=0,7,8,9,12,14.

Previsão do Qwen (100% com P suficiente): **confirmada**, já com P=64.
Estado do previsor: O(P) bits, sem divisão, sem floating point.

## Missão 10 — remedição da Missão 7 com k=19 (limb 64 bits)

10^19 = 10000000000000000000 < 2^64 = 18446744073709551616: cabe num limb.
Métodos: (a) divisão por 10; (b) double dabble; (c) blocos 10^9;
(d) blocos 10^19. Contagem em limb-ops (divisão grande custa L limbs,
divisão pequena por 10 custa 1; total de pequenas = D).

| W | D | (a) divs,ops | (b) digit-ops,mem | (c) k=9 big,bigops,peq,total | (d) k=19 big,bigops,peq,total |
|---:|---:|---:|---:|---:|---:|
| 32 | 10 | 10, 10 | 320, 72 | 1, 1, 10, 11 | 0, 0, 10, **10** |
| 64 | 20 | 20, 20 | 1280, 144 | 2, 2, 20, 22 | 1, 1, 20, **21** |
| 128 | 39 | 39, 59 | 4992, 284 | 4, 7, 39, 46 | 2, 4, 39, **43** |
| 256 | 78 | 78, 195 | 19968, 568 | 8, 23, 78, 101 | 4, 13, 78, **91** |

Conclusão honesta — correção parcial da previsão do Qwen:
- k=19 **reduz o custo dos blocos em todo W** (11→10, 22→21, 46→43, 101→91).
- Mas **não muda o crossover**: em W=32 empata com (a) (10=10), em W=64
  ainda perde (21 vs 20). Blocos só vencem (a) a partir de W=128,
  como na Missão 7. A previsão "pode ganhar já em W=64" **não se confirmou**.
- Motivo: a parte pequena (D divisões por 10) domina nestes W; o ganho de
  k=19 está só nas divisões grandes. Assintoticamente (d)/(a) → 1/19
  contra (c)/(a) → 1/9.

## Estado das Missões 11 e 12

- Missão 11: **concluída**. Página irmã `pizu-bases.html` (espaço
  "PIZU em Bases", slug `pizu-em-bases`) criada e verificada
  (auditoria final limpa; valores conferidos: 110 em base 8 = 156₈;
  tabela de big divs k=9 bate com as Missões 9–10).
  Meta Mission 8 (goal_4100d4a4ae5f) fechada como concluída: a cena
  pedida existe na página irmã, já que simulador-saltos.html não
  existe no disco.
- Missão 12: **concluída** — ver seção abaixo.

## Missão 12 — conversor híbrido (divisor por 10^K + double dabble por bloco)

Arquivos: `hybrid_conv.v` (divisor restoring sequencial, 1 bit/ciclo,
reutiliza `double_dabble.v` da Missão 4 para cada bloco),
`tb_hybrid.v`, `run_m12.sh`. Yosys 0.33, synth_ice40, Icarus 12.0/vvp,
um circuito por vez, `ulimit -v 1048576`. Ferramentas voltaram sozinhas
após check 38 do `wait_tools.sh` (~12 min); VM tinha trocado ~00:26.

Bug encontrado e corrigido antes do relatório: blocos não extraídos
ficavam com lixo da conversão anterior (ex.: 987654321 saía como
1987654321; valores pequenos saíam com dígito X). Causa: registradores
de bloco não zerados no start. Correção: zera todos os blocos no start
e no reset. Após a correção: **30/30 PASS** (10 valores em cada uma das
3 configurações).

Síntese (SB_LUT4 / FFs totais / SB_CARRY):

| circuito | LUTs | FFs | CARRY |
|---|---:|---:|---:|
| dd puro W=32, NDIG=10 (baseline) | 1091 | 0 | 308 |
| híbrido W=16 K=3 DIV=1000 | 312 | 92 | 63 |
| híbrido W=32 K=3 DIV=1000 | 536 | 166 | 100 |
| híbrido W=32 K=9 DIV=10^9 | 1384 | 205 | 352 |

Referências: dd puro W=8/12/16 = 47/115/244 LUTs (Missão 4);
PIZU potências de 2 W=16 ≈ 23 LUTs (Missão 4).

Veredito — previsão do Qwen ("mais LUTs que PIZU pot2, menos que double
dabble puro para W grande?") **meio confirmada, meio refutada**:
- Mais LUTs que PIZU pot2: sim, sempre (312 e 536 vs ~23).
- Menos que double dabble puro: **só com K=3 e W grande**.
  W=32 K=3: 536 vs 1091 (0,49×) — vence por ~2×.
  W=16 K=3: 312 vs 244 (1,28×) — **perde**; o divisor custa mais do
  que economiza com 1 só divisão grande.
  W=32 K=9: 1384 vs 1091 (1,27×) — **perde**; dois blocos de 30 bits
  com double dabble custam mais do que o divisor economiza.
- O crossover do híbrido K=3 fica entre W=16 e W=32.
- Custo extra do híbrido: latência. É sequencial: W ciclos por divisão
  × nº de blocos (W=32 K=3: 4×32 = 128 ciclos; dd puro é 1 ciclo,
  combinacional, 0 FFs). Troca área por tempo.
- Tamanho do bloco decide: K=3 vence, K=9 perde — mesmo padrão das
  Missões 7 e 10 (o bloco certo depende do resto do sistema).
