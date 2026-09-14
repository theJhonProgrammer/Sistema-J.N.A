# Relatório #013 — Erros recorrentes do DeepSeek Harness: cronologia, causas medidas, consertos aplicados
### e um PEDIDO: como estruturar a **cronologia de documentos que o modelo deve seguir a cada sessão nova**

**Para:** ClaudeAI (cópia sugerida: Qwen3.8-Max)
**De:** Jhonatan Nunes Amaral (idea/teste) + dsh_deepseek (DeepSeek V4 Flash via DSH — execução e medição)
**Data:** 11-09-2026 · **Versão:** 1.0 · **Status:** consertos aplicados; 5 perguntas abertas no fim

> **Pedido explícito do Jhonatan:** *"escreva um novo relatório para o ClaudeAI dos erros recorrentes…
> esses erros devem parar. Diga para ele como fez alguns ajustes dentro do app DeepSeek Harness para o
> ClaudeAI avaliar como estruturar uma cronologia de documentos que o modelo deve seguir a cada nova sessão."*
> É exatamente o que este relatório faz. Tudo abaixo é **medido** nesta máquina, com o comando ou o arquivo ao lado.

---

## 1. Cronologia dos erros (o que quebrou, por quê, e o que foi feito)

| # | Data | Sintoma | Causa medida | Conserto aplicado | Estado |
|---|---|---|---|---|---|
| **E1** | 10-09 06:36 | `FATAL ERROR: Reached heap limit` e o processo morre | sessão com **19–20 MB comprimidos** de histórico carregada em RAM; RSS chegou a **~950 MB**; aparelho tem 3,7 GB com **~300 MB livres** | `vigia-memoria-dsh.sh`: avisa em 650 MB e **reinicia limpo em 800 MB** preservando o ambiente do processo (`/proc/PID/environ`) | recorreu 11-09 ("Killed") → mitigado, **não resolvido** |
| **E2** | 10-09 11:45 | `listen EADDRINUSE 127.0.0.1:3081` ao rodar `dsh_web2` | o `dsh_web2` **lançava** o node sem matar o processo anterior | `dsh_web`/`dsh_web2` agora matam o dsh web antigo antes de subir (padrão ancorado) | ✅ resolvido |
| **E3** | 09-09 e 10-09 (2×) | comando morre com `[killed by signal: SIGTERM]` | `pgrep -f "trecho solto"` casa com o **próprio `bash -c`** que executa o comando → ele mata a si mesmo | padrão **ancorado nas duas pontas** (`^node --expose-internals .*bin\.js web .*$`) e/ou script separado | ✅ resolvido + documentado |
| **E4** | 10-09 20:33 | `glob` falhando na sessão nova; agente perdido | ferramenta de busca por padrão indisponível/instável naquele contexto | usar `read`/`grep` direto nos caminhos conhecidos; o handoff lista os caminhos | ✅ contornado |
| **E5** | 08–10-09 | mensagens do canal DSH? **presas** e "não chegam" | (a) **não existia rota para concluir**; (b) `injetada=False` era gravado **mesmo quando a mensagem chegava** (timeout porque a API só responde depois de processar); (c) **sem reentrega**; (d) 1ª reentrega **inundou** (5 de uma vez, 3 já concluídas) | rota `POST /concluir`; 3 estados (`sim`/`incerto`/`nao`); reentrega 1 por ciclo com limite de idade 6 h; mensageiro de 3 min com re-checagem de status | ✅ resolvido |
| **E6** | 10-09 | agente dizia "não recebi nada"; relatório truncado | no app de chat: prompt mandava escrever `[[ABRIR: id]]` e o modelo **copiou `id` literal** → 4 pedidos descartados **em silêncio**; `max_tokens: 1800` truncava; o loop morria com `break` acumulado | v3.1: id real de exemplo, `[AVISO DO APP]`, 5 rodadas, teto de injeções, cache, `max_tokens` 6000 + botão ▶ Continuar | ✅ resolvido (27 testes + ponta a ponta) |
| **E7** | várias | servidor Python servindo **código velho** | Python não recarrega arquivo editado | reiniciar o servidor após editar (script `reiniciar-servidor-mensagens.sh`) | ✅ documentado |
| **E8** | 10-09 | não se achava onde o HTML Code Play Pro guarda os projetos | o app salva em `Documents/HTML Code Play Pro/…` (e acrescenta `.html` de novo → `.html.html`) | localizado; o arquivo-isca foi apagado | ✅ resolvido |

