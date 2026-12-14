# 02 · Operador de corte e divisores divNu

## A ideia-mãe
`N = prefixo×2^k + cauda` [D/Relatorio_Consolidado_JNA.md:23]; caso MSB
magnitude+cauda [D/Do_Bit_ao_Ponto_Flutuante.md:24]; caso LSB
`N=(N&-N)×(N>>a)` [D/Relatorio_Consolidado_JNA.md:24];
`N mod 16 = (4c+10d+u) mod 16` exato nos 900 números de 3 dígitos
[D/Relatorio_Consolidado_JNA.md:30]. Pack6 é o mesmo operador aplicado a um
fluxo de bits [D/Relatorio_Consolidado_JNA.md:50]; radix-4 é o corte com k=2
repetido [D/Relatorio_Consolidado_JNA.md:59].

## Divisores de Mersenne
Família divNu para `2^w−1` [D/nomenclatura-jna.md:45]: Tríade usa `4≡1 (mod 3)`
e soma de blocos de 2 bits (s4) [D/Relatorio_Omni_Triade_Binaria.md:24];
Héptade usa `8≡1 (mod 7)` [D/nomenclatura-jna.md:24]. É casting-out clássico
em base potência de 2 — e a forma fechada que verificamos em dez/2026,
`q=S+⌊D_B(n)/d⌋`, fecha a correção sem guarda. Prior art: casting-out nines,
redução Mersenne, divisão por constante (Granlund–Montgomery).
Base 10 é o espelho pedagógico: `Q=3·dez+(dez+un)/3`
[D/ANEXO_teoria_numeros_base10.txt:15], com o próprio anexo admitindo que
soma de dígitos é truque antigo e base 10 custa caro em chip binário
[D/ANEXO_teoria_numeros_base10.txt:9,99].

## Valor e limites
Valor: uma só congruência (`2^w≡1 mod 2^w−1`) gerando família nomeada,
ensinável da base 10 ao hardware, e conectada a CRC com gerador `x^w−1`
(relatado em [D/09-resposta-qwen-e-pedido-de-skills-20260910.md:44-57]).
Limites: contradição sobre domínio do div3u (|n|≤31 num documento
[D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:63] vs zero falhas −3000..3000 em
outro [D/Relatorio_Omni_Triade_Binaria_Atualizado.md:37]) — o limite é a
largura dos shifts escritos e precisa ser declarado por largura. "Sem
divisão" ainda usa `%`/`/` em algumas formas apresentadas
[D/Relatorio_Omni_Triade_Binaria.md:34]. "Primo Binário" é só teste de
`N mod 3`, não primalidade [D/ANEXO_teoria_numeros_base10.txt:33].
O erro 342→358 que gerou a "Escala Universal" e plano de licenciamento está
registrado e desclassificado [D/Relatorio_Consolidado_JNA.md:34] — exemplo
perfeito de por que tabela à mão passa por script antes de virar afirmação.
