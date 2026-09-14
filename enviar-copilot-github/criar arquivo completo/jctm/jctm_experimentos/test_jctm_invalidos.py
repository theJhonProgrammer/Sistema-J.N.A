#!/usr/bin/env python3
def codificar_jctm(sensor_id, status, valor):
    if not 0 <= sensor_id <= 31:
        raise ValueError("sensor_id fora do limite (0-31)")
    if status not in (0, 1):
        raise ValueError("status fora do limite (0-1)")
    if not 0 <= valor <= 15:
        raise ValueError("valor fora do limite (0-15)")
    return ((sensor_id & 0x1F) << 5) | ((status & 0x01) << 4) | (valor & 0x0F)

testes_invalidos = [
    (-1, 0, 0), (32, 0, 0),
    (0, -1, 0), (0, 2, 0),
    (0, 0, -1), (0, 0, 16),
]

print("=== TESTE DE REJEIÇÃO DE VALORES INVÁLIDOS ===")
erros = 0
for sensor_id, status, valor in testes_invalidos:
    try:
        codificar_jctm(sensor_id, status, valor)
        print(f"❌ FALHA: Aceitou valor inválido: ({sensor_id}, {status}, {valor})")
        erros += 1
    except ValueError:
        print(f"✅ Rejeitou corretamente: ({sensor_id}, {status}, {valor})")

if erros == 0:
    print("\n✅ SUCESSO: O sistema protege corretamente contra dados fora dos limites.")
else:
    print(f"\n❌ FALHA: {erros} valores inválidos foram aceitos.")
