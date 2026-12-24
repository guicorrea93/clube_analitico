"""RC6 / CC8: varreduras simples no pacote atual de cub-1 e lca-1, mais a conferência do intervalo de datas (56be6d25).

Uso: python -I revisao/RC6/CC8/varreduras.py <slug>
1) clube contra ele mesmo; jogo repetido (mesmo dia, mesmos clubes); clube com 2 jogos no mesmo dia; vice sem campeão
   (D-31); data fora da temporada; nome só com dígitos ou caractere quebrado; ano "0000"; posição repetida.
2) intervalo de datas: para cada jogo com fonte_id rsssf:<página>:<linha>, acha o título de data que vale para a linha
   na página (data/coleta/<slug>/rsssf/<página>.html) e diz se é intervalo ("[Nov 15,16]", "[Jul 9-10]") ou dia único.
   Conta: intervalo com data no pacote (sem fonte da data na observação), intervalo sem data e sem "data entre" na
   observação, e dia único sem data no pacote.
"""
import csv, collections, re, sys

RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
MES = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
DATA = re.compile(r"[\[(][^\])]*?\b" + MES + r"\s+\d{1,2}[^\])]*[\])]", re.I)
INTERV = re.compile(r"\b" + MES + r"\s+\d{1,2}\s*(?:[-–]|,|&|and\b)\s*\d{1,2}(?!\d)", re.I)
UNICO = re.compile(r"\b" + MES + r"\s+\d{1,2}(?!\d)(?!\s*(?:[-–]|,|&|and\b)\s*\d)", re.I)
PLACAR = re.compile(r"\s(\d+-\d+|bt|lt|awd|n/p|drw|wo|w/o|-|unk|abd|ppd)\s", re.I)


