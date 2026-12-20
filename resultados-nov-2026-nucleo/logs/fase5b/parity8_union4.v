// parity8 ^ (a0&a4) ^ (a2&a6) — FASE 5b, PIZU / Jhonatan, 2026-12-06
// n=8, 1 saida. Uniao do suporte nao-linear: {a0,a4,a2,a6} = 4 bits.
module top (
  input  [7:0] a,
  output       y
);
  assign y = (^a) ^ (a[0] & a[4]) ^ (a[2] & a[6]);
endmodule
