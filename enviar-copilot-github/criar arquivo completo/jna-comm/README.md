# Protocolo J.N.A-Comm

Protocolo serial customizado para comunicação confiável entre microcontroladores.

## Versão Atual: v1.1 (Estável)

**Status:** ✅ Validado em auditoria (18/18 após M-PROTOCOLO 2026-12-15; 14/14 histórico 24/08) e Bancada 07 (5/5 físicos de 24/08, firmware pré-M-PROTOCOLO; teto 124/164 não exercitado em placa)

## Características

- **Enquadramento COBS**: separação de frames via delimitador duplo (0x00)
- **CRC-8/Maxim**: detecção de corrupção (polinômio 0x8C refletido)
- **Pack6**: compressão de texto ASCII 32-95 em 6 bits por caractere
- **Timeout**: evita travamento em caso de ausência de resposta
- **Proteção contra ruído**: delimitador duplo descarta lixo antes do frame

## Estrutura do Frame v1.1
0x00 + COBS([length_be16][payload][crc8]) + 0x00
Onde payload textual é:
[num_chars][pack6(text)]
## Validações

### v1.1 (Atual)
- **Auditoria:** 18 PASS / 0 FAIL (2026-12-15; 14/14 histórico)
- **Bancada 07:** 5 PASS / 0 FAIL
- Ver: `v1_1/docs/bancada-07-v1.1.md`

### v1.0 (Arquivada)
- **Auditoria:** 50 PASS / 0 FAIL
- **Bancada 07:** 5 PASS / 0 FAIL
- Ver: `v1_0/docs/bancada-07.md`

## Uso

### Auditoria Automatizada

```bash
python3 v1_1/tests/auditoria_v1_1.py
```

### Bancada Física

1. Gravar `v1_1/firmware/escravo_uno.ino` no Arduino Uno
2. Gravar `v1_1/firmware/mestre_esp32.ino` no ESP32
3. Conectar:
   - ESP32 GPIO17 → Uno pino 0 (RX)
   - Uno pino 1 (TX) → **divisor de tensão 1kΩ + 2kΩ** (5 V × 2/3 ≈ 3,33 V) → ESP32 GPIO16 (RX2)
   - GND comum

> ⚠️ **Nunca ligue o TX do Uno (5 V) direto no RX do ESP32 (máx. 3,6 V).** Use o divisor 1k+2k ou um level shifter. Medir com multímetro antes de conectar. (Correção 2026-12-15: a especificação já exigia o divisor; este README omitia. O funcionamento anterior sem divisor se deveu à anomalia de ~3,25 V observada na bancada, não é margem de projeto.)
>
> Nota de versão: as pastas `firmware/`, `docs/` e `tests/` na raiz desta pasta são cópia da **v1.0**. O firmware atual é o de `v1_1/`.
4. Executar e verificar resultado 5/5

## Documentação

- `v1_1/docs/especificacao_v1.1.md` - Especificação formal v1.1
- `v1_1/docs/bancada-07-v1.1.md` - Relatório de validação física
- `CHANGELOG.md` - Histórico de versões

## Autor

Jhonatan - 2026

**Teto do protocolo:** payload ≤124 bytes / texto ≤164 caracteres (ver `v1_1/docs/especificacao_v1.1.md`).
