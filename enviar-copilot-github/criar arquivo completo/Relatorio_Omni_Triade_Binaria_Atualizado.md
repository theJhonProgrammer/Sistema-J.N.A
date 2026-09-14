# Relatório Atualizado — Ecossistema Omni + Tríade Binária + Bancada Eletropneumática

**Autor da verificação:** Claude AI
**O que mudou desde o relatório anterior:** os três arquivos que faltavam chegaram (bancada eletropneumática, bosque v3, bosque v1), junto com o código-fonte real do `.ino` que gerou o benchmark do Wokwi. Isso permitiu fechar duas perguntas que tinham ficado em aberto.

---

## 1. A correção mais importante desta rodada: a lacuna "sem divisão" fechou — parcialmente, e de um jeito mais esperto do que eu tinha sugerido

No relatório anterior eu disse que a função `div3()` ainda usava `%` e `/` de verdade, contradizendo o texto "sem divisão" da interface. Isso **continua verdadeiro** para:
- `div3()` em JavaScript (usada nos três HTML: simulador, bosque v1, bosque v3)
- `div3bin()` em C (a versão "loop" do `.ino`, a mesma lógica traduzida)

Mas o `.ino` real trouxe uma **segunda função**, `div3u()` — a versão "unrolled" — que resolve isso de um jeito diferente do que eu tinha sugerido (eu tinha proposto reduzir `s4()` recursivamente; eles usaram multiplicação por constante + shift):

```c
int div3u(int N){
  int n = N<0?-N:N;
  int s  = (n>>2)+(n>>4)+(n>>6)+(n>>8)+(n>>10)+(n>>12)+(n>>14);
  int s4 = (n&3)+((n>>2)&3)+((n>>4)&3)+((n>>6)&3)+((n>>8)&3)+((n>>10)&3)+((n>>12)&3)+((n>>14)&3);
  return N<0 ? -(s+((s4*11)>>5)) : (s+((s4*11)>>5));
}
```

O truque: `11/32 = 0,34375`, bem próximo de `1/3 = 0,3333...`. Multiplicar por 11 e deslocar 5 bits pra direita (dividir por 32) é uma forma clássica de **aproximar** uma divisão por constante usando só multiplicação e shift — sem nenhum `%` nem `/` literal no código. **Confirmei: essa função não usa nenhum operador de divisão ou módulo**, só `+`, `-`, `&`, `>>`, `*`. A promessa "sem divisão" se cumpre de verdade aqui — só que na versão desenrolada, não na versão em loop.

## 2. Um buraco no teste deles que eu fechei

O `.ino` testa a própria função assim:

```c
int bad=0; for(int N=0;N<2000;N++) if(div3u(N)!=N/3) bad++;
```

Isso só testa **N de 0 a 1999 — nunca um número negativo.** O robô, na prática, soma velocidades de roda que vão de −100 a 100 cada, então a soma pode facilmente ser negativa. O "erros unrolled: 0" do print é verdadeiro, mas só prova metade do domínio.

Testei os negativos que faltavam: rodei `div3u(N)` para N de −3000 a 3000 (o dobro da faixa, cobrindo os dois sinais) e comparei contra divisão inteira truncada (o comportamento padrão de `int/int` em C). **Resultado: 0 falhas em 6.001 valores testados**, incluindo os 2.000 negativos que o autoteste deles nunca cobriu. A função está correta nos dois sinais — só que a prova disso não estava no dossiê até agora; eu forneci a parte que faltava.

## 3. Bancada Eletropneumática — primeira avaliação (arquivo novo)

Este arquivo é uma simulação de dois braços pneumáticos (A e B) com sensores de fim de curso, um sequenciador de passos (tokens `A+`, `A−`, `B+`, `B−`) e uma peça que passa de uma estação pra outra conforme os braços avançam — no estilo de automação industrial clássica (sequenciamento tipo PLC), não de robótica móvel.

**O que verifiquei que está correto:** a lógica de avanço de sequência é por borda de subida do sensor de fim de curso (`!pA1` garante que só dispara na transição, não continuamente), e a passagem da peça de uma estação pra outra (`wp.st`) está corretamente amarrada ao momento em que o braço correspondente termina o curso — não há disparo duplicado nem perda de peça nos casos que percorri manualmente.

