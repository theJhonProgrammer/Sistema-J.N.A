# 12 · Plano de correção dos 6 itens que bloqueiam hardware

Rodada 2026-12-14 21:53. Aprofunda o relatório 10: cada item
"bloqueia hardware" vira correção concreta + critério de aceite
verificável, na ordem em que deve ser atacado. Estatuto: fato do repo
[arquivo:linha] · conta nossa, refeita aqui · hipótese marcada.
Nada foi executado; nenhum firmware foi gravado ou alterado.

## Por que esta ordem

Os 6 itens não são independentes. Dois deles se escondem um atrás do
outro (B5 mascara A11), um é risco elétrico imediato (B3), um é
armadilha de versão (B4), um é domínio de fórmula não declarado (B1)
e um é rótulo que convida a pular validação (C4). Corrigir fora de
ordem cria a falsa sensação de fechamento: por exemplo, subir o
buffer de recepção (B5) sem corrigir o `>=` (A11) troca um teto por
outro, e o teste de payload máximo continua falhando — só que mais
tarde e com sintoma diferente.

## 1. B3 — Divisor de tensão no README (risco elétrico, primeiro)

- **Fato:** o passo de montagem manda ligar "Uno pino 1 (TX) → ESP32
  GPIO16 (RX2)" sem divisor [D/jna-comm/README.md:45-48], enquanto a
  especificação diz "Obrigatório divisor ou conversor", máximo 3,6V,
  e registra que a ligação direta só funcionou por anomalia de
  alimentação (~3,25V no TX) [D/jna-comm/docs/especificacao_v1.0.md:148-160].
- **Conta nossa:** divisor 1kΩ+2kΩ entrega 5V × 2/(1+2) = 3,33V,
  abaixo do máximo de 3,6V citado na especificação — confere com o
  "~3,3V" que ela já calcula.
- **Correção:** inserir o divisor (ou conversor de nível) no passo 3
  do README, com a nota da anomalia. O README é o documento de
  montagem; aviso que só existe na especificação não protege quem
  monta seguindo o README.
- **Critério de aceite:** README e especificação dizem a mesma fiação;
  antes de ligar, medir o TX do Uno com multímetro e registrar o
  valor. Sem medição registrada, não ligar direto — nunca.
- **Para o mini robô:** esta é a regra permanente de bancada: saída de
  5V nunca entra direto em pino de 3,3V.

## 2. B4 — Apagar a cópia v1.0 da raiz do jna-comm

- **Fato:** o README declara "Versão Atual: v1.1 (Estável)"
  [D/jna-comm/README.md:5], mas `firmware/`, `docs/` e `tests/` na
  raiz são byte-idênticos aos de `v1_0/` (conferido na leitura do
  relatório 10, item B4).
- **Correção:** remover a cópia da raiz ou deixar nela só um aviso
  apontando para `v1_1/`. A v1.0 já está arquivada em `v1_0/`.
- **Critério de aceite:** existe um único caminho óbvio para o
  firmware atual; quem abrir `jna-comm/firmware/` ou encontra a
  versão atual ou um aviso — nunca a antiga em silêncio.
- **Por que antes de B5/A11:** corrigir buffer e borda no arquivo
  errado (a cópia v1.0) é trabalho perdido e ainda deixa o defeito
  no arquivo que vai para a placa.

## 3. B5 + A11 — Teto COBS coerente (corrigir juntos, testar juntos)

- **Fato:** o firmware define `MAX_PAYLOAD 255`,
  `LOGICAL_MAX (2 + MAX_PAYLOAD + 1)` = 258 e `RX_MAX 128` nas linhas
  vizinhas [D/jna-comm/v1_1/firmware/escravo_uno.ino:13-15]; a
  recepção para de guardar bytes em `RX_MAX`
  [D/jna-comm/v1_1/firmware/escravo_uno.ino:138]. E o decodificador
  rejeita `oi + copy >= LOGICAL_MAX`
  [D/jna-comm/v1_1/firmware/escravo_uno.ino:55], ou seja, rejeita
  justamente o frame lógico de 258 bytes que o buffer comporta
  (índices 0..257).
