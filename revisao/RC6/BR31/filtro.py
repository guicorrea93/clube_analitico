"""BR31: por que cada edição entrou, ficou ou saiu da tabela final da página (8e11eb4a8 -> 596e7d9d7).
Lê marcadas.jsonl (tabelas_marcadas.py) e fontes.tsv; para cada tabela marcada como classificação final diz: nº de linhas
contra os clubes da edição (>= metade), linha da tabela contra a do último jogo (depois?), o campeão entre os dois
primeiros (nomes ligados pelo tabelas_publicadas e pelo nome) e se todos os nomes ligam a um clube da edição.
Uso: python -B filtro.py <marcadas.jsonl>   (saída: filtro.txt)"""
import csv, io, json, re, subprocess, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NOVO = "596e7d9d7"


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)|\*|\[.*?\]", " ", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


fontes = {(x["uf"], x["ano"]): x for x in csv.DictReader(open("revisao/RC6/BR31/fontes.tsv", encoding="utf-8"), delimiter="\t")}
cache = {}


def pacote(uf):
    if uf not in cache:
        cf, nf, cl = defaultdict(list), defaultdict(dict), {}
        for l in show(NOVO, f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv"):
            cf[l["temporada"]].append(l)
        for l in show(NOVO, f"data/coleta/bra-{uf}-1/pacote/tabelas_publicadas.csv"):
            nf[l["temporada"]][norm(l.get("nome_fonte", ""))] = l["clube"]
        for l in show(NOVO, f"data/coleta/bra-{uf}-1/pacote/partidas.csv"):
            for k in ("mandante_nome_fonte", "visitante_nome_fonte"):
                pass
        cache[uf] = (cf, nf)
    return cache[uf]


def liga(nome, clubes, mapa):
    k = norm(nome)
    if k in mapa:
        return mapa[k]
    porn = {norm(c): c for c in clubes}
    if k in porn:
        return porn[k]
    for kk, c in porn.items():
        if k and (kk.startswith(k) or k.startswith(kk) or k.split()[0] == kk.split()[0] and len(k.split()[0]) > 3):
            return c
    return None


out = open("revisao/RC6/BR31/filtro.txt", "w", encoding="utf-8")
for linha in open(sys.argv[1], encoding="utf-8"):
    d = json.loads(linha)
    uf, t = d["uf"], d["t"]
    f = fontes.get((uf, t))
    if not f:
        continue
    cf, nf = pacote(uf)
    ls = sorted(cf[t], key=lambda l: int(l["posicao"]))
    clubes = [l["clube"] for l in ls]
    camp = next((l["clube"] for l in ls if l["situacao"] == "campeao"), None)
    vice = next((l["clube"] for l in ls if l["situacao"] == "vice"), None)
    marc = [tb for tb in d["tabs"] if tb["cf"]]
    rel = []
    for tb in marc:
        lig = [liga(n, clubes, nf.get(t, {})) for n in tb["nomes"]]
        metade = tb["n"] >= 0.5 * len(clubes)
        depois = tb["linha"] > d["ultimo_jogo"]
        top2 = camp in lig[:2]
        todos = all(lig)
        ok = metade and depois and top2 and todos
        rel.append((ok, tb, lig, metade, depois, top2, todos))
    estado = f"{f['f_viu']}->{f['f_novo']}"
    out.write(f"== {uf.upper()} {t} [{estado}] {len(clubes)} clubes; campeão {camp}, vice {vice}; último jogo linha {d['ultimo_jogo']} "
              f"({d['njogos']} jogos); 3º site {f['terc_site']} viu {f['terc_viu']} novo {f['terc_novo']}\n")
    for ok, tb, lig, metade, depois, top2, todos in rel:
        falta = [n for n, c in zip(tb["nomes"], lig) if not c]
        out.write(f"   {'PASSA' if ok else 'cai  '} linha {tb['linha']} n={tb['n']} fase={tb['fase'][:50]!r} tit={tb['titulo'][:30]!r}"
                  f"{'' if metade else ' <METADE'}{'' if depois else ' ANTES-DO-ÚLTIMO-JOGO'}{'' if top2 else ' CAMPEÃO-FORA-DOS-2'}"
                  f"{'' if todos else ' NÃO-LIGA:' + str(falta)}\n      {tb['nomes']}\n")
    out.write(f"   pacote: {clubes}\n")
out.close()
