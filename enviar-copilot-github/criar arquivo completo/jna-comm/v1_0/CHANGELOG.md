# Changelog v1.0 (arquivado)

**Data:** 24/08/2026
**Status:** Validação completa

## Formato do Frame
COBS([length_be16][payload][crc8]) + 0x00
- 1 delimitador (final)
- Escopo: validado em Bancada 07 (5/5) e auditoria (50/50)

## Arquivos

- `firmware/escravo_uno.ino` - Arduino Uno (escravo)
- `firmware/mestre_esp32.ino` - ESP32 (mestre)
- `tests/auditoria_jna_comm.py` - Auditoria automatizada
- `docs/especificacao_v1.0.md` - Especificação formal

## Validações

- Auditoria: 50 PASS / 0 FAIL
- Bancada 07: 5 PASS / 0 FAIL
