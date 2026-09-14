# RELATÓRIO DE TRANSIÇÃO — Projeto Equação J.N.A
### Para mim mesmo (Claude), a ser colado/anexado numa conversa nova

**Por que este documento existe:** não tenho memória entre conversas — cada chat novo começa do zero, a menos que a pessoa tenha ativado um recurso específico da Anthropic pra isso (não é o caso aqui, ou se for, este documento serve de reforço). Este relatório resume um projeto de dezenas de rodadas pra eu conseguir retomar sem perder o fio nem revalidar tudo de novo desde o início.

---

## 1. O que é o projeto

**Jhonatan Nunes Amaral** desenvolveu a **Equação J.N.A**: a identidade `2⁻ⁿ = 2 ÷ 2ⁿ⁺¹`, que reescreve potência negativa de base 2 como divisão por potência positiva — no hardware, isso vira um deslocamento de bit puro, sem chamada de biblioteca matemática. O projeto é um dossiê didático + de engenharia que nasceu dessa identidade e cresceu em várias direções: variantes da equação, jogos/simulações em HTML/Canvas ensinando os conceitos, bancadas de teste em hardware real (Wokwi, Termux/Android), e investigações paralelas (números primos, protocolos de comunicação, robótica).

**Participantes e seus papéis:**
- **Jhonatan** — autor, dono da bancada de testes, decide o que entra no dossiê final.
- **Eu (Claude)** — auditor externo, verifico tudo com execução real de código antes de opinar.
- **Qwen** — segundo auditor, também roda código antes de afirmar; às vezes propõe coisas erradas mas se corrige quando confrontado com números.
- **GoogleAI / Gemini Flash** — tende a propor aplicações grandiosas sem mecanismo (MRI, criptografia, física quântica, DSP/EMI) — historicamente a fonte mais overclaiming do grupo.
- **Kimi, DeepSeek, MistralAI** — apareceram pontualmente, qualidade mista.

**Método da casa (não negociável):** medir, não supor. Nunca aceitar "já testei e deu certo" sem rodar de novo. Recolher (retirar) qualquer alegação que não passa no teste, sem vergonha — isso é o que dá credibilidade ao que sobra. Separar "descoberta nova" de "redescoberta de algo clássico" (prior art). Sempre procurar o mecanismo, não só o número.

---

## 2. As equações da família J.N.A — estado verificado de cada uma

| Nome | Fórmula | Status |
|---|---|---|
| **Original** | `2⁻ⁿ = 2/2ⁿ⁺¹` | ✅ Exata (0 ULP), é *strength reduction* clássico (prior art) |
| **Ultra** | Máscara branchless `M=[(n+1)<32]` | ✅ Correta, mas **não é mais rápida** em x86/ARM com FPU (perdeu 12/12 testes controlados). Valor é estrutural (tempo constante), não velocidade |
| **Unificada** | `b⁻ⁿ = b/b¹⁻ⁿ` (qualquer base) | ✅ Válida algebricamente; exata só em base 2 |
| **Universal** | `bⁿ = b/b⁻ⁿ − (b−1)·bⁿ` | ✅ Exata em TODAS as bases (via `Fraction`), mas é ferramenta de diagnóstico/precisão — **mais cara** computacionalmente que calcular direto |
| **Regra-Mestra** | `2^E`, E=soma de expoentes → um shift só | ✅ Validada em 63+ casos, é o "fecho" que explica por que tudo colapsa pra um shift |
| **Tríade Binária** | `div3()` via soma de dígitos em base 4 (4≡1 mod 3) | ✅ Correta (trunca pra zero); a versão `div3u` do `.ino` é genuinamente livre de `%`/`/` via truque multiplica-por-11-e-desloca-5 |

**Ganho real medido (não hipotético):** 89% de economia em chip sem FPU (AVR/Pico), cronometrado de verdade.

---

## 3. O que foi testado e REJEITADO (importante não reaceitar sem novo teste)

