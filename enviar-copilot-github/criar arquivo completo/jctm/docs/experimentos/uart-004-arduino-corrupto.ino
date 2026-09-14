// =====================================================================
// ARDUINO UNO - TRANSMISSOR UART-004
// Envia alternadamente: frame válido, frame corrompido, frame válido
// =====================================================================

#include <Arduino.h>
#include <string.h>

// =====================================================================
// ESTRUTURA JCTM [5|1|4]
// =====================================================================

uint16_t jctm_encode(uint8_t sensor_id, uint8_t status, uint8_t valor) {
  uint16_t a = sensor_id & 0x1F;
  uint16_t b = status & 0x01;
  uint16_t c = valor & 0x0F;
  return (uint16_t)((a << 5) | (b << 4) | c);
}

// =====================================================================
// CRC-8/MAXIM
// =====================================================================

uint8_t crc8_maxim(const uint8_t* data, size_t length) {
  uint8_t crc = 0x00;
  while (length--) {
    uint8_t byte = *data++;
    for (uint8_t i = 0; i < 8; i++) {
      uint8_t mix = (crc ^ byte) & 0x01;
      crc >>= 1;
      if (mix) crc ^= 0x8C;
      byte >>= 1;
    }
  }
  return crc;
}

// =====================================================================
// COBS ENCODING
// =====================================================================

size_t cobs_encode(const uint8_t* input, size_t length, uint8_t* output) {
  size_t read_index = 0, write_index = 1, code_index = 0;
  uint8_t code = 1;
  while (read_index < length) {
    if (input[read_index] == 0) {
      output[code_index] = code;
      code = 1;
      code_index = write_index++;
      read_index++;
    } else {
      output[write_index++] = input[read_index++];
      code++;
      if (code == 0xFF) {
        output[code_index] = code;
        code = 1;
        code_index = write_index++;
      }
    }
  }
  output[code_index] = code;
  return write_index;
}

// =====================================================================
// TRANSMISSÃO DE FRAME JCTM
// =====================================================================

void enviar_frame_jctm(uint8_t sensor_id, uint8_t status, uint8_t valor, 
                       uint8_t timestamp, uint8_t sequencia, bool corromper) {
  uint16_t jctm = jctm_encode(sensor_id, status, valor);
  
  // Payload: 2 bytes JCTM + 1 byte timestamp + 1 byte sequencia
  uint8_t payload[4];
  payload[0] = (uint8_t)(jctm >> 8);
  payload[1] = (uint8_t)(jctm & 0xFF);
  payload[2] = timestamp;
  payload[3] = sequencia;

  // Adicionar CRC
  uint8_t dados_crc[5];
  memcpy(dados_crc, payload, 4);
  dados_crc[4] = crc8_maxim(payload, 4);

  // CORROMPER PROPOSITALMENTE se solicitado
  if (corromper) {
    dados_crc[2] ^= 0xFF;  // Inverter bits do timestamp
  }

  // Aplicar COBS
  uint8_t codificado[10];
  size_t tamanho = cobs_encode(dados_crc, sizeof(dados_crc), codificado);

  // Enviar frame: [COBS] + [0x00]
  Serial.write(codificado, tamanho);
  Serial.write((uint8_t)0x00);
}

void setup() {
  Serial.begin(9600);
}

void loop() {
  static uint8_t contador = 0;
  
  // Frame 1: VÁLIDO
  enviar_frame_jctm(5, 0, 9, 10, contador++, false);
  delay(1000);
  
  // Frame 2: CORROMPIDO
  enviar_frame_jctm(12, 1, 14, 127, contador++, true);
  delay(1000);
  
  // Frame 3: VÁLIDO
  enviar_frame_jctm(31, 1, 15, 255, contador++, false);
  delay(2000);
}