def ler(slug, arq):
    with open(f"{RAIZ}\\data\\coleta\\{slug}\\pacote\\{arq}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pagina(slug, nome, cache={}):
    k = (slug, nome)
    if k not in cache:
        try:
            with open(f"{RAIZ}\\data\\coleta\\{slug}\\rsssf\\{nome}.html", encoding="latin-1") as f:
                cache[k] = f.read().split("\n")
        except FileNotFoundError:
            cache[k] = None
    return cache[k]


def titulo(linhas, i):
    """(tipo, texto) do título de data em vigor na linha i (0-based): 'proprio' se a própria linha do jogo tem a data."""
    s = linhas[i]
    if PLACAR.search(" " + s + " ") and DATA.search(s):
        d = DATA.search(s).group(0)
        return ("intervalo" if INTERV.search(d) else "unico" if UNICO.search(d) else "outro"), "proprio " + d
    for j in range(i - 1, max(-1, i - 200), -1):
        t = linhas[j]
        if not t.strip() or PLACAR.search(" " + t + " ") or re.match(r"^\s*(\d+\.|NB|others|\[\*|-\s*-)", t, re.I)                 or re.match(r"^\s*[A-Z][\w .'-]+\s{2,}\S", t) and not DATA.search(t) and not re.match(r"^\s*(Round|Rd|Matchday)", t):
            continue   # jogo, linha de tabela, nota ou linha de autores/jogadores
        d = DATA.search(t)
        if d:
            g = d.group(0)
            if re.match(r"^\s*(Top|Table|Final Table|Standings)", t, re.I):
                return "sem", t.strip()[:60]
            return ("intervalo" if INTERV.search(g) else "unico" if UNICO.search(g) else "outro"), t.strip()[:60]
        return "sem", t.strip()[:60]   # título sem data ("[dates?]", "[Nov ?]", "Semifinals"): a data não vem de cima
    return "sem", ""


def main():
    slug = sys.argv[1]
    P = ler(slug, "partidas"); E = {e["temporada"]: e for e in ler(slug, "edicoes")}; C = ler(slug, "classificacao_final")
    clubes = ler(slug, "clubes")
    print(f"### {slug}: varreduras")
    v = collections.Counter()
    for p in P:
        if p["mandante"] == p["visitante"]:
            print("  clube x ele mesmo:", p["temporada"], p["data"], p["mandante"])
    rep = collections.Counter((p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"]))) for p in P if p["data"])
    for k, n in rep.items():
        if n > 1:
            print("  jogo repetido (mesmo dia, mesmos clubes):", k[0], k[1], sorted(k[2]), n)
    dia = collections.Counter()
    for p in P:
        if p["data"]:
            dia[(p["data"], p["mandante"])] += 1; dia[(p["data"], p["visitante"])] += 1
    for k, n in sorted(dia.items()):
        if n > 1:
            print("  clube com 2 jogos no mesmo dia:", k, n)
    for t, e in E.items():
        if e["vice"] and not e["campeao"]:
            print("  vice sem campeão:", t)
        if "0000" in (e["ano_inicio"], e["ano_fim"]):
            print("  ano 0000:", t)
    for p in P:
        if p["data"]:
            e = E[p["temporada"]]; a = int(p["data"][:4])
            if a < int(e["ano_inicio"]) or a > int(e["ano_fim"]) + (1 if e["ano_fim"] == e["ano_inicio"] else 0):
                print("  data fora da temporada:", p["temporada"], p["data"], p["mandante"], p["visitante"])
            if p["data"].startswith("0000"):
                print("  ano 0000 em jogo:", p["temporada"], p["mandante"])
    nomes = {c["clube"] for c in clubes} | {p["mandante"] for p in P} | {p["visitante"] for p in P} | {c["clube"] for c in C}
    for n in sorted(nomes):
        if re.fullmatch(r"[\d\s.]+", n) or "\ufffd" in n or "Ã" in n or "Â" in n:
            print("  nome quebrado/só dígitos:", repr(n))
    pos = collections.Counter((c["temporada"], c["posicao"]) for c in C)
    for k, n in sorted(pos.items()):
        if n > 1:
            print("  posição repetida:", k, n, [c["clube"] for c in C if (c["temporada"], c["posicao"]) == k], "|",
                  [c["observacao"][:60] for c in C if (c["temporada"], c["posicao"]) == k][:1])
    print(f"\n### {slug}: intervalo de datas (título da página x data do pacote)")
    cont = collections.Counter(); exemplos = collections.defaultdict(list)
    # a linha do fonte_id não é a do arquivo: o deslocamento muda por página (2 na stlucia05, 8 na stlucia2012);
    # calibra por página: o deslocamento em que mais jogos com placar caem numa linha com aquele placar
    por_pag = collections.defaultdict(list)
    for p in P:
        m = re.match(r"rsssf:([^:]+):(\d+)$", p["fonte_id"] or "")
        if m and p["gols_mandante"] and not p["resultado_especial"]:
            por_pag[m.group(1)].append((int(m.group(2)), f"{p['gols_mandante']}-{p['gols_visitante']}"))
    desloc = {}
    for pg, xs in por_pag.items():
        L = pagina(slug, pg)
        if not L:
            continue
        melhor = max(range(-5, 40), key=lambda o: sum(1 for n, pl in xs if 0 <= n - o - 1 < len(L) and re.search(r"(?<!\d)" + pl + r"(?!\d)", L[n - o - 1])))
        desloc[pg] = melhor
        ok = sum(1 for n, pl in xs if 0 <= n - melhor - 1 < len(L) and re.search(r"(?<!\d)" + pl + r"(?!\d)", L[n - melhor - 1]))
        if ok < 0.9 * len(xs):
            print(f"  (aviso) página {pg}: deslocamento {melhor} casa só {ok} de {len(xs)} placares")
    for p in P:
        m = re.match(r"rsssf:([^:]+):(\d+)$", p["fonte_id"] or "")
        if not m:
            cont["sem fonte_id rsssf"] += 1
            continue
        L = pagina(slug, m.group(1))
        if L is None:
            cont["página fora do cache"] += 1
            continue
        if m.group(1) not in desloc:
            cont["página sem calibragem"] += 1
            continue
        i = int(m.group(2)) - desloc[m.group(1)] - 1
        if i < 0 or i >= len(L):
            cont["linha fora"] += 1
            continue
        tipo, txt = titulo(L, i)
        obs = p["observacao"] or ""
        if tipo == "intervalo":
            if p["data"] and "data:" not in obs and "Wikipédia" not in obs and "ogol" not in obs:
                cont["intervalo COM data (sem fonte da data)"] += 1; exemplos["intervalo COM data"].append((p, txt))
            elif not p["data"] and "data entre" not in obs:
                cont["intervalo SEM data e SEM 'data entre'"] += 1; exemplos["intervalo sem nota"].append((p, txt))
            else:
                cont["intervalo ok"] += 1
        elif tipo == "unico":
            if not p["data"]:
                cont["dia único SEM data"] += 1; exemplos["dia único sem data"].append((p, txt))
            else:
                cont["dia único ok"] += 1
        else:
            cont[f"título {tipo}"] += 1
    print("  " + str(dict(cont)))
    for k, xs in exemplos.items():
        print(f"  -- {k}: {len(xs)}")
        for p, txt in xs[:40]:
            print(f"     {p['temporada']} {p['data'] or 's/d'} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} "
                  f"[{p['resultado_especial']}] ({p['fonte_id']}; título: {txt}) obs: {p['observacao'][:90]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
