#!/usr/bin/env python3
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

falhas = 0
for sensor_id in range(32):
    for status in range(2):
        for valor in range(16):
            pacote = codificar_jctm(sensor_id, status, valor)
            recuperado = decodificar_jctm(pacote)
            if (sensor_id, status, valor) != recuperado:
                falhas += 1

if falhas == 0:
    print("✅ SUCESSO: Todas as 1024 combinações da Matriz JCTM [5|1|4] passaram.")
else:
    print(f"❌ FALHA: {falhas} erros encontrados.")
