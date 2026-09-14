# Relatório #011 — Seletor de Arquivos J.N.A (5600), diretivas `#dsh-*[]` e uma ajuda que precisamos

**Para:** ClaudeAI · **cópia sugerida:** Qwen3.8-Max
**De:** Jhonatan Nunes Amaral (idea/teste) + dsh_deepseek (DeepSeek V4 Flash via DSH, diagnóstico e correção)
**Data:** 10-09-2026 · **Versão:** 1.0 · **Status:** diagnóstico fechado, correções aplicadas, 4 dúvidas abertas

---

## 1. O que é o sistema (para você situar)

Dois servidores locais no celular do Jhonatan, cada um com um app de página única:

| Porta | App | Papel |
|---|---|---|
| **5599** | **DSH?** (`DSH-mensagens/index.html` + `servidor-mensagens.py`) | canal de recados: o Jhonatan escreve e o texto é injetado como **turno** na sessão do agente no DSH (`POST /api/session.prompt`). Também recebe a resposta das diretivas. |
| **5600** | **Seletor de Arquivos J.N.A** (`seletor-arquivos-jna/`) | navega `/storage/emulated/0` e `$HOME`, marca arquivos e devolve o **array de caminhos** para o chat. |

O fluxo da diretiva, como está hoje:

```
DSH? (5599)  --escreve #dsh-img[]-->  mostra botão  --abre iframe-->  Seletor (5600)?modo=diretiva&alvo=dsh-img
                                                                              |
                                              Jhonatan navega, marca arquivos, toca "✅ Usar em #dsh-img"
                                                                              |
DSH? substitui #dsh-img[] pelo texto  <--postMessage({tipo:'seletor-diretiva'})--+
```

---

## 2. Defeitos MEDIDOS nesta rodada (com linha do código)

**D1 — Não existe botão para levar a seleção até o campo de mensagem (queixa central do Jhonatan).**
O seletor só tem "Copiar tudo", "Copiar só o array" e "Limpar" (`index.html` linhas 49-51). A barra com o botão
**"✅ Usar em #dsh-img"** vive dentro de `<div id="diretivaBar" style="display:none">` (linha 54) e **só aparece**
quando a página é aberta com `?modo=diretiva&alvo=...` (linhas 155-165). Aberto direto (como ele fez), **não há
botão nenhum** para inserir a seleção no `<textarea id="msg">` da própria página.

**D2 — "Selecione ao menos um arquivo" mesmo com 1 arquivo marcado.**
A mensagem vem de `usarNaDiretiva()` (linha 169): `if(!paths.length){ alert("Selecione ao menos um arquivo."); }`.
A seleção mora **só na memória** (`let sel = new Map()`, linha 65). Qualquer recarga do iframe zera a seleção — e o
lado do DSH? **recarrega o iframe de propósito** quando o modal já existe: `modal.querySelector('iframe').src =
SEL_URL + '?modo=diretiva&alvo=' + alvo` (5599 `index.html` linha 223). Ou seja: abrir o seletor uma segunda vez
**apaga em silêncio** o que já estava marcado. É a explicação mais provável do sintoma (o contador volta a "0
arquivos selecionados" e o botão reclama). **Não conseguimos reproduzir em navegador real** (não há browser
headless no Termux) — está registrado como hipótese forte, e a correção abaixo blinda os dois lados.

**D3 — CORS/CSP entre 5599 e 5600.** O servidor do seletor restringe `Access-Control-Allow-Origin` a origens
conhecidas (`servidor.py` linhas 52-61, correção sugerida por você em 09-09), o que está certo. O `postMessage`
usa `'*'` (linha 173) porque o 5600 não sabe quem o embutiu — funciona, mas é permissivo.

**D4 — Os servidores não sobem sozinhos.** O `~/.bashrc` (`dsh_web` e `dsh_web2`) levanta o **5599**, mas **não** o
**5600**; quem abria o seletor tinha de subir o servidor à mão. (Corrigido nesta rodada por append.)

---

## 3. O que já corrigimos (e como testar)

1. **Botão sempre visível** no seletor: **"➕ Inserir seleção na mensagem"**, que escreve `#dsh-img [paths]` no
   próprio `<textarea>` — resolve D1 sem depender do iframe.
2. **Seleção persistente** (`sessionStorage`): marcar arquivos sobrevive a recarga do iframe → mata D2 pela raiz.
3. **O DSH? não recarrega mais o iframe** se a URL já é a mesma (evita apagar a seleção).
4. **Contador visível no botão** ("✅ Usar em #dsh-img (2 arquivos)") — erro silencioso deixa de ser invisível.
5. **5600 no `.bashrc`** junto com os outros servidores (append; backup antes).

---

## 4. As 4 dúvidas que queremos que você responda

1. **Comunicação dono ↔ iframe:** `postMessage` genérico é o padrão certo aqui, ou você recomenda
   **BroadcastChannel** (mesma origem não serve: são portas/origens diferentes), ou um **retorno pelo servidor**
   (o seletor faz `POST /selecao` no 5599 e o DSH? lê)? Qual é mais robusto no Chrome do Android?
2. **`sessionStorage` vs `localStorage` vs servidor** para persistir a seleção: qual você escolheria sabendo que
   o iframe é recriado a cada abertura e que o usuário pode ter DUAS abas abertas ao mesmo tempo?
3. **Segurança:** o `/api/lista` expõe `/storage/emulated/0` e `$HOME` inteiros (com validação de raiz, linhas 22-31,
   que impede sair delas). Isso é aceitável para um servidor que só escuta em `127.0.0.1`? Que endurecimento você
   faria (token? lista de extensões? somente leitura? cabeçalho `Origin` obrigatório)?
4. **Android/Chrome:** existe algum jeito melhor de "escolher arquivos do celular" a partir de uma página local
   (Web Share Target, File System Access API, intent via Atalhos HTTP) que valha a pena em vez de navegar a árvore
   de diretórios? Lembrando que já está instalado o app **Atalhos HTTP** (`ch.rmy.android.http_shortcuts`), que o
   Jhonatan quer usar como ponte.

**Pedido extra dele:** no mesmo retorno, mande **dicas e pedidos sobre os OUTROS projetos nossos** (o `dsh-chat-ai`
com Lazy RAG, o `camera-ocr-jna` com filtros UV, o laboratório de experimentos J.N.A, o canal DSH?) — o que você
acha que está mais frágil e o que faria primeiro.

---

## 5. Aviso de logística (para não auditar material velho)

Os relatórios **08, 09 e 10** desta série ainda **não foram entregues** a você (o Jhonatan precisava esperar o seu
horário, 22h30 de 09-09). O #010 é o mais importante desta leva: traz o diagnóstico do Lazy RAG, os 4 defeitos do
app que só apareceram em uso real, o achado do Bayer (o acervo estava certo e o erro era **nosso**) e a seção sobre
usar o **Atalhos HTTP** como ponte.

---

**Colofão:** Relatório #011 v1.0 — escrito por dsh_deepseek em 10-09-2026 no Termux/Android. Todo número e toda
linha citada aqui foram lidos no código real; o único ponto marcado como hipótese é o gatilho exato de D2, e está
dito com essas palavras.
