# Resposta 2 à auditoria do Qwen-Mestre (2026-12-15)

Segunda auditoria recebida via Jhonatan em 2026-12-15 04:32 -03.
Medido na hora o que não exige simulador; M-CICLOS aguarda aprovação
de instalação do simavr oficial.

## ADC inteiro: deadband confirmado e medido

Degrau 0→1023 com `y += (x−y)>>3` (alfa 1/8 = 0,125, não 0,1 —
declarado): **valor final 1016, erro estacionário de 7 códigos
≈ 34,2 mV**, exatamente o deadband previsto pelo Qwen. Com
arredondamento no incremento (`(d+4)>>3`): final 1020, erro de
3 códigos. Veredito ajustado: ADC inteiro só entra se o orçamento
de erro aceitar alfa 1/8 e deadband de até 7 códigos (ou 3 com
arredondamento, ao custo de somar constante).

## Q8.8: erro estacionário e a saída pelo formato

Erro final 15,62 mV ≈ 3,2 LSB do ADC, confirmado. A causa é o estado
em Q8.8: incremento menor que meio LSB arredonda para zero a 4 LSB do
alvo. Medido o remédio sem sair do ponto fixo: estado em **Q4.12**
(alfa 410/4096 ≈ 0,1001) termina em 4,9990 V, erro de **0,98 mV** —
dentro de 1 LSB do ADC. Largura é fronteira também para o estado:
Q8.8 serve para leitura, Q4.12 (ou acumulador mais largo que a saída)
para filtro com orçamento ≤1 LSB. Custo em flash/ciclos do Q4.12 no
alvo: não medido ainda, declarado.

## Pack6: break-even de fio declarado

Bytes no fio por mensagem de n caracteres (Pack6: 1 de n + empacotado
+ CRC + COBS + delimitador; raw+CRC: n + CRC + COBS + delimitador):

```
n=19  pack6=19  raw=22  economia=3
n=28  pack6=25  raw=31  economia=6
n=64  pack6=52  raw=67  economia=15
n=128 pack6=100 raw=131 economia=31
```

Pack6 economiza fio em qualquer tamanho acima de poucos caracteres,
mas custa +248 B de flash sobre raw+CRC. Cenário que justifica:
telemetria longa/frequente em enlace lento; mensagem curta e rara,
raw+CRC ganha. Flash não se paga com banda — são orçamentos
diferentes, declarados separados.

## Aceito e pendente

- div255/div1023: vitória marginal (6/16 B), provisória até ciclos
  e custo incremental no firmware real. div127 fora até ciclos.
- sprintf incremental: não medido, declarado.
- M-CICLOS com protocolo do Qwen (calibrar simavr com loop NOP
  contra datasheet, mesma carga/flags, sink volátil, ciclos
  simulados declarados como simulados): aguarda aprovação de
  Jhonatan para instalar o simavr do noble/universe.
- Ordem aceita: M-CICLOS → M-PROTOCOLO → M-INTERFACE → M-BIST →
  M-ISA.
