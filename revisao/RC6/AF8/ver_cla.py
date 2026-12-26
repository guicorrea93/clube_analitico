"""RC6 AF8: mostra a classificação final de uma edição em duas versões, com o grupo/posição de cada clube nas tabelas
publicadas (para conferir a ordem dos eliminados pela D-02). Só leitura.
Uso: python -I revisao/RC6/AF8/ver_cla.py <slug> <temporada> <rev_de> [<rev_para>|atual]"""
import collections
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from regressao8 import ler, gi  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
slug, temp, de = sys.argv[1:4]
para = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "atual" else None
A = [c for c in ler(slug, "classificacao_final", de) if c["temporada"] == temp]
B = [c for c in ler(slug, "classificacao_final", para) if c["temporada"] == temp]
tab = [t for t in ler(slug, "tabelas_publicadas", para) if t["temporada"] == temp]
fases = [f for f in ler(slug, "fases", para) if f["temporada"] == temp]
print("fases:", [(f["ordem"], f["fase"], f["tipo"], f["num_grupos"]) for f in fases])
onde = collections.defaultdict(list)
for t in tab:
    onde[t["clube"]].append(f"{t['fase'][:18]}/{t['grupo']}#{t['posicao']} {t['pontos']}p/{t['jogos']}j")
pa = {c["clube"]: c["posicao"] for c in A}
for c in sorted(B, key=lambda c: gi(c["posicao"]) or 999):
    print(f"{c['posicao']:>3} (era {pa.get(c['clube'], '-'):>3}) {c['clube'][:28]:28} {c['jogos']:>3}j {c['pontos']:>3}p "
          f"{c['gols_pro']}-{c['gols_contra']} {c['situacao'][:12]:12} | {'; '.join(onde.get(c['clube'], []))[:120]} | {c['observacao'][:60]}")
