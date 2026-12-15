# Bancada 07 - Validação Física v1.1

**Data:** 24/08/2026
**Status:** ✅ VALIDADA - 5 PASS / 0 FAIL
**Versão do Protocolo:** J.N.A-Comm v1.1 (delimitador duplo)

## Configuração

| Item | Valor |
|---|---|
| Mestre | ESP32 (Serial2: GPIO16 RX, GPIO17 TX) |
| Escravo | Arduino Uno (Serial: pinos 0 RX, 1 TX) |
| Baud rate | 115200, 8N1 |
| Alimentação do Uno | Jack P4 (carregador de celular) |
| Fiação TX→RX2 | Direta, sem divisor |

## Log de Validação
=== BANCADA 07 - ENLACE FISICO v1.1 (delimitador duplo) ===
Mestre: ESP32
Escravo: Arduino Uno
UART: 115200 8N1
[PASS] valido 1 -> 'OLA MUNDO'
[PASS] CRC corrompido -> 'ERR:CRC'
[PASS] recuperacao -> 'RECUPERA'
[PASS] truncado -> 'ERR:COBS'
[PASS] valido 2 -> 'FIM'
=== RESULTADO FISICO v1.1: 5 PASS / 0 FAIL ===
## Testes Realizados

| Teste | Enviado | Recebido | Status |
|---|---|---|---|
| valido 1 | "OLA MUNDO" | "OLA MUNDO" | ✅ PASS |
| CRC corrompido | CRC adulterado | ERR:CRC | ✅ PASS |
| recuperacao | "RECUPERA" | "RECUPERA" | ✅ PASS |
| truncado | Frame truncado | ERR:COBS | ✅ PASS |
| valido 2 | "FIM" | "FIM" | ✅ PASS |

## Diferencial da v1.1

A v1.1 adiciona delimitador duplo (0x00 inicial + 0x00 final) que protege contra bytes espúrios acumulados antes da janela de transmissão, melhorando a robustez em ambientes com ruído eletromagnético.

## Validações Completas

- **Auditoria automatizada:** 14/14 PASS
- **Bancada física:** 5/5 PASS
- **Retrocompatibilidade:** Escravo v1.1 aceita frames v1.0
- **Recuperação após erro:** Confirmada em auditoria e bancada

## Conclusão

Protocolo J.N.A-Comm v1.1 validado para o escopo testado (5 testes físicos). Não testado: ruído eletromagnético, outros microcontroladores, operação contínua >24 h. (Correção de escopo, 2026-12-15.)
