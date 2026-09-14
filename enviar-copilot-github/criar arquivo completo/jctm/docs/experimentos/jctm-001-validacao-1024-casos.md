# JCTM-001 — Validação da matriz [5|1|4]

## Objetivo
Verificar se a codificação e a decodificação da matriz JCTM preservam todos os campos sem perda de informação (reversibilidade lossless).

## Estrutura da Matriz
```text
[ sensor_id: 5 bits ][ status: 1 bit ][ valor: 4 bits ]
Total = 10 bits
```

## Domínio testado
- `sensor_id`: 0 a 31 (32 valores)
- `status`: 0 ou 1 (2 valores)
- `valor`: 0 a 15 (16 valores)

## Quantidade de combinações
```text
32 × 2 × 16 = 1024 combinações únicas
```

## Resultado do Teste Exaustivo
- Casos testados: 1024
- Falhas na reconstrução: 0
- Taxa de sucesso: 100%
- Maior pacote gerado: 1023 (0x03FF / `1111111111` em binário)

## Estado
**✅ Validado em software por teste exaustivo.**

## Limitações deste experimento
Este experimento valida apenas a lógica matemática de empacotamento e desempacotamento em software. Ele **NÃO** valida:
- Codificação COBS
- Verificação CRC-8
- Transmissão física via UART
- Ligação elétrica Arduino–ESP32
- Resistência a ruído eletromagnético
- Desempenho (ciclos de clock) ou consumo de energia

## Próximos Passos
1. Testar rejeição de valores fora dos limites (fronteiras).
2. Validar empacotamento JCTM + CRC + COBS em Python.
3. Implementar e testar a transmissão física Arduino -> ESP32.
