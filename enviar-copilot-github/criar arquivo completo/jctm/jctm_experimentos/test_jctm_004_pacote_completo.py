#!/usr/bin/env python3

def codificar_jctm(sensor_id, status, valor):
    if not 0 <= sensor_id <= 31:
        raise ValueError("sensor_id fora do intervalo 0..31")
    if status not in (0, 1):
        raise ValueError("status fora do intervalo 0..1")
    if not 0 <= valor <= 15:
        raise ValueError("valor fora do intervalo 0..15")

    return (
        ((sensor_id & 0x1F) << 5)
        | ((status & 0x01) << 4)
        | (valor & 0x0F)
    )


def decodificar_jctm(pacote):
    if not 0 <= pacote <= 0x03FF:
        raise ValueError("pacote possui bits fora dos 10 permitidos")

    sensor_id = (pacote >> 5) & 0x1F
    status = (pacote >> 4) & 0x01
    valor = pacote & 0x0F

    return sensor_id, status, valor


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
            raise ValueError("código COBS ultrapassa o tamanho da entrada")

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
    dados_protegidos = payload + bytes([crc])

    return cobs_encode(dados_protegidos) + b"\x00"


def processar_pacote(pacote):
    if not pacote:
        raise ValueError("pacote vazio")

    if pacote[-1] != 0:
        raise ValueError("delimitador final ausente")

    dados_cobs = pacote[:-1]
    dados = cobs_decode(dados_cobs)

    if len(dados) != 5:
        raise ValueError(
            f"tamanho decodificado inválido: {len(dados)}"
        )

    payload = dados[:4]
    crc_recebido = dados[4]
    crc_calculado = crc8_maxim(payload)

    if crc_recebido != crc_calculado:
        raise ValueError(
            f"CRC inválido: recebido=0x{crc_recebido:02X}, "
            f"calculado=0x{crc_calculado:02X}"
        )

    jctm = (payload[0] << 8) | payload[1]
    sensor_id, status, valor = decodificar_jctm(jctm)

    return (
        sensor_id,
        status,
        valor,
        payload[2],
        payload[3],
    )


def testar():
    print("=== JCTM-004: VALIDAÇÃO COMBINATÓRIA ===")

    timestamps = [0, 1, 127, 255]
    sequencias = [0, 1, 127, 255]

    total = 0
    falhas = 0

    for sensor_id in range(32):
        for status in range(2):
            for valor in range(16):
                for timestamp in timestamps:
                    for sequencia in sequencias:
                        total += 1

                        esperado = (
                            sensor_id,
                            status,
                            valor,
                            timestamp,
                            sequencia,
                        )

                        try:
                            pacote = montar_pacote(
                                sensor_id,
                                status,
                                valor,
                                timestamp,
                                sequencia,
                            )

                            obtido = processar_pacote(pacote)

                            if obtido != esperado:
                                falhas += 1

                                if falhas <= 5:
                                    print(
                                        "FALHA:",
                                        "esperado=", esperado,
                                        "obtido=", obtido,
                                    )

                        except Exception as erro:
                            falhas += 1

                            if falhas <= 5:
                                print("EXCEÇÃO:", erro)

    print(f"Total de casos: {total}")
    print(f"Falhas: {falhas}")

    if falhas == 0:
        print(
            "SUCESSO: 16.384 combinações passaram."
        )
        return 0

    print("FALHA: existem erros no pacote completo.")
    return 1


if __name__ == "__main__":
    raise SystemExit(testar())
