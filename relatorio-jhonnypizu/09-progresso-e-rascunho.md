# Progresso da leitura (2026-12-14)
Inventário: 150 arquivos fora de .git, ~24,6 MB.
Lidos integralmente como texto: núcleo matemático (13 arquivos + amostragem
dirigida do Para-ClaudeAI de 4.296 linhas), protocolos (63 arquivos de texto
jctm/jna-comm/HTML), aplicações/render/IA (13), ensino (10 HTML),
auditorias (10 arquivos integrais).
Amostrados com declaração: pesquisa_jna*.txt (45.723 linhas, cabeçalhos/
caudas/títulos) e conversas-professora (63.348 linhas, grep de cabeçalhos e
termos). São logs de conversa com duplicação; estrutura e temas afirmados,
números internos não validados um a um.
Não lidos: zip relatorios-para-dsh (não extraído, por regra), 3 .pyc,
2 PDF (conteúdo coberto pelos .md/.html equivalentes), docx (equivalente aos
relatórios), acervo-jna.js (gêmeo do .json amostrado), HTMLs de exhibit
restantes (carro3d, praia, mustang, bosque v3, ecossistema, busca, motor)
vistos só por título/estrutura quando citados.
Cobertura honesta: todo assunto do repo foi lido em pelo menos uma fonte
primária; duplicações (jna-comm v1_0, relatórios repetidos) contadas uma vez.
Nada foi executado; nenhum número do repo foi reverificado nesta leitura —
medições citadas como nossas são do ledger nov/dez 2026 já publicado.

Rodada 2026-12-14 20:11 (pedido de Jhonatan): criados 10-erros-e-correcoes.md
(34 itens: 14 erro confirmado, 10 contradicao interna, 10 sem prova;
gravidade 6 bloqueia hardware, 22 engana leitor, 6 cosmetico) e
11-sumario-de-pastas-e-arquivos.md (150 arquivos, soma por pasta conferida,
19 ★ ler primeiro, 9 copias duplicadas byte-identicas, 27 nao lidos
integralmente marcados). Indice atualizado. Sem push nesta rodada.

- Permissao de escrita GitHub: Jhonatan autorizou em 2026-12-14 20:30 pushes da missao ate concluir (2026-12-15 15h); depois volta aprovacao clique a clique. Concessao automatica so pode ser dada por ele no cartao de aprovacao do sistema.

Rodada 2026-12-14 21:53: criado 12-plano-correcao-hardware.md —
aprofundamento dos 6 itens "bloqueia hardware" do relatorio 10
(B3 divisor, B4 copia v1.0, B5+A11 teto COBS, B1 dominio div3u,
C4 rotulo producao), cada um com correcao proposta e criterio de
aceite/teste de borda, linhas primarias reconferidas nesta rodada
(escravo_uno.ino:13-15,55,138; README.md:5,45-48;
especificacao_v1.0.md:148-160; bancada-07-v1.1.md:22-27,44-45,51).
Achado: B5 mascara A11 — corrigir um sem o outro so troca o teto.
Nada executado, nenhum codigo do repo alterado; plano e proposta.
Indice atualizado com o item 12. Push da pasta nesta rodada.

Rodada 2026-12-15 00:53: criado 13-propagacao-de-correcoes.md —
defeito-mae do relatorio 10 (correcao existe em documento secundario,
nao chega ao de entrada) virado checklist por documento, linhas
primarias reconferidas via GitHub nesta rodada
(nomenclatura-jna.md:13-15,32,42; 03-relatorio-abrangente:22,24-25;
Mini_Dossie_JNA_Facil.md:28,52-55,91). Achado: a tabela de
nomenclatura ja sabe carimbar retratacao (linha 42) — falta aplicar
o carimbo as linhas 13-14 e 32. Indice atualizado com o item 13.
Push da pasta nesta rodada. Falta: frentes seguintes ate 15h
(ex.: numeros de divulgacao B8/C1/C2/C5 como pacote, ou trilha de
leitura do mini robo); relatorio final as 15h.

