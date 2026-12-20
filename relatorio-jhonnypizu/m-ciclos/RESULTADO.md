# M-CICLOS — ciclos simulados com simavr (2026-12-15)

Instalação aprovada por Jhonatan em 2026-12-15 04:34 -03: simavr
1.6+dfsg-3build2 + libsimavr2, só noble/universe oficial, com
quarentena de fontes terceiras. Protocolo do Qwen-Mestre: calibrar
antes de medir, mesma carga/flags, sink volátil, **ciclos simulados,
não silício**.

Método (`bench_ciclos.c`): Timer1 prescaler 1 + overflow = contador
de 32 bits; cada carga roda 1000× com entrada variando; saída UART.
Calibração: 1000 NOPs desenrolados + laço de 100 = **1409 ciclos**
(1000 do NOP a 1 ciclo + ~4/laco), confere com o datasheet.
Laço vazio: 11017 ciclos/1000 iterações ≈ 11 ciclos de overhead por
iteração, subtraídos na coluna líquida.

## Saída bruta (ciclos totais / 1000 iterações)

```
calib_1000nop_mais_laco 1409
laco_vazio 11017
q8_filtro 343425
float_filtro 1265482
adc_int_filtro 31019
div255_divnu 24735
div255_const 213576
div127_divnu 49017
div127_const 214068
div1023_divnu 28999
div1023_const 212580
dd_u32 11025481
ultoa 3222659
ultoa_pad 3403422
pack6_frame 4654957
raw_crc_frame 2183369
```

## Líquido por iteração (total/1000 − 11 de overhead)

| carga | ciclos/iteração |
|---|---:|
| ADC inteiro (alfa 1/8) | ~20 |
| Q8.8 filtro | ~714 (corrigido; ~332 era o bug de cast — ver correção no fim) |
| float filtro | ~1254 |
| div255 divNu × const | **~14 × ~203** |
| div127 divNu × const | **~38 × ~203** |
| div1023 divNu × const | **~18 × ~202** |
| double dabble u32 | ~11014 |
| ultoa / ultoa+pad | ~3212 / ~3392 |
| Pack6 frame / raw+CRC frame | ~4644 / ~2172 |

## Vereditos que mudam

1. **divNu ganha em ciclos de lavada, inclusive o div127.** A
   multiplicação mágica do compilador é 32 bits e custa ~203
   ciclos/chamada no ATmega; divNu por shifts/somas custa 14–38.
   div255/div1023 ganham flash marginal **e** ciclos: entram.
   div127 perde flash (244 × 216 B) mas ganha 5× em ciclos: entra
   onde ciclo importa, declarado o preço em flash.
2. **Q8.8 ganha do float também em ciclos** (~714 × ~1254, 1,76×;
   o 332 × 1254, 3,8× original era artefato do bug de cast).
   ADC inteiro é o mais rápido (~20) com alfa/deadband declarados.
3. **Double dabble em software perde em ciclos também** para
   ultoa/ultoa+pad (11014 × 3212/3392) nesta implementação com
   array de dígitos indexado. Sobrevive só onde largura fixa +
   determinismo valem 3,4× o tempo — ou com implementação melhor
   (BCD empacotado), não medida. Em hardware continua 32 ciclos.
4. **Pack6 custa 2,1× os ciclos do raw+CRC** por frame curto
   (4644 × 2172), além dos +248 B de flash. Cenário de uso fica
   ainda mais estreito: texto longo em enlace lento.

Limites: ciclos de simulador (simavr 1.6), não de silício; entrada
variando por padrão fixo, não distribuição real; custo incremental
em firmware completo continua não medido.

## Correção 2026-12-15 (M-Q412)

A linha `q8_filtro` media a conversão ADC Q8.8 com bug de cast
(ver `m-q412/RESULTADO.md`). Remedido com o código corrigido, mesmo
instrumento (calibração/laço/float idênticos): Q8.8 = 725413/1000
(~714 líquidos, não ~332); Q4.12 = 809516/1000 (~799 líquidos).
O "3,8×" do Q8.8 sobre o float vira 1,76×. Demais linhas inalteradas.

> [Carimbo 2026-12-20] Flash do divNu condicionado: isolado ganha 4/14 B; dois divisores juntos perdem 16 B (rotina __udivmodhi4 compartilhada). Ver fase1-divnu/incremental/.

> [Terminologia 2026-12-20] "Multiplicação mágica" acima era hipótese geral; mecanismo medido neste alvo/flags é rotina compartilhada __udivmodhi4 (nm em fase1-divnu/incremental/).
