# Relatório final — missão relatorio-jhonnypizu (2026-12-15, encerramento)

Missão encomendada por Jhonatan em 2026-12-14: ler o Sistema-J.N.A,
publicar relatórios por assunto nesta pasta, com rascunho sempre no
GitHub, até 2026-12-15 15:00 America/Sao_Paulo. Esta rodada final
(agendada para depois do prazo) publica o que faltava — inclusive a
rodada das 12:53, cujo push falhou — e encerra a missão. Nenhum número
novo foi medido nesta rodada; tudo abaixo é síntese de medições e
leituras já registradas nesta pasta.

## O que foi entregue

- Leitura e mapa: relatórios 01–08 por assunto, 10 (34 erros/
  contradições/sem-prova), 11 (sumário dos 150 arquivos), 12 (plano
  dos 6 itens que bloqueiam hardware), 13 (propagação de correções),
  24 (números de divulgação com denominador).
- Veredito central [00-indice.md]: não há teorema novo demonstrado;
  há um programa próprio coerente em torno do corte em potências de
  2, e o ativo mais forte é o método de auditoria que pega os
  próprios erros e os registra. Prior art não foi vendido como
  novidade [08-prior-art-e-limites.md].
- Arquitetura híbrida Uno + J.N.A [14-arquitetura-hibrida-uno-jna.md]:
  Fase 1 (biblioteca no ATmega328P) e Fase 2 (coprocessador FPGA)
  executadas e medidas por peça; Fase 3 (microcontrolador próprio)
  não é automática — depende de placa real e decisão de Jhonatan.
- Correções medidas sob auditoria do Qwen-Mestre [25, 26, m-ciclos/,
  m-q412/]: divNu entra por ciclos e, por divisor, div255/div1023
  também ganham em flash; Q8.8 corrigido do bug de cast = 604 B /
  ~714 ciclos simulados (1,76× o float, não 3,8×); estado Q4.12 =
  612 B / ~799 ciclos simulados, erro estacionário 0,98 mV.
- Trilha do mini robô em 6 etapas [27-trilha-mini-robo.md] e a regra
  de propagação interna [28-propagacao-interna.md]: correção só está
  publicada quando o documento de entrada carrega o carimbo.

## Limites declarados (não mudam com o encerramento)

- Ciclos são simulados (simavr calibrado), não silício; nada foi
  ligado em hardware físico nesta missão.
- Números do repo sem dado bruto seguem citados como relatados, não
  verificados; logs grandes foram amostrados com declaração
  [09-progresso-e-rascunho.md].
- O erro mais sério para hardware continua sendo o do J.N.A-Comm sem
  divisor de tensão (Uno 5 V → ESP32 3,3 V) [12-plano-correcao-hardware.md].

## O que fica pendente — fora desta missão, só com pedido de Jhonatan

1. M-PROTOCOLO: editar os arquivos originais do J.N.A-Comm aguarda
   aprovação explícita dele para tocar nos originais (escrever nesta
   pasta nunca autorizou isso).
2. Ordem técnica aceita após a auditoria de M-CICLOS: M-PROTOCOLO,
   M-Q412 (feita), M-INTERFACE, M-BIST; M-ISA só depois.
3. Fase 3 / placa real e a gravação de firmware sem PC, gargalo
   prático da trilha do mini robô [27-trilha-mini-robo.md, Etapa 5].

## Estatuto

Fato: conteúdo e números acima estão nos arquivos citados desta
pasta. Medição: as citadas são das rodadas anteriores registradas em
09-progresso-e-rascunho.md. Hipótese: nenhuma nova nesta rodada.
