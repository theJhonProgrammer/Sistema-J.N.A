# V1-V4 ordem Qwen-Mestre 2026-12-31. i assinado; j_b clampado.
# ctz(0): matematica infinito; em C __builtin_ctz(0) indefinido.
from fractions import Fraction
import ipaddress, sys
print('python', sys.version.split()[0])
falhas=0
def chk(cond,msg):
    global falhas
    if not cond: falhas+=1; print('FALHA',msg)
# V1 V2
for p in range(33):
    h=32-p; i=p-24
    chk(3*h+4*i==p,f'V1 p={p}')
    chk(Fraction(256,1)/(Fraction(2)**i)==2**h,f'V2 p={p}')
print('V1 p=3h+4i todo p=0..32 i assinado OK; V2 C=2^h=256/2^i OK')
# V3
adm=[]
for k in range(33):
    if 32-k!=0 and 32%(32-k)==0:
        a=k//(32-k); adm.append((k,a))
        for p in range(33):
            chk(a*(32-p)+(a+1)*(p-k)==p,f'V3 k={k} p={p}')
print('V3 ancoras admissiveis (k,a)=',adm)
chk(adm==[(0,0),(16,1),(24,3),(28,7),(30,15),(31,31)],'V3 conjunto')
# V4
for p in range(33):
    mascara=0
    for b in range(4):
        jb=max(0,min(8,p-8*b)); Mb=2**jb-1; Cb=2**(8-jb)
        chk(Cb*(Mb+1)==256 and Cb*Mb==256-Cb,f'V4 p={p} b={b}')  # byte da mascara = C_b*M_b, nao M_b
        mascara=(mascara<<8)|(Cb*Mb)
    esperado=int(ipaddress.IPv4Network(f'0.0.0.0/{p}').netmask)
    chk(mascara==esperado,f'V4 mascara p={p}')
print('V4 por byte todo p,b + ipaddress OK')
print('falhas=',falhas)
sys.exit(1 if falhas else 0)
