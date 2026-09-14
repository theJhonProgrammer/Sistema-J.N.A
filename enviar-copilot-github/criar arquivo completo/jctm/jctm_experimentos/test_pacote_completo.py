#!/usr/bin/env python3
"""
Teste do Pacote Completo JCTM + CRC-8 + COBS
Este teste valida o ciclo completo sem hardware físico.
"""

def codificar_jctm(sensor_id, status, valor):
    """Codifica dados na matriz JCTM [5|1|4]"""
    if not 0 <= sensor_id <= 31:
        raise ValueError("sensor_id deve estar entre 0 e 31")
    if status not in (0, 1):
        raise ValueError("status deve ser 0 ou 1")
    if not 0 <= valor <= 15:
        raise ValueError("valor deve estar entre 0 e 15")
    
    return ((sensor_id & 0x1F) << 5) | ((status & 0x01) << 4) | (valor & 0x0F)

def decodificar_jctm(pacote):
    """Decodifica pacote JCTM [5|1|4]"""
    if pacote & ~0x03FF:
        raise ValueError("pacote possui bits fora dos 10 bits")
    
    sensor_id = (pacote >> 5) & 0x1F
    status = (pacote >> 4) & 0x01
    valor = pacote & 0x0F
    return sensor_id, status, valor

def crc8_maxim(data):
    """Calcula CRC-8/MAXIM (Poly: 0x31, Init: 0x00)"""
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
    """Codifica dados usando COBS (Consistent Overhead Byte Stuffed)"""
    output = bytearray()
    code_index = 0
    output.append(0)  # Placeholder para o primeiro código
    code = 1
    
    for byte in data:
        if byte == 0:
            output[code_index] = code
            code_index = len(output)
            output.append(0)  # Placeholder
            code = 1
        else:
            output.append(byte)
            code += 1
            if code == 0xFF:
                output[code_index] = code
                code_index = len(output)
                output.append(0)  # Placeholder
                code = 1
    
    output[code_index] = code
    return bytes(output)

def cobs_decode(data):
    """Decodifica dados COBS"""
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
    """Monta pacote completo: JCTM + timestamp + sequencia + CRC + COBS"""
    # Codificar JCTM
    jctm = codificar_jctm(sensor_id, status, valor)
    
    # Montar payload (4 bytes)
    payload = bytearray()
    payload.append((jctm >> 8) & 0xFF)  # JCTM alto
    payload.append(jctm & 0xFF)          # JCTM baixo
    payload.append(timestamp & 0xFF)     # Timestamp
    payload.append(sequencia & 0xFF)     # Sequência
    
    # Calcular CRC-8
    crc = crc8_maxim(payload)
    
    # Adicionar CRC ao payload
    dados_com_crc = payload + bytes([crc])
    
    # Codificar com COBS
    pacote_cobs = cobs_encode(dados_com_crc)
    
    # Adicionar delimitador final
    pacote_final = pacote_cobs + bytes([0x00])
    
    return pacote_final

def processar_pacote(pacote):
    """Processa pacote recebido: COBS → CRC → JCTM"""
    # Remover delimitador final se presente
    if pacote[-1] == 0x00:
        pacote = pacote[:-1]
    
    # Decodificar COBS
    dados_decodificados = cobs_decode(pacote)
    
    if len(dados_decodificados) != 5:
        raise ValueError(f"Tamanho inválido: {len(dados_decodificados)} bytes (esperado 5)")
    
    # Extrair CRC recebido
    crc_recebido = dados_decodificados[4]
    
    # Calcular CRC dos dados
    dados = dados_decodificados[:4]
    crc_calculado = crc8_maxim(dados)
    
    # Verificar CRC
    if crc_recebido != crc_calculado:
        raise ValueError(f"CRC inválido: recebido=0x{crc_recebido:02X}, calculado=0x{crc_calculado:02X}")
    
    # Extrair JCTM
    jctm = (dados[0] << 8) | dados[1]
    timestamp = dados[2]
    sequencia = dados[3]
    
    # Decodificar JCTM
    sensor_id, status, valor = decodificar_jctm(jctm)
    
    return {
        'sensor_id': sensor_id,
        'status': status,
        'valor': valor,
        'timestamp': timestamp,
        'sequencia': sequencia,
        'crc': crc_recebido
    }

def testar_ciclo_completo():
    """Testa o ciclo completo: montar → processar → verificar"""
    print("=== TESTE DO PACOTE COMPLETO ===\n")
    
    # Dados de teste
    testes = [
        (5, 0, 9, 10, 0),
        (12, 1, 14, 11, 1),
        (3, 0, 2, 12, 2),
        (31, 1, 15, 255, 255),  # Valores máximos
        (0, 0, 0, 0, 0),        # Valores mínimos
    ]
    
    falhas = 0
    
    for sensor_id, status, valor, timestamp, sequencia in testes:
        try:
            # Montar pacote
            pacote = montar_pacote(sensor_id, status, valor, timestamp, sequencia)
            
            # Processar pacote
            resultado = processar_pacote(pacote)
            
            # Verificar se os dados foram preservados
            if (resultado['sensor_id'] == sensor_id and
                resultado['status'] == status and
                resultado['valor'] == valor and
                resultado['timestamp'] == timestamp and
                resultado['sequencia'] == sequencia):
                print(f"✅ Sensor {sensor_id}: OK (CRC=0x{resultado['crc']:02X})")
            else:
                print(f"❌ Sensor {sensor_id}: Dados não preservados")
                falhas += 1
                
        except Exception as e:
            print(f"❌ Sensor {sensor_id}: Erro - {e}")
            falhas += 1
    
    print(f"\n=== RESULTADO ===")
    print(f"Testes realizados: {len(testes)}")
    print(f"Falhas: {falhas}")
    
    if falhas == 0:
        print("✅ SUCESSO: O ciclo completo funciona corretamente!")
    else:
        print(f"❌ FALHA: {falhas} testes falharam")

def testar_corrupcao():
    """Testa se o sistema detecta corrupção de dados"""
    print("\n=== TESTE DE DETECÇÃO DE CORRUÇÃO ===\n")
    
    # Montar pacote válido
    pacote = montar_pacote(5, 0, 9, 10, 0)
    
    # Corromper um byte (alterar o payload antes do CRC)
    pacote_corrompido = bytearray(pacote)
    if len(pacote_corrompido) > 2:
        pacote_corrompido[1] ^= 0xFF  # Inverter bits
    
    try:
        resultado = processar_pacote(bytes(pacote_corrompido))
        print("❌ FALHA: O sistema não detectou a corrupção!")
    except ValueError as e:
        if "CRC" in str(e):
            print("✅ SUCESSO: O sistema detectou a corrupção via CRC!")
        else:
            print(f"⚠️ Erro diferente do esperado: {e}")

if __name__ == "__main__":
    testar_ciclo_completo()
    testar_corrupcao()
