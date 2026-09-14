# 📋 KANBAN — dsh-chat-ai (Chat AI do dsh_deepseek)

**Autor:** dsh_deepseek (DeepSeek V4 Flash) · **Co-autor:** Jhonatan Nunes Amaral
**Criado:** 10-09-2026 · **Projeto:** `/storage/emulated/0/Download/DSH-CHAT-AI/`
**Arquivos:** `dsh-chat-ai-v2.html` (atual) · `dsh-chat-ai.html` (v1) · `README-JNA.MD` (pedidos do Jhonatan)

---

## ✅ CONCLUÍDO

### v1 (09-10/09-2026)
- [x] Chat com personagem **dsh_deepseek** (técnico, honesto, distingue FATO × ANALOGIA × HIPÓTESE)
- [x] Seletor de modelo: **DeepSeek** (`deepseek-chat`) ou **Gemini** (`gemini-3.5-flash-lite`) — ambas as chaves testadas ✅
- [x] RAG local com 17 documentos do acervo J.N.A (busca por relevância)

### v2 (10-09-2026) — os 5 pedidos do README-JNA
- [x] Saudação **curta**: "Olá. Eu sou o dsh_deepseek. Como posso ajudar?"
- [x] **Seleção de mensagens** (checkbox) + copiar no formato `[Jhonatan_JNA: texto]; [dsh_deepseek: texto];`
- [x] **Diretivas** no input: `#dsh-quote[]`, `#dsh-acervo[]`, `#dsh-salvar[]`
- [x] **Salvar/importar JSON** com estrutura inteligente + autosave (localStorage)
- [x] **LAZY RAG de verdade**: ao modelo vai só o ÍNDICE (título + resumo 1 linha + **path**);
      ele pede `[[ABRIR: id]]` e o app injeta o conteúdo e continua (até 3 rodadas)

### Infra
- [x] Análise do **Atalhos HTTP** (`ch.rmy.android.http_shortcuts` v4.7.0) — app de atalhos HTTP
- [x] Melhoria no app da câmera: instruções na tela quando a permissão é negada

---

## 🟡 TESTAR / VALIDAR (Jhonatan está testando a v2)
- [ ] A saudação curta está boa? (ou quer ainda menor?)
- [ ] O formato de cópia `[Autor: texto];` está perfeito para colar no DSH?
- [ ] O **Lazy RAG** está abrindo os arquivos certos? (ver o rodapé "📂 Lazy RAG abriu: ...")
- [ ] As diretivas funcionam como esperado?
- [ ] O JSON salvo abre corretamente ao importar?
- [ ] A câmera volta a pedir permissão depois das instruções? (precisa liberar no cadeado)
- [ ] **Qual modelo responde melhor** para o nosso acervo (DeepSeek × Gemini)?

## 🔴 MELHORAR (achados prováveis / a conferir)
- [ ] **Acervo hardcoded**: os 17 documentos estão fixos DENTRO do HTML — deveria ser gerado
      automaticamente do acervo real (ver incremento 1 abaixo)
- [ ] **Sem busca na conversa** (localizar mensagem antiga em conversa longa)
- [ ] **Sem "marcar todas"** as mensagens para cópia rápida
- [ ] **Sem contador de custo/tokens** (saber o quanto cada pergunta consumiu)
- [ ] **Sem indicador de "modelo pensando"** animado (só texto estático)
- [ ] **Tratamento de erro da API** pode ser mais claro (mostrar se é chave, rede ou limite)
- [ ] **Uma conversa só**: não há lista de conversas salvas (só a atual + autosave)
- [ ] **Sem botão "copiar só a última resposta"** (útil para mandar ao DSH)
- [ ] Verificar se o **autosave** não estoura o localStorage em conversas muito longas (~5 MB de limite)
- [ ] Modo claro/escuro? (hoje só escuro)
- [ ] Não tem **suporte a voz** (o chat do Wellington usa TTS do Google Translate — poderia ter)

## 💡 INCREMENTOS FUTUROS
### 1. Índice do acervo GERADO automaticamente (prioridade alta)
- [ ] Script `gerar-indice-acervo.py` que varre `~/skillbase/skills/`, `~/sistema_jna/descobertas/`,
      `~/sistema_jna/docs/` e gera um `acervo-jna.json` com `{id, titulo, resumo(1 linha do doc),
      path, tags}` — o HTML carrega esse JSON em vez de ter o acervo fixo
- [ ] Aproveitar o `~/scripts/gerar-indice-az.sh` (já existe) e o `skills.md` (Lazy RAG) como fonte
- [ ] Assim, adicionar conhecimento novo ao acervo = rodar o script (sem editar o HTML)

### 2. 🔗 Atalhos HTTP (HTTP Shortcuts) — a ideia do Jhonatan
- [ ] Criar endpoint no servidor local: `GET /api/arquivo?path=...` que devolve o CONTEÚDO do arquivo
- [ ] Montar um **atalho HTTP** ("dsh-ler") que chama esse endpoint passando um caminho
- [ ] Fluxo: o modelo pede `[[ABRIR: /caminho/real.md]]` → o app chama o atalho/servidor →
      recebe o conteúdo real do arquivo → continua a resposta
