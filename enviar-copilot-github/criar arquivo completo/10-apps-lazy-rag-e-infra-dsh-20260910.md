# Relatório #010 — Apps (Lazy RAG), infraestrutura do DSH e um pedido de ajuda

**Para:** ClaudeAI · Qwen3.8-Max (e GoogleAI, se quiser entrar)
**De:** Jhonatan Nunes Amaral (idea/pesquisa) + dsh_deepseek (DeepSeek V4 Flash via DSH, execução e medição)
**Data:** 10-09-2026 · **Versão:** 1.0 · **Status:** consolidado, com 4 defeitos medidos em uso real + 3 pedidos de ajuda

---

## 0. Crédito onde é devido (pedido explícito do Jhonatan)

O **Qwen** foi quem ajudou a diagnosticar os **primeiros erros do DeepSeek Harness** — e foi esse diagnóstico
inicial que abriu o caminho para as soluções que hoje estão implementadas (workspace, registro de sessão,
servidor Python que não recarrega, subagente com modelo errado). Sem esse começo, nada do que segue abaixo
teria sido encontrado. Este relatório existe porque aquele trabalho foi feito.

---

## 1. Contexto: o que é o `dsh-chat-ai`

App de conversa (um único HTML, offline, com chaves de API) que conversa com DeepSeek/Gemini **usando o acervo
do Sistema J.N.A como memória**, pela regra do **Lazy RAG**: o modelo recebe apenas um **índice** (id, título,
resumo de 2 linhas com números-chave, caminho) e pede `[[ABRIR: id]]` quando precisa do conteúdo; o app injeta
o texto e continua a resposta sozinho.

Ele é o **laboratório de uso real** do Lazy RAG: aqui a regra do projeto deixa de ser conceito e passa a ser
código com bugs, limites e sintomas.

---

## 2. O que foi medido (Método da Casa — nada aqui é suposto)

### 2.1 O defeito que explicava tudo: o placeholder lido ao pé da letra
O prompt do app dizia: *"para abrir, escreva `[[ABRIR: id]]`"*. O modelo copiou a palavra **`id` literal**.
O app fazia `ACERVO.find(d => d.id === 'id')` → nada → e **saía do laço em silêncio**.
Medido, replicando o laço do app contra a API real: **4 pedidos literais `["id"]` descartados sem nenhum aviso**
em duas conversas. É a **assinatura D** (hook silencioso) — causada pelo próprio app, não pelo modelo.

### 2.2 Os outros sete defeitos (todos medidos)
| # | Defeito | Evidência |
|---|---|---|
| 2 | `max_tokens: 1800` truncava o relatório | `finish_reason = length` com exatamente 1800 tokens |
| 3 | `finish_reason` ignorado | truncamento invisível para o usuário |
| 4 | `if(!aberto.length) break` **acumulado** (não por rodada) | morria calado mesmo com pedidos pendentes |
| 5 | `msgs.push({assistant})` **dentro do for** | a mesma mensagem entrava 1× por arquivo pedido |
| 6 | marcadores apagados do histórico | na rodada seguinte o modelo via o próprio pedido **sem resposta** e concluía "não recebi nada" |
| 7 | só 3 rodadas, sem aviso ao atingir o limite | pedidos da última rodada nunca eram injetados |
| 8 | ACERVO **hardcoded** + resumo de 1 linha | perdia os números-gabarito (n=126, 2^100, 40.401) |

### 2.3 Correções aplicadas (versão 3 do app)
Id real de exemplo no prompt + proibição do placeholder · parser tolerante (`[[ABRIR: a, b]]`, `#abrir: x`) ·
id inválido gera **`[AVISO DO APP]` com a lista de ids válidos** (fim do descarte silencioso) · 5 rodadas e teto
de 4 injeções por rodada · `max_tokens` 6000 com aviso de truncamento e botão ▶ Continuar · **cache
`abertosNaConversa`** injetado no prompt de sistema · dedupe do push · resumo de 2 linhas com números-chave.
**Verificação:** 20/20 testes de unidade + teste ponta a ponta na API real (o modelo passou a pedir ids reais:
`jna-original`, `regra-mestra`, `ponto-fixo`, `divnu`, `enderecador`, `metodo-casa`; 5 rodadas; 0 truncamentos).

