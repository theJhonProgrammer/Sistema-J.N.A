# 11 — Sumário de pastas e arquivos do Sistema J.N.A

Mapa de navegação dos **150 arquivos** do repo (fora do `.git`), agrupado por pasta: para cada pasta, o que ela guarda; para cada arquivo, assunto, tipo e marcador de valor.

**Método/cobertura:** títulos reais extraídos por script de leitura (primeiro `#` do Markdown, `<title>` do HTML, docstring/cabeçalho de `.py`/`.ino`, primeiras linhas de `.txt`); código do repo **não foi executado** e o `.zip` **não foi extraído**. Arquivos binários (`.zip`, `.pdf`, `.docx`, `.pyc`) e exhibits/conversas grandes vão pelo nome/título e marcados **(não lido integralmente)** — a marca também vale onde só a estrutura/cabeçalhos foram amostrados. Duplicados detectados por hash SHA-256 byte a byte.

**Tipos:** canônico (referência vigente) · rascunho · auditoria (relatório/log/evidência) · exhibit (HTML demonstrativo/didático) · código (inclui firmware, testes, apps e dados gerados) · conversa (transcrição/export bruto).

**Marcadores:** ★ ler primeiro · útil · histórico (versão antiga, log, conversa bruta) · duplicado. Convenção de duplicado: num par byte-idêntico, a primeira cópia (ordem alfabética de caminho) mantém o marcador de valor e aponta o gêmeo; a cópia redundante recebe **duplicado** e aponta a original. São **9 pares = 18 arquivos envolvidos, 9 cópias redundantes**.

## Contagem por pasta (arquivos diretos)

| Pasta | Arquivos |
|---|---:|
| `(raiz)` | 3 |
| `.github` | 0 |
| `.github/workflows` | 1 |
| `enviar-copilot-github` | 0 |
| `enviar-copilot-github/criar arquivo completo` | 77 |
| `enviar-copilot-github/criar arquivo completo/jctm` | 5 |
| `enviar-copilot-github/criar arquivo completo/jctm/docs` | 0 |
| `enviar-copilot-github/criar arquivo completo/jctm/docs/experimentos` | 24 |
| `enviar-copilot-github/criar arquivo completo/jctm/jctm_experimentos` | 8 |
| `enviar-copilot-github/criar arquivo completo/jctm/jctm_experimentos/__pycache__` | 3 |
| `enviar-copilot-github/criar arquivo completo/jna-comm` | 2 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/docs` | 3 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/firmware` | 2 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/tests` | 1 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/tests/resultados` | 2 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0` | 1 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/docs` | 3 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/firmware` | 2 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/tests` | 1 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1` | 0 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/docs` | 2 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/firmware` | 2 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/tests` | 1 |
| `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/tests/resultados` | 2 |
| `enviar-copilot-github/criar arquivo completo/jna-matrix` | 1 |
| `enviar-copilot-github/historico-luzia` | 0 |
| `enviar-copilot-github/historico-luzia/01` | 4 |

**Soma conferida:** 3 + 0 + 1 + 0 + 77 + 5 + 0 + 24 + 8 + 3 + 2 + 3 + 2 + 1 + 2 + 1 + 3 + 2 + 1 + 0 + 2 + 2 + 1 + 2 + 1 + 0 + 4 = **150** ✓ (pastas sem arquivo direto entram como 0; a soma é de arquivos diretos por pasta, sem dupla contagem).

**Totais por marcador:** ★ ler primeiro = 19 · útil = 70 · histórico = 52 · duplicado = 9 (soma 150).  
**Totais por tipo:** canônico = 23 · rascunho = 4 · auditoria = 48 · exhibit = 30 · código = 30 · conversa = 15 (soma 150).

## Rota curta (os ★)

