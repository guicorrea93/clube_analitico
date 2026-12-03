"""Compara {{Football box}} (data, mandante, placar, visitante) de uma página da Wikipédia com o banco."""
import json, re, sys, sqlite3, unicodedata, datetime as dt
slug,temp,arq=sys.argv[1:4]
w=json.load(open(arq,encoding='utf-8'))['parse']['wikitext']['*']
def k(n): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower())
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
q='''select p.data,(select nome from clube where clube_id=p.mandante_id),(select nome from clube where clube_id=p.visitante_id),p.gols_mandante,p.gols_visitante,f.nome
from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) left join fase f on f.fase_id=p.fase_id where co.slug=? and e.temporada=?'''
J=list(c.execute(q,(slug,temp)))
def casa(n):
    n=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',n); kn=k(re.sub(r'\b(F\.?C\.?|S\.?C\.?|FA)\b','',n))
    for cl in {x[1] for x in J}|{x[2] for x in J}:
        if k(cl)==kn or (kn and (kn in k(cl) or k(cl) in kn)): return cl
    return None
def campo(b,nome):
    m=re.search(r'\|\s*'+nome+r'\s*=\s*([^\n]*)',b); return m.group(1).strip() if m else ''
def data(s):
    m=re.search(r'\{\{[Ss]tart date[^|]*\|(\d{4})\|(\d{1,2})\|(\d{1,2})',s)
    if m: return f'{int(m.group(1)):04d}-{int(m.group(2)):02d}-{int(m.group(3)):02d}'
    for fmt in ('%d %B %Y','%B %d, %Y'):
        try: return dt.datetime.strptime(re.sub(r'\[\[|\]\]|<[^>]+>','',s).strip(),fmt).date().isoformat()
        except ValueError: pass
    return s
for b in re.findall(r'\{\{[Ff]ootball box(.*?)\n\}\}',w,flags=re.S):
    d=data(campo(b,'date')); t1=casa(campo(b,'team1')); t2=casa(campo(b,'team2')); sc=re.search(r'(\d+)\s*[–-]\s*(\d+)',re.sub(r'\{\{[^}]*\}\}','',campo(b,'score'))) or (re.match(r'(\d+)\D*$',campo(b,'score1')+' ') and re.match(r'(\d+)\D*$',campo(b,'score2')+' ') and re.search(r'(\d+)\s*[–-]\s*(\d+)',campo(b,'score1').split()[0]+'-'+campo(b,'score2').split()[0]))
    if not (t1 and t2 and sc): print('  ?',campo(b,'team1')[:30],campo(b,'score'),campo(b,'team2')[:30]); continue
    L=[x for x in J if x[1]==t1 and x[2]==t2 and (x[3],x[4])==(int(sc.group(1)),int(sc.group(2)))]
    print(f'{d} {t1} {sc.group(0)} {t2} | banco:', [(x[0],x[5]) for x in L] or 'NÃO ACHOU', '| data ok' if L and any(x[0]==d for x in L) else '| DATA DIFERENTE')