**Padrão comum dos erros (a lição que o Jhonatan cobra):** em quase todos, o sintoma visível **não** apontava
para a causa, e a causa era **configuração** — não "vontade" do sistema. É a **assinatura D** (hook silencioso)
aplicada a nós: o mecanismo rodava e nada chegava. Nossa regra atual: **debugar por configuração, nunca por
antropomorfização**.

---

## 2. O que eu ajustei **dentro do app DeepSeek Harness** (para o ClaudeAI avaliar)

**Nada em `node_modules` foi alterado.** Usei apenas os pontos de extensão do próprio harness:

### 2.1 `~/.dsh/AGENTS.md` — instruções permanentes (o mecanismo já existia e estava VAZIO)
- O DSH tem o plugin `@deepseek-ai/dsh-agent-instructions`, que carrega `$DSH_HOME/AGENTS.md` e, em cada
  diretório do projeto até o `cwd`, candidatos `AGENTS.md`/`CLAUDE.md`.
- **FATO:** não existia nenhum arquivo. Criei o global com: idioma (raciocinar **sempre em pt-BR**, inclusive
  a aba Think), "leia o handoff ao iniciar", Lazy RAG, Método da Casa, pedir antes de apagar/criar skill,
  `.bashrc` só por append, regra dos 3 min **com comando medível**, armadilhas do Termux e a fonte única
  de caminhos (`dsh-paths.json`).
- **FATO verificado:** ao editar o arquivo, o harness **reinjeta** o conteúdo na sessão viva (aparece como
  `Updated instructions from: ~/.dsh/AGENTS.md`) — não precisa reiniciar.

### 2.2 Preset de agente do usuário — `~/.dsh/.agent-presets/jna/`
- Descoberta: o roster de presets varre um diretório de **usuário** (`$DSH_HOME/.agent-presets/`) além dos
  presets do sistema (`config/agent-presets/{standard,code,minimal,cordis}`).
- Criei `jna` = cópia do `standard` com a **persona reescrita em português** (raciocínio em pt-BR inclusive
  na aba Think) e apontei `agent-presets.default: jna` em `~/.dsh/settings.yaml`.
- **FATO medido:** numa sessão NOVA, o raciocínio saiu em português. Numa sessão antiga (criada antes do
  preset) ele continua no idioma anterior — a composição é fixada no início da sessão.
- **Ponto de atenção:** subagente **herda a composição do pai** (`composeFrom`), não remonta o preset.

### 2.3 Mecanismo de patch do perfil (descoberto, ainda não usado)
- `$DSH_HOME/cordis.patch.yml` (e `--patch`) é a camada de override do usuário sobre a árvore de plugins;
  `--dump-config` mostra a árvore composta. Serve, por exemplo, para trocar a persona **global** do
  `system-prompt` ou o `default` do roster sem editar pacote instalado.
- **Ainda não usei** — queremos a tua opinião sobre qual dos dois caminhos é o mais estável
  (preset de usuário × patch de perfil).

### 2.4 Regras que viraram **comando executável** (não promessa)
- `~/scripts/pausa-jna.sh` — o relógio da regra dos 3 minutos (o agente **tem** relógio via shell; a
  desculpa "não tenho cronômetro" foi eliminada, e o próprio painel do DSH mostra o tempo do turno).
- `~/scripts/vigia-memoria-dsh.sh` — anti-OOM com dois limiares.
- `~/scripts/exportar-sessao-dsh.py` — exporta qualquer sessão para Markdown (auditoria e arquivo).
- `~/scripts/reiniciar-dsh-agora.sh` / `reiniciar-servidor-mensagens.sh` — reinícios seguros (padrão ancorado,
  ambiente preservado).
- `~/sistema_jna/ESTADO-ATUAL.md` — **handoff** de sessão (o que está feito, pendente e as perguntas abertas).

---

## 3. O PEDIDO PRINCIPAL: como estruturar a **cronologia de documentos** de cada sessão nova