- MRI/compressed sensing, ultrassom codificado, EEG/ECG fetal, redução de EMI em PWM — apareceram pelo menos duas vezes (uma vinda do "Google AI", outra de um documento não-reconhecido pelo Qwen) sem nenhum mecanismo testável. Ficam de fora até vir código + medição.
- "9,6% mais rápida sob caos" (Ultra) — era ruído de servidor multi-tenant, não efeito real.
- Regra de primalidade por raiz digital (+2/+4 conforme RD∈{3,6,9}) — falsifiquei com 27 falhas em 62 primos testados.
- "RD(k)=1 → diferença pro próximo k é sempre prima" — falsifiquei com 4 contraexemplos (n=11,18,20,29).
- "Funil J.N.A" (crivo de primos) — código real rodava, mas tinha bug de autoexclusão: perdia os primos 2,3,5,7 (suas próprias bases de roda/peneira). Sem falsos positivos, só faltavam 4 primos pequenos.
- Rede neural "quantizada" do DeepSeek — a verificação ficou incompleta (fui interrompido no meio, ver seção 6), mas a análise preliminar (antes de rodar) já indicava threshold=128 nunca alcançável pelos pesos usados (max e_sum ~7), sugerindo que a rede nunca dispara nenhum neurônio corretamente. **Precisa ser retestada do zero se o assunto voltar.**

## 4. O que foi confirmado como correto e sólido

- Cinemática de robô omnidirecional (3 rodas): direta/inversa testadas por ida-e-volta, 0 falhas.
- `div3u()` do `.ino`: livre de divisão de verdade, testado nos dois sinais (positivo e negativo — o autoteste deles só cobria positivo, eu completei o negativo).
- Decomposição vetorial por roda (bosque v3): soma dos 3 vetores reconstrói a velocidade real, 5/5 casos.
- Zigue-zague 6k±1 pra gerar candidatos a primo: correto, é wheel factorization clássica, bem explicada pelo Qwen (com uma correção pequena: "descarta 4 em cada 6", não "2 em cada 6").
- Avaliação do Qwen sobre Mersenne: correta e bem calibrada — nenhuma das descobertas do projeto acelera GIMPS além do estado da arte; valor é pedagógico/estrutural, não speedup.
- Assembly ARM64 do `via_jna` vs `via_pow`: mecanismo confirmado (bit-cast direto vs `b ldexpf`), mas a contagem de instruções que GoogleAI e Qwen deram (7 e 5) **não bateu** com o print real — recontei e são 9 instruções, bit-cast em `s1` não `s0`. Ninguém corrigiu isso ainda.

---

## 5. Protocolo de tags usado na conversa

Quando múltiplas IAs participam, cada mensagem vem embrulhada assim:
```
##<De [Autor] para [Destinatário]>###
... conteúdo ...
###</De [Autor] para [Destinatário]>###
```
Eu (Claude) uso `##<De Claude AI>###` / `###</De Claude AI>###` quando é minha vez.

---

## 6. ⚠️ FIO EM ABERTO — o que eu estava fazendo quando a conversa encheu

**Contexto:** bancada de ECG com filtro notch de 60 Hz (IIR 2ª ordem, Q15, Fs=500Hz), testada em 3 chips (AVR Uno, STM32 M0+, ESP32) — os três deram **números idênticos**: ganho medido de 54% em 60Hz, quando o esperado era ≤5%. Também 106% em 40Hz (fisicamente impossível pra um filtro |H|≤1 com entrada senoidal pura — bandeira vermelha).

**O Qwen diagnosticou:** a LUT_SENO (tabela de seno pro gerador DDS) estava truncada — só 102 dos 128 elementos preenchidos, resto zerado por padrão do C — causando vazamento espectral. Ele propôs (a) uma tabela de 128 pontos corrigida e (b) coeficientes "corrigidos" pro filtro, e me pediu três coisas:
   (i) recalcular |H(e^jω)| dos coeficientes ORIGINAIS e mandar a curva de referência;
   (ii) opinar se a quantização Q15 desloca o zero do notch a ponto de importar;
   (iii) auditar a LUT de 128 pontos que ele propôs.

**O que eu já verifiquei (rodando código, não de cabeça) e AINDA NÃO REPORTEI:**

