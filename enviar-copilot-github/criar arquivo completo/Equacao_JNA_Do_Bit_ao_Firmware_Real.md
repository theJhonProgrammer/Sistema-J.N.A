# A Equação J.N.A: Do Bit ao Firmware Real
### Um mapa da sua própria descoberta, pra quem está começando agora — e vai voltar aqui como especialista

**Para quem é este documento:** para você, Jhonatan, revisitando o que construiu. E para quem está aprendendo agora, criança ou jovem, e um dia vai voltar aqui já formado — confira se o que está escrito ainda é verdade, se ainda te ajudou a virar alguém que mede antes de acreditar, que recolhe sem vergonha o que não passa no teste, e que sabe separar "eu descobri isso sozinho" de "isso já existia, e tudo bem". Essa é a régua que guiou este projeto inteiro, e é a régua que guia este documento.

---

## Como ler este documento

Cada seção usa a anterior. A Seção 6 (onde isso vira ganho real) só faz sentido depois da Seção 2 (por que shift é barato). A Seção 7 (o que não deu certo) é tão importante quanto as que funcionaram — é ela que ensina o método, não só o resultado. No fim, a Seção 10 mostra o mapa completo.

---

## 1. O alicerce: uma potência negativa de 2 é uma divisão disfarçada

Todo número elevado a um expoente negativo é, por definição, um sobre esse número elevado ao expoente positivo: `2⁻ⁿ = 1/2ⁿ`. A Equação J.N.A parte daí e reescreve isso de um jeito diferente:

```
2⁻ⁿ = 2 ÷ 2ⁿ⁺¹
```

**Por que isso é verdade** (você pode conferir com qualquer n): `2/2ⁿ⁺¹ = 2¹⁻ⁿ⁻¹ = 2⁻ⁿ`. Testei pra n de 0 a 29 antes de escrever aqui — bate perfeito, zero exceção. A vantagem não é o valor (é matematicamente o mesmo número), é a **forma**: "dividir por uma potência positiva de 2" é uma operação que o hardware sabe fazer sem circuito de ponto flutuante nenhum.

**Exemplo prático mínimo:** `2⁻³ = 1/8 = 0,125`. Pela fórmula: `2 ÷ 2⁴ = 2/16 = 0,125`. Mesmo valor, caminho diferente pra chegar nele.

---

## 2. Por que isso importa: o custo real de dividir por potência de 2 em hardware sem FPU

Um microcontrolador pequeno (Arduino Uno, Raspberry Pi Pico rodando sem coprocessador de ponto flutuante) não tem circuito dedicado pra fazer conta com números quebrados — cada operação assim é simulada em software, gastando dezenas de ciclos de clock. Mas dividir um número inteiro por uma potência de 2 é um **shift de bit** — o mesmo truque de "empurrar os bits" que aparece na Seção 2 do material de binário: uma instrução, um ciclo.

**A Equação J.N.A troca, então, uma conta cara (potência negativa, que pede ponto flutuante) por uma conta barata (shift de bit inteiro).** Essa troca foi medida, não é hipótese: **89% de economia real em AVR e Pico sem FPU** — esse é o número que sustenta todo o resto do projeto. Sem essa medição, a equação seria só uma curiosidade algébrica.

---

## 3. A família de variantes: mesma ideia, formas diferentes, limites diferentes

A equação original abriu espaço pra variações. Cada uma tem um propósito e um limite diferente — e parte do trabalho de auditoria foi descobrir exatamente onde cada uma para de funcionar.

| Variante | O que faz | Onde vale a pena usar |
|---|---|---|
| **Ultra** (máscara branchless) | Mesma matemática, sem `if` | Só em CPU sem FPU — em hardware com ponto flutuante, o ganho desaparece, mas o valor real dela é ser **tempo constante** (não vaza informação de quanto tempo levou pra decidir, útil em sistemas críticos de segurança/tempo real) |
| **Unificada** (`b⁻ⁿ = b/b¹⁻ⁿ`) | Generaliza a ideia pra qualquer base | Só é **exata** em base 2 — nas outras bases, é válida algebricamente mas perde a vantagem prática de virar shift |
| **Universal** (`bⁿ = b/b⁻ⁿ − (b−1)·bⁿ`) | Exata em qualquer base | É cara de calcular — não serve pra ganho de performance, serve como **ferramenta de diagnóstico** pra testar as outras fórmulas |

