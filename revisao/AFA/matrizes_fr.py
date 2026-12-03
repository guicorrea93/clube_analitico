"""Placares das tabelas de confrontos ({{Foot résultat}}) dos artigos de temporada da Wikipédia em francês x pacote.
Liga cada linha da matriz a um clube do pacote pelo nome (pedaços em comum) e pela campanha (soma da linha e da
coluna x tabela do pacote). Compara mandante x visitante (ida e volta) sem olhar a data.
Saída: resumo por edição e lista de placares diferentes em revisao/AFA/saida/matriz_<slug>.txt
Uso: python -I revisao/AFA/matrizes_fr.py [slug ...]"""
import csv, json, os, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
CACHE = os.path.join(RAIZ, "data", "cache", "revisao", "AFA")
SAIDA = os.path.join(AQUI, "saida")
os.makedirs(SAIDA, exist_ok=True)

GEN = set("club sportif sportive football fc sc ac de du la le les l d al el union association athletic athletique "
          "olympique jeunesse etoile esperance chabab ittihad mouloudia raja wydad nadi sporting us as cs es js "
          "sporting stade sport sports and the of riadhi".split())


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s)).strip()


def toks(s):
    return {t for t in norm(s).split() if t not in GEN and len(t) > 1}


def nome_link(s):
    m = re.search(r"\[\[([^\]|]+)\|?([^\]]*)\]\]", s)
    if m:
        return (m.group(2) or m.group(1)).strip(), m.group(1)
    return re.sub(r"'''?|\{\{[^}]*\}\}", "", s).strip(), ""


def matrizes(txt):
    """Lista de matrizes: cada uma é lista de (nome, link, [células])."""
    out = []
    for m in re.finditer(r"\{\{\s*Foot r[ée]sultat d[ée]but(.*?)(?:\{\{\s*Foot r[ée]sultat fin[^}]*\}\}|\n\s*\n|\n\|\}|\n==)", txt, re.S | re.I):
        corpo = m.group(1)
        linhas = []
        partes = re.split(r"\{\{\s*Foot r[ée]sultat\s*\|", corpo)[1:]
        for parte in partes:
            c = re.sub(r"\}\}\s*$", "", parte.strip()).replace("\n", "")
            prot = re.sub(r"\[\[[^\]]*\]\]", lambda z: z.group(0).replace("|", "¦"), c)
            prot = re.sub(r"\{\{[^{}]*\}\}", lambda z: z.group(0).replace("|", "¦"), prot)
            p = [x.replace("¦", "|").strip() for x in prot.split("|")]
            nome, link = nome_link(p[0])
            linhas.append((nome, link, p[1:]))
        if linhas:
            out.append(linhas)
    return out


def placar(c):
    c = re.sub(r"<[^>]*>|\{\{[^{}]*\}\}|'''?|\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", c).strip()
    m = re.match(r"^(\d+)\s*[-–:]\s*(\d+)$", c)
    return (int(m.group(1)), int(m.group(2))) if m else None


def ler(slug, arq):
    return list(csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq), encoding="utf-8")))


APEL = {}  # nome fr normalizado -> clube do pacote (preenchido à mão quando precisar)


def liga(fr_nomes, stats_fr, tab, clubes):
    """fr_nomes: lista de (nome, link); stats_fr: lista de [J,V,E,D,GP,GC]; tab: clube->[J,V,E,D,GP,GC]."""
    pares = []
    for i, (n, l) in enumerate(fr_nomes):
        tn = toks(n) | toks(l)
        for c in clubes:
            tc = toks(c)
            sn = len(tn & tc) / max(1, len(tc))
            if not tn & tc:
                # siglas: iniciais
                ini = "".join(w[0] for w in norm(n).split())
                sn = 0.3 if norm(c).replace(" ", "") in ini or ini in norm(c).replace(" ", "") else 0
            st = tab.get(c)
            d = sum(abs(a - b) for a, b in zip(stats_fr[i], st)) if st else 99
            pares.append((-(sn * 3) + d / 6.0, i, c))
    pares.sort()
    usado_i, usado_c, res = set(), set(), {}
    for s, i, c in pares:
        if i in usado_i or c in usado_c:
            continue
        res[i] = (c, s)
        usado_i.add(i)
        usado_c.add(c)
    return res


