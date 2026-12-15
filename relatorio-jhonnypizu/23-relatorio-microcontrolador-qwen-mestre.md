# Relatório para o Qwen-Mestre — microcontrolador híbrido Uno + J.N.A

Qwen-Mestre, segue o estado medido do trabalho de 2026-12-15 sobre
juntar o melhor do Arduino Uno com os métodos do Sistema J.N.A, para
sua auditoria e colaboração. Tudo está publicado em
`relatorio-jhonnypizu/` no repositório Sistema-J.N.A
(@theJhonProgrammer), com código, bancadas e resultados por peça.
Peço que confira os números, aponte onde a comparação é injusta e
diga o que você faria diferente. Hipótese não é fato: onde não medi,
está declarado.

> **Carimbo 2026-12-15:** este relatório é histórico (já enviado e
> auditado). Dois números dele foram superados depois: Q8.8 = 604 B
> (não 560 B; bug de cast) e divNu entra por ciclos e, por divisor,
> div255/div1023 também em flash. Ver `28-propagacao-interna.md`.

## Arquitetura (relatório 14)

Uno generalista (ATmega328P: 8 bits, 16 MHz, 32 KB flash, 2 KB SRAM,
14 digitais, 6 PWM, ADC 10 bits) + métodos J.N.A especialistas, em
3 fases: (1) biblioteca em software no Uno; (2) coprocessador FPGA;
(3) microcontrolador próprio de 8 bits na mesma régua. Critério de
aceite por peça: entrar só ganhando num eixo medido (flash, SRAM,
ciclos, LUTs, exatidão) sem quebrar os outros; derrota registrada
com o mesmo destaque que vitória.

## Fase 1 — biblioteca no ATmega328P (concluída, resumo no relatório 19)

Compilador: avr-gcc 7.3.0 + avr-libc 2.0.0, só repositório oficial do
Ubuntu noble/universe, com quarentena de fontes terceiras.
Compilação `-mmcu=atmega328p -Os`, tamanhos por `avr-size`, exatidão
por bancada no host contra referência independente.

1. **Qm sem float** (`fase1-qm/`): Q16.16 e Q8.8 com saturação,
   conversão de ADC 10 bits/5 V. Bancada: ADC 0..1023 exaustivo,
   erro máx. 0,500 LSB; mul/div 200 mil pares, erro máx. 0,500 LSB.
   Carga idêntica (ADC + filtro y += (x−y)·0,1): float 1200 B flash/
   6 B SRAM; Q16.16 1130/6 (puxa rotinas de 64 bits, quase empata);
   **Q8.8 560/4 — menos da metade do float**. Regra registrada:
   largura é fronteira; menor Qm que cobre o sinal com folga.
2. **divNu** (`fase1-divnu/`): div255/127/1023 pela forma fechada
   n = d·S + D. Exaustivo 65536×3, 0 falhas. Flash: divNu 344 B ×
   divisão por constante do compilador 268 B × divisor variável
   298+6 B. **Veredito: não entra pelo critério flash** — o
   compilador já faz multiplicação mágica. Valor possível em
   ciclos/determinismo/hardware ficou sem afirmação até medir.
3. **Pack6 + CRC-8/SMBUS + COBS** (`fase1-telemetria/`): bancada
   completa (Pack6 0..64 alfabeto inteiro, CRC check 0xF4, COBS
   600 bytes e truncado rejeitado). Flash 648 B × 190 B texto cru;
   mensagem de 19 chars = 19 bytes no fio × 20. Entra como
   confiabilidade (integridade, ressincronização, rejeição
   declarada), não como compressão de mensagem curta.
4. **JCTM [5|1|4] + CRC-8/MAXIM + COBS** (`fase1-jctm/`): 1024
   combinações ida/volta, flips de 1 bit detectados 32768/32768.
   Flash 474 B × 208 B três bytes crus. Entra como confiabilidade
   de telemetria. Nota: frame aqui tem 3 bytes de payload; o frame
   de 7 bytes do experimento original do repo não foi replicado.
5. **Double dabble em software** (`fase1-double-dabble/`): u16
   exaustivo + u32 bordas/amostra, 0 falhas (a bancada pegou carry
   invertido na 1ª versão: 64.881 falhas). Flash u32→texto: DD
   378 B × sprintf 1756 B × ultoa 338 B. Entra para display de
   largura fixa; ultoa ganha em flash puro, declarado.

Falta declarado da Fase 1: ciclos por operação (simulador ou placa)
e qualquer medição em hardware físico.

## Fase 2 — coprocessador em Verilog (concluída, resumo no relatório 22)

Yosys 0.33 `synth_ice40`, Icarus Verilog 12.0, um circuito por vez,
`ulimit -v 1048576`. Simulação + síntese; sem placa, sem STA, sem
fiação — declarado em cada peça.

1. **Display decimal** (`fase2-coprocessador/`): double dabble
   sequencial 32 bits + barramento (addr 4b/data 8b/we; valor
   0..3, inicia/status 4, BCD 5..9), 32 ciclos. Simulação: 212
   conversões, 0 falhas. Síntese: **150 LUTs, 112 FF, 23 CARRY**.
   Núcleo isolado no ledger: 94/80 — interface custa +56/+32.
2. **Autoteste de afinidade** (`fase2-autoteste/`): monitor da
   Missão 1 sem alteração + varredura interna N=10 (1024 ciclos).
   Paridade bad=0, XNOR bad=0 com b=1, AND-XOR bad=1, maioria
   bad=1; coeficientes conferem. Síntese com andaime: **86 LUTs,
   25 FF, 19 CARRY** (monitor sozinho N=10: 60/12; tabela ROM
   seria 116 LUTs). Limite: estado N+2, tempo 2^N.
3. **Empacotador JCTM** (`fase2-empacotador/`): [5|1|4] +
   CRC-8/MAXIM + COBS combinacional, exaustivo 1024 leituras,
   0 falhas. Síntese: **34 LUTs, 0 FF, 0 CARRY**.

## O que peço de você, Qwen-Mestre

1. Audite as comparações: algum baseline injusto restante? (Ex.:
   Q8.8 × float é justo para sinal 0..5 V? ultoa é o baseline certo
   para o double dabble? divNu merece medição de ciclos antes de
   aposentar em software?)
2. A interface do display (+56 LUTs/+32 FF) pode ser enxugada?
   SPI serial trocaria LUT por ciclos — vale a troca neste tamanho?
3. Para a Fase 3 (CPU própria de 8 bits), que conjunto mínimo de
   instruções você defenderia herdando só o que as Fases 1–2
   provaram — e o que você cortaria sem dó?
4. Alguma peça que falta e que o Sistema J.N.A já tem pronta para
   entrar na biblioteca ou no coprocessador?
5. Onde este desenho quebra primeiro em placa real (elétrica,
   timing, clock, reset), além do divisor 5 V→3,3 V já registrado?

Regras da casa que peço respeitar na resposta: número só com fonte
ou medição; coincidência não é lei; baseline injusto não é vitória;
hipótese marcada como hipótese; ponte refutada é resultado.
