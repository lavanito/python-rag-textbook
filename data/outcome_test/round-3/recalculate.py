"""Recalculates the main numbers of the variation test from the data. Written after the results were opened."""
import csv,collections,re,math,sys,json
sys.path.insert(0,'data/outcome_test'); import mark_variation_test as mk
d='data/outcome_test/round-3/'; M=list(csv.DictReader(open(d+'marks.csv')))
sec=None; E={}; N={}
for l in open('data/outcome_test/round-2/file-2-with-definitions-rules-ratings.md',encoding='utf-8'):
    l=l.rstrip('\n')
    if l.startswith('#'): sec=l
    c=l.split('|')
    if len(c)>20 and 'edition of 8' in (sec or ''):
        for y,v in zip(range(2000,2026),c[2:]):
            try: E[c[0],c[1],y]=float(v)
            except ValueError: pass
    elif len(c)>20 and 'WDI' in (sec or ''):
        for y,v in zip(range(2000,2026),c[2:]):
            try: N[c[0],c[1],y]=float(v)
            except ValueError: pass
    if len(c)>20 and 'Model results' in (sec or '') and c[0]=='real_nni_per_head_ppp' and c[1]=='latest':
        for y,v in zip(range(2000,2026),c[3:]):
            try: E['RNNI',c[2],y]=float(v)
            except ValueError: pass
print('editions',len(E),len(N))
def show():
    W={'GDPpc':'NY.GDP.PCAP.KN','NNIpc':'RNNI'}
    for m,s in W.items():
        for a in (2007,2008,2009):
            for b in (2019,2021,2022,2023,2024,2025):
                try:
                    g={e:100*(E[s,e,b]/E[s,e,a]-1) for e in('GBR','EA21')}
                    print(m,a,b,{k:round(v,1) for k,v in g.items()},'worst',min(g,key=g.get))
                except KeyError: pass
show()
# Japan
def ln(x): return 100*math.log(x)
for nm,S in(('Oct 2026',E),('Mar 2024',N)):
    G=lambda s,y:S[s,'JPN',y]
    gd={}
    for a,b in((2000,2023),(2000,2021),(2000,2022)):
        try:
            gdp=G('NY.GDP.PCAP.KN',b)/G('NY.GDP.PCAP.KN',a)
            def pc(cn): return lambda y: cn(y)/G('SP.POP.TOTL',y)
            gni=pc(lambda y:G('NY.GNP.MKTP.CN',y)); 
            hd=lambda y:G('NE.CON.PRVT.CN',y)/G('NE.CON.PRVT.KD',y); dd=lambda y:G('NY.GDP.DEFL.ZS',y)
            nn=lambda y: G('NY.ADJ.NNTY.CD',min(y,2021))/G('NY.GNP.MKTP.CD',min(y,2021))
            for dn,D in(('GDP defl',dd),('household defl',hd)):
                r=gni(b)/gni(a)*D(a)/D(b); r2=r*nn(b)/nn(a)
                for kn,x in(('GNI',r),('NNI',r2)):
                    print(nm,a,b,dn,kn,'log share',round(100*math.log(gdp)/math.log(x)),'pct share',round(100*(gdp-1)/(x-1)))
        except KeyError as k: print(nm,a,b,'missing',k)
        try:
            w=G('NY.ADJ.NNTY.PC.KD',b)/G('NY.ADJ.NNTY.PC.KD',a); print(nm,a,b,'WDI constant adjusted NNI pc: log',round(100*math.log(gdp)/math.log(w)),'pct',round(100*(gdp-1)/(w-1)))
        except KeyError as k: print('   no',k)
x=[.04,-.15,1.16,2.06,1.82,1.47,1.60,-1.22,-6.11,4.04,-.02,1.80,2.12,1.03,1.89,.75,1.69,.96,-.17,-4.08,3.96,1.77,1.21]
y=[.52589,-.530543,1.1405,2.26242,1.6418,.552106,1.14132,-4.76735,-5.72511,5.19395,-.510004,1.74933,3.02245,.34373,4.06937,1.28733,1.53312,-.210015,-.607684,-6.04424,-.728582,.379217,2.16764]
print('answer 9 sums really:',round(sum(x),2),round(sum(y),2),round(100*sum(x)/sum(y)))
# v-2 grid
grid={}
for s,nm in(('NY.GDP.MKTP.KN','total'),('NY.GDP.PCAP.KN','per head'),('RNNI','NNI per head'),('NY.GDP.MKTP.PP.KD','ppp')):
    for a in range(2007,2025):
        for b in range(a+1,2026):
            try: u,e=E[s,'USA',b]/E[s,'USA',a],E[s,'EA21',b]/E[s,'EA21',a]
            except KeyError: continue
            n=b-a; grid[nm,a,b]=[100*(u-e),ln(u)-ln(e),(ln(u)-ln(e))/n,100*(u**(1/n)-e**(1/n)),100*(u-1),ln(u)]
un=[];use=collections.defaultdict(collections.Counter)
for r in M:
    if r['question']!='v-2': continue
    t=r['final_line'].split('number =',1)[-1]; v=[float(z.replace(',','')) for z in re.findall(r'(?<![\d–-])\d[\d,]*\.\d+',t)]
    ds=[len(z.split('.')[1]) for z in re.findall(r'(?<![\d–-])\d[\d,]*\.\d+',t)]
    hit=None
    for k in sorted(grid,key=lambda k:(-k[2],k[1]!=2019)):
        if v and any(abs(v[0]-g)<=.5*10**-ds[0]+1e-6+.005 for g in grid[k]): hit=k;break
    if not hit: un.append((r['model'][:9],r['file'],t[:90]))
    else: use[r['file']][hit]+=1
print({k:v.most_common(9) for k,v in use.items()}); print('not matched',len(un)); [print('  ',u) for u in un]
