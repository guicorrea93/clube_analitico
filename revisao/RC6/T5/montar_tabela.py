"""RC6/T5: monta SCRATCH/RC6/T5/tabela_carga.csv (competição, situação, nota) a partir de resumo_carga.csv (pacote HEAD x
banco x painel), versoes_todas.tsv (versão do pacote que o banco tem) e datas.txt. Só leitura."""
import csv, collections, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
S = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6/T5"
slugs = [x.strip() for x in open(S + "/slugs.txt", encoding="utf-8") if x.strip()]
res = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, set()]))
for r in csv.DictReader(open(S + "/resumo_carga.csv", encoding="utf-8")):
    x = res[r["competicao"]][r["item"]]; x[0] += int(r["n"]); x[1].add(r["temporada"])
ver = collections.defaultdict(list)
for l in open(S + "/versoes_todas.tsv", encoding="utf-8"):
    p = l.rstrip("\n").split("\t"); ver[p[0]].append(p)
dat = {}
for l in open(S + "/datas.txt", encoding="utf-8"):
    p = l.strip().split("|"); dat[p[0]] = p
# só regras do painel que o script não imita (3º dividido, co-campeão na tabela): não são diferença de carga
QUIRK = {"bra-sp-2": "1993 3º dividido (3º a 16º): painel sem 3º, certo", "pol-1": "1922 e 1923 3º dividido: painel sem 3º, certo",
         "sco-1": "1890/91 co-campeões: painel põe Celtic em 3º (D-07), certo",
         "bra-al-1": "1953 co-campeão Ferroviário-AL na tabela (D-07)", "bra-ba-1": "1938 co-campeão Botafogo-BA na tabela (D-07)",
         "bra-mg-1": "1956 co-campeões: 3º Democrata-SL (D-07)", "bra-rj-1": "1907 co-campeões: 3º Football and Athletic (D-07)",
         "bra-rs-1": "1918 co-campeões 14 de Julho e Cruzeiro-RS na tabela (D-07)"}
def foco(s):
    d = res[s]; g = lambda *ks: (sum(d[k][0] for k in ks), sorted(set().union(*(d[k][1] for k in ks))))
    out = []
    n, e = g("banco_edicao_falta", "banco_edicao_sobra", "painel_edicao_falta", "painel_edicao_sobra")
    if n: out.append(f"edições {n} ({', '.join(e[:4])})")
    n, e = g("banco_partida_falta", "banco_partida_sobra", "banco_partida_campo")
    if n: out.append(f"jogos {n} linhas em {len(e)} edições")
    n, e = g("painel_campeao", "painel_vice", "banco_edicao_campo")
    if n: out.append(f"edição/campeão/vice {n} ({', '.join(e[:4])})")
    n, e = g("banco_classificacao_final_campo", "banco_classificacao_final_falta", "banco_classificacao_final_sobra", "painel_posicao", "painel_pontos")
    if n: out.append(f"classificação {n} linhas em {len(e)} edições")
    return "; ".join(out) or "só gols/cartões/nomes"
rows = []
for s in slugs:
    tot = sum(v[0] for k, v in res[s].items() if not k.startswith("info"))
    dp = dat[s]; pain = f"painel/dados/{s}.js mudou por último em {dp[2][7:17]} ({dp[3]})"
    if s == "cro-1":
        z = [x for x in ver[s] if x[1] != "trabalho"][0]
        rows.append([s, "falta recarga + erro", f"banco = pacote de {z[1]} ({z[2][:10]}); o pacote mudou depois ({dp[5]}, {dp[4][7:17]}); {pain}. "
                     f"Na HEAD: {foco(s)}. ERRO do painel (gerador), igual em qualquer versão: a edição 1992 sai com 0 jogos e os 132 jogos dela entram na 1992/93 (372 jogos, 909 gols; banco: 132 e 240), T5-N03"])
        continue
    if tot == 0 or (s in QUIRK and s in ("bra-sp-2", "pol-1", "sco-1")):
        rows.append([s, "igual", ("0 diferenças" if tot == 0 else QUIRK[s]) + f"; banco = pacote do último commit ({dp[5]}, {dp[4][7:17]})"])
        continue
    z = [x for x in ver[s] if x[3] == "0"]
    if z:
        z = z[0]
        nota = f"banco = pacote de {z[1]} ({z[2][:10]}), 0 diferenças; "
    else:
        z = sorted([x for x in ver[s] if x[1] != "trabalho"], key=lambda x: int(x[3]))[0]
        nota = f"banco = pacote de {z[1]} ({z[2][:10]}), fora {QUIRK.get(s, z[4])}; "
    depois = subprocess.run(["git", "log", "--format=%h", f"{z[1]}..e733b0dc", "--", f"data/coleta/{s}/pacote"], capture_output=True, text=True).stdout.split()
    rows.append([s, "falta recarga", nota + f"o pacote mudou depois em {len(depois)} commit(s), o último {dp[5]} ({dp[4][7:17]}); {pain}. Na HEAD: {foco(s)}"])
with open(S + "/tabela_carga.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["competicao", "situacao", "nota"]); w.writerows(rows)
print(collections.Counter(r[1] for r in rows))
for r in rows:
    if r[1] != "igual": print(r[0], "|", r[2][:330])
