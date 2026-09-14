# UART-002 — Frame JCTM Fixo

## Objetivo

Validar a transmissão física de um frame JCTM completo entre Arduino Uno e ESP32,
incluindo codificação COBS, verificação CRC-8 e decodificação da matriz JCTM [5|1|4].

## Dados enviados

```text
sensor_id = 5
status    = 0 (OK)
valor     = 9
timestamp = 10
sequência = 0
```

## Matriz JCTM

```text
sensor_id = 5  → 00101
status    = 0  → 0
valor     = 9  → 1001

[00101 | 0 | 1001] = 0010101001
```

## Resultado observado

O ESP32 recebeu e decodificou corretamente dois frames consecutivos, com intervalo
de aproximadamente 2 segundos (conforme `delay(2000)` no Arduino).

```text
✅ FRAME JCTM VÁLIDO
   Sensor ID: 5
   Status: OK
   Valor: 9
   Timestamp: 10
   Sequencia: 0
   JCTM binário: 0010101001
```

## Estado

**VALIDADO_HARDWARE**

## Evidência

- Log: `uart-002-log.txt`
- Plataforma receptora: ESP32
- Transmissor: Arduino Uno
- Baud rate: 9600
- Formato: SERIAL_8N1
- Divisor de tensão: 1kΩ + 2kΩ (5V → 3.3V)

## Caminho completo validado

```text
Arduino Uno
→ UART TX (5V)
→ Divisor de tensão
→ ESP32 GPIO16 (RX2, 3.3V)
→ COBS decoding
→ CRC-8 verification
→ JCTM decoding
→ Exibição correta dos campos
```

## Limitações

Este teste utilizou um único conjunto de valores fixos e não testou:

- Vários frames com valores diferentes
- Corrupção física de dados
- Perda de bytes durante transmissão
- Recuperação de sincronismo
- Ruído eletromagnético
- Operação prolongada
- Sensores reais

## Próximo passo

UART-003: Enviar vários frames com valores de fronteira (mínimos e máximos).

## Data da Execução

2026-08-28
