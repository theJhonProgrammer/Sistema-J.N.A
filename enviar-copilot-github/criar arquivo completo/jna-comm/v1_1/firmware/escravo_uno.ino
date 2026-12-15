/*
  BANCADA 07 - ESCRAVO ARDUINO UNO - v1.1 (delimitador duplo)
  UART: Serial (pinos 0 e 1) a 115200 baud
  Protocolo J.N.A-Comm v1.1: COBS + CRC-8/Maxim + pack6
  
  NOTA: [superado 2026-12-15] era idêntico ao v1.0; teto único payload 124/texto 164 e guarda de decode corrigidos (M-PROTOCOLO).
  Quando recebe 0x00 com buffer vazio, apenas reseta (sem responder).
  Isso torna o escravo compatível com delimitador duplo sem alterações.
*/
#include <Arduino.h>
#include <string.h>

#define MAX_PAYLOAD 124  // teto unico (2026-12-15, opcao b): RX_MAX 128 -> logico 127 -> payload 124
#define LOGICAL_MAX (2 + MAX_PAYLOAD + 1)
#define RX_MAX 128
#define TEXT_MAX 164  // 164 chars -> pack6 123 B -> payload 124 B

static uint8_t rxBuffer[RX_MAX];
static uint8_t g_logical[LOGICAL_MAX];
static uint8_t g_encoded[LOGICAL_MAX + 2];
static uint8_t g_payload[MAX_PAYLOAD];  // guarda e buffer com o mesmo teto
static char    g_text[TEXT_MAX + 1];
static size_t rxLength = 0;
static bool rxOverflow = false;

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

size_t cobsEncode(const uint8_t* in, size_t len, uint8_t* out) {
  size_t ri = 0, wi = 1, ci = 0; uint8_t code = 1;
  while (ri < len) {
    if (in[ri] == 0) { out[ci] = code; ci = wi++; code = 1; ri++; }
    else { out[wi++] = in[ri++]; code++;
      if (code == 0xFF) { out[ci] = code; ci = wi++; code = 1; } }
  }
  out[ci] = code; return wi;
}

bool cobsDecode(const uint8_t* in, size_t len, uint8_t* out, size_t* outLen) {
  if (len == 0) return false;
  size_t ii = 0, oi = 0;
  while (ii < len) {
    uint8_t code = in[ii]; if (code == 0) return false;
    ii++; size_t copy = code - 1;
    if (ii + copy > len) return false;
    if (oi + copy > LOGICAL_MAX) return false;
    for (size_t i = 0; i < copy; i++) out[oi++] = in[ii++];
    if (code < 0xFF && ii < len) { if (oi >= LOGICAL_MAX) return false; out[oi++] = 0; }
  }
  *outLen = oi; return true;
}

size_t pack6(const char* t, uint8_t* out) {
  size_t oi = 0; uint8_t bb = 0, bc = 0;
  for (size_t i = 0; t[i]; i++) {
    int v = t[i] - 32; if (v < 0 || v > 63) return 0;
    for (int b = 5; b >= 0; b--) { bb = (bb << 1) | ((v >> b) & 1); bc++;
      if (bc == 8) { out[oi++] = bb; bb = 0; bc = 0; } }
  }
  if (bc > 0) out[oi++] = (bb << (8 - bc));
  return oi;
}

bool unpack6(const uint8_t* in, size_t inLen, char* out, size_t n) {
  if (n >= 256) return false;
  size_t req = (n * 6 + 7) / 8; if (req > inLen) return false;
  size_t bp = 0;
  for (size_t i = 0; i < n; i++) {
    uint8_t v = 0;
    for (uint8_t b = 0; b < 6; b++) {
      size_t bi = bp / 8; uint8_t bt = 7 - (bp % 8);
      v = (v << 1) | ((in[bi] >> bt) & 1); bp++;
    }
    out[i] = (char)(v + 32);
  }
  out[n] = 0; return true;
}

void sendText(const char* text) {
  size_t tl = strlen(text);
  if (tl > TEXT_MAX) return;
  g_payload[0] = (uint8_t)tl;
  size_t pl = 1 + pack6(text, g_payload + 1);
  if (tl > 0 && pl == 1) return;
  if (pl > MAX_PAYLOAD) return;
  g_logical[0] = (uint8_t)(pl >> 8);
  g_logical[1] = (uint8_t)(pl & 0xFF);
  memcpy(g_logical + 2, g_payload, pl);
  g_logical[2 + pl] = crc8Maxim(g_logical, 2 + pl);
  size_t el = cobsEncode(g_logical, 3 + pl, g_encoded);
  g_encoded[el++] = 0x00;
  Serial.write(g_encoded, el);
  Serial.flush();
}

void handleFrame(const uint8_t* frame, size_t fl) {
  size_t ll = 0;
  if (!cobsDecode(frame, fl, g_logical, &ll)) { sendText("ERR:COBS"); return; }
  if (ll < 3) { sendText("ERR:SHORT"); return; }
  size_t pl = ((size_t)g_logical[0] << 8) | g_logical[1];
  if (pl > MAX_PAYLOAD) { sendText("ERR:LIMIT"); return; }
  if (ll != 2 + pl + 1) { sendText("ERR:LEN"); return; }
  if (crc8Maxim(g_logical, 2 + pl) != g_logical[2 + pl]) { sendText("ERR:CRC"); return; }
  if (pl < 1) { sendText("ERR:PACK"); return; }
  uint8_t nc = g_logical[2];
  size_t pk = (nc * 6 + 7) / 8;
  if (1 + pk != pl) { sendText("ERR:PACK"); return; }
  if (!unpack6(g_logical + 3, pk, g_text, nc)) { sendText("ERR:PACK"); return; }
  sendText(g_text);
}

void setup() {
  Serial.begin(115200);
  delay(100);
  while (Serial.available() > 0) Serial.read();
  rxLength = 0;
  rxOverflow = false;
}

void loop() {
  while (Serial.available() > 0) {
    uint8_t b = (uint8_t)Serial.read();
    if (b == 0x00) {
      // Delimitador com buffer vazio: apenas reseta (compatível com v1.1)
      if (rxOverflow) sendText("ERR:OVERFLOW");
      else if (rxLength > 0) handleFrame(rxBuffer, rxLength);
      rxLength = 0; rxOverflow = false;
    } else if (!rxOverflow) {
      if (rxLength < RX_MAX) rxBuffer[rxLength++] = b;
      else rxOverflow = true;
    }
  }
}
