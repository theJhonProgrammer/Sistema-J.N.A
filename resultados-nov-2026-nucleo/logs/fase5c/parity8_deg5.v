// parity8 ^ (a0&a1&a2&a3&a4) — FASE 5c (b), PIZU / Jhonatan, 2026-12-06
// n=8, 1 saida. Contraexemplo de decomposicao: termo unico de grau 5.
module top (
  input  [7:0] a,
  output       y
);
  assign y = (^a) ^ (a[0] & a[1] & a[2] & a[3] & a[4]);
endmodule
