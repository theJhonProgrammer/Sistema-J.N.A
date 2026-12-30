# Verificacao exaustiva das formulas (Python) - NAO e sintese
def A(m,c,d,u): return m*1000+c*100+d*10+u
def B(m,c,d,u): return ((m<<10)-(m<<4)-(m<<3)) + ((c<<6)+(c<<5)+(c<<2)) + ((d<<3)+(d<<1)) + u  # 1000=1024-16-8; 100=64+32+4; 10=8+2
def C(m,c,d,u): return ((m*10+c)*10+d)*10+u
def D(m,c,d,u):
    s=8*m+4*c+10*d+u; alta=31*m+3*c+(s>>5); baixa=s&31
    return (alta<<5)|baixa
def E(m,c,d,u):
    # double dabble invertido: shift right com subtracao de 3 se digito>=8
    bcd=(m<<12)|(c<<8)|(d<<4)|u; out=0
    for i in range(14):
        out|= (bcd&1)<<i; bcd>>=1
        for sh in (0,4,8,12):
            dig=(bcd>>sh)&15
            if dig>=8: bcd-= 3<<sh
    return out
for nome,lim in (('3dig',1000),('4dig',10000)):
    erros={k:0 for k in 'ABCDE'}
    for n in range(lim):
        m,c,d,u=n//1000,(n//100)%10,(n//10)%10,n%10
        for k,f in zip('ABCDE',(A,B,C,D,E)):
            if f(m,c,d,u)!=n: erros[k]+=1
    print(nome,'erros',erros)