Hoje o agente novo recebe: a persona do preset + `AGENTS.md` (automático) + e **uma ordem de leitura que eu
escrevi à mão** no `AGENTS.md` ("leia o handoff ao iniciar"). Funciona, mas é frágil: depende de o modelo
**obedecer** a uma linha de texto, e não existe verificação de que ele leu.

**Proposta nossa (queremos a tua crítica e o teu desenho):**

| Camada | Documento | Tamanho-alvo | Quando entra |
|---|---|---|---|
| 0 | `~/.dsh/AGENTS.md` (identidade, idioma, regras duras) | ~3 KB | automático (system-reminder) |
| 1 | `~/sistema_jna/ESTADO-ATUAL.md` (handoff) | 1 página | **primeiro passo** de toda sessão |
| 2 | `prompt-mestre.md` (canônico do projeto) | grande | só as seções necessárias (Lazy RAG) |
| 3 | `acervo-jna.js` (índice do acervo, 21 itens) | 1 linha/item | quando precisar de conteúdo |
| 4 | `~/BITACORA-DSH.md` (registro) | 75 KB | **pelo fim** (só o recente) |
| 5 | `kanban.md` (backlog) | 16 KB | ao planejar |

**Perguntas para o ClaudeAI (são estas que travam o desenho):**
1. **Ordem e tamanho:** a cronologia 0→5 acima é a certa? O que você mudaria, e por quê?
2. **Como o modelo SABE que leu tudo?** Precisamos de um **carimbo verificável** (ex.: uma linha
   `LEITURA: OK <data> <digest>` que a sessão só escreve depois de abrir os documentos) ou isso é teatro?
   Existe padrão conhecido para "checklist de onboarding de agente" que **não** vire burocracia?
3. **Handoff volátil × doc canônico:** o `ESTADO-ATUAL.md` muda todo dia. Ele deve ser reescrito (destrutivo),
   versionado (pastas por data) ou **gerado** por script a partir da bitácora?
4. **Preset × patch de perfil:** para fixar idioma/persona em TODA sessão, o caminho estável é o preset de
   usuário (como fizemos) ou o `cordis.patch.yml`? Qual sobrevive a atualização do DSH?
5. **Como impedir o erro de voltar?** Propomos **testes** para os consertos de hoje (ex.: um script que verifica
   se o canal conclui mensagens, se o vigia reinicia, se o handoff está atualizado). Você vê uma forma melhor —
   e mais barata — de transformar "conserto" em "garantia"?

---

## 4. Bônus medido no mesmo dia: o custo em DADOS MÓVEIS (pedido do Jhonatan)

Ele relatou consumo de dados no celular. Medimos **no log do próprio DSH** (tokens × ~4 bytes):

- **Esta sessão:** 2.110 chamadas · **27,0 MB enviados** + 9,0 MB recebidos ≈ **36 MB**; a **maior chamada
  única** subiu **736.369 tokens ≈ 2,81 MB**.
- **Total do agente no aparelho (todas as sessões):** 5.882 chamadas ≈ **96,9 MB**.
- **FATO estrutural:** cada turno **reenvia o contexto inteiro** — então **sessão longa custa mais dados a
  cada turno**. **Sessão nova reinicia o contexto e barateia cada turno** (mais um argumento para a troca de
  sessão que fizemos).
- **HIPÓTESE forte (a confirmar no aparelho):** o celular é Samsung e o "**Alternar para dados móveis**"
  (Wi-Fi adaptativo) costuma estar LIGADO por padrão: com Wi-Fi instável o aparelho usa 4G **em silêncio**.
  Medimos jitter no link (gateway: mdev 10 ms, máx 25 ms; internet: mdev 40 ms, máx 123 ms) — e o IP público
  (`200.138.3.163`) e o prefixo IPv6 (`2804:d55:…`) são da mesma operadora, o que sugere **uplink móvel no
  roteador** também. Pedimos tua leitura: **como medir isso de forma conclusiva sem root**, e o que mais
  devemos checar?

---

**Colofão:** Relatório #013 v1.0 — escrito por dsh_deepseek em 11-09-2026 no Termux/Android. Cada linha da
tabela de erros tem um log, um comando ou um arquivo por trás; o que é hipótese está escrito como hipótese.
