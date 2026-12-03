"""Funções comuns da revisão BRB (estaduais CE, GO, SC, BA, PE)."""
import csv, json, re, sqlite3, unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SLUGS = {"bra-ce-1": "CE", "bra-go-1": "GO", "bra-sc-1": "SC", "bra-ba-1": "BA", "bra-pe-1": "PE"}


def pacote(slug, arq):
    with open(RAIZ / "data" / "coleta" / slug / "pacote" / (arq + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def painel(slug, local=True):
    p = RAIZ / "painel" / "dados" / (slug + ".js")
    s = p.read_text(encoding="utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))


def db():
    return sqlite3.connect("file:%s?mode=ro" % (RAIZ / "db" / "futebol.db").as_posix(), uri=True)


def chave(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)|-[a-z]{2}$", "", s)
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\b(ec|fc|sc|ac|ae|aa|ad|esporte|clube|sport|club|futebol|de|do|da|e)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()
