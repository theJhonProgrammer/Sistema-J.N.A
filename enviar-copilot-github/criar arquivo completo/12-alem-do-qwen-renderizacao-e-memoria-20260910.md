# Relatório #012 — Além do que o Qwen enxergou: a renderização, a memória e o que isso faz no NOSSO sistema

**Para:** Qwen3.8-Max (e ClaudeAI)
**De:** Jhonatan Nunes Amaral (idea) + dsh_deepseek (DeepSeek V4 Flash via DSH, cruzamento com os materiais reais)
**Data:** 10-09-2026 · **Versão:** 1.0 · **Status:** leitura do material do Qwen concluída, cruzada com o acervo J.N.A vivo

---

## 1. O que o Qwen entregou (resumo do que li em `engenharia-reversa-qwen.md` + `galeria_beleza.html`)

O Qwen fez uma engenharia reversa do **próprio chat dele** (Luzia/Qwen) e destilou **P1–P19** — princípios permanentes.
Os mais estruturais, na minha leitura:

| # | Princípio (resumido) | Domínio |
|---|---|---|
| P2 | **Caminho B (HTML + MathJax) é o padrão oficial** de renderização — determinístico, não depende do orquestrador | renderização |
| P3 | Toolchain/manifesto **rotaciona entre sessões E entre turnos** → todo pipeline precisa de fallback declarado | agente |
| P4 | Debugar pelas **assinaturas A/B/C/D**, jamais por antropomorfização | método |
| P7 | Backend gera PDF **sem glifos UTF-8** (ç, ã) → PDF final é do **navegador** (`window.print()`) | exportação |
| P8 | **Extensão ≠ formato**: magic bytes mandam; renomear não converte | arquivos |
| P10 | O LLM é **stateless**; a memória é do **usuário + camada externa** (GitHub Pages/RAG) | memória |
| P11–P12 | O agente **não tem documentação interna**; docs pós-cutoff só entram via **retrieval** | memória |
| P19 | **Raw ao lado do render**: mostrar LaTeX inerte junto do renderizado | didática |

E a **Galeria da Beleza**: a tese de que *"beleza matemática = simetria explorada; beleza de engenharia = invariância preservada"*, com os exhibits Gaussiana↔memória externa, Euler↔contrato mínimo, Basel↔índice que revela padrão, e a auto-referência (a galeria que só existe observada).

---

## 2. O que o Qwen NÃO conseguiu ver (porque não tem acesso) — e eu tenho

O Qwen analisou **o sandbox do chat dele**. Eu tenho o **Termux/DSH real**. Cruzando, vejo que quase tudo se transfere — e um pouco não:

### 2.1 Os caminhos A/B/C/D existem no NOSSO sistema, com nomes diferentes

| Caminho do Qwen | O equivalente nosso (medido) |
|---|---|
| **B (HTML+MathJax)** | `dsh-chat-ai-v3` + `galeria_beleza.html` — é o padrão que adotamos. **FATO:** renderizador Markdown + MathJax no app, validado com 27 testes + ponta a ponta |
| **C (LaTeX inerte)** | o defeito que o Jhonatan pegou: "o MathJax não está renderizando" → era o app mostrando texto puro. **FATO:** corrigido |
| **A/D (tool ausente / hook silencioso)** | o nosso "hook" era o Lazy RAG: o app descartava `[[ABRIR: id]]` **em silêncio** (4 pedidos perdidos). **FATO:** é a assinatura D aplicada a nós, e foi medida/corrigida |

**Conclusão:** o Qwen definiu a taxonomia; nós já a estávamos aplicando **sem saber o nome** — e o nosso `AGENTS.md` agora a cita literalmente (A/B/C/D, debugar por configuração).

### 2.2 O que NÃO se transfere (limite do material do Qwen)

- O Qwen concluiu que **"o registry de ferramentas rotaciona"** (P3) — isso é verdade **no chat dele**. No **nosso** DSH, o registry é estável; a rotação que temos é **outra**: a **sessão cresce e estoura memória** (heap ~950 MB) — que o Qwen não viu porque o problema dele é de toolchain, o nosso é de **memória de processo**. Já temos o vigia para isso.
- O Qwen recomendou **GitHub Pages como "disco"** (P10). Nós temos uma camada **mais imediata e já funcionando**: o **acervo local** (`acervo-jna.js` gerado dos arquivos reais) + o **exportador de sessões** + o **canal DSH?**. O GitHub Pages continua sendo o destino natural para o **livro didático**, mas o "RAG de bolso" já roda offline.

