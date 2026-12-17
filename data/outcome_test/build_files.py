"""Build the two files for the strong-language-model test (17 Dec 2026)."""
import csv, json, sys
sys.path[:0] = ['/home/claude/nni-model', '/home/claude/python-rag-textbook']
import nni_model.data as D
from nni_model.measures import household_ppp
T='/home/claude/python-rag-textbook/'; N='/home/claude/nni-model/nni_model/data/'
E=['USA','EA21','GBR','CHN','IND','JPN']; NAME=dict(USA='United States',EA21='euro area (21 members)',GBR='United Kingdom',CHN='China',IND='India',JPN='Japan')
Y=list(range(2000,2026))
sig=lambda v:'' if v is None else f'{float(v):.6g}' if abs(float(v))<1e6 else str(int(float(f'{float(v):.6g}')))
titles={r[0]:r[1] for r in csv.reader(open(T+'data/series/wdi_titles.csv',encoding='utf-8'))}
latest=D.latest_snapshot(); arch={}
pwt={(r['economy'],int(r['year'])):r for r in csv.DictReader(open(N+'pwt/pwt110_hours.csv'))}
def euro_area():
    """Add the euro area series that the model builds elsewhere, so that both files carry the same data."""
    g,M=latest.get,D.EURO_MEMBERS
    D.load_csv(N+'wdi/wdi_latest_2026-10-08_euro_members_ppp.csv',latest)
    figures=json.load(open(T+'app/data/figures.json'))['results']
    for y in Y:
        gdp,vol,pop=(g('EA21',x,y) for x in('NY.GDP.MKTP.CN','NY.GDP.MKTP.KN','SP.POP.TOTL'))
        fx=g('DEU','PA.NUS.FCRF',y)
        new={'NY.GDP.MKTP.PP.KD':D.total(latest,'NY.GDP.MKTP.PP.KD',y),'NY.GDP.DEFL.ZS':100*gdp/vol,'NY.GDP.PCAP.KN':vol/pop,
             'PA.NUS.FCRF':fx,'NY.GDP.MKTP.CD':gdp/fx if fx else None,
             'PA.NUS.PPP':gdp/sum(g(m,'NY.GDP.MKTP.CN',y)/g(m,'PA.NUS.PPP',y) for m in M),
             'PA.NUS.PRVT.PP':household_ppp(latest,'EA21',y),
             'NY.GNP.PCAP.PP.CD':(figures.get(f'EA21|{y}|gni_per_head_ppp|latest') or {}).get('value')}
        for k,v in new.items():
            if v is not None: latest.set('EA21',k,y,v)
        if (M[0],y) in pwt:
            f=lambda k:sum(float(pwt[(m,y)][k]) for m in M)
            pwt[('EA21',y)]={'emp_millions':f('emp_millions'),'rgdpo':f('rgdpo'),'rgdpna':f('rgdpna'),'avh_hours':g('EA21','PWT.AVH',y)}
euro_area()
for r in csv.DictReader(open(N+'wdi/wdi_archive_202403.csv')): arch[(r['economy'],r['series'],int(r['year']))]=r['value']
SER=sorted({r['series'] for r in csv.DictReader(open(N+'wdi/wdi_latest_2026-10-08.csv'))})
PW={'rgdpo':'rgdpo: output-side real GDP at chained PPPs','rgdpna':'rgdpna: real GDP at constant national prices','emp_millions':'emp: persons engaged, millions','avh_hours':'avh: average annual hours worked by persons engaged'}
def row(*c): return '|'.join(str(x) for x in c)
def data():
    o=['# Data','','Values are separated by "|". An empty value means not available. Years run from 2000 to 2025.','The euro area figures are built from the 21 members.','','## World Bank World Development Indicators (WDI), edition of 8 October 2026','',row('series','economy',*Y)]
    for s in SER:
        o.append(f'[{s}: {titles.get(s,"")}]')
        for e in E:
            v=[latest.get(e,s,y) for y in Y]; f=(lambda x:'' if x is None else str(int(float(x)))) if s=='SP.POP.TOTL' else sig
            if any(x is not None for x in v): o.append(row(s,e,*map(f,v)))
    o+=['','## World Bank World Development Indicators (WDI), edition of March 2024 (no euro area figures)','',row('series','economy',*Y)]
    for s in SER:
        for e in E:
            v=[arch.get((e,s,y)) or None for y in Y]; f=(lambda x:'' if x is None else str(int(float(x)))) if s=='SP.POP.TOTL' else sig
            if any(v): o.append(row(s,e,*map(f,v)))
    o+=['','## Penn World Table 11.0 (to 2023)','',row('series','economy',*Y)]
    for k,t in PW.items():
        o.append(f'[{t}]')
        for e in E:
            v=[(pwt.get((e,y)) or {}).get(k) or None for y in Y]
            if any(v): o.append(row(k,e,*map(sig,v)))
    return o
