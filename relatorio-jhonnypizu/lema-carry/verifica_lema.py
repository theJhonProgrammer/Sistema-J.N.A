# Verificacoes da nota 30-lema-carry.md (Python 3.12.3)
for b in [2,3,10]:
    k=5
    M=[[1 if i==t else (-(b-1) if i<t else 0) for i in range(k)] for t in range(k)]
    Mi=[[1 if i==t else ((b-1)*b**(t-1-i) if i<t else 0) for i in range(k)] for t in range(k)]
    prod=[[sum(M[t][j]*Mi[j][i] for j in range(k)) for i in range(k)] for t in range(k)]
    print(f"b={b} M*M^-1=I:", prod==[[1 if i==t else 0 for i in range(k)] for t in range(k)])
b,k=4,5; w=[b**(k-1-i) for i in range(k)]
print("reversao G:", [w[t]-(b-1)*sum(w[:t]) for t in range(k)])
print("forma fechada:", [(b+1)*b**(k-1-t)-b**k for t in range(k)])
w=[1,2,4]
def F(n):
    g=n^(n>>1); return sum(w[i]*((g>>i)&1) for i in range(3))
for n in range(3): print(f"Gray {n}->{n+1} dF={F(n+1)-F(n)}")