- `03-relatorio-abrangente-20260908.md` (enviar-copilot-github/criar arquivo completo) — Estado atual do J.N.A + ambiente DeepSeek Harness (resumo executivo)
- `13-erros-recorrentes-e-cronologia-de-documentos-20260911.md` (enviar-copilot-github/criar arquivo completo) — Erros recorrentes do DSH: cronologia, causas medidas, consertos
- `14-metrica-bayer-reconciliada-20260913.md` (enviar-copilot-github/criar arquivo completo) — Métrica Bayer reconciliada: 1,366/1,517 reproduzidos, 0,151 explicado
- `Do_Bit_ao_Ponto_Flutuante.md` (enviar-copilot-github/criar arquivo completo) — Âncora e cauda; espelho da 1ª descoberta
- `Dossie_JNA_Leitura_Dupla(QwenAI).html` (enviar-copilot-github/criar arquivo completo) — Dossiê leitura dupla didática+técnica, «do bit ao corpo» (não lido integralmente)
- `Equacao_JNA_Do_Bit_ao_Firmware_Real.md` (enviar-copilot-github/criar arquivo completo) — A equação J.N.A do bit ao firmware real (mapa da descoberta)
- `galeria_beleza.html` (enviar-copilot-github/criar arquivo completo) — Galeria da Beleza: Exhibit 0 isomorfismo-mestre, Exhibit 1 gaussiana…
- `laboratorio-formulas-jna(QwenAI).html` (enviar-copilot-github/criar arquivo completo) — Laboratório de fórmulas célula por célula (QwenAI)
- `Mini_Dossie_JNA_Facil.md` (enviar-copilot-github/criar arquivo completo) — Guia fácil: partes comprovadas em palavras simples
- `nomenclatura-jna.md` (enviar-copilot-github/criar arquivo completo) — Nomes alternativos da mesma fórmula; tríades div3/div7
- `Relatorio_Consolidado_JNA.md` (enviar-copilot-github/criar arquivo completo) — Tudo o que está verificado; atualização do Ledger Mestre
- `Relatorio_Handoff_JNA_v2.md` (enviar-copilot-github/criar arquivo completo) — Transição p/ conversa nova do Claude (v2, a vigente)
- `trilha-didatica-jna-v2.html` (enviar-copilot-github/criar arquivo completo) — Trilha didática v2.0: manual vivo + dossiê
- `INDICE.md` (enviar-copilot-github/criar arquivo completo/jctm) — Índice da JCTM
- `README.md` (enviar-copilot-github/criar arquivo completo/jctm) — Projeto J.N.A — Matriz JCTM [5\|1\|4]
- `jctm-status-geral.md` (enviar-copilot-github/criar arquivo completo/jctm/docs/experimentos) — Status Geral da Validação da Matriz JCTM [5\|1\|4]
- `README.md` (enviar-copilot-github/criar arquivo completo/jna-comm) — Protocolo J.N.A-Comm
- `especificacao_v1.1.md` (enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/docs) — Especificação Formal: Protocolo J.N.A-Comm v1.1
- `RELATORIO_v1_1.md` (enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/tests/resultados) — Relatório de auditoria v1.1: frame delimitador duplo 3/3…

## `(raiz)` — 3 arquivo(s)

Raiz do repo: só o título do projeto e dois textos de workflow para extrair zips. Não há README de navegação de verdade — a entrada real é a pasta `enviar-copilot-github/`.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `extrair-zip-GoogleAI.txt` | Workflow (texto) p/ extrair zip sobrescrevendo e remover o zip | código | histórico |
| `extrair-zips-aninhados-GoogleAI.txt` | Workflow (texto) p/ extrair zips aninhados em loop — cópia byte-idêntica de `.github/workflows/extrair-zip.yml` | código | duplicado |
| `README.md` | Só o título «# Sistema-J.N.A» (15 bytes); não navega o repo | canônico | histórico |

## `.github` — 0 arquivo(s)

Pasta de configuração do GitHub; sem arquivo direto, só contém `workflows/`.

_(sem arquivo direto — só subpastas)_

## `.github/workflows` — 1 arquivo(s)

Automação do GitHub: workflow que extrai zips (inclusive aninhados) no repositório.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `extrair-zip.yml` | Workflow GitHub: extrai zips aninhados em loop até não restar nenhum — gêmeo byte-idêntico: `extrair-zips-aninhados-GoogleAI.txt` | código | útil |

## `enviar-copilot-github` — 0 arquivo(s)

Pasta-mãe do material enviado ao Copilot/GitHub; sem arquivo direto. Guarda o acervo principal (`criar arquivo completo/`) e o histórico com a Professora (`historico-luzia/`).

_(sem arquivo direto — só subpastas)_

## `enviar-copilot-github/criar arquivo completo` — 77 arquivo(s)

