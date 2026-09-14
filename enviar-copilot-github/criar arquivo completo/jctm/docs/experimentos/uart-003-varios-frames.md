# UART-003 — Vários Frames e Valores de Fronteira

## Objetivo

Validar a transmissão física de vários frames JCTM diferentes, incluindo
valores mínimos, intermediários e máximos.

## Frames enviados

| Sensor | Status | Valor | Timestamp | Sequência | JCTM |
|---:|---:|---:|---:|---:|:---:|
| 0 | 0 | 0 | 0 | 0 | `0000000000` |
| 5 | 0 | 9 | 10 | 1 | `0010101001` |
| 12 | 1 | 14 | 127 | 2 | `0110011110` |
| 31 | 1 | 15 | 255 | 255 | `1111111111` |

## Resultado observado

Os quatro frames foram recebidos e decodificados corretamente pelo ESP32,
com repetição contínua do ciclo e sem erros visíveis.

## Segunda observação

Em uma execução posterior, a sequência completa foi observada repetidamente
na ordem esperada:

```text
0 → 5 → 12 → 31
```

Os quatro frames foram aceitos sem mensagens de erro durante vários ciclos
consecutivos. Isso reforça a evidência de funcionamento contínuo do caminho
Arduino → UART → COBS → CRC → JCTM → ESP32.

## Resultado consolidado

- Frames distintos observados: 4
- Ordem esperada observada: sim
- Repetição de ciclos: sim
- Erros visíveis: 0
- **Estado: VALIDADO_HARDWARE**

## Evidência

- Log: `uart-003-log-transcricao.txt`
- Transmissor: Arduino Uno
- Receptor: ESP32
- Baud rate: 9600
- Formato: SERIAL_8N1

## O que este teste valida

- Transmissão de múltiplos frames
- Delimitação por 0x00
- COBS no hardware
- CRC-8 no hardware
- Decodificação JCTM no hardware
- Preservação dos campos
- Sequenciamento observado

## Limitações

Este teste não valida:

- Corrupção física proposital
- Perda de bytes
- Recuperação de sincronismo
- Ruído eletromagnético
- Operação em alta velocidade
- Todos os 1024 valores JCTM fisicamente

## Próximo teste

`UART-004` — corrupção proposital e rejeição por CRC.

## Data

2026-08-28
