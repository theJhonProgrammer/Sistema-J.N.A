# Fase 2, peça 2 — monitor de afinidade como autoteste: resultado (2026-12-15)

Jhonatan delegou a escolha da ordem (2026-12-15 03:44 -03); escolhida
esta peça por ser a assinatura mais própria do projeto: o monitor que
decide afinidade em fluxo, com estado N+2, fugindo da tabela 2^N.

## O que foi construído

- `affine_monitor.v` — o monitor da Missão 1, sem alteração.
- `jna_autoteste.v` — contador interno varre E=0..1023 (N=10, o ponto
  do crossover medido) alimentando bloco sob teste + monitor; no fim,
  `bad` diz se o bloco é afim e `b`/`a` entregam os coeficientes
  aprendidos. Quatro blocos de estudo selecionáveis: paridade e XNOR
  (afins), AND-XOR e maioria (não afins).
- `tb_autoteste.v` — bancada com veredito esperado por bloco.

## Simulação (Icarus Verilog 12.0, saída bruta)

```
paridade10: bad=0 (esperado 0) b=0 a=1111111111 ciclos=1024
xnor10: bad=0 (esperado 0) b=1 a=1111111111 ciclos=1024
and_xor: bad=1 (esperado 1) b=0 a=0000001100 ciclos=1024
maioria3: bad=1 (esperado 1) b=0 a=0000000000 ciclos=1024
falhas=0
OK
```

Os coeficientes conferem com a álgebra: paridade tem todos os a=1 e
b=0; XNOR difere só no b=1 — o `f(0)` que o golden sem ele não via,
aqui aprendido na primeira amostra.

## Síntese (Yosys 0.33, synth_ice40, ulimit -v 1048576)

```
SB_LUT4   86
SB_DFF    25  (24 SB_DFFESR + 1 SB_DFFSR)
SB_CARRY  19
```

Isso inclui monitor + contador de varredura + os 4 blocos de estudo.
O monitor sozinho em N=10 mediu 60 LUTs/12 FF na Missão 1; o resto é
o andaime do autoteste. A tabela-verdade de 10 entradas custaria
116 LUTs como ROM (crossover) e não diagnosticaria nada.

## Limites declarados

- Afinidade não é defeito: CRC/ECC devem ser afins. O alarme só vale
  onde o bloco deveria ser não-linear — fronteira do uso, não do
  circuito.
- Simulação + síntese, sem placa nem timing fechado.
- Varredura completa custa 2^N ciclos: em N=10 são 1024; o estado é
  pequeno, o tempo é exponencial no número de entradas. Estado
  pequeno não é tempo pequeno — declarar os dois.