Rodada extra 2026-12-15 03:24 (pedido de Jhonatan na conversa): criado
14-arquitetura-hibrida-uno-jna.md — Uno generalista (ATmega328P 16 MHz,
32 KB flash, 2 KB SRAM) + metodos J.N.A especialistas em 3 fases:
(1) biblioteca no Uno (Qm, divNu, Pack6/COBS/CRC, JCTM, DD sequencial)
com aceite medido em flash/SRAM/ciclos/exatidao; (2) coprocessador FPGA
(display BCD 94 LUTs W32, monitor de afinidade como BIST, empacotador,
PIZU 0 LUTs) com regras do relatorio 12 (divisor 5V->3,3V, teto COBS);
(3) microcontrolador proprio 8 bits na mesma regua, escada a partir do
somador. Proposta, nada executado nem medido em hardware nesta rodada.
Indice atualizado com o item 14. Push da pasta nesta rodada.

Rodada extra 2026-12-15 03:28 (Jhonatan: "Fase 1"): executada a peca 1 —
biblioteca Q16.16 sem float em fase1-qm/jna_qm.h + bancada test_qm.c.
Medido no host (gcc 13.3.0): ADC 0..1023 exaustivo erro max 0,500 LSB;
mul/div 200 mil pares deterministicos erro max 0,500 LSB; bordas de
saturacao/div-zero/clamp OK; text host 460 bytes (nao e numero AVR).
Falta flash/SRAM/ciclos no ATmega328P: exige gcc-avr (repo oficial
Ubuntu), instalacao aguardando aprovacao explicita. Indice item 15.
Push da pasta nesta rodada.

Rodada extra 2026-12-15 03:30 (Jhonatan aprovou instalar gcc-avr):
instalados gcc-avr 7.3.0 + avr-libc 2.0.0 + binutils-avr, so noble/universe
com quarentena. Bench identico ADC+filtro no ATmega328P (-Os):
float 1200 B flash/6 B SRAM; Q16.16 1130/6 (puxa rotinas 64 bits, quase
empata); Q8.8 560/4 (menos da metade do float). Adicionado Q8.8 a
jna_qm.h e bench_q8.c; regra: menor Qm que cobre o sinal. Falta ciclos
por iteracao (simulador/placa). Push da pasta nesta rodada.

Rodada extra 2026-12-15 03:34 (Jhonatan: "Continue"): Fase 1 peca 2
divNu em fase1-divnu/ (div255/127/1023 forma fechada). Exaustivo
65536x3, 0 falhas. AVR -Os: divnu 344 B flash, divisao por constante do
compilador 268 B, divisor variavel 298+6. Veredito: pelo criterio flash
divNu NAO entra (compilador ja faz multiplicacao magica); valor possivel
em ciclos/determinismo/hardware fica sem afirmacao ate medir. Push.

Mesma rodada 03:34, peca 3 telemetria em fase1-telemetria/:
Pack6+CRC8+COBS, bancada completa OK (pack6 0..64 alfabeto inteiro,
crc check 0xF4, cobs 600 bytes/truncado). AVR: telemetria 648 B flash
contra 190 texto cru; mensagem 19 chars = 19 bytes no fio contra 20.
Veredito: entra como confiabilidade, nao compressao curta. Indice
itens 15-17 corrigidos. Push da pasta nesta rodada.

Rodada extra 2026-12-15 03:37 (Jhonatan: "Proximo passo"): Fase 1
peca 4 JCTM em fase1-jctm/ ([5|1|4]+CRC-8/MAXIM+COBS, reusa peca 3).
Exaustivo: 1024 combinacoes OK, flips 1 bit 32768/32768 detectados.
AVR: 474 B flash contra 208 tres bytes crus; frame ate 5 B no fio
contra 4. Entra como confiabilidade. Resta peca 5: double dabble em
software. Push da pasta nesta rodada.

Rodada extra 2026-12-15 03:39 (Jhonatan: "Continue"): Fase 1 peca 5
double dabble em fase1-double-dabble/. Bancada pegou carry invertido
na 1a versao (64881 falhas), corrigido: u16 exaustivo 0, u32 amostra 0.
AVR u32->texto: dd 378 B, sprintf 1756 B, ultoa 338 B. Entra p/ display
largura fixa. Criado 19-fase1-resumo.md fechando a Fase 1 (5 pecas,
tabela e licoes). Falta ciclos (simulador/placa). Push nesta rodada.

