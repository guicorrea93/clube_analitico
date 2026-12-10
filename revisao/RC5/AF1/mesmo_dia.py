"""RC5 AF1: clube com 2 jogos no mesmo dia e jogos repetidos, pacote de 03/12 (fd10782e) x atual. Só leitura.
Uso: python -I revisao/RC5/AF1/mesmo_dia.py"""
import collections, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from regressao import ler, SLUGS, RENOMES

def casos(slug, rev):
    ren = RENOMES.get(slug, {}) if rev else {}
    par = ler(slug, "partidas", rev)
    dia = collections.defaultdict(list)
    for p in par:
        m, v = ren.get(p["mandante"], p["mandante"]), ren.get(p["visitante"], p["visitante"])
        if p["data"]:
            dia[(p["temporada"], p["data"], m)].append(f"{m} {p['gols_mandante']}-{p['gols_visitante']} {v} ({p['fase']} {p['grupo']} r{p['rodada']} {p['resultado_especial']})")
            dia[(p["temporada"], p["data"], v)].append(f"{m} {p['gols_mandante']}-{p['gols_visitante']} {v} ({p['fase']} {p['grupo']} r{p['rodada']} {p['resultado_especial']})")
    return {k: v for k, v in dia.items() if len(v) > 1}

sys.stdout.reconfigure(encoding="utf-8")
out = []
for s in SLUGS:
    a, b = casos(s, "fd10782e"), casos(s, None)
    novos = sorted(set(b) - set(a)); saiu = sorted(set(a) - set(b))
    out.append(f"## {s}: antes {len(a)}, agora {len(b)}, novos {len(novos)}, saíram {len(saiu)}")
    porT = collections.Counter(k[0] for k in novos)
    out.append(f"   novos por temporada: {dict(porT)}")
    for k in novos:
        out.append(f"   NOVO {k}: " + " | ".join(b[k]))
txt = "\n".join(out)
(Path(__file__).parent / "mesmo_dia.txt").write_text(txt, encoding="utf-8")
print(txt[:12000])
