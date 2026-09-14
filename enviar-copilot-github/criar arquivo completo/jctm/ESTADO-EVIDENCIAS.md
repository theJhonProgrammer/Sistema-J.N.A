# Estado das Evidências da JCTM

| ID | Tema | Ambiente | Resultado | Estado |
|---|---|---|---|---|
| JCTM-001 | Ida e volta | Python/Termux | 1024/1024 | VALIDADO_SOFTWARE |
| JCTM-002 | Limites | Python/Termux | inválidos rejeitados | VALIDADO_SOFTWARE |
| JCTM-002 | Tamanho | Python/Termux | máximo 1023 | VALIDADO_SOFTWARE |
| JCTM-003 | Pacote representativo | Python/Termux | 5/5 + corrupção detectada | VALIDADO_SOFTWARE |
| JCTM-004 | Pacote combinatório | Python/Termux | 16.384/16.384 | VALIDADO_SOFTWARE |
| JCTM-005 | COBS extremo | Python/Termux | 10/10 | VALIDADO_SOFTWARE |
| JCTM-006 | Corrupção de bit único | Python/Termux | 48/48 rejeitados | VALIDADO_SOFTWARE |
| UART-001 | Bytes conhecidos | Arduino → ESP32 | 0x55 0xAA 0x00 0xFF recebidos | VALIDADO_HARDWARE |
| UART-002 | Frame JCTM fixo | Arduino → ESP32 | Frame decodificado corretamente | VALIDADO_HARDWARE |
| UART-003 | Vários frames | Arduino → ESP32 | 4 frames decodificados repetidamente | VALIDADO_HARDWARE |
| UART-004 | Corrupção proposital | Arduino → ESP32 | Rejeição por CRC e recuperação | VALIDADO_HARDWARE |
| UART-005 | Frame truncado e recuperação | Arduino → ESP32 | 21 rejeitados, 126 válidos, 21 recuperações | VALIDADO_HARDWARE |

## Estado do Hardware
**Validação de bancada controlada concluída.**
UART-001 a UART-005 foram validados com sucesso em cenários controlados.

## Pendências (Ambiente Real / Prolongado)
- Perda aleatória real de bytes (ruído de canal);
- Ruído físico eletromagnético;
- Operação prolongada (estabilidade de memória e timing);
- Medição de taxa de erro de bit (BER);
- Comparação de desempenho (JCTM vs Strings JSON/CSV).

## Significado dos Estados
- `VALIDADO_SOFTWARE`: passou em código executado (Python/Termux)
- `VALIDADO_HARDWARE`: passou na plataforma física indicada (cenário controlado)
- `PENDENTE`: ainda não testado

## Data da Última Atualização
2026-08-28
