# JCTM-005 — Validação COBS com Casos Extremos

## Objetivo

Testar o algoritmo COBS (Consistent Overhead Byte Stuffed) em casos extremos
que exercitam todas as ramificações da implementação: entrada vazia, zeros
isolados, zeros consecutivos, bytes extremos (0x01, 0xFF) e todos os 256
valores de byte.

## Casos Testados

1. Entrada vazia (`b""`)
2. Um byte 0x00
3. Um byte 0x01
4. Um byte 0xFF
5. Dois zeros consecutivos
6. Zero no meio de dados
7. FFs com zero no meio
8. Todos os bytes de 0 a 255
9. Dez zeros consecutivos
10. Dez FFs consecutivos

## Critérios de Validação

- O COBS codificado não deve conter zeros internos
- A decodificação deve ser perfeitamente reversível
- Todos os casos devem passar sem exceções

## Resultado Observado

- Casos testados: 10
- Falhas: 0
- **Estado: VALIDADO_SOFTWARE**
- Log: `jctm-005-log.txt`
- Código: `jctm_experimentos/test_jctm_005_cobs_extremos.py`

## Observação sobre o decodificador

O decodificador foi reforçado para rejeitar explicitamente:
- Entrada vazia
- Zero encontrado dentro do COBS
- Código COBS que ultrapassa o tamanho da entrada

Isso evita aceitação silenciosa de frames inválidos.

## Limitações

- Não testa frames com mais de 254 bytes (limite do COBS padrão)
- Não testa comportamento sob corrupção proposital (ver JCTM-006)
- Não testa integração com CRC ou JCTM

## Data da Execução

2026-08-28
