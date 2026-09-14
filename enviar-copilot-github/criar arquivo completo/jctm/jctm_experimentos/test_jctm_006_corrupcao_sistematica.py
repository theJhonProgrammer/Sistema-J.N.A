#!/usr/bin/env python3

def codificar_jctm(sensor_id, status, valor):
    return (
        ((sensor_id & 0x1F) << 5)
        | ((status & 0x01) << 4)
        | (valor & 0x0F)
    )


def crc8_maxim(data):
    crc = 0x00

    for byte in data:
        for _ in range(8):
            mix = (crc ^ byte) & 0x01
            crc >>= 1

            if mix:
                crc ^= 0x8C

            byte >>= 1

    return crc


def cobs_encode(data):
    output = bytearray([0])
    code_index = 0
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
    if not data:
        raise ValueError("entrada COBS vazia")

    output = bytearray()
    i = 0

    while i < len(data):
        code = data[i]

        if code == 0:
            raise ValueError("zero encontrado dentro do COBS")

        i += 1
        fim = i + code - 1

        if fim > len(data):
            raise ValueError("código COBS ultrapassa a entrada")

        output.extend(data[i:fim])
        i = fim

        if code != 0xFF and i < len(data):
            output.append(0)

    return bytes(output)


def montar_pacote(sensor_id, status, valor, timestamp, sequencia):
    jctm = codificar_jctm(sensor_id, status, valor)

    payload = bytes([
        (jctm >> 8) & 0xFF,
        jctm & 0xFF,
        timestamp & 0xFF,
        sequencia & 0xFF,
    ])

    crc = crc8_maxim(payload)
    return cobs_encode(payload + bytes([crc])) + b"\x00"


def processar_pacote(pacote):
    if not pacote:
        raise ValueError("pacote vazio")

    if pacote[-1] != 0:
        raise ValueError("delimitador final ausente")

    dados = cobs_decode(pacote[:-1])

    if len(dados) != 5:
        raise ValueError("tamanho inválido")

    payload = dados[:4]
    crc_recebido = dados[4]
    crc_calculado = crc8_maxim(payload)

    if crc_recebido != crc_calculado:
        raise ValueError("CRC inválido")

    return True


def testar():
    print("=== JCTM-006: CORRUPÇÃO SISTEMÁTICA ===")

    pacote = montar_pacote(5, 0, 9, 10, 0)

    mascaras = [
        0x01, 0x02, 0x04, 0x08,
        0x10, 0x20, 0x40, 0x80,
    ]

    total = 0
    rejeitados = 0
    aceitos_incorretamente = 0

    for posicao in range(len(pacote) - 1):
        for mascara in mascaras:
            total += 1

            corrompido = bytearray(pacote)
            corrompido[posicao] ^= mascara

            try:
                processar_pacote(bytes(corrompido))
                aceitos_incorretamente += 1

                print(
                    "NÃO DETECTADO:",
                    f"posição={posicao}",
                    f"máscara=0x{mascara:02X}",
                )

            except ValueError:
                rejeitados += 1

    print(f"Total de alterações testadas: {total}")
    print(f"Frames rejeitados: {rejeitados}")
    print(f"Aceitos incorretamente: {aceitos_incorretamente}")

    if aceitos_incorretamente == 0:
        print("SUCESSO: todas as alterações foram rejeitadas.")
        return 0

    print("FALHA: houve alteração aceita incorretamente.")
    return 1


if __name__ == "__main__":
    raise SystemExit(testar())
