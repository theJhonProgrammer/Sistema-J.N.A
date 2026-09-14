# JCTM-002 — Validação de Limites e Rejeição de Valores Inválidos

## Objetivo
Verificar se a implementação da matriz JCTM [5|1|4] rejeita corretamente valores fora do domínio definido e respeita o limite máximo de 10 bits.

## Domínio Definido
- `sensor_id`: 0 a 31 (5 bits)
- `status`: 0 ou 1 (1 bit)
- `valor`: 0 a 15 (4 bits)

## Teste 1: Rejeição de Valores Inválidos

### Valores Testados
```python
testes_invalidos = [
    (-1, 0, 0),   # sensor_id negativo
    (32, 0, 0),   # sensor_id fora do limite (32 > 31)
    (0, -1, 0),   # status negativo
    (0, 2, 0),    # status fora do limite (2 > 1)
    (0, 0, -1),   # valor negativo
    (0, 0, 16),   # valor fora do limite (16 > 15)
]
```

### Resultado
```text
✅ Rejeitou corretamente: (-1, 0, 0)
✅ Rejeitou corretamente: (32, 0, 0)
✅ Rejeitou corretamente: (0, -1, 0)
✅ Rejeitou corretamente: (0, 2, 0)
✅ Rejeitou corretamente: (0, 0, -1)
✅ Rejeitou corretamente: (0, 0, 16)

✅ SUCESSO: O sistema protege corretamente contra dados fora dos limites.
```

## Teste 2: Limite Máximo de 10 Bits

### Verificação
```python
maior_pacote = 0
melhor_combinacao = (0, 0, 0)

for sensor_id in range(32):
    for status in range(2):
        for valor in range(16):
            pacote = codificar_jctm(sensor_id, status, valor)
            if pacote > maior_pacote:
                maior_pacote = pacote
                melhor_combinacao = (sensor_id, status, valor)
```

### Resultado
```text
Maior pacote gerado: 1023
Hexadecimal: 0x3ff
Binário (10 bits): 1111111111
Combinação que gerou: sensor_id=31, status=1, valor=15

✅ SUCESSO: Todos os pacotes cabem perfeitamente em 10 bits (<= 1023).
```

### Verificação Matemática
```text
2¹⁰ - 1 = 1023
[11111 | 1 | 1111] = 1111111111 (binário)
```

## Estado
**✅ Validado em software por teste exaustivo.**

A implementação da JCTM [5|1|4]:
- Rejeita corretamente valores fora do domínio
- Respeita o limite máximo de 10 bits
- A codificação é reversível sem perda para todas as combinações válidas do domínio definido

## Limitações
Este teste valida apenas a lógica de validação de limites. Não testa:
- Codificação COBS
- Verificação CRC-8
- Transmissão física via UART
- Resistência a ruído
- Perda de bytes

## Arquivos Relacionados
- Script de teste: `jctm_experimentos/test_jctm_invalidos.py`
- Script de teste: `jctm_experimentos/test_jctm_max_bits.py`
- Documento anterior: `jctm-001-validacao-1024-casos.md`

## Data
2026-08-28
