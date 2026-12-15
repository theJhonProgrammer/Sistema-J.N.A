# Fase 2, peça 1 — coprocessador de display decimal: resultado (2026-12-15)

Pedido de Jhonatan: "Fase 2" (2026-12-15 03:42 -03). Fase 2 do
relatório 14: Uno generalista + periférico J.N.A em hardware dedicado.
Primeira peça: o periférico que a Fase 1 provou útil para display
(double dabble), agora com interface para o Uno comandar.

## O que foi construído

- `jna_coprocessador.v` — double dabble sequencial de 32 bits com
  barramento simples (addr 4 bits, data 8 bits, we):
  escrita 0..3 = valor (LSB primeiro), escrita 4 bit0 inicia,
  leitura 4 = {pronto, ocupado}, leitura 5..9 = pares de dígitos BCD.
  Conversão em 32 ciclos, largura fixa de 10 dígitos, só sem sinal.
- `tb_coprocessador.v` — bancada que escreve, inicia, espera o pronto,
  lê os dígitos e reconstrói o número.

## Simulação (Icarus Verilog 12.0, saída bruta)

```
212 conversoes, 0 falhas
OK
```

12 casos de borda (0, 1, 9, 10, 99, 100, 65535, 123456789, 987654321,
1000000000, 4294967295, 2147483648) + 200 amostras.

## Síntese (Yosys 0.33, synth_ice40, ulimit -v 1048576)

```
SB_LUT4    150
SB_DFF    112  (111 SB_DFFESR + 1 SB_DFFSR)
SB_CARRY   23
```

Comparação honesta: o double dabble sequencial **isolado** mediu no
ledger 94 LUTs / 80 FF / 32 ciclos. Com interface de barramento e
registradores de valor/status, são 150/112 — a interface custa
+56 LUTs e +32 FF. Interface não é de graça; é o preço de o Uno
poder comandar o periférico sem gastar os próprios ciclos convertendo.

## Limites declarados

- Isto é simulação + síntese, **não** é placa: sem FPGA física, sem
  timing fechado (sem STA), sem fiação. LUT/FF são do alvo ice40.
- Barramento paralelo simples é modelo de estudo; ligação real com o
  Uno seria SPI/UART e divisor de tensão 5 V → 3,3 V (relatório 12).
- Próximas peças candidatas da Fase 2, uma por vez: monitor de
  afinidade como autoteste, empacotador JCTM/COBS/CRC em hardware.