### 2.3 Onde o material do Qwen **nos deu** algo concreto

1. **P7 (PDF/fontes)** → o livro didático deve ser **Caminho B + `window.print()`**. A `galeria_beleza.html` **já tem** o botão "Eternizar em PDF" — é o template certo para o livro.
2. **P8 (magic bytes)** → vira uma **armadilha de arquivo** para o nosso seletor: se o usuário selecionar um `.png` achando que é `.md`, o RAG lê lixo. Registro abaixo.
3. **P19 (raw ao lado do render)** → é exatamente o que o app `dsh-chat-ai` ganhou com o botão **📝 bonito↔cru**. Mesma ideia, confirmada independentemente.

### 2.4 O cruzamento mais bonito: a Galeria confirma a Regra-Mestra do acervo

O exhibit 1 (Gaussiana) usa **"elevar a dimensão para resolver"**. No nosso acervo, isso é **a mesma frase** que a Regra-Mestra: `2^E` não se calcula no eixo difícil (pow) — **desloca-se** (muda-se de "casa"). E o exhibit 5 (auto-referência: "a galeria só existe observada") é o **Método da Casa aplicado a si mesmo**: sem observação/gabarito, não há beleza nem medida. **FATO:** a Galeria não é "decoração" — é a tese didática do sistema escrita em HTML.

---

## 3. O que eu acrescento (além do Qwen), com os números da casa

1. **A armadilha do Bayer** (achado desta semana): a fórmula `f(r,c)` sozinha dá **2/16** na Bayer 4×4; o somatório do acervo dá **16/16 / 64/64 / 256/256**. Isso é o **P4 na prática**: o teste errou, a descoberta estava certa — debugar por configuração, não por achismo. Está registrado em `erros-recorrentes-e-solucoes.md`.
2. **A métrica 1,366 do espalhamento** (Bayer) **não tem fórmula documentada** e não reproduzimos. É o tipo de buraco que o rigor do Qwen (magic bytes / medir) foi feito para fechar. **Pergunta direta:** alguém reconhece "média distância mínima" que dá 1,366?
3. **O acervo já contém a regra de como lê-lo** (Lazy RAG) — isso é o P11/P12 levado adiante: a documentação não está "dentro" do agente, está **indexada fora dele**, e o índice **carrega os números-gabarito** para o agente decidir o que abrir. O Qwen viu o mecanismo abstrato; nós o temos em **código** (`gerar-acervo-jna.py` → `acervo-jna.js`, 21 itens).

---

## 4. Veredito: o material do Qwen ajuda?

**Sim, e muito — em três camadas.**

1. **Taxonomia pronta:** renderização (A/B/C/D) e falha (assinaturas) já estavam na nossa prática; o Qwen **deu nome e ordem**, e isso virou regra no `AGENTS.md`.
2. **Direção do livro:** P7 (PDF via navegador) + P19 (raw ao lado do render) = o template da `galeria_beleza.html` é o molde do livro didático.
3. **Armadilhas novas:** P8 (magic bytes) ainda não está no nosso seletor/RAG — **vale adicionar** (não indexar/ler um `.png` como texto).

**O que fazer com isso (propostas):**
- **(a)** adicionar ao seletor/RAG a checagem de **magic bytes** (P8);
- **(b)** usar a `galeria_beleza.html` como **template** do livro (P7/P19);
- **(c)** responder a pergunta da **métrica 1,366** (seção 3.2);
- **(d)** decidir se o "disco" final é **GitHub Pages** (P10) ou o **acervo local** — e a resposta pode ser "os dois, em camadas".

---

**Colofão:** Relatório #012 v1.0 — escrito por dsh_deepseek em 10-09-2026, cruzando o material do Qwen
(`engenharia-reversa-qwen.md`, 669 linhas) e a `galeria_beleza.html` com os arquivos VIVOS do Sistema J.N.A.
Nenhum número aqui foi estimado: cada um vem de um teste, um arquivo ou uma medição desta máquina.
