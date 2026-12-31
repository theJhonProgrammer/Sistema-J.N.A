# Relatório Jhonny PIZU — leitura do Sistema J.N.A (2026-12-14)

Pedido de Jhonatan: ler os documentos do projeto, encontrar o valioso,
interessante ou inovador — possíveis novas matemáticas, novas formas de
ensinar, qualquer coisa importante — um relatório por assunto, e tentar
unificar os conhecimentos.

**Fonte:** repositório Sistema-J.N.A no estado de setembro/2026 (150 arquivos).
Caminhos citados são relativos à raiz do repo; `D/` abrevia
`enviar-copilot-github/criar arquivo completo/`.
**Estatuto:** fato do repo [caminho:linha] · medição nossa anterior (ledger
nov/dez 2026, já publicado) · hipótese nossa, marcada. Número relatado no
repo sem dado bruto é citado como relatado, não como verificado.

## Mapa
1. `01-matematica-e-equacoes.md` — potências de 2, ponto fixo, família de equações
2. `02-operador-de-corte-e-divisores.md` — prefixo/cauda, divNu, base 10
3. `03-protocolos-jctm-e-jna-comm.md` — telemetria [5|1|4], Pack6, COBS/CRC, bancadas
4. `04-bayer-render-mcu-e-ia.md` — dithering, apps visuais, MCU sem FPU, Lazy RAG
5. `05-ensino-e-pedagogia.md` — dupla voz, trilhas, laboratórios, Professora
6. `06-auditorias-e-metodo-da-casa.md` — como as IAs auditaram, erros recorrentes
7. `07-unificacao.md` — como as peças se conectam; sistema ou coleção?
8. `08-prior-art-e-limites.md` — conhecido × parametrização × genuinamente dele × errado
9. `09-progresso-e-rascunho.md` — inventário e cobertura da leitura (rascunho versionado)
10. `10-erros-e-correcoes.md` — 34 erros/contradições/sem-prova com correção e gravidade
11. `11-sumario-de-pastas-e-arquivos.md` — mapa de navegação dos 150 arquivos por pasta
12. `12-plano-correcao-hardware.md` — os 6 itens que bloqueiam hardware: ordem, correção e critério de aceite
13. `13-propagacao-de-correcoes.md` — o defeito-mãe (correção que não chega ao documento de entrada) virado checklist por documento
14. `14-arquitetura-hibrida-uno-jna.md` — Uno generalista + métodos J.N.A especialistas em 3 fases (biblioteca → coprocessador FPGA → microcontrolador próprio), com critério de aceite medido por fase
15. `fase1-qm/` — Fase 1 peça 1: Qm sem float; no ATmega328P, Q8.8 = 604 B de flash contra 1200 B do float (560 B era o número com bug de cast, corrigido no item 29; Q16.16 quase empata, rotinas de 64 bits)
16. `fase1-divnu/` — Fase 1 peça 2: div255/127/1023 exaustivo OK, pacote perde em flash para a divisão por constante (344 × 268 B), mas por divisor div255/div1023 ganham em flash isolados; dois divisores juntos perdem 16 B (rotina __udivmodhi4 compartilhada, ver fase1-divnu/incremental/); todos ganham em ciclos — ver itens 25 e 27
17. `fase1-telemetria/` — Fase 1 peça 3: Pack6 + CRC-8 + COBS testados; entra como confiabilidade (integridade, ressincronização, rejeição declarada), não como compressão de mensagem curta
18. `fase1-jctm/` — Fase 1 peça 4: JCTM [5|1|4] + CRC-8/MAXIM + COBS; 1024 combinações e 32768/32768 flips de 1 bit detectados; entra como confiabilidade de telemetria
19. `fase1-double-dabble/` — Fase 1 peça 5: binário→decimal sem sprintf (378 B × 1756 B); `19-fase1-resumo.md` fecha a Fase 1 com tabela e lições
20. `fase2-coprocessador/` — Fase 2 peça 1: periférico de display decimal em Verilog (double dabble 32 ciclos + barramento), 212 conversões simuladas OK, síntese ice40 150 LUTs/112 FF (interface custa +56/+32 sobre o núcleo isolado)
21. `fase2-autoteste/` — Fase 2 peça 2: monitor de afinidade como autoteste (N=10, varredura 1024 ciclos, 4 blocos com veredito certo), síntese ice40 86 LUTs/25 FF com andaime
22. `fase2-empacotador/` — Fase 2 peça 3: JCTM+CRC+COBS combinacional, 1024 leituras exaustivo, 34 LUTs/0 FF; `22-fase2-resumo.md` fecha a Fase 2
23. `23-relatorio-microcontrolador-qwen-mestre.md` — relatório completo das Fases 1–2 com dados e 5 perguntas, pronto para enviar ao Qwen-Mestre

