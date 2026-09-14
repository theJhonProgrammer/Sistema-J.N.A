// =====================================================================
// ESP32 - RECEPTOR UART-004
// Recebe frames e reporta erros de CRC
// =====================================================================

#include <Arduino.h>
#include <string.h>

HardwareSerial LinkSerial(2);
const int RX_PIN = 16;
const int TX_PIN = 17;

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
// COBS DECODING
// =====================================================================

size_t cobs_decode(const uint8_t* input, size_t length, uint8_t* output) {
  if (length == 0) return 0;
  size_t read_index = 0, write_index = 0;
  while (read_index < length) {
    uint8_t code = input[read_index++];
    if (code == 0) return 0;
    for (uint8_t i = 1; i < code; i++) {
      if (read_index >= length) return 0;
      output[write_index++] = input[read_index++];
    }
    if (code != 0xFF && read_index < length) {
      output[write_index++] = 0;
    }
  }
  return write_index;
}

// =====================================================================
// DECODIFICAÇÃO JCTM
// =====================================================================

bool jctm_decode(uint16_t pacote, uint8_t &sensor_id, uint8_t &status, uint8_t &valor) {
  if ((pacote & 0xFC00) != 0) return false;
  sensor_id = (pacote >> 5) & 0x1F;
  status = (pacote >> 4) & 0x01;
  valor = pacote & 0x0F;
  return true;
}

// =====================================================================
// PROCESSAMENTO DE FRAME
// =====================================================================

void processar_frame(const uint8_t* frame, size_t frame_len) {
  uint8_t decodificado[16];
  size_t dec_len = cobs_decode(frame, frame_len, decodificado);

  if (dec_len != 5) {
    Serial.println("❌ ERRO: tamanho decodificado inválido");
    return;
  }

  uint8_t crc_recebido = decodificado[4];
  uint8_t crc_calculado = crc8_maxim(decodificado, 4);

  if (crc_recebido != crc_calculado) {
    Serial.print("❌ ERRO: CRC inválido (recebido=0x");
    Serial.print(crc_recebido, HEX);
    Serial.print(", calculado=0x");
    Serial.print(crc_calculado, HEX);
    Serial.println(")");
    return;
  }

  uint16_t jctm = ((uint16_t)decodificado[0] << 8) | decodificado[1];
  uint8_t sensor_id, status, valor;

  if (!jctm_decode(jctm, sensor_id, status, valor)) {
    Serial.println("❌ ERRO: bits reservados da JCTM não estão zerados");
    return;
  }

  uint8_t timestamp = decodificado[2];
  uint8_t sequencia = decodificado[3];

  Serial.println("✅ FRAME JCTM VÁLIDO");
  Serial.printf("   Sensor ID: %u\n", sensor_id);
  Serial.printf("   Status: %s\n", status ? "ALERTA" : "OK");
  Serial.printf("   Valor: %u\n", valor);
  Serial.printf("   Timestamp: %u\n", timestamp);
  Serial.printf("   Sequencia: %u\n", sequencia);
  Serial.printf("   JCTM binário: ");
  for (int i = 9; i >= 0; i--) {
    Serial.print((jctm >> i) & 1);
  }
  Serial.println();
  Serial.println("-----------------------------------");
}

void setup() {
  Serial.begin(115200);
  LinkSerial.begin(9600, SERIAL_8N1, RX_PIN, TX_PIN);
  Serial.println("UART-004: Aguardando frames (válido, corrompido, válido)...");
}

void loop() {
  static uint8_t frame[32];
  static size_t frame_len = 0;

  while (LinkSerial.available()) {
    uint8_t byte_recebido = LinkSerial.read();
    if (byte_recebido == 0x00) {
      if (frame_len > 0) {
        processar_frame(frame, frame_len);
        frame_len = 0;
      }
      continue;
    }
    if (frame_len < sizeof(frame)) {
      frame[frame_len++] = byte_recebido;
    } else {
      Serial.println("❌ ERRO: frame excedeu o buffer");
      frame_len = 0;
    }
  }
}
