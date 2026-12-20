// parity8 ^ (a0&a1)^(a1&a2)^(a2&a3)^(a3&a4)^(a4&a5)^(a5&a6)^(a6&a7)^(a7&a0)
// FASE 5c (a), PIZU / Jhonatan, 2026-12-06
// n=8, 1 saida. Contraexemplo de decomposicao: cadeia ciclica de ANDs de grau 2.
module top (
  input  [7:0] a,
  output       y
);
  assign y = (^a)
    ^ (a[0] & a[1]) ^ (a[1] & a[2]) ^ (a[2] & a[3]) ^ (a[3] & a[4])
    ^ (a[4] & a[5]) ^ (a[5] & a[6]) ^ (a[6] & a[7]) ^ (a[7] & a[0]);
endmodule
