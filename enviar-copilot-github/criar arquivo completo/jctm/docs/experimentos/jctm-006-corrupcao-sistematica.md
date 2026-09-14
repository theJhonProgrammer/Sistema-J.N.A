# JCTM-006 — Corrupção Sistemática de Bits

## Objetivo

Verificar se alterações de um único bit em cada posição testada são rejeitadas
pelo processamento do frame.

## Procedimento

Foi criado um frame válido com:

    sensor_id = 5
    status    = 0
    valor     = 9
    timestamp = 10
    sequência = 0

Foram aplicadas oito máscaras de alteração em cada byte do frame (exceto o
delimitador final):

    0x01, 0x02, 0x04, 0x08,
    0x10, 0x20, 0x40, 0x80

O delimitador final (0x00) não foi alterado, pois sua modificação afeta
apenas a sincronização do frame, não a integridade do conteúdo protegido.

## Cálculo do Total de Alterações

- Bytes alteráveis no frame: 6
- Máscaras por byte: 8
- **Total: 6 × 8 = 48 alterações testadas**

## Resultado Observado

- Alterações testadas: 48
- Frames rejeitados: 48
- Aceitos incorretamente: 0
- **Taxa de rejeição: 100%**
- **Estado: VALIDADO_SOFTWARE**
- Log: `jctm-006-log.txt`
- Código: `jctm_experimentos/test_jctm_006_corrupcao_sistematica.py`

## Interpretação

Todas as alterações de bit único realizadas neste teste foram rejeitadas.
A rejeição pode ocorrer por:
- Detecção de CRC inválido
- Detecção de frame malformado pelo COBS
- Detecção de tamanho inválido

O teste atual registra a rejeição do frame, mas não classifica qual camada
específica detectou cada alteração.

## Limitações

Este teste **NÃO cobre**:
- Todas as combinações de múltiplos bits alterados simultaneamente
- Todos os frames possíveis (apenas um frame específico foi usado)
- Ruído físico real na UART
- Perda de bytes durante transmissão
- Duplicação de bytes
- Transmissão UART real (Arduino → ESP32)
- Segurança criptográfica (CRC não é mecanismo criptográfico)

## Formulação Correta do Resultado

> "Todas as 48 alterações de bit único testadas foram rejeitadas pelo
> processamento do frame."

**NÃO se deve afirmar que "o CRC detecta todas as corrupções possíveis"**,
pois o teste cobriu apenas um subconjunto específico.

## Data da Execução

2026-08-28