- **Conta nossa:** com `RX_MAX 128`, o texto máximo real fica em
  ~164 caracteres, não os 255 prometidos (detalhe no relatório 10,
  item B5). Os dois defeitos se mascaram: hoje o frame grande morre
  na recepção (128) antes de chegar ao `>=` (258).
- **Correção — escolher UM teto e declarar nos dois lados:**
  (a) subir `RX_MAX` para ≥260 e trocar `>=` por `>` na linha 55,
  pagando a RAM extra no Uno (buffers atuais já somam ~1,1 KB dos
  2 KB — conta do relatório 10); ou (b) rebaixar a especificação
  para o teto real (payload ≤124 B / texto ≤164 caracteres) e mesmo
  assim corrigir o `>=`, porque ele morde qualquer teto futuro.
  Hipótese nossa: para telemetria do mini robô, (b) basta e sobra
  RAM; (a) só se houver mensagem longa de verdade no plano.
- **Critério de aceite:** teste de borda nos três pontos — payload
  no teto declarado (aceita), teto+1 (rejeita com erro limpo, sem
  travar) e frame vazio/truncado (erro limpo). Os três resultados
  registrados na auditoria, não só o caminho feliz.

## 4. B1 — Domínio do div3u declarado por largura

- **Fato:** um documento limita o div3u a |n|≤31 com "erro de 52 em
  n=4928" [D/Equacao_JNA_Do_Bit_ao_Firmware_Real.md:63,65,113];
  outro registra verificação −3000..3000 sem falhas e o código com
  shifts até >>14 [D/Relatorio_Omni_Triade_Binaria_Atualizado.md:17-22,32-37].
  A conta refeita no relatório 10 mostra resultado na casa de
  ⌊4928/3⌋=1642, não erro de 52: os dois textos descrevem variantes
  diferentes com o mesmo nome.
- **Correção:** cada variante com nome, código ao lado e domínio
  declarado por largura de shift ("como escrito, teto estrutural de
  16 bits; acima, acrescentar termos ou usar a forma fechada").
  Retirar o teto 31 e o erro 52 do div3u do .ino, ou atribuí-los à
  variante certa.
- **Critério de aceite:** quem copiar a fórmula sabe, sem ler outro
  documento, até que largura ela vale e o que acontece acima dela.
  Teste de borda no maior valor declarado e um acima.

## 5. C4 — Trocar "pronto para produção" por escopo testado

- **Fato:** a conclusão da bancada v1.1 declara "validado
  completamente em software e hardware, pronto para uso em produção"
  [D/jna-comm/v1_1/docs/bancada-07-v1.1.md:51] sobre 5/5 físicos e
  auditoria 14/14 [D/jna-comm/v1_1/docs/bancada-07-v1.1.md:22-27,44-45];
  a própria especificação lista ruído EM, outros MCUs e operação
  >24h como não testados [D/jna-comm/v1_1/docs/especificacao_v1.1.md:60-62].
- **Correção:** voltar à formulação da v1.0, "validado para o escopo
  testado", e listar o que falta para produção: repetições com
  dispersão, teste com motores ligados (o cenário do mini robô é
  exatamente o não testado) e soak >24h.
- **Critério de aceite:** nenhum documento promete mais do que a
  bancada mediu; a lista de pendências mora no mesmo lugar que a
  conclusão.

## O que este plano não faz

Não altera código do repo (só propõe), não grava firmware, não
declara nenhum item corrigido — "já corrigido?" continua sendo
conferido no repo, não neste relatório. E não promove prior art:
COBS, CRC e divisor resistivo são técnica consagrada; o valor aqui é
o sistema ficar coerente consigo mesmo antes de ir para o robô.

## Achado da rodada

O par B5+A11 é o exemplo mais limpo do defeito-mãe do projeto
(relatório 10, fecho): cada número, sozinho, parece certo — 255,
258, 128 — e o sistema só quebra quando os três se encontram no
mesmo frame. A correção valiosa não é nenhum número novo; é declarar
um teto único e testar a borda dele. Isso é o operador de corte do
relatório 07 aplicado ao próprio protocolo: fronteira declarada,
trabalho forte; fronteira escondida, quebra silenciosa.
