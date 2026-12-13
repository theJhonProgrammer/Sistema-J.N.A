#!/usr/bin/env python3
# M4 — BIT-ORDER: permutacao de variaveis vs corrupcao de tabela
# Convencao (analyze_cones.py / pre-registro): indice E da tabela-verdade,
# x_j = bit j de E (x_0 = LSB). Tabela = mascara de 2^n bits, bit E = f(E).
# Veredito afim por coeficientes: b=f(0), a_j=f(e_j)^b,
#   f(E) = b ^ parity(E & a_mask) para todo E.
import sys, platform, itertools, random
import numpy as np

print(f"python={platform.python_version()} numpy={np.__version__}")

def affine_mask_set(n):
    """Todas as mascaras afins (b, a_mask): 2^(n+1) funcoes."""
    s = set()
    for b in (0, 1):
        for a in range(1 << n):
            mask = 0
            for E in range(1 << n):
                if b ^ (bin(E & a).count("1") & 1):
                    mask |= 1 << E
            s.add(mask)
    return s

def is_affine_table(table, n):
    """table: lista/array de 0/1 indexada por E."""
    b = int(table[0])
    a_mask = 0
    for j in range(n):
        if int(table[1 << j]) ^ b:
            a_mask |= 1 << j
    for E in range(1 << n):
        if int(table[E]) != (b ^ (bin(E & a_mask).count("1") & 1)):
            return False
    return True

def permute_bits(E, p):
    """bit j do resultado = bit p[j] de E (permutacao de variaveis)."""
    r = 0
    for j, pj in enumerate(p):
        if (E >> pj) & 1:
            r |= 1 << j
    return r

# ---------- n=4: TODAS as 65536 funcoes x TODAS as 24 permutacoes ----------
n = 4
aff = affine_mask_set(n)
is_aff = np.zeros(65536, dtype=bool)
for m in aff:
    is_aff[m] = True
print(f"\n[n=4] funcoes afins={len(aff)} de 65536 (esperado 2^(n+1)=32)")
masks = np.arange(65536, dtype=np.uint32)
bits = ((masks[:, None] >> np.arange(16, dtype=np.uint32)) & 1).astype(np.uint32)
weights = (1 << np.arange(16, dtype=np.uint32))
total_flip = 0
for p in itertools.permutations(range(n)):
    # g(E) = f(permute_bits(E,p)): tabela_g[E] = tabela_f[permute_bits(E,p)]
    idx = [permute_bits(E, p) for E in range(16)]
    g_masks = bits[:, idx] @ weights
    flips = int(np.count_nonzero(is_aff[masks] != is_aff[g_masks]))
    total_flip += flips
print(f"[n=4] 65536 funcoes x 24 permutacoes de variaveis: vereditos que mudam={total_flip}")

# ---------- n=8: amostra deterministica ----------
rng = random.Random(20261213)
n = 8
N = 1 << n
samples = []
# todas as 512 afins
for b in (0, 1):
    for a in range(256):
        samples.append([b ^ (bin(E & a).count("1") & 1) for E in range(N)])
# 2000 aleatorias + estruturadas nao-afins
for _ in range(2000):
    m = rng.getrandbits(N)
    samples.append([(m >> E) & 1 for E in range(N)])
samples.append([1 if bin(E).count("1") >= 4 else 0 for E in range(N)])       # majority-ish
samples.append([((E & 1) & ((E >> 1) & 1)) ^ (bin(E).count("1") & 1) for E in range(N)])
T = np.array(samples, dtype=np.uint8)
print(f"\n[n=8] amostra deterministica seed=20261213: {T.shape[0]} tabelas "
      f"(512 afins + 2000 aleatorias + 2 estruturadas)")

parity256 = np.array([bin(x).count("1") & 1 for x in range(256)], dtype=np.uint8)
E_idx = np.arange(256)
def affine_verdicts(T):
    b = T[:, 0]
    a_mask = np.zeros(T.shape[0], dtype=int)
    for j in range(8):
        a_mask |= (T[:, 1 << j] ^ b).astype(int) << j
    expected = b[:, None] ^ parity256[E_idx[None, :] & a_mask[:, None]]
    return np.all(T == expected, axis=1)

base = affine_verdicts(T)
print(f"[n=8] afins na amostra={int(base.sum())} (esperado 512)")
perms = [tuple(range(8)), tuple(reversed(range(8)))]
perms += [tuple((j + s) % 8 for j in range(8)) for s in (1, 3)]
perms += [tuple(rng.sample(range(8), 8)) for _ in range(8)]
flips_total = 0
for p in perms:
    idx = [permute_bits(E, p) for E in range(N)]
    flips_total += int(np.count_nonzero(affine_verdicts(T[:, idx]) != base))
print(f"[n=8] {len(perms)} permutacoes de variaveis (identidade, reversao, rotacoes, 8 aleatorias seed): "
      f"vereditos que mudam={flips_total}")

