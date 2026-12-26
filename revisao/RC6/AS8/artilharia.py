# -*- coding: utf-8 -*-
"""RC6/AS8: compara a soma dos autores do pacote (por jogador e temporada) com as tabelas de artilheiros da
Wikipédia (wikitext). Uso: python -I artilharia.py <slug> <commit> <temporada>=<arquivo wikitext|json> ...
Só leitura."""
import csv, io, json, re, subprocess, sys, unicodedata
from collections import Counter

slug, commit = sys.argv[1:3]
pares = [a.split("=", 1) for a in sys.argv[3:]]


def ler(arq):
    r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z ]", " ", s).split()


P = {p["id"]: p for p in ler("partidas")}
G = ler("gols")
soma = {}
for g in G:
    p = P.get(g["partida_id"])
    if not p or g["tipo"] == "contra" or not g["jogador"]:
        continue
    soma.setdefault(p["temporada"], Counter())[(g["jogador"], g["clube"])] += 1


def texto(arq):
    s = open(arq, encoding="utf-8").read()
    if arq.endswith(".json"):
        d = json.loads(s)
        s = d["parse"]["wikitext"]["*"] if "parse" in d else ""
    return s


def tabela(wt):
    m = re.search(r"=+\s*(Top (goal)?scorers|Penjaring Terbanyak|Penjaring Teratas|Top Scorers|Goalscorers)\s*=+", wt, re.I)
    if not m:
        return []
    bloco = wt[m.end():]
    bloco = bloco[bloco.find("{|"):].replace("'''", "")
    fim = bloco.find("|}")
    bloco = bloco[:fim]
    linhas = re.split(r"\n\|-", bloco)
    out = []; ult = None
    for l in linhas:
        nomes = re.findall(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", l)
        nomes = [(b or a) for a, b in nomes if not re.search(r"F\.C\.|FC|United|City|S\.C\.|Club|Kelab|Football|Sepahan|Esteghlal|Persepolis|Tractor|Foolad|Zob Ahan|Saipa", a)]
        cel = [c.strip() for c in re.split(r"\n\||\|\|", l)]
        num = None
        for c in reversed(cel):
            c2 = re.sub(r"<ref.*?(</ref>|/>)", "", c)
            c2 = re.sub(r"^.*\|", "", c2).strip()
            if re.fullmatch(r"\d{1,2}", c2):
                num = int(c2); break
        if not nomes:
            continue
        if num is None:
            num = ult
        ult = num
        out.append((nomes[0], num))
    return out


tot = bate = 0
for t, arq in pares:
    tab = tabela(texto(arq))
    s = soma.get(t, Counter())
    print(f"== {t}: {len(tab)} linhas na Wikipédia")
    for nome, n in tab[:8]:
        tk = [x for x in norm(nome) if len(x) >= 3]
        cand = [(k, v) for k, v in s.items() if set(tk) & set(norm(k[0]))]
        cand.sort(key=lambda kv: -len(set(tk) & set(norm(kv[0][0]))))
        if cand:
            # soma dos homônimos do mesmo nome (troca de clube no meio da temporada)
            mesmo = [kv for kv in cand if kv[0][0] == cand[0][0][0]]
            v = sum(x[1] for x in mesmo)
            k = cand[0][0]
        else:
            k, v = ("?", "?"), 0
        tot += 1; bate += (v == n)
        print(f"   {'OK ' if v == n else 'DIF'} wiki {nome} {n} | pacote {k[0]} ({k[1]}) {v}")
print(f"total: {bate} de {tot} batem")
