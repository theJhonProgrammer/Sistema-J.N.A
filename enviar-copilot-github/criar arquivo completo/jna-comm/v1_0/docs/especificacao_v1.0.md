# Especificação Formal: Protocolo J.N.A-Comm v1.0

**Versão:** 1.0
**Data:** 24/08/2026
**Status:** Validado para o escopo testado
**Autor:** Jhonatan

---

## 1. Visão Geral

O J.N.A-Comm é um protocolo serial customizado para comunicação confiável entre microcontroladores, projetado para ambientes de recursos limitados (RAM ≤ 2KB, flash ≤ 32KB).

### 1.1 Objetivos

- Enquadramento robusto de mensagens em fluxo serial contínuo
- Detecção de corrupção via CRC
- Compressão de texto para economia de banda
- Recuperação automática após erros
- Diagnóstico preciso de falhas

### 1.2 Não-Objetivos

- Criptografia ou segurança ativa
- Comunicação multi-mestre ou arbitramento
- Garantia de entrega em tempo real
- Compatibilidade com padrões industriais (Modbus, CAN, etc.)

---

## 2. Arquitetura em Camadas
┌─────────────────────────────────────┐
│   Aplicação                          │
│   (comandos, respostas, telemetria)  │
├─────────────────────────────────────┤
│   Codificação                        │
│   (pack6: ASCII 32-95 → 6 bits)      │
├─────────────────────────────────────┤
│   Integridade                        │
│   (CRC-8/Maxim: polinômio 0x8C)      │
├─────────────────────────────────────┤
│   Enquadramento                      │
│   (COBS + delimitador 0x00)          │
├─────────────────────────────────────┤
│   Física                             │
│   (UART: 115200 baud, 8N1)           │
└─────────────────────────────────────┘
---

## 3. Formato do Frame

### 3.1 Estrutura Lógica
[length_be16][payload][crc8]
| Campo | Tamanho | Descrição |
|---|---|---|
| length_be16 | 2 bytes | Tamanho do payload (big-endian) |
| payload | 1-255 bytes | Dados da mensagem |
| crc8 | 1 byte | CRC-8/Maxim sobre [length][payload] |

### 3.2 Payload Textual
[num_chars (1 byte)][pack6(text)]
| Campo | Tamanho | Descrição |
|---|---|---|
| num_chars | 1 byte | Número de caracteres do texto |
| pack6(text) | ⌈n×6/8⌉ bytes | Texto compactado em 6 bits/char |

### 3.3 Frame Físico (COBS-encoded)
COBS([length_be16][payload][crc8]) + 0x00
O byte `0x00` final é o delimitador externo que indica fim de frame.

---

## 4. Componentes

### 4.1 COBS (Consistent Overhead Byte Stuffing)

**Função:** Remover bytes 0x00 do frame lógico para permitir uso de 0x00 como delimitador.

**Overhead máximo:** 1 byte a cada 254 bytes de dados + 1 byte final.

**Propriedades:**
- Nunca produz 0x00 no meio do frame
- Preserva zeros consecutivos
- Decodificação determinística

### 4.2 CRC-8/Maxim

**Polinômio:** x⁸ + x⁵ + x⁴ + 1 (0x8C refletido)
**Valor inicial:** 0x00
**Cobertura:** [length_be16][payload]

**Capacidade de detecção:**
- Bit-flip único: 100%
- Burst de até 8 bits: ~100%
- Erros aleatórios: ~99.6%

### 4.3 Pack6

**Função:** Comprimir caracteres ASCII imprimíveis (32-95) em 6 bits.

**Faixa válida:**
- Mínimo: espaço (ASCII 32) → valor 0 → `000000`
- Máximo: underscore (ASCII 95) → valor 63 → `111111`

**Economia:** ~25% de banda vs. ASCII de 8 bits.

**Restrição:** Caracteres fora da faixa (acentos, newline, tab, etc.) são rejeitados.

---

## 5. Tabela de Erros

| Código | Causa | Ação do Escravo |
|---|---|---|
| ERR:COBS | Frame COBS inválido ou byte espúrio antes do frame | Responde ERR:COBS, aguarda próximo 0x00 |
| ERR:SHORT | Frame lógico < 3 bytes | Responde ERR:SHORT |
| ERR:LIMIT | Payload > 255 bytes | Responde ERR:LIMIT |
| ERR:LEN | Tamanho declarado ≠ tamanho real | Responde ERR:LEN |
| ERR:CRC | CRC não confere | Responde ERR:CRC |
| ERR:PACK | Pack6 inválido ou inconsistente | Responde ERR:PACK |
| ERR:OVERFLOW | Buffer > 128 bytes sem delimitador | Responde ERR:OVERFLOW |

**Comportamento especial:**
- Delimitador 0x00 com buffer vazio: escravo não responde (silêncio)
- Isso permite uso de 0x00 como "sync" sem gerar resposta espúria

---

## 6. Limites Operacionais

