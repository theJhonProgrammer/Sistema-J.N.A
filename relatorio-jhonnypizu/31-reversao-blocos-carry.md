# 31 — Reversão por blocos: o lema é recursivo

Estatuto: matemática verificada por derivação + conferência numérica (tabela abaixo executada).
Prioridade ABERTA — corolário do lema em `30-lema-carry.md`, folclore suspeito,
nenhuma reivindicação de ineditismo. Valor explicativo/unificador, não aplicação.

## Estrutura
Base b=4, largura k=5. Escrever A = 4q + r, r em {0,1,2,3}.
A reversão separa: B_r = rev_4(q) + 256·r. Início do bloco S(q) = rev_4(q).
Recorrência: S_next = S + ΔS, ΔS = 5·4^{3−t} − 256, t = ν_4(q+1).
É o mesmo lema do carry em largura 4: tirar um dígito, a lei reaparece.

| q | S | t | ΔS | S_next |
|---:|---:|---:|---:|---:|
| 90 | 165 | 0 | +64 | 229 |
| 91 | 229 | 1 | −176 | 53 |
| 92 | 53 | 0 | +64 | 117 |
| 93 | 117 | 0 | +64 | 181 |
| 94 | 181 | 0 | +64 | 245 |
| 95 | 245 | 2 | −236 | 9 |
| 96 | 9 | 0 | +64 | 73 |

O salto 997→53: fim do bloco q=91 (229+768=997), carry t=1 leva ao início 53.
Decomposição 27/26 do Jhonatan: verdadeira localmente (27=256−229=1024−997;
26=255−229; 53=27+26), mas não geral — contraexemplo S=165, S_next=229,
e 511−2·165=181≠229.

Generalização: base b, largura k, tirar um dígito dá S(q)=rev_{k−1}(q) e a
mesma lei de carry em largura k−1. O lema é recursivo/autossimilar.
