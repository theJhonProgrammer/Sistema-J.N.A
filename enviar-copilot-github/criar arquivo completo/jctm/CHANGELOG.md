# Histórico de Alterações

## 2026-08-28

### Validação de Software Completa

- ✅ Criado o diretório específico `jctm/`
- ✅ JCTM-001: Validada a matriz [5|1|4] em 1.024 combinações
- ✅ JCTM-002: Adicionados testes de limites e rejeição de valores inválidos
- ✅ JCTM-002: Confirmado limite máximo de 10 bits (1023)
- ✅ JCTM-003: Adicionado teste de pacote JCTM + CRC-8 + COBS (5 casos)
- ✅ JCTM-004: Validação combinatória do pacote completo (16.384 casos)
- ✅ JCTM-005: Validação COBS em 10 casos extremos
- ✅ JCTM-006: Corrupção sistemática de bit único (48/48 rejeitados)
- ✅ Corrigida a interpretação de timestamp e temperatura da versão anterior
- ✅ Separado o escopo da JCTM dos módulos `jna-comm` e `jna-matrix`
- ✅ Removido arquivo incompleto `jctm-006-cor`
- ✅ Registrado ambiente de execução (Python, sistema, dispositivo)

### Validação de Hardware Completa

- ✅ UART-001: Transmissão de bytes conhecidos (0x55 0xAA 0x00 0xFF) validada
- ✅ UART-002: Frame JCTM fixo (sensor_id=5, status=0, valor=9) decodificado corretamente
- ✅ UART-003: Vários frames com valores mínimos, intermediários e máximos (0, 5, 12, 31)
- ✅ UART-004: Corrupção proposital com 100% de detecção e 100% de recuperação
- ✅ Divisor de tensão (1kΩ + 2kΩ) protegendo ESP32 (3.3V) do Arduino (5V)
- ✅ Caminho completo validado: Arduino → UART → COBS → CRC → JCTM → ESP32

### Pendências

- ⏳ UART-005: Perda de bytes e recuperação de sincronismo
- ⏳ Comparação de tamanho e desempenho com formato textual
- ⏳ Teste de operação prolongada (estabilidade em horas/dias)

## Regras de Versionamento

- IDs de experimentos são estáveis (JCTM-001, JCTM-002, ...)
- Se houver correção, criar nova versão (ex: JCTM-003 v1.1)
- Nunca reutilizar número de experimentos antigos
- Cada resultado deve ter log, relatório e código associados
