# Fase 1, peça 5 — double dabble em software: resultado (2026-12-15)

Pedido de Jhonatan: "Continue" (2026-12-15 03:39 -03).

## O que foi construído

- `jna_dd.h` — binário → decimal por double dabble (prior art clássico;
  no hardware do ledger mediu 94 LUTs/80 FF/32 ciclos em W=32).
  `dd_u16_texto` (5 dígitos) e `dd_u32_texto` (10 dígitos), largura
  fixa com zeros à esquerda, só sem sinal.
- `test_dd.c`, `bench_dd.c`, `bench_sprintf.c`, `bench_ultoa.c`.

Nota de bancada: a primeira versão tinha a ordem de propagação do
carry entre dígitos invertida e a bancada exaustiva pegou na hora
(64.881 falhas em 65.536). Corrigida a ordem (carry entra no dígito
menos significativo e sobe), zero falhas. É para isso que a bancada
existe.

## Bancada (host, saída bruta)

```
u16 exaustivo 0..65535: 0 falhas
u32 bordas + 200000 amostras: total 0 falhas
OK
```

## Flash/SRAM no alvo (`avr-gcc -mmcu=atmega328p -Os`, u32 → texto)

```
== dd      == text 378   data 4   bss 11
== sprintf == text 1756  data 12  bss 11
== ultoa   == text 338   data 4   bss 11
```

## Veredito honesto

Contra `sprintf`, vitória larga: **378 contra 1756 bytes de flash**
(4,6× menor) — quem usa `sprintf` só para mostrar número no display
está pagando a biblioteca de formatação inteira. Contra `ultoa` da
avr-libc, o double dabble **perde por pouco** em flash (378 contra
338). O que ele compra sobre o `ultoa`: largura fixa sempre (display
não dança), tempo determinístico (32 iterações fixas, sem divisão
dependente do valor) e nenhum uso da rotina de divisão. Se largura
variável serve e flash é o único critério, `ultoa` basta; para display
decimal de largura fixa no robô, entra o double dabble.
