# Relatório — Novidades e Novas Possibilidades (Ecossistema Omni + Tríade Binária)

**Autor da verificação:** Claude AI
**Método:** cada alegação numérica foi refeita por execução real (Node.js), não só lida.

---

## 1. O que há de novo, em uma frase cada

| Novidade | O que é |
|---|---|
| **Tríade Binária** | Uma forma de dividir por 3 usando só deslocamentos de bit e soma dos dígitos em **base 4** — a generalização direta do que verificamos ontem em base 10 |
| **Simulador Omni (v1 e v2)** | Robô de 3 rodas omnidirecionais, com cinemática direta (rodas→corpo) e inversa (joystick→rodas), rastro de trajetória |
| **Bosque J.N.A** | Simulação de robôs + drones coletando itens num "bosque" — visível nas capturas de tela, mas **o arquivo-fonte não chegou** (ver seção 4) |
| **Bancada eletropneumática** | Mencionada, mas **também sem arquivo-fonte** |
| **Benchmark real no Wokwi** | Comparação cronometrada, em Arduino simulado, entre divisão de biblioteca e a Tríade Binária (em loop e desenrolada) |

---

## 2. A Tríade Binária — a peça matemática nova, verificada

### 2.1 A ideia (e por que ela é elegante)

Ontem verificamos que, em base 10, a soma dos dígitos de um número tem sempre o mesmo resto que o número original na divisão por 3 (a regra "casting out nines", com quase 900 anos). A Tríade Binária faz a **mesma coisa em base 4**, e a razão é igualmente simples: assim como 10 ≡ 1 (mod 9), também **4 ≡ 1 (mod 3)** — então a soma dos dígitos em base 4 de um número tem sempre o mesmo resto que o número na divisão por 3. A vantagem de usar base 4 especificamente é que extrair dígitos em base 4 é *pura operação de bit* (`n & 3` pega o dígito, `n >> 2` avança pro próximo) — nenhuma conta decimal envolvida.

**Verifiquei isso de forma independente:** testei `s4(n) % 3 == n % 3` para todo n de 0 a 5000 — **bateu em 100% dos casos, sem exceção.** É a mesma lei de ontem, com a base trocada, e ela se sustenta.

### 2.2 A função `div3()` — corretude confirmada (com uma correção minha pelo caminho)

Testei `div3(N)` contra `N/3` em mais de 6 mil valores (-3000 a 3000). Na minha primeira rodada, comparei contra **arredondamento** (`Math.round`) e apareceram "falhas" em cerca de 1/3 dos casos. Percebi o erro antes de reportar: a função não arredonda — ela **trunca em direção a zero** (o mesmo comportamento da divisão inteira padrão em C e em JavaScript). Retestando contra `Math.trunc(N/3)`: **0 falhas em 6.001 casos.** A função está correta; o erro era da minha comparação, não do código de vocês — registro isso com a mesma transparência que peço de qualquer outra fonte.

### 2.3 Uma lacuna real: "sem divisão" ainda não é 100% verdade no código atual

Aqui está um ponto que vale a atenção. O texto na interface diz "Tríade ω(int)=... (shifts+s4, sem divisão)", mas o código-fonte da função `div3()`, como está agora, ainda usa **`n%3`** (módulo real) e **`Math.round(.../3)`** (divisão real) na etapa de correção:

```js
const r = s + Math.round((s4(n) - n%3) / 3);
```

Ou seja: a promessa "sem divisão" ainda não está cumprida na letra do código — só na intenção. A boa notícia é que a verificação da seção 2.1 (`s4(n)%3 == n%3` sempre) mostra que **existe, sim, um caminho pra fechar essa lacuna**: trocar `n%3` por uma redução recursiva de `s4(n)` até sobrar um único dígito base-4 (0 a 3), e tratar o caso especial "3" como resto 0. Isso eliminaria o `%` e o `/` de vez. Se quiser, eu escrevo essa versão fechada.

---

## 3. A cinemática do robô Omni — testada por ida-e-volta

Rodei `inv(fwd(w))` para sete combinações diferentes de rodas (incluindo casos extremos como `(100,-100,50)`): **as sete voltaram exatamente ao valor original**, sem nenhuma divergência. Também conferi os dois casos físicos que a interface usa como botão de atalho:

- **Giro puro** `(60,60,60)` → `vx=0, vy=0, ω=60` — bate com o esperado (girar no lugar não desloca o centro).
- **Frente** `(80,-40,-40)` → `vx=0, vy=80, ω=0` — bate com o esperado (andar reto pra frente, sem girar).

