"""BR9: os jogos que mudaram de data (cbd8bd23 -> atual) nos 14 estaduais antigos, conferidos com o Futebol Nacional
(caches da revisão: revisao/QS, revisao/BRA, revisao/BRB, revisao/BRC). Para cada jogo: a data do FN (mesmo par de clubes,
mesmo placar, mesma temporada), e se a data nova ou a velha bate com ela.
Saída: datas_fn_saida.txt (resumo por estado e as linhas 'PIOROU')."""
import csv, io, json, re, subprocess, unicodedata, collections, datetime

FN = {"sp": ("revisao/QS/fn_jogos.json", None), "rj": ("revisao/BRA/fn_jogos_bra-rj-1.json", None),
      "mg": ("revisao/BRA/fn_jogos_bra-mg-1.json", None), "pr": ("revisao/BRA/fn_jogos_bra-pr-1.json", None),
      "rs": ("revisao/BRA/fn_jogos_bra-rs-1.json", None), "ce": ("revisao/BRB/fn_jogos.json", "CE"),
      "go": ("revisao/BRB/fn_jogos.json", "GO"), "sc": ("revisao/BRB/fn_jogos.json", "SC"),
      "ba": ("revisao/BRB/fn_jogos.json", "BA"), "pe": ("revisao/BRB/fn_jogos.json", "PE"),
      "al": ("revisao/BRC/fn_jogos.json", "bra-al-1"), "pa": ("revisao/BRC/fn_jogos.json", "bra-pa-1"),
      "mt": ("revisao/BRC/fn_jogos.json", "bra-mt-1"), "am": ("revisao/BRC/fn_jogos.json", "bra-am-1")}


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)|-[a-z]{2}\b", " ", s)
    return [w for w in re.findall(r"[a-z0-9]+", s) if w not in ("ec", "fc", "sc", "ac", "de", "do", "da", "clube", "esporte", "futebol", "sport")]


def casa(a, b):
    na, nb = norm(a), norm(b)
    if not na or not nb:
        return False
    return na[0][:4] == nb[0][:4] or bool(set(na) & set(nb) - {"atletico", "america", "uniao", "esportivo"})


def ler(rev, slug):
    if rev == "HEAD":
        txt = open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8").read()
    else:
        txt = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True).stdout.decode()
    return list(csv.DictReader(io.StringIO(txt)))


def iso(d):
    if re.match(r"^\d{4}-\d\d-\d\d$", d or ""):
        return d
    m = re.match(r"(\d\d)/(\d\d)/(\d{4})", d or "")
    return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else ""


saida, resumo = [], []
for uf, (arq, k) in FN.items():
    slug = f"bra-{uf}-1"
    fn = json.load(open(arq, encoding="utf-8"))
    if k:
        fn = fn[k]
    porano = collections.defaultdict(list)
    for ano, v in fn.items():
        for j in (v.get("jogos") or []):
            porano[ano[:4]].append(j)
    k0 = lambda p: (p["temporada"], p["fase"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"], p["resultado_especial"])
    a = collections.defaultdict(list)
    for p in ler("cbd8bd23", slug):
        a[k0(p)].append(p["data"])
    b = collections.defaultdict(list)
    for p in ler("HEAD", slug):
        b[k0(p)].append(p["data"])
    c = collections.Counter()
    for key in a:
        if key not in b or sorted(a[key]) == sorted(b[key]):
            continue
        velhas = [d for d in a[key] if d not in b[key]]
        novas = [d for d in b[key] if d not in a[key]]
        for dv, dn in zip(velhas, novas):
            temp, fase, m, v, gm, gv, esp = key
            cand = []
            for j in porano.get(temp[:4], []) + porano.get(str(int(temp[:4]) + 1), []):
                pl = (j.get("placar") or "").replace(" ", "")
                ok_dir = casa(m, j["mandante"]) and casa(v, j["visitante"]) and pl == f"{gm}-{gv}"
                ok_inv = casa(m, j["visitante"]) and casa(v, j["mandante"]) and pl == f"{gv}-{gm}"
                if ok_dir or ok_inv:
                    cand.append(iso(j.get("data")))
            cand = [x for x in cand if x]
            if not cand:
                r = "sem FN"
            elif dn in cand:
                r = "MELHOROU" if dv not in cand else "igual(ambas)"
            elif dv in cand:
                r = "PIOROU"
            else:
                r = "nenhuma"
            c[r] += 1
            if r in ("PIOROU", "nenhuma"):
                saida.append(f"{slug} {temp} [{fase}] {m} {gm}-{gv} {v}: {dv or 'sem-data'} -> {dn or 'sem-data'}; FN {cand}  {r}")
    resumo.append(f"{slug}: {dict(c)}")
open("revisao/RC6/BR9/datas_fn_saida.txt", "w", encoding="utf-8").write("\n".join(resumo + [""] + saida) + "\n")
print("\n".join(resumo))
