// parity8 ^ (a0&a4) ^ (a1&a5) ^ (a2&a6) ^ (a3&a7) — FASE 5b, PIZU / Jhonatan, 2026-12-06
// n=8, 1 saida. Uniao do suporte nao-linear: {a0,a4,a1,a5,a2,a6,a3,a7} = 8 bits.
module top (
  input  [7:0] a,
  output       y
);
  assign y = (^a) ^ (a[0] & a[4]) ^ (a[1] & a[5]) ^ (a[2] & a[6]) ^ (a[3] & a[7]);
endmodule
