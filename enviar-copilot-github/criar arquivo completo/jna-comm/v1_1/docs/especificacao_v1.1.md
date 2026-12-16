# Especificação Formal: Protocolo J.N.A-Comm v1.1

**Versão:** 1.1
**Data:** 24/08/2026
**Status:** ✅ Validado em auditoria (18/18 após M-PROTOCOLO 2026-12-15; 14/14 histórico 24/08) e Bancada 07 (5/5 físicos de 24/08, firmware pré-M-PROTOCOLO; teto 124/164 não exercitado em placa)
**Autor:** Jhonatan

---

## 1. Mudanças v1.0 → v1.1

### 1.1 Delimitador Duplo

**v1.0:**
COBS([length_be16][payload][crc8]) + 0x00
**v1.1:**
0x00 + COBS([length_be16][payload][crc8]) + 0x00
### 1.2 Motivação

Proteção contra bytes espúrios acumulados antes da janela de transmissão (ex.: ruído em linha ociosa, FF de boot).

### 1.3 Compatibilidade

- **Escravo:** idêntico ao v1.0 [superado 2026-12-15: teto único 124/164, ver seção final] (quando recebe 0x00 com buffer vazio, apenas reseta)
- **Mestre:** adiciona 0x00 inicial em `buildTextFrame()`
- **Retrocompatível:** escravo v1.1 aceita frames v1.0 [limitado ao teto 124/164, ver seção final]

---

## 2. Formato do Frame v1.1
[0x00][COBS-encoded logical frame][0x00]
| Posição | Byte | Função |
|---|---|---|
| 0 | 0x00 | Delimitador inicial (descarta lixo anterior) |
| 1..n | COBS | Frame lógico codificado |
| n+1 | 0x00 | Delimitador final (fim de frame) |

---

## 3. Validações Realizadas

### 3.1 Auditoria Automatizada v1.1

- **Script:** `v1_1/tests/auditoria_v1_1.py`
- **Casos testados:**
  - Frame com delimitador duplo
  - Compatibilidade do escravo
  - Proteção contra lixo antes do frame
  - Casos de erro (CRC, truncamento)
  - Retrocompatibilidade com v1.0

### 3.2 Bancada Física

**Status:** ✅ 5 PASS / 0 FAIL (24/08/2026)

---

## 4. Limitações

- Não testado em ambiente com ruído eletromagnético intenso
- Não testado com outros microcontroladores
- Não testado em operação contínua > 24h

---

## 5. Changelog

### v1.1 (24/08/2026)

**Adicionado:**
- Delimitador inicial 0x00 antes do frame COBS
- Auditoria automatizada v1.1
- Documentação de retrocompatibilidade

**Mantido:**
- COBS, CRC-8/Maxim, pack6 (sem alterações)
- Escravo idêntico ao v1.0 [superado 2026-12-15: teto único 124/164, ver seção final]

**Validado:**
- Auditoria v1.1: [preencher após execução]
- Bancada: [preencher após execução]

## Teto único (2026-12-15, M-PROTOCOLO opção b)

`RX_MAX 128` → frame lógico máximo 127 → **payload ≤124 bytes** → **texto ≤164 caracteres**.
Retrocompatibilidade limitada ao teto novo: frames v1.0 dentro do teto são aceitos; payload >124 é rejeitado (`ERR:LIMIT`/overflow). O teto antigo de 255 está superado.