O acervo principal (77 arquivos soltos): relatórios numerados 01–14, dossiês/livros HTML, exhibits interativos, conversas brutas com IAs, apps do dsh-chat-ai e os subprojetos `jctm/`, `jna-comm/` e `jna-matrix/`. É aqui que mora quase tudo — e também a maior mistura de canônico, rascunho e histórico.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `01-relatorio-geral-20260908.md` | Bug do Seletor de Arquivos + pedidos p/ Câmera OCR | auditoria | útil |
| `02-resumo-descobertas-novas-20260908.md` | Descobertas novas validadas; Endereçador Dimensional | auditoria | útil |
| `03-relatorio-abrangente-20260908.md` | Estado atual do J.N.A + ambiente DeepSeek Harness (resumo executivo) | auditoria | ★ ler primeiro |
| `04-relatorio-qwen-claudeai-engenharia-reversa-20260909.md` | Engenharia reversa do Qwen + Galeria da Beleza: acertos e lacunas | auditoria | útil |
| `05-resposta-ao-claudeai-20260909.md` | Resposta ao ClaudeAI; caso SNR lido parcialmente | auditoria | útil |
| `06-novas-equacoes-e-laboratorio-de-audio-20260909.md` | Equações novas (C5b etc.) + proposta do Laboratório de Áudio | auditoria | útil |
| `07-colaboracao-resposta-20260909.md` | Colaboração/troca de skills; reconciliação dos valores | auditoria | útil |
| `08-resposta-googleai-e-experimento-uv-20260909.md` | Experimento microscópio+UV; parecer do GoogleAI avaliado | auditoria | útil |
| `09-resposta-qwen-e-pedido-de-skills-20260910.md` | Auditoria do Qwen confirmada/ampliada; Exhibits 6–9 validados | auditoria | útil |
| `10-apps-lazy-rag-e-infra-dsh-20260910.md` | Apps Lazy RAG, infraestrutura do dsh-chat-ai, pedido de ajuda | auditoria | útil |
| `12-alem-do-qwen-renderizacao-e-memoria-20260910.md` | Renderização e memória além do que o Qwen enxergou | auditoria | útil |
| `13-erros-recorrentes-e-cronologia-de-documentos-20260911.md` | Erros recorrentes do DSH: cronologia, causas medidas, consertos | auditoria | ★ ler primeiro |
| `14-metrica-bayer-reconciliada-20260913.md` | Métrica Bayer reconciliada: 1,366/1,517 reproduzidos, 0,151 explicado | auditoria | ★ ler primeiro |
| `acervo-jna.js` | Acervo gerado (21 itens) p/ o dsh-chat-ai; não editar à mão (não lido integralmente) | código | útil |
| `acervo-jna.json` | Mesmo acervo em JSON: 21 itens c/ título/resumo/path (não lido integralmente) | código | útil |
| `ANEXO_teoria_numeros_base10.txt` | Teoria dos números base 10 + «primo binário» | canônico | útil |
| `aplicações-das-equações-j-n-a-análise-e-potencial.html` | Aplicações das equações: o que o Qwen não enxergou; p/ especialistas | exhibit | útil |
| `bosque_jna_omni_v3.html` | Bosque v3: vetores, frota e drones | exhibit | histórico |
| `bosque_jna_omni_v5.html` | Bosque «v5 corrigido» robôs+drones, div3 sem divisão (h1 diz v4) | exhibit | útil |
| `busca_jna.html` | Bancada de busca com potências de 2 | exhibit | útil |
| `camera_jna_v4.1.html` | Câmera v4.1: congelar p/ comparação controlada | exhibit | útil |
| `carro3d.html` | Joguinho de física MRU/MRUV | exhibit | histórico |
| `Do_Bit_ao_Ataque_Real.md` | Mapa de criptografia/cibersegurança p/ iniciante→especialista | canônico | útil |
| `Do_Bit_ao_Ponto_Flutuante.md` | Âncora e cauda; espelho da 1ª descoberta | canônico | ★ ler primeiro |
| `Do_Pensamento_ao_Mecanismo_Livro1_Didatico(QwenAI).html` | Livro didático 1 (QwenAI), do pensamento ao mecanismo (não lido integralmente) | exhibit | útil |
| `Dossie_ESP32_Robo_Omnidirecional_Completo.pdf` | Dossiê ESP32/robô omnidirecional, pelo nome (não lido integralmente) | exhibit | útil |
| `Dossie_JNA_Leitura_Dupla(QwenAI).html` | Dossiê leitura dupla didática+técnica, «do bit ao corpo» (não lido integralmente) | exhibit | ★ ler primeiro |
| `DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html` | Dossiê consolidado de 24-08-2026: identificação + método da casa (não lido integralmente) | exhibit | histórico |
| `dsh-chat-2026-09-12T21-02-21.json` | Export de conversa dsh-chat-ai: 23 mensagens, RAG ligado (não lido integralmente) | conversa | histórico |
| `dsh-chat-2026-09-13T07-00-09.json` | Export de conversa dsh-chat-ai: 14 mensagens (não lido integralmente) | conversa | histórico |
| `dsh-chat-ai-v3.1.html` | App chat v3.1: Lazy RAG corrigido + leitura bonita — gêmeo byte-idêntico: `enviar-copilot-github/criar arquivo completo/dsh-chat-ai-v3.html` | código | útil |
| `dsh-chat-ai-v3.2(com-renderizador-jhonatan).html` | App chat + renderizador de tags (título diz v4.0) | código | útil |
| `dsh-chat-ai-v3.html` | App chat «v3» cujo título interno já diz v3.1 — cópia byte-idêntica de `enviar-copilot-github/criar arquivo completo/dsh-chat-ai-v3.1.html` | código | duplicado |
| `ecossistema_jna_ultra_corrigido.html` | Ecossistema Ultra corrigido v2 | exhibit | histórico |
| `Equacao_JNA_Do_Bit_ao_Firmware_Real.md` | A equação J.N.A do bit ao firmware real (mapa da descoberta) | canônico | ★ ler primeiro |
| `fractais-modulados-jna.html` | Fractais modulados pela família J.N.A, interativo | exhibit | útil |
| `galeria_beleza.html` | Galeria da Beleza: Exhibit 0 isomorfismo-mestre, Exhibit 1 gaussiana… | exhibit | ★ ler primeiro |
| `KANBAN.md` | Quadro do dsh-chat-ai: concluído v1, pendências | rascunho | útil |
| `laboratorio-formulas-jna(QwenAI).html` | Laboratório de fórmulas célula por célula (QwenAI) | exhibit | ★ ler primeiro |
| `laboratorio-geometrico-jna.html` | Laboratório geométrico: formas, carro e rua | exhibit | útil |
| `livro-hardware-firmware-protocolo(chatGPT).html` | Livro interativo hardware/firmware/protocolo (ChatGPT) | exhibit | útil |
| `Mini_Dossie_JNA_Facil.md` | Guia fácil: partes comprovadas em palavras simples | canônico | ★ ler primeiro |
| `motor_mobile.html` | Motor procedural mobile (Galaxy A12) | exhibit | histórico |
| `mundo_jna.html` | Mundo procedural c/ geometria modulada | exhibit | útil |
| `mustang_jna.html` | Mustang vetorial: tradicional × equações J.N.A, parâmetros ao vivo | exhibit | útil |
| `mustang_jna_runner.html` | Mustang Runner 3D (só título; exhibit pequeno) | exhibit | histórico |
| `nomenclatura-jna.md` | Nomes alternativos da mesma fórmula; tríades div3/div7 | canônico | ★ ler primeiro |
| `Para-ClaudeAI-20260910.md` | Contexto unificado J.N.A/DSH (~1,1 MB, colagem p/ outra IA) (não lido integralmente) | conversa | histórico |
| `pesquisa_jna.txt` | Conversas brutas Qwen/GoogleAI/ChatGPT… (~503 mil caracteres) (não lido integralmente) | conversa | histórico |
| `pesquisa_jna[2].txt` | Conversas brutas Qwen/GoogleAI (~218 mil caracteres) (não lido integralmente) | conversa | histórico |
| `pesquisa_jna[3].txt` | Conversas Professora/Qwen; Bancada 06 caos J.N.A-Comm (não lido integralmente) | conversa | histórico |
| `pesquisa_jna[4].txt` | Conversas Jhonatan/GoogleAI/Qwen; decimais 620–629, LUT dezenas (não lido integralmente) | conversa | histórico |
| `pesquisa_jna[5].txt` | Conversas MonicaAI/Jhonatan; análise do 342 e formato A\|B\|C (não lido integralmente) | conversa | histórico |
| `pesquisa_jna[6].txt` | Conversas Professora; H=2/H=d, docs p/ IA, site/llms.txt (não lido integralmente) | conversa | histórico |
| `pesquisa_jna[7].txt` | Conversas Qwen/Professora; sistema Uno→ESP32 JCTM+J.N.A-Comm (não lido integralmente) | conversa | histórico |
| `praia_jna.html` | Praia do Poente: o dossiê vira paisagem | exhibit | histórico |
| `protocolo_jna.html` | Protocolo frame Q8+mod7+ACK/NAK [AA][end][tam][Q8][chk7][55] | exhibit | útil |
| `README-experimento-uv.md` | Teste de legibilidade microscópio+luz UV (09-09-2026) | auditoria | útil |
| `README-JNA.MD` | Notas soltas de UX do chat (saudação curta, selecionar mensagens) — não é README do projeto | rascunho | histórico |
| `relatorio-11-seletor-e-diretivas-20260910.md` | Relatório 011: Seletor de Arquivos (5600), diretivas #dsh-*, defeitos medidos | auditoria | útil |
| `Relatorio_Consolidado_JNA.md` | Tudo o que está verificado; atualização do Ledger Mestre | canônico | ★ ler primeiro |
| `Relatorio_Definitivo_JNA.docx` | Relatório definitivo em Word, pelo nome (não lido integralmente) | rascunho | histórico |
| `Relatorio_Handoff_JNA_para_Claude.md` | Transição p/ conversa nova do Claude (v1) | canônico | histórico |
| `Relatorio_Handoff_JNA_v2.md` | Transição p/ conversa nova do Claude (v2, a vigente) | canônico | ★ ler primeiro |
| `relatorio_importante_jna.txt` | Auditoria Qwen→Google AI/Gemini: microarquitetura e testes da equação | conversa | útil |
| `Relatorio_JNA_Definitivo(Trilha-Do-Conhecimento).html` | Manual vivo + dossiê, «do bit ao dossiê» (não lido integralmente) | exhibit | histórico |
| `Relatorio_JNA_Definitivo(Trilha-Do-Conhecimento)_v2.html` | Definitivo v2, capítulos CAP·00… | exhibit | útil |
| `Relatorio_Omni_Triade_Binaria.md` | Ecossistema Omni + Tríade Binária verificada | auditoria | útil |
| `Relatorio_Omni_Triade_Binaria_Atualizado.md` | Omni+Tríade atualizados; lacuna «sem divisão» + bancada eletropneumática | auditoria | útil |
| `relatorios-para-dsh_deepseek(Qwen3.8Max).zip` | Zip de relatórios p/ dsh_deepseek, pelo nome; não extraído (não lido integralmente) | rascunho | histórico |
| `resultado_auditoria_jna_termux.txt` | Auditoria J.N.A no Termux (alta resolução) — cópia byte-idêntica de `enviar-copilot-github/criar arquivo completo/jna-matrix/resultado_auditoria_jna_termux.txt` | auditoria | duplicado |
| `simulacao_fluidos_v2.html` | Simulações de fluidos v4: chuva, cachoeira… | exhibit | útil |
| `trilha-didatica-jna(QwenAI).html` | Trilha didática do bit ao corpo (QwenAI) (não lido integralmente) | exhibit | útil |
| `trilha-didatica-jna-v2.html` | Trilha didática v2.0: manual vivo + dossiê | exhibit | ★ ler primeiro |
| `trilha_robotica_jna(original).html` | Trilha robótica Arduino/ESP32 (original) | exhibit | histórico |
| `trilha_robotica_jna.html` | Trilha robótica corrigida: joystick e div3u | exhibit | útil |
| `trilhaDidatica_robotica_arduino_esp32.html` | Trilha robótica Arduino/ESP32 (template JS ${o.t} no título) | exhibit | histórico |

