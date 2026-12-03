# campeão/vice: pacote (edicoes.csv) x banco (edicao) x site (ED), nas 3 competições
from base import *
for S in ['uru-1','arg-1','par-1']:
    d=site(S); ped={r['temporada']:r for r in pacote(S,'edicoes')}
    ids=[e['id'] for e in d['EDS']]
    print('==',S,'pacote',len(ped),'site',len(ids), 'faltam no site', [t for t in ped if t not in ids][:10])
    for t in ped:
        p=ped[t]; e=ed_db(S,t)
        if t not in ids: continue
        ed,_=site_ed(d,t)
        pc,pv=p['campeao'] or None,p['vice'] or None
        dc,dv=e[1],e[2]
        sc,sv=ed['campeao'],ed['vice']
        if (pc,pv)!=(dc,dv) or (pc,pv)!=(sc,sv):
            print(' ',t,'PAC',(pc,pv),'DB',(dc,dv),'SITE',(sc,sv))
