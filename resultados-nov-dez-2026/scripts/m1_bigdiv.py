#!/usr/bin/env python3
# M1 — BIG DIV CROSS-CHECK (Python puro, sem floating point nas decisoes)
# Definicoes:
#   a = log10(2)
#   big_k(W) = floor(W*a/k), k=9,19
#   D(W) = numero de digitos decimais de 2^W - 1
# Metodo: a via Decimal (prec=90, ln2/ln10); A = floor(a*2^200).
#   floor(W*a/k) calculado como (W*A)//(k*2^200). Erro de A < 2^-200,
#   logo erro em W*a/k (W<=2^21) < 2^-179: o floor so poderia errar se
#   W*a/k estivesse a <2^-179 de um inteiro. Registramos a menor
#   distancia a fronteira observada (em unidades do denominador) para
#   mostrar que isso nao ocorre. Alem disso, verificacao EXATA com
#   inteiros grandes nas potencias de dois:
#     10^(k*m) <= 2^W < 10^(k*(m+1))  e  10^(D-1) <= 2^W-1 < 10^D.
import sys, platform
from decimal import Decimal, getcontext, ROUND_FLOOR
from fractions import Fraction
import math

getcontext().prec = 90
a_dec = Decimal(2).ln() / Decimal(10).ln()
SHIFT = 200
A = int((a_dec * (Decimal(2) ** SHIFT)).to_integral_value(rounding=ROUND_FLOOR))

def big_k(W, k):
    return (W * A) // (k << SHIFT)

def floor_Wa(W):
    return (W * A) >> SHIFT

print(f"python={platform.python_version()} ({sys.executable})")
print(f"a=log10(2) Decimal prec=90: {a_dec}")
print(f"A=floor(a*2^200) bits={A.bit_length()}")

# --- casos pequenos / borda D=1, verificacao exata via str(2^W-1) ---
print("\n[pequenos W=1..31, D exato via str(2^W-1)]")
bad = 0
for W in range(1, 32):
    D = len(str(2**W - 1))
    for k in (9, 19):
        if big_k(W, k) != math.ceil(D / k) - 1:
            bad += 1
            print(f"  MISMATCH W={W} k={k} big={big_k(W,k)} ceil(D/k)-1={math.ceil(D/k)-1} D={D}")
print(f"  W=1..31 k=9,19 mismatches={bad} (D=1 para W=1,2,3: 2^W-1=1,3,7)")

