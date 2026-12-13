# M3b opcao A: a=E[3:0] b=E[7:4] c=E[11:8] d=E[15:12], 65535 passos.
# Pesos fanout reais (consumidores RTL): ripple t1,t2 peso1;
# csa s1,c1 peso2 (alimentam xor s2 E maioria c2), s2,c2 peso1.
def nodes(E):
    a=E&15; b=(E>>4)&15; c=(E>>8)&15; d=(E>>12)&15
    t1=a+b; t2=t1+c; sr=t2+d
    s1=a^b^c; c1=(a&b)|(a&c)|(b&c)
    c1s=c1<<1; s2=s1^c1s^d; c2=(s1&c1s)|(s1&d)|(c1s&d)
    sc=s2+(c2<<1)
    assert sr==sc==a+b+c+d
    return sr,(t1,t2),sc,(s1,c1,s2,c2)
def pc(x): return bin(x).count('1')
def run(order):
    seq=list(range(65536)) if order=='natural' else [i^(i>>1) for i in range(65536)]
    T=dict(rp=0,ri=0,cp=0,ci=0,riw=0,ciw=0)
    peak=dict(r=0,c=0,ri=0,ci=0,rw=0,cw=0)
    prev=nodes(seq[0])
    for E in seq[1:]:
        cur=nodes(E)
        rp=pc(cur[0]^prev[0]); cp=pc(cur[2]^prev[2])
        ri=sum(pc(x^y) for x,y in zip(cur[1],prev[1]))
        ci_parts=[pc(x^y) for x,y in zip(cur[3],prev[3])]
        ci=sum(ci_parts); ciw=2*ci_parts[0]+2*ci_parts[1]+ci_parts[2]+ci_parts[3]
        T['rp']+=rp;T['ri']+=ri;T['cp']+=cp;T['ci']+=ci;T['riw']+=ri;T['ciw']+=ciw
        peak['r']=max(peak['r'],rp+ri); peak['c']=max(peak['c'],cp+ci)
        peak['ri']=max(peak['ri'],ri); peak['ci']=max(peak['ci'],ci)
        peak['rw']=max(peak['rw'],rp+ri); peak['cw']=max(peak['cw'],cp+ciw)
        prev=cur
    print(order,T,'rip_total',T['rp']+T['ri'],'csa_total',T['cp']+T['ci'],
          'csa_total_fanout',T['cp']+T['ciw'],'peak',peak)
run('natural'); run('gray')
# divNu forma fechada 2.1: n=d*S+D_B(n), q=S+floor(D_B/d), r=D_B mod d
import random
random.seed(20261213); bad=0
for w in range(1,17):
    B=1<<w; d=B-1
    for n in [0,1,d-1,d,d+1,127,1000,65535]+[random.randrange(1<<20) for _ in range(2000)]:
        S=0; m=n
        while m>=B: m//=B; S+=m
        DB=0; m=n
        while m: DB+=m%B; m//=B
        q=S+DB//d; r=DB%d
        if n!=d*S+DB or q!=n//d or r!=n%d: bad+=1
print('divNu_closed_form bad=',bad)
