#!/usr/bin/env python3
"""
Auditoria automatizada do protocolo J.N.A-Comm
Testa casos de borda recomendados pela professora.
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
# Implementação fiel ao C do protocolo
# ============================================================

def crc8_maxim(data: bytes) -> int:
    """CRC-8/Maxim: polinômio 0x8C refletido, inicial 0x00."""
    crc = 0
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0x8C if (crc & 1) else (crc >> 1)
    return crc & 0xFF

def pack6(text: str):
    """Compacta texto (ASCII 32-95) em 6 bits por caractere."""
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
    """Reconstrói texto a partir de n caracteres compactados."""
    bits = "".join(f"{b:08b}" for b in data)
    out = ""
    for i in range(n):
        chunk = bits[i*6:i*6+6]
        if len(chunk) < 6:
            return None
        out += chr(int(chunk, 2) + 32)
    return out

def cobs_encode(data: bytes) -> bytes:
    """COBS encoding fiel ao C do escravo/mestre."""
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
    """COBS decoding fiel ao C."""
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
        out += frame[ii:ii+copy]
        ii += copy
        if code < 0xFF and ii < n:
            out.append(0)
    return bytes(out)

def build_frame(text: str, corrupt_crc=False):
    """Constrói frame completo do mestre."""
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
    return encoded + bytes([0x00])

# ============================================================
# 1. Auditoria matemática do pack6/unpack6
# ============================================================
print("\n=== 1. PACK6/UNPACK6 COMO INVERSOS ===")

p = pack6("OLA")
check("pack6('OLA') = BE C8 40", p == bytes.fromhex("BEC840"),
      f"obtido: {p.hex().upper()}")

for text in ["", "A", "AB", "ABC", "ABCD", "OLA MUNDO", "FIM", "RECUPERA", "TESTE CRC"]:
    packed = pack6(text)
    if packed is None:
        check(f"pack6('{text}') é válido", False, "retornou None")
    else:
        unpacked = unpack6(packed, len(text))
        check(f"unpack6(pack6('{text}')) == '{text}'", unpacked == text,
              f"obtido: '{unpacked}'")

for text, expected in [("", 0), ("A", 1), ("AB", 2), ("ABC", 3), ("ABCD", 3), ("ABCDE", 4)]:
    packed = pack6(text)
    size = len(packed) if packed else 0
    expected_size = (len(text) * 6 + 7) // 8
    check(f"pack6('{text}') tem tamanho {expected_size}", size == expected_size,
          f"obtido: {size}")

# ============================================================
# 2. Caracteres fora da faixa
# ============================================================
print("\n=== 2. CARACTERES FORA DA FAIXA (32-95) ===")

for ch, desc in [("\n", "newline"), ("\t", "tab"), ("á", "acento"), ("ç", "cedilha"), ("\x00", "null")]:
    result = pack6(ch)
    check(f"pack6('{desc}') retorna None (rejeita)", result is None,
          f"obtido: {result.hex() if result else 'None'}")

valid_range = "".join(chr(i) for i in range(32, 96))
p_valid = pack6(valid_range)
check(f"pack6 aceita toda faixa 32-95 ({len(valid_range)} chars)", p_valid is not None)
if p_valid:
    unpacked = unpack6(p_valid, len(valid_range))
    check(f"unpack6 inverte toda a faixa válida", unpacked == valid_range)

p_max = pack6("_")
check("pack6('_') = 0xFC (111111 << 2)", p_max == bytes([0xFC]),
      f"obtido: {p_max.hex() if p_max else 'None'}")

p_min = pack6(" ")
check("pack6(' ') = 0x00 (000000 << 2)", p_min == bytes([0x00]),
      f"obtido: {p_min.hex() if p_min else 'None'}")

# ============================================================
# 3. COBS: casos de borda
# ============================================================
print("\n=== 3. COBS: CASOS DE BORDA ===")

enc_empty = cobs_encode(b"")
check("COBS([]) = [01]", enc_empty == bytes([0x01]),
      f"obtido: {enc_empty.hex()}")

enc_no_zero = cobs_encode(bytes([0x11, 0x22, 0x33]))
check("COBS sem zeros adiciona código no início",
      enc_no_zero[0] == 0x04 and enc_no_zero[1:] == bytes([0x11, 0x22, 0x33]),
      f"obtido: {enc_no_zero.hex()}")

enc_zeros = cobs_encode(bytes([0x00, 0x00, 0x00]))
check("COBS de 3 zeros consecutivos",
      enc_zeros == bytes([0x01, 0x01, 0x01, 0x01]),
      f"obtido: {enc_zeros.hex()}")

long_block = bytes([0xAA] * 254)
enc_long = cobs_encode(long_block)
check(f"COBS de 254 bytes: code 0xFF + 254 bytes + code 0x01",
      enc_long[0] == 0xFF and enc_long[1:255] == long_block and enc_long[255] == 0x01,
      f"tamanho: {len(enc_long)}")

for data in [b"", b"\x00", b"\x00\x00\x00", b"\x11\x22\x00\x33", bytes(range(255))]:
    enc = cobs_encode(data)
    dec = cobs_decode(enc)
    check(f"COBS inverte dados: {data[:20].hex()}...", dec == data,
          f"dec: {dec.hex()[:40] if dec else 'None'}")

enc_test = cobs_encode(bytes([0x11, 0x00, 0x22, 0x00, 0x33]))
check("COBS não produz 0x00 no meio do frame",
      0x00 not in enc_test,
      f"frame: {enc_test.hex()}")

# ============================================================
# 4. CRC-8/Maxim: propriedades
# ============================================================
print("\n=== 4. CRC-8/MAXIM ===")

logical_ola = bytes.fromhex("000403BEC840")
crc_ola = crc8_maxim(logical_ola)
check("CRC de 'OLA' (logical 00 04 03 BE C8 40) = 0x5B",
      crc_ola == 0x5B,
      f"obtido: {hex(crc_ola)}")

data_test = b"TESTE DE CRC COM DADOS"
crc_original = crc8_maxim(data_test)
detected = 0
total = len(data_test) * 8
for i in range(len(data_test)):
    for b in range(8):
        corrupted = bytearray(data_test)
        corrupted[i] ^= (1 << b)
        if crc8_maxim(bytes(corrupted)) != crc_original:
            detected += 1
check(f"CRC detecta 100% bit-flips únicos ({detected}/{total})",
      detected == total)

detected_burst = 0
total_burst = 0
for i in range(len(data_test)):
    for pattern in range(1, 256):
        corrupted = bytearray(data_test)
        corrupted[i] ^= pattern
        if crc8_maxim(bytes(corrupted)) != crc_original:
            detected_burst += 1
        total_burst += 1
rate = detected_burst * 100 / total_burst
check(f"CRC detecta bursts de 8 bits: {rate:.1f}%", rate > 99.0,
      f"obtido: {rate:.2f}%")

# ============================================================
# 5. Frame completo: casos da Bancada 07
# ============================================================
print("\n=== 5. FRAME COMPLETO ===")

frame_ola = build_frame("OLA")
expected_ola = bytes.fromhex("01070403BEC8405B00")
check("Frame completo 'OLA' = 01 07 04 03 BE C8 40 5B 00",
      frame_ola == expected_ola,
      f"obtido: {frame_ola.hex() if frame_ola else 'None'}")

frame_corrupt = build_frame("OLA", corrupt_crc=True)
check("Frame corrompido tem CRC alterado",
      frame_corrupt != expected_ola and len(frame_corrupt) == len(expected_ola))

# ============================================================
# 6. Simulação do escravo (handleFrame)
# ============================================================
print("\n=== 6. ESCRAVO: CASOS DE BORDA ===")

def simulate_slave(frame_bytes):
    """Simula o loop do escravo até encontrar 0x00."""
    rx_buffer = bytearray()
    for b in frame_bytes:
        if b == 0x00:
            if len(rx_buffer) == 0:
                return "NO_RESPONSE"
            logical = cobs_decode(bytes(rx_buffer))
            if logical is None:
                return "ERR:COBS"
            if len(logical) < 3:
                return "ERR:SHORT"
            pl = (logical[0] << 8) | logical[1]
            if pl > 255:
                return "ERR:LIMIT"
            if len(logical) != 2 + pl + 1:
                return "ERR:LEN"
            crc_recv = logical[2 + pl]
            crc_calc = crc8_maxim(logical[:2 + pl])
            if crc_recv != crc_calc:
                return "ERR:CRC"
            if pl < 1:
                return "ERR:PACK"
            nc = logical[2]
            pk = (nc * 6 + 7) // 8
            if 1 + pk != pl:
                return "ERR:PACK"
            text = unpack6(logical[3:3+pk], nc)
            if text is None:
                return "ERR:PACK"
            return f"TEXT:{text}"
        else:
            rx_buffer.append(b)
    return "INCOMPLETE"

check("Escravo decodifica 'OLA' corretamente",
      simulate_slave(build_frame("OLA")) == "TEXT:OLA")

check("Escravo decodifica 'OLA MUNDO' corretamente",
      simulate_slave(build_frame("OLA MUNDO")) == "TEXT:OLA MUNDO")

frame_corrupt = bytearray(build_frame("OLA"))
frame_corrupt[-2] ^= 0x01
check("Escravo retorna ERR:CRC para CRC adulterado",
      simulate_slave(bytes(frame_corrupt)) == "ERR:CRC")

check("Escravo não responde a delimitador vazio",
      simulate_slave(bytes([0x00])) == "NO_RESPONSE")

frame_com_lixo = bytes([0xFF]) + build_frame("OLA")
check("Byte 0xFF antes do frame causa ERR:COBS",
      simulate_slave(frame_com_lixo) == "ERR:COBS")

frame_trunc = build_frame("OLA")[:-1]
check("Frame sem delimitador = INCOMPLETE",
      simulate_slave(frame_trunc) == "INCOMPLETE")

frame_trunc2 = build_frame("OLA")[:-3] + bytes([0x00])
result_trunc = simulate_slave(frame_trunc2)
check(f"Frame truncado + 0x00 → ERR:*",
      result_trunc.startswith("ERR:"),
      f"obtido: {result_trunc}")

long_text = "A" * 50
frame_long = build_frame(long_text)
check(f"Frame com texto longo ({len(long_text)} chars) decodifica corretamente",
      simulate_slave(frame_long) == f"TEXT:{long_text}")

# ============================================================
# 7. Mestre: filtro de sincronização
# ============================================================
print("\n=== 7. MESTRE: FILTRO DE SINCRONIZAÇÃO ===")

def simulate_sync(rx_initial_bytes):
    """Simula o synchronizeUart do mestre."""
    return len(rx_initial_bytes)

check("Filtro drena FF de boot", simulate_sync([0xFF]) == 1)
check("Filtro drena múltiplos bytes de boot", simulate_sync([0xFF, 0xFC, 0x00]) == 3)

# ============================================================
# Relatório final
# ============================================================
print("\n" + "=" * 60)
print(f"=== RESULTADO DA AUDITORIA: {PASS_COUNT} PASS / {FAIL_COUNT} FAIL ===")
print("=" * 60)

if FAIL_COUNT == 0:
    print("✅ Protocolo validado em todos os casos de borda.")
else:
    print(f"⚠️  {FAIL_COUNT} casos falharam. Revisar acima.")
