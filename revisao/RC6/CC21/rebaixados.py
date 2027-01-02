"""RC6 / CC21, item 2: rebaixados do pacote x frases de rebaixamento das páginas da RSSSF, edição a edição.
Para cada edição: as páginas que o pacote usou (fonte_id dos jogos e fonte da classificação); nelas, as linhas com
"relegat"/"descend" (linha de tabela com "Relegated" no fim e frases "Relegated: A, B", "A relegated"), e "no relegation";
os clubes da classificação da edição citados nessas linhas (pelos nomes da fonte do clubes.csv) x situacao=rebaixado.
Saída: só as edições em que os dois lados não batem (para olhar uma a uma).
Uso: python -I revisao/RC6/CC21/rebaixados.py [slug ...] > revisao/RC6/CC21/rebaixados_saida.txt"""
import sys, re, collections
from pathlib import Path
sys.path.insert(0, "revisao/RC6/CC21")
sys.path.insert(0, "coleta/comum-concacaf")
from comum import SLUGS, ler
from rsssf_concacaf import texto, chave

REL = re.compile(r"\brelegated\b|\bdescend", re.I)
NAO = re.compile(r"no relegation|not relegated|nobody relegated|none relegated|no teams? (were )?relegated|were saved|reprieved|remained in|stayed in|spared", re.I)
CACHE = {}


def pagina(s, p):
    if (s, p) not in CACHE:
        cam = Path(f"data/coleta/{s}/rsssf/{p}.html")
        CACHE[(s, p)] = texto(cam) if cam.exists() else []
    return CACHE[(s, p)]


def main(slugs):
    tot = collections.Counter()
    for s in slugs:
        cl = collections.defaultdict(list)
        for r in ler(s, "classificacao_final"):
            cl[r["temporada"]].append(r)
        pags = collections.defaultdict(collections.Counter)
        faixa = collections.defaultdict(lambda: [10**9, -1])
        for j in ler(s, "partidas"):
            for m in re.finditer(r"rsssf:([\w\-]+):(\d+)", j["fonte_id"]):
                pags[j["temporada"]][m.group(1)] += 1
                k = (j["temporada"], m.group(1)); n = int(m.group(2))
                faixa[k][0] = min(faixa[k][0], n); faixa[k][1] = max(faixa[k][1], n)
        for t, rs in cl.items():
            for r in rs:
                for m in re.finditer(r"RSSSF \(([\w\-]+)", r["fonte"]):
                    pags[t][m.group(1)] += 0
        apelidos = collections.defaultdict(set)
        for c in ler(s, "clubes"):
            apelidos[c["clube"]].add(chave(c["clube"]))
            for x in c["nomes_fonte"].split("|"):
                p = x.split(":")
                if len(p) >= 2 and p[0] == "rsssf":
                    apelidos[c["clube"]].add(chave(p[1]))
        saida = []
        reb_pag = collections.defaultdict(set)   # clube marcado rebaixado em alguma edição que usa a página
        for tt in cl:
            for p in pags.get(tt, {}):
                reb_pag[p] |= {r["clube"] for r in cl[tt] if r["situacao"] == "rebaixado"}
        for t in sorted(cl):
            clubes = [r["clube"] for r in cl[t]]
            pkg = {r["clube"] for r in cl[t] if r["situacao"] == "rebaixado"}
            achados, frases, nao = set(), [], []
            for p in pags.get(t, {}):
                ls = pagina(s, p)
                if (t, p) not in faixa:
                    # página sem jogo desta edição (história, lista de campeões): só se nenhuma outra edição a usa
                    if sum(1 for tt in pags if p in pags[tt]) > 1:
                        continue
                    lo, hi = 0, len(ls)
                else:
                    lo, hi = faixa[(t, p)]
                # trecho: do 1º jogo usado menos 120 linhas até o último mais 60 (tabelas e notas em volta)
                for i in range(max(0, lo - 120), min(len(ls), hi + 60)):
                    l = ls[i]
                    if NAO.search(l):
                        nao.append(f"{p}:{i} {l.strip()[:100]}")
                    if not REL.search(l) or re.search(r"second level|third|2nd level|to level 3|from second", l, re.I):
                        continue
                    k = " " + chave(re.sub(r"\[[^\]]*\]?|\((?:res|reserves?)\.?\)", " ", l, flags=re.I)) + " "
                    hit = []
                    mt = re.match(r"^\s*\d+\.\s*(\D+?)\s+\d", l)
                    if mt:   # linha de tabela: só o nome da linha (o melhor apelido que casa com o começo do nome)
                        nm = " " + chave(re.sub(r"\([^)]*\)", " ", mt.group(1))) + " "
                        best = max(((len(a), c) for c in clubes for a in apelidos.get(c, {chave(c)})
                                    if len(a) >= 3 and (nm.startswith(" " + a + " ") or f" {a} " in nm)), default=None)
                        if best:
                            hit.append(best[1])
                        clubes_l = []
                    else:
                        clubes_l = clubes
                    for c in clubes_l:
                        for a in sorted(apelidos.get(c, {chave(c)}), key=len, reverse=True):
                            if len(a) >= 3 and f" {a} " in k:
                                hit.append(c)
                                break
                    # frase de playoff: "A lost/beat B" -> só quem perdeu (não dá para saber sem ler: fica para olhar)
                    if hit:
                        frases.append(f"{p}:{i} {{{",".join(hit)}}} {l.strip()[:110]}")
                        achados.update(hit)
            obs = {r["clube"]: r["observacao"] for r in cl[t]}
            outras = set().union(*[reb_pag[p] for p in pags.get(t, {})]) if pags.get(t) else set()
            falta = achados - pkg - outras
            falta_total = falta                                   # A: a página diz, o pacote não marca
            sem = {c for c in pkg - achados if not re.search(r"Wikip|RSSSF \(|fonte|página|tabela|lista|ogol|repescagem|playoff|D-\d", obs.get(c, ""), re.I)}
            if falta or (nao and pkg) or sem:
                tipo = ("A " if falta else "") + ("C " if nao and pkg else "") + ("B" if sem else "")
                saida.append(f"-- [{tipo.strip()}] {t}: pacote {sorted(pkg)} | a mais na página {sorted(falta)}" + (f" | sem fonte na obs: {sorted(sem)}" if sem else "")
                             + (f" | 'no relegation': {nao[:2]}" if nao and pkg else ""))
                alvo = falta | (sem if sem else set())
                mostrar = [f for f in frases if any(c in f.split("}")[0] for c in alvo)] or frases
                for f in mostrar[:4]:
                    saida.append(f"     {f}")
        tot[s] = len(saida)
        print(f"== {s}")
        print("\n".join(l for l in saida if l.startswith("--") or l.startswith("     ")))
    print("TOTAL", dict(tot))


main(sys.argv[1:] or SLUGS)
