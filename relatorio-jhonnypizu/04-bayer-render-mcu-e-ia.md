# 04 · Bayer, render, MCU e IA

## Bayer/dithering
Matriz Bayer gerável por shifts/XOR/bit-reversal base-4, conferida 16/16,
64/64, 256/256 contra a recursão padrão [D/10-apps-lazy-rag-e-infra-dsh-20260910.md:116-126].
A métrica de espalhamento foi reconciliada por definição: 4×4=1,3657,
8×8=1,5174 [D/14-metrica-bayer-reconciliada-20260913.md:16-28], com ressalva
do que não fechou. A câmera usa dither s4, cujo espalhamento relatado (1,000)
é pior que o Bayer — e o material diz isso. Sob UV, dither perdeu para
binarização limpa em OCR (nota 2 vs 6) [D/README-experimento-uv.md:14-24]:
resultado negativo registrado, dither é estético aqui.

## Apps visuais e render
Câmera com congelamento de frame para comparação controlada
[D/camera_jna_v4.1.html:74-84], fluidos com escopo honestamente rotulado
("não hidrodinâmica real") [D/simulacao_fluidos_v2.html:38] e tanque com
histerese transferível para controle de nível real. Fractais modulados por
s4/div3 têm comparação não controlada (mais elementos no lado J.N.A) — caveat
necessário. Render HTML+MathJax determinístico, raw ao lado do renderizado.

## MCU e IA — onde o hype mora
"89%" migra de hipótese de tempo sem FPU para economia de energia e
aplicações médicas/ANC sem benchmark nesses domínios
[D/aplicações-das-equações-j-n-a-análise-e-potencial.html:491,561] — ponto de
hype mais claro do repo. Ultra branchless: mais lenta em 12/12 cenários com
FPU, valor é previsibilidade [D/aplicações-das-equações-j-n-a-análise-e-potencial.html:285-293].
Quantização de rede neural não aparece como resultado: há ponto fixo Qm e a
escala 2^m testada por auditor desperdiçando ~22% da faixa int8 sem ganho em
RAG [D/05-resposta-ao-claudeai-20260909.md:19-26]. Uso legítimo: MCU sem FPU.
**Lazy RAG** é o artefato de IA mais concreto: índice de 1 linha por documento,
conteúdo sob demanda via `[[ABRIR: id]]` [D/10-apps-lazy-rag-e-infra-dsh-20260910.md:20-26],
com 8 defeitos medidos em uso real e correções descritas. É, na prática, a
mesma ideia do operador de corte aplicada a contexto: carregar só a cauda
necessária. O "~91% de economia" não tem método no material — não citar.
