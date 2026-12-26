"""Mostra jogos/classificação de uma edição no pacote atual (e, com -b, no de cbd8bd23).
Uso: python revisao/RC6/BR9/ver.py <slug> <temporada> [j|c|e] [-b] [filtro]"""
import sys, csv, io, subprocess

slug, temp = sys.argv[1], sys.argv[2]
what = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] in "jce" else "j"
base = "-b" in sys.argv
filt = [a for a in sys.argv[3:] if a not in ("j", "c", "e", "-b")]
arq = {"j": "partidas", "c": "classificacao_final", "e": "edicoes"}[what]
if base:
    txt = subprocess.run(["git", "show", f"cbd8bd23:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True).stdout.decode()
else:
    txt = open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8").read()
for r in csv.DictReader(io.StringIO(txt)):
    if r["temporada"] != temp:
        continue
    if what == "j":
        s = (f"{r['fase']}|{r['grupo']}|{r['rodada']} {r['data'] or '-'} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} "
             f"{r['visitante']} pen{r['penaltis_mandante']}-{r['penaltis_visitante']} {r['resultado_especial']} [{r['fonte']}|{r['fonte_id']}] {r['observacao'][:120]}")
    elif what == "c":
        s = f"{r['posicao']} {r['clube']} j{r['jogos']} v{r['vitorias']} e{r['empates']} d{r['derrotas']} {r['gols_pro']}:{r['gols_contra']} p{r['pontos']} aj{r['ajuste_pontos']} {r['situacao']} {r['observacao'][:80]}"
    else:
        s = str(r)
    if all(f.lower() in s.lower() for f in filt):
        print(s)
