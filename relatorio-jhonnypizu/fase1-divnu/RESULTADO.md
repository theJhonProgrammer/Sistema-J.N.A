# Fase 1, peça 2 — divNu no ATmega328P: resultado (2026-12-15)

Pedido de Jhonatan: "Continue" (2026-12-15 03:34 -03).

## O que foi construído

- `jna_divnu.h` — `div255_u16`, `div127_u16`, `div1023_u16` pela forma
  fechada `n = d·S + D`, `q = S + floor(D/d)` (casting-out / redução de
  Mersenne; parametrização divNu do projeto).
- `test_divnu.c` — bancada exaustiva.
- `bench_divnu.c`, `bench_const.c`, `bench_var.c` — mesma carga
  (três divisões por iteração) em três formas.

## Exatidão (host, saída bruta)

```
65536 entradas x 3 divisores (255, 127, 1023): 0 falhas
EXAUSTIVO OK
```

## Flash/SRAM no alvo (`avr-gcc -mmcu=atmega328p -Os`, `avr-size`)

```
== divnu == text 344  data 0  bss 4
== const == text 268  data 0  bss 4   (entrada/255 etc., divisor constante)
== var   == text 298  data 6  bss 4   (divisor em variável)
```

## Veredito honesto: pelo critério flash, divNu NÃO entra

O compilador moderno já transforma divisão por constante em
multiplicação mágica + shift, e ganha: 268 contra 344 bytes. Contra
divisor variável (298 + 6 de data, com rotina `__udivmodhi4`), o divNu
também não ganha em flash neste tamanho de programa. Registrar a derrota
é o Método da Casa funcionando: peça que não ganha num eixo medido não
entra por elegância.

Onde o divNu ainda pode valer, sem afirmar sem medir:

- **Ciclos**: não medidos (exige simulador ou placa). A forma por shifts
  e somas tende a ser previsível; a rotina genérica de divisão tem laço
  dependente dos dados. Só vira argumento com medição de ciclos.
- **Determinismo/portabilidade**: código explícito, sem depender da
  otimização do compilador nem de rotina de biblioteca — relevante em
  hardware (Fase 2), onde não há compilador mágico: lá o divNu é fiação
  e somadores pequenos, e a comparação muda.
- **Ensino**: mostra por que 255/127/1023 são especiais (2^w − 1).

Próxima peça da Fase 1: Pack6 + COBS + CRC-8 (telemetria), mesma régua.

> [Carimbo 2026-12-20] Flash do divNu condicionado: isolado ganha 4/14 B; dois divisores juntos perdem 16 B (rotina __udivmodhi4 compartilhada). Ver fase1-divnu/incremental/.

> [Terminologia 2026-12-20] "Multiplicação mágica" acima era hipótese geral; mecanismo medido neste alvo/flags é rotina compartilhada __udivmodhi4 (nm em fase1-divnu/incremental/).