# --- todos os W=32..2^20: big_k vs ceil(D/k)-1, D=floor(W*a)+1 ---
# (a identidade D=floor(W*a)+1 e provada no resumo; aqui D vem da
#  mesma aproximacao de a, e a verificacao exata independente esta
#  nas potencias de dois abaixo e nos W pequenos acima)
for k in (9, 19):
    mism = 0
    min_margin_num = None  # distancia minima a fronteira, numerador
    denom = k << SHIFT
    for W in range(32, 2**20 + 1):
        num = W * A
        m, r = divmod(num, denom)
        margin = r if r <= denom - r else denom - r
        if min_margin_num is None or margin < min_margin_num:
            min_margin_num = margin
        D = (num >> SHIFT) + 1  # floor(W*a)+1; num>>SHIFT = floor(W*A/2^200)
        if m != -(-D // k) - 1:
            mism += 1
            if mism <= 5:
                print(f"  MISMATCH W={W} k={k} big={m} ceil(D/k)-1={-(-D//k)-1} D={D}")
    print(f"\n[todos W=32..2^20, k={k}] n={2**20-31} mismatches={mism}")
    print(f"  menor distancia de W*a/k a um inteiro: {min_margin_num}/{denom}"
          f" ~= {min_margin_num/denom:.3e}  (erro da aproximacao < 2^-179 ~= {2.0**-179:.3e})")

# --- verificacao EXATA com inteiros grandes, W=potencias de dois ---
print("\n[exato, inteiros grandes: 10^(k*m) <= 2^W < 10^(k*(m+1)); 10^(D-1) <= 2^W-1 < 10^D]")
for W in [32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768,
          65536, 131072, 262144, 524288, 1048576]:
    pow2W = 1 << W
    D = floor_Wa(W) + 1
    okD = (10 ** (D - 1) <= pow2W - 1 < 10 ** D)
    line = f"  W={W} D={D} D_exato_ok={okD}"
    for k in (9, 19):
        m = big_k(W, k)
        ok = (10 ** (k * m) <= pow2W < 10 ** (k * (m + 1)))
        line += f" | k={k} big={m} exato_ok={ok}"
    print(line)

# --- sequencia k=9 vs novembro ---
esperada = [1, 2, 4, 8, 17, 34, 68, 137, 274, 548, 1096, 2192, 4384, 8768]
obtida = [big_k(32 * 2**j, 9) for j in range(14)]  # W=32..262144
print(f"\n[sequencia k=9 W=32..262144] obtida={obtida}")
print(f"  esperada={esperada} igual={obtida == esperada}")

# --- previsor ponto fixo (W*C)>>P, C=floor(2^P*a/k), todos W=32..2^20 ---
for k in (9, 19):
    for P in (64, 128):
        C = int((a_dec * (Decimal(2) ** P) / k).to_integral_value(rounding=ROUND_FLOOR))
        mism = 0
        first = None
        for W in range(32, 2**20 + 1):
            if (W * C) >> P != big_k(W, k):
                mism += 1
                if first is None:
                    first = W
        print(f"[ponto fixo k={k} P={P}] C={C} W=32..2^20 mismatches={mism} primeiro={first}")

# --- Bresenham: F=frac(32*a/k)*2^P; dobra F, eps=carry, big=2*big+eps ---
# eps_j = 1 sse {c*2^j} >= 1/2, c=32*a/k; big_{j+1}=2*big_j+eps_j, W_j=32*2^j
for k in (9, 19):
    for P in (64, 128):
        c_dec = Decimal(32) * a_dec / k
        big = int(c_dec.to_integral_value(rounding=ROUND_FLOOR))
        frac = c_dec - big
        F = int((frac * (Decimal(2) ** P)).to_integral_value(rounding=ROUND_FLOOR))
        eps_list = []
        ok = (big == big_k(32, k))
        for j in range(16):  # eps_0..eps_15; eps_15 leva a W=2^21 (extra)
            eps = (2 * F) >> P
            F = (2 * F) & ((1 << P) - 1)
            big = 2 * big + eps
            eps_list.append(eps)
            if big != big_k(32 * 2**(j + 1), k):
                ok = False
                print(f"  BRESENHAM MISMATCH k={k} P={P} j={j} big={big}")
        ones = [j for j, e in enumerate(eps_list) if e == 1]
        print(f"[bresenham k={k} P={P}] eps_0..15={eps_list} eps=1 em j={ones} confere_big_k={ok}")

# --- bits de f={32*a/9} e regra periodica 1/14 ---
c_dec = Decimal(32) * a_dec / 9
f_dec = c_dec - 1
def bits_of_frac(fr, n):
    # fr: Fraction exata ou Decimal; retorna b1..bn
    out = []
    x = fr
    for _ in range(n):
        x = x * 2
        b = int(x.to_integral_value(rounding=ROUND_FLOOR)) if isinstance(x, Decimal) else x.numerator // x.denominator
        out.append(b)
        x = x - b
    return out

bits_f = bits_of_frac(f_dec, 24)
bits_114 = bits_of_frac(Fraction(1, 14), 24)
print(f"\n[c=32*log10(2)/9={c_dec}]")
print(f"  f={{c}}={f_dec}")
print(f"  bits b1..b24 de f     : {''.join(map(str,bits_f))}  uns em {[i+1 for i,b in enumerate(bits_f) if b]}")
print(f"  bits b1..b24 de 1/14  : {''.join(map(str,bits_114))}  uns em {[i+1 for i,b in enumerate(bits_114) if b]}")
print(f"  diferem nos bits: {[i+1 for i in range(24) if bits_f[i] != bits_114[i]]}")
print(f"  1/14 - f = {Decimal(1)/Decimal(14) - f_dec}")

print("\n[erro da regra periodica: big_aprox(j)=floor(2^j*(1+1/14)) vs big_9(32*2^j)]")
for j in range(17):
    true = big_k(32 * 2**j, 9)
    aprox = (2**j * 15) // 14
    print(f"  j={j} W={32*2**j} big_true={true} big_1/14={aprox} erro={aprox-true:+d}")
