"""RC5 AF1: rodadas cuja data mediana fica ANTES da rodada 1 (ou >300 dias depois da anterior): sinal de ano errado
pela janela da temporada (temporada que dura 12 meses ou mais). Pacote atual e de 03/12. Só leitura.
Uso: python -I revisao/RC5/AF1/rodadas_fora_ordem.py"""
import collections, datetime, statistics, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from regressao import ler, SLUGS
sys.stdout.reconfigure(encoding="utf-8")
out = []
for slug in SLUGS:
    for rev in ("fd10782e", None):
        par = ler(slug, "partidas", rev)
        g = collections.defaultdict(lambda: collections.defaultdict(list))
        for p in par:
            if p["data"] and p["rodada"].isdigit():
                try:
                    d = datetime.date.fromisoformat(p["data"])
                except ValueError:
                    continue
                g[(p["temporada"], p["fase"], p["grupo"])][int(p["rodada"])].append(d)
        casos = []
        for k, rs in sorted(g.items()):
            if len(rs) < 4:
                continue
            med = {r: sorted(ds)[len(ds) // 2] for r, ds in rs.items()}
            r1 = med[min(med)]
            ruins = [r for r in sorted(med) if (r1 - med[r]).days > 20]
            ords = sorted(med)
            ruins += [b for a, b in zip(ords, ords[1:]) if (med[a] - med[b]).days > 60 and b not in ruins]
            ruins = sorted(set(ruins))
            if ruins:
                n = sum(len(rs[r]) for r in ruins)
                casos.append(f"   {k[0]} {k[1]} {k[2]}: r{min(med)} em {r1}; rodadas antes dela: {ruins} ({n} jogos; ex. r{ruins[0]} {med[ruins[0]]})")
        out.append(f"## {slug} {'03/12' if rev else 'atual'}: {len(casos)} fases")
        out.extend(casos)
txt = "\n".join(out)
(Path(__file__).parent / "rodadas_fora_ordem.txt").write_text(txt, encoding="utf-8")
print(txt)