# ---------- bug tipo unpackbits: pack big-endian, unpack little-endian ----------
# np.packbits(table) empacota MSB-primeiro; np.unpackbits(...,bitorder='little')
# le LSB-primeiro: inverte os bits DENTRO de cada byte da tabela.
def corrupt_unpackbits(table):
    packed = np.packbits(np.array(table, dtype=np.uint8))          # bitorder='big'
    return list(np.unpackbits(packed, bitorder="little")[:len(table)])

print("\n[bug unpackbits: packbits big -> unpackbits little (reverte bits dentro de cada byte)]")
for n in (4, 5, 6, 8):
    aff_n = affine_mask_set(n) if n <= 6 else None
    if n <= 6:
        aff_to_non = 0
        example = None
        for m in sorted(aff_n):
            table = [(m >> E) & 1 for E in range(1 << n)]
            corr = corrupt_unpackbits(table)
            if not is_affine_table(corr, n):
                aff_to_non += 1
                if example is None:
                    example = (table, corr)
        print(f"  n={n}: afins={len(aff_n)}, afim->nao-afim apos corrupcao={aff_to_non}")
        if example:
            print(f"    exemplo: tabela afim={''.join(map(str,example[0]))} "
                  f"-> corrompida={''.join(map(str,example[1]))} (indice E=0..{2**n-1}, x0=LSB)")
    else:
        # n=8: so as 512 afins
        aff_to_non = 0
        example = None
        for b in (0, 1):
            for a in range(256):
                table = [b ^ (bin(E & a).count("1") & 1) for E in range(256)]
                corr = corrupt_unpackbits(table)
                if not is_affine_table(corr, 8):
                    aff_to_non += 1
                    if example is None:
                        example = (b, a, table, corr)
        print(f"  n=8: afins=512, afim->nao-afim apos corrupcao={aff_to_non}")
        if example:
            b, a, table, corr = example
            print(f"    exemplo: b={b} a_mask={a:08b} primeiros 32 bits afim={''.join(map(str,table[:32]))} "
                  f"-> corrompida={''.join(map(str,corr[:32]))}")

# Sobre TODAS as funcoes a corrupcao e bijecao nas tabelas: contagem total
# de afins nao muda; flips nos dois sentidos sao iguais. Numa amostra que
# nao e fechada sob a corrupcao (ex.: cones ISCAS), o saldo pode ser != 0.
n = 4
corr_masks = np.zeros(65536, dtype=np.uint32)
for m in range(65536):
    table = [(m >> E) & 1 for E in range(16)]
    corr = corrupt_unpackbits(table)
    cm = 0
    for E, v in enumerate(corr):
        cm |= int(v) << E
    corr_masks[m] = cm
aff_before = is_aff[masks]
aff_after = is_aff[corr_masks]
print(f"\n[n=4, todas as funcoes] afins antes={int(aff_before.sum())} depois={int(aff_after.sum())} "
      f"afim->nao={int(np.count_nonzero(aff_before & ~aff_after))} "
      f"nao->afim={int(np.count_nonzero(~aff_before & aff_after))}")
print("  (bijecao nas tabelas => total preservado sobre TODAS as funcoes;")
print("   numa amostra nao-fechada o saldo pode subir ou descer)")
print("  NOTA: reverter dentro do byte, com tabela multipla de 8, E permutacao")
print("  de variaveis (x0<->x2, x1 e bits altos fixos): por isso 0 flips acima.")
print("  Logo ESSA forma, sozinha, NAO explica 1651->2796.")

# ---------- corrupcoes que NAO sao permutacao de variaveis ----------
def corrupt_pad_truncate(table):
    """Mesmo unpackbits, mas tabela < 8 entradas: padding de zeros entra
    na tabela apos a reversao dentro do byte e entradas reais saem."""
    return corrupt_unpackbits(table)

def corrupt_expand_truncate(table):
    """Bug classico: tabela ja e 0/1 por entrada (uint8); unpackbits
    expande cada entrada em 8 bits e trunca de volta a 2^n."""
    expanded = np.unpackbits(np.array(table, dtype=np.uint8))
    return list(expanded[:len(table)])

def corrupt_roll1(table):
    """Off-by-one no stream: g(E)=f(E-1 mod 2^n)."""
    return [table[E - 1] for E in range(len(table))]

def corrupt_gray(table):
    """Enumeracao em ordem Gray lida como natural: g(E)=f(gray(E))."""
    return [table[E ^ (E >> 1)] for E in range(len(table))]

