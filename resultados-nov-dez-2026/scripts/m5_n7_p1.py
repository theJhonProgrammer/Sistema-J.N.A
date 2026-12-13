#!/usr/bin/env python3
# M5 — N7/P1 FORMAL (Python puro)
# e1(n) = 2n+1.  V_k(E) = 2^k*E + C(E), C(E) em [0,2^k).
# salto_k(E) := V_k(E) - V_k(E-1) para E>=1 (diferenca, como no handoff).
import sys, platform, random

print(f"python={platform.python_version()}")

# ---------- N7: orbitas de e1 ----------
print("\n[N7] e1(n)=2n+1, k=0..20")
ok1 = ok2 = True
for k in range(21):
    x, y = 1, 2
    for _ in range(k):
        x = 2 * x + 1
        y = 2 * y + 1
    if x != 2**(k + 1) - 1:
        ok1 = False; print(f"  MISMATCH semente1 k={k}: {x} != {2**(k+1)-1}")
    if y != 3 * 2**k - 1:
        ok2 = False; print(f"  MISMATCH semente2 k={k}: {y} != {3*2**k-1}")
    print(f"  k={k} e1^k(1)={x} (=2^{k+1}-1) e1^k(2)={y} (=3*2^{k}-1)")
print(f"[N7] e1^k(1)=2^(k+1)-1: {ok1}; e1^k(2)=3*2^k-1: {ok2}")
# Thabit != Mersenne: 3*2^k-1 = 2^m-1  <=>  3*2^k = 2^m.
# Checagem numerica ampla (a prova esta no resumo: parte impar 3 != 1).
eq = [(k, m) for k in range(0, 200) for m in range(0, 200) if 3 * 2**k == 2**m]
print(f"[N7] solucoes de 3*2^k=2^m com 0<=k,m<200: {eq}")

# ---------- P1: V_k, pai, salto, injetividade ----------
def test_C(name, C_list, k, Emax):
    mod = 1 << k
    assert all(0 <= c < mod for c in C_list), name
    V = [mod * E + C_list[E] for E in range(Emax + 1)]
    injetiva = len(set(V)) == len(V)
    pai_ok = all(v // mod == E for E, v in enumerate(V))
    saltos = [V[E] - V[E - 1] for E in range(1, Emax + 1)]
    faixa_ok = all(1 <= s <= 2 * mod - 1 for s in saltos)
    formula_ok = all(saltos[E - 1] == mod + C_list[E] - C_list[E - 1]
                     for E in range(1, Emax + 1))
    print(f"  k={k} C={name}: injetiva={injetiva} pai_k(V_k)=E:{pai_ok} "
          f"salto em [1,{2*mod-1}]:{faixa_ok} (min={min(saltos)} max={max(saltos)}) "
          f"salto=2^k+C(E)-C(E-1):{formula_ok}")
    return V, saltos

Emax = 10000
rng = random.Random(20261213)
for k in (1, 2, 6):
    mod = 1 << k
    print(f"\n[P1] k={k}, E=0..{Emax}")
    # C afim (mod 2^k): C(E) = (3E+1) mod 2^k -- para k=1, = paridade invertida
    test_C("(3E+1) mod 2^k [afim mod 2^k]", [(3 * E + 1) % mod for E in range(Emax + 1)], k, Emax)
    # C(E) = f(E) booleana: paridade (afim) e AND de dois bits (nao-afim), valores em {0,1}
    test_C("paridade(E) [f afim]", [bin(E).count("1") & 1 for E in range(Emax + 1)], k, Emax)
    test_C("(x0 & x1) [f nao-afim]", [(E & 1) & ((E >> 1) & 1) for E in range(Emax + 1)], k, Emax)
    test_C("E mod 2^k", [E % mod for E in range(Emax + 1)], k, Emax)
    test_C("E^2 mod 2^k [nao-afim]", [(E * E) % mod for E in range(Emax + 1)], k, Emax)
    test_C("Gray(E) mod 2^k", [(E ^ (E >> 1)) % mod for E in range(Emax + 1)], k, Emax)
    test_C("aleatorio deterministico seed=20261213",
           [rng.randrange(mod) for _ in range(Emax + 1)], k, Emax)
    # extremos da faixa de salto: C alternando 0, 2^k-1
    test_C("alternado 0/2^k-1 [extremos]", [(mod - 1) if E % 2 else 0 for E in range(Emax + 1)], k, Emax)

# ---------- gauge: saltos determinam C a menos de C(0) ----------
print("\n[gauge] reconstrucao de C(E)-C(0) a partir dos saltos")
for k in (1, 2, 6):
    mod = 1 << k
    # C aleatorio deterministico no meio da faixa, para caber
    # deslocamento de gauge +-1 dentro de [0,2^k)
    rng_g = random.Random(777 + k)
    lo, hi = (0, mod - 1) if k == 1 else (mod // 4, 3 * mod // 4)
    base = [rng_g.randrange(lo, hi) for _ in range(1001)]
    # k=1: deslocar todos os C por +1 dentro de [0,2) exige C==0 constante;
    # a faixa limita o gauge (ver resumo). base fica 0 constante em k=1.
    V, saltos = test_C("base p/ gauge", base, k, 1000)
    recon = [0]
    acc = 0
    for s in saltos:
        acc += s - mod
        recon.append(acc)
    recon_ok = all(recon[E] == base[E] - base[0] for E in range(1001))
    print(f"  k={k}: C(E)-C(0) reconstruido dos saltos confere={recon_ok} (C(0)={base[0]})")
    # mesmo salto, C(0) diferente: desloca todos os C por delta (se couber)
    for delta in (1, -1):
        shifted = [c + delta for c in base]
        if all(0 <= c < mod for c in shifted):
            V2 = [mod * E + shifted[E] for E in range(1001)]
            saltos2 = [V2[E] - V2[E - 1] for E in range(1, 1001)]
            print(f"  k={k} delta={delta:+d}: C(0) {base[0]}->{shifted[0]}, "
                  f"saltos identicos={saltos2 == saltos}, V deslocado de {delta} em todo E="
                  f"{all(V2[E] - V[E] == delta for E in range(1001))}")
        else:
            print(f"  k={k} delta={delta:+d}: nao cabe em [0,{mod}) para este C (gauge algebrico, faixa limita)")

print("\n[Pack6] sem sequencia indexada definida (M0, outro agente):")
print("  teste generico k=6 acima esta pronto; NENHUM teste rotulado Pack6 foi feito.")
