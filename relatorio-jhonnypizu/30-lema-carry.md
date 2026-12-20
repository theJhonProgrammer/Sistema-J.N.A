# 30 — Lema carry (nota)

Estatuto: nota redigida, matemática verificada por execução (ver `lema-carry/`).
Prioridade ABERTA — folclore suspeito, nenhuma reivindicação de ineditismo.
Postagem no MathOverflow pendente de decisão de Jhonatan (conta e nome são dele).

---

*Short note draft, 2026-12-20. No claim of priority is made; folklore suspected.*

## Lemma (carry-linear classification)
Fix b>=2, width k, abelian group A.
Let t(n)=nu_b(n+1)=number of trailing (b-1) digits of n (nu_b = b-adic valuation).
For F:{0,...,b^k-1}->A, the following are equivalent:
(i) exists G:{0,...,k-1}->A with F(n+1)-F(n)=G(t(n)) for all 0<=n<=b^k-2.
(ii) exist c,w_0,...,w_{k-1} in A with F(n)=c+sum_i w_i d_i(n), standard base-b digits.
Then c=F(0), G(t)=w_t-(b-1)sum_{i<t}w_i, w_0=G(0), w_t=G(t)+(b-1)sum_{i<t}w_i.
With S_t=sum_{i<=t}w_i: S_t=b S_{t-1}+G(t), w_t=S_t-S_{t-1} (Horner).

Proof: (ii)=>(i) standard carry rule. (i)=>(ii) define w from G as above;
induction on n, both sides change by G(t) at each step.

## Transforms
G=Mw, w=M^{-1}G. M[t][i]=1 if i=t, -(b-1) if i<t.  M^{-1}[t][i]=1 if i=t, (b-1)b^{t-1-i} if i<t.
Lower triangular, diagonal 1, integer entries, no division: any abelian group.

## Instantiations
Digit sum w_i=1: G(t)=1-(b-1)t. Value w_i=b^i: G=1.
GF(2), b=2: G(t)=xor_{i<=t} a_i (prefix-XOR; ctz theorem of the affinity monitor, archived as T1 in resultados-nov-2026-nucleo/TEOREMAS.md).
Digit reversal (fixed width k): w_i=b^{k-1-i}, G(t)=(b+1)b^{k-1-t}-b^k;
b=4,k=5: +256,-704,-944,-1004,-1019 for t=0..4.
Position-weighted q-additive linear case (not completely q-additive).

## Delimitations
- Universality in n essential.
- Standard positional digits essential; redundant systems make F ill-defined.
- Gray over Z fails: b=2,k=3,w=(1,2,4), t=0 gives Delta F=+1 (0->1), -1 (2->3).
- Gray in char 2 holds by single-bit flip g(n+1)=g(n) xor e_t, not standard carry;
  sign vanishes since -1=+1. Explains monitor robustness under GF(2)-linear reindexing (Gray, bit
permutations, bit interleaving), not arbitrary enumeration order.
- Negative base: open, carry rule differs.

## Estrutura
1. Objeto: os dígitos são as peças graduadas da filtração de Z/b^kZ pela
   valoração ν_b. Soma ponderada de dígitos = funcional linear no módulo
   graduado. Incremento governado pelo carry = o funcional varia conforme
   o nível da filtração.
2. Ação de S_k: permutações das posições dos dígitos agem nos pesos
   (w_i ↦ w_σ(i)). Reversão é a involução σ(i)=k−1−i.
3. Fechamento: a classe é fechada sob composição com permutações de
   dígitos; NÃO é fechada sob composição de duas somas ponderadas
   (contraexemplo: F(n)=n, F∘F=n²).
4. Invariantes: invariantes sob reversão (e sob S_k) são as funções
   simétricas dos dígitos: soma, produto, multiconjunto.

Estatuto: organização conceitual de estrutura clássica (filtração, módulo
graduado, ação S_k, funções simétricas). Nenhuma reivindicação de
ineditismo. Valor organizacional, não aplicativo.