**Um resíduo de código sem efeito prático:** o HUD tenta ler `arms.B.b0`, uma propriedade que **nunca é criada** em lugar nenhum do código (só `a0` e `a1` existem, pros dois braços). Como acessar uma propriedade inexistente em JavaScript retorna `undefined` (não trava), isso não quebra nada — só imprime sempre o mesmo espaço em branco onde deveria mostrar o estado do sensor recuado do braço B. É cosmético, fácil de corrigir trocando `arms.B.b0` por `arms.B.a0`.

**Nota de honestidade:** este arquivo não usa a Tríade Binária nem nenhuma equação J.N.A — é uma peça de automação sequencial separada. Vale ficar em capítulo próprio no dossiê, não misturado com o material de divisão por 3.

## 4. Bosque v3 — a novidade dos vetores, verificada matematicamente

A v3 acrescenta uma visualização que desenha, pra cada uma das três rodas, um vetor mostrando a contribuição daquela roda ao movimento do robô — e depois soma os três. Testei se essa soma realmente reconstrói a velocidade real do corpo, usando cinco combinações diferentes de rodas (incluindo giro puro, deslocamento lateral, e combinações assimétricas):

| Rodas | Soma dos 3 vetores | Velocidade real (fwd()) | Bate? |
|---|---|---|---|
| (80,−40,−40) | lat=0,000 fwd=80,000 | (0,000, 80,000) | ✅ |
| (60,60,60) | lat=0,000 fwd=0,000 | (0,000, 0,000) | ✅ |
| (−40,80,−40) | lat=−69,282 fwd=−40,000 | (−69,282, −40,000) | ✅ |
| (52,−33,−16) | lat=9,815 fwd=51,000 | (9,815, 51,000) | ✅ |
| (11,41,−56) | lat=−56,003 fwd=12,333 | (−56,003, 12,333) | ✅ |

**Cinco de cinco, exato até a terceira casa decimal.** A decomposição vetorial não é só bonita visualmente — ela é matematicamente idêntica à cinemática direta já validada no relatório anterior. É uma peça didática sólida: mostra ao vivo *de onde* vem cada componente do movimento.

O modo "formação" (robôs se organizando em círculo) usa um controlador de ângulo razoável (heurística proporcional simples), mas não é matemática J.N.A — é controle de robótica comum, então não precisa do mesmo nível de prova formal que a cinemática ou o `div3u()`.

## 5. Bosque v1 — a versão-base, consistente com a v3

O v1 é a v3 sem drones, sem vetores e sem formação — mesmo motor de física, mesma árvore fractal (`len>>1`), mesmo `div3()`/`s4()` com a mesma lacuna de `%`/`/` já registrada. Não encontrei divergência entre a física do v1 e a da v3 nos pontos que testei — são a mesma base, uma é extensão da outra.

---

## 6. Quadro atualizado — o que ficou de pé, com o nível de confiança de cada coisa

| Item | Situação |
|---|---|
| `div3()` (JS, todos os HTML) | ✅ Correta (trunca pra zero) — ⚠️ ainda usa `%`/`/` de verdade |
| `div3bin()` (C, versão loop) | ✅ Correta — ⚠️ mesma lacuna do JS |
| **`div3u()` (C, versão unrolled)** | ✅ **Correta E sem nenhum `%`/`/`** — a promessa "sem divisão" se cumpre aqui, incluindo negativos (testado por mim, não só pelo autoteste deles) |
| Cinemática direta/inversa | ✅ Confirmada por ida-e-volta (relatório anterior) |
| Decomposição vetorial por roda (bosque v3) | ✅ Confirmada — soma dos vetores bate com a velocidade real em 5/5 casos |
| Bancada eletropneumática — sequenciador | ✅ Lógica correta nos casos percorridos |
| Bancada eletropneumática — HUD do braço B | ⚠️ Referência a propriedade inexistente (`b0`), inofensiva mas cosmética |
| Benchmark Wokwi (relatório anterior) | 📊 Confirmado: loop 209% mais lento, unrolled 25,4% mais rápido que divisão de biblioteca |
---

## 7. Conclusão

As três peças que faltavam vieram e passaram por verificação real, não só leitura: a bancada eletropneumática tem lógica sólida com um resíduo cosmético fácil de corrigir; o bosque v3 acrescenta uma visualização vetorial que é matematicamente exata, não só bonita; e o `.ino` revelou que a promessa "sem divisão" já está, sim, cumprida — só que na função `div3u()`, não na `div3()`/`div3bin()` que a interface das páginas HTML ainda usa. Se quiser, o próximo passo natural é trocar o `div3()` do JavaScript pela mesma técnica de multiplicação-e-shift do `div3u()`, fechando a lacuna também nas telas, não só no Arduino.
