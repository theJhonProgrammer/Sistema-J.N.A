# Fase 2, peça 3 — empacotador JCTM em hardware: resultado (2026-12-15)

Pedido de Jhonatan: "Continue" (2026-12-15 03:47 -03).

## O que foi construído

- `jna_empacotador.v` — [5|1|4] + CRC-8/MAXIM + COBS combinacional:
  entram sensor/status/valor, sai o frame de 4 bytes no mesmo ciclo,
  sem registradores. Mesma fronteira da peça 4 da Fase 1 (software).
- `tb_empacotador.v` — bancada exaustiva que decodifica o COBS e
  confere campos e CRC com código independente.

## Simulação (Icarus Verilog 12.0, saída bruta)

```
1024 leituras [5|1|4]: 0 falhas
EXAUSTIVO OK
```

## Síntese (Yosys 0.33, synth_ice40, ulimit -v 1048576)

```
SB_LUT4   34
SB_DFF     0
SB_CARRY   0
```

34 LUTs e nenhum flip-flop: empacotar, calcular CRC e codificar COBS
de um payload fixo de 3 bytes é função combinacional pura. Em software
(Fase 1) a mesma peça custou 266 bytes de flash a mais que bytes crus
e ciclos da CPU a cada leitura; em hardware custa área fixa e zero
ciclos do Uno, que só entrega os campos e transmite.

## Limites declarados

- Payload fixo de 3 bytes: o COBS aqui é tabela de casos por padrão
  de zeros, não codificador genérico de fluxo. Texto Pack6 variável
  pediria máquina sequencial.
- Simulação + síntese, sem placa, sem timing, sem fiação 5 V/3,3 V.