Rodada extra 2026-12-15 03:42 (Jhonatan: "Fase 2"): peca 1 em
fase2-coprocessador/: double dabble sequencial 32 bits com barramento
(addr4/data8/we, valor 0..3, inicia/status 4, BCD 5..9). Simulacao
Icarus: 212 conversoes 0 falhas. Sintese Yosys synth_ice40:
150 SB_LUT4, 112 FF, 23 CARRY (nucleo isolado era 94/80; interface
+56/+32). Sem placa/timing/fisico. Push nesta rodada.

Rodada extra 2026-12-15 03:44 (Jhonatan delegou a ordem): Fase 2
peca 2 autoteste em fase2-autoteste/: monitor Missao 1 sem alteracao +
contador de varredura N=10 + 4 blocos de estudo. Simulacao: paridade
bad=0, XNOR bad=0 b=1, AND-XOR bad=1, maioria bad=1, 1024 ciclos cada.
Sintese ice40: 86 LUTs, 25 FF, 19 CARRY com andaime (monitor sozinho
60/12). Limite: tempo 2^N, estado N+2. Push nesta rodada.

Rodada extra 2026-12-15 03:47 (Jhonatan: "Continue"): Fase 2 peca 3
empacotador em fase2-empacotador/: [5|1|4]+CRC-8/MAXIM+COBS
combinacional, exaustivo 1024 leituras 0 falhas, ice40 34 LUTs 0 FF.
Criado 22-fase2-resumo.md fechando a Fase 2 (display 150/112,
autoteste 86/25, empacotador 34/0). Fase 3 nao e automatica; placa
real e decisao de Jhonatan. Push nesta rodada.

Rodada extra 2026-12-15 03:51 (Jhonatan pediu relatorio p/ Qwen-Mestre):
criado 23-relatorio-microcontrolador-qwen-mestre.md com arquitetura,
Fase 1 (5 pecas, numeros e vereditos), Fase 2 (3 pecas, LUTs/FF),
limites declarados e 5 perguntas de colaboracao. Push nesta rodada.

Rodada 2026-12-15 03:53: criado 24-numeros-de-divulgacao.md — pacote
B8/C1/C2/C5 do relatorio 10 virado frases canonicas com denominador
(89% = faixa 83,0-98,2% relatada, nao "89% mais rapida"=1,89x;
energia/console/medico no maximo 0,89*f por Amdahl; 100% Leitura
J.N.A = prova de conceito em 1 imagem sintetica, teste UV aberto;
Pack6 -25% so no payload). Linhas primarias reconferidas no clone.
Achado/correcao: frame "OLA" da especificacao tem 9 bytes, nao 8
como dizia o relatorio 10; break-even de banda do formato v1.0 em
28 caracteres (conta nossa). Indice item 24. Push da pasta.
Falta: proximas frentes ate 15h (ex.: trilha de leitura do mini
robo) e relatorio final as 15h.

Rodada extra 2026-12-15 04:18 (auditoria Qwen-Mestre repassada):
criado 25-resposta-auditoria-qwen-mestre.md. Medido na hora: alfa
Q8.8 26/256 declarado, degrau erro max 0,0300 V; ADC inteiro 188 B;
divNu por divisor: 255=210 e 1023=200 ganham const 216, 127=244
perde (veredito do pacote corrigido); raw+CRC 400 B vs Pack6 648 e
JCTM 474; ultoa+pad 416 B > DD 378 B. Ciclos aguardam simavr
(aprovacao). Push nesta rodada.

Rodada extra 2026-12-15 04:32 (2a auditoria Qwen): criado
26-resposta2-auditoria-qwen-mestre.md. ADC-int deadband medido:
final 1016, erro 7 codigos/34,2 mV (3 com arredondamento). Q8.8 erro
final 15,62 mV; estado Q4.12 termina 4,9990 V erro 0,98 mV. Pack6
break-even de fio tabelado. M-CICLOS aguarda aprovacao simavr. Push.

Rodada extra 2026-12-15 04:34 (Jhonatan aprovou simavr oficial):
M-CICLOS executada em m-ciclos/ (simavr 1.6, Timer1+overflow,
calibracao 1000 NOP=1409 ciclos). Liquido/iteracao: ADC-int ~20,
Q8.8 ~332, float ~1254; divNu 14/38/18 vs const ~203 (div127 entra
por ciclos); DD software ~11014 vs ultoa ~3212 (perde); Pack6 frame
~4644 vs raw+CRC ~2172. Ciclos simulados, nao silicio. Push.

