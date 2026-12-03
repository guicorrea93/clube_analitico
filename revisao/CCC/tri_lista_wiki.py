"""Campeão e vice do tri-1 (banco) x 'List of Trinidad and Tobago football champions' (Wikipédia en)."""
import json, glob, re, sqlite3
f=glob.glob('data/cache/revisao/CCC/*List_of_Trinidad*')[0]
w=json.load(open(f,encoding='utf-8'))['parse']['wikitext']['*']
w=re.sub(r'<ref[^>]*>.*?</ref>|<ref[^/>]*/>','',w,flags=re.S)
lin=w.split('\n|-')
wiki={}
for b in lin:
    cel=[x.strip() for x in re.split(r'\n\|',b)][1:]
    if not cel: continue
    m=re.search(r'(\d{4}(?:&ndash;|–)?\d{0,4})',cel[0])
    if not m or 'colspan=5' in b: continue
    def nome(x):
        x=re.sub(r'.*\|(?=[^|]*$)','',x) if not x.startswith('[[') else x
        mm=re.search(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',x)
        return (mm.group(1) if mm else re.sub(r"'+",'',x)).strip()
    cs=[c for c in cel[1:] if not re.search(r'center\|\d|^\{\{center|^\d+$|^style=.*\|\s*\d+$',c)]
    t=m.group(1).replace('&ndash;','–')
    wiki[t]=(nome(cs[0]) if cs else '', nome(cs[1]) if len(cs)>1 else '')
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
q='''select temporada,(select nome from clube where clube_id=campeao_id),(select nome from clube where clube_id=vice_id) from edicao join competicao using(competicao_id) where slug='tri-1' order by ano_inicio'''
alias={'Defence Force':'Defence Force','Maple Club':'Maple','Queen\'s Park':'Queen\'s Park de Port of Spain','Everton':'Everton de Port of Spain','Police':'Police FC','Morvant Caledonia United':'Caledonia AIA','Caledonia AIA':'Caledonia AIA','Central':'Central FC','T&TEC':'T&TEC','Club Sando':'Club Sando'}
n=0
for t,ca,vi in c.execute(q):
    k=t.replace('/','–'); a=t[:4]
    cand=[x for x in wiki if x==t or x.startswith(a)]
    wk=wiki.get(cand[0]) if cand else None
    if not wk: print(t,'banco',ca,vi,'| wiki: --'); continue
    wc,wv=(alias.get(wk[0],wk[0]),alias.get(wk[1],wk[1]))
    ok_c = (ca or '').lower().startswith(wc.lower()[:6]) or wc.lower()[:6] in (ca or '').lower()
    ok_v = (not wv or 'unknown' in wv.lower()) or ((vi or '').lower()[:6]==wv.lower()[:6]) or (wv.lower()[:6] in (vi or '').lower())
    n+=1
    if not (ok_c and ok_v): print(t,'| banco:',ca,'/',vi,'| wiki',cand[0],':',wk[0],'/',wk[1])
print('conferidas',n)
