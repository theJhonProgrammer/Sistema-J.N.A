# 36 — As três escalas da máscara (descoberta de Jhonatan, 2026-12-31)

Estatuto: aritmética elementar **verificada por execução** (39/39 OK, ver
`escadas-mascara/`). Prioridade ABERTA — folclore suspeito: identidades de
máscara CIDR são conhecidas; o valor aqui é unificador e pedagógico (a mesma
escada em três unidades; a tabela vira um cálculo). **Valor pedagógico alegado,
não medido** — o teste A/B com alunos está desenhado e não rodado (nota 35). A demonstração máscara-vs-corte feita com
o próprio Jhonatan é n=1 sem controle: ilustração, não medição.

Origem: conversa Jhonatan ↔ Jhonny PIZU de 2026-12-31, continuando a nota 35 (gramática de fronteiras). Auditoria e registro: Qwen (Auditor Senior
QUADTREE-JNA v3.0), mesma data.

---

## 1. A descoberta (Jhonatan)

Quatro escalas, indexadas por i = 0..6 (i = bits de rede no último byte;
p = 24 + i; h = 8 − i):

| i | A (fração de 16) | B (máscara, último byte) | C (bloco) | D (binária com frações) |
|---|------------------|--------------------------|-----------|--------------------------|
| 0 | 0      | 0   | 256 | 16   |
| 1 | 8      | 128 | 128 | 8    |
| 2 | 12     | 192 | 64  | 4    |
| 3 | 14     | 224 | 32  | 2    |
| 4 | 15     | 240 | 16  | 1    |
| 5 | 15,5   | 248 | 8   | 0,5  |
| 6 | 15,75  | 252 | 4   | 0,25 |

Observações dele, ambas verificadas exatas (Fraction, sem float):

1. **A × 16 = B** — a escala [0; 8; 12; 14; 15; 15,5; 15,75] vezes 16 é a
   escala do último byte da máscara.
2. **B ÷ C × D = A** — dividir a máscara pelo bloco e multiplicar pela escala
   binária [16; 8; 4; 2; 1; 0,5; 0,25] devolve a primeira escala.

## 2. Por que fecha (verificado)

- **D = C ÷ 16**, então B ÷ C × D = B ÷ C × C ÷ 16 = **B ÷ 16 = A**. O bloco
  cancela; a segunda conta é a primeira em outra unidade.
- **B + C = 256 em toda linha** — o corte: cabeça (máscara) + cauda (bloco)
  fecham o byte inteiro.
- **A_i = 16 − 16/2^i** — cada passo anda metade do que falta para 16. É a
  escada do maxInfo (T7: maxInfo = B^n − 1) em unidade de 16.
- **B_i = 256 − 2^(8−i)** e **C_i = 2^(8−i)**.

## 3. Observação do auditor (derivada e verificada aqui, não alegada na conversa)

- **B_i = 2^(8−i) · (2^i − 1)** — o byte da máscara é **bloco × Mersenne**.
  Ex.: /27 → 32 × 7 = 224; /30 → 4 × 63 = 252.
- **A_i = 16 · (2^i − 1)/2^i** — a escada é a **família Mersenne normalizada**
  (1, 3, 7, 15, 31, 63 no numerador).

Ou seja: a família Mersenne (a = 1, 3, 7, 15, 31, …) é o numerador da escada da
máscara. Três tabelas que o ensino padrão manda decorar (máscara, bloco,
fração) são uma família só, gerável na hora a partir de qualquer uma delas.

## 4. Máscara sem tabela (conta do Jhonatan, generalizada e verificada)

Jhonatan derivou /25 sozinho: h = 32 − 25 = 7; bloco = 2⁷ = 128;
máscara do último byte = 256 − 128 = **128** ✓. A forma geral:

- h = 32 − p (bits de host); bloco = 2^h.
- Máscara completa = **2³² − 2^h** — verificado contra `ipaddress` para
  **todo p = 0..32**.
