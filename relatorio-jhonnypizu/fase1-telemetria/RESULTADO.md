# Fase 1, peça 3 — Pack6 + CRC-8 + COBS: resultado (2026-12-15)

## O que foi construído

- `jna_telemetria.h` — Pack6 (ASCII 32..95 em 6 bits/caractere, rejeita
  fora da faixa com -1, nunca trunca em silêncio), CRC-8/SMBUS
  (polinômio 0x07), COBS (frame sem zero, delimitador 0x00).
  Prior art declarado; a composição e a fronteira são do projeto.
- `test_telemetria.c` — bancada; `bench_telemetria.c` e
  `bench_texto_cru.c` — mesma mensagem, com e sem o pacote.

## Bancada (host, saída bruta)

```
mensagem 19 chars -> payload 17 bytes -> frame COBS 18 bytes (+1 delimitador)
TODOS OS TESTES PASSARAM
```

Cobertura: Pack6 ida/volta em todos os tamanhos 0..64 com o alfabeto
inteiro; rejeição fora de 32..95; CRC-8 conferido pelo valor conhecido
de "123456789" = 0xF4; COBS ida/volta com zeros, vazio, bloco de 600
bytes (passa do limite de 254) e frame truncado rejeitado; frame
completo [n][pack6][crc8] em COBS voltando íntegro.

## Flash/SRAM no alvo (`avr-gcc -mmcu=atmega328p -Os`)

```
== telemetria == text 648  data 20  bss 64
== texto_cru  == text 190  data 22  bss 64
```

## Veredito honesto

Em mensagem curta (19 caracteres), o pacote **não ganha em tamanho**:
19 bytes no fio contra 20 do texto cru com `\n` — economiza 1 byte e
custa 458 bytes de flash a mais. O ganho de tamanho do Pack6 (25%)
aparece em texto longo: 64 caracteres viram frame de 52 bytes no fio
contra 65 crus (conta: 1 + 48 + 1 de payload, +1 COBS, +1 delimitador).

O que a peça compra de verdade, em qualquer tamanho:

- **Integridade**: CRC-8 detecta corrupção que texto cru aceita calado.
- **Fronteira e ressincronização**: delimitador 0x00 é hard reset do
  receptor; frame truncado é rejeitado, não interpretado pela metade —
  exatamente o teto de frame que os relatórios 10/12 cobraram do
  J.N.A-Comm, aqui com teste de borda.
- **Rejeição declarada**: caractere fora de 32..95 retorna erro em vez
  de virar lixo silencioso.

Entra na biblioteca como peça de **confiabilidade**, não de compressão
para mensagem curta. Se o robô mandar telemetria curta e rara em canal
limpo, texto cru basta; se mandar em canal ruidoso entre placas, é esta
peça que impede comando corrompido de virar movimento.
