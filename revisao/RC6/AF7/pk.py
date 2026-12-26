"""Leitura do pacote atual ou de um commit (só leitura). Uso: from pk import pac"""
import csv, io, subprocess, os
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
OLD = {"mtn-1": "eed56045a", "sen-1": "ecd6e9c8e"}
def pac(slug, arq, commit=None):
    if commit is None:
        with open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq + ".csv"), encoding="utf-8") as f:
            return list(csv.DictReader(f))
    t = subprocess.run(["git", "-C", RAIZ, "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"],
                       capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t)))
def cl(slug, temp, commit=None):
    return [r for r in pac(slug, "classificacao_final", commit) if r["temporada"] == temp]
def ed(slug, temp, commit=None):
    return [r for r in pac(slug, "edicoes", commit) if r["temporada"] == temp]
def jogos(slug, temp, commit=None, *clubes):
    out = []
    for r in pac(slug, "partidas", commit):
        if r["temporada"] != temp: continue
        if clubes and not all(c in (r["mandante"], r["visitante"]) for c in clubes): continue
        out.append(r)
    return out
def fmtc(r):
    return f'{r["posicao"]:>3} {r["clube"]:<28} {r["jogos"]:>3} {r["vitorias"]}-{r["empates"]}-{r["derrotas"]} {r["gols_pro"]}-{r["gols_contra"]} {r["pontos"]} aj={r["ajuste_pontos"]} sit={r["situacao"]} | {r["fonte"][:50]} | {r["observacao"][:200]}'
def fmtj(r):
    return f'{r["data"]} r{r["rodada"]} {r["fase"]}/{r["grupo"]} {r["mandante"]} {r["gols_mandante"]}-{r["gols_visitante"]} {r["visitante"]} esp={r["resultado_especial"]} pen={r["penaltis_mandante"]}-{r["penaltis_visitante"]} [{r["fonte"]} {r["fonte_id"]}] obs={r["observacao"][:200]} gt={r["gols_texto"][:120]}'
