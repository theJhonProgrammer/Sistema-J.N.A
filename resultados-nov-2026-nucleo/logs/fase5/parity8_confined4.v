// parity8 ^ (a0&a1) ^ (a2&a3) — FASE 5, PIZU / Jhonatan, 2026-12-06
// n=8, 1 saida. Nao-linearidade confinada em 4 bits (a0..a3).
module top (
  input  [7:0] a,
  output       y
);
  assign y = (^a) ^ (a[0] & a[1]) ^ (a[2] & a[3]);
endmodule