## `enviar-copilot-github/criar arquivo completo/jctm` — 5 arquivo(s)

Subprojeto da matriz de telemetria JCTM [5|1|4]: README, índice, contexto para IA, estado das evidências e changelog. Porta de entrada do subprojeto.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `CHANGELOG.md` | Histórico de Alterações | canônico | útil |
| `CONTEXTO-IA.md` | Contexto persistente da JCTM | canônico | útil |
| `ESTADO-EVIDENCIAS.md` | Estado das Evidências da JCTM | canônico | útil |
| `INDICE.md` | Índice da JCTM | canônico | ★ ler primeiro |
| `README.md` | Projeto J.N.A — Matriz JCTM [5\\|1\\|4] | canônico | ★ ler primeiro |

## `enviar-copilot-github/criar arquivo completo/jctm/docs` — 0 arquivo(s)

Só agrupa `experimentos/`; sem arquivo direto.

_(sem arquivo direto — só subpastas)_

## `enviar-copilot-github/criar arquivo completo/jctm/docs/experimentos` — 24 arquivo(s)

Relatórios e logs dos experimentos JCTM-001…006 e UART-001…005 (validação da matriz, pacote CRC+COBS, corrupção, frames reais). Evidência bruta da bancada.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `jctm-001-validacao-1024-casos.md` | JCTM-001 — Validação da matriz [5\\|1\\|4] | auditoria | útil |
| `jctm-002-validacao-limites.md` | JCTM-002 — Validação de Limites e Rejeição de Valores Inválidos | auditoria | útil |
| `jctm-003-log-pacote-completo.txt` | TESTE DO PACOTE COMPLETO | auditoria | histórico |
| `jctm-003-validacao-pacote-completo.md` | JCTM-003 — Validação do Pacote Completo (JCTM + CRC-8 + COBS) | auditoria | útil |
| `jctm-004-log.txt` | JCTM-004: VALIDAÇÃO COMBINATÓRIA | auditoria | histórico |
| `jctm-004-validacao-combinatoria.md` | JCTM-004 — Validação Combinatória do Pacote Completo | auditoria | útil |
| `jctm-005-cobs-extremos.md` | JCTM-005 — Validação COBS com Casos Extremos | auditoria | útil |
| `jctm-005-log.txt` | JCTM-005: COBS COM CASOS EXTREMOS | auditoria | histórico |
| `jctm-006-corrupcao-sistematica.md` | JCTM-006 — Corrupção Sistemática de Bits | auditoria | útil |
| `jctm-006-log.txt` | JCTM-006: CORRUPÇÃO SISTEMÁTICA | auditoria | histórico |
| `jctm-ambiente-2026-08-28.txt` | AMBIENTE DE EXECUÇÃO | auditoria | histórico |
| `jctm-status-geral.md` | Status Geral da Validação da Matriz JCTM [5\\|1\\|4] | auditoria | ★ ler primeiro |
| `uart-001-bytes-conhecidos.md` | UART-001 — Transmissão de Bytes Conhecidos | auditoria | útil |
| `uart-002-frame-jctm-fixo.md` | UART-002 — Frame JCTM Fixo | auditoria | útil |
| `uart-002-log.txt` | Log serial UART-002: FRAME JCTM VÁLIDO, Sensor ID 5 | auditoria | histórico |
| `uart-003-log-transcricao.txt` | UART-003 — Transcrição do Monitor Serial | auditoria | histórico |
| `uart-003-varios-frames.md` | UART-003 — Vários Frames e Valores de Fronteira | auditoria | útil |
| `uart-004-arduino-corrupto.ino` | Uno transmissor UART-004: frame válido/corrompido alternados | código | útil |
| `uart-004-corrupcao-proposital.md` | UART-004 — Corrupção Proposital e Rejeição por Múltiplas Camadas | auditoria | útil |
| `uart-004-esp32-receptor.ino` | ESP32 receptor UART-004: reporta erros de CRC | código | útil |
| `uart-004-log-transcricao-truncamento.txt` | UART-004 — Transcrição do Monitor Serial (Truncamento) | auditoria | histórico |
| `uart-004-log.txt` | UART-004 — Log do Monitor Serial ESP32 | auditoria | histórico |
| `uart-005-frame-truncado-recuperacao.md` | UART-005 — Frame Truncado e Recuperação de Sincronismo | auditoria | útil |
| `uart-005-log-transcricao.txt` | UART-005 — Transcrição do Monitor Serial ESP32 | auditoria | histórico |