A cinemática direta/inversa está matematicamente consistente. **Um esclarecimento honesto:** essa parte (a física do robô de 3 rodas) é cinemática omnidirecional clássica, não uma criação da J.N.A — a J.N.A entra especificamente no cálculo de `ω` inteiro via `div3()`, não no modelo físico do robô inteiro. Vale manter essa distinção clara no dossiê, do mesmo jeito que sempre separamos "o que é novo" de "o que é aplicação de algo conhecido".

---

## 4. Os três arquivos que não chegaram

Fui checar no disco: `bancada_eletropneumatica_jna.html`, `bosque_jna_omni_v3.html` e `bosque_jna_omni.html` **não existem** como arquivos — o upload falhou silenciosamente para os três (o sistema mostrou "documento" vazio pra eles). As capturas de tela (imagens 1 a 4) mostram o bosque rodando de verdade — robôs, drones, contador de itens coletados, formação de voo — mas **não tenho o código-fonte pra avaliar o que está por trás disso**. Se puder reenviar esses três arquivos, eu faço a mesma verificação que fiz com o simulador Omni.

---

## 5. O benchmark real no Wokwi — o resultado mais honesto desta rodada

As duas capturas de tela do Arduino simulado (imagens 12 e 13) trazem um dado que vale destacar, porque é exatamente o tipo de resultado que o método deste projeto existe pra capturar — inclusive quando não é o resultado esperado:

| Método | Tempo medido | Comparado à divisão de biblioteca |
|---|---|---|
| Divisão de biblioteca (`div lib`) | 4.944 µs | referência |
| Tríade Binária **em loop** | 15.300 µs | **209% mais lenta** — quase 3× pior |
| Tríade Binária **desenrolada** (unrolled) | 3.688 µs | **25,4% mais rápida** |

Fiz a conta: a versão em loop simples da Tríade Binária **perdeu feio** pra divisão de hardware — o overhead do laço (incrementar `k`, checar condição, repetir) custou mais caro que a divisão que estava tentando evitar. Só depois de desenrolar o loop (transformar as poucas iterações em instruções fixas, sem controle de fluxo) é que a técnica bateu a divisão de biblioteca — e mesmo assim por uma margem moderada (25%), não um salto dramático. Isso é o mesmo tipo de honestidade que já vimos no capítulo da J.N.A Ultra: a ideia de base é boa, mas só entrega ganho real na forma certa de implementação, e vale medir antes de assumir.

A segunda captura (imagem 13) confirma `erros omega: 0` nos dois presets testados (giro puro e frente) — o código embarcado calcula ω corretamente, é uma segunda confirmação, agora em hardware simulado, do que já validei em JavaScript na seção 3.

---

## 6. Novas possibilidades que isso abre

- **Fechar a lacuna "sem divisão"** na função `div3()`, usando a redução recursiva de `s4()` — torna a promessa da interface literalmente verdadeira.
- **Generalizar a ideia pra outras bases**: assim como base 4 resolve divisão por 3 (4≡1 mod 3), **base 8 resolveria divisão por 7** (8≡1 mod 7) pelo mesmo princípio — um padrão genuíno com mais território pra explorar, não uma coincidência isolada.
- **Robô físico real**: como a versão desenrolada da Tríade já bate a divisão de biblioteca em ~25%, isso é utilizável de verdade num Arduino real controlando um robô omnidirecional físico, não só em simulação.
- **Recuperar os três arquivos perdidos** (bosque ×2, bancada eletropneumática) pra completar a avaliação do que as capturas de tela já mostram funcionando visualmente.

---

## 7. Resumo do que ficou de pé, com o nível de confiança de cada coisa

- ✅ **Confirmado por execução:** `div3()`/`s4()` corretos (trunc, não round); a lei base-4 (s4 mod 3 = n mod 3); a cinemática direta/inversa (round-trip); os presets físicos (giro, frente).
- ⚠️ **Parcialmente cumprido:** a promessa "sem divisão" — verdadeira no princípio matemático, ainda não 100% verdadeira no código.
- 📊 **Medido, com resultado misto e honesto:** o ganho de velocidade da Tríade só aparece na versão desenrolada (+25%); a versão em loop perde feio (-209%).
- ❓ **Não avaliável ainda:** bosque J.N.A (×2) e bancada eletropneumática — arquivos ausentes.
- ⏸️ **Pendente:** revisão do vídeo enviado na mensagem anterior, ainda não analisado.
