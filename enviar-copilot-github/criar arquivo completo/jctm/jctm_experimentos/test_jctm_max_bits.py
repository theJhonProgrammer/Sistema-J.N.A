#!/usr/bin/env python3
def codificar_jctm(sensor_id, status, valor):
    return ((sensor_id & 0x1F) << 5) | ((status & 0x01) << 4) | (valor & 0x0F)

maior_pacote = 0
melhor_combinacao = (0, 0, 0)

for sensor_id in range(32):
    for status in range(2):
        for valor in range(16):
            pacote = codificar_jctm(sensor_id, status, valor)
            if pacote > maior_pacote:
                maior_pacote = pacote
                melhor_combinacao = (sensor_id, status, valor)

print("=== TESTE DE LIMITE DE 10 BITS ===")
print(f"Maior pacote gerado: {maior_pacote}")
print(f"Hexadecimal: {hex(maior_pacote)}")
print(f"Binário (10 bits): {format(maior_pacote, '010b')}")
print(f"Combinação que gerou: sensor_id={melhor_combinacao[0]}, status={melhor_combinacao[1]}, valor={melhor_combinacao[2]}")

if maior_pacote <= 0x03FF:
    print("\n✅ SUCESSO: Todos os pacotes cabem perfeitamente em 10 bits (<= 1023).")
else:
    print("\n❌ FALHA: O pacote excedeu o limite de 10 bits!")
