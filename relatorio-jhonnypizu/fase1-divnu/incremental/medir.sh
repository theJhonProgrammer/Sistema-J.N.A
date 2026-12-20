#!/bin/bash
# avr-gcc 7.3.0, LTO desligado
for f in bench_*.c; do avr-gcc -mmcu=atmega328p -Os -o ${f%.c}.elf $f; avr-size ${f%.c}.elf; avr-nm --size-sort ${f%.c}.elf; done