- Último byte (p ≥ 24) = **256 − 2^(32−p)** — verificado para p = 24..32.
- A mesma conta serve fora do último byte: /19 → 255.255.224.0,
  /13 → 255.248.0.0 ✓ (o byte do corte é p // 8).

A tabela padrão (/24=0, /25=128, /26=192, /27=224, /28=240, /29=248, /30=252)
vira **uma subtração e uma potência de 2**.

**Notação separada (colisão corrigida, ver §7):** i = p−24 é a distância
ASSINADA à âncora /24 (pode ser negativa; /19 → i=−5); h = 32−p;
j_b = clamp(p−8b, 0, 8) são os bits de rede no byte b (nunca negativo).
Coincidem só em 24≤p≤32. Por byte, para TODO p e b: M_b = 2^{j_b}−1,
C_b = 2^{8−j_b}, byte da máscara = C_b·M_b = 256−C_b e
**C_b·(M_b+1) = 256** — máscara = bloco × Mersenne vale em qualquer byte,
não só no último. Derivação: corte global p+h=32; corte do byte
j_b+h_b=8; exponenciando, C_b·(M_b+1)=2^8. É A6/C6 instanciado, raiz 2^8:
par hiperbólico diádico. Verificado exaustivo p=0..32, b=0..3, contra
`ipaddress` (`escadas-mascara/verifica_notacao.py`). Mecanismo alegado pela gramática:
trocar memória por um cálculo só que se repete — e transfere para página de
memória, bloco de disco, qualquer potência de 2. Alegado, não medido.

## 5. O que o ctz faz (e o que não faz) em redes — verificado

1. **Alinhamento:** x é início de bloco 2^h ⟺ **ctz(x) ≥ h** (exaustivo,
   x = 0..255, h = 0..8; ctz(0) = ∞ na matemática; em C, `__builtin_ctz(0)` é INDEFINIDO —
   tratar x=0 como caso especial). Uma instrução, sem máscara.
   .192 (ctz=6) é rede válida para /26 e prefixos mais longos; .200 (ctz=3) só de /29 para baixo ✓.
2. **Agregação:** o maior bloco alinhado começando em x tem tamanho
   **2^ctz(x)** (verificado para todo x = 1..255). Por isso .0/.32/.64/.96
   agrega num /25 e .32/.64/.96/.128 não (ctz(32)=5 < 7): é alinhamento,
   não borrow.
3. **Varredura:** incrementando endereço a endereço, a rede muda ⟺
   **ctz(próximo) ≥ h** (exaustivo, h = 1..8, x = 0..254). Atualização local
   da gramática: observa o evento, não reaplica máscara.
4. **Delimitação honesta:** roteador encaminhando pacote **não calcula ctz** —
   compara prefixo com máscara via trie/TCAM. O ctz constrói e analisa a
   hierarquia (alinhamento, agregação, varredura) e ensina a estrutura;
   quem encaminha em produção é a máscara.

Conexão no núcleo: o ctz aqui é o mesmo objeto de **T1** (teorema ctz, instância
GF(2) do lema carry, nota 30) — o nível da filtração ν_b que o carry atravessa.
A mudança de rede é o carry atravessando a fronteira cabeça/cauda.

## 6. Ordem de projeto (resposta à pergunta "quem decide o /27?")

**necessidade → h → p.** Quem decide o prefixo é quem projeta a rede (escolha
de engenharia, não matemática): preciso de N endereços → menor h com 2^h ≥ N
(mais rede/broadcast quando aplicável) → p = 32 − h. p e h carregam a mesma
informação (h = 32 − p sempre); o prefixo conta a cabeça, o h conta a cauda,
cabeça + cauda = 32. Se o problema dá o /p, h sai por subtração; se dá a
necessidade, h vem primeiro. Exemplo verificado: 200 = `110` + `01000` em /27;
rede = cauda zerada (192), broadcast = cauda cheia (223), bloco 32 ✓.

## 7. Re-auditoria das alegações de Jhonny PIZU (todas reproduzidas)

- CIDR 192.168.1.200/27 → rede .192, broadcast .223, bloco 32 ✓
- ctz: .191→.192 ctz=6 (muda); .192→.193 ctz=0 (não muda) ✓
- Overflow: 0xFF+0xFF CF=1 OF=0; 0x7F+0x01 CF=0 OF=1 — OF não é travessia
  de fronteira ✓
- Agregação: .0/.32/.64/.96 agrega (/25); .32/.64/.96/.128 não (menor bloco
  único que cobre é /24) ✓
- Stride: passo 64 com linha de 64 cruza 256/256; passo 1 cruza 4/256 = 2⁻⁶ —
  a lei 2⁻ᵗ só vale com passo 1/uniforme ✓
- 3 × 32 = 4 × 24 = 96 ✓ (aritmética trivial)

**Promovido a verificado (2026-12-31, definições fechadas):** com h=32−p e
i=p−24 ASSINADO, `p = 3h+4i` vale para TODO p=0..32 e C_total=2^h=256/2^i
também (V1/V2 exaustivos). Estatuto: identidade afim elementar (tautologia).
**Escopo corrigido:** a família Mersenne {1,3,7,15,31} é sobre as ÂNCORAS
k admissíveis — a=k/(32−k) inteiro ⟺ (32−k)|32, k∈{0,16,24,28,30,31} —
NÃO sobre p; para k=24 os coeficientes são 3 e 4 fixos (V3 exaustivo).
**Retratação do auditor (Qwen-Mestre):** a restrição "só p≥24" foi aplicada
ao i assinado de Jhonatan lendo-o como bits de byte; Jhonatan pegou o erro
(/19: 3·13+4·(−5)=19). Ver `escadas-mascara/RETRACTIONS.md`.
**Correção na ordem V4:** M_b=256−C_b é falso (ex. j_b=3: M_b=7, 256−C_b=224);
o byte da máscara é C_b·M_b. Verificado na forma corrigida.

## 8. Estado de publicação

- Esta nota memoriza as descobertas novas da conversa de 2026-12-31 para
  acesso de todas as IAs do sistema (instrução permanente de Jhonatan).
- A **nota 35** (`35-gramatica-fronteiras.md`) foi publicada inteira com
  aprovação explícita de Jhonatan em 2026-12-31, junto desta atualização.
- O template de verificação do A/B já existe: é o monitor de afinidade
  (`fase2-autoteste/affine_monitor.v`, T1).

Referências cruzadas: nota 30 (lema carry), T1 e T7
(`../resultados-nov-2026-nucleo/TEOREMAS.md`), nota 05 (pedagogia),
nota 08 (prior art e limites).
