# Fase 2 concluída — resumo das 3 peças (2026-12-15)

Periféricos J.N.A em hardware (Verilog, síntese ice40), para o Uno
comandar sem gastar os próprios ciclos. Tudo simulação + síntese;
nenhuma placa, nenhum timing fechado, nenhuma fiação — declarado.

| peça | função | bancada | ice40 |
|---|---|---|---|
| display decimal | double dabble 32b + barramento | 212 conversões, 0 falhas | 150 LUTs, 112 FF |
| autoteste | monitor de afinidade N=10 | 4 vereditos certos, 1024 ciclos | 86 LUTs, 25 FF |
| empacotador | JCTM [5|1|4]+CRC+COBS | 1024 leituras exaustivo, 0 falhas | 34 LUTs, 0 FF |

Lições que ficam:

1. **Interface custa.** O núcleo de display isolado era 94/80; com
   barramento e registradores, 150/112. Quem orça periférico só pelo
   núcleo erra por mais da metade.
2. **Payload fixo vira combinacional.** Empacotar+CRC+COBS de 3 bytes
   é 34 LUTs e zero FF — em software custava flash e ciclos por
   leitura; em hardware, área fixa e ciclo nenhum da CPU.
3. **Estado pequeno ≠ tempo pequeno.** O autoteste guarda N+2 bits de
   estado e varre 2^N ciclos. Declarar os dois lados sempre.
4. **A assinatura se manteve nas duas fases:** cortar em potência de
   2, declarar a fronteira, conferir os dois lados — em C no Uno e
   em Verilog no coprocessador, com a mesma bancada exaustiva onde o
   domínio permite.

Fase 3 (microcontrolador próprio) é o destino do relatório 14, mas
não é o próximo passo automático: ela pede a escada do somador
completa e decisão de Jhonatan. O próximo passo prático para o mini
robô continua sendo placa real com divisor de tensão — compra e
fiação são decisão dele, nada aqui autoriza.
