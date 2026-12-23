"""Identidade dos clubes da liga de Port Vila (van-2): os que já estão na van-1 ficam com o nome de lá (clubes_van.py, carregado
pelo caminho do arquivo, para o "import" não pegar os módulos desta pasta); os outros são clubes de Port Vila (Shefa).

Decisões (regra do plano único: na mesma cidade, troca de nome é o mesmo clube):
- "Galaxy" / "Galaxy FC" = "ABM Galaxy" (como na van-1; a lista da RSSSF escreve "Galaxy FC" e a 2ª divisão, "ABM Galaxy");
- "Amical" = "Amicale" (erro de digitação da página, como na van-1);
- "Siaraga Port Vila": o Siaraga FC da liga de Port Vila (Premia Divisen 2016 a 2020/21) é outro clube, não o Siaraga de
  Luganville que a van-1 tem (nacional de 2013 e 2022/23, pela LFA); a RSSSF já em 2006 lista um Siaraga na 1ª de Port Vila
  e outro "Luganville FA" no mesmo ano. O nome leva a cidade porque "Siaraga" já existe no banco (o de Luganville);
- clubes novos, de Port Vila: Yatel, Westtan Broncos, Narak Tegapu, Mauriki, Mauwia, North Efate United, Penama (o clube
  "Penama FC" de Port Vila, não a província), Naka, Pango Green Bird. Nenhum tem homônimo no banco nem nos clubes.csv.

Uso: clube(nome, ano) -> nome de exibição (ou None).
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from rsssf_oce import chave  # noqa: E402

_spec = importlib.util.spec_from_file_location("clubes_van", AQUI.parent / "van-1" / "clubes_van.py")
van1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(van1)

PV = ("Port Vila", "Shefa")
NOVOS = ("Yatel", "Westtan Broncos", "Narak Tegapu", "Mauriki", "Mauwia", "North Efate United", "Penama", "Naka",
         "Pango Green Bird", "Siaraga Port Vila")
CLUBES: dict[str, tuple[str, str]] = {**van1.CLUBES, **{n: PV for n in NOVOS}}

# regras próprias da van-2, antes das da van-1 (regex sobre chave(nome) sem o "FC" do fim)
REGRAS: list[tuple[str, str]] = [
    (r"^sia ?raga$", "Siaraga Port Vila"),
    (r"^(abm )?galaxy$", "ABM Galaxy"),
    (r"^amicale?$", "Amicale"),   # a regra da van-1 só vale de 2010 em diante
    (r"^pango( green birds?)?$", "Pango Green Bird"),
    (r"^north efate( united| u)?$", "North Efate United"),
    (r"^narak( tegapu)?$", "Narak Tegapu"),
    (r"^westtan broncos$", "Westtan Broncos"),
]
_NOVOS_CHAVE = {chave(n): n for n in NOVOS}


def clube(nome: str, ano: int) -> str | None:
    k = chave(re.sub(r"\s*\([^)]*\)\s*$", "", nome))
    k = re.sub(r" (fc|football club)$", "", k)
    for rx, ex in REGRAS:
        if re.match(rx, k):
            return ex
    if k in _NOVOS_CHAVE:
        return _NOVOS_CHAVE[k]
    return van1.clube(nome, ano)
