// rand10_1bit.v — Correcao A, 2026-12-10
// Funcao de 1 saida, tabela-verdade aleatoria de 10 entradas, seed fixa 20261210.
// Geracao: Python random.Random(20261210).getrandbits(1) 1024 vezes,
// bit i da tabela = saida para a=i (a=0..1023), em ordem natural.
// Ones na tabela: 484 / 1024
// Representacao: ROM combinacional, wire tt + assign y = tt[a]; 0 FFs.
module top (
  input  [9:0] a,
  output       y
);
  wire [1023:0] tt = 1024'ha644a26aa66974ec22aac86b13e3550baaec2fedc0c7e068ec46a9c4d8f186a27d4c023ea3f42868b14ae52a1506444a1bcd9e327c66d8fe2d835b9afddfc364de101ea4aac9aeb0de77525291593239f89b0782f0f1d5220f9e589157429d4fe4f83b1a8ab2deec1a5030ef40618258ee18d53648100108ad281209f73ed043;
  assign y = tt[a];
endmodule
