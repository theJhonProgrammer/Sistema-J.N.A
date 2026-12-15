# Arquitetura híbrida: Arduino Uno + métodos J.N.A (2026-12-15)

Pedido de Jhonatan em 2026-12-15 03:24 -03: desenhar a arquitetura que junta
o melhor do Arduino Uno com os métodos do Sistema J.N.A, peça por peça.
Estatuto: proposta de arquitetura (hipótese de projeto), apoiada em medições
nossas já publicadas no ledger nov/dez 2026 e nos relatórios 10 e 12 desta
pasta. Nada aqui foi executado ou medido em hardware nesta rodada; cada fase
traz o critério de aceite que transforma a proposta em fato medido.

## A régua: o que o Uno é

Arduino Uno é a placa; o microcontrolador é o ATmega328P: 8 bits, 16 MHz,
32 KB de flash (0,5 KB de bootloader), 2 KB de SRAM, 1 KB de EEPROM,
14 pinos digitais, 6 saídas PWM, 6 entradas analógicas com ADC de 10 bits,
UART/SPI/I2C e três timers. O valor dele não é força bruta: é ecossistema
(compilador C/C++, bibliotecas, bootloader USB), parte analógica pronta
(ADC, comparador) e custo de centavos em chip fabricado aos milhões.

Conclusão da conversa que originou este relatório: competir de frente com o
Uno como generalista é perder por anos; montar em cima dele, com os métodos
J.N.A onde eles são fortes, é ganhar desde a primeira fase.

## Princípio da arquitetura

Cortar em potência de 2, declarar a fronteira, conferir os dois lados —
aplicado à divisão de trabalho:

- **Uno = generalista.** Sensor analógico, PWM de motor, temporização
  comum, bibliotecas, programa principal do robô.
- **Métodos J.N.A = especialistas.** Aritmética sem float (Qm, âncora/cauda),
  divisão por 2^w−1 sem divisor (divNu), empacotamento com fronteira
  declarada (Pack6, JCTM [5|1|4]), transporte com integridade (COBS+CRC-8,
  J.N.A-Comm), display decimal barato (double dabble sequencial),
  autoteste estrutural (monitor de afinidade).

A fronteira entre os dois lados é declarada em cada fase; o que atravessa a
fronteira é medido (ciclos, bytes, LUTs, volts), não suposto.

## Fase 1 — Métodos J.N.A como biblioteca no Uno (software)

Forma: biblioteca C para ATmega328P, sem hardware novo.

Peças candidatas, em ordem de retorno esperado:

1. **Qm / âncora-cauda** para leitura de sensor sem float: o ATmega não tem
   FPU; float em software é caro em ciclos e flash. Ponto fixo com escala
   potência de 2 troca multiplicação/divisão por shift.
2. **divNu** (div3u…div1023u) onde o programa divide por constante da forma
   2^w−1: série de shifts + correção exata por soma de dígitos, sem rotina
   genérica de divisão.
3. **Pack6 + COBS + CRC-8** para telemetria compacta na serial: texto em
   6 bits/caractere, frame delimitado, integridade conferida.
4. **JCTM [5|1|4]** para guardar/transmitir valores pequenos com fronteira
   declarada em vez de float ou texto decimal.
5. **Double dabble sequencial em software** para display decimal sem
   sprintf: no ledger, a versão em hardware mediu 94 LUTs/80 FF/32 ciclos
   em W=32 contra 536/166/128 do híbrido anterior; em software a comparação
   é ciclos e bytes de flash contra a conversão da biblioteca padrão.

Critério de aceite da fase (medir, não supor): para cada peça, registrar
antes/depois em (a) bytes de flash, (b) bytes de SRAM, (c) ciclos por
chamada medidos com timer ou pino de depuração, (d) exatidão contra a
versão de referência em todos os casos de borda declarados. Peça que não
ganhar em pelo menos um eixo sem perder nos outros não entra na biblioteca;
volta para o papel com o motivo registrado (Método da Casa).

Limites honestos: escala potência de 2 desperdiça faixa (o próprio projeto
mediu ~22% em int8, relatório 05 de 2026-09-09); em MCU sem FPU o ganho é
ciclo/energia, não acurácia. divNu só serve para divisor 2^w−1. Pack6 só
cobre ASCII 32–95.

## Fase 2 — Uno + coprocessador J.N.A em FPGA (hardware dedicado)

Forma: Uno como mestre generalista; FPGA pequena como periférico
especialista, conversando por SPI (rápido, síncrono) ou UART/J.N.A-Comm
(reusa o protocolo da casa, com COBS+CRC e ACK/NACK).

Periféricos candidatos — só os que a Fase 1 mostrar gargalo:

1. **Display decimal**: double dabble sequencial dedicado (94 LUTs W=32
   medidos) — a CPU escreve o binário, o periférico devolve dígitos BCD
   sem roubar ciclos do programa.
2. **Monitor de afinidade como autoteste**: streaming, estado pequeno,
   crossover medido entre N=9 e N=10 contra tabela-verdade; em hardware
   vira BIST de blocos que deveriam ser não-lineares (e confirma os que
   devem ser afins, como CRC/ECC).
3. **Empacotador JCTM/Pack6 + COBS/CRC** em hardware: telemetria sai
   pronta, CPU só entrega valores.
4. **Conversor PIZU para bases 2^k**: 0 LUTs combinacional medido em 18
   casos — é fiação, não circuito; entra de graça onde houver corte em
   potência de 2.

Regras de fiação herdadas do relatório 12 (bloqueia hardware):

- Uno é 5 V; FPGA/ESP32 são 3,3 V. **Divisor de tensão ou level shifter em
  toda linha Uno→3,3 V, sem exceção** — o README do J.N.A-Comm sem divisor
  é o item B3; só funcionou na bancada pela anomalia de ~3,25 V.
- GND comum, trilhas de motor e lógica separadas, fonte dimensionada por
  ramo (espaço Robótica e Eletrônica).
- Teto de frame declarado dos dois lados: corrigir RX_MAX e o `>=` do
  cobsDecode juntos (B5 mascara A11); frame máximo testado na borda.

Critério de aceite: cada periférico sintetizado com LUTs/FF/ciclos
registrados (Yosys, um circuito por vez), teste de borda exaustivo onde o
domínio permite, e medição de quanto tempo de CPU ele devolve ao programa
principal comparado à Fase 1. Periférico que não devolver tempo nem
determinismo não merece silício programável.

Ganho real da fase: **paralelismo e determinismo**. O periférico trabalha
enquanto a CPU faz outra coisa, sempre no mesmo número de ciclos, sem
interrupção atrasando controle de motor ou comunicação.

## Fase 3 — Microcontrolador J.N.A com alma de Uno (destino)

Forma: CPU própria de 8 bits, mesma régua do ATmega328P (16 MHz, 32 KB,
2 KB, pinos e PWM comparáveis), simulada → FPGA → (um dia, se fizer
sentido) silício por processo aberto.

Escada de construção, uma missão por vez: meio somador → somador completo
→ somador de 4/8 bits → ALU → registradores → contador de programa →
memória de instruções → decodificador → GPIO/timer/UART. Jhonatan já
completou a tabela-verdade do meio somador e começou o somador completo
como contagem de uns (paridade/maioria).

Diferencial sobre o ATmega, se as Fases 1–2 provarem: instruções e
periféricos nativos de corte em potência de 2 (Qm, divNu, empacotamento,
display BCD, autoteste de afinidade) em vez de emulação em software.

Limites honestos: sem compilador C maduro, sem ADC analógico próprio
(exigiria bloco analógico ou ADC externo), sem ecossistema. Por isso é a
fase 3, não a fase 1: ela herda as decisões medidas nas fases anteriores
em vez de chutar o conjunto de instruções.

## Como isso serve ao mini robô

- **Cérebro comprado, reflexo seu:** Uno comanda motor (PWM) e lê sensor
  analógico; coprocessador cuida de display, telemetria empacotada e
  autoteste.
- **Comunicação entre placas** pelo J.N.A-Comm corrigido (divisor, teto de
  frame, CRC) em vez de serial crua sem integridade.
- **Sensor sem float:** Qm mantém o programa pequeno nos 2 KB de SRAM.
- **Aprendizado na mesma trilha:** cada fase é uma missão do tamanho certo
  — biblioteca, depois periférico, depois CPU — e cada uma termina com
  número medido e limite declarado.

## O que não prometer

- Não é “melhor que o Uno” no geral em nenhuma fase; é melhor em tarefas
  nomeadas, com medição ao lado.
- Atividade não é watts; ciclos não são tempo sem clock declarado; LUT não
  é custo sem placa nomeada.
- Nenhuma peça entra por elegância: entra por ganhar num eixo medido sem
  quebrar os outros, ou sai com o motivo registrado.

## Próximo passo sugerido (aguardando Jhonatan)

Fase 1, peça 1: biblioteca Qm mínima para ATmega328P com teste de borda e
medição de ciclos/flash contra float — ou, sem placa em mãos, a mesma
medição simulada nesta VM antes de qualquer compra. Decisão e ritmo são de
Jhonatan; nada aqui autoriza compra, instalação ou publicação fora desta
pasta.