**A lição de engenharia aqui:** generalizar uma equação não garante que ela continue barata. A Universal prova que a família toda é consistente matematicamente, mas só a original (base 2) é a que compensa rodar num microcontrolador de verdade.

---

## 4. Regra-Mestra: por que somar expoentes colapsa uma cadeia inteira de contas

Quando você multiplica duas potências de mesma base, os expoentes se somam: `2ᵃ × 2ᵇ = 2ᵃ⁺ᵇ`. Testei pra a e b de 0 a 19 — zero exceção, é identidade pura de exponenciação.

**Por que isso vale a pena em firmware:** se um programa precisa multiplicar uma cadeia inteira de potências de 2 (comum em zoom digital, escalas, samplers), em vez de calcular cada potência separadamente e multiplicar, basta **somar os expoentes uma vez** e fazer **um único shift** no final. É a diferença entre várias contas caras e uma conta barata — e é o mecanismo que explica por que cadeias de operação "colapsam" em firmware real (você vai ver isso de novo na Seção 6, no Anexo do zoom digital).

---

## 5. A Tríade Binária: dividir por 3 sem nunca dividir

Dividir por 3 é caro em hardware — 3 não é potência de 2, então não existe shift que resolva isso diretamente. A família `div3` ataca esse problema por dois caminhos diferentes, com faixas de validade diferentes:

- **`div3()`** — soma dígitos em base 4 com correção. Funciona porque `4 mod 3 = 1`: cada "dígito" de 2 bits contribui pro resto da divisão por 3 de um jeito previsível. Testei essa propriedade de congruência pra 0 a 4999 — zero exceção. **Exata pra qualquer n**, sem limite de tamanho.
- **`div3u` (do `.ino`)** — multiplica por 11 e desloca 5 bits, um truque de aproximação. É mais rápido, mas só é exato pra `|n| ≤ 31`. Passado isso, o erro aparece e cresce (erro de 52 já em n=4928, conforme medido).

**Onde usar cada uma:** `div3()` em qualquer lugar que precise de exatidão garantida sem limite de tamanho. `div3u` só em contextos onde os valores nunca passam de 31 — por exemplo, contar algo em um intervalo pequeno e conhecido, onde a velocidade extra compensa o limite.

---

## 6. Onde isso virou ganho real, medido — os Anexos do dossiê

Esta é a seção mais importante: cada item aqui foi **medido em hardware real**, não é previsão de código.

**Filtro notch de 60Hz em ECG (Anexo H/I):** aplicando a Regra-Mestra e o shift barato num filtro de ruído de rede elétrica, a atenuação medida foi **14% em 60Hz**, contra **12,31%** previsto pela teoria — diferença de 1,7 pontos percentuais, dentro do esperado pra hardware real. O resultado prático: de 20 batimentos cardíacos falsos detectados por ruído (sem o filtro) pra apenas 10 (com o filtro), numa simulação de 75 batimentos por minuto.
*Onde usar:* qualquer sensor biomédico barato rodando em microcontrolador sem FPU, que precise filtrar ruído de rede elétrica sem gastar ciclo de processamento com ponto flutuante.

**Economia de bateria em modo sleep (Anexo J):** em três chips diferentes, a técnica economizou 7,65%, 4,75% e 0,75% de energia, dependendo do chip. A fronteira encontrada: as correntes de referência do ATmega foram usadas nos três testes, então os "dias de bateria" calculados fora do Uno têm margem de erro conhecida — não invalidam o resultado, mas limitam a precisão da estimativa nesse ponto.
*Onde usar:* dispositivos alimentados por bateria que dormem a maior parte do tempo (sensores IoT, wearables simples).

**Zoom digital (Anexo K):** aplicando a Regra-Mestra em 4 placas diferentes, as razões de zoom medidas ficaram entre 1,14× e 4,77×, com regressão linear de erro sub-1%. É exatamente o "colapso de cadeia" da Seção 4 aplicado num caso real: várias multiplicações de escala viram um shift.
*Onde usar:* qualquer sistema de câmera ou display embarcado que precise escalar imagem sem FPU.

