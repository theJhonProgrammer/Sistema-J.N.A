# 01 · Matemática e equações

## O núcleo
- Identidade central `2^-n = 2/2^(n+1)` [D/Relatorio_Consolidado_JNA.md:16],
  generalizada `2^-n = 2^k/2^(k+n)`; denominador fixo `2^m` vira "janela" de
  ponto fixo Qm [D/02-resumo-descobertas-novas-20260908.md:22].
- "Regra-Mestra": somar expoentes e fazer um shift
  [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:50]. Ultra branchless, Unificada,
  Universal e Cancelamento Mágico estão tabelados com sinônimos em
  [D/nomenclatura-jna.md:9-15] — a tabela de sinonímia em si é um artefato
  valioso: sem ela, cada IA renomeia a mesma fórmula e o projeto se fragmenta.
- Endereçador Dimensional `2^n·[2^d·2^2·2^-3]=2^(n+casa)`, casa=d−1
  [D/02-resumo-descobertas-novas-20260908.md:11]: soma de expoentes com
  roupagem dimensional; valor mnemônico, não física nova.

## Valor argumentado
Potência de 2 como shift é strength reduction clássica; ponto fixo Qm é DSP
de décadas. O que é dele: ter chegado por exploração, nomear a janela,
compor a família e — principalmente — medir onde perde. A Tríade em loop foi
muito mais lenta que a divisão de biblioteca; só a versão desenrolada ganhou
[D/Relatorio_Omni_Triade_Binaria.md:68]. Identidade não garante performance:
essa lição, registrada, vale mais que o ganho relatado.
Ganhos relatados (não reverificados nesta leitura): ARM64 2,83–2,84× scalar /
24,77–24,80× vetorizado; MCU sem FPU 83,0–98,2% em 12 chips
[D/Relatorio_Consolidado_JNA.md:17-18]. No Termux, bitwise ≈ div/mod e LUT
mais lenta [D/resultado_auditoria_jna_termux.txt:5-14] — resultado negativo
publicado, sinal de honestidade. Em hardware nosso (ledger dez/2026),
agrupamento em potência de 2 é fiação: PIZU combinacional 0 LUTs.

## Erros a corrigir antes de citar
- "Unificada" `b^-n = b/b^(1-n)` está errada: o lado direito é `b^n`
  [D/nomenclatura-jna.md:13]. Corrigido o sinal, é identidade em qualquer
  base; o que muda é a utilidade como shift.
- "Universal" é tautológica (contém `b^n` dos dois lados) [D/nomenclatura-jna.md:14].
- Mini Dossiê mistura limite de shift inteiro com limite de float e afirma
  "0 ULP sempre" sem faixa [D/Mini_Dossie_JNA_Facil.md:52-55,91] — falso sem faixa.
- Ultra branchless ≠ tempo constante provado [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:42]:
  exige assembly e modelo de timing.
- Magnitude/cauda: key é o expoente, magnitude=2^key, fração=cauda/magnitude
  [D/Do_Bit_ao_Ponto_Flutuante.md:104-107] — "exatamente mantissa" é impreciso.
