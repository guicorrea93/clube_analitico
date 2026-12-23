# Leitura dos pacotes (atual e de um commit) para a reconferência RC6/BR5. Só leitura.
import csv, io, subprocess, os

RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
BASE = "773deb0b"
SLUGS = ["bra-al-1", "bra-am-1", "bra-ba-1", "bra-ce-1", "bra-mt-1", "bra-pa-1", "bra-pe-1",
         "bra-sp-1", "bra-sp-2", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"]


def ler(slug, arq, commit=None):
    """Lista de dicts de data/coleta/<slug>/pacote/<arq>.csv (atual ou do commit)."""
    rel = f"data/coleta/{slug}/pacote/{arq}.csv"
    if commit is None:
        p = os.path.join(RAIZ, rel)
        if not os.path.exists(p):
            return []
        with open(p, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    r = subprocess.run(["git", "-C", RAIZ, "show", f"{commit}:{rel}"], capture_output=True)
    if r.returncode != 0:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def num(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


def jogos(slug, temporada=None, commit=None, clube=None):
    out = []
    for p in ler(slug, "partidas", commit):
        if temporada is not None and p["temporada"] != str(temporada):
            continue
        if clube and clube not in (p["mandante"], p["visitante"]):
            continue
        out.append(p)
    return out


def fmt(p):
    pen = ""
    if p.get("penaltis_mandante"):
        pen = f" (pên. {p['penaltis_mandante']}-{p['penaltis_visitante']})"
    esp = f" [{p['resultado_especial']}]" if p.get("resultado_especial") else ""
    return (f"{p['temporada']} {p['data'] or '----------'} {p['fase']}/{p['grupo']}/{p['rodada']}: "
            f"{p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}{pen}{esp} "
            f"<{p['fonte']}|{p['fonte_id']}> {p.get('observacao','')[:80]}")