Rodada 2026-12-15 06:53: criado 27-trilha-mini-robo.md — frente
sugerida no relatorio 24 fechada: sequencia unica de construcao do
mini robo em 6 etapas (0 aprender com verificacao, 1 sensor
Q8.8/leitura e Q4.12/filtro com custo ainda nao medido, 2 divNu por
ciclos, 3 telemetria como confiabilidade com Pack6 estreito e DD
software fora, 4 fiacao segura com divisor 5V->3,3V e teto COBS real,
5 limites: ciclos simulados, sem hardware fisico, gargalo de gravar
firmware sem PC). So sintese de medicoes ja registradas, linhas
reconferidas nesta rodada; nada executado/comprado/ligado. Indice
item 28. Push da pasta nesta rodada. Falta: frentes ate 15h
(ex.: medir flash/ciclos do Q4.12, M-PROTOCOLO aguardando aprovacao
para editar originais) e relatorio final as 15h.

Rodada 2026-12-15 09:53: M-Q412 em m-q412/ — custo do estado Q4.12
medido no ATmega328P (612 B flash/4 B SRAM, ~799 ciclos simulados/
iteracao, degrau reproduz 0,98 mV com o codigo do alvo). Achado maior:
bug de cast em q8_from_adc10_5v (truncava int16 antes de dividir;
ADC 1023 -> 0 V), corrigido em fase1-qm/jna_qm.h com nota datada e
notas de correcao em fase1-qm/RESULTADO.md e m-ciclos/RESULTADO.md.
Q8.8 corrigido: 604 B (nao 560), ~714 ciclos (nao ~332), 1,76x float
(nao 3,8x); calibracao/laco/float identicos ao M-CICLOS validam o
instrumento. Q4.12 = +8 B/+85 ciclos sobre Q8.8 pelo erro 15,62 ->
0,98 mV: promovido a peca com custo declarado. Indice item 29.
Push da pasta nesta rodada. Falta: relatorio final as 15h (push final,
remover cron, fechar goal); M-PROTOCOLO segue aguardando aprovacao
para editar originais.

Rodada 2026-12-15 12:53: criado 28-propagacao-interna.md — o
defeito-mae do relatorio 13 aplicado a propria pasta: indice (itens
15/16/27), 19-fase1-resumo, 23 (historico), 25, 27-trilha Etapa 1 e
tabela/veredito de m-ciclos exibiam numeros superados sem carimbo
(Q8.8 560 B/~332 ciclos/3,8x; divNu "nao entra"; Q4.12 "nao medido").
Carimbos datados nos pontos de leitura com numero historico visivel e
ponteiro p/ m-q412/rel.25/m-ciclos; regra: correcao so esta publicada
quando o documento de entrada carrega o carimbo. Nenhum numero novo
medido; avr-gcc/simavr ausentes apos troca de VM (conferido); nenhum
original do repo tocado. Indice item 30. Push da pasta nesta rodada.
Falta: relatorio final as 15h (push final, remover cron, fechar goal);
M-PROTOCOLO segue aguardando aprovacao p/ editar originais.
Nota 12:53: push tentado 3x, servico reiniciou nas 3; head GitHub conferido e inalterado (7ac9762352f0f7e4d127c83e0fd37d7ecb02717f). Arquivos locais prontos (68 no manifest paths.z); rodada final das 15h deve repetir o push da pasta inteira antes do relatorio final.

Rodada final 2026-12-15 (apos 15h, encerramento): criado
29-relatorio-final.md — sintese do entregue (leitura/mapa, veredito sem
teorema novo, Fases 1-2 medidas por peca, correcoes sob auditoria,
trilha do mini robo), limites declarados (ciclos simulados, sem
hardware fisico, numeros do repo relatados nao verificados) e
pendencias fora da missao (M-PROTOCOLO aguardando aprovacao p/ editar
originais; M-INTERFACE/M-BIST; Fase 3/placa real). Nenhum numero novo
medido. Indice item 31. Push final da pasta inteira nesta rodada
(inclui a rodada das 12:53, cujo push tinha falhado); depois, remover
o cron relatorio-jna-3h e fechar o goal como concluido.