for name, fn in [("pad/truncate unpackbits (so morde se 2^n nao multiplo de 8)", corrupt_pad_truncate),
                 ("expand/truncate unpackbits (0/1 -> 8 bits -> trunca)", corrupt_expand_truncate),
                 ("roll1 off-by-one g(E)=f(E-1)", corrupt_roll1),
                 ("ordem Gray g(E)=f(gray(E))", corrupt_gray)]:
    print(f"\n[corrupcao: {name}]")
    for n in (2, 3, 4, 6):
        aff_n = affine_mask_set(n)
        aff_to_non = 0
        example = None
        for m in sorted(aff_n):
            table = [(m >> E) & 1 for E in range(1 << n)]
            corr = fn(table)
            if not is_affine_table(corr, n):
                aff_to_non += 1
                if example is None:
                    example = (table, corr)
        print(f"  n={n}: afins={len(aff_n)} afim->nao-afim={aff_to_non}", end="")
        if example:
            print(f"  ex: {''.join(map(str,example[0]))} -> {''.join(map(str,example[1]))}")
        else:
            print()
    # contagem sobre TODAS as funcoes n=4 (bijecao preserva; many-to-one nao)
    cm_all = np.zeros(65536, dtype=np.uint32)
    for m in range(65536):
        table = [(m >> E) & 1 for E in range(16)]
        corr = fn(table)
        cm = 0
        for E, v in enumerate(corr):
            cm |= int(v) << E
        cm_all[m] = cm
    after = is_aff[cm_all]
    print(f"  n=4 todas: afins antes={int(aff_before.sum())} depois={int(after.sum())} "
          f"afim->nao={int(np.count_nonzero(aff_before & ~after))} "
          f"nao->afim={int(np.count_nonzero(~aff_before & after))}")

# Candidatos que so podem AUMENTAR contagem de afins (direcao 1651->2796):
# (i) fatiar a tabela: testar so a metade x_{n-1}=0 como funcao de n-1 vars.
#     Restricao de afim e afim; nao-afim pode virar afim na fatia.
# (ii) fold OR das metades: g(E)=f(E) OR f(E+2^(n-1)), testado em n-1 vars.
print("\n[corrupcao: fatia x_{n-1}=0 testada como n-1 variaveis]")
for n in (3, 4, 6):
    aff_n = affine_mask_set(n)
    aff_to_non = sum(1 for m in aff_n
                     if not is_affine_table([(m >> E) & 1 for E in range(1 << (n - 1))], n - 1))
    print(f"  n={n}: afins={len(aff_n)} afim->nao-afim na fatia={aff_to_non} (esperado 0: restricao)")
# n=4, todas as funcoes: quantas tem fatia afim (n=3)?
aff3 = affine_mask_set(3)
cnt_slice = sum(1 for m in range(65536) if (m & 0xFF) in aff3)
cnt_orfold = 0
for m in range(65536):
    low, high = m & 0xFF, (m >> 8) & 0xFF
    if (low | high) in aff3:
        cnt_orfold += 1
print(f"  n=4 todas: afins={int(aff_before.sum())} fatia-afim={cnt_slice} foldOR-afim={cnt_orfold}")
print("  (many-to-one: contagem pode subir; magnitude depende da amostra/suportes)")

# contraste: transpor reshape (2^(n/2) x 2^(n/2)) E permutacao de variaveis
n = 8
T2 = T.reshape(-1, 16, 16).transpose(0, 2, 1).reshape(-1, 256)
print(f"\n[contraste n=8] transposicao reshape 16x16 (= trocar grupos de variaveis): "
      f"vereditos que mudam={int(np.count_nonzero(affine_verdicts(T2) != base))}")

# ---------- ordem de enumeracao E (monitor streaming) ----------
# Se as linhas sao reordenadas mas os rotulos E acompanham, a funcao e a
# mesma e o veredito nao muda. Se o monitor cego assume posicao=E, ele
# testa g = f o pi (pi = ordem de chegada), permutacao ARBITRARIA do
# dominio: veredito pode virar. Permutacao de variaveis e o caso especial
# que preserva.
print("\n[ordem de enumeracao, n=4, monitor cego posicao=E]")
flip_examples = []
aff_list = sorted(aff)
transpositions = [(i, j) for i in range(16) for j in range(i + 1, 16)]
n_flip_pairs = 0
n_pairs = 0
for m in aff_list:
    table = [(m >> E) & 1 for E in range(16)]
    for (i, j) in transpositions:
        g = table.copy()
        g[i], g[j] = g[j], g[i]   # stream com posicoes i,j trocadas, lido como E natural
        n_pairs += 1
        if not is_affine_table(g, 4):
            n_flip_pairs += 1
            if len(flip_examples) < 3:
                flip_examples.append((table, i, j, g))
print(f"  funcoes afins x transposicoes de posicao: {n_pairs} pares, veredito vira em {n_flip_pairs}")
for table, i, j, g in flip_examples:
    print(f"    exemplo: f={''.join(map(str,table))} trocar posicoes {i}<->{j} -> g={''.join(map(str,g))} nao-afim")
print("  com rotulos E acompanhando as linhas: veredito identico por construcao (mesma funcao).")
