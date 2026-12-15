# Nomenclatura do Sistema J.N.A — nomes alternativos da mesma fórmula

**Objetivo:** as fórmulas do sistema J.N.A foram referenciadas com NOMES DIFERENTES ao longo do projeto (alguns dados pelo autor, outros por IAs: Kimi, Qwen, Google AI, Claude, DeepSeek). Este documento registra a sinonímia para que qualquer IA (ou o autor) reconheça a mesma fórmula por qualquer nome. O nome **recomendado** é uma proposta; a decisão final é do autor.

## Fórmulas da família (núcleo)

| Conceito | Nomes já usados (sinônimos) | Onde aparece | Recomendado |
|---|---|---|---|
| **Identidade central** | `2⁻ⁿ = 2/2ⁿ⁺¹` · "J.N.A Original" · "Equação J.N.A" · "a equação" · "identidade" · `(2<<Q)>>(n+1)` | dossiês, laboratórios, todos os HTMLs | **J.N.A Original** (fórmula: `2⁻ⁿ = 2/2ⁿ⁺¹`) |
| **Regra-Mestra** | "Regra-Mestra" · "Regra Mestra" · `2^E` · `v = 2^E` · "1 shift" · `passo_fixo = 2^27>>n` | telescópio, jna-drive, laboratórios | **Regra-Mestra** (`2^E` → 1 shift) |
| **Regra-Mestra Melhorada** | `2^(n + k·(b−2) + ajuste)` | bancadas-fórmulas | **Regra-Mestra Melhorada** (generalização) |
| **J.N.A Ultra** | "Ultra" · "máscara branchless" · "máscara seca" · `M=[(n+1)<32]` · "BLINDADO" | t1_ultra, ecossistema ultra | **J.N.A Ultra** (branchless) |
| **J.N.A Unificada** | `b⁻ⁿ = b/b¹⁻ⁿ` · "qualquer base" | UniversoJNA, dossiês | **J.N.A Unificada** |
| **J.N.A Universal** | `bⁿ = b/b⁻ⁿ − (b−1)·bⁿ` · `((b/b**((n)·(−1))) − 1·((b−1)·b**n))` | laboratórios, bancadas | **J.N.A Universal** |
| **Cancelamento Mágico** | `(n−b)+(b−n)+pattern+2 = b` · `pattern+2 = b` | UniversoJNA (caderno) | **Cancelamento Mágico** (identidade trivial) |

## Tríades (divisão por 3 e por 7 — ATENÇÃO: muitos nomes)

| Conceito | Nomes já usados (sinônimos) | Onde aparece | Recomendado |
|---|---|---|---|
| **Soma de dígitos base 4** | `s4` · `s4f` · `s4mod3` · "soma de dígitos base 4" · "soma de dígitos em base 4" · "sum of base-4 digits" · "dígitos de 2 bits" | bosque Godot, teste.html, praia, mundo, trilha-robotica, funil | **s4** (do Sistema J.N.A — Tríade Binária) |
| **Divisão por 3 sem `/` nem `%` (hardware, base 4)** | `div3` · `div3u` · "Tríade Binária" · "Tríade" · "divisão por 3 sem dividir" · `4≡1 (mod 3)` | Godot, HTMLs, firmware | **Tríade Binária** (função `div3u`; domínio limitado pela largura dos shifts da implementação — declarar por variante, sem teto universal) |
| **Divisão por 3 via raiz digital/dígitos decimais (Kimi)** | "A Fórmula Validada" · "Tríade Decimal" · `Q = 3·dez + (dez+un)/3` · `n_repete = 3×(D mod 3)` · "divisão por 3 sem raiz digital" | divisao_por_3.txt, ANEXO_teoria_numeros_base10 | **Tríade Decimal** (base 10, mental/pedagógica) — é a mesma congruência da Tríade Binária em outra base |
| **Divisão por 7 sem divisão (base 8)** | `div7u` · "Héptade" · "divisão por 7" · `8≡1 (mod 7)` | verify_heptade.py, trilha-robotica | **Héptade** (função `div7u`) |
| **Módulo 7 via dígitos base 8** | `mod7u` | Godot (bosque.gd) | **mod7u** (companheira da Héptade) |

## Outras funções/operadores

