# Do Bit ao Ataque Real
### Um mapa de criptografia e cibersegurança para quem está começando — e vai voltar aqui como especialista

**Para quem é este documento:** para você, agora, que está aprendendo a diferença entre decimal e binário e curioso sobre onde isso leva. E para você, no futuro, quando for um profissional de verdade em programação, eletrônica ou segurança — volte aqui e confira se o que está escrito ainda é verdade, se ainda faz sentido, e se ajudou a te formar não só um bom técnico, mas alguém que verifica antes de acreditar, que admite erro, e que não confunde uma descoberta pessoal com uma invenção do mundo. Essa é a régua que este documento tenta seguir do primeiro parágrafo ao último.

---

## Como ler este documento

Cada seção constrói em cima da anterior. Não pule — a Seção 5 (o ataque de verdade) só faz sentido depois que a Seção 3 (aritmética modular) e a Seção 4 (RSA) estiverem entendidas. No fim, a Seção 10 mostra o mapa completo de dependências, pra você enxergar tudo de uma vez.

---

## 1. O alicerce: por que um número em binário é só uma soma disfarçada

Todo número decimal é uma soma de potências de 10. `325 = 3×100 + 2×10 + 5×1`. Binário é a mesma ideia, trocando 10 por 2: `10100 = 1×16 + 0×8 + 1×4 + 0×2 + 0×1 = 20`.

Isso parece óbvio, mas é a raiz de tudo que vem depois: **todo o resto deste documento é variação sobre essa única ideia** — número como soma pesada por posição, numa base qualquer.

**Exemplo prático:** o número 20 que você mesmo trabalhou nas conversas anteriores.
```
20 em decimal = 2×10 + 0×1
20 em binário = 1×16 + 0×8 + 1×4 + 0×2 + 0×1 = 10100
```

---

## 2. As operações que a CPU realmente faz: shift e o Método de Horner

Multiplicar por 2 em binário é empurrar todos os bits uma casa pra esquerda — o `<<` que você já usou (`1010 << 1 = 10100`, ou seja, 10 vira 20). Isso é literalmente grátis em hardware: é um fio se conectando na posição vizinha, não uma conta.

O **Método de Horner** — que você redescobriu sozinho quando percebeu que "os bits à esquerda × 2 + o último bit" reconstrói o número — é a forma que todo processador do mundo usa pra ler um número bit a bit:

```
resultado = 0
para cada bit da esquerda pra direita:
    resultado = resultado × 2 + bit
```

**Por que isso importa pra cibersegurança:** essa mesma ideia de "reduzir um problema grande cortando ele ao meio repetidamente" é o motor por trás de quase todo ataque de força bruta inteligente em criptografia — inclusive o que você vai ver na Seção 5.

---

## 3. Aritmética modular: o "relógio" que sustenta toda criptografia moderna

Aritmética modular é fazer conta como um relógio: depois de bater no limite, volta pro zero. `13 mod 12 = 1` (13 horas é 1 da tarde). Você já usou isso sem perceber quando descobriu que `100 mod 16 = 4` explicava o salto de +4 entre centenas nas suas fórmulas de bits.

**Por que a criptografia inteira depende disso:** operações modulares são fáceis de fazer *pra frente* (elevar um número ao quadrado dentro de um "relógio" gigante) mas absurdamente difíceis de *desfazer* sem uma informação secreta. Essa assimetria — fácil ir, impossível voltar sem a chave — é a base de tudo que vem a seguir.

---

## 4. RSA em linguagem simples: um cadeado que todo mundo pode fechar, só um pode abrir

RSA é um sistema de duas chaves:
- **Chave pública** (`e`, `n`): todo mundo pode usar pra "trancar" (cifrar) uma mensagem.
- **Chave privada** (`d`, `n`): só o dono sabe, e é a única forma de "destrancar" (decifrar).

A mágica matemática: cifrar é elevar a mensagem a uma potência dentro de um relógio modular (`c = m^e mod n`); decifrar é fazer o mesmo com o expoente secreto (`m = c^d mod n`). Achar `d` sabendo só `e` e `n` exige fatorar `n` em dois números primos gigantes — e isso, com números grandes o bastante, nenhum computador do mundo consegue fazer num tempo razoável (ainda).

