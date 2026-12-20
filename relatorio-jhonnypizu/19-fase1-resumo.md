# Fase 1 concluída — resumo das 5 peças (2026-12-15)

Biblioteca J.N.A em software no ATmega328P (Arduino Uno), cada peça com
bancada, medição no alvo e veredito pelo critério do relatório 14:
entrar só ganhando num eixo medido sem quebrar os outros.

| peça | exatidão | flash no alvo × referência | veredito |
|---|---|---|---|
| Qm (Q8.8) | ADC exaustivo pós-correção (`fase1-qm/test_q8_adc.c`, erro máx. 1,951 mV ≤ 0,5 LSB) | 604 B × 1200 B float (560 B superado: bug de cast, ver `m-q412/`) | **entra** — metade do float |
| Qm (Q16.16) | idem | 1130 B × 1200 B float | quase empata (rotinas 64 bits) |
| divNu | 65536×3 exaustivo, 0 falhas | 344 B × 268 B divisão const. (pacote) | por divisor: 255/1023 ganham em flash, todos ganham em ciclos (rel. 25, `m-ciclos/`) |
| Pack6+CRC+COBS | bancada completa | 648 B × 190 B texto cru | entra como confiabilidade |
| JCTM [5|1|4] | 1024 combinações, flips 32768/32768 | 474 B × 208 B crus | entra como confiabilidade |
| double dabble | u16 exaustivo + u32 amostra | 378 B × 1756 B sprintf; 338 B ultoa | entra p/ display largura fixa |

Lições que ficam:

1. **Largura é fronteira.** Q16.16 num MCU de 8 bits come o próprio
   ganho; Q8.8, do tamanho do sinal, ganha de lavada.
2. **Compilador moderno já é esperto.** Divisão por constante vira
   multiplicação mágica; divNu só volta a importar em hardware ou
   ciclos medidos. [superado 2026-12-15: ciclos medidos em `m-ciclos/`; divNu entra nos três divisores]
3. **Confiabilidade custa flash e vale o preço onde bit virado vira
   decisão** — telemetria entre placas. Em canal limpo e mensagem
   curta, texto cru basta, e dizer isso também é o método.
4. **Bancada exaustiva pega o que revisão não pega** (carry invertido
   do double dabble, 64.881 falhas na primeira versão).

Falta, declarado: ciclos por operação [medidos em simulador, ver m-ciclos/ e m-q412/; placa segue pendente], e qualquer
medição em hardware físico — tudo aqui é compilação para o alvo +
bancada no host. Fase 2 (coprocessador FPGA) só deve endurecer o que
esta fase mostrou gargalo; nenhuma peça foi promovida sem medição.

> [Carimbo 2026-12-20] Flash do divNu condicionado: isolado ganha 4/14 B; dois divisores juntos perdem 16 B (rotina __udivmodhi4 compartilhada). Ver fase1-divnu/incremental/.
