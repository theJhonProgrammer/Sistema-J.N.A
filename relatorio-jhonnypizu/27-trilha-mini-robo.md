# 27 · Trilha do mini robô — das peças medidas ao robô, sem pular fronteira

Rodada 2026-12-15 06:53. Fecha a frente sugerida no relatório 24
("trilha de leitura do mini robô"): transforma os relatórios 05, 12,
19, 22, 26 e M-CICLOS numa sequência única de construção, em que cada
etapa só entra com a peça já medida, o critério de aceite declarado e
o que **não** fazer. Estatuto: medição nossa já registrada
[arquivo:linha] · fato do repo citado nos relatórios · hipótese nossa,
marcada. Nada foi executado, comprado ou ligado nesta rodada.

Regra que organiza a trilha (a assinatura do projeto, relatório 22):
cortar em potência de 2, declarar a fronteira, conferir os dois lados
[22-fase2-resumo.md:23-26]. Cada etapa abaixo declara a fronteira
antes de gastar flash, ciclo ou fio.

## Etapa 0 — Aprender com verificação (antes de qualquer placa)

- **Fato:** o material didático do repo tem dupla voz e metáforas com
  mecanismo, mas "quase não há prática avaliável: sem missões
  graduadas, quiz ou critério de domínio" [05-ensino-e-pedagogia.md:30-32].
- **Trilha:** cada etapa abaixo vira uma missão curta com resposta
  verificável (tabela-verdade, conta de divisor, leitura de sensor
  esperada) antes de virar fiação. É o buraco do relatório 05
  preenchido pela própria ordem de construção.
- **Aceite:** Jhonatan prevê o resultado antes de medir; divergência
  vira registro, não vergonha — erro como conteúdo já é o método do
  repo [05-ensino-e-pedagogia.md:24-27].

## Etapa 1 — Sensor sem float: Q8.8 para ler, estado mais largo para filtrar

- **Medição (corrigida 2026-12-15, ver `28-propagacao-interna.md`):**
  Q8.8 = 604 B de flash contra 1200 B do float no ATmega328P, erro
  ≤ 0,5 LSB; em ciclos simulados, ~714 contra ~1254 do float
  (1,76×; os 560 B / ~332 / 3,8× originais eram artefato do bug de
  cast corrigido em `m-q412/RESULTADO.md`).
- **Fronteira declarada:** filtro com estado Q8.8 para a 15,62 mV do
  alvo; estado Q4.12 termina a 0,98 mV, dentro de 1 LSB do ADC, e o
  custo no alvo foi medido depois desta trilha: 612 B de flash,
  ~799 ciclos simulados (`m-q412/RESULTADO.md`)
  [26-resposta2-auditoria-qwen-mestre.md:19-26]. ADC inteiro é o mais
  rápido (~20 ciclos simulados) com deadband de até 7 códigos
  [26-resposta2-auditoria-qwen-mestre.md:9-15; m-ciclos/RESULTADO.md:41].
- **Aceite:** escolher pelo orçamento de erro declarado (deadband
  aceitável ou não), não pelo menor número de ciclos sozinho.
- **Não fazer:** promover Q4.12 a "solução" sem o orçamento de erro
  declarado; custo medido (612 B, ~799 ciclos) não dispensa o aceite.

## Etapa 2 — Divisão por constante do sensor: divNu entra por ciclos

- **Medição:** div255/div127/div1023 exaustivo 0 falhas; em ciclos
  simulados 14/38/18 contra ~203 da divisão por constante do
  compilador [m-ciclos/RESULTADO.md:44-46]. Em flash, div127 perde
  (244 × 216 B) e entra só onde ciclo importa, preço declarado
  [m-ciclos/RESULTADO.md:57-58].
- **Aceite:** usar divNu onde a divisão roda no laço do sensor;
  divisão rara pode ficar com o compilador.
- **Não fazer:** citar o veredito antigo "divNu não entra" do
  relatório 19 [19-fase1-resumo.md:11] sem o M-CICLOS ao lado — ele
  era só flash, e a auditoria corrigiu a régua, não a peça.

