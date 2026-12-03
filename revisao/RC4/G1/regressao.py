"""RC4/G1: compara o site de hoje (RC4/site) com o da rodada anterior (RC/site): campeão, vice, 3º, jogos, gols, clubes."""
import json
from comum import *
def carrega(p):
    s = p.read_text(encoding="utf-8"); i = s.index("window.DADOS_COMP = ") + len("window.DADOS_COMP = ")
    return json.loads(s[i:].rstrip().rstrip(";"))
for slug in ["bra-serie-a", "bra-serie-b", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"]:
    a = carrega(RAIZ / "data/cache/revisao/RC/site" / f"{slug}.js"); b = site(slug)
    EA = {(str(e["ano"]), e.get("comp", "")): e for e in a["ED"]}; EB = {(str(e["ano"]), e.get("comp", "")): e for e in b["ED"]}
    print("==", slug, "edições antes", len(EA), "agora", len(EB), "novas:", sorted(set(EB) - set(EA)), "sumiram:", sorted(set(EA) - set(EB)))
    for k in sorted(set(EA) & set(EB)):
        for c in ["campeao", "vice", "terceiro"]:
            if EA[k].get(c) != EB[k].get(c): print("   ", k, c, EA[k].get(c), "->", EB[k].get(c))
    SA = {str(e["id"]): e for e in a["EDS"]}; SB = {str(e["id"]): e for e in b["EDS"]}
    for k in sorted(set(SA) & set(SB)):
        x, y = SA[k], SB[k]
        d = []
        if x["j"] != y["j"]: d.append(f"j {x['j']}->{y['j']}")
        if x["g"] != y["g"]: d.append(f"g {x['g']}->{y['g']}")
        if len(x["tab"]) != len(y["tab"]): d.append(f"clubes {len(x['tab'])}->{len(y['tab'])}")
        nx = {r[0] for r in x["tab"]}; ny = {r[0] for r in y["tab"]}
        if nx != ny: d.append(f"nomes -{sorted(nx-ny)} +{sorted(ny-nx)}")
        if d: print("   ", k, "; ".join(d))