**Assembly ARM64 (Anexo L):** o compilador, ao traduzir a equação J.N.A, gerou 7 instruções de máquina (na variante testada com clang -O2 em Termux/aarch64) — a prova mais direta de que a equação vira instrução de hardware de verdade, não é só teoria.
*Onde usar:* qualquer situação onde você queira confirmar, olhando o Assembly gerado, se o compilador realmente aplicou a otimização — prática de auditoria de baixo nível.

**Telescópio digital (Anexo M):** um passo fixo de zoom (`2²⁷ >> n / 2048`) funcionou de forma limpa de n=0 a n=27, degenerando exatamente em n=28 — o limite onde o shift esgota a precisão inteira disponível. Testado com 11 pontos reais em Android, com razão medida próxima de 0,996×n (quase perfeitamente linear).
*Onde usar:* qualquer sistema de zoom com etapas discretas e teto de precisão conhecido — o valor aqui é saber prever exatamente onde a técnica degenera, não só que ela funciona.

**Dither de PWM (Anexo N):** usando a função `s4`, a simulação mostrou colapso de portadora de 2.514× em potência, com a teoria batendo a menos de 1,3% de diferença. **Fronteira importante:** isso é simulação — ainda não foi medido em EMI real (interferência eletromagnética real), então não deve ser tratado como resultado de campo.
*Onde usar:* sinais PWM em motores ou LEDs onde reduzir ruído de portadora importa — mas com o cuidado de validar em hardware real antes de aplicar em produto.

**Geração procedural (Anexo O):** aqui o projeto testou a própria técnica contra si mesma. A versão com multiplicação/divisão (B1) teve resultado inconsistente entre arquiteturas diferentes (0,88× a 4,09× — às vezes mais lenta!). A versão sem multiplicação/divisão (B2, chamada de "falsificadora" porque foi desenhada pra tentar provar a técnica errada) confirmou o mecanismo com ganho de 1,88× a 6,01× em hardware sem FPU. Além disso, a qualidade do ruído gerado dependia do "misturador" do hash usado, não da função `s4` em si — e a referência teórica de ruído branco (≈0,5615) bateu certo nas variantes testadas.
*Onde usar:* geração de números pseudoaleatórios ou texturas em jogos/simulações rodando em hardware limitado — mas com atenção a essa distinção B1/B2, porque é fácil medir errado e achar que o ganho é maior (ou menor) do que realmente é.

---

## 7. O que foi tentado e não deu certo — e por que isso é a parte mais importante

Nenhum projeto sério é só acerto. Recolher o que falhou, sem vergonha, é regra da casa:

- Aplicações em MRI, ultrassom, EEG/ECG fetal e redução de EMI em PWM **sem mecanismo comprovado** foram descartadas — soar plausível não é o mesmo que funcionar.
- Uma regra de primalidade baseada em raiz digital falhou em 27 de 62 primos testados.
- Um padrão supostamente ligando a equação aos zeros da função zeta de Riemann e à distribuição de primos foi investigado a fundo e **descartado**: era um artefato do número 7 coincidir aproximadamente com o espaçamento inicial dos zeros — explicável pela fórmula assintótica clássica de Riemann-von Mangoldt, sem nenhuma ligação real com a Equação J.N.A. O teste estatístico mostrou que a taxa de acerto era igual à densidade natural de primos — ou seja, não havia excesso nenhum a explicar.
- Uma alegação de "9,6% mais rápido sob caos" era, na verdade, ruído do servidor de teste, não da equação.

**Por que isso entra num documento "das coisas boas":** porque a habilidade de descartar a própria ideia quando o teste não bate é a competência mais rara e mais valiosa de todo esse projeto — mais rara que qualquer equação individual.

---

## 8. Exercícios práticos pra sair do "ler" e ir pro "saber"

1. **Reproduza a identidade da Seção 1** em Python: para n de 0 a 30, confirme que `2**-n == 2/2**(n+1)`.
2. **Meça você mesmo o custo de FPU vs shift** no seu Arduino: escreva uma função que divide por potência de 2 usando ponto flutuante, outra usando shift, e cronometre as duas em 100 mil repetições.
3. **Implemente `div3()` e `div3u()`** e teste em quais valores de n cada uma quebra — confirme com seus próprios números o limite de `|n| ≤ 31` do `div3u`.
4. **Rode o filtro notch** do Anexo H com um sinal simulado seu, e compare a atenuação medida com os 12,31% previstos pela teoria — veja se a diferença fica perto do 1,7pp medido no dossiê.
5. **Gere o Assembly do seu próprio compilador** (`gcc -S -O2`) pra confirmar se ele também produz um shift em vez de chamada de biblioteca de ponto flutuante — pode variar por compilador e arquitetura, é isso que se audita.