def passages():
    o=['','# Passages','','Quoted from published manuals and papers. Each starts with its id.','']
    for l in open(T+'data/corpus/passages.jsonl',encoding='utf-8'):
        p=json.loads(l); o+=[f"[{p['id']}] ({p['source']}; {p.get('edition') or ''})",p['text'],'']
    return o
def knowledge():
    F=json.load(open(T+'app/data/figures.json')); o=['# How to use this file','',
    '1. Choose the measure that the question asks for. If it is not in the model results below, calculate it from the data and show the formula.',
    '2. If neither is possible, say so first. If you then give the nearest measure, say that it is not the one asked for.',
    '3. With every figure, state its source, edition and data quality rating, and the reason for the rating if it is not High.',
    '4. A level and a change are different answers. Give the one asked for.',
    '5. "Last year" and "latest" mean the last year in the data for that economy and measure. State the year.',
    '6. Compare editions only for the same measure, economy and year, and name both editions.',
    '7. Cite the passage id for each statement taken from a passage.',
    '8. If the question cannot be answered from this file, say so and name the data needed.','',
    '# Which series to use','',
    '- Growth in real output: WDI NY.GDP.MKTP.KN, or PWT rgdpna. Never rgdpo: its growth mixes in changes in relative prices, so it is used for levels only.',
    '- Levels across economies: a series converted with purchasing power parities (PPPs), never with market exchange rates.',
    '- Growth over time in one economy: the economy\'s own constant prices. Current-PPP figures include inflation.',
    '- A ratio of two economies at current PPPs and the same ratio at constant PPPs can move differently. Say which is used.',
    '- PPPs after 2021 are extrapolated from the ICP 2021 benchmark.',
    '- Output per hour: real GDP divided by persons engaged times average hours. Hours end in 2023.',
    '- Net national income (NNI): WDI adjusted NNI, which deducts depreciation and depletion, is published to 2021 (United Kingdom 2018). After that, GNI times the last published ratio of NNI to GNI; flag it as a nowcast.',
    '- India: the source of the employment data changes in 2019; GDP is on a new base from 2022.',
    '- The two WDI editions show which values changed, not when they were first published.','','# Definitions','']
    for r in csv.DictReader(open(T+'data/definitions.csv',encoding='utf-8')):
        m=F['measures'][r['measure']]; o+=[f"**{m['description']}** ({m.get('unit','')}). {r['means']} What it leaves out: {r['leaves_out']} See {r['passages']}.",'']
    o+=['# Formulas','']+open('/home/claude/nni-model/METHOD.md',encoding='utf-8').read().split('## Levels',1)[1].replace('\n## ','\n### ').split('\n')
    o+=['# Model results (NNI model 0.9.0)','',row('measure','edition','economy',*Y)]
    R=F['results']; parts=F['part_names']
    for m in F['measures']:
        o.append(f"[{m}: {F['measures'][m]['description']}; {F['measures'][m].get('unit','')}]")
        for ed in('latest','archive'):
            for e in E:
                v=[R.get(f'{e}|{y}|{m}|{ed}') for y in Y]
                if not any(v): continue
                o.append(row(m,ed,e,*['' if x is None or x.get('value') is None else sig(x['value']) for x in v]))
                if any(x and x.get('parts') for x in v):
                    for k,n in parts.items():
                        o.append(row(n,ed,e,*['' if not x or (x.get('parts') or {}).get(k) is None else f"{x['parts'][k]:.2f}" for x in v]))
    o+=['','# Data quality ratings','','Each measure and economy: years, rating, reason.','']
    for m in F['measures']:
        for e in E:
            runs=[]
            for y in Y:
                x=R.get(f'{e}|{y}|{m}|latest')
                if not x: continue
                k=(x['dqr_band'],F['reasons'][x['dqr_reason']])
                if runs and runs[-1][2]==k: runs[-1][1]=y
                else: runs.append([y,y,k])
            for a,b,(band,why) in runs: o.append(f'- {m}, {e}, {a}-{b}: {band}. {why}')
    return o+['']
a='\n'.join(['# National income data and passages','']+data()+passages())
b='\n'.join(['# National income data, passages, definitions, rules and ratings','']+knowledge()+data()+passages())
open('file-1-data-and-passages.md','w',encoding='utf-8').write(a); open('file-2-with-definitions-rules-ratings.md','w',encoding='utf-8').write(b)
for n,t in(('1',a),('2',b)): print(n,len(t),'characters, about',len(t)//3,'tokens')