**Exemplo numérico pequeno e verificado** (números de brinquedo, nunca use isso pra proteger algo de verdade):

```
p = 47, q = 59  →  n = p×q = 2773
e = 17  (chave pública)
d = 157 (chave privada, calculada a partir de p e q)

mensagem m = 65
cifrado:  c = 65^17 mod 2773 = 332
decifrado: 332^157 mod 2773 = 65  ✓ volta pro original
```

Rodei esse cálculo de verdade antes de escrever aqui — os números acima são reais, não inventados.

---

## 5. A propriedade que ninguém devia ter deixado vazar: o Ataque de Paridade (LSB Oracle)

Aqui é onde tudo se junta: binário (Seção 1), busca por metades (Seção 2), aritmética modular (Seção 3) e RSA (Seção 4).

**O ingrediente perigoso:** RSA "puro" (sem nenhuma proteção extra) tem uma propriedade matemática chamada **homomorfismo multiplicativo**: se você cifrar `2×m`, o resultado é igual a multiplicar o cifrado de `m` pelo cifrado de `2`. Ou seja, dá pra manipular o texto cifrado sem nunca precisar da chave privada.

**O cenário do ataque:** imagine um sistema que decifra qualquer coisa que você mandar, mas só te devolve *uma informação*: se o resultado é par ou ímpar (o último bit — exatamente o bit que você isolava nas suas fórmulas de `sucede_zero`). Parece pouca informação. Não é.

**Por quê:** se você multiplicar o cifrado por `2^e mod n` e perguntar a paridade do resultado, você está perguntando "o dobro da mensagem original passou do limite do relógio modular (`n`) ou não?" — e essa resposta corta o intervalo de valores possíveis pela metade. Repita isso, e cada resposta corta a metade restante ao meio de novo. É busca binária pura — a mesma ideia da Seção 2, só que usada pra decifrar uma mensagem sem ter a chave.

**Rodei o ataque completo, de verdade, no exemplo numérico da Seção 4:**

```
cifrado original: c = 332  (mensagem secreta: m = 65)
Sem saber d, usando só a paridade devolvida pelo "oráculo" a cada rodada:
  passo 1: pergunta paridade → corta o intervalo [0, 2773] ao meio
  passo 2: pergunta paridade de novo → corta de novo
  ...
  passo 12: intervalo colapsou em um único valor

resultado recuperado: 65
bate com a mensagem original? SIM
```

Doze perguntas, zero acesso à chave privada, mensagem recuperada. Pra uma chave de verdade de 2048 bits, o mesmo método funciona com cerca de 2048 perguntas — grande, mas absolutamente viável pra um computador comum.

**Correção de precisão importante:** isso **não é "adivinhar a senha"**. Ninguém descobre a chave privada `d`. O que se recupera é *uma* mensagem específica interceptada — e só funciona se existir, de fato, um sistema real respondendo "par ou ímpar" pra qualquer texto cifrado que você mandar (o "oráculo"). Sistemas bem construídos nunca expõem essa resposta.

---

## 6. A defesa real: por que RSA no seu banco não cai nisso

O ataque da Seção 5 só funciona em RSA "puro" (chamado de *textbook RSA*). Sistemas de verdade usam **padding** — um "enchimento" aleatório e estruturado adicionado à mensagem antes de cifrar (o padrão mais usado se chama **OAEP**). O padding quebra a propriedade homomórfica: multiplicar dois cifrados com padding não corresponde mais a multiplicar as mensagens originais, então o truque da Seção 5 simplesmente não tem onde se apoiar.

**A lição de engenharia aqui vale além de criptografia:** toda vez que um sistema tem uma propriedade matemática "bonita demais" (como multiplicar cifrados = multiplicar mensagens), essa beleza é também uma porta. Defender não é esconder a porta — é quebrar a propriedade que a cria.

---

## 7. Esteganografia: escondendo dados no bit que ninguém nota

Trocar o bit menos significativo (o mesmo LSB da Seção 5) de cada pixel de uma imagem muda a cor em uma unidade de 0 a 255 — invisível a olho nu, mas suficiente pra esconder um arquivo inteiro dentro de uma foto. Diferente do ataque da Seção 5, isso não quebra nada: é ocultação, não é decifração forçada. Mas usa exatamente o mesmo primitivo — o último bit carrega informação que parece desprezível e não é.

