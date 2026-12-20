// parity8 ^ (a0&a4) ^ (a2&a6) — FASE 5, PIZU / Jhonatan, 2026-12-06
// n=8, 1 saida. Nao-linearidade espalhada (a0,a4,a2,a6).
module top (
  input  [7:0] a,
  output       y
);
  assign y = (^a) ^ (a[0] & a[4]) ^ (a[2] & a[6]);
endmodule
