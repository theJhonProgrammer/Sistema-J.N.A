# UART-005 — Frame Truncado e Recuperação de Sincronismo

## Objetivo
Verificar se o receptor ESP32 rejeita um frame truncado e recupera o
processamento no próximo delimitador `0x00`.

## Procedimento
O Arduino enviou repetidamente:
- 3 frames válidos
- 1 frame truncado (simulação controlada de perda de bytes)
- 3 frames válidos

## Resultado Observado
- Frames válidos aceitos: 126
- Frames truncados rejeitados: 21
- Aceitos incorretamente: 0
- Recuperações observadas: 21
- Mensagem de erro: `tamanho decodificado inválido`

A sequência de contadores demonstrou que, após cada rejeição, os frames
seguintes continuaram sendo aceitos sem intervenção manual.

## Estado
`VALIDADO_HARDWARE` (Cenário Controlado)

## Interpretação
O receptor descartou cada frame truncado ao encontrar o delimitador `0x00`,
limpou o buffer e voltou a aceitar frames válidos subsequentes.

## Limitações
Este teste não representa perda aleatória produzida por ruído no canal físico.
A truncagem foi inserida deliberadamente no transmissor antes do envio.

Não foram testados:
- Múltiplos frames truncados consecutivos;
- Perda de bytes no meio de uma transmissão física real (ruído EMI);
- Diferentes velocidades UART (ex: 115200 baud);
- Operação prolongada (estabilidade em horas/dias);
- Todos os 1024 valores possíveis da JCTM fisicamente.

## Evidência
- Log: `uart-005-log-transcricao.txt`
- Transmissor: Arduino Uno
- Receptor: ESP32
- Baud rate: 9600
- Formato: SERIAL_8N1

## Data
2026-08-28
