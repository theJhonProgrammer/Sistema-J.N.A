// parity8 — FASE 5b, PIZU / Jhonatan, 2026-12-06
// n=8, 1 saida. y = ^a. Uniao nao-linear: 0.
module top (
  input  [7:0] a,
  output       y
);
  assign y = ^a;
endmodule
