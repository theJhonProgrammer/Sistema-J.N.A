#!/usr/bin/env python3
"""
Auditoria automatizada do protocolo J.N.A-Comm v1.1 (delimitador duplo)
Testa casos de borda + nova estrutura de frame.
"""

PASS_COUNT = 0
FAIL_COUNT = 0

def check(description, condition, detail=""):
    global PASS_COUNT, FAIL_COUNT
    if condition:
        PASS_COUNT += 1
        print(f"[PASS] {description}")
    else:
        FAIL_COUNT += 1
        print(f"[FAIL] {description}")
        if detail:
            print(f"       {detail}")

# ============================================================
# Implementação fiel ao C do protocolo v1.1
# ============================================================

def crc8_maxim(data: bytes) -> int:
    crc = 0
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0x8C if (crc & 1) else (crc >> 1)
    return crc & 0xFF

def pack6(text: str):
    out = bytearray()
    bb, bc = 0, 0
    for ch in text:
        v = ord(ch) - 32
        if v < 0 or v > 63:
            return None
        for b in range(5, -1, -1):
            bit = (v >> b) & 1
            bb = ((bb << 1) | bit) & 0xFF
            bc += 1
            if bc == 8:
                out.append(bb)
                bb, bc = 0, 0
    if bc > 0:
        out.append((bb << (8 - bc)) & 0xFF)
    return bytes(out)

def unpack6(data: bytes, n: int):
    bits = "".join(f"{b:08b}" for b in data)
    out = ""
    for i in range(n):
        chunk = bits[i*6:i*6+6]
        if len(chunk) < 6:
            return None
        out += chr(int(chunk, 2) + 32)
    return out

def cobs_encode(data: bytes) -> bytes:
    out = bytearray([0])
    ci = 0
    code = 1
    for byte in data:
        if byte == 0:
            out[ci] = code
            ci = len(out)
            out.append(0)
            code = 1
        else:
            out.append(byte)
            code += 1
            if code == 0xFF:
                out[ci] = code
                ci = len(out)
                out.append(0)
                code = 1
    out[ci] = code
    return bytes(out)

def cobs_decode(frame: bytes):
    if len(frame) == 0:
        return None
    out = bytearray()
    ii = 0
    n = len(frame)
    while ii < n:
        code = frame[ii]
        if code == 0:
            return None
        ii += 1
        copy = code - 1
        if ii + copy > n:
            return None
        if len(out) + copy > 127:  # LOGICAL_MAX, fiel ao firmware
            return None
        out += frame[ii:ii+copy]
        ii += copy
        if code < 0xFF and ii < n:
            if len(out) >= 127:  # guarda de byte unico, fiel ao firmware
                return None
            out.append(0)
    return bytes(out)

# ============================================================
# v1.1: build_frame com delimitador duplo
# ============================================================
def build_frame_v1_1(text: str, corrupt_crc=False):
    """Frame v1.1: 0x00 + COBS([length][payload][crc]) + 0x00"""
    if len(text) > 164:  # TEXT_MAX teto unico
        return None
    packed = pack6(text)
    if packed is None:
        return None
    payload = bytes([len(text)]) + packed
    pl = len(payload)
    logical = bytes([pl >> 8, pl & 0xFF]) + payload
    crc = crc8_maxim(logical)
    if corrupt_crc:
        crc ^= 0x01
    logical_full = logical + bytes([crc])
    encoded = cobs_encode(logical_full)
    return bytes([0x00]) + encoded + bytes([0x00])

def build_frame_v1_0(text: str):
    """Frame v1.0: COBS([length][payload][crc]) + 0x00"""
    packed = pack6(text)
    if packed is None:
        return None
    payload = bytes([len(text)]) + packed
    pl = len(payload)
    logical = bytes([pl >> 8, pl & 0xFF]) + payload
    crc = crc8_maxim(logical)
    logical_full = logical + bytes([crc])
    encoded = cobs_encode(logical_full)
    return encoded + bytes([0x00])

# ============================================================
# Simulação do escravo - CORRIGIDA
# Processa TODOS os bytes e retorna a ÚLTIMA resposta
# (reflete o comportamento real do escravo que continua após erros)
# ============================================================
def simulate_slave(frame_bytes):
    """Simula o loop do escravo processando todos os bytes."""
    rx_buffer = bytearray()
    rx_overflow = False
    last_response = "INCOMPLETE"
    
    for b in frame_bytes:
        if b == 0x00:
            if rx_overflow:
                rx_overflow = False
                rx_buffer = bytearray()
                last_response = "ERR:OVERFLOW"
                continue
            if len(rx_buffer) == 0:
                # Delimitador com buffer vazio: apenas reseta (sem resposta)
                continue
            
            # Tenta decodificar
            logical = cobs_decode(bytes(rx_buffer))
            rx_buffer = bytearray()  # SEMPRE reseta após delimitador
            
            if logical is None:
                last_response = "ERR:COBS"
                continue  # Escravo real continua processando
            
            if len(logical) < 3:
                last_response = "ERR:SHORT"
                continue
            
            pl = (logical[0] << 8) | logical[1]
            if pl > 124:  # teto unico 2026-12-15
                last_response = "ERR:LIMIT"
                continue
            
            if len(logical) != 2 + pl + 1:
                last_response = "ERR:LEN"
                continue
            
            crc_recv = logical[2 + pl]
            crc_calc = crc8_maxim(logical[:2 + pl])
            if crc_recv != crc_calc:
                last_response = "ERR:CRC"
                continue
            
            if pl < 1:
                last_response = "ERR:PACK"
                continue
            
            nc = logical[2]
            pk = (nc * 6 + 7) // 8
            if 1 + pk != pl:
                last_response = "ERR:PACK"
                continue
            
            text = unpack6(logical[3:3+pk], nc)
            if text is None:
                last_response = "ERR:PACK"
                continue
            
            last_response = f"TEXT:{text}"
        else:
            if len(rx_buffer) < 128:
                rx_buffer.append(b)
            else:
                rx_overflow = True
    
    return last_response

