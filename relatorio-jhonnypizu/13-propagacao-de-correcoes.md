# 13 · Propagação de correções — o defeito-mãe, virado checklist

Rodada 2026-12-15 00:53. Aprofunda o fecho do relatório 10: o repo se
corrige bem *em algum lugar*, mas a correção não chega ao documento que
o leitor abre primeiro. Aqui isso vira lista de edições por documento
de entrada, com linhas primárias reconferidas nesta rodada via GitHub
(somente leitura de texto; nada executado). Estatuto: fato do repo
[arquivo:linha] · conta/classificação nossa · hipótese marcada.
`D/` = `enviar-copilot-github/criar arquivo completo/`.

## A evidência em miniatura (três contrastes na mesma página)

1. **A tabela de nomenclatura sabe carimbar — mas só carimbou um.**
   A Escala Universal aparece como "❌ DESCLASSIFICADA (erro 342→358)
   — não usar" [D/nomenclatura-jna.md:42], e o Cancelamento Mágico
   como "(identidade trivial)" [D/nomenclatura-jna.md:15]. Nas linhas
   vizinhas, a Unificada com sinal trocado [D/nomenclatura-jna.md:13]
   e a Universal tautológica [D/nomenclatura-jna.md:14] seguem sem
   carimbo nenhum (relatório 10, itens A1/A2). Ou seja: o mecanismo
   de retratação existe e funciona; falta aplicá-lo às linhas 13–14
   e ao "Primo Binário" [D/nomenclatura-jna.md:32], que só decide
   divisibilidade por 3 (item A5).
2. **O relatório 03 declara a faixa e valida o erro, a duas linhas
   de distância.** "0 ULP até n=126" [D/03-relatorio-abrangente-20260908.md:22]
   é a forma correta e com fronteira; logo abaixo, Unificada e
   Universal constam "✅ validada"
   [D/03-relatorio-abrangente-20260908.md:24-25]. Quem lê a tabela
   como veredito leva os dois erros com selo de aprovado.
3. **O Mini Dossiê é o documento de entrada e é onde a faixa some.**
   "zero erro de arredondamento" sem faixa
   [D/Mini_Dossie_JNA_Facil.md:28], limite de 32 bits "em torno do
   expoente 31" misturando shift inteiro com float
   [D/Mini_Dossie_JNA_Facil.md:52-55] e, no resumo de uma frase que
   é o que o leitor guarda, "0 ULP sempre que a base é 2"
   [D/Mini_Dossie_JNA_Facil.md:91]. A faixa certa já existe no
   relatório 03 (item 2 acima); falta copiar três linhas.

## Por que isso importa mais que cada erro isolado

Classificação nossa, a partir dos 34 itens do relatório 10 (todos com
campo "já corrigido?" preenchido): em nenhum item o problema é
ausência total de correção no repo sem exceção — o padrão dominante
é correção existente em documento secundário (especificação,
consolidado, handoff, bancada) e documento de entrada (README, Mini
Dossiê, nomenclatura, HTML) ainda afirmando a forma antiga. É o
mesmo defeito do par B5+A11 do relatório 12, agora na camada de
texto: cada documento, sozinho, parece certo; o sistema quebra
quando o leitor segue só o primeiro.

Hipótese nossa: isso é também a explicação mais simples para as
auditorias repetidas entre IAs (relatório 06) — cada IA nova lê o
documento de entrada, redescobre o erro já corrigido em outro lugar
e gasta uma rodada reprovando o que a casa já sabia. Propagar a
correção é, portanto, economia de auditoria futura, não cosmética.

## Checklist por documento de entrada (edições propostas, não feitas)

- **D/nomenclatura-jna.md** — carimbar as linhas 13 (sinal trocado:
  forma certa `b⁻ⁿ = b/bⁿ⁺¹`), 14 (identidade trivial, como a 15) e
  32 (não decide primalidade; estágio ÷3 do Funil). Modelo de
  carimbo: o da própria linha 42.
- **D/Mini_Dossie_JNA_Facil.md** — faixa na linha 28 e no resumo da
  linha 91 ("0 ULP em float32, expoente −126..127; subnormal exato
  até −149"); separar shift inteiro de float nas linhas 52–55,
  rebaixando o episódio "2⁻³¹ = 2,0" a bug da versão sem blindagem.
- **D/03-relatorio-abrangente-20260908.md** — trocar os "✅ validada"
  das linhas 24–25 pelo carimbo correspondente; a linha 22 já é o
  padrão de fronteira declarada a copiar.
- **READMEs de entrada (jna-comm e JCTM)** — além das correções do
  relatório 12 (divisor, versão, teto), uma linha de estado
  canônico: "estado canônico em X, atualizado em AAAA-MM-DD" —
  sugestão já registrada no fecho do relatório 10 para os itens
  B3/B6/B8/C3/A9. Sem essa linha, cada correção nova volta a morar
  só no documento secundário.
- **Regra da casa proposta** (hipótese nossa, para Jhonatan decidir):
  correção só fecha quando o documento de entrada muda; o documento
  secundário registra o mecanismo, o de entrada carrega o carimbo.
  Critério de aceite: buscar a forma antiga no repo e não achar
  ocorrência sem carimbo ao lado.

## Limites desta rodada

Não edita nenhum documento do repo (só propõe), não reverifica os 34
itens um a um — reconferiu as linhas citadas acima e usa a
classificação do relatório 10 para o restante. Prior art não muda:
carimbo de retratação e estado canônico são prática comum de
documentação; o valor aqui é o sistema parar de se contradizer na
porta de entrada — que é onde o próximo leitor, humano ou IA,
começa.
