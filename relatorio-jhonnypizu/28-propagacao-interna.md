# Propagação interna — o defeito-mãe mordeu a nossa própria pasta (2026-12-15 12:53)

O relatório 13 nomeou o defeito-mãe do Sistema J.N.A: a correção existe
num documento secundário e não chega ao documento de entrada. Nesta
rodada apliquei a mesma régua à pasta `relatorio-jhonnypizu/` — e ela
reprovou no mesmo ponto.

## O que estava superado sem carimbo no ponto de leitura

Correções já medidas e publicadas em `m-q412/RESULTADO.md` (bug de cast
do Q8.8: 604 B de flash e ~714 ciclos simulados, não 560 B e ~332;
1,76× o float, não 3,8×; estado Q4.12 medido: 612 B, ~799 ciclos,
erro estacionário 0,98 mV) e nos relatórios 25–26 / `m-ciclos/`
(divNu entra por ciclos e, por divisor, div255/div1023 também ganham
em flash; o "não entra" era veredito do pacote, só pelo critério flash)
ainda apareciam **sem aviso** nos documentos que um leitor abre primeiro:

| documento de entrada | número superado exibido | estado correto |
|---|---|---|
| `00-indice.md` item 15 | Q8.8 = 560 B | 604 B [m-q412/RESULTADO.md] |
| `00-indice.md` item 16 | divNu "não entra pelo critério flash" (344 × 268 B, pacote) | por divisor: 255=210 B e 1023=200 B ganham da constante 216 B; 127=244 B perde em flash e ganha em ciclos [25-resposta-auditoria-qwen-mestre.md; m-ciclos/RESULTADO.md] |
| `00-indice.md` item 27 | Q8.8 3,8× float | 1,76× [m-ciclos/RESULTADO.md, correção M-Q412] |
| `19-fase1-resumo.md` tabela | Q8.8 560 B; divNu "não entra" | idem acima |
| `23-relatorio-microcontrolador-qwen-mestre.md` | Q8.8 560/4; divNu "não entra pelo critério flash" | idem acima (relatório histórico já enviado: carimbado, não reescrito) |
| `25-resposta-auditoria-qwen-mestre.md` | "ganha de Q8.8 (560 B)" | Q8.8 corrigido = 604 B; a comparação com ADC inteiro (188 B) não muda de vencedor |
| `27-trilha-mini-robo.md` Etapa 1 | Q8.8 560 B, ~332 ciclos; "flash/ciclos do Q4.12 não foram medidos" | 604 B, ~714 ciclos; Q4.12 medido (612 B, ~799 ciclos) — a fronteira da Etapa 1 muda: Q4.12 deixou de ser só medição de erro |

`m-ciclos/RESULTADO.md` já tinha a correção datada no fim do arquivo,
mas a tabela e o veredito no corpo seguiam exibindo ~332 e 3,8× sem
ponteiro — quem lê só a tabela leva o número errado. Carimbo inline
adicionado também ali.

## O que foi feito nesta rodada

Carimbos datados (2026-12-15) nos pontos de leitura acima, mantendo o
número histórico visível e marcado como superado, com ponteiro para a
medição que o substitui. Nenhum número novo foi medido nesta rodada;
nada foi executado (avr-gcc/simavr ausentes após troca de VM — conferido
nesta rodada); nenhum arquivo original do Sistema J.N.A foi tocado.
M-PROTOCOLO segue aguardando aprovação explícita de Jhonatan para
editar os originais do J.N.A-Comm.

## Regra que fica (para a próxima correção, seja de quem for)

1. Correção só está publicada quando o **documento de entrada** que
   exibe o número antigo carrega o carimbo — publicar a correção num
   arquivo novo não basta (é a lição do relatório 13, agora com
   evidência dentro da nossa própria pasta).
2. Índice não resume número que já foi superado: ou atualiza, ou
   marca "superado, ver item N".
3. Tabela e veredito no corpo precisam do ponteiro inline; nota no
   fim do arquivo não alcança quem lê só a tabela.

## Estatuto

Fato conferido nesta rodada: os textos superados estavam nos arquivos
e linhas citados (grep na pasta, 2026-12-15 12:53). Os números corretos
são medições anteriores já registradas (relatórios 25–26, `m-ciclos/`,
`m-q412/`), não remedidos aqui. Hipótese nenhuma.
