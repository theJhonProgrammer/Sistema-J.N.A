# UART-001 — Transmissão de Bytes Conhecidos

## Objetivo

Validar a comunicação física entre Arduino Uno e ESP32 através de UART,
enviando bytes conhecidos (0x55, 0xAA, 0x00, 0xFF) e verificando se o
ESP32 os recebe corretamente.

## Configuração

- **Arduino Uno**: TX (pin 1) → divisor de tensão (1kΩ + 2kΩ) → ESP32 GPIO16 (RX2)
- **GND comum**: Arduino GND → ESP32 GND
- **Baud rate**: 9600
- **Formato**: SERIAL_8N1

## Código Arduino (Transmissor)

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.write(0x55);
  Serial.write(0xAA);
  Serial.write(0x00);
  Serial.write(0xFF);
  delay(1000);
}
```

## Código ESP32 (Receptor)

```cpp
HardwareSerial LinkSerial(2);

void setup() {
  Serial.begin(115200);
  LinkSerial.begin(9600, SERIAL_8N1, 16, 17);
  Serial.println("UART-001: Aguardando bytes...");
}

void loop() {
  while (LinkSerial.available()) {
    uint8_t b = LinkSerial.read();
    Serial.print("Recebido: 0x");
    Serial.println(b, HEX);
  }
}
```

## Resultado Observado

O ESP32 recebeu corretamente a sequência `0x55, 0xAA, 0x00, 0xFF` repetidamente,
com intervalo de aproximadamente 1 segundo entre cada pacote (conforme o `delay(1000)`
no Arduino).

Exemplo de saída:
```text
UART-001: Aguardando bytes...
Recebido: 0x55
Recebido: 0xAA
Recebido: 0x0
Recebido: 0xFF
Recebido: 0x55
Recebido: 0xAA
Recebido: 0x0
Recebido: 0xFF
...
```

## Estado

**VALIDADO_HARDWARE**

A comunicação UART entre Arduino Uno e ESP32 está funcionando corretamente.
O divisor de tensão está protegendo o ESP32 (3.3V) do Arduino (5V).

## Limitações

Este teste valida apenas a transmissão de bytes brutos. Não testa:
- Protocolo JCTM completo
- COBS encoding/decoding
- CRC-8
- Delimitadores de frame
- Recuperação de sincronismo
- Resistência a ruído

## Próximo Passo

UART-002: Enviar um frame JCTM fixo e verificar se o ESP32 consegue decodificar.

## Data da Execução

2026-08-28
