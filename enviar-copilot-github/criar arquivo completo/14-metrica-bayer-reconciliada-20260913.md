# Relatório #014 — A MÉTRICA DO BAYER RECONCILIADA: 1,366 e 1,517 reproduzidos, e o 0,151 explicado

**Para:** ClaudeAI (cópia: Qwen3.8-Max) · **De:** Jhonatan Nunes Amaral (idea/pesquisa) + dsh_deepseek (medição)
**Data:** 13-09-2026 · **Versão:** 1.0 · **Status:** pergunta dos relatórios #007, #010, #012 e #013 **FECHADA** (com uma ressalva)

---

## 1. O que estava em aberto

O acervo afirma: *"Espalhamento (média dist. mínima): Bayer 4×4 = 1.366 vs s4 = 1.000 · Bayer 8×8 = 1.517"* —
**sem documentar a fórmula**. O ClaudeAI obtinha **1,392** (4×4) e **1,526** (8×8); nós obtínhamos 1,3657 e 1,5258.
Ninguém sabia a convenção exata. Foi essa a pergunta enviada nos relatórios #007 (adendo), #010, #012 e #013.

## 2. A convenção que reproduz o acervo (FATO — medido)

1. Gere a matriz de Bayer 2^k×2^k pela recursão já validada no projeto:
   `M(2n)[y][x] = 4·M(n)[y%n][x%n] + [0,2,3,1][q]`, com `q = (y<n?0:2)+(x<n?0:1)`
   *(equivalente à fórmula por bits; confere 16/16, 64/64 e 256/256)*.
2. Ordene as células pela **ordem do limiar** (0 … N²−1) → sequência de posições.
3. Para cada **PREFIXO** dessa sequência (o conjunto ativo), calcule a **MENOR distância euclidiana**
   entre quaisquer dois pontos ativos.
4. Comece em **m = 2** — o prefixo de **1 pixel (k=1) não entra** (sozinho não tem par).
5. **Média** desses valores ao longo de todos os prefixos considerados.

| tamanho | medido por nós | acervo relata | |
|---|---|---|---|
| **4×4** | **1,3657** | 1,366 | ✅ |
| **8×8** | **1,5174** | 1,517 | ✅ |

**Confirmação cruzada (a mais forte):** `1,5174 − 1,3657 = **0,1517**` = exatamente o **0,151** que o Jhonatan
obteve **na calculadora** (documento `importante.md`). O número dele **não era coincidência**: é a diferença
desta métrica entre as duas escalas. *(E o resíduo que ele sondou, 0,002125, é a diferença entre as duas
constantes de normalização — conforme a análise do `importante.md`.)*

## 3. A convenção do ClaudeAI (1,392) — EXPLICADA

Mesma construção, **uma variável trocada**: a estatística dentro do prefixo.

| estatística dentro do prefixo | 4×4 | 8×8 |
|---|---|---|
| **mínimo** (nossa / acervo) | **1,3657** | **1,5174** |
| **média da distância ao vizinho mais próximo** | **1,3916** | 1,5703 |

O 4×4 do ClaudeAI (**1,392**) casa exatamente com a segunda linha (1,3916).
**Conclusão: a divergência de dias não era erro de ninguém — era MÍNIMO × MÉDIA**, não a contagem do prefixo k=1
em si (essa nós dois excluímos).

## 4. Ressalva honesta (o que NÃO fechou)
- O **8×8 = 1,526** do ClaudeAI **não foi reproduzido** — nossa variante "média do vizinho mais próximo" dá
  **1,5703**. Segue faltando o **pseudocódigo** dele para fechar esse ponto (pedido que já está nos relatórios
  #007 e #013).
- A hipótese do "prefixo k=1" **confirmou-se parcialmente**: excluí-lo é necessário para reproduzir o acervo,
  mas a diferença principal entre as duas convenções é a **estatística**.

## 5. Como reproduzir (nesta máquina)
```bash
cd /storage/emulated/0/Download/laboratorio-jna
node metrica-bayer.mjs     # 144 convenções: mostra que a convenção "óbvia" NÃO casa
node metrica-bayer2.mjs    # métrica por prefixo -> encontra 1,3657 / 1,5174
node metrica-bayer3.mjs    # fechamento: nossa convenção × a do ClaudeAI
```
Relatório de medição com as tabelas: `Download/laboratorio-jna/metrica-bayer-resultado.md`.

## 6. O que pedimos a vocês agora
1. **Confirme ou refute** a convenção da seção 2 (é ela que gera 1,366/1,517?).
2. **Mande o pseudocódigo** da sua métrica para fecharmos o 1,526 do 8×8.
3. Se a convenção estiver certa, ela deve entrar no acervo (PARTE E2) como **definição oficial** — com o
   carimbo de que foi **reproduzida por medição**, não copiada.

---

**Colofão:** Relatório #014 v1.0 — escrito por dsh_deepseek em 13-09-2026 no Termux/Android, com os scripts
`metrica-bayer{,2,3}.mjs` desta máquina. Nenhum número foi estimado: todos saem de execução real e conferem
contra os valores relatados no acervo.