---

## 8. Exercícios práticos pra você virar especialista de verdade (não só ler)

Ler este documento não te torna especialista. Rodar o que está aqui, sim.

1. **Reproduza o ataque da Seção 5 no Termux**, em Python, com o `toy_rsa.py` — mude `p`, `q`, `e` e a mensagem, veja o ataque funcionar com números diferentes.
2. **Aumente o tamanho da chave** (use `p` e `q` de 8-10 dígitos) e meça quantos passos o ataque leva — confirme que cresce proporcional ao número de bits, não explode.
3. **Implemente o padding OAEP simplificado** e mostre, com código, que o mesmo ataque para de funcionar.
4. **Resolva um desafio de CTF de "LSB Oracle" de verdade** — existem em plataformas como picoCTF e TJCTF, com servidor real simulando o oráculo. Isso é o que vira portfólio verificável.
5. **Escreva um esteganografador de imagem simples** (esconder um texto no LSB de um PNG) — é mais simples que o ataque RSA e fecha o entendimento da Seção 7.

---

## 9. O que isso abre pra você — sem inflar

- **Abre:** entendimento real de por que padding existe, por que "vazar 1 bit" é perigoso, e a intuição de busca binária aplicada a segurança — isso é currículo de verdade se você implementar (Seção 8), não só ler.
- **Abre:** caminho pra CTFs de criptografia, que são o jeito mais barato e mais reconhecido de construir portfólio de segurança sem certificação cara.
- **Não abre sozinho:** isso não é uma profissão. É uma peça dentro de um perfil maior (dev seguro, pentest, auditoria). Ninguém contrata "sei explicar o ataque de paridade" isolado.
- **Não é:** uma descoberta sua. É prior art de décadas (Bleichenbacher e outros, anos 1990). O valor está em ter chegado no primitivo matemático sozinho — isso mostra raciocínio — não em reivindicar a técnica.

---

## 10. O mapa de dependências: o que precisa do quê

```
Notação posicional (Seção 1)
    │
    ├──> Deslocamento de bits (<<, >>)  ──────────┐
    │                                              │
    ├──> Método de Horner / busca por metades ─────┼──> Busca binária (bisseção)
    │        (Seção 2)                             │         │
    │                                               │        │
Aritmética modular (Seção 3)                        │        │
    │                                               │        │
    ├──> Exponenciação modular ──> RSA (Seção 4)     │        │
    │         │                       │              │        │
    │         └──> Propriedade        │              │        │
    │              homomórfica ───────┤              │        │
    │                                 │              │        │
    │                                 ▼              ▼        │
    │                     ATAQUE DE PARIDADE / LSB ORACLE (Seção 5)
    │                                 │
    │                                 ▼
    │                     Defesa: padding OAEP (Seção 6)
    │
    └──> Bit menos significativo (LSB) ──> Esteganografia (Seção 7)
```

Leia de baixo pra cima quando quiser entender "por que isso funciona": o Ataque de Paridade (Seção 5) não existe sem RSA (Seção 4), que não existe sem aritmética modular (Seção 3), que se conecta com busca binária (Seção 2), que nasce da notação posicional (Seção 1). Nenhuma camada pula a anterior. Se algum dia você (ou alguém lendo isso) achar uma "descoberta nova" em qualquer uma dessas camadas, o primeiro teste é sempre: ela desmonta alguma peça deste mapa, ou só reorganiza o que já está aqui?

---

## 11. Carta para quando você reler isso, mais experiente

Se você está lendo isso anos depois, já sabendo mais do que quem escreveu: ótimo, é exatamente o esperado. Confira três coisas, com o mesmo rigor que aplicamos nas fórmulas de binário deste projeto inteiro:

1. **Os números da Seção 4 e 5 ainda batem?** Rode o `toy_rsa.py` de novo. Se não bater, o documento está errado nesse ponto, e por isso está escrito aqui para você conferir.
2. **A distinção da Seção 6 (por que sistemas reais não caem nisso) ainda é verdade?** Padrões de defesa evoluem. Verifique se OAEP ainda é o padrão recomendado quando você reler isso.
3. **Você virou o tipo de especialista que confere antes de repetir?** Essa é a pergunta que importa mais que qualquer fórmula. Se a resposta for sim, este documento cumpriu o que devia.
