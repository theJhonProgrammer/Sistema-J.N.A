# Contexto persistente da JCTM

## Escopo

Este diretório contém a documentação, os códigos, os logs e os testes da
JCTM. Não misturar automaticamente seu conteúdo com os módulos irmãos
`jna-comm`, `jna-matrix`, `benchmarks` ou arquivos gerais de `Termux`.

## Estrutura atual

```text
[5 bits: sensor_id][1 bit: status][4 bits: valor]
```

Total:

```text
10 bits
```

Domínio:

- `sensor_id`: 0–31
- `status`: 0–1
- `valor`: 0–15
- combinações: 1024

## Evidências confirmadas

- JCTM-001: 1024 combinações passaram.
- JCTM-002: valores inválidos foram rejeitados.
- JCTM-002: maior pacote igual a 1023.
- JCTM-003: pacote representativo passou e corrupção foi detectada.
- JCTM-004: 16.384 combinações combinatórias passaram.
- JCTM-005: 10 casos extremos de COBS passaram.
- JCTM-006: 48 alterações de bit único foram rejeitadas.
- UART-001: bytes conhecidos transmitidos com sucesso (Arduino → ESP32).

## Limitações

Os testes JCTM-001 a JCTM-006 foram executados em Python no Termux. Eles não comprovam:

- transmissão UART (AGORA COMPROVADA EM UART-001);
- funcionamento do protocolo JCTM completo no hardware;
- resistência a ruído;
- desempenho;
- consumo;
- segurança criptográfica.

## Regra para a IA

Distinguir sempre:

```text
arquivo criado
teste executado
teste aprovado em software
teste aprovado em hardware
```

Quando não houver evidência, usar `PENDENTE`.