## `enviar-copilot-github/criar arquivo completo/jctm/jctm_experimentos` — 8 arquivo(s)

Código Python dos testes JCTM (1024 casos, inválidos, pacote completo, COBS, corrupção). Lido só pelos cabeçalhos/docstrings, não executado.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `test_jctm_004_pacote_completo.py` | Teste do pacote completo JCTM+CRC+COBS (codificar_jctm) | código | útil |
| `test_jctm_004_pacote_completo_exaustivo.py` | JCTM-004 exaustivo: 16.384 combinações (docstring) | código | útil |
| `test_jctm_005_cobs_extremos.py` | Teste COBS casos extremos (cobs_encode) | código | útil |
| `test_jctm_006_corrupcao_sistematica.py` | Teste de corrupção sistemática de bits JCTM | código | útil |
| `test_jctm_1024.py` | Teste das 1024 combinações da matriz [5\|1\|4] | código | útil |
| `test_jctm_invalidos.py` | Teste de rejeição de valores inválidos JCTM | código | útil |
| `test_jctm_max_bits.py` | Teste do maior pacote JCTM / melhor combinação | código | útil |
| `test_pacote_completo.py` | Teste do pacote completo JCTM+CRC-8+COBS sem hardware (docstring) | código | útil |

## `enviar-copilot-github/criar arquivo completo/jctm/jctm_experimentos/__pycache__` — 3 arquivo(s)