## Etapa 3 — Telemetria entre placas: confiabilidade, não compressão

- **Medição:** JCTM [5|1|4] detectou 32768/32768 flips de 1 bit e
  custa 474 B de flash [19-fase1-resumo.md:13]; Pack6 custa 2,1× os
  ciclos do raw+CRC por frame curto (4644 × 2172 simulados)
  [m-ciclos/RESULTADO.md:66-68] e só economiza fio de forma relevante
  em mensagem longa [26-resposta2-auditoria-qwen-mestre.md:30-38].
- **Trilha:** telemetria curta do robô = raw+CRC ou JCTM (integridade
  e ressincronização); Pack6 fica para log longo em enlace lento.
  Double dabble em software perde em ciclos para ultoa
  (11014 × 3212 simulados) [m-ciclos/RESULTADO.md:61-65] — display
  decimal é ultoa+pad no Uno, ou o periférico da Fase 2 se um dia
  houver FPGA (150 LUTs/112 FF com interface) [22-fase2-resumo.md:9].
- **Não fazer:** vender Pack6 como economia geral; o cenário dele é
  estreito e declarado.

## Etapa 4 — Fiação segura antes do primeiro motor

- **Fato:** o README de montagem manda ligar TX do Uno (5V) direto no
  ESP32 (3,3V) sem divisor, contra a própria especificação
  [12-plano-correcao-hardware.md:22-26]. Regra permanente de bancada:
  saída de 5V nunca entra direto em pino de 3,3V; divisor 1kΩ+2kΩ
  entrega 3,33V [12-plano-correcao-hardware.md:27-29].
- **Fato:** o teto COBS real é ~164 caracteres, não os 255 prometidos,
  e corrigir buffer sem corrigir o `>=` só troca o teto
  [12-plano-correcao-hardware.md:66-69]. Para telemetria do robô, a
  hipótese do relatório 12 é rebaixar a especificação ao teto real e
  sobrar RAM [12-plano-correcao-hardware.md:73-77].
- **Aceite:** medir o TX com multímetro e registrar antes de ligar;
  teste de borda do frame no teto, teto+1 e truncado
  [12-plano-correcao-hardware.md:78-81].
- **Não fazer:** tratar "pronto para produção" como fato — ruído de
  motor, outros MCUs e operação >24h constam como não testados, e o
  cenário do robô é exatamente o não testado
  [12-plano-correcao-hardware.md:107-112].

## Etapa 5 — O que a trilha deliberadamente não promete

- Nenhuma medição aqui é de hardware físico: flash é compilação para
  o alvo, ciclos são simulados com simavr calibrado, não silício
  [m-ciclos/RESULTADO.md:70-72]. Placa real, compra e fiação são
  decisão de Jhonatan [22-fase2-resumo.md:30-32].
- Contexto dele (não do repo): sem PC, só celular Android — a etapa
  de gravar firmware no Uno é um gargalo prático a resolver antes da
  compra, não depois. Hipótese nossa: simulador no celular cobre as
  Etapas 0–2 inteiras; a Etapa 4 é a primeira que exige bancada.
- Fase 3 (microcontrolador próprio) não é o próximo passo automático
  [22-fase2-resumo.md:28-30]; o próximo passo do robô é placa real com
  divisor — ou, antes dela, medir o Q4.12 que a Etapa 1 deixou aberto.

## Achado da rodada

A trilha inteira já estava medida; o que faltava era a ordem com as
fronteiras juntas. Postas em sequência, as peças contam uma história
só: o robô não precisa de float (Etapa 1), não precisa de divisão
cara (Etapa 2), não precisa de compressão (Etapa 3) — precisa de
integridade declarada e de um divisor de tensão (Etapas 3–4). O item
mais barato da lista é o que protege o mais caro: 2 resistores antes
do primeiro motor.

> [Carimbo 2026-12-20] Flash do divNu condicionado: isolado ganha 4/14 B; dois divisores juntos perdem 16 B (rotina __udivmodhi4 compartilhada). Ver fase1-divnu/incremental/.
