#!/usr/bin/env python3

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


def testar():
    print("=== JCTM-005: COBS COM CASOS EXTREMOS ===")

    casos = [
        (b"", "vazio"),
        (b"\x00", "um zero"),
        (b"\x01", "um byte 0x01"),
        (b"\xFF", "um byte 0xFF"),
        (b"\x00\x00", "dois zeros"),
        (b"\x01\x00\x02", "zero no meio"),
        (b"\xFF\x00\xFF", "FF com zero"),
        (bytes(range(256)), "todos os bytes"),
        (b"\x00" * 10, "dez zeros"),
        (b"\xFF" * 10, "dez FF"),
    ]

    falhas = 0

    for original, descricao in casos:
        try:
            codificado = cobs_encode(original)

            if 0 in codificado:
                raise AssertionError(
                    "COBS codificado contém zero"
                )

            recuperado = cobs_decode(codificado)

            if recuperado != original:
                raise AssertionError(
                    "dados não foram recuperados"
                )

            print(f"PASSOU: {descricao}")

        except Exception as erro:
            falhas += 1
            print(f"FALHOU: {descricao}: {erro}")

    print(f"Total de casos: {len(casos)}")
    print(f"Falhas: {falhas}")

    if falhas == 0:
        print("SUCESSO: COBS validado.")
        return 0

    print("FALHA: COBS possui problemas.")
    return 1


if __name__ == "__main__":
    raise SystemExit(testar())
