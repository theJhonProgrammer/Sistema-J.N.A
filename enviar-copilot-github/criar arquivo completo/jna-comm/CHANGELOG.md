# Changelog - Protocolo J.N.A-Comm

## Correção 2026-12-15 (M-PROTOCOLO)

- Teto único: payload ≤124 B / texto ≤164 caracteres (opção b, derivado de RX_MAX 128); escravo não é mais idêntico ao v1.0; divisor de tensão no README.

## v1.1 (24/08/2026)

### Adicionado
- Delimitador duplo (0x00 inicial + 0x00 final)
- Proteção contra bytes espúrios antes do frame
- Auditoria automatizada v1.1

### Mudado
- `buildTextFrame()` no mestre emite 0x00 inicial

### Mantido
- Escrava idêntico ao v1.0 (retrocompatível)
- COBS, CRC-8/Maxim, pack6

### Status
- Auditoria: 14 PASS / 0 FAIL (24/08/2026)
- Bancada: 5 PASS / 0 FAIL (24/08/2026)

## v1.0 (24/08/2026)

### Adicionado
- Implementação inicial do protocolo
- COBS + CRC-8/Maxim + pack6
- Filtro de sincronização (byte FF de boot)

### Validações
- Auditoria: 50 PASS / 0 FAIL
- Bancada 07: 5 PASS / 0 FAIL

### Arquivado em
- `v1_0/`
