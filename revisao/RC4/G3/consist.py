from comum import *
import collections
for S in ["eng-1","esp-1","ita-1","ger-1","fra-1","por-1"]:
    # pacote x banco: classificacao_final
    pb=collections.defaultdict(list)
    for x in pac(S,"classificacao_final"): pb[x["temporada"]].append((int(x["posicao"]) if x["posicao"] else None,x["clube"],x["pontos"] and int(x["pontos"]),int(x["ajuste_pontos"] or 0),x["situacao"] or None))
    bb=collections.defaultdict(list)
    for t,pos,c,pts,aj,sit in q("select e.temporada,cf.posicao,c.nome,cf.pontos,cf.ajuste_pontos,cf.situacao from classificacao_final cf join edicao e using(edicao_id) join competicao co using(competicao_id) join clube c using(clube_id) where slug=?",S):
        bb[t].append((pos,c,pts,aj or 0,sit))
    dif=[t for t in pb if sorted(pb[t],key=str)!=sorted(bb[t],key=str)]
    # campeão/vice pacote x banco x site
    pe={x["temporada"]:(x["campeao"] or None,x["vice"] or None) for x in pac(S,"edicoes")}
    be={t:(c,v) for t,c,v in q("select e.temporada,(select nome from clube where clube_id=e.campeao_id),(select nome from clube where clube_id=e.vice_id) from edicao e join competicao co using(competicao_id) where slug=?",S)}
    se={e["id"]:(ed["campeao"],ed["vice"]) for e,ed in zip(site(S)["EDS"],site(S)["ED"])}
    d2=[(t,pe[t],be.get(t)) for t in pe if pe[t]!=be.get(t)]
    d3=[(t,be[t],se[t]) for t in se if se[t]!=be.get(t)]
    # site tab ordem x banco
    d4=[]
    for e in site(S)["EDS"]:
        so=[r[0] for r in sorted([r for r in e["tab"] if r[1] is not None],key=lambda r:r[1])]
        bo=[c for p,c,*_ in sorted(bb[e["id"]],key=lambda x:(x[0] is None,x[0] or 0))]
        if so!=bo[:len(so)]: d4.append(e["id"])
    print(S,"cf pac!=banco:",dif[:5],"| camp/vice pac!=banco:",d2[:3],"| site!=banco:",d3[:4],"| ordem site!=banco:",d4[:6])
