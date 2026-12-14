# 07 · Unificação — sistema ou coleção?

## O fio único: cortar em potência de 2
Quase tudo no repo é o mesmo operador com roupas diferentes:
- **Número**: prefixo×2^k+cauda; magnitude+cauda é expoente/mantissa.
- **Divisão**: blocos base 2^w somados resolvem módulo 2^w−1 (divNu).
- **Texto**: Pack6 corta o fluxo em fatias de 6 bits; JCTM corta 10 bits em [5|1|4].
- **Imagem**: Bayer/s4 cortam o plano em limiares ordenados por bits.
- **Contexto de IA**: Lazy RAG corta o acervo em índice+conteúdo sob demanda.
- **Ensino**: dupla voz corta o capítulo em intuição+rigor; camadas cortam o
  sistema em dependências.
- **Método**: auditoria corta alegação em fato/relato/hipótese.
Hipótese nossa: essa é a assinatura real do projeto — não uma equação, um
gesto de decomposição com fronteira declarada. Onde a fronteira é declarada
(limite, prior art, o que não prova), o trabalho é forte; onde não é
(89%→energia, analógico médico, licenciamento), ele quebra. A unificação,
portanto, já existe implicitamente; falta escrevê-la como tese com as travas.

## Colaboração proposta entre as peças (concreta, para o mini robô)
1. Telemetria do robô em JCTM [5|1|4] sobre J.N.A-Comm corrigido (divisor
   resistivo, ACK/retry, versão no frame) — os dois protocolos viram um.
2. Display decimal via double dabble sequencial (medido dez/2026: 94 LUTs
   em FPGA; em MCU, a fórmula de custo) e divisões por 3/7 via divNu onde
   o divisor for Mersenne de verdade.
3. Sensores em ponto fixo Qm com janela declarada; dither s4 só onde estética
   basta, Bayer onde espalhamento importa.
4. Ensino do robô na dupla voz + missões avaliáveis uma por vez — fecha o
   buraco pedagógico identificado no relatório 05.
5. Cada número novo entra pelo Método da Casa: protocolo, baseline justo,
   retratação se cair. O ledger nov/dez já é esse formato.

## O que não unifica
Criptografia de brinquedo, fractais, fluidos e galeria de beleza são
exhibits laterais — bons como motivação, não como sistema. Forçar tudo numa
teoria única repetiria o erro da analogia promovida a mecanismo.