| Conceito | Nomes já usados (sinônimos) | Onde aparece | Recomendado |
|---|---|---|---|
| **Operador de Corte** | "Operador de Corte" · "identidade-mãe" · `N = prefixo×2^k + cauda` · "chunking radix-4 `4P+S`" · `N & −N` | Relatorio_Consolidado, bancadas | **Operador de Corte** |
| **Primo Binário** | "Primo Binário" · `N mod 3 = Σ blocos de 2 bits (mod 3)` | ANEXO_teoria_numeros_base10 | **Primo Binário** (usa o `s4`) |
| **Funil de Primos** | "Funil" · "Funil J.N.A" · "Funil de Primos" · "6k±1 + peneiras 3,5,7 + Miller-Rabin" | funil_*.py | **Funil de Primos** (versão corrigida) |
| **Família do Compensador** | "Família do Compensador" · `x = 2^b − b − 10` · "o n se cancela" | laboratorio-formulas, bancadas | **Família do Compensador** |
| **JNA-Comm** | "JNA-Comm" · "protocolo J.N.A" · "COBS + CRC-8 0x8C + pack6" · `[AA][end][tam][Q8][chk7][55]` | protocolo_jna, bancada 07 | **JNA-Comm** |
| **JCTM** | "JCTM" · "matriz `[5|1|4]`" | protocolos | **JCTM** |
| **Fórmula H** | "Fórmula H" · "recorrência vertical" · `H=(n−b)(n+1)` · `mod(N1)·mod(B1)+H1=H2` · `n²−n−2` (b=2) | UniversoJNA | **Fórmula H** |
| **Fórmula do ±** | "inversor de sinal" · `b ÷ (b^(±b+1))` | UniversoJNA | **Fórmula do ±** |
| **valioso** | "valioso" · `bⁿ − b·n` | UniversoJNA (caderno) | **valioso** |
| **lado esquerdo** | "lado esquerdo" · `n²+(b+1)n−b` · origina 32/112 | UniversoJNA (caderno) | **lado esquerdo** |
| **pattern** | "pattern" · "sequência pattern" · `[6,3,0,−5]` · `15−3n` (b=2) | UniversoJNA (caderno) | **pattern** |
| **Escala Universal [0,6,2,8,4]** | "Escala Universal" · "J.N.A-Matrix" | Relatorio_Consolidado | ❌ DESCLASSIFICADA (erro 342→358) — não usar |


| **Família Tríades Binárias divNu** | "Tríade" (div3u) · "Héptade" (div7u) · "div15u" · "div31u" · ... · "divNu" · "Família divNu" · "Tríades Binárias de Mersenne" | validada 07-09-2026 (até 2^100) | **Família Tríades Binárias divNu** — divisores N = 2^w − 1 (Mersenne); membros nomeados divNu (div3u=Tríade, div7u=Héptade, div15u, div31u, div63u...) |
| **Equação J.N.A Ponto Fixo** | "fração deslizante" · "2^-n = 2^k/2^(k+n)" · "numerador/denominador deslizam juntos" · "janela de ponto fixo 2^m" | caderno + observação do Jhonatan (08-09-2026) → `descobertas/confirmadas/equacao-jna-ponto-fixo.md` | **Equação J.N.A Ponto Fixo** — família geral 2^-n = 2^k/2^(k+n) (Original = caso k=1); com den. fixo 2^m: 2^n = 2^(n+m)/2^m (endereçar = mudar o numerador) |
| **Endereçador Dimensional J.N.A** | "arranjo [M·L²·T⁻³]" · "fórmula de endereçamento binário" · "M=2^d, L²=2², T⁻³=2⁻³" · `2^n·[2^d·2^2·2^-3]=2^(n+casa)` | caderno físico (fotos 08-09-2026) → `descobertas/confirmadas/arranjo-mlt-enderecador-binario.md` | **Endereçador Dimensional J.N.A** — lei **casa=d−1 · d=casa+1** (d=1 → neutro); forma vale p/ qualquer base b; 2⁻³ aninhável pela eq. original (2÷2⁴) |
| **Convenção C×Python** | "truncamento vs floor" · divisão de negativos | erros-recorrentes 07-09-2026 | **trunc_c** (C trunca p/ zero; Python // = floor) |
## Regras para nomes novos

1. Antes de criar/aceitar um nome novo para uma fórmula, **consultar esta tabela** — se a fórmula já existe com outro nome, usar o nome recomendado (ou anotar a sinonímia aqui).
2. Se uma IA der um nome novo (ex.: "s4f", "Tríade"), registrar aqui na tabela com o nome canônico ao lado.
3. Este documento é a fonte de verdade de nomenclatura; atualizar sempre que um novo sinônimo aparecer.
4. `s4`, `div3u`, `div7u` são do Sistema J.N.A (Tríade Binária / Héptade) — confirmado pelo autor (2025-09-01).
