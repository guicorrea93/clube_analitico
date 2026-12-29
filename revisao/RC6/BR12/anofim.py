# ano_fim: lista, por edição com ano_fim != ano_inicio, os jogos do ano seguinte (pacote do commit)
import csv,io,subprocess,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
for slug in ["bra-rn-1","bra-pb-1","bra-ma-1"]:
    c=subprocess.run(["git","log","-1","--format=%h","origin/main","--",f"data/coleta/{slug}/pacote"],capture_output=True,text=True).stdout.strip()
    sh=lambda a: list(csv.DictReader(io.StringIO(subprocess.run(["git","show",f"{c}:data/coleta/{slug}/pacote/{a}.csv"],capture_output=True).stdout.decode())))
    ed=sh("edicoes"); pa=sh("partidas")
    by=collections.defaultdict(list)
    for p in pa: by[p["temporada"]].append(p)
    print("##",slug,c)
    for e in ed:
        t=e["temporada"]; ps=by[t]
        datas=sorted(p["data"] for p in ps if p["data"])
        nx=[p for p in ps if p["data"][:4]>e["ano_inicio"]]
        semd=sum(1 for p in ps if not p["data"])
        if e["ano_fim"]!=e["ano_inicio"] or (datas and datas[0][:4]!=e["ano_inicio"]):
            ini=[d for d in datas if d[:4]==e["ano_inicio"]]
            print(f" {t} {e['ano_inicio']}-{e['ano_fim']} jogos={len(ps)} semdata={semd} do ano: {ini[0] if ini else '-'}..{ini[-1] if ini else '-'} | ano seguinte {len(nx)}: "+", ".join(f"{p['data']} {p['mandante']}x{p['visitante']} ({p['fase']})" for p in nx[:4]))
