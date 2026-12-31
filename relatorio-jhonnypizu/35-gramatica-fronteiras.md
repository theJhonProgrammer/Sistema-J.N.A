# 35 — Gramática de fronteiras (organização, não resultado novo)

Estatuto: gramática/organização e exemplo didático de
mecanismos conhecidos (CIDR, filtração, q-aditivas). Nenhuma
reivindicação de ineditismo. Valor pedagógico ALEGADO, NÃO
MEDIDO — o teste A/B abaixo é o que decide. Verificações por
execução em 2026-12-30.

## Três papéis, um objeto
Fronteira = nível t (ideal (b^t), a filtração). Carry = evento
de atravessar o nível. ν_b = observador que lê o nível cruzado,
t(n)=ν_b(n+1). Não são objetos distintos.

## Gramática ↔ lema (nota 30)
Decomposição N=P·2^k+C = peças graduadas; fronteiras = ideais
(b^t); carry indica a fronteira = t(n)=ν_b(n+1); estado+correção
= ΔF=G(t). A gramática é o lema lido em português.

## Atualização local
estado_{n+1}=estado_n+correção como filosofia de projeto
(streaming, hardware síncrono, incremental). Sem ganho de
algoritmo declarado; ganho de forma uniforme de raciocinar.
Template de verificação JÁ EXISTE: o monitor de afinidade testa
T(E) depende só de ctz(E) em GF(2) (FFs=N+2 medido, ~6N LUTs,
crossover N=9→10). Detector: mesmo t com ΔF diferente = bug ou
fora da classe. Vale para a classe do lema, não p/ todo incremental.

## CIDR pela dinâmica
IP = inteiro mod 2^32; /p = filtração por bits altos;
Equação-Mãe com k=h (h=32−p); broadcast = maxInfo 2^h−1;
rede muda ⟺ ν_2(IP+1)≥h; rede/broadcast = shift+máscara.
Exemplo conferido: 192.168.1.200/27 → rede .192, broadcast
.223, bloco 32, 8 blocos no /24; .191→.192 ctz=6≥5 muda,
.192→.193 ctz=0 não muda. Ensino padrão é estático
(máscara/AND/tabela); este é dinâmico (nível cruzado).
Identidade de operação é literal (>>h, máscara 2^h−1);
autoria não é nova. LPM não é funcional linear: é busca do
nível mais fino presente na tabela (trie/TCAM).

## Instâncias peneiradas
ENTRAM: bloco/página = Equação-Mãe (o fault não: é mapeamento);
alinhamento = impor C=0; broadcast = maxInfo; mudança de rede
⟺ ν_2≥h; camada probabilística P(ν_2≥t)=2^{−t} COM hipótese
uniforme/passo-1 e delimitação de stride (passo 2^m≥bloco cruza
sempre; conferido: passo 64/linha 64 cruza 256/256).
ENTRAM CORRIGIDOS: OF = c_in⊕c_out no bit de sinal, funcional
GF(2) de dois indicadores, NÃO travessia (0xFF+0xFF: CF=1,OF=0;
0x7F+0x01: CF=0,OF=1, conferido); agregação de rotas = coset
completo+alinhado, NÃO borrow (.32/.64/.96/.128 atravessa dois
/25 e não agrega; .0/.32/.64/.96 agrega, conferido). Borrow
existe no decremento, ν_2(n), dual real — não é agregação.
NÃO ENTRAM: "roteadores executam J.N.A." como autoria; LPM
linear; "page fault na travessia"; "false sharing = broadcast
da RAM" (decomposição explica a colisão, protocolo explica o custo).

## Reindexações (delimitações já medidas, nota 30)
Permutação/Morton preservam; Gray sobre Z não (ΔF=±w_t no mesmo
t); Gray em char 2 sim (−1=+1); Hilbert fora (não linear).

## p = 3h+4i
Identidade afim, coeficientes forçados por 3×32=4×24=96;
família a=2^{5−j}−1 (Mersenne) com âncora a distância 2^j de 32
(k=16,24,28,30,31 → a=1,3,7,15,31; conferido p=0..32).
Tautologia com sabor J.N.A., não atalho de cálculo.

## Teste A/B com transferência (desenho, NÃO rodado)
3 braços, TEMPO TOTAL IGUAL: A tradicional (máscara/AND/tabela),
B gramática (Equação-Mãe, fronteira, carry, maxInfo), C ambos
(tempo dividido). Mesmo instrutor, roteiro fechado, correção cega.
Desfechos: acerto imediato; tempo até resolver; retenção 7 dias;
TRANSFERÊNCIA p/ domínio hierárquico não ensinado; TEMPO ATÉ
DIAGNOSTICAR o erro (primário).
Previsão registrada: ganho em diagnóstico > ganho em acerto.
Falsificador: ganho igual/menor no diagnóstico mata a alegação
dinâmica-vs-estática; sem diferença na transferência, gramática
é vocabulário, não alavanca.
Confound: instrutor acredita no método (roteiro/correção cega
mitigam). Poder baixo com N pequeno: declarar antes.
Não roda em VM: precisa de alunos reais. Sem alunos, parar com
estatuto "valor pedagógico alegado, não medido" é legítimo.
