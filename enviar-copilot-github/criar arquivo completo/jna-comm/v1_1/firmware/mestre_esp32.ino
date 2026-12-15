/*
  BANCADA 07 - MESTRE ESP32 - v1.1 (delimitador duplo)
  UART: Serial2 (GPIO16=RX, GPIO17=TX) a 115200 baud
  Protocolo J.N.A-Comm v1.1: COBS + CRC-8/Maxim + pack6
  
  MUDANÇA v1.0 → v1.1:
  - buildTextFrame() agora emite 0x00 ANTES do frame COBS
  - Formato: 0x00 + COBS([length][payload][crc]) + 0x00
  - Benefício: descarta lixo acumulado antes da janela de transmissão
*/
#include <Arduino.h>
#include <string.h>

#define MAX_PAYLOAD 124  // teto unico (2026-12-15, opcao b): RX_MAX 128 -> logico 127 -> payload 124
#define LOGICAL_MAX (2 + MAX_PAYLOAD + 1)
#define ENCODED_MAX (LOGICAL_MAX + 3)  // +3: delimitador inicial + COBS overhead + delimitador final
#define RX_MAX 600
#define TEXT_MAX 164  // 164 chars -> pack6 123 B -> payload 124 B

#define UNO_RX_PIN 16
#define UNO_TX_PIN 17
#define UART_BAUD 115200
#define RESPONSE_TIMEOUT_MS 1500

HardwareSerial UnoSerial(2);

uint8_t responseBuffer[RX_MAX];
size_t responseLength = 0;

int passCount = 0;
int failCount = 0;

uint8_t crc8Maxim(const uint8_t* data, size_t length) {
  uint8_t crc = 0;
  for (size_t i = 0; i < length; i++) {
    crc ^= data[i];
    for (uint8_t bit = 0; bit < 8; bit++) {
      if (crc & 0x01) crc = (uint8_t)((crc >> 1) ^ 0x8C);
      else crc >>= 1;
    }
  }
  return crc;
}

size_t cobsEncode(const uint8_t* input, size_t inputLength, uint8_t* output) {
  size_t readIndex = 0, writeIndex = 1, codeIndex = 0;
  uint8_t code = 1;
  while (readIndex < inputLength) {
    if (input[readIndex] == 0x00) {
      output[codeIndex] = code; codeIndex = writeIndex++; code = 1; readIndex++;
    } else {
      output[writeIndex++] = input[readIndex++]; code++;
      if (code == 0xFF) { output[codeIndex] = code; codeIndex = writeIndex++; code = 1; }
    }
  }
  output[codeIndex] = code;
  return writeIndex;
}

bool cobsDecode(const uint8_t* input, size_t inputLength, uint8_t* output, size_t* outputLength) {
  if (inputLength == 0) return false;
  size_t inputIndex = 0, outputIndex = 0;
  while (inputIndex < inputLength) {
    uint8_t code = input[inputIndex];
    if (code == 0) return false;
    inputIndex++;
    size_t copyLength = code - 1;
    if (inputIndex + copyLength > inputLength) return false;
    if (outputIndex + copyLength > LOGICAL_MAX) return false;
    for (size_t i = 0; i < copyLength; i++) output[outputIndex++] = input[inputIndex++];
    if (code < 0xFF && inputIndex < inputLength) {
      if (outputIndex >= LOGICAL_MAX) return false;
      output[outputIndex++] = 0x00;
    }
  }
  *outputLength = outputIndex;
  return true;
}

size_t pack6(const char* text, uint8_t* output) {
  size_t outputIndex = 0; uint8_t bitBuffer = 0, bitCount = 0;
  for (size_t i = 0; text[i]; i++) {
    int value = text[i] - 32;
    if (value < 0 || value > 63) return 0;
    for (int bit = 5; bit >= 0; bit--) {
      bitBuffer = (uint8_t)((bitBuffer << 1) | ((value >> bit) & 0x01));
      bitCount++;
      if (bitCount == 8) { output[outputIndex++] = bitBuffer; bitBuffer = 0; bitCount = 0; }
    }
  }
  if (bitCount > 0) output[outputIndex++] = (uint8_t)(bitBuffer << (8 - bitCount));
  return outputIndex;
}

