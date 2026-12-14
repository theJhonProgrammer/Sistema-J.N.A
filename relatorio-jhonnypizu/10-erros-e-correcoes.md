# 10 · Erros e correções — auditoria linha a linha do Sistema J.N.A

**Fonte:** clone somente-leitura em `Sistema-J.N.A/` (estado setembro/2026).
Nada foi executado; nenhum zip foi extraído. Caminhos relativos à raiz do
repo; **`D/` = `enviar-copilot-github/criar arquivo completo/`**.
Cada citação foi conferida abrindo as linhas reais. Erro só entra com
evidência citável; número relatado sem dado bruto é tratado como relatado.

## Tabela resumo

| Seção | Itens | Bloqueia hardware | Engana leitor | Cosmético |
|---|---|---|---|---|
| A · Erro confirmado | 14 | 1 | 11 | 2 |
| B · Contradição interna | 10 | 4 | 4 | 2 |
| C · Afirmação sem prova | 10 | 1 | 7 | 2 |
| **Total** | **34** | **6** | **22** | **6** |

Gravidade: **bloqueia hardware** = seguir o texto quebra, danifica ou
inviabiliza a montagem/firmware; **engana leitor** = número, fórmula ou
promessa errada/sem faixa que induz decisão errada; **cosmético** = rótulo
ou arredondamento que não muda decisão, mas deve sair do texto.

Leitura de conjunto: o repo se corrige muito bem *em algum lugar* (quase
todo item tem uma retratação em outro documento) — o defeito recorrente é
a correção **não propagar** para o documento que o leitor abre primeiro
(README, Mini Dossiê, HTML de aplicações, tabela de nomenclatura).

---

## A · Erro confirmado

### A1. Unificada com sinal trocado — engana leitor
- **Onde:** [D/nomenclatura-jna.md:13], repetido como "válida
  algebricamente" em [D/DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html:119],
  "validada" em [D/03-relatorio-abrangente-20260908.md:24] e "válida
  algebricamente, só perde o shift" em
  [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:43].
- **Escrito:** `b⁻ⁿ = b/b¹⁻ⁿ`, "qualquer base", "0 ULP só em base 2;
  ±1 ULP nas demais".
- **Por que errado:** `b/b¹⁻ⁿ = b^(1−(1−n)) = bⁿ`, não `b⁻ⁿ`. Exemplo
  b=2, n=3: lado esquerdo 1/8; lado direito 2/2⁻² = 8. Erro de fator
  `b²ⁿ` (64× no exemplo), não de ±1 ULP. Quem implementar a fórmula como
  escrita obtém o inverso do desejado.
- **Correção:** `b⁻ⁿ = b/bⁿ⁺¹` (generalização direta da Original
  `2⁻ⁿ = 2/2ⁿ⁺¹`). Aí sim é identidade em qualquer base; o que se perde
  fora da base 2 é virar shift, e o erro em float passa a depender da
  libm — declarar faixa, não "±1 ULP" genérico.
- **Já corrigido no repo?** Não localizado: os três documentos acima
  afirmam a forma errada como válida.

