import re,random,statistics as st,csv,json
def parse(path):
    ins=[];outs=[];gates=[]
    for line in open(path):
        line=line.strip()
        if not line or line.startswith('#'): continue
        m=re.match(r'INPUT\((\w+)\)',line)
        if m: ins.append(m.group(1)); continue
        m=re.match(r'OUTPUT\((\w+)\)',line)
        if m: outs.append(m.group(1)); continue
        m=re.match(r'(\w+)\s*=\s*(\w+)\(([^)]*)\)',line)
        if m: gates.append((m.group(1),m.group(2),[x.strip() for x in m.group(3).split(',')]))
    return ins,outs,gates
def evaluate(ins,gates,assign):
    v=dict(zip(ins,assign))
    for name,op,args in gates:
        a=[v[x] for x in args]
        if op=='AND': r=int(all(a))
        elif op=='OR': r=int(any(a))
        elif op=='NAND': r=int(not all(a))
        elif op=='NOR': r=int(not any(a))
        elif op=='XOR': r=sum(a)%2
        elif op=='NOT': r=1-a[0]
        elif op=='BUFF': r=a[0]
        else: raise ValueError(op)
        v[name]=r
    return v
def nodes_of(gates): return [g[0] for g in gates]
def activity(ins,gates,perm,segments):
    # perm[pos]=input index at counter bit pos (pos0 fastest)
    nodes=nodes_of(gates); total=0; peak=0; steps=0
    for start,length in segments:
        prev=None
        for n in range(start,start+length):
            assign=[0]*len(ins)
            for pos,idx in enumerate(perm): assign[idx]=(n>>pos)&1
            v=evaluate(ins,gates,assign)
            if prev is not None:
                ch=sum(1 for nd in nodes if v[nd]!=prev[nd])
                total+=ch; peak=max(peak,ch); steps+=1
            prev=v
    return total/steps,peak
def influence(ins,gates,samples):
    nodes=nodes_of(gates); infl=[0]*len(ins)
    for assign in samples:
        base=evaluate(ins,gates,assign)
        for i in range(len(ins)):
            a2=assign.copy(); a2[i]^=1
            v=evaluate(ins,gates,a2)
            infl[i]+=sum(1 for nd in nodes if v[nd]!=base[nd])
    return [x/len(samples) for x in infl]
results={}
for name in ('c17','c432'):
    ins,outs,gates=parse(f'/home/hatch/pizu/bench/{name}.bench')
    k=len(ins); rng=random.Random(20261230)
    if name=='c17':
        segments=[(0,32)]
        samples=[[ (n>>i)&1 for i in range(k)] for n in range(32)]
    else:
        segments=[(rng.randrange(0,2**k-4096),4096) for _ in range(8)]
        samples=[[rng.randrange(2) for _ in range(k)] for _ in range(2000)]
    infl=influence(ins,gates,samples)
    heur=sorted(range(k),key=lambda i: infl[i])  # menor influencia -> bit mais rapido
    orig=list(range(k))
    rand_means=[];rand_peaks=[]
    for r in range(300):
        p=list(range(k)); rng.shuffle(p)
        m,pk=activity(ins,gates,p,segments); rand_means.append(m); rand_peaks.append(pk)
    om,opk=activity(ins,gates,orig,segments)
    hm,hpk=activity(ins,gates,heur,segments)
    results[name]=dict(inputs=k,gates=len(gates),orig=[om,opk],heur=[hm,hpk],
        rand_median=st.median(rand_means),rand_mean=st.mean(rand_means),
        rand_min=min(rand_means),rand_peak_median=st.median(rand_peaks),
        heur_perm=[ins[i] for i in heur],influence={ins[i]:round(infl[i],3) for i in range(k)})
    print(name,results[name])
json.dump(results,open('/home/hatch/pizu/results/teste2_fiacao/resultados.json','w'),indent=1)
