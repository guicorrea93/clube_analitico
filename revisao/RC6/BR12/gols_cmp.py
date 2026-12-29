# gols por jogo (temporada+data+clubes) no commit atual x dfd9b513: confere que a renumeração dos partida_id não trocou gols de jogo
import csv,io,subprocess,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
def sh(c,s,a): return list(csv.DictReader(io.StringIO(subprocess.run(["git","show",f"{c}:data/coleta/{s}/pacote/{a}.csv"],capture_output=True).stdout.decode())))
for s in ["bra-rn-1","bra-pb-1","bra-ma-1"]:
    c=subprocess.run(["git","log","-1","--format=%h","origin/main","--",f"data/coleta/{s}/pacote"],capture_output=True,text=True).stdout.strip()
    out={}
    for cm in (c,"dfd9b513"):
        pk={p["id"]:(p["temporada"],p["mandante"],p["visitante"],p["gols_mandante"],p["gols_visitante"]) for p in sh(cm,s,"partidas")}
        out[cm]=collections.Counter((pk.get(g["partida_id"],("?",g["partida_id"])),g["clube"],g["jogador"],g["minuto"]) for g in sh(cm,s,"gols"))
    a,b=out[c],out["dfd9b513"]
    print(s,"gols só no atual:",sum((a-b).values()),"só na base:",sum((b-a).values()))
    for k,v in list((a-b).items())[:6]: print("  +",k,v)
    for k,v in list((b-a).items())[:6]: print("  -",k,v)
