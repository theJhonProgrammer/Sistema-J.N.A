# 33 — Espelho J.N.A (A6/E4/C6/C6b)

ESTATUTO: álgebra elementar — reorganização de lei de expoentes +
AM-GM + cancelamento multiplicativo. Sem reivindicação de ineditismo.

- A6 J.N.A Par-Espelho: 2^n · 2^(c-n) = 2^c; involução j = c-n;
  página do caderno é c=-1 (j=-(n+1), espelho em -0.5); Original c=1;
  inverso puro c=0.
- E4 J.N.A Janela Dual: 2^j = N0/2^n, numerador fixo; com N0=0.5
  reproduz a escala 2^-1..2^-5; dual do ponto fixo (denominador fixo).
- C6 J.N.A Par Hiperbólico: (0.5/k)·(k/2) = 0.25 para todo k;
  soma mínima 1 em k=1 (AM-GM); s_k = k/2, PA de razão 2^-1.
- C6b: s_k = k × a/(2a) para qualquer a≠0; a razão 1/2 é classe de
  equivalência (k/(2k) = 5/10 = 3/6), leitura do Jhonatan.

Lição registrada: o FAIL inicial do teste s_k era bug de range
(comparava s_2..s_10 com s_1..s_9, offset de 1), não da álgebra;
corrigido para range(2,11), os seis testes passam.
