# RC5 / CC3: consulta rápida no pacote (só leitura).
# uso: python revisao/RC5/CC3/ver.py <slug> <temporada> [ed|cl|pa|fa|tp|go|ar|co] [filtro texto] [--base]
import csv, io, subprocess, sys

slug, temp = sys.argv[1], sys.argv[2]
oque = sys.argv[3] if len(sys.argv) > 3 else "ed"
filtro = sys.argv[4] if len(sys.argv) > 4 and not sys.argv[4].startswith("--") else ""
base = "--base" in sys.argv
ARQ = dict(ed="edicoes", cl="classificacao_final", pa="partidas", fa="fases", tp="tabelas_publicadas",
           go="gols", ar="artilheiros", co="conferencia", cb="clubes")


def ler(arq):
    caminho = f"data/coleta/{slug}/pacote/{arq}.csv"
    if base:
        txt = subprocess.run(["git", "show", f"fd10782e:{caminho}"], capture_output=True).stdout.decode("utf-8-sig")
    else:
        txt = open(caminho, encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(txt)))


rows = ler(ARQ[oque])
for r in rows:
    if oque == "go":
        if not r["partida_id"].startswith(temp.replace("/", "-")[:7]) and temp != "*":
            continue
    elif oque == "cb":
        pass
    elif temp != "*" and r.get("temporada") != temp:
        continue
    linha = ",".join(v or "" for v in r.values())
    if filtro and filtro.lower() not in linha.lower():
        continue
    print(linha)
