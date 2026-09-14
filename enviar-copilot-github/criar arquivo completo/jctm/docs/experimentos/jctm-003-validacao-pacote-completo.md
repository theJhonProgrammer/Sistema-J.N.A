# JCTM-003 — Validação do Pacote Completo (JCTM + CRC-8 + COBS)

## Objetivo
Verificar se o ciclo completo de codificação, proteção e decodificação de dados funciona corretamente em software, incluindo a detecção de corrupção de dados.

## Componentes Testados
1. **Matriz JCTM [5|1|4]:** Empacotamento de `sensor_id` (5 bits), `status` (1 bit) e `valor` (4 bits).
2. **CRC-8/MAXIM:** Cálculo e verificação de integridade do payload.
3. **COBS (Consistent Overhead Byte Stuffed):** Codificação para eliminar bytes `0x00` internos e permitir delimitação segura de frames.

## Casos de Teste Executados
Foram testados 5 cenários representativos:
- Sensor 5 (Valores normais)
- Sensor 12 (Status de ALERTA)
- Sensor 3 (Valores baixos)
- Sensor 31 (Valores máximos dos campos: ID=31, Status=1, Valor=15)
- Sensor 0 (Valores mínimos: ID=0, Status=0, Valor=0)

Além disso, foi executado um **teste de corrupção proposital**, invertendo bits no payload codificado para verificar se o CRC-8 rejeitava o pacote.

## Resultados
- **Ciclos de ida e volta (Encode -> Decode):** 5/5 com sucesso.
- **Falhas de reconstrução:** 0.
- **Detecção de corrupção:** ✅ SUCESSO (O sistema rejeitou o pacote corrompido via verificação de CRC).

## Estado
**✅ Validado em software por teste de ciclo completo.**

## Limitações deste experimento
Este teste valida a lógica de software em um ambiente controlado (Termux/Python). Ele **NÃO** valida:
- Transmissão física via UART (Arduino ↔ ESP32).
- Resistência a ruído eletromagnético real.
- Desempenho em tempo real (ciclos de clock) em microcontroladores de 8 ou 32 bits.
- Consumo de energia.

## Próximos Passos
1. Implementar e testar a transmissão física Arduino Uno → ESP32.
2. Validar o divisor de tensão e a integridade do sinal na UART.
3. Testar recuperação de sincronismo após perda de bytes (resync).

## Arquivos Relacionados
- Script de teste: `jctm_experimentos/test_pacote_completo.py`
- Log de execução: `docs/experimentos/jctm-003-log-pacote-completo.txt`
- Documento anterior: `jctm-002-validacao-limites.md`

## Data
2026-08-28