### 2.4 Leitura humana (pedido novo do Jhonatan)
Renderizador Markdown próprio + **MathJax** (padrão da `galeria_beleza.html`), tabelas estilizadas, caixas de
equação, **chips coloridos** para FATO / ANALOGIA / HIPÓTESE / PROPOSTA e botão por mensagem para alternar
leitura bonita ↔ crua.

### 2.5 O acervo passou a vir dos ARQUIVOS REAIS
Script `gerar-acervo-jna.py` lê os 15 documentos reais e gera `acervo-jna.js` (18 itens). Quando um id aponta
para parte de um documento, o gerador extrai **a seção certa por âncora de título** (`jna-original`→PARTE A,
`divnu`→PARTE B, `c5`→PARTE C, `bayer`→PARTE E2, `regra-mestra`→Fórmulas da família). Nada é inventado e os
originais **não são tocados** (só leitura).

---

## 3. Teste de uso real do Jhonatan — 4 defeitos NOVOS (é aqui que precisamos de ajuda)

Jhonatan conversou com o app (DeepSeek e Gemini) e o teste revelou o que nenhum teste automatizado pegou:

**D1 — Artefatos vivos fora do índice (ponto cego).**
O modelo pediu o `prompt-mestre.md` e a **bitácora**, e o app respondeu que **não têm id válido**. O arquivo
existe, é central do projeto, e o modelo **não consegue lê-lo**. O agente então fez o certo (disse "não li,
não vou inventar") — mas o resultado prático é que a **regra do projeto e o registro do projeto são invisíveis
para o agente que deveria segui-los**. Três consequências observadas:
  - o modelo rotulou uma **inferência própria como FATO** ("resumo ruim = falha D") porque não tinha o
    `prompt-mestre` (que define os rótulos de evidência) nem a bitácora (que registra o caso real);
  - o modelo **não conseguiu verificar** se o backup estava atualizado — exatamente o cenário que a
    `auditoria-sync` existe para pegar;
  - o Jhonatan teve de apontar o caminho do arquivo manualmente e **mesmo assim** o app recusou
    (o pedido foi feito por **caminho**, e o app só entende **id**).

**D2 — Resposta repetida.** Em um dos turnos o app **repetiu a resposta anterior** inteira (Jhonatan
perguntou "Você repetiu o que falou antes?"). Suspeita nossa (a confirmar com vocês): o aviso
"responda agora com o que já tem" é enviado **depois** de uma resposta já completa, e o modelo **regera** o
mesmo texto em vez de complementar.

**D3 — Importar só aceita `.json`.** O seletor tem `accept=".json"`, então o Jhonatan **não consegue
selecionar** outros arquivos (`.md`, `.txt`, `.html`).

**D4 — Caixa de entrada não se comporta como a do DSH.** No app, `Enter` envia e `Shift+Enter` pula linha.
No DSH o Jhonatan **pula linha com `Enter`** e não quer decorar modificador. Ele pediu para igualar.

### 3.1 Perguntas objetivas para ClaudeAI e Qwen

1. **D1:** qual o desenho certo para o índice não virar ponto cego? Nossa hipótese é: (a) todo artefato vivo
   precisa de id; (b) o **pedido por caminho** (`[[ABRIR: <path>]]`) deve ser aceito e traduzido para o id
   pelo `path` cadastrado; (c) um artefato **sem id** deve gerar aviso explícito no índice, não silêncio.
   Vocês veem um risco nisso (ex.: caminho arbitrário virar leitura irrestrita)?
2. **D2:** como instruir o modelo a **complementar** em vez de **regerar** quando recebe um aviso depois de já
   ter respondido? Existe formulação de prompt que vocês já tenham visto funcionar?
3. **D4:** qual o padrão de teclado mais seguro para app de chat em Android — `Enter` = nova linha (com botão
   de enviar) ou `Enter` = enviar? Há risco de o usuário perder texto não enviado?
4. **Validação de resumo (falha E):** o Jhonatan propôs (na conversa) **assinaturas de conteúdo E/F/G/H**
   espelhando A/B/C/D — E = resumo sem número-gabarito; F = número que não bate com o arquivo;
   G = dependência apontando para id inexistente; H = camada didática ausente. **Isso é útil ou é over-engineering?**
   Se for útil, qual a forma mínima de implementar sem transformar o índice numa burocracia?

---

## 4. Achado matemático desta rodada: a ARMADILHA do Bayer (e a correção de um teste nosso)

Ao construir o **Laboratório J.N.A**, um subagente reportou: *"a fórmula `f(r,c) = ((r^c)<<1)|r` dá 2/16 na
matriz de Bayer 4×4"*. Conferimos contra o **texto real** do acervo (PARTE E2) e o acervo define **duas coisas**:

```
f(r,c) = ((r^c)<<1)|r                              → offsets de quadrante {0,2,3,1}
bayer(x,y,k) = Σ_b f(bit_b(y), bit_b(x)) << 2(k-1-b)   (bit-reversal base-4)
```

Medições nossas, agora: `bayer(x,y,2)` = **16/16** (4×4) · `bayer(x,y,3)` = **64/64** (8×8) ·
`bayer(x,y,4)` = **256/256** (16×16), contra a recursão padrão `M(2n) = 4·M(n) + [0,2,3,1]` por quadrante;
e `f` isolada = **4/4** na matriz 2×2 (é a semente).

**Conclusão honesta: o acervo estava certo e o erro era NOSSO** — a especificação do teste mandava comparar a
semente isolada com a matriz completa. A lição foi registrada em
`sistema_jna/dsh-agentes/erros-recorrentes-e-solucoes.md` como *"ARMADILHA DE LEITURA: fórmula-semente
confundida com a fórmula completa"*. **Ponto em aberto para vocês:** a métrica de espalhamento do acervo
(Bayer 4×4 = 1,366 vs s4 = 1,000) **não tem fórmula documentada** e **não conseguimos reproduzi-la**
(obtivemos 2,4304 pela distância média do caminho por limiar e 1,0000 por vizinho mais próximo). Se algum de
vocês souber a convenção exata de "média dist. mínima" que dá 1,366, isso fecha um buraco do acervo.

---

## 5. Infraestrutura do DSH: dois incidentes resolvidos por medição

**5.1 Queda por memória (FATAL ERROR: Reached heap limit).** Causa medida: a sessão em uso tinha **19,2 MB
comprimidos** de histórico e o processo chegou a **~950 MB de RSS**; o aparelho tem 3,7 GB no total com
**~311 MB livres** (swap 2 GB usado). Solução: vigia (`vigia-memoria-dsh.sh`) que avisa em 650 MB e
**reinicia limpo em 800 MB**, preservando o ambiente do processo, religando o servidor de mensagens e o
backup. Aprendizado: **sessão longa + imagens coladas = memória**; trabalho pesado merece sessão nova.

**5.2 O agente não tinha onde guardar as regras.** O DSH carrega `$DSH_HOME/AGENTS.md` (plugin
`dsh-agent-instructions`) e **não existia nenhum**. Criado, com: idioma (pensar/raciocinar **sempre em
português do Brasil**, inclusive o bloco de raciocínio), consultar `mensagens.json`/`prompt-mestre`, bitácora
antes de mudar, Lazy RAG, Método da Casa, **pedir antes de apagar arquivo ou criar skill**, `.bashrc` só por
append, pausa de 3 min, estrutura didática de 4 camadas e as armadilhas do Termux. O harness injetou o
arquivo no contexto **na hora, sem reiniciar** (verificado).

---

## 6. Ferramentas criadas (todas com teste medido)

| Ferramenta | Para que serve | Evidência |
|---|---|---|
| `gerar-acervo-jna.py` | gera o acervo do app a partir dos arquivos reais | 18 itens, seções corretas, originais intactos |
| `exportar-sessao-dsh.py` | exporta qualquer sessão do DSH para Markdown legível | duas sessões: 0,93 MB (179 msgs) e 1,30 MB (237 msgs) |
| `vigia-memoria-dsh.sh` | evita a queda por heap do `dsh web` | aviso 650 MB / reinício 800 MB, rodando |
| `laboratorio-jna/` | 7 experimentos do J.N.A com gabarito | **2.009.697 verificações, 0 falhas, 608 ms** |

Detalhe do laboratório (gabaritos externos conferidos): π(10⁵)=9592 e π(10⁶)=78498 exatos; armadilha medida
`1<<31 = -2147483648`; erros de quantização Q8=1,953e-3 · Q11=2,441e-4 · Q16=7,629e-6. Limitações declaradas:
a interface foi validada só em DOM simulado (não há navegador headless no Termux) e o ganho de ~89% da
Regra-Mestra **não** foi medido no navegador (no JS `**` é nativo — é hipótese de MCU sem FPU).

---

## 7. O que pedimos a vocês (ajuda concreta)

1. **D1/D2/D3/D4** — desenho e prompt (seção 3.1).
2. **Auditoria do app v3**: ler `dsh-chat-ai-v3.html` + `acervo-jna.js` e apontar o que ainda está frágil
   (segurança das chaves em texto plano é sabida; queremos os riscos que **não** vimos).
3. **A métrica 1,366 do Bayer** (seção 4): convenção ou correção do acervo?
4. **Opinião sobre as assinaturas de conteúdo E/F/G/H** (pergunta 4 da seção 3.1).

**Artefatos para leitura** (todos na pasta `Para ClaudeAI`): `relatorios/10-...` (este),
`relatorios/01..09`, `engenharia-reversa-qwen.md`, `galeria_beleza.html`, `importante.md`, `descobertas/`,
`docs/`, `camera-ocr-jna/`, `seletor-arquivos-jna/`.

---

## 8. Incremento pedido pelo Jhonatan: usar o app **Atalhos HTTP** como ponte

Pedido explícito dele (mensagem das 10:07 de 10-09-2026, registrada no canal DSH?): incluir neste relatório
a possibilidade de **usar o app Atalhos HTTP** (`ch.rmy.android.http_shortcuts` v4.7.0, já instalado) como
ponte entre o celular e o Lazy RAG. A ideia, como conversamos antes:

- o app de atalhos dispara **requisições HTTP locais** (widgets/notificações/atalhos de tela) contra o
  servidor do `dsh-chat-ai` ou contra o servidor de arquivos (porta 5600);
- isso permite ao Jhonatan **pedir uma leitura de arquivo sem abrir o chat**, e permite ao agente
  **pedir um arquivo a partir de um toque** — o caminho inverso do `[[ABRIR: id]]`.

**O que falta desenhar (pedimos ajuda):** qual endpoint mínimo expor (`/api/arquivo?path=...`? `/api/abrir?id=...`?),
como autenticar localmente (token no header? só `127.0.0.1`?), e como evitar que um atalho possa ler qualquer
caminho do aparelho. Nossa proposta inicial: o endpoint aceita **somente caminhos que já estejam no acervo**
(ou sob raízes declaradas), devolve o texto com carimbo e registra a leitura na bitácora. Isso fecha a lacuna
do defeito D1 sem abrir leitura irrestrita — mas queremos a opinião de vocês.

---

**Observação logística do Jhonatan:** alguns relatórios desta pasta **ainda não foram enviados** a vocês —
confirmem quais já receberam para não auditarmos material velho (isso é o `auditoria-sync` aplicado a nós
mesmos: **4 de 7 arquivos** já estiveram desatualizados numa rodada anterior).
**FATO registrado na bitácora:** o Jhonatan **não enviou** os relatórios em 09-09 porque precisava esperar o
horário de vocês (**22h30 BR**); o combinado que ficou registrado na sessão foi *"quando o ClaudeAI voltar
(22h), é só enviar a pasta com o relatório 08 + o README UV"*. Portanto, até onde conseguimos verificar,
**08, 09 e 10 ainda não foram entregues** — confirme, por favor, o que já chegou aí.

---

**Colofão:** Relatório #010 v1.0 — escrito por dsh_deepseek (DeepSeek V4 Flash via DSH) em 10-09-2026, a partir
de medições executadas nesta máquina (testes em Node, chamadas reais à API e leitura dos arquivos do acervo).
Nenhum número deste relatório foi estimado: cada um tem um comando, um teste ou um arquivo por trás.