Bytecode Python compilado (.pyc) dos testes — artefato gerado, sem valor de leitura.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `test_jctm_004_pacote_completo.cpython-312.pyc` | Bytecode de test_jctm_004_pacote_completo (não lido integralmente) | código | histórico |
| `test_jctm_005_cobs_extremos.cpython-312.pyc` | Bytecode de test_jctm_005_cobs_extremos (não lido integralmente) | código | histórico |
| `test_jctm_006_corrupcao_sistematica.cpython-312.pyc` | Bytecode de test_jctm_006_corrupcao_sistematica (não lido integralmente) | código | histórico |

## `enviar-copilot-github/criar arquivo completo/jna-comm` — 2 arquivo(s)

Subprojeto do protocolo J.N.A-Comm (ESP32↔Uno): README da versão atual v1.1 e changelog; versões arquivadas em `v1_0/` e `v1_1/`.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `CHANGELOG.md` | Changelog - Protocolo J.N.A-Comm | canônico | útil |
| `README.md` | Protocolo J.N.A-Comm | canônico | ★ ler primeiro |

## `enviar-copilot-github/criar arquivo completo/jna-comm/docs` — 3 arquivo(s)

Especificação e protocolo da v1.0 + log da Bancada 07 (cópias byte-idênticas das de `v1_0/docs/`).

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `bancada-07.md` | Bancada 07: Validação do Enlace Físico — gêmeo byte-idêntico: `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/docs/bancada-07.md` | auditoria | útil |
| `especificacao_v1.0.md` | Especificação Formal: Protocolo J.N.A-Comm v1.0 — gêmeo byte-idêntico: `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/docs/especificacao_v1.0.md` | canônico | histórico |
| `protocolo.md` | Especificação Técnica: J.N.A-Comm — gêmeo byte-idêntico: `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/docs/protocolo.md` | canônico | histórico |

