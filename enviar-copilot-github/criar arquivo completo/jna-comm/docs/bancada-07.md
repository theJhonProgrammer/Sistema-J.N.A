# Bancada 07: Validação do Enlace Físico

**Data:** 24/08/2026
**Status:** ✅ VALIDADA - 5 PASS / 0 FAIL

## Configuração

| Item | Valor |
|---|---|
| Mestre | ESP32 (Serial2: GPIO16 RX, GPIO17 TX) |
| Escravo | Arduino Uno (Serial: pinos 0 RX, 1 TX) |
| Baud rate | 115200, 8N1 |
| Alimentação do Uno | Jack P4 (carregador de celular) |
| Fiação TX→RX2 | Direta, sem divisor |

## Log de Validação
[PASS] valido 1 -> 'OLA MUNDO'
[PASS] CRC corrompido -> 'ERR:CRC'
[PASS] recuperacao -> 'RECUPERA'
[PASS] truncado -> 'ERR:COBS'
[PASS] valido 2 -> 'FIM'
=== RESULTADO FISICO: 5 PASS / 0 FAIL ===
## Causas Raiz Identificadas

1. **Alimentação instável do Jack P4**: regulador entregando ~3.5V
2. **Divisor de tensão desnecessário**: com Uno em ~3V, divisor atenuava demais
3. **Byte 0xFF espúrio de boot**: resolvido com filtro de sincronização

## Validações Intermediárias

| Validação | Resultado |
|---|---|
| Loopback ESP32 (GPIO17→GPIO16) | UART2 funcional |
| Loopback Uno (pino1→pino0) | UART funcional |
| Teste A (ESP32 TX→Uno RX) | `E` → `R` |
| Teste B (Uno TX→ESP32 RX) | `P` → `0x50` |
| Filtro de sincronização | 5 rodadas sem FF |
