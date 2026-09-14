# Especificação Técnica: J.N.A-Comm

## Visão Geral

Protocolo serial customizado para comunicação confiável entre microcontroladores.

## Estrutura do Frame
COBS([length_be16][payload][crc8]) + 0x00
### Payload Textual
[num_chars (1 byte)][pack6(text)]
## Componentes

### COBS (Consistent Overhead Byte Stuffing)

- Remove bytes 0x00 do frame lógico
- Overhead máximo: 1 byte a cada 254 bytes + 1 byte final
- Delimitador externo: 0x00

### CRC-8/Maxim

- Polinômio: x^8 + x^5 + x^4 + 1 (0x8C refletido)
- Valor inicial: 0x00
- Cobre: [length_be16][payload]
- Detecção: 100% bit-flip único, ~99.6% burst de 8 bits

### Pack6

- Comprime ASCII 32-95 em 6 bits por caractere
- Economia: ~25% de banda
- Faixa válida: espaço (32) até underscore (95)

## Erros

| Código | Causa |
|---|---|
| ERR:COBS | Frame COBS inválido |
| ERR:SHORT | Frame muito curto |
| ERR:LIMIT | Payload > 255 bytes |
| ERR:LEN | Tamanho declarado ≠ real |
| ERR:CRC | CRC não confere |
| ERR:PACK | Pack6 inválido |
| ERR:OVERFLOW | Buffer > 128 bytes |

## Validação

- Bancada 07: ESP32 ↔ Arduino Uno @ 115200, 5/5 testes
- Auditoria automatizada: ver `tests/auditoria_jna_comm.py`

## Autor

Jhonatan - 2026
