// rand9_1bit.v — Correcao A, 2026-12-10
// Funcao de 1 saida, tabela-verdade aleatoria de 9 entradas, seed fixa 20261210.
// Geracao: Python random.Random(20261210).getrandbits(1) 512 vezes,
// bit i da tabela = saida para a=i (a=0..511), em ordem natural.
// Ones na tabela: 234 / 512
// Representacao: ROM combinacional, wire tt + assign y = tt[a]; 0 FFs.
module top (
  input  [8:0] a,
  output       y
);
  wire [511:0] tt = 512'hde101ea4aac9aeb0de77525291593239f89b0782f0f1d5220f9e589157429d4fe4f83b1a8ab2deec1a5030ef40618258ee18d53648100108ad281209f73ed043;
  assign y = tt[a];
endmodule
