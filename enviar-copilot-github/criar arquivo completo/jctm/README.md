# Projeto J.N.A — Matriz JCTM [5|1|4]

## Sobre o Projeto

Este repositório contém a documentação, os códigos, os logs e os testes da
JCTM (Jhonatan Compact Telemetry Matrix), uma estrutura de empacotamento
binário de 10 bits organizada em três campos:

    [5 bits: sensor_id] [1 bit: status] [4 bits: valor]

## Estado Atual

A JCTM foi validada em software nos seguintes níveis:

- ✅ 1.024 combinações da matriz (ida e volta)
- ✅ Rejeição de valores inválidos (limites)
- ✅ Limite máximo de 10 bits (1023)
- ✅ Pacote completo em 16.384 combinações selecionadas
- ✅ COBS em 10 casos extremos
- ✅ Rejeição de 48 alterações de bit único

**A transmissão física Arduino Uno → ESP32 ainda está pendente.**

## Estrutura do Repositório

```text
jctm/
├── README.md                          # Este arquivo
├── CONTEXTO-IA.md                     # Contexto para IAs
├── INDICE.md                          # Mapa dos arquivos
├── ESTADO-EVIDENCIAS.md               # Status de todos os experimentos
├── CHANGELOG.md                       # Histórico de alterações
│
├── docs/
│   └── experimentos/
│       ├── jctm-001-validacao-1024-casos.md
│       ├── jctm-002-validacao-limites.md
│       ├── jctm-003-validacao-pacote-completo.md
│       ├── jctm-004-validacao-combinatoria.md
│       ├── jctm-005-cobs-extremos.md
│       ├── jctm-006-corrupcao-sistematica.md
│       ├── jctm-status-geral.md
│       ├── jctm-003-log-pacote-completo.txt
│       ├── jctm-004-log.txt
│       ├── jctm-005-log.txt
│       ├── jctm-006-log.txt
│       └── jctm-ambiente-2026-08-28.txt
│
└── jctm_experimentos/
    ├── test_jctm_1024.py
    ├── test_jctm_invalidos.py
    ├── test_jctm_max_bits.py
    ├── test_pacote_completo.py
    ├── test_jctm_004_pacote_completo.py
    ├── test_jctm_005_cobs_extremos.py
    └── test_jctm_006_corrupcao_sistematica.py
```

## Como Executar os Testes

```bash
# Teste básico (1024 combinações)
python3 jctm_experimentos/test_jctm_1024.py

# Teste de limites
python3 jctm_experimentos/test_jctm_invalidos.py
python3 jctm_experimentos/test_jctm_max_bits.py

# Teste do pacote completo (16.384 combinações)
python3 jctm_experimentos/test_jctm_004_pacote_completo.py

# Teste COBS extremo
python3 jctm_experimentos/test_jctm_005_cobs_extremos.py

# Teste de corrupção sistemática
python3 jctm_experimentos/test_jctm_006_corrupcao_sistematica.py
```

## Próximos Passos

1. Teste físico UART-001: Arduino Uno → ESP32 com bytes conhecidos (0x55 0xAA 0x00 0xFF)
2. Teste físico UART-002: Frame JCTM fixo
3. Teste físico UART-003: Vários frames
4. Teste físico UART-004: CRC inválido proposital
5. Teste físico UART-005: Perda de bytes e recuperação

## Documentação Completa

- [Estado das Evidências](ESTADO-EVIDENCIAS.md)
- [Contexto para IA](CONTEXTO-IA.md)
- [Índice](INDICE.md)
- [CHANGELOG](CHANGELOG.md)

## Autor

Jhonatan Nunes Amaral

## Data da Última Atualização

2026-08-28
