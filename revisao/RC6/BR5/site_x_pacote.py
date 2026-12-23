# Site (= painel/dados local, md5 igual ao do site em 23/12) x pacote atual: por edição, nº de jogos, campeão, vice, 3º e
# classificação (clube, posição). Diz o que ainda falta recarregar. Uso: python revisao/RC6/BR5/site_x_pacote.py
import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from pacotes import ler, num, SLUGS
from painel import dados

SAIDA = os.path.join(os.path.dirname(__file__), "site_x_pacote_saida.txt")
out = []
for s in SLUGS:
    d = dados(s)
    eds = {str(e["id"]): e for e in d["EDS"]}
    jog = collections.Counter(p["temporada"] for p in ler(s, "partidas") if p["gols_mandante"] != "" and not p["resultado_especial"])  # o site conta só jogo com placar
    cl = collections.defaultdict(list)
    for c in ler(s, "classificacao_final"):
        cl[c["temporada"]].append((c["clube"], num(c["posicao"])))
    dif = []
    for e in ler(s, "edicoes"):
        t = e["temporada"]
        x = eds.get(t)
        if not x:
            dif.append(f"{t}: edição não está no site"); continue
        if x["j"] != jog[t]:
            dif.append(f"{t}: jogos pacote {jog[t]} x site {x['j']}")
        tab = [(r[0], r[1] or None) for r in x.get("tab", [])]
        if tab and cl[t] and sorted(tab, key=lambda r: (r[1] or 999, r[0])) != sorted(cl[t], key=lambda r: (r[1] or 999, r[0])):
            a = [r for r in sorted(cl[t], key=lambda r: (r[1] or 999, r[0])) if r not in tab][:3]
            dif.append(f"{t}: classificação difere (pacote tem {a})")
    out.append(f"===== {s}: {len(dif)} diferenças")
    out += ["  " + x for x in dif]
open(SAIDA, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
