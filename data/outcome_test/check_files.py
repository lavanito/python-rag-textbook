"""Recalculate every model result from the figures in file 1 alone."""
import math,json,collections
d={};ed=None
for l in open('file-1-data-and-passages.md',encoding='utf-8'):
    if l.startswith('## '): ed='archive' if 'March 2024' in l else 'latest'
    if l.startswith('# Passages'): break
    c=l.rstrip('\n').split('|')
    if len(c)==28 and c[0]!='series':
        for y,v in zip(range(2000,2026),c[2:]):
            if v: d[(ed,c[0],c[1],y)]=float(v)
def calc(e,y,m,ed):
    g=lambda s,yy=y:d[(ed,s,e,yy)]
    def ratio(yy):
        k=max(t for t in range(2000,yy+1) if (ed,'NY.ADJ.NNTY.CD',e,t) in d); return g('NY.ADJ.NNTY.CD',k)/g('NY.GNP.MKTP.CD',k)
    nni=lambda yy:g('NY.GNP.MKTP.CN',yy)*ratio(yy)
    hd=lambda yy:g('NE.CON.PRVT.CN',yy)/g('NE.CON.PRVT.KD',yy)
    r=lambda yy:nni(yy)/hd(yy)/g('SP.POP.TOTL',yy)
    ln=lambda f:100*math.log(f(y)/f(y-1))
    h=lambda yy:g('emp_millions',yy)*1e6*g('avh_hours',yy)
    vol=lambda yy:g('NY.GDP.MKTP.KN',yy); pop=lambda yy:g('SP.POP.TOTL',yy); gdp=lambda yy:g('NY.GDP.MKTP.CN',yy)
    nh=lambda:nni(2021)/g('PA.NUS.PRVT.PP',2021)/pop(2021)*r(y)/r(2021)
    if m=='nni_growth':
        o={'value':ln(r),'C1a':ln(lambda t:nni(t)/gdp(t)),'C2':ln(lambda t:gdp(t)/vol(t))-ln(hd),'C4':ln(lambda t:vol(t)/pop(t))}
        if ed=='latest' and y<=2023: o.update(C4a=ln(lambda t:vol(t)/h(t)),C4b=ln(lambda t:g('avh_hours',t)),C4c=ln(lambda t:g('emp_millions',t)/pop(t)))
        return o
    if m=='trend_gap':
        q=lambda t:vol(t)/pop(t); gr=math.log(q(2007)/q(2000))/7; return {'value':100*(q(y)/(q(2007)*math.exp(gr*(y-2007)))-1)}
    return {'value':{'gni_per_head_ppp':lambda:g('NY.GNP.PCAP.PP.CD'),'population':lambda:pop(y),'gdp_per_hour':lambda:g('NY.GDP.MKTP.PP.KD')/h(y),
     'real_gdp_growth':lambda:ln(vol),'gdp_per_head_ppp':lambda:gdp(y)/g('PA.NUS.PPP')/pop(y),'gni':lambda:g('NY.GNP.MKTP.CD'),'average_hours':lambda:g('avh_hours'),
     'real_nni_per_head_ppp':nh,'real_nni_per_hour':lambda:nh()*pop(y)/h(y),'employment_rate':lambda:100*g('emp_millions')*1e6/pop(y),
     'spending_components':lambda:100*g('NE.CON.PRVT.CN')/gdp(y)}[m]()}
F=json.load(open('/home/claude/python-rag-textbook/app/data/figures.json'))['results']
n=collections.Counter();bad=[]
for k,x in F.items():
    e,y,m,ed=k.split('|')
    if e=='IRL' or x.get('value') is None: continue
    try:o=calc(e,int(y),m,ed)
    except Exception as z: bad.append((k,repr(z)));continue
    for p,v in o.items():
        w=x['value'] if p=='value' else (x.get('parts') or {}).get(p)
        if w is None: continue
        n[m]+=1
        tol=.01 if m in('nni_growth','real_gdp_growth','trend_gap') else abs(w)*1e-4
        if abs(v-w)>tol: bad.append((k,p,round(v,4),round(w,4)))
print(sum(n.values()),'checked',dict(n)); print(len(bad),'differ',bad[:25])
