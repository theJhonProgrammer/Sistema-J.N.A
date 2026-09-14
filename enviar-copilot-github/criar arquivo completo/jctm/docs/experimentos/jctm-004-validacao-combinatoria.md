# JCTM-004 — Validação Combinatória do Pacote Completo

## Objetivo

Validar o ciclo completo JCTM + CRC-8 + COBS em uma amostra combinatória
ampliada, cobrindo todas as 1.024 combinações da matriz JCTM cruzadas com
valores representativos de timestamp e sequência.

## Escopo do Teste

- Combinações JCTM: 32 × 2 × 16 = 1.024
- Timestamps testados: 0, 1, 127, 255 (4 valores representativos)
- Sequências testadas: 0, 1, 127, 255 (4 valores representativos)
- **Total: 1.024 × 4 × 4 = 16.384 combinações**

## Observação sobre o termo "exaustivo"

Este teste **NÃO é exaustivo do pacote completo**, pois timestamp e sequência
possuem 256 valores possíveis cada (256 × 256 = 65.536 combinações).
O teste completo do pacote teria:

    32 × 2 × 16 × 256 × 256 = 268.435.456 combinações

Portanto, a classificação correta é **validação combinatória**, não exaustiva.

## Resultado Observado

- Casos testados: 16.384
- Falhas: 0
- Taxa de sucesso: 100%
- **Estado: VALIDADO_SOFTWARE**
- Log: `jctm-004-log.txt`
- Código: `jctm_experimentos/test_jctm_004_pacote_completo.py`

## Limitações

- Não testa todos os valores possíveis de timestamp e sequência
- Não testa transmissão física UART
- Não testa ruído eletromagnético
- Não testa perda de bytes
- Não valida desempenho ou consumo de energia

## Data da Execução

2026-08-28