## `enviar-copilot-github/criar arquivo completo/jna-comm/firmware` — 2 arquivo(s)

Firmware v1.0 da Bancada 07: mestre ESP32 e escravo Uno (cópias byte-idênticas das de `v1_0/firmware/`).

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `escravo_uno.ino` | Bancada 07 escravo Uno v1.0: COBS+CRC-8/Maxim+pack6, 115200 baud — gêmeo byte-idêntico: `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/firmware/escravo_uno.ino` | código | histórico |
| `mestre_esp32.ino` | Bancada 07 mestre ESP32 v1.0: Serial2, sync 0x00 — gêmeo byte-idêntico: `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/firmware/mestre_esp32.ino` | código | histórico |

## `enviar-copilot-github/criar arquivo completo/jna-comm/tests` — 1 arquivo(s)

Script Python de auditoria do protocolo v1.0 (cópia byte-idêntica da de `v1_0/tests/`).

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `auditoria_jna_comm.py` | Auditoria automatizada J.N.A-Comm v1.0, casos de borda (docstring) — gêmeo byte-idêntico: `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/tests/auditoria_jna_comm.py` | código | histórico |

## `enviar-copilot-github/criar arquivo completo/jna-comm/tests/resultados` — 2 arquivo(s)

Saídas gravadas da auditoria v1.0 (24-08-2026): o log bruto que sustenta os PASS relatados.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `auditoria_20260824.txt` | AUDITORIA AUTOMATIZADA - PROTOCOLO J.N.A-Comm | auditoria | histórico |
| `auditoria_20260824_155008.txt` | 1. PACK6/UNPACK6 COMO INVERSOS | auditoria | histórico |

## `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0` — 1 arquivo(s)

Versão 1.0 arquivada do J.N.A-Comm; changelog próprio e cópias de docs/firmware/teste.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `CHANGELOG.md` | Changelog v1.0 (arquivado) | canônico | histórico |

## `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/docs` — 3 arquivo(s)

Docs arquivados da v1.0 — byte-idênticos aos de `jna-comm/docs/`.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `bancada-07.md` | Bancada 07: Validação do Enlace Físico — cópia byte-idêntica de `enviar-copilot-github/criar arquivo completo/jna-comm/docs/bancada-07.md` | auditoria | duplicado |
| `especificacao_v1.0.md` | Especificação Formal: Protocolo J.N.A-Comm v1.0 — cópia byte-idêntica de `enviar-copilot-github/criar arquivo completo/jna-comm/docs/especificacao_v1.0.md` | canônico | duplicado |
| `protocolo.md` | Especificação Técnica: J.N.A-Comm — cópia byte-idêntica de `enviar-copilot-github/criar arquivo completo/jna-comm/docs/protocolo.md` | canônico | duplicado |

## `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/firmware` — 2 arquivo(s)

Firmware arquivado da v1.0 — byte-idêntico ao de `jna-comm/firmware/`.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `escravo_uno.ino` | Bancada 07 escravo Uno v1.0: COBS+CRC-8/Maxim+pack6, 115200 baud — cópia byte-idêntica de `enviar-copilot-github/criar arquivo completo/jna-comm/firmware/escravo_uno.ino` | código | duplicado |
| `mestre_esp32.ino` | Bancada 07 mestre ESP32 v1.0: Serial2, sync 0x00 — cópia byte-idêntica de `enviar-copilot-github/criar arquivo completo/jna-comm/firmware/mestre_esp32.ino` | código | duplicado |