# ============================================================
# Testes v1.1
# ============================================================
print("\n=== 1. FRAME v1.1 COM DELIMITADOR DUPLO ===")

frame_ola = build_frame_v1_1("OLA")
expected_v1_1 = bytes.fromhex("0001070403BEC8405B00")
check("Frame v1.1 'OLA' = 00 01 07 04 03 BE C8 40 5B 00",
      frame_ola == expected_v1_1,
      f"obtido: {frame_ola.hex() if frame_ola else 'None'}")

check("Frame v1.1 começa com 0x00 (delimitador inicial)",
      frame_ola[0] == 0x00)

check("Frame v1.1 termina com 0x00 (delimitador final)",
      frame_ola[-1] == 0x00)

print("\n=== 2. COMPATIBILIDADE DO ESCRAVO ===")

check("Escravo decodifica frame v1.1 'OLA' corretamente",
      simulate_slave(build_frame_v1_1("OLA")) == "TEXT:OLA")

check("Escravo decodifica frame v1.1 'OLA MUNDO' corretamente",
      simulate_slave(build_frame_v1_1("OLA MUNDO")) == "TEXT:OLA MUNDO")

check("Escravo decodifica frame v1.1 'FIM' corretamente",
      simulate_slave(build_frame_v1_1("FIM")) == "TEXT:FIM")

print("\n=== 3. DELIMITADOR DUPLO: PROTEÇÃO CONTRA LIXO ===")

# Lixo antes do frame: escravo responde ERR:COBS para o lixo,
# mas CONTINUA e processa o frame válido corretamente
frame_com_lixo = bytes([0xFF, 0xAA, 0x55]) + build_frame_v1_1("OLA")
check("Lixo antes do frame v1.1: escravo recupera e decodifica 'OLA'",
      simulate_slave(frame_com_lixo) == "TEXT:OLA")

# Comparação com v1.0: lixo antes causaria ERR:COBS e pararia
frame_v1_0_com_lixo = bytes([0xFF, 0xAA, 0x55]) + build_frame_v1_0("OLA")
result_v1_0 = simulate_slave(frame_v1_0_com_lixo)
check(f"v1.0 com lixo antes → ERR:COBS (comparação)",
      result_v1_0 == "ERR:COBS",
      f"obtido: {result_v1_0}")

# Múltiplos lixos antes do frame
frame_multi_lixo = bytes([0xFF]) + bytes([0xAA, 0xBB]) + build_frame_v1_1("RECUPERA")
check("Múltiplos lixos antes: escravo recupera e decodifica 'RECUPERA'",
      simulate_slave(frame_multi_lixo) == "TEXT:RECUPERA")

print("\n=== 4. CASOS DE ERRO v1.1 ===")

frame_corrupt = bytearray(build_frame_v1_1("OLA"))
frame_corrupt[-2] ^= 0x01
check("Escravo retorna ERR:CRC para CRC adulterado (v1.1)",
      simulate_slave(bytes(frame_corrupt)) == "ERR:CRC")

check("Escravo não responde a delimitadores vazios consecutivos",
      simulate_slave(bytes([0x00, 0x00, 0x00])) == "INCOMPLETE")

frame_trunc = build_frame_v1_1("OLA")[:-1]
check("Frame v1.1 sem delimitador final = INCOMPLETE",
      simulate_slave(frame_trunc) == "INCOMPLETE")

print("\n=== 5. RETROCOMPATIBILIDADE ===")

check("Escravo v1.1 aceita frame v1.0 (retrocompatibilidade)",
      simulate_slave(build_frame_v1_0("OLA")) == "TEXT:OLA")

print("\n=== 6. RECUPERAÇÃO APÓS ERRO ===")

# Frame inválido seguido de frame válido: escravo recupera
frame_seq = build_frame_v1_1("OLA", corrupt_crc=True) + build_frame_v1_1("FIM")
check("Frame CRC inválido + frame válido: escravo recupera com 'FIM'",
      simulate_slave(frame_seq) == "TEXT:FIM")


print("\n=== 7. TETO UNICO (2026-12-15, opcao b) ===")
check("Texto 164 aceita", simulate_slave(build_frame_v1_1("A"*164)) == "TEXT:"+"A"*164)
check("Texto 165 rejeita na construcao", build_frame_v1_1("A"*165) is None)
check("Codificado 129 overflow", simulate_slave(bytes([0xFF]*129+[0x00])) == "ERR:OVERFLOW")
check("Truncado/vazio ERR:COBS ou INCOMPLETE", simulate_slave(bytes([0x05,0x41,0x00])) == "ERR:COBS")

# ============================================================
# Relatório final
# ============================================================
print("\n" + "=" * 60)
print(f"=== RESULTADO AUDITORIA v1.1: {PASS_COUNT} PASS / {FAIL_COUNT} FAIL ===")
print("=" * 60)

if FAIL_COUNT == 0:
    print("✅ Protocolo v1.1 validado em todos os casos.")
else:
    print(f"⚠️  {FAIL_COUNT} casos falharam. Revisar acima.")