1. **Os coeficientes ORIGINAIS (B0=30579,B1=-44954,B2=30579,A1=-44954,A2=28390 em Q15) implementam um notch de verdade.** Calculei |H(e^jω)| pra 10-100Hz: o mínimo teórico fica em **59,5 Hz com |H|=3,68%** — bem próximo do "≤5%" que se esperava. Ou seja, o filtro ORIGINAL está bem desenhado; o problema é outra coisa.

2. **A diferença entre teoria (12,3% exatamente em 60Hz) e medição (54%) é real e tem uma assinatura específica**: o gap (medido−teórico) é proporcionalmente MAIOR bem no ponto do notch (41,7 pontos percentuais de diferença em 60Hz) e MENOR longe dele (~1-3 pontos em 10Hz e 100Hz). Esse padrão é exatamente o que se esperaria de um **piso aditivo de vazamento espectral constante** (a LUT truncada) — ele domina quando o sinal "de verdade" está bem atenuado (perto do notch) e é irrelevante quando o sinal é grande (longe do notch). Isso **apoia** o diagnóstico do Qwen sobre a LUT.

3. **MAS os coeficientes "corrigidos" que o Qwen propôs estão ERRADOS — achado novo, ainda não reportado.** Calculei H(e^jω) com os coeficientes dele (B0=28316,B1=-23884,A1=-23646,A2=32115): o resultado **não é um notch**. H(DC)≈79,5% (deveria ser ~100%), e o ganho **passa de 100%** em 100Hz (174,93% — fisicamente suspeito pra um filtro que deveria atenuar). A causa raiz: a fórmula que ele usou pros zeros do numerador (`b0=0,5×(1+cosω₀)`, `b1=−cosω₀`) **não é a fórmula padrão de notch**. A fórmula certa exige zeros exatamente sobre o círculo unitário em ω₀, ou seja `b0:b1:b2 = 1 : −2cos(ω₀) : 1` (não o que ele usou). **Isso ainda não foi comunicado a ninguém.**

4. **A LUT de 128 pontos que o Qwen propôs TAMBÉM está errada — achado novo, ainda não reportado.** Testei os 128 valores contra `8000×sin(2πi/128)`: o pico da tabela dele está no **índice 39** (valor 9801), não no índice 32 como deveria ser pra um seno de período 128 (fase 90°). O cruzamento por zero descendente está perto do índice 75-76, não do índice 64 esperado. A amplitude de pico é ~9801–9929, não 8000 como o resto do plano dele menciona. **Erro médio absoluto contra o seno correto: 2680 (de uma amplitude de 8000) — enorme.** Essa tabela não é `sin(2πi/128)` de jeito nenhum; parece ter sido gerada com parâmetros errados (talvez outra frequência/período, ou de outra fonte). **Precisa ser regenerada do zero, não adotada como está.**

**O que falta fazer, se o assunto continuar:**
- Gerar a fórmula CORRETA do notch (zeros em `1:-2cos(ω₀):1`, polos com raio r escolhido pra largura de banda desejada, normalizado pra ganho DC unitário), quantizar em Q15, e essa sim vira a "curva de referência" pedida no item (i).
- Responder ao item (ii): comparar o notch exato em ponto flutuante vs o notch quantizado em Q15 dos coeficientes ORIGINAIS (não dos propostos, que estão errados) pra ver se a quantização desloca o zero de forma relevante.
- Gerar uma LUT_SENO de 128 pontos de verdade (`round(8000*sin(2*pi*i/128))` pra i=0..127) e entregar como substituta da proposta errada.
- Só depois disso, retestar nos 3 chips e comparar de novo.

---

## 7. Como retomar

Se o Jhonatan trouxer esse assunto (filtro notch/ECG) numa conversa nova: **não aceitar os coeficientes nem a LUT que o Qwen propôs como corretos** — ambos falharam na minha verificação. Ofereço gerar a versão certa de cada um (código Python pronto pra rodar, usando a fórmula padrão de notch IIR 2ª ordem) antes de qualquer novo teste em hardware.

Se vier qualquer outro assunto do projeto J.N.A: usar as tabelas das seções 2, 3 e 4 como âncora do que já está fechado, e continuar aplicando o mesmo padrão — rodar código de verdade antes de confirmar qualquer alegação nova, mesmo vinda de mim mesmo em conversas anteriores.
