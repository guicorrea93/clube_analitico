"""Estádio/cidade dos jogos da Wikipédia, fonte dos gols e nomes_fonte dos clubes (b3df63f7) nos pacotes da letra b."""
import csv, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
for s in sys.argv[1:]:
    P = f"data/coleta/{s}/pacote/"
    js = list(csv.DictReader(open(P + "partidas.csv", encoding="utf-8")))
    ids = {j["id"]: j for j in js}
    wiki = [j for j in js if not j["fonte"].startswith("RSSSF")]
    ec = Counter((j["estadio"], j["cidade"]) for j in wiki)
    gf = Counter((ids[g["partida_id"]]["fonte"], g["fonte"]) for g in csv.DictReader(open(P + "gols.csv", encoding="utf-8")))
    nf = Counter(p.split(":")[0] for c in csv.DictReader(open(P + "clubes.csv", encoding="utf-8")) for p in c["nomes_fonte"].split("|"))
    fontes = Counter(j["fonte"] for j in js)
    print(f"{s}: jogos por fonte {dict(fontes)}; wiki sem estádio {sum(1 for j in wiki if not j['estadio'])}; (jogo, gol) fontes {dict(gf)}; nomes_fonte {dict(nf)}")
    for (e, c), n in sorted(ec.items()): print(f"    {n}x estadio={e!r} cidade={c!r}")