bool unpack6(const uint8_t* input, size_t inputLength, char* output, size_t numberOfCharacters) {
  if (numberOfCharacters >= 256) return false;
  size_t requiredBytes = (numberOfCharacters * 6 + 7) / 8;
  if (requiredBytes > inputLength) return false;
  size_t bitPosition = 0;
  for (size_t i = 0; i < numberOfCharacters; i++) {
    uint8_t value = 0;
    for (uint8_t bit = 0; bit < 6; bit++) {
      size_t byteIndex = bitPosition / 8;
      uint8_t bitIndex = 7 - (bitPosition % 8);
      value = (uint8_t)((value << 1) | ((input[byteIndex] >> bitIndex) & 0x01));
      bitPosition++;
    }
    output[i] = (char)(value + 32);
  }
  output[numberOfCharacters] = '\0';
  return true;
}

// ============================================================
// MUDANÇA v1.1: buildTextFrame agora emite delimitador duplo
// Formato: 0x00 + COBS([length][payload][crc]) + 0x00
// ============================================================
size_t buildTextFrame(const char* text, uint8_t* frame, bool corruptCrc) {
  size_t textLength = strlen(text);
  if (textLength > TEXT_MAX) return 0;
  uint8_t payload[MAX_PAYLOAD];
  uint8_t logical[LOGICAL_MAX];
  payload[0] = (uint8_t)textLength;
  size_t packedLength = pack6(text, payload + 1);
  if (textLength > 0 && packedLength == 0) return 0;
  size_t payloadLength = 1 + packedLength;
  if (payloadLength > MAX_PAYLOAD) return 0;
  logical[0] = (uint8_t)(payloadLength >> 8);
  logical[1] = (uint8_t)(payloadLength & 0xFF);
  memcpy(logical + 2, payload, payloadLength);
  uint8_t crc = crc8Maxim(logical, 2 + payloadLength);
  if (corruptCrc) crc ^= 0x01;
  logical[2 + payloadLength] = crc;
  
  // v1.1: delimitador inicial (descarta lixo antes da janela)
  size_t frameIndex = 0;
  frame[frameIndex++] = 0x00;
  
  // COBS encoding
  frameIndex += cobsEncode(logical, 3 + payloadLength, frame + frameIndex);
  
  // Delimitador final
  frame[frameIndex++] = 0x00;
  
  return frameIndex;
}

bool decodeTextResponse(const uint8_t* cobsFrame, size_t cobsFrameLength, char* output, size_t outputSize) {
  uint8_t logical[LOGICAL_MAX];
  size_t logicalLength = 0;
  if (!cobsDecode(cobsFrame, cobsFrameLength, logical, &logicalLength)) return false;
  if (logicalLength < 3) return false;
  size_t payloadLength = ((size_t)logical[0] << 8) | logical[1];
  if (payloadLength > MAX_PAYLOAD) return false;
  if (logicalLength != 2 + payloadLength + 1) return false;
  if (crc8Maxim(logical, 2 + payloadLength) != logical[2 + payloadLength]) return false;
  if (payloadLength < 1) return false;
  uint8_t numberOfCharacters = logical[2];
  size_t packedLength = (numberOfCharacters * 6 + 7) / 8;
  if (1 + packedLength != payloadLength) return false;
  if (numberOfCharacters + 1 > outputSize) return false;
  return unpack6(logical + 3, packedLength, output, numberOfCharacters);
}

bool readResponse(char* output, size_t outputSize, unsigned long timeoutMs) {
  unsigned long start = millis();
  output[0] = '\0';
  while ((unsigned long)(millis() - start) < timeoutMs) {
    while (UnoSerial.available() > 0) {
      uint8_t byteReceived = (uint8_t)UnoSerial.read();
      if (byteReceived == 0x00) {
        if (responseLength > 0) {
          if (decodeTextResponse(responseBuffer, responseLength, output, outputSize)) {
            responseLength = 0;
            return true;
          }
        }
        responseLength = 0;
      } else {
        if (responseLength < RX_MAX) responseBuffer[responseLength++] = byteReceived;
        else responseLength = 0;
      }
    }
    delay(1);
  }
  return false;
}

