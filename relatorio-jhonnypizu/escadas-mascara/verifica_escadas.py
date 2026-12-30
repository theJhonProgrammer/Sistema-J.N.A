#!/usr/bin/env python3
"""Auditoria QUADTREE-JNA v3.0 — 2026-12-31
Verifica por execução as descobertas da conversa Jhonatan <-> Jhonny PIZU:
as tres escalas da mascara CIDR, mascara sem tabela, usos do ctz,
e re-audita as alegacoes ja verificadas por Jhonny (CIDR, overflow,
agregacao, stride). Aritmetica exata com Fraction; exaustivo onde finito.
"""
from fractions import Fraction as F
import ipaddress

ok = 0
fail = 0

def check(nome, cond):
    global ok, fail
    if cond:
        ok += 1
        print(f"OK   {nome}")
    else:
        fail += 1
        print(f"FALHA {nome}")

def ctz(x):
    if x == 0:
        return 10**9  # infinito pratico: todos os bits zero
    return (x & -x).bit_length() - 1

print("== 1. As tres escalas (descoberta de Jhonatan) ==")
A = [F(0), F(8), F(12), F(14), F(15), F(31, 2), F(63, 4)]   # [0;8;12;14;15;15,5;15,75]
B = [F(0), F(128), F(192), F(224), F(240), F(248), F(252)]  # ultimo byte da mascara /24../30
C = [F(256), F(128), F(64), F(32), F(16), F(8), F(4)]       # tamanho do bloco
D = [F(16), F(8), F(4), F(2), F(1), F(1, 2), F(1, 4)]       # escala binaria com 0,5 e 0,25

check("A * 16 == B (primeira escala x16 = mascara)", [a * 16 for a in A] == B)
check("B / C * D == A (cancelamento: D = C/16, sobra B/16)", [b / c * d for b, c, d in zip(B, C, D)] == A)
check("D == C / 16", [c / 16 for c in C] == D)
check("B + C == 256 em toda linha (o corte: cabeca + cauda = byte)", all(b + c == 256 for b, c in zip(B, C)))
check("A_i == 16 - 16/2^i (escada do maxInfo, i=0..6)", A == [16 - F(16, 2**i) for i in range(7)])
check("B_i == 256 - 2^(8-i) (mascara sem tabela, i=0..6)", B == [256 - 2**(8 - i) for i in range(7)])
check("C_i == 2^(8-i) (bloco = 2^h, h=8-i)", C == [F(2**(8 - i)) for i in range(7)])
# Observacao do auditor (derivada aqui, nao alegada na conversa):
# byte da mascara = bloco * Mersenne: B_i = 2^(8-i) * (2^i - 1)
check("B_i == 2^(8-i) * (2^i - 1) [mascara = bloco x Mersenne]", B == [F(2**(8 - i) * (2**i - 1)) for i in range(7)])
check("A_i == 16 * (2^i - 1)/2^i [escada = Mersenne normalizado]", A == [16 * F(2**i - 1, 2**i) for i in range(7)])

print("\n== 2. Mascara sem tabela para todo prefixo ==")
check("mascara32 = 2^32 - 2^(32-p) == netmask do ipaddress, p=0..32",
      all((2**32 - 2**(32 - p)) == int(ipaddress.IPv4Network(f"0.0.0.0/{p}").netmask) for p in range(33)))
check("ultimo byte = 256 - 2^(32-p) para p=24..32",
      all((256 - 2**(32 - p)) == int(ipaddress.IPv4Network(f"0.0.0.0/{p}").netmask) % 256 for p in range(24, 33)))
check("/27 -> 255.255.255.224", str(ipaddress.IPv4Network("0.0.0.0/27").netmask) == "255.255.255.224")
check("/25 -> 255.255.255.128 (256-128=128, conta do Jhonatan)", 256 - 2**(32 - 25) == 128)
check("/19 -> 255.255.224.0 (mesma conta, outro byte)", str(ipaddress.IPv4Network("0.0.0.0/19").netmask) == "255.255.224.0")
check("/13 -> 255.248.0.0", str(ipaddress.IPv4Network("0.0.0.0/13").netmask) == "255.248.0.0")
check("tabela padrao /24../30 == [0,128,192,224,240,248,252]",
      [int(ipaddress.IPv4Network(f"0.0.0.0/{p}").netmask) % 256 for p in range(24, 31)] == [int(b) for b in B])

