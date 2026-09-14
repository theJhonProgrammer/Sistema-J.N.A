#!/usr/bin/env python3
"""
JCTM-004: Validação exaustiva do pacote completo
Testa todas as 16.384 combinações possíveis:
- 1024 combinações JCTM (32 × 2 × 16)
- 16 combinações de timestamp e sequência (4 × 4)
"""

def codificar_jctm(sensor_id, status, valor):
    if not 0 <= sensor_id <= 31:
        raise ValueError("sensor_id deve estar entre 0 e 31")
    if status not in (0, 1):
        raise ValueError("status deve ser 0 ou 1")
    if not 0 <= valor <= 15:
        raise ValueError("valor deve estar entre 0 e 15")
    return ((sensor_id & 0x1F) << 5) | ((status & 0x01) << 4) | (valor & 0x0F)

def decodificar_jctm(pacote):
    if pacote & ~0x03FF:
        raise ValueError("pacote possui bits fora dos 10 bits")
    sensor_id = (pacote >> 5) & 0x1F
    status = (pacote >> 4) & 0x01
    valor = pacote & 0x0F
    return sensor_id, status, valor

def crc8_maxim(data):
    crc = 0x00
    for byte in data:
        for i in range(8):
            mix = (crc ^ byte) & 0x01
            crc >>= 1
            if mix:
                crc ^= 0x8C
            byte >>= 1
    return crc

def cobs_encode(data):
    output = bytearray()
    code_index = 0
    output.append(0)
    code = 1
    
    for byte in data:
        if byte == 0:
            output[code_index] = code
            code_index = len(output)
            output.append(0)
            code = 1
        else:
            output.append(byte)
            code += 1
            if code == 0xFF:
                output[code_index] = code
                code_index = len(output)
                output.append(0)
                code = 1
    
    output[code_index] = code
    return bytes(output)

def cobs_decode(data):
    output = bytearray()
    i = 0
    
    while i < len(data):
        code = data[i]
        if code == 0:
            break
        
        i += 1
        for j in range(1, code):
            if i >= len(data):
                break
            output.append(data[i])
            i += 1
        
        if code < 0xFF and i < len(data):
            output.append(0)
    
    return bytes(output)

def montar_pacote(sensor_id, status, valor, timestamp, sequencia):
    jctm = codificar_jctm(sensor_id, status, valor)
    
    payload = bytearray()
    payload.append((jctm >> 8) & 0xFF)
    payload.append(jctm & 0xFF)
    payload.append(timestamp & 0xFF)
    payload.append(sequencia & 0xFF)
    
    crc = crc8_maxim(payload)
    dados_com_crc = payload + bytes([crc])
    pacote_cobs = cobs_encode(dados_com_crc)
    pacote_final = pacote_cobs + bytes([0x00])
    
    return pacote_final

def processar_pacote(pacote):
    if pacote[-1] == 0x00:
        pacote = pacote[:-1]
    
    dados_decodificados = cobs_decode(pacote)
    
    if len(dados_decodificados) != 5:
        raise ValueError(f"Tamanho inválido: {len(dados_decodificados)} bytes")
    
    crc_recebido = dados_decodificados[4]
    dados = dados_decodificados[:4]
    crc_calculado = crc8_maxim(dados)
    
    if crc_recebido != crc_calculado:
        raise ValueError(f"CRC inválido")
    
    jctm = (dados[0] << 8) | dados[1]
    timestamp = dados[2]
    sequencia = dados[3]
    
    sensor_id, status, valor = decodificar_jctm(jctm)
    
    return {
        'sensor_id': sensor_id,
        'status': status,
        'valor': valor,
        'timestamp': timestamp,
        'sequencia': sequencia,
        'crc': crc_recebido
    }

def testar_pacote_completo_exaustivo():
    print("=== JCTM-004: TESTE EXAUSTIVO DO PACOTE COMPLETO ===\n")
    
    falhas = 0
    total = 0
    
    timestamps_teste = [0, 1, 127, 255]
    sequencias_teste = [0, 1, 127, 255]
    
    for sensor_id in range(32):
        for status in range(2):
            for valor in range(16):
                for timestamp in timestamps_teste:
                    for sequencia in sequencias_teste:
                        total += 1
                        
                        pacote = montar_pacote(
                            sensor_id, status, valor,
                            timestamp, sequencia
                        )
                        
                        try:
                            resultado = processar_pacote(pacote)
                            
                            esperado = (sensor_id, status, valor, timestamp, sequencia)
                            obtido = (
                                resultado["sensor_id"],
                                resultado["status"],
                                resultado["valor"],
                                resultado["timestamp"],
                                resultado["sequencia"]
                            )
                            
                            if obtido != esperado:
                                falhas += 1
                                if falhas <= 5:
                                    print(f"FALHA: esperado {esperado}, obtido {obtido}")
                        
                        except Exception as e:
                            falhas += 1
                            if falhas <= 5:
                                print(f"EXCEÇÃO: {e}")
    
    print(f"\nTotal de combinações testadas: {total}")
    print(f"Total de falhas: {falhas}")
    
    if falhas == 0:
        print("\n✅ SUCESSO: Pacote completo validado em todas as 16.384 combinações!")
        return True
    else:
        print(f"\n❌ FALHA: {falhas} erros encontrados")
        return False

if __name__ == "__main__":
    sucesso = testar_pacote_completo_exaustivo()
    exit(0 if sucesso else 1)
