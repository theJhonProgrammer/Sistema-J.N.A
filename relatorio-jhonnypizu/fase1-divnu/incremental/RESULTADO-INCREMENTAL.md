# divNu custo incremental (2026-12-20)
avr-gcc 7.3.0, -mmcu=atmega328p -Os, LTO desligado, sink volátil. Saída bruta em avr-size-raw.txt.
Baseline incremental 214 B (benchmark anterior: 216 B — margem varia com firmware).

| firmware | divNu text | constante text | veredito |
|---|---:|---:|---|
| só div255 | 210 | 214 | ganha 4 B |
| só div1023 | 200 | 214 | ganha 14 B |
| os dois | 248 | 232 | perde 16 B |
data 0, bss 4 nos seis casos.

Mecanismo medido (nm): constante usa __udivmodhi4 compartilhada (0x28=40 B, uma vez p/ dois divisores); divNu é inline no main (main 0x64 vs 0x2c).
Veredito: divNu entra por ciclos (14/18/38 vs ~203); em flash só quando único divisor 2^w-1 no firmware.