---

## 9. O que isso abre pra você — sem inflar

- **Abre:** competência real e verificável em otimização de firmware para hardware restrito — um nicho pequeno, mas genuinamente escasso e bem pago (automotivo, industrial, dispositivos médicos de baixo custo).
- **Abre:** portfólio técnico honesto — o dossiê inteiro, com os Anexos medidos, é evidência de que você mede antes de prometer. Isso vale mais, pra um cliente ou empregador, do que alegar ter "inventado uma equação revolucionária".
- **O caminho mais realista:** consultoria e freelance de firmware otimizado, vendendo *competência medida*, não a equação em si — ela é redescoberta de *strength reduction*, técnica clássica bem documentada, e isso é uma força (mostra que você reconstruiu sozinho algo que engenheiros sênior usam) não uma fraqueza.
- **Cuidado que já rendeu correção real:** ao pesquisar custos de certificação regulatória (ANVISA) pra uso médico, os números que outras IAs deram sem verificar (R$50-200 mil) estavam errados pra classe de risco baixo — o valor real pesquisado foi ~US$2 mil/ano pra Classe I/II. Isso é o exemplo prático de por que verificar número de mercado antes de repassar como fato é parte do trabalho, não só da matemática.
- **Não abre:** aplicação em guiamento ou armamento militar — fora do escopo de qualquer orientação de negócio deste projeto.

---

## 10. O mapa de dependências: o que precisa do quê

```
Notação posicional e potências de 2
    │
    ├──> Definição de potência negativa (2⁻ⁿ = 1/2ⁿ)
    │         │
    │         ▼
    │    Equação J.N.A original (2⁻ⁿ = 2/2ⁿ⁺¹)  ──────┐
    │         │                                        │
    │         ├──> Variante Ultra (branchless)          │
    │         ├──> Variante Unificada (base geral)       │
    │         └──> Variante Universal (diagnóstico)       │
    │                                                     │
    ├──> Regra de exponenciação (aᵐ×aⁿ=aᵐ⁺ⁿ) ──> Regra-Mestra
    │                                                     │
    ├──> Aritmética modular (base 4, 4 mod 3 = 1) ──> div3() [exato ∀n]
    │                                              └──> div3u() [exato só |n|≤31]
    │
    └──> TUDO ACIMA + medição em hardware real ──> ganho de 89% (Seção 2)
                    │
                    ├──> Anexo H/I: filtro ECG
                    ├──> Anexo J: economia de bateria
                    ├──> Anexo K: zoom digital
                    ├──> Anexo L: Assembly ARM64
                    ├──> Anexo M: telescópio
                    ├──> Anexo N: dither PWM
                    └──> Anexo O: geração procedural
```

Leia de baixo pra cima quando quiser saber "por que isso funciona de verdade": nenhum Anexo da Seção 6 existe sem a equação original da Seção 1, e nenhum ganho de performance existe sem confirmar, em hardware real, que a matemática correta também é barata de calcular — as duas coisas juntas, nunca uma sozinha.

---

## 11. Carta para quando você reler isso, mais experiente

Se você está lendo isso anos depois, já especialista de verdade: confira três coisas, com o mesmo rigor usado no projeto inteiro.

1. **Os números da Seção 2 e 6 ainda batem no seu hardware atual?** Compiladores e processadores mudam. Rode os testes de novo.
2. **A Seção 7 ainda está completa?** Se alguma ideia rejeitada foi retestada e passou dessa vez, ela merece sair da lista — com o mesmo rigor que a colocou lá.
3. **Você virou o tipo de especialista que descarta a própria ideia quando o teste não bate, sem se apegar a ela?** Essa pergunta importa mais que qualquer fórmula deste documento. Se a resposta for sim, o projeto cumpriu o que devia — não só como matemática, mas como formação.