| Parâmetro | Valor | Observação |
|---|---|---|
| Baud rate | 115200 | Testado; outros valores não validados |
| Payload máximo | 255 bytes | Limitado por length_be16 (1 byte no payload textual) |
| Buffer de recepção | 128 bytes | Acima disso: ERR:OVERFLOW |
| Timeout do mestre | 1500 ms | Configurável via RESPONSE_TIMEOUT_MS |
| Caracteres válidos | ASCII 32-95 | 64 caracteres (espaço até underscore) |
| Número máximo de caracteres | 255 | Limitado por num_chars (1 byte) |

---

## 7. Requisitos Elétricos

### 7.1 Níveis Lógicos

| Sinal | Nível Seguro | Observação |
|---|---|---|
| ESP32 TX → Uno RX | 3.3V | Direto, sem proteção |
| Uno TX → ESP32 RX | **≤ 3.6V** | **Obrigatório divisor ou conversor** |

### 7.2 Proteção do RX do ESP32

**⚠️ Crítico:** O ESP32 tolera no máximo 3.6V nos pinos GPIO. Um Arduino Uno operando a 5V no TX pode danificar o ESP32.

**Soluções:**
1. Divisor resistivo (1kΩ + 2kΩ): 5V → ~3.3V
2. Conversor de nível lógico (bidirecional)
3. Alimentar o Uno a 3.3V (se suportado)

**Nota da Bancada 07:** A ligação direta sem divisor funcionou porque o TX do Uno estava em ~3.25V (anomalia de alimentação). Isso não é comportamento padrão e não deve ser replicado sem medição prévia.

### 7.3 Aterramento

- GND comum obrigatório entre mestre e escravo
- Sem GND comum: comunicação instável ou inexistente

---

## 8. Validação

### 8.1 Auditoria de Software

- **Script:** `tests/auditoria_jna_comm.py`
- **Resultado:** 50 PASS / 0 FAIL
- **Cobertura:** pack6/unpack6, COBS, CRC, casos de borda

### 8.2 Ensaio Físico (Bancada 07)

- **Data:** 24/08/2026
- **Configuração:** ESP32 ↔ Arduino Uno @ 115200, 8N1
- **Resultado:** 5 PASS / 0 FAIL
- **Log:** ver `docs/bancada-07.md`

### 8.3 Formulação Técnica

> O J.N.A-Comm foi validado por testes matemáticos, simulação automatizada e ensaio físico entre ESP32 e Arduino Uno, obtendo 50/50 casos aprovados na auditoria de software e 5/5 testes aprovados na Bancada 07.

---

## 9. Limitações Conhecidas (Não Validadas)

Os seguintes cenários **não foram testados** e podem apresentar falhas:

- Ruído eletromagnético intenso (motores, relés, RF)
- Perda de alimentação durante transmissão
- Mau contato intermitente nos fios
- Sobretensão no RX do ESP32 (> 3.6V)
- Incompatibilidade com outros microcontroladores
- Colisão de transmissão simultânea (mestre + escravo ao mesmo tempo)
- Mensagens acima de 255 bytes
- Baud rates diferentes de 115200
- Operação contínua por longos períodos (> 24h)

---

## 10. Changelog

### v1.0 (24/08/2026)

**Adicionado:**
- Especificação formal completa
- Arquitetura em 5 camadas
- Tabela de erros com 7 códigos
- Limites operacionais documentados
- Requisitos elétricos com alerta de proteção RX

**Validado:**
- Auditoria automatizada: 50/50 PASS
- Bancada 07: 5/5 PASS
- pack6/unpack6 como inversos matemáticos
- CRC-8/Maxim com detecção de 100% bit-flip único
- COBS em casos normais e extremos
- Recuperação após erros
- Filtro de sincronização (byte 0xFF de boot)

**Não validado (ver seção 9):**
- Ruído elétrico intenso
- Colisões de transmissão
- Mensagens > 255 bytes
- Outros baud rates
- Outros microcontroladores

---

## 11. Referências

- `docs/protocolo.md` — visão geral do protocolo
- `docs/bancada-07.md` — relatório da validação física
- `tests/auditoria_jna_comm.py` — script de auditoria
- `tests/resultados/auditoria_20260824.txt` — log da auditoria
- `firmware/escravo_uno.ino` — implementação Arduino Uno
- `firmware/mestre_esp32.ino` — implementação ESP32

---

## 12. Licença e Autoria

**Autor:** Jhonatan
**Data:** 24/08/2026
**Status:** Validação completa para o escopo testado

Este protocolo é fornecido "como está", sem garantias além das validações descritas neste documento.

---

## Apêndice A: Exemplo de Frame

Texto: `"OLA"`
1.
Texto original:        "OLA"
2.
Pack6:                 BE C8 40
3.
Payload:               03 BE C8 40
4.
Frame lógico:          00 04 03 BE C8 40 5B
5.
COBS-encoded:          01 07 04 03 BE C8 40 5B
6.
Frame físico final:    01 07 04 03 BE C8 40 5B 00
Decomposição:
- `01` — code COBS (bloco vazio antes do primeiro 0x00)
- `07` — code COBS (6 bytes não-nulos após o 0x00)
- `04` — length MSB (0)
- `03` — length LSB (3)
- `03` — num_chars (3)
- `BE C8 40` — pack6("OLA")
- `5B` — CRC-8/Maxim
- `00` — delimitador externo
