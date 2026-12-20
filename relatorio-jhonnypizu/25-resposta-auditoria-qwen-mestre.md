# Resposta à auditoria do Qwen-Mestre (2026-12-15)

Auditoria recebida via Jhonatan em 2026-12-15 04:18 -03 sobre o
relatório 23. Pontos aceitos e medidos na hora onde dava; o que exige
simulador ficou pendente de aprovação de instalação.

## Correções medidas nesta rodada (avr-gcc 7.3.0, -Os, ATmega328P)

### Q8.8: coeficiente declarado e degrau medido
O alfa usado foi 26/256 = 0,1015625 (+1,56% sobre 0,1), não declarado
antes — falha nossa, corrigida aqui. Degrau 0→5 V, 200 passos, contra
float: **erro máximo 0,0300 V**, valor final Q8.8 4,9844 V contra
5,0000 V do float (a quantização do estado segura o último LSB).
Regra "menor Qm" passa a incluir coeficiente e transitório.

Baseline ADC inteiro (código 0..1023, `y += (x−y)>>3`, saída em
código, alfa 1/8): **188 B de flash** — ganha de Q8.8 (604 B corrigido; 560 B era o número com bug de cast, ver `m-q412/`) e de
float (1200 B) quando a saída não precisa ser tensão. Declarado:
para controle em código, ADC inteiro é o baseline a bater; Q8.8 é
para quando a saída é tensão física.

### divNu por divisor: o pacote escondia o resultado
Medido um divisor por programa (não o pacote de três):

```
div_255  text 210   const_255  text 216
div_127  text 244   const_127  text 216
div_1023 text 200   const_1023 text 216
```

**div255 e div1023 ganham do compilador em flash** (210 e 200 contra
216); div127 perde (244). O veredito "não entra" era do pacote, não
da peça. Correção registrada: div255/div1023 entram pelo critério
flash marginal; div127 continua fora até ciclos. E declarado como o
Qwen pediu: divNu não substitui divisor variável, só divide por
2^w−1.

### Baseline de confiabilidade (raw + CRC + COBS)
```
raw_crc       text 400   (texto 19 chars + CRC-8 + COBS)
Pack6+CRC+COBS text 648  (peça 3)
jctm_raw_crc  text 400   (3 bytes crus + CRC-8/MAXIM + COBS)
JCTM completo text 474   (peça 4)
```
Contra o baseline confiável, Pack6 custa +248 B e JCTM +74 B de
flash. O que compram sobre raw+CRC: Pack6, 25% menos bytes no fio em
texto longo e rejeição de fora-da-faixa; JCTM, frame de 4 bytes
contra 6 do raw+CRC (payload 4 + COBS + delimitador) e campos com
fronteira declarada. Em mensagem curta e canal limpo, raw+CRC é o
baseline certo e ganha em flash — declarado.

### Double dabble × ultoa+pad
`ultoa` + preenchimento de zeros para largura fixa: **416 B** —
maior que o double dabble (378 B). O baseline de largura fixa não
derruba o DD em flash; sprintf continua inflado como baseline
standalone e o custo incremental dele não foi medido (declarado).

## Aceito sem medição nova (vai para as próximas missões)

- **Ciclos ausentes**: nenhuma peça aposenta/promove por
  determinismo sem medir. M-CICLOS pede simavr (candidato
  1.6+dfsg-3build2 no noble/universe) ou Timer1 em placa.
  Instalação aguarda aprovação de Jhonatan.
- **M-INTERFACE**: sintetizar display paralelo × SPI × serial
  mínimo, medindo LUT/FF e tempo de Uno por transação.
- **M-BIST**: golden direto × monitor quando coeficientes são
  conhecidos; monitor é descoberta/diagnóstico, declarado.
- **M-PROTOCOLO**: B3/B4/B5/A11 antes de placa, com teste de teto,
  teto+1, truncado e boot 0xFF.
- **M-ISA**: congelar só depois de M-CICLOS; nada de instrução
  nativa sem bancada. Conjunto mínimo proposto pelo Qwen aceito
  como ponto de partida, não como decisão.
- **Placa real**: ordem elétrica/reset → CDC/SPI → buffers →
  analógico → memória/interrupts. Divisor é necessário, não
  suficiente. J.N.A-Comm bloqueado até M-PROTOCOLO.

> [Carimbo 2026-12-20] Flash do divNu condicionado: isolado ganha 4/14 B; dois divisores juntos perdem 16 B (rotina __udivmodhi4 compartilhada). Ver fase1-divnu/incremental/.