void sendFrame(const uint8_t* frame, size_t frameLength) {
  UnoSerial.write(frame, frameLength);
  UnoSerial.flush();
}

void expectText(const char* label, const char* expected) {
  char received[TEXT_MAX + 1];
  bool receivedOk = readResponse(received, sizeof(received), RESPONSE_TIMEOUT_MS);
  bool ok = receivedOk && strcmp(received, expected) == 0;
  if (ok) { passCount++; Serial.printf("[PASS] %s -> '%s'\n", label, received); }
  else { failCount++; Serial.printf("[FAIL] %s -> recebido '%s', esperado '%s'\n", label, received, expected); }
}

void expectError(const char* label) {
  char received[TEXT_MAX + 1];
  bool receivedOk = readResponse(received, sizeof(received), RESPONSE_TIMEOUT_MS);
  bool ok = receivedOk && strncmp(received, "ERR:", 4) == 0;
  if (ok) { passCount++; Serial.printf("[PASS] %s -> '%s'\n", label, received); }
  else { failCount++; Serial.printf("[FAIL] %s -> recebido '%s', esperado ERR:*\n", label, received); }
}

void synchronizeUart() {
  while (UnoSerial.available() > 0) UnoSerial.read();
  UnoSerial.write(0x00);
  UnoSerial.flush();
  delay(50);
  while (UnoSerial.available() > 0) UnoSerial.read();
  responseLength = 0;
}

void setup() {
  Serial.begin(115200);
  UnoSerial.begin(UART_BAUD, SERIAL_8N1, UNO_RX_PIN, UNO_TX_PIN);
  responseLength = 0;

  delay(3000);
  synchronizeUart();

  Serial.println();
  Serial.println("=== BANCADA 07 - ENLACE FISICO v1.1 (delimitador duplo) ===");
  Serial.println("Mestre: ESP32");
  Serial.println("Escravo: Arduino Uno");
  Serial.println("UART: 115200 8N1");
  Serial.println();

  uint8_t frame[ENCODED_MAX];
  size_t frameLength;

  frameLength = buildTextFrame("OLA MUNDO", frame, false);
  if (frameLength == 0) { Serial.println("[FAIL] construção do frame válido"); failCount++; }
  else { sendFrame(frame, frameLength); expectText("valido 1", "OLA MUNDO"); delay(50); }

  frameLength = buildTextFrame("TESTE CRC", frame, true);
  if (frameLength == 0) { Serial.println("[FAIL] construção do frame CRC"); failCount++; }
  else { sendFrame(frame, frameLength); expectError("CRC corrompido"); delay(50); }

  frameLength = buildTextFrame("RECUPERA", frame, false);
  if (frameLength == 0) { Serial.println("[FAIL] construção do frame recuperação"); failCount++; }
  else { sendFrame(frame, frameLength); expectText("recuperacao", "RECUPERA"); delay(50); }

  frameLength = buildTextFrame("TRUNCADO", frame, false);
  if (frameLength <= 6) { Serial.println("[FAIL] frame truncado pequeno demais"); failCount++; }
  else {
    // v1.1: frame tem delimitador inicial, então truncamos a partir do meio
    sendFrame(frame, frameLength - 4);
    uint8_t delimiter = 0x00;
    sendFrame(&delimiter, 1);
    expectError("truncado"); delay(50);
  }

  frameLength = buildTextFrame("FIM", frame, false);
  if (frameLength == 0) { Serial.println("[FAIL] construção do frame final"); failCount++; }
  else { sendFrame(frame, frameLength); expectText("valido 2", "FIM"); delay(50); }

  Serial.println();
  Serial.printf("=== RESULTADO FISICO v1.1: %d PASS / %d FAIL ===\n", passCount, failCount);
}

void loop() {
  // Teste executado uma única vez no setup()
}