def compara(slug):
    fr = json.load(open(os.path.join(CACHE, f"fr_{slug}.json"), encoding="utf-8"))
    eds = {e["temporada"]: e for e in ler(slug, "edicoes.csv")}
    cl = defaultdict(dict)
    for r in ler(slug, "classificacao_final.csv"):
        try:
            cl[r["temporada"]][r["clube"]] = [int(r[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
        except ValueError:
            cl[r["temporada"]][r["clube"]] = None
    jogos = defaultdict(lambda: defaultdict(list))
    for p in ler(slug, "partidas.csv"):
        jogos[p["temporada"]][(p["mandante"], p["visitante"])].append(p)
    rel, det = [], []
    tot = dict(ed=0, cel=0, iguais=0, difs=0, falta_pacote=0, ed_sem_jogos=0, jogos_novos=0)
    for t, d in sorted(fr.items()):
        ms = matrizes(d["texto"])
        if not ms or t not in eds:
            continue
        clubes = list(cl[t].keys())
        tab = {c: v for c, v in cl[t].items() if v}
        for mz in ms:
            n = len(mz)
            nomes = [(a, b) for a, b, _ in mz]
            grade = [[placar(x) for x in cel[:n]] for _, _, cel in mz]
            stats = []
            for i in range(n):
                s = [0] * 6
                for j in range(n):
                    for (a, b) in ([grade[i][j]] if j < len(grade[i]) and grade[i][j] else []) + \
                                  ([tuple(reversed(grade[j][i]))] if i < len(grade[j]) and grade[j][i] else []):
                        s[0] += 1; s[1] += a > b; s[2] += a == b; s[3] += a < b; s[4] += a; s[5] += b
                stats.append(s)
            lig = liga(nomes, stats, tab, clubes)
            tem_jogos = sum(len(v) for v in jogos[t].values()) > 0
            c_ok = c_dif = c_falta = c_tot = 0
            fracos = [nomes[i][0] for i, (c, s) in lig.items() if s > 2.5]
            for i in range(n):
                for j in range(n):
                    if i == j or j >= len(grade[i]) or not grade[i][j]:
                        continue
                    if i not in lig or j not in lig:
                        continue
                    c_tot += 1
                    m_, v_ = lig[i][0], lig[j][0]
                    ps = [p for p in jogos[t].get((m_, v_), []) if not p["fase"].startswith("Desempate")]
                    if not ps:
                        c_falta += 1
                        continue
                    fr_p = grade[i][j]
                    ok = any(p["gols_mandante"] != "" and (int(p["gols_mandante"]), int(p["gols_visitante"])) == fr_p for p in ps)
                    if ok:
                        c_ok += 1
                    else:
                        c_dif += 1
                        det.append(f"{t}\t{m_} x {v_}\tfr {fr_p[0]}-{fr_p[1]}\tpacote " +
                                   "; ".join(f"{p['gols_mandante']}-{p['gols_visitante']} {p['data']} {p['resultado_especial']}".strip() for p in ps))
            tot["ed"] += 1
            tot["cel"] += c_tot
            tot["iguais"] += c_ok
            tot["difs"] += c_dif
            tot["falta_pacote"] += c_falta
            if not tem_jogos:
                tot["ed_sem_jogos"] += 1
                tot["jogos_novos"] += c_tot
            rel.append(f"{t}\t{n} clubes\tcélulas {c_tot}\tiguais {c_ok}\tdiferentes {c_dif}\tsem jogo no pacote {c_falta}"
                       + ("\tPACOTE SEM JOGOS" if not tem_jogos else "") + (f"\tligação fraca: {fracos}" if fracos else ""))
    with open(os.path.join(SAIDA, f"matriz_{slug}.txt"), "w", encoding="utf-8") as f:
        f.write(f"{slug} {tot}\n\n" + "\n".join(rel) + "\n\nPLACARES DIFERENTES (fr x pacote)\n" + "\n".join(det) + "\n")
    return tot


if __name__ == "__main__":
    for s in sys.argv[1:] or ["alg-1", "tun-1", "mar-1", "egy-1"]:
        print(s, compara(s))