## `enviar-copilot-github/criar arquivo completo/jna-comm/v1_0/tests` — 1 arquivo(s)

Auditoria arquivada da v1.0 — byte-idêntica à de `jna-comm/tests/`.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `auditoria_jna_comm.py` | Auditoria automatizada J.N.A-Comm v1.0, casos de borda (docstring) — cópia byte-idêntica de `enviar-copilot-github/criar arquivo completo/jna-comm/tests/auditoria_jna_comm.py` | código | duplicado |

## `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1` — 0 arquivo(s)

Versão 1.1 (delimitador duplo) do J.N.A-Comm; sem arquivo direto, só `docs/`, `firmware/` e `tests/`. É a versão atual segundo o README.

_(sem arquivo direto — só subpastas)_

## `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/docs` — 2 arquivo(s)

Especificação formal v1.1 (mudanças v1.0→v1.1) e validação física da Bancada 07 v1.1.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `bancada-07-v1.1.md` | Bancada 07 - Validação Física v1.1 | auditoria | útil |
| `especificacao_v1.1.md` | Especificação Formal: Protocolo J.N.A-Comm v1.1 | canônico | ★ ler primeiro |

## `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/firmware` — 2 arquivo(s)

Firmware v1.1: mestre ESP32 com delimitador duplo; escravo Uno declarado idêntico ao v1.0 no cabeçalho (mas o arquivo difere em bytes).

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `escravo_uno.ino` | Bancada 07 escravo Uno v1.1 (cabeçalho: idêntico ao v1.0) | código | útil |
| `mestre_esp32.ino` | Bancada 07 mestre ESP32 v1.1: delimitador duplo 0x00 antes do COBS | código | útil |

## `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/tests` — 1 arquivo(s)

Script Python de auditoria da v1.1 (delimitador duplo).

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `auditoria_v1_1.py` | Auditoria automatizada J.N.A-Comm v1.1 delimitador duplo (docstring) | código | útil |

## `enviar-copilot-github/criar arquivo completo/jna-comm/v1_1/tests/resultados` — 2 arquivo(s)

Saída e relatório da auditoria v1.1 (24-08-2026).

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `auditoria_v1_1_20260824_195127.txt` | 1. FRAME v1.1 COM DELIMITADOR DUPLO | auditoria | histórico |
| `RELATORIO_v1_1.md` | Relatório de auditoria v1.1: frame delimitador duplo 3/3… | auditoria | ★ ler primeiro |

## `enviar-copilot-github/criar arquivo completo/jna-matrix` — 1 arquivo(s)

Um único arquivo: resultado da auditoria J.N.A no Termux — gêmeo byte-idêntico do arquivo homônimo solto na pasta principal.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `resultado_auditoria_jna_termux.txt` | Auditoria J.N.A no Termux (alta resolução) — gêmeo byte-idêntico: `enviar-copilot-github/criar arquivo completo/resultado_auditoria_jna_termux.txt` | auditoria | útil |

## `enviar-copilot-github/historico-luzia` — 0 arquivo(s)

Histórico das conversas com a Professora (Luzia); sem arquivo direto, só a subpasta `01/`.

_(sem arquivo direto — só subpastas)_

## `enviar-copilot-github/historico-luzia/01` — 4 arquivo(s)

A mesma conversa com a Professora em 4 formatos (HTML de leitura, HTML original, Markdown e PDF de ~12,9 MB). Fonte primária histórica, enorme.

| Arquivo | Assunto | Tipo | Valor |
|---|---|---|---|
| `conversas-professora-sistema-jna-leitura.html` | Conversas com a Professora — Sistema J.N.A (não lido integralmente) | conversa | histórico |
| `conversas-professora-sistema-jna.html` | HTML original «Luzia» das conversas com a Professora (não lido integralmente) | conversa | histórico |
| `conversas-professora-sistema-jna.md` | Conversas com a Professora — Sistema J.N.A e outros assuntos (não lido integralmente) | conversa | histórico |
| `conversas-professora-sistema-jna.pdf` | Conversas com a Professora em PDF (~12,9 MB), pelo nome (não lido integralmente) | conversa | histórico |

---

Fecho: 150 arquivos em 27 pastas (contando a raiz e as pastas sem arquivo direto), 19 ★, 9 cópias redundantes em 9 pares byte-idênticos. Caminho completo de cada arquivo = pasta da seção + nome da linha.
