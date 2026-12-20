// parity8 — FASE 5, PIZU / Jhonatan, 2026-12-06
// n=8, 1 saida. y = ^a
module top (
  input  [7:0] a,
  output       y
);
  assign y = ^a;
endmodule
