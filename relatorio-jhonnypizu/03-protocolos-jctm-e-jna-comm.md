# 03 · Protocolos JCTM e J.N.A-Comm

## O que existe: três protocolos distintos e incompatíveis
1. **JCTM** — telemetria fixa [5|1|4]: sensor 0–31, status 0–1, valor 0–15
   [D/jctm/README.md:9]; frame COBS+CRC-8/MAXIM, 7 bytes no fio por leitura
   de 10 bits [D/jctm/jctm_experimentos/test_jctm_004_pacote_completo.py:101-111].
2. **J.N.A-Comm** — texto Pack6 (ASCII 32–95 em 6 bits/char) sobre COBS+CRC
   [D/jna-comm/docs/especificacao_v1.0.md:53-68]; exclui minúsculas e acentos,
   limitação reconhecida [D/jna-comm/docs/especificacao_v1.0.md:107].
   Break-even do Pack6 ~24 caracteres; "OLA" vira 8–9 bytes no fio.
3. **protocolo_jna.html** — simulação didática com checksum mod-7 e ACK/NAK
   [D/protocolo_jna.html:39-42,78-84]; não compartilha nada com os outros dois
   e a recuperação é premissa da simulação, não resultado.

## Valor
Nenhum primitivo novo: bitfields, SIXBIT, COBS, CRC-8/MAXIM e UART são prior
art consagrada. O valor é composição e processo: domínio enxuto e honesto,
defesa em camadas com taxonomia de erros, IDs estáveis de experimento,
correção de "exaustivo" para "combinatório"
[D/jctm/docs/experimentos/jctm-004-validacao-combinatoria.md:18-24] e
bring-up físico real com diagnóstico elétrico [D/jna-comm/docs/bancada-07.md:23-27].
Evidência de software confere textualmente: 1024/1024, 16.384 combinatórios,
10 casos COBS, 48 flips, auditorias 50/50 e 14/14. Hardware (UART-001–005,
Bancada 07 5/5) é relatado, com transcrições e firmwares faltantes.

## Limites e riscos (corrigir antes de produção)
- Elétrica: TX do Uno direto no RX do ESP32 sem divisor, repetido no README
  [D/jna-comm/README.md:45-48], contra o alerta da própria especificação —
  funcionou por anomalia de alimentação ~3,25V [D/jna-comm/docs/especificacao_v1.0.md:149-160].
  Não replicar sem medir. Para o mini robô: divisor sempre.
- Duplicação: raiz de jna-comm/ é cópia byte-idêntica da v1.0 embora o README
  declare v1.1 atual [D/jna-comm/README.md:5] — quem abre firmware/ pega a velha.
- Estado contraditório entre README, ESTADO-EVIDENCIAS e CHANGELOG da JCTM.
- Overflow potencial no receptor COBS, limites inconsistentes (255 vs buffer
  128), v1.1 superestimada ("pronto para produção" com 5 testes de bancada).
- Sem ACK/retry de aplicação, sem endereço/versão, timestamp de 8 bits sem
  semântica definida. CRC-8 não é segurança — o corpus admite
  [D/jctm/docs/experimentos/jctm-006-corrupcao-sistematica.md:63].
