# Consulta ao pacote (só leitura). Uso: python revisao/RC6/BR6/q.py <uf> <temporada> [p|c|e|t|a] [regex] [rev]
import csv, io, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
uf, t = sys.argv[1], sys.argv[2]
o = sys.argv[3] if len(sys.argv) > 3 else "pce"
rx = re.compile(sys.argv[4], re.I) if len(sys.argv) > 4 and sys.argv[4] else None
rev = sys.argv[5] if len(sys.argv) > 5 else None


def ler(arq):
    c = f"data/coleta/bra-{uf}-1/pacote/{arq}.csv"
    if rev:
        txt = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True).stdout.decode("utf-8")
    else:
        txt = open(c, encoding="utf-8").read()
    return list(csv.DictReader(io.StringIO(txt)))


if "e" in o:
    for e in ler("edicoes"):
        if e["temporada"] == t:
            print("EDICAO", {k: v for k, v in e.items() if v})
if "c" in o:
    for r in ler("classificacao_final"):
        if r["temporada"] == t:
            print("CF", r["posicao"], r["clube"], r["jogos"], r["vitorias"], r["empates"], r["derrotas"], r["gols_pro"] + "-" + r["gols_contra"], r["pontos"], "aj=" + r["ajuste_pontos"], r["situacao"], "|", r["fonte"], "|", r["observacao"][:120])
if "p" in o:
    for p in ler("partidas"):
        if p["temporada"] == t:
            s = " ".join([p["id"], p["data"] or "-", p["fase"], p["grupo"], p["mandante"], f'{p["gols_mandante"]}-{p["gols_visitante"]}', p["resultado_especial"], (p["penaltis_mandante"] + "-" + p["penaltis_visitante"]) if p["penaltis_mandante"] else "", p["visitante"], "|", p["fonte"], p["fonte_id"], "|", p["observacao"]])
            if rx is None or rx.search(s):
                print(s)
if "t" in o:
    for r in ler("tabelas_publicadas"):
        if r["temporada"] == t:
            print("TP", r["fase"], r["grupo"], r["posicao"], r["clube"], r["jogos"], r["vitorias"], r["empates"], r["derrotas"], r["gols_pro"] + "-" + r["gols_contra"], r["pontos"])
if "a" in o:
    for r in ler("artilheiros"):
        if r["temporada"] == t:
            print("ART", r)