print("\n== 3. Exemplo CIDR 192.168.1.200/27 (re-auditoria) ==")
net = ipaddress.IPv4Network("192.168.1.200/27", strict=False)
check("rede == 192.168.1.192", str(net.network_address) == "192.168.1.192")
check("broadcast == 192.168.1.223", str(net.broadcast_address) == "192.168.1.223")
check("bloco == 32", net.num_addresses == 32)
h = 32 - 27
check("corte: 200 = cabeca 110 (6) + cauda 01000 (8)", (200 >> h, 200 & (2**h - 1)) == (6, 8))
check("rede = cauda zerada: 6<<5 = 192", (200 >> h) << h == 192)
check("broadcast = cauda cheia: (6<<5)|31 = 223", ((200 >> h) << h) | (2**h - 1) == 223)
check("ctz(192)=6, ctz(193)=0, ctz(200)=3", (ctz(192), ctz(193), ctz(200)) == (6, 0, 3))
check(".191->.192: ctz(192)=6 >= 5 muda de rede; .192->.193: ctz(193)=0 < 5 nao muda",
      ctz(192) >= h and ctz(193) < h)
check(".192 e rede valida ate /26 (ctz=6); /27 tambem; /25 nao",
      ctz(192) >= 6 and ctz(192) >= 5 and not ctz(192) >= 7)
check(".200 so e rede de /29 para baixo (ctz=3)", ctz(200) >= 3 and not ctz(200) >= 4)

print("\n== 4. Alinhamento por ctz (exaustivo, byte inteiro) ==")
check("x e inicio de bloco 2^h <=> ctz(x) >= h, para todo x=0..255, h=0..8",
      all((x % 2**h == 0) == (ctz(x) >= h) for h in range(9) for x in range(256)))
check("maior bloco alinhado comecando em x tem tamanho 2^ctz(x) (x>0, ate 256)",
      all(2**ctz(x) == max(2**h for h in range(9) if x % 2**h == 0) for x in range(1, 256)))

print("\n== 5. Varredura: rede muda <=> ctz(proximo) >= h (exaustivo) ==")
check("para todo h=1..8, x=0..254: (x>>h != (x+1)>>h) <=> ctz(x+1) >= h",
      all(((x >> h) != ((x + 1) >> h)) == (ctz(x + 1) >= h) for h in range(1, 9) for x in range(255)))

print("\n== 6. Agregacao (re-auditoria) ==")
def menor_cidr_cobrindo(ini, fim):
    for p in range(32, -1, -1):
        n = ipaddress.IPv4Network(f"192.168.1.{ini}/{p}", strict=False)
        if int(n.network_address) % 256 <= ini and int(n.broadcast_address) % 256 >= fim:
            return p, int(n.network_address) % 256, int(n.broadcast_address) % 256
    return None
check(".0/.32/.64/.96 (4x /27) agrega num /25 (0..127)", menor_cidr_cobrindo(0, 127) == (25, 0, 127))
check(".32/.64/.96/.128 atravessa dois /25: menor bloco unico e /24 (0..255), nao agrega",
      menor_cidr_cobrindo(32, 159) == (24, 0, 255))
check("alinhamento explica: ctz(0)>=7, ctz(32)=5 < 7 (nao e borrow)", ctz(0) >= 7 and ctz(32) == 5)

print("\n== 7. Overflow CF/OF (re-auditoria, 8 bits) ==")
def flags8(a, b):
    r = a + b
    cf = int(r > 0xFF)
    of = int(((a ^ r) & (b ^ r) & 0x80) != 0)
    return cf, of
check("0xFF+0xFF: CF=1, OF=0 (-1 + -1 = -2 cabe)", flags8(0xFF, 0xFF) == (1, 0))
check("0x7F+0x01: CF=0, OF=1 (127+1 nao cabe em signed)", flags8(0x7F, 0x01) == (0, 1))
check("OF nao e travessia de fronteira: existe CF=1,OF=0 e CF=0,OF=1",
      flags8(0xFF, 0xFF) != flags8(0x7F, 0x01))

print("\n== 8. Stride (re-auditoria, linha de 64 B) ==")
def cruzamentos(passo, n=256, linha=64):
    atual, eventos = -1, 0
    for i in range(n):
        endereco = i * passo
        if endereco // linha != atual:
            eventos += 1
            atual = endereco // linha
    return eventos
check("passo 64, linha 64: 256/256 cruzamentos", cruzamentos(64) == 256)
check("passo 1, linha 64: 4/256 = 2^-6 (lei 2^-t so com passo 1)", cruzamentos(1) == 4 and F(4, 256) == F(1, 2**6))

print("\n== 9. Aritmetica avulsa citada ==")
check("3 x 32 == 4 x 24 == 96", 3 * 32 == 4 * 24 == 96)
check("familia Mersenne 1,3,7,15,31 == 2^k-1, k=1..5", [2**k - 1 for k in range(1, 6)] == [1, 3, 7, 15, 31])

print(f"\nRESULTADO: {ok} OK, {fail} FALHA")
raise SystemExit(1 if fail else 0)