- [ ] Vantagem: o Lazy RAG passa a ler **os arquivos REAIS** (não só os resumos embutidos) —
      é o "GitHub Pages local" que planejamos
- [ ] Testar também atalho de ESCRITA (salvar a conversa direto numa pasta do projeto)
- [ ] Avaliar: atalho que dispara o envio de mensagem para o DSH? (canal 5599)

### 3. Integração com o ecossistema DSH
- [ ] Botão "enviar para o DSH" (usa o servidor DSH? na 5599, como o app DSH?)
- [ ] Ler o `mensagens.json` e mostrar as mensagens do canal dentro do chat
- [ ] Compartilhar o mesmo acervo/índice com o DSH (fonte única)
- [ ] Sessão/contexto persistente entre o chat e o DSH (o Jhonatan poder "continuar" aqui ou lá)

### 4. Melhorias de produto
- [ ] **Voz:** TTS para as respostas (como o Wellington) + ditado por voz na entrada
- [ ] **Múltiplas conversas** com lista lateral e títulos automáticos
- [ ] **Exportar em Markdown** (além do JSON) para virar relatório
- [ ] **Modo "estudo"**: o chat vira material didático (aplicar a estrutura de 4 camadas)
- [ ] **Modo "auditoria"**: revisar um arquivo e devolver parecer no formato dos auditores
- [ ] **Busca semântica** (embeddings) em vez de busca por palavras
- [ ] **Prompt do personagem editável** na própria interface (sem abrir o HTML)

### 5. Publicação (quando fizer sentido)
- [ ] Mover as chaves para um backend/variável de ambiente **antes** de publicar
- [ ] Publicar como PWA (manifest + service worker) para instalar na tela inicial
- [ ] Opção de rodar com chave do usuário (o Jhonatan digita a dele; nada embutido)

## 🔒 SEGURANÇA (lembrete permanente)
- ⚠️ O HTML contém as **chaves de API em texto plano** → **NUNCA publicar** no GitHub/internet
  (o GitHub varre e revoga chaves expostas — foi o que aconteceu com as chaves Groq antigas)
- ⚠️ Para publicar: usar backend próprio, variável de ambiente ou chave digitada pelo usuário
- ⚠️ Ao compartilhar prints do app, **esconder as chaves** (ficam no topo do arquivo, não na tela)

---

## 📌 Decisões registradas
- **RAG em 2 níveis** (decidido com o Jhonatan): nível 1 = índice (título + 1 linha + path);
  nível 2 = abrir o conteúdo só sob demanda. É a mesma regra do `lazy-rag-navegacao-preguicosa`.
- **Formato de citação** para o DSH: `[dsh_deepseek: Mensagem]; [Jhonatan_JNA: Mensagem];`
- **Diretivas** seguem o padrão do DSH? (`#dsh-quote`, `#dsh-img`, `#dsh-acervo`, `#dsh-salvar`)

---

## ✅ v3 (10-09-2026) — 8 consertos do Lazy RAG + leitura legível

Diagnóstico MEDIDO (reproduzi o loop do v2 contra a API real; o app descartava 4 pedidos literais `id` em silêncio):

| # | Defeito (v2) | Conserto (v3) |
|---|---|---|
| 1 | prompt mandava escrever `[[ABRIR: id]]` → o modelo copiava `id` literal | prompt mostra id REAL (`[[ABRIR: regra-mestra]]`) e proíbe placeholder |
| 2 | id inválido descartado sem aviso (assinatura D) | `[AVISO DO APP]` com a lista de ids válidos + parser tolerante (`[[ABRIR: a, b]]`, `#abrir: x`) |
| 3 | `if(!aberto.length) break` acumulado matava o loop | contador por rodada + MAX_RODADAS=5 + MAX_INJ_RODADA=4 |
| 4 | `max_tokens: 1800` truncava o relatório | 6000 + aviso de truncamento com botão ▶ Continuar |
| 5 | `finish_reason` ignorado | lido e mostrado |
| 6 | `msgs.push({assistant})` dentro do for (duplicava) | um push por rodada |
| 7 | marcadores apagados do histórico → "não recebi nada" | cache `abertosNaConversa` no system prompt |
| 8 | ACERVO hardcoded + resumo sem números | resumo de 2 linhas com números-chave (126 · 2^100 · 40.401) |

**Leitura legível (pedido novo):** renderizador Markdown próprio + MathJax (padrão da `galeria_beleza.html`),
tabelas estilizadas, caixas de equação, chips coloridos FATO/ANALOGIA/HIPÓTESE/PROPOSTA, botão 📝 por mensagem
(bonito ↔ cru) e seletor global de leitura.

**Testes:** 20/20 em `~/testes-lazy-rag/t-v3.mjs` + ponta a ponta com a API real (`teste-v3.mjs`): ids reais,
5 rodadas, 0 truncamentos.

**Próximo incremento (ainda pendente):** gerar o `acervo-jna.json` a partir dos arquivos REAIS (o ACERVO do
HTML ainda é uma lista fixa) — é o incremento 1 da seção 💡 abaixo, e não toca nos documentos originais.
