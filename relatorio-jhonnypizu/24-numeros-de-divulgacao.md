# Números de divulgação — pacote B8/C1/C2/C5 (2026-12-15)

Frente desta rodada: transformar os quatro números que mais viajam do
relatório 10 (B8, C1, C2, C5) em **frases canônicas prontas para colar**,
cada uma com denominador, baseline e limite. Linhas primárias reconferidas
nesta rodada no clone (só leitura de texto; nada executado do repo).
`D/` = `enviar-copilot-github/criar arquivo completo/`.

Regra geral que sai dos quatro casos: **número sem denominador não é
resultado, é slogan.** Todo número abaixo só pode viajar junto da sua
frase canônica.

## 1. B8 — "89%": três afirmações diferentes com o mesmo número

Fatos do repo, reconferidos:

- "89% de economia real em AVR e Pico" [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:32]
- "89% mais rápida em chips sem FPU" [D/aplicações-das-equações-j-n-a-análise-e-potencial.html:271]
- "faixa 83,0–98,2% em 12 chips, 4 arquiteturas — o antigo ~89% não é mais
  usado como número único" [D/Relatorio_Consolidado_JNA.md:18]

Aritmética (nossa, verificável): economia de 89% do tempo = rodar em 11%
do tempo = **9,09× mais rápido**. "89% mais rápida" = 1,89× = economia de
**47,1%** do tempo. As duas frases diferem por ~4,8× e são usadas como
sinônimas; e o documento consolidado já aposentou o número único em favor
da faixa — citar 89% solto é voltar ao número aposentado.

**Frase canônica:** "Trocar a divisão por potência de 2 em float emulado
por shift inteiro economizou 83,0–98,2% do tempo dessa operação em 12
chips sem FPU (4 arquiteturas), segundo medição relatada no repo
[D/Relatorio_Consolidado_JNA.md:18]; o valor único antigo, ~89%, está
dentro da faixa e não deve ser citado sozinho, nem como '89% mais
rápida' (que significaria 1,89×, não 9,09×)."

Estatuto: faixa **relatada** no repo; não reverificada nesta rodada
(sem dado bruto por chip no documento citado).

## 2. C1 — o 89% migrando de unidade (energia, console, médico)

Fatos do repo, reconferidos:

- "reduzir o consumo de energia em até 89%" [D/aplicações-das-equações-j-n-a-análise-e-potencial.html:491-492]
- "melhorar o desempenho em até 89%" em consoles antigos [idem:561-562]
- cadeia até equipamentos médicos/bateria [idem:629-630,638-639]

Por que não viaja: o 89% é tempo de **uma operação**. O ganho do sistema
segue Amdahl: se a operação é fração `f` do tempo e fica 89% mais barata,
o sistema economiza `0,89·f` do tempo — f=10% → 8,9%; f=50% → 44,5%;
f=90% → 80,1%; só f=100% dá 89%. Energia ainda depende de sleep, rádio e
sensor; console, de GPU e do resto do frame; médico, de validação
clínica/regulatória. Nenhum benchmark nesses domínios consta nos
documentos citados — o número só mudou de unidade.

**Frase canônica:** "Se essa operação for f do tempo (ou da energia) do
sistema, a economia do sistema é no máximo 0,89·f; sem medir f no
aparelho concreto, não há número de energia/console/médico a anunciar —
há uma hipótese a testar."

## 3. C2 — "100% vs 81,3%" do filtro Leitura J.N.A

Fatos do repo, reconferidos: tabela em imagem sintética única (sombra
gradiente 200→90): global 81,3%, dither s4 89,6%, Leitura J.N.A 100,0%
[D/09-resposta-qwen-e-pedido-de-skills-20260910.md:77-83]; repetição sem
asterisco [:137]; o teste nas 9 imagens UV reais registrado como aberto
na linha seguinte [:87].

O que falta: "acerto" de quê (pixels? caracteres? palavras?), quantos, e
imagem gerada pelo próprio autor do filtro, com limiar desenhado para
aquele gradiente — 100% aí é quase tautológico como prova geral, embora
seja um bom sinal de prova de conceito.

**Frase canônica:** "Numa única imagem sintética com sombra 200→90, o
filtro Leitura J.N.A (limiar local por bloco 2^4) acertou 100,0% na
métrica do teste, contra 81,3% do limiar global e 89,6% do dither s4
[D/09-resposta-qwen-e-pedido-de-skills-20260910.md:77-83]; validação nas
9 imagens UV reais segue aberta [:87] — até lá, é prova de conceito, não
taxa de acerto do filtro."

## 4. C5 — Pack6 "economia de ~25% de banda"

Fatos do repo, reconferidos: "~25% de banda vs. ASCII de 8 bits"
[D/jna-comm/docs/especificacao_v1.0.md:105] e [D/jna-comm/docs/protocolo.md:29].
25% é só o payload ideal (6 vs 8 bits/caractere). No fio entram length,
num_chars, CRC, COBS e delimitador.

**Correção ao nosso relatório 10:** ele diz que o exemplo "OLA" vira
frame físico de 8 bytes; reconferindo, o frame listado é
`01 07 04 03 BE C8 40 5B 00` = **9 bytes** [D/jna-comm/docs/especificacao_v1.0.md:270]
— 3× o texto puro, não 25% menor. Overhead fixo do formato da
especificação: 6 bytes sobre o payload (length 2 + num_chars 1 + CRC 1 +
COBS 1 + delimitador 1, no exemplo). Conta nossa: frame ≈
`ceil(6n/8) + 6` bytes para n caracteres; contra ASCII puro (n bytes), o
primeiro ganho aparece em **n=28** (27 bytes no fio). Abaixo disso, o
formato custa banda — e compra integridade/ressincronização, que é o
argumento honesto (medido na Fase 1: mensagem de 19 caracteres = 19 bytes
no fio contra 20 do texto cru com `\n`; 64 caracteres = 52 contra 65 —
`fase1-telemetria/RESULTADO.md`, formato enxuto [n][pack6][crc], overhead
menor que o da especificação v1.0).

**Frase canônica:** "Pack6 reduz o payload textual em 25% (6 vs 8
bits/caractere); no fio, com o overhead do frame, só compensa em banda
acima de ~28 caracteres no formato da especificação v1.0 — mensagens
curtas saem maiores que ASCII puro e se justificam por CRC/COBS
(integridade e ressincronização), não por compressão."

## Resumo do pacote

| Número | Pode viajar como | Não pode viajar como |
|---|---|---|
| 89% | faixa 83,0–98,2% do tempo da operação, 12 chips, relatado | "89% mais rápida"; número único |
| 89% energia/console/médico | hipótese com Amdahl: no máximo 0,89·f | resultado medido nesses domínios |
| 100% Leitura J.N.A | prova de conceito, 1 imagem sintética, teste UV aberto | taxa de acerto geral do filtro |
| −25% Pack6 | payload; fio só ganha acima de ~28 chars (v1.0) | economia de banda em mensagem curta |

Nada aqui derruba as ideias; derruba só o número solto. Com denominador,
os quatro continuam defensáveis — e é isso que um auditor externo cobra
primeiro.