### A2. Universal tautológica — engana leitor
- **Onde:** [D/nomenclatura-jna.md:14];
  [D/03-relatorio-abrangente-20260908.md:25];
  [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:44] ("ferramenta de
  diagnóstico pra testar as outras fórmulas").
- **Escrito:** `bⁿ = b/b⁻ⁿ − (b−1)·bⁿ`, "exata em qualquer base".
- **Por que errado como ferramenta:** o lado direito contém `bⁿ` e
  `b⁻ⁿ`; simplificando, `b/b⁻ⁿ = bⁿ⁺¹` e `bⁿ⁺¹ − (b−1)bⁿ = bⁿ`. É
  identidade circular: para "testar" outra fórmula é preciso já saber
  `bⁿ`, que é o que se queria calcular. Não diagnostica nada.
- **Correção:** rebaixar para "identidade trivial de conferência
  algébrica" ou apagar da família; diagnóstico de verdade é comparar
  contra referência independente (libm com `-O0 -fno-builtin`, como o
  próprio dossiê faz em outro lugar).
- **Já corrigido?** Parcialmente: o Cancelamento Mágico vizinho já é
  rotulado "(identidade trivial)" [D/nomenclatura-jna.md:15]; a Universal
  ainda não recebeu o mesmo rótulo.

### A3. "0 ULP sempre" sem faixa — engana leitor
- **Onde:** [D/Mini_Dossie_JNA_Facil.md:28] ("zero erro de
  arredondamento nesse caminho") e [D/Mini_Dossie_JNA_Facil.md:91]
  ("0 ULP sempre que a base é 2"); sem faixa também em
  [D/DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html:117] ("0 ULP · PROVADO").
- **Por que errado sem faixa:** potência de 2 só é exata dentro da faixa
  representável do formato. Em float32, `2⁻¹²⁶` é o menor normal;
  abaixo disso vêm subnormais (ainda exatos para potência pura até
  `2⁻¹⁴⁹`) e depois zero — ou seja, erro relativo de 100%, não 0 ULP.
  No caminho inteiro/shift, `1<<31` em int32 com sinal é UB/overflow.
  "Sempre" é falso nos dois caminhos.
- **Correção:** declarar formato e faixa, como o próprio repo já faz em
  [D/03-relatorio-abrangente-20260908.md:22] ("0 ULP até n=126"): ex.
  "0 ULP em float32 para −126 ≤ expoente ≤ 127; subnormal exato até
  −149; fora disso, satura para 0/∞ conforme a blindagem".
- **Já corrigido?** Sim, na forma com faixa do relatório 03 acima; falta
  propagar para Mini Dossiê e dossiê HTML.

### A4. Mini Dossiê mistura limite de shift inteiro com limite de float — engana leitor
- **Onde:** [D/Mini_Dossie_JNA_Facil.md:50-55].
- **Escrito:** "em números de 32 bits, o limite fica em torno do expoente
  31"; "sem blindagem, o computador afirmou que 2⁻³¹ era igual a 2,0";
  64 bits: 1023/−1074.
- **Por que errado:** 31 é limite de **shift em inteiro de 32 bits**,
  não de float32 (expoente normal −126..127). O "2⁻³¹ = 2,0" é sintoma
  de uma implementação específica sem blindagem (shift que estoura e
  volta), não uma lei do formato — em float32, `2⁻³¹` é um número
  normal perfeitamente representável. Misturar os dois tetos ensina o
  limite errado para os dois mundos.
- **Correção:** separar: (i) caminho inteiro uint32: shift válido
  0..31; (ii) float32: expoente −126..127 (subnormal até −149);
  (iii) float64: −1022..1023 (subnormal até −1074). O episódio do 2,0
  entra como "bug da versão sem blindagem", não como fronteira física.
- **Já corrigido?** Não localizado no Mini Dossiê; a faixa correta de
  float aparece só indiretamente em
  [D/03-relatorio-abrangente-20260908.md:22].

### A5. "Primo Binário" não testa primalidade — engana leitor
- **Onde:** [D/ANEXO_teoria_numeros_base10.txt:33-38];
  [D/nomenclatura-jna.md:32] ("Primo Binário (usa o s4)");
  [D/DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html:124].
- **Escrito:** `N mod 3 = (Σ blocos de 2 bits) mod 3`, sob o nome
  "Primo Binário".
- **Por que engana:** a fórmula só decide divisibilidade por 3.
  Contraexemplos nos dois sentidos: 25 e 49 passam no teste
  (25 mod 3 = 1, 49 mod 3 = 1) e são compostos; 3 é primo e é
  "reprovado" (3 mod 3 = 0). Como peneira é legítimo (um estágio do
  Funil); como nome, promete o que não entrega.
- **Correção:** renomear para "teste mod 3 por blocos (s4)" e, se o nome
  ficar, acrescentar na mesma linha: "não decide primalidade; é o
  estágio ÷3 do Funil de Primos".
- **Já corrigido?** Em parte: o anexo admite que a lei é antiga
  [D/ANEXO_teoria_numeros_base10.txt:42-43] e o Funil corrigido usa
  6k±1 + peneiras + Miller-Rabin [D/nomenclatura-jna.md:33]; o nome
  continua sem o aviso.

### A6. Escala Universal 342→358 — engana leitor (já desclassificada)
- **Onde:** erro e desclassificação registrados em
  [D/Relatorio_Consolidado_JNA.md:34] e [D/Relatorio_Consolidado_JNA.md:67];
  carimbo em [D/nomenclatura-jna.md:42].
- **Escrito (no material original):** tabela em que a linha do 342 estava
  escrita como se fosse o binário de 358; sobre ela se construiu a
  "Escala Universal [0,6,2,8,4]", um "Protocolo J.N.A-Matrix" e plano de
  licenciamento de IP.
- **Por que errado:** 342 = 256+86 = `101010110₂`; 358 = 256+102 =
  `101100110₂`. Com a fórmula geral do próprio repo,
  `N mod 16 = (4c+10d+u) mod 16` [D/Relatorio_Consolidado_JNA.md:30]:
  342 → (12+40+2) mod 16 = 6; 358 → (12+50+8) mod 16 = 6 — o bloco
  340–349 não tem quebra nenhuma; a "quebra" era transcrição.
- **Correção:** já feita no repo (desclassificar e não usar). Regra
  permanente que fica: tabela feita à mão só vira afirmação depois de
  passar por script — e licenciamento, nunca sobre tabela não conferida.
- **Já corrigido?** Sim, exemplarmente: erro, mecanismo e retratação
  registrados sem apagar o histórico.

### A7. Magnitude/cauda ≠ expoente/mantissa "exatamente" — engana leitor
- **Onde:** [D/Do_Bit_ao_Ponto_Flutuante.md:103-107].
- **Escrito:** "Sua magnitude (2^key) é **exatamente o expoente**";
  "Sua cauda é **exatamente a mantissa** (a parte fracionária guardada)".
- **Por que impreciso:** `key` é o expoente; `magnitude = 2^key` é o
  **valor** da potência, não o expoente. E a cauda é um inteiro; a
  fração guardada é `cauda/magnitude`. Exemplo do próprio texto:
  N=13, magnitude=8, cauda=5; mantissa fracionária = 5/8 = 0,625
  (1,101₂ × 2³) — não "5". A frase seguinte do documento usa a forma
  certa, `magnitude × (1 + cauda/magnitude)`
  [D/Do_Bit_ao_Ponto_Flutuante.md:107-112], o que torna as duas
  frases anteriores apenas mal rotuladas.
- **Correção:** "key é o expoente; magnitude é 2^key; a fração é
  cauda/magnitude; os bits da cauda são os bits da mantissa".
- **Já corrigido?** A conta certa está na mesma página; falta corrigir o
  rótulo das duas frases de tradução.

### A8. Lazy RAG "~91%": a conta dá 90,2% e o escopo some no resumo — engana leitor
- **Onde:** resumo em [D/acervo-jna.json:165] (gêmeo
  [D/acervo-jna.js:121]): "~91% de economia de contexto", sem escopo.
  O método existe, mas só dentro do texto embutido do acervo
  [D/acervo-jna.json:168]:
  índice 3.042 B + 1 skill 1.124 B = 4.166 B contra ~42.613 B
  ("ler tudo"), numa única tarefa ("validar arquivo criado").
- **Por que errado:** 1 − 4.166/42.613 = **90,2%**, não 91% (nem
  arredondando: 90,2 → 90). E é **uma tarefa, um índice, um arquivo
  aberto** — o resumo transforma um caso em taxa geral do método. Se a
  tarefa abrir 5 arquivos de ~10 KB, a economia cai para ~0 ou negativa;
  a taxa depende da fração aberta, que não é declarada.
- **Correção:** "~90% naquele caso (4.166 B vs 42.613 B, 1 arquivo
  aberto de um índice de 3.042 B); economia geral = 1 − (índice +
  abertos)/acervo, a medir por tarefa".
- **Já corrigido?** Não: o resumo do acervo mantém "~91%" sem método nem
  escopo — é a versão que um leitor (ou outra IA) vai citar.

### A9. CRC-8: burst de 8 bits rotulado com a taxa dos erros aleatórios — cosmético
- **Onde:** [D/jna-comm/docs/protocolo.md:24] ("~99,6% burst de 8 bits")
  contra [D/jna-comm/docs/especificacao_v1.0.md:93-95] (bit-flip 100%;
  burst até 8 bits ~100%; aleatórios ~99,6%).
- **Por que errado:** um CRC de grau 8 detecta **100%** dos bursts de
  comprimento ≤ 8 (propriedade do polinômio, não estatística). Os
  ~99,6% (= 255/256) são a taxa para erro aleatório longo. O
  protocolo.md trocou os rótulos e enfraquece a garantia real.
- **Correção:** "burst ≤ 8 bits: 100%; erro aleatório: ~99,6%".
- **Já corrigido?** Sim, na especificação formal (linhas acima); falta
  corrigir o protocolo.md resumido.

### A10. Exemplo "OLA": decomposição do frame com rótulos deslocados — engana leitor
- **Onde:** [D/jna-comm/docs/especificacao_v1.0.md:266-279].
- **Escrito:** frame lógico `00 04 03 BE C8 40 5B`; COBS
  `01 07 04 03 BE C8 40 5B`; decomposição chama `04` de "length MSB (0)"
  e `03` de "length LSB (3)".
- **Por que errado:** o `00` (MSB do length) foi absorvido pelo primeiro
  code COBS `01`; o byte `04` é o **LSB** do length (payload de 4
  bytes: `03` + pack6 de 3 bytes) e o `03` seguinte é **num_chars**,
  não length. Quem implementar seguindo a decomposição lê o tamanho
  errado. (O pack6 `BE C8 40` e o CRC conferem com o restante do
  documento; o erro é só de rótulo.)
- **Correção:** `01` code (zero inicial) · `07` code · `04` length LSB
  (MSB=0 implícito no COBS) · `03` num_chars · `BE C8 40` pack6 ·
  `5B` CRC · `00` delimitador.
- **Já corrigido?** Não localizado.

### A11. `cobsDecode`: rejeita frame exatamente no tamanho máximo — bloqueia hardware (latente)
- **Onde:** [D/jna-comm/v1_1/firmware/escravo_uno.ino:55]
  (`if (oi + copy >= LOGICAL_MAX) return false;`), mesmo código na raiz
  e na v1_0 (arquivos idênticos, ver B4).
- **Por que errado:** `LOGICAL_MAX = 2+255+1 = 258` é o tamanho do buffer
  `g_logical[258]` [D/jna-comm/v1_1/firmware/escravo_uno.ino:14,19];
  preencher exatamente 258 bytes (índices 0..257) é válido, mas o `>=`
  rejeita qualquer frame lógico de 258 bytes — justamente o payload
  máximo de 255 que a especificação promete
  [D/jna-comm/docs/especificacao_v1.0.md:57,134]. Hoje o defeito é
  latente porque o buffer de recepção de 128 bytes (B5) barra o frame
  antes; corrigido o B5, este passa a ser o teto.
- **Correção:** `if (oi + copy > LOGICAL_MAX) return false;` e teste de
  borda com payload de 255 bytes na auditoria.
- **Já corrigido?** Não localizado.

### A12. Exemplos "em C" de DSP/FFT/jogos não computam o que anunciam — engana leitor
- **Onde:** [D/aplicações-das-equações-j-n-a-análise-e-potencial.html:484-485]
  (DSP), [:554-555] (normalização em jogos 3D) e [:620-623]
  (`fft_radix2`).
- **Escrito:** `int result = 1 << E;` como substituto de
  `input * scale1 * scale2 / scale3`; `fft_radix2(int input[])` que
  ignora `input` e retorna `1 << E` (com `exponent1` etc. não
  declarados).
- **Por que errado:** somar expoentes só colapsa a cadeia de **escalas**
  quando o sinal já está em ponto fixo e as escalas são potências de 2;
  o exemplo apaga o sinal (`input`, `x`, `y`, `z` somem) e devolve só a
  escala. Uma FFT não é um shift: são N log N borboletas; o shift entra
  nas escalas de ganho, não substitui a transformada. Como pseudocódigo
  de divulgação, ensina um mecanismo que não existe.
- **Correção:** `result = input << E` (com faixa de E e saturação
  declaradas) para o caso de escala; para FFT, mostrar a borboleta com
  twiddle em ponto fixo ou retirar o exemplo.
- **Já corrigido?** Não localizado; o mesmo HTML admite em outro ponto
  que a J.N.A "não é a técnica principal que habilita" essas áreas
  [:441], mas os exemplos continuam como estão.

### A13. Endereçador Dimensional: watt sem dimensões — engana leitor
- **Onde:** [D/02-resumo-descobertas-novas-20260908.md:13-19];
  [D/03-relatorio-abrangente-20260908.md:35-37];
  [D/nomenclatura-jna.md:47].
- **Escrito:** `2^n·[2^d·2²·2⁻³] = 2^(n+casa)`, casa=d−1, "mesma forma da
  análise dimensional do watt [M·L²·T⁻³] (M=2^d, L²=2², T⁻³=2⁻³)",
  "validado: 40.401 combinações, 0 falhas".
- **Por que engana:** substituir M, L, T por potências de 2 apaga as
  dimensões — sobra soma de expoentes (`n+d+2−3 = n+d−1`), identidade
  algébrica, não análise dimensional (d variável significaria a
  dimensão de massa mudar de expoente, o que não faz sentido físico).
  As 40.401 combinações (= 201²) "validam" uma identidade: nenhum
  resultado poderia falhar. Valor mnemônico, sim; estrutura física ou
  validação empírica, não.
- **Correção:** rotular "mnemônico de soma de expoentes com roupagem
  dimensional; 40.401 casos conferem a álgebra, não um fenômeno".
- **Já corrigido?** Parcialmente: o próprio relatório 02 pergunta se é
  "apenas a regra de produto de potências reescrita"
  [D/02-resumo-descobertas-novas-20260908.md:51-52]; a tabela de
  nomenclatura ainda apresenta como "lei".

### A14. Cancelamento Mágico: `pattern+2 = b` sem definição de pattern — cosmético
- **Onde:** [D/nomenclatura-jna.md:15] e [D/nomenclatura-jna.md:41]
  (pattern = [6,3,0,−5], `15−3n` para b=2).
- **Por que errado como escrito:** com pattern da linha 41, `pattern+2`
  vale 8, 5, 2, −3 — só iguala b=2 num ponto (pattern=0). A identidade
  `(n−b)+(b−n)+pattern+2 = b` só vale se pattern for **definido** como
  b−2, e aí é tautologia vazia.
- **Correção:** ou definir pattern := b−2 explicitamente (e assumir a
  trivialidade), ou apagar a linha da família.
- **Já corrigido?** O rótulo "(identidade trivial)" já está lá; falta a
  definição que torna a igualdade verdadeira.

---

## B · Contradição interna

### B1. Domínio do div3u: |n|≤31 × −3000..3000 sem falhas × "erro de 52 em n=4928" — bloqueia hardware
- **Onde:** [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:63,65,113]
  ("só exato para |n|≤31; erro de 52 já em n=4928; use só onde valores
  nunca passam de 31") contra
  [D/Relatorio_Omni_Triade_Binaria_Atualizado.md:32-37] (autoteste do
  .ino 0..1999; verificação independente −3000..3000, 0 falhas) e o
  código em [D/Relatorio_Omni_Triade_Binaria_Atualizado.md:17-22]
  (shifts até >>14, s4 de 8 blocos).
- **Por que contraditório:** as três afirmações não podem valer para a
  mesma função. Conferindo a conta em n=4928 pela fórmula escrita:
  s = 1232+308+77+19+4+1 = 1641, correção pequena de s4 — resultado na
  casa de 1642 = ⌊4928/3⌋, não um erro de 52. O "erro 52" e o teto 31
  descrevem outra variante (provavelmente só `(n*11)>>5` sem o termo s),
  mas o documento os atribui ao div3u do .ino. O limite real da função
  escrita é a **largura dos shifts** (s4 cobre 16 bits; acima de
  65535 faltam os termos >>16 em diante) — e esse limite não é declarado
  em nenhum dos dois documentos.
- **Correção:** declarar por largura: "div3u como escrito: exato na faixa
  testada −3000..3000; teto estrutural em 16 bits pelos shifts até >>14;
  acima disso, acrescentar termos ou usar a forma fechada com correção".
  Retirar |n|≤31 e o erro de 52, ou atribuí-los à variante certa com o
  código dela ao lado.
- **Já corrigido?** Não: os dois documentos coexistem sem se citar.

### B2. "Sem divisão" usando `%` e `/` — engana leitor
- **Onde:** promessa na interface relatada em
  [D/Relatorio_Omni_Triade_Binaria.md:32-40] (código usa `n%3` e
  `Math.round(.../3)`); forma com `%` também em
  [D/ANEXO_teoria_numeros_base10.txt:94]; "exata para qualquer n, sem
  limite" em [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:62].
- **Por que contraditório:** a congruência `4≡1 (mod 3)` é verdadeira e
  dispensa divisão **em princípio**, mas a implementação apresentada
  (`div3()` JS e `div3bin()` C) ainda chama módulo e divisão na correção
  — em MCU sem FPU, é justamente a operação cara que se prometia evitar.
  E "qualquer n" vale para a matemática com shifts ilimitados, não para
  o código de largura fixa.
- **Correção:** fechar a correção sem `%`/`/` (redução recursiva do s4 ou
  forma fechada) ou trocar o rótulo para "correção ainda usa % e /".
  Declarar a largura em que "qualquer n" foi testado.
- **Já corrigido?** Parcialmente, e bem registrado: o div3u desenrolado
  não usa `%`/`/` [D/Relatorio_Omni_Triade_Binaria_Atualizado.md:25];
  o relatório original já expunha a lacuna
  [D/Relatorio_Omni_Triade_Binaria.md:89]. Falta corrigir os HTMLs e o
  "qualquer n".

### B3. Fiação TX do Uno direto no RX do ESP32, sem divisor — bloqueia hardware
- **Onde:** instrução de montagem sem divisor em
  [D/jna-comm/README.md:45-48] e registro "Direta, sem divisor" em
  [D/jna-comm/docs/bancada-07.md:14] e
  [D/jna-comm/v1_1/docs/bancada-07-v1.1.md:15]; contra o alerta da
  própria especificação: "Obrigatório divisor ou conversor", "Uno a 5V
  pode danificar o ESP32 (máx. 3,6V)"
  [D/jna-comm/docs/especificacao_v1.0.md:148-160].
- **Por que bloqueia:** quem seguir o README com um Uno saudável a 5V
  aplica 5V num pino de 3,6V máx. Só funcionou porque aquela bancada
  tinha anomalia de alimentação (~3,25V no TX)
  [D/jna-comm/docs/especificacao_v1.0.md:160]. O README é o documento de
  montagem — é onde o aviso tinha de estar.
- **Correção:** no README, passo de fiação com divisor 1kΩ+2kΩ
  (5V→~3,3V, como a especificação já calcula) ou conversor de nível;
  nota de que a bancada original rodou sem divisor por anomalia medida,
  não replicar sem medir.
- **Já corrigido?** Sim na especificação e no consolidado
  [D/Relatorio_Consolidado_JNA.md:53] ("não replicar sem medir de
  novo"); **não** no README nem nos relatórios de bancada, que são os
  textos de montagem.

### B4. Duplicação jna-comm: raiz é a v1.0, README declara v1.1 atual — bloqueia hardware
- **Onde:** [D/jna-comm/README.md:5-7] ("Versão Atual: v1.1") contra a
  árvore: `D/jna-comm/firmware/`, `docs/` e `tests/` na raiz são
  **byte-idênticos** aos de `D/jna-comm/v1_0/` (conferido nesta leitura:
  escravo_uno.ino, mestre_esp32.ino, especificacao_v1.0.md, protocolo.md,
  bancada-07.md, auditoria_jna_comm.py — mesmos tamanhos e conteúdo).
- **Por que bloqueia:** quem abre `jna-comm/firmware/` — o caminho óbvio
  — grava o firmware **v1.0** (sem delimitador duplo) achando que é o
  atual. O README até aponta os caminhos `v1_1/firmware/...`
  [D/jna-comm/README.md:43-44], mas manter cópia velha na raiz com nome
  genérico é uma armadilha de versão.
- **Correção:** apagar a cópia da raiz (a v1_0 já está arquivada em
  `v1_0/`, como o changelog registra
  [D/jna-comm/CHANGELOG.md:32-33]) ou deixar na raiz só um aviso
  apontando para `v1_1/`.
- **Já corrigido?** Não; o changelog sabe do arquivamento, a árvore não
  reflete.

### B5. COBS: payload prometido de 255 bytes, buffer de recepção de 128 — bloqueia hardware
- **Onde:** promessa em [D/jna-comm/docs/especificacao_v1.0.md:57]
  (payload 1–255), [:134] (payload máx. 255), [:138] (255 caracteres) e
  firmware [D/jna-comm/v1_1/firmware/escravo_uno.ino:13-16]
  (`MAX_PAYLOAD 255`, `TEXT_MAX 255`, mas `RX_MAX 128`); o limite de 128
  aparece na mesma especificação [:121,135] sem reconciliar com os 255.
- **Por que bloqueia:** frame legítimo acima de 128 bytes codificados é
  descartado com `ERR:OVERFLOW` pelo receptor
  [D/jna-comm/v1_1/firmware/escravo_uno.ino:137-139] — não é corrupção
  de memória (a flag protege), é **truncamento funcional**: o máximo
  real de texto é ~164 caracteres (payload 1+⌈6·164/8⌉=124 B; frame
  lógico 127 B; COBS ~128 B), não 255. Um mestre que confie na
  especificação e envie 200 caracteres nunca recebe resposta válida.
- **Correção:** escolher um teto e declarar nos dois lados: ou
  `RX_MAX ≥ 260` (com a conta de RAM do Uno: buffers atuais já somam
  128+258+260+193+256 ≈ 1,1 KB dos 2 KB), ou rebaixar a especificação
  para payload ≤124 B / texto ≤164 caracteres. Testar o máximo declarado
  na auditoria.
- **Já corrigido?** Não; os dois números coexistem na mesma tabela de
  limites.

### B6. Estado da JCTM contraditório entre README, ESTADO-EVIDENCIAS e CHANGELOG — engana leitor
- **Onde:** "transmissão física ainda está pendente" e próximos passos
  UART-001..005 em [D/jctm/README.md:22,81-85]; "validação de bancada
  controlada concluída", UART-001..005 validados em
  [D/jctm/ESTADO-EVIDENCIAS.md:12-20]; CHANGELOG com UART-005 ainda em
  pendências [D/jctm/CHANGELOG.md:29-33] e, ao mesmo tempo, hardware
  "completa" [:20-27]. Idem [D/jctm/docs/experimentos/jctm-status-geral.md:19-48]
  listando como pendentes testes que o ESTADO dá como validados.
- **Por que engana:** três documentos de estado, três estados. Quem chega
  pelo README conclui que nada foi testado em hardware; quem chega pelo
  ESTADO, que está tudo fechado (inclusive UART-005, que o CHANGELOG
  mantém aberto).
- **Correção:** um único documento de estado (ESTADO-EVIDENCIAS, que é o
  mais completo), README e status-geral apontando para ele com data.
- **Já corrigido?** Não.

### B7. Especificação v1.1: "validado" no topo, "[preencher após execução]" no fim — cosmético
- **Onde:** [D/jna-comm/v1_1/docs/especificacao_v1.1.md:5] contra
  [:79-81].
- **Correção:** preencher com 14/14 e 5/5 (registrados em
  [D/jna-comm/v1_1/docs/bancada-07-v1.1.md:44-45]) ou remover o bloco.
- **Já corrigido?** Os números existem no relatório de bancada; o
  placeholder ficou.

### B8. "89%": economia de tempo × "mais rápida" × faixa que aposenta o número único — engana leitor
- **Onde:** "89% de economia" [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:32];
  "89% mais rápida" [D/aplicações-das-equações-j-n-a-análise-e-potencial.html:271];
  "o antigo ~89% não é mais usado como número único; faixa 83,0–98,2% em
  12 chips" [D/Relatorio_Consolidado_JNA.md:18] — mas o número único
  continua sendo o citado nos documentos de divulgação.
- **Por que contraditório:** economia de 89% do tempo = rodar em 11% do
  tempo ≈ **9,1× mais rápido**; "89% mais rápida" = 1,89× = economia de
  47% do tempo. São afirmações que diferem por quase 5×, usadas como
  sinônimas. E se a faixa de 12 chips aposentou o número único, citar
  89% sem chip, sem baseline (powf? float emulado?) e sem N é voltar ao
  número aposentado.
- **Correção:** uma forma canônica com denominador: "tempo −89% vs
  float emulado em AVR/Pico sem FPU (Wokwi, relatado); faixa entre chips
  83,0–98,2%". Nunca "89% mais rápida".
- **Já corrigido?** A delimitação correta existe
  [D/Dossie_JNA_Leitura_Dupla(QwenAI).html:668-669] ("o que o 89% NÃO
  é") e a faixa no consolidado; falta propagar e matar a forma "mais
  rápida".

### B9. Notch ECG: ganho de 54% × 14% × teoria 12,31%, e ganho chamado de atenuação — engana leitor
- **Onde:** medição de 54% em 60 Hz (106% em 40 Hz) com causa
  diagnosticada (LUT de seno truncada, 102 de 128 pontos) em
  [D/Relatorio_Handoff_JNA_para_Claude.md:72-83]; "atenuação medida de
  14% contra 12,31% da teoria" em
  [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:73]; "ganho 14% em 60 Hz" em
  [D/DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html:815].
- **Por que contraditório:** (i) 12,31%/14% são **ganho residual**
  |H(60 Hz)|; a atenuação correspondente é 87,69%/86% — chamar de
  "atenuação de 14%" inverte o significado (parece filtro fraco, é o
  contrário). (ii) Nenhum documento reconcilia o 54% (medição com LUT
  defeituosa) com o 14% posterior: o leitor não sabe se 14% é remedição
  após corrigir a LUT ou outro número. (iii) O handoff registra ainda
  coeficientes "corrigidos" errados e LUT proposta errada, "ainda não
  reportado" [:85-87] — pendência que os documentos de divulgação não
  mencionam ao recomendar o filtro para "qualquer sensor biomédico"
  [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:74].
- **Correção:** "ganho residual medido 14% em 60 Hz (teoria 12,31%),
  após corrigir a LUT que produzia 54%; atenuação = 86%"; fechar ou
  registrar o destino dos coeficientes/LUT errados antes de recomendar
  uso biomédico.
- **Já corrigido?** O diagnóstico existe no handoff; a reconciliação e o
  rótulo, não.

### B10. "Exaustivo" para 50/14 casos, depois da própria correção do termo — cosmético
- **Onde:** "testados exaustivamente em software (50/50, depois 14/14)"
  [D/Relatorio_Consolidado_JNA.md:51]; "três testes exaustivos" listando
  dois [D/jctm/docs/experimentos/jctm-status-geral.md:5-17]; contra a
  correção exemplar de [D/jctm/docs/experimentos/jctm-004-validacao-combinatoria.md:16-24]
  (16.384 de 268.435.456 combinações = combinatório, não exaustivo).
- **Correção:** reservar "exaustivo" para o domínio inteiro varrido
  (matriz [5|1|4]: 1.024/1.024, esse sim); o resto é "auditoria de N
  casos".
- **Já corrigido?** Sim no JCTM-004; falta aplicar a régua nos demais.

---

## C · Afirmação sem prova

### C1. 89% migrando para energia, ANC, consoles e médico, sem benchmark nesses domínios — engana leitor
- **Onde:** "reduzir o consumo de energia em até 89%"
  [D/aplicações-das-equações-j-n-a-análise-e-potencial.html:491-492];
  "melhorar o desempenho em até 89%" em consoles antigos [:561-562];
  cadeia até equipamentos médicos/bateria [:629-630,638-639].
- **Por que sem prova:** o 89% relatado é **tempo de uma operação**
  (shift vs float emulado) num chip sem FPU. Energia do sistema depende
  da fração do tempo gasto nessa operação (Amdahl), de sleep, rádio,
  sensor; desempenho de console, de GPU e do resto do frame; benefício
  médico, de validação clínica/regulatória. Nenhum benchmark de energia,
  ANC, console ou equipamento médico é apresentado — o número só mudou
  de unidade.
- **Correção:** "se essa operação for X% do tempo/energia do sistema, o
  teto de economia é 0,89·X; X não foi medido nesses domínios".
  Aplicações médicas voltam para a lista de hipóteses (onde o
  consolidado já as mantém recolhidas
  [D/Relatorio_Consolidado_JNA.md:67]).
- **Já corrigido?** Em parte: o HTML admite que a J.N.A não é a técnica
  que habilita essas áreas [:441] e o consolidado recolheu a aplicação
  médica; os "até 89%" continuam no texto de impacto.

### C2. "100% vs 81,3%" do filtro Leitura J.N.A, sem denominador nem métrica — engana leitor
- **Onde:** [D/09-resposta-qwen-e-pedido-de-skills-20260910.md:77-83]
  (global 81,3%, dither s4 89,6%, Leitura J.N.A 100,0%, imagem sintética
  com sombra 200→90) e repetição em [:137].
- **Por que sem prova:** "acerto" de quê — pixels, caracteres, palavras?
  Quantos? Uma imagem sintética única, gerada pelo próprio autor do
  filtro, com o limiar adaptativo desenhado para aquele gradiente: 100%
  aí é quase tautológico. O teste que importaria (9 imagens UV reais,
  notas 6/6/2) está registrado como aberto na linha seguinte [:87].
- **Correção:** declarar métrica, denominador e imagem; rotular
  "1 imagem sintética, prova de conceito" até rodar nas imagens reais.
- **Já corrigido?** O "aberto" está registrado; o 100% continua citado
  sem o asterisco.

### C3. Tempo constante da Ultra, sem prova de timing — engana leitor
- **Onde:** "o valor real dela é ser tempo constante (não vaza
  informação… útil em sistemas críticos de segurança)"
  [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:42]; idem
  [D/03-relatorio-abrangente-20260908.md:23] e
  [D/DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html:118]; "tão segura quanto a
  original" [D/Mini_Dossie_JNA_Facil.md:67].
- **Por que sem prova:** branchless no código-fonte não garante tempo
  constante no binário: compilador pode reintroduzir branch, e shift/
  multiplicação têm latência dependente de operando em alguns núcleos.
  Prova exige assembly inspecionado + medição de timing (Dudect) no alvo.
- **Correção:** "branchless por construção; tempo constante **não
  medido** — não usar como primitiva de segurança até passar no Dudect
  no chip alvo".
- **Já corrigido?** Sim, no dossiê: "Tempo constante (Dudect): sem
  execução da suíte" [D/DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html:825] e
  pendência explícita [:841]. Falta propagar para Equação/Mini Dossiê,
  que afirmam como fato.

### C4. "Pronto para uso em produção" com 5 testes de bancada — bloqueia hardware
- **Onde:** [D/jna-comm/v1_1/docs/bancada-07-v1.1.md:51] ("validado
  completamente em software e hardware, pronto para uso em produção"),
  sobre 5/5 físicos [:22-27] + auditoria 14/14 [:44]; limitações na
  própria especificação: ruído EM intenso, outros MCUs e operação >24h
  não testados [D/jna-comm/v1_1/docs/especificacao_v1.1.md:60-62];
  bancada é "tiro único, sem repetição/CV"
  [D/Relatorio_Consolidado_JNA.md:52].
- **Por que bloqueia:** produção com motor/relé por perto (o mini robô!)
  é exatamente o cenário não testado; somam-se B3 (fiação), B5 (teto de
  128) e ausência de ACK/retry de aplicação. Declarar pronto convida a
  pular a validação que falta.
- **Correção:** "validado no escopo testado (5 casos, 1 bancada, sem
  ruído EM); produção exige N≥5 repetições com CV, teste com motores
  ligados e soak >24h" — que é o critério que o próprio dossiê lista
  como pendência [D/DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html:835].
- **Já corrigido?** A v1.0 tinha a formulação certa ("validado para o
  escopo testado", [D/jna-comm/docs/especificacao_v1.0.md:5,250]); a
  v1.1 regrediu para "produção".

### C5. Pack6 "economia de ~25% de banda", sem overhead nem break-even — engana leitor
- **Onde:** [D/jna-comm/docs/especificacao_v1.0.md:105];
  [D/jna-comm/docs/protocolo.md:29].
- **Por que sem faixa:** 25% é só o payload ideal (6 vs 8 bits/char).
  No fio entram num_chars, length, CRC, COBS e delimitadores: o exemplo
  do próprio documento, "OLA" (3 caracteres), vira frame físico de
  **8 bytes** [D/jna-comm/docs/especificacao_v1.0.md:270] — 167% maior
  que o texto puro, não 25% menor. O break-even fica na casa de ~24
  caracteres; abaixo disso o Pack6 **custa** banda.
- **Correção:** "−25% no payload textual; no fio, só compensa acima de
  ~24 caracteres; mensagens curtas saem maiores que ASCII puro".
- **Já corrigido?** Não localizado nos dois documentos citados.

### C6. Hipótese cognitiva/didática sem teste com pessoas — engana leitor
- **Onde:** estado honesto em [D/Relatorio_Consolidado_JNA.md:57-59]
  ("mecanismo plausível, zero teste com humanos") e
  [D/DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html:822,837] (experimento
  N≈60 proposto, não executado).
- **Por que entra aqui:** qualquer afirmação de que as escalas
  9→1/8→0, Horner radix-4 ou a dupla voz **ensinam melhor** é, hoje,
  hipótese sem um único aluno medido. O risco é o material didático
  apresentar como vantagem o que é aposta.
- **Correção:** manter o rótulo "hipótese a testar (pré/pós/retenção)"
  em todo lugar onde a vantagem for mencionada.
- **Já corrigido?** Sim, nos documentos de estado acima — item mantido
  como trava para não reabrir sem o experimento.

### C7. "755 MB/s" apócrifo — cosmético (já recolhido)
- **Onde:** recolhimento em [D/Relatorio_Consolidado_JNA.md:55] e
  [D/DOSSIÊ CONSOLIDADO — SISTEMA J.N.A.html:1148] ("número apócrifo").
- **Correção:** já feita; não citar. Fica como exemplo do padrão:
  número de throughput sem instrumento, sem tamanho de bloco e sem
  baseline não entra.
- **Já corrigido?** Sim.

### C8. Família divNu "validada até 2^100", sem método nem largura — engana leitor
- **Onde:** [D/03-relatorio-abrangente-20260908.md:29-32];
  [D/nomenclatura-jna.md:45].
- **Por que sem prova:** não há no repo, junto da afirmação, o método
  (big-int? quantos casos por divisor? quais w?), nem a largura de
  implementação. Em firmware de 32 bits, shifts e somas de blocos
  estouram muito antes de 2^100; "validada até 2^100" sem dizer
  "em Python big-int, identidade algébrica" induz a crer que o código
  de MCU cobre essa faixa — o mesmo defeito de domínio do B1, em escala
  maior.
- **Correção:** "identidade verificada em big-int até 2^100 (método e
  contagem por divisor: …); implementação em MCU válida até a largura
  declarada de cada divNu".
- **Já corrigido?** Não localizado.

### C9. Economia de bateria em "três chips" com correntes de um chip só — engana leitor
- **Onde:** [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:76] (7,65%,
  4,75%, 0,75% "em três chips", com a ressalva de que as correntes de
  referência do ATmega foram usadas nos três) e
  [D/Relatorio_Handoff_JNA_v2.md:55] ("dias fora do Uno errados").
- **Por que sem prova:** percentual de energia calculado com corrente de
  outro chip não é medição daquele chip; dois dos três números são
  extrapolação com denominador errado. A ressalva existe, mas a frase
  principal continua apresentando três resultados medidos.
- **Correção:** publicar só o número do Uno como medido; os outros dois
  como "estimativa com corrente emprestada, a remediar com shunt/INA no
  chip alvo". "Dias de bateria" só com capacidade e perfil de uso
  declarados.
- **Já corrigido?** A fronteira está registrada nos dois documentos;
  falta rebaixar a frase principal.

### C10. CLZ/BSR "em um único ciclo de clock" — cosmético
- **Onde:** [D/Do_Bit_ao_Ponto_Flutuante.md:59,129].
- **Por que sem faixa:** latência de CLZ/LZCNT/BSR varia por
  microarquitetura (1 ciclo em muitos núcleos, mais em outros; BSR
  clássico era bem mais lento) e throughput ≠ latência. Sem nomear o
  núcleo, "1 ciclo" é promessa genérica.
- **Correção:** "instrução única; latência típica de 1 ciclo nos núcleos
  X/Y medidos, conferir no alvo".
- **Já corrigido?** Não localizado.

---

## O que fazer com esta lista (ordem sugerida)

1. **Segurança de hardware primeiro:** B3 (divisor no README), B5+A11
   (teto COBS coerente), B4 (apagar cópia v1.0 da raiz), C4 (tirar
   "produção").
2. **Fórmulas que alguém pode copiar:** A1, A2, B1, A10, A12.
3. **Números de divulgação:** B8+C1 (89%), A8 (91%→90,2% com escopo),
   C2, C5, A3+A4 (faixas no Mini Dossiê).
4. **Propagar correções que já existem** em algum documento para o
   documento de entrada correspondente — é o defeito-mãe de B3, B6, B8,
   C3 e A9. Uma linha "estado canônico em X, atualizado em data" em cada
   README resolve a classe inteira.