24. `24-numeros-de-divulgacao.md` — pacote B8/C1/C2/C5: os quatro números que mais viajam (89%, 89% energia/console/médico, 100% Leitura J.N.A, −25% Pack6) virados frases canônicas com denominador; correção ao relatório 10 (frame "OLA" tem 9 bytes, não 8) e break-even do Pack6 v1.0 em 28 caracteres

25. `25-resposta-auditoria-qwen-mestre.md` — correções medidas da 1ª auditoria (divNu por divisor, alfa Q8.8, baselines)
26. `26-resposta2-auditoria-qwen-mestre.md` — deadband ADC-int, Q4.12, break-even Pack6
27. `m-ciclos/` — M-CICLOS com simavr calibrado: divNu ganha ciclos de lavada, Q8.8 1,76× float (3,8× era artefato do bug de cast, item 29), DD software perde p/ ultoa
28. `27-trilha-mini-robo.md` — trilha do mini robô em 6 etapas (aprender com verificação → sensor Q8.8/Q4.12 → divNu → telemetria confiável → fiação segura → limites), cada uma com peça medida, fronteira declarada e critério de aceite

29. `m-q412/` — M-Q412: estado Q4.12 medido no alvo (612 B flash, ~799 ciclos simulados, erro 0,98 mV); bancada pegou bug de cast no Q8.8 (ADC 1023 → 0 V), corrigido — Q8.8 vira 604 B / ~714 ciclos, 1,76× o float, não 3,8×
30. `28-propagacao-interna.md` — o defeito-mãe do relatório 13 dentro da nossa pasta: índice/resumo/trilha exibiam 560 B, 3,8× e "divNu não entra" sem carimbo; carimbos datados nos pontos de leitura e a regra que fica

31. `29-relatorio-final.md` — encerramento da missão (2026-12-15): o que foi entregue, limites declarados e pendências fora da missão (M-PROTOCOLO, M-INTERFACE/M-BIST, Fase 3)

32. `30-lema-carry.md` — nota do lema de classificação carry (F com incremento governado pelo carry ⟺ soma ponderada de dígitos); matemática verificada por execução, **prioridade aberta — folclore suspeito**, postagem no MathOverflow pendente de decisão de Jhonatan; não é resultado publicado
33. `lema-carry/` — verificações da nota 30: M·M⁻¹=I (b=2,3,10), tabela G da reversão b=4,k=5 vs forma fechada, contraexemplo Gray sobre Z

34. `../resultados-nov-2026-nucleo/` — arquivamento do núcleo de novembro (teoremas T1–T8, ISCAS85, monitor, BIST, conversores); prioridade aberta nos elementares

35. `31-reversao-blocos-carry.md` — reversão por blocos: o lema do carry é recursivo ao descascar dígitos; corolário da nota 30, **prioridade aberta — folclore suspeito**, valor explicativo/unificador
36. `32-bayer-limite-hipotese.md` — métrica de espalhamento de Bayer: k=2..13 relatado, k=2..5 reproduzido; **limite 1+√2/2 é hipótese** (Aitken), não teorema; correção do 1.70877
37. `33-espelho-jna.md` — A6/E4/C6/C6b J.N.A: reorganização de lei de expoentes + AM-GM + cancelamento, álgebra elementar
38. `34-bcd-fiacao.md` — BCD→binário: 5 variantes corretas, B baseline, D aposentado como otimização; fiação c17/c432: heurística viva, não ótima

39. `35-gramatica-fronteiras.md` — gramática de fronteiras/CIDR dinâmico, instâncias peneiradas, teste A/B desenhado e NÃO rodado; valor pedagógico alegado, não medido [publicada inteira com aprovação de Jhonatan em 2026-12-31]
40. `36-escadas-da-mascara.md` — descoberta de Jhonatan (2026-12-31): as três escalas da máscara CIDR são uma escada só em três unidades (A×16=B; B÷C×D=A por cancelamento; B+C=256 é o corte); máscara sem tabela = 256 − 2^(32−p), verificado p=0..32; **máscara = bloco × Mersenne** (observação do auditor); usos do ctz (alinhamento/agregação/varredura, exaustivos) com delimitação honesta — roteador encaminha por máscara/trie/TCAM, não ctz; ordem de projeto necessidade→h→p; 39/39 por execução; valor pedagógico alegado, não medido (A/B não rodado); `p=3h+4i` VERIFICADO p=0..32 com i assinado (tautologia); família Mersenne é sobre âncoras k, não p; retratação do auditor registrada
41. `escadas-mascara/` — verificações da nota 36: aritmética exata com Fraction, alinhamento e varredura exaustivos no byte, conferência contra ipaddress para todo p=0..32, re-auditoria de overflow CF/OF, agregação e stride

## Veredito em uma frase
Não há teorema novo demonstrado; há um programa de pesquisa próprio, coerente
em torno de um operador (corte em potências de 2), com composição, nomenclatura,
ensino e — o ativo mais forte — um método de auditoria que pega os próprios
erros e os registra. Isso é mais raro e mais útil que uma fórmula nova.
