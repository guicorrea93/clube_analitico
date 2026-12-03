"""Compara a classificação final do pacote com a tabela do artigo da temporada na Wikipédia em francês.
Lê data/cache/revisao/AFA/fr_<slug>.json (baixar_temporadas_fr.py). Compara por POSIÇÃO os números
(J, V, E, D, GP, GC, Pts) e mostra o nome dos dois lados quando diverge.
Uso: python -I revisao/AFA/comparar_tabelas_fr.py [slug ...]"""
import csv, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CACHE = os.path.join(RAIZ, "data", "cache", "revisao", "AFA")


def limpa_nome(s):
    s = re.sub(r"\{\{[^{}]*\}\}", "", s)
    s = re.sub(r"'''?", "", s)
    m = re.search(r"\[\[([^\]|]+)\|?([^\]]*)\]\]", s)
    if m:
        s = m.group(2) or m.group(1)
    return re.sub(r"<[^>]+>|↓|↑", "", s).strip()


def num(x):
    x = re.sub(r"<[^>]*>|\{\{[^{}]*\}\}|'''?|\s", "", x)
    x = x.replace("−", "-")
    try:
        return int(x)
    except ValueError:
        return None


def blocos(txt):
    """Lista de tabelas; cada uma é lista de (pos, nome, pts, J, V, E, D, GP, GC)."""
    out, atual = [], []
    for linha in txt.splitlines():
        l = linha.strip()
        if re.match(r"\{\{\s*Foot classement début", l, re.I):
            if atual:
                out.append(atual)
            atual = []
            continue
        if re.match(r"\{\{\s*Foot classement fin", l, re.I):
            if atual:
                out.append(atual)
            atual = []
            continue
        m = re.match(r"\{\{\s*Foot classement\s*\|(.*)\}\}\s*$", l, re.I)
        if m:
            corpo = m.group(1)
            # protege [[a|b]] e {{x|y}}
            prot = re.sub(r"\[\[[^\]]*\]\]", lambda z: z.group(0).replace("|", "¦"), corpo)
            prot = re.sub(r"\{\{[^{}]*\}\}", lambda z: z.group(0).replace("|", "¦"), prot)
            p = [x.replace("¦", "|") for x in prot.split("|")]
            p = [x for x in p if "=" not in x or x.strip().startswith("[[")]
            if len(p) >= 9:
                pos = num(p[0])
                nome = limpa_nome(p[1])
                v = [num(x) for x in p[2:9]]
                atual.append((pos, nome, *v))
    if atual:
        out.append(atual)
    return out


def pacote(slug):
    t = {}
    for r in csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "classificacao_final.csv"), encoding="utf-8")):
        def n(k):
            return int(r[k]) if r[k] not in ("", None) else None
        t.setdefault(r["temporada"], []).append((n("posicao"), r["clube"], n("pontos"), n("jogos"), n("vitorias"),
                                                 n("empates"), n("derrotas"), n("gols_pro"), n("gols_contra")))
    return t


def compara(slug):
    fr = json.load(open(os.path.join(CACHE, f"fr_{slug}.json"), encoding="utf-8"))
    pk = pacote(slug)
    tot = dict(ed=0, sem=0, ok=0, div=0, linhas=0, linhas_div=0)
    linhas_saida = []
    for temp, d in fr.items():
        if temp not in pk:
            continue
        bl = blocos(d["texto"])
        if not bl:
            tot["sem"] += 1
            continue
        nossa = pk[temp]
        # escolhe o bloco com mais linhas iguais
        def score(b):
            s = 0
            for row in b:
                for x in nossa:
                    if x[0] == row[0] and x[3:9] == row[3:9]:
                        s += 1
                        break
            return s, len(b)
        b = max(bl, key=score)
        tot["ed"] += 1
        difs = []
        por_pos = {x[0]: x for x in nossa}
        for row in b:
            x = por_pos.get(row[0])
            if x is None:
                continue
            tot["linhas"] += 1
            # fr: pos, nome, pts, J, V, E, D, GP, GC ; pacote: pos, nome, pts, J, V, E, D, GP, GC
            a = (row[3], row[4], row[5], row[6], row[7], row[8], row[2])
            c = (x[3], x[4], x[5], x[6], x[7], x[8], x[2])
            if a != c:
                if any(v is None for v in c):
                    continue  # linha parcial no pacote
                tot["linhas_div"] += 1
                difs.append(f"  {row[0]:>2}º fr {row[1]!r} J{a[0]} {a[1]}-{a[2]}-{a[3]} {a[4]}-{a[5]} {a[6]}p | pacote {x[1]!r} J{c[0]} {c[1]}-{c[2]}-{c[3]} {c[4]}-{c[5]} {c[6]}p")
        if difs:
            tot["div"] += 1
            linhas_saida.append(f"{slug} {temp} ({d['titulo']}): {len(difs)} linhas diferentes de {len(b)}")
            linhas_saida += difs
        else:
            tot["ok"] += 1
    return tot, linhas_saida


if __name__ == "__main__":
    for slug in sys.argv[1:] or ["egy-1", "mar-1", "alg-1", "tun-1"]:
        tot, ls = compara(slug)
        print("==", slug, tot)
        print("\n".join(ls))
