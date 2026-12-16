"""Campeão de cada temporada da liga chinesa pela lista da RSSSF (data/coleta/chn-1/rsssf/chinachamp.html, parte
"Professional Championship": "1994    Dalian Wanda"), de 1994 em diante (parte 1 do escopo de 16/12/2026; a parte 2
traz 1951 a 1993). A lista não tem o vice (vem da tabela; importar.py).

- 2003: "not awarded": o título do Shanghai Shenhua foi cassado em fevereiro de 2013 por manipulação de resultados
  ("[*] the 2003 title won by Shanghai Shenhua was revoked in February 2013 for match fixing"): edição sem campeão;
- "2021/22" na lista: a temporada de 2021, que terminou em janeiro de 2022, é a "2021" do ogol e da Wikipédia.

Uso como biblioteca: lista() -> [{"temporada": "1994", "campeao", "co_campeao", "vice": nome de exibição ou None,
"sem_campeao": motivo ou ""}]; para conferir: python coleta/chn-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_chn import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "chn-1"
SEM_CAMPEAO = {"2003": "título do Shanghai Shenhua cassado em fevereiro de 2013 por manipulação de resultados (RSSSF: "
                       "\"the 2003 title won by Shanghai Shenhua was revoked in February 2013 for match fixing\"; a "
                       "federação não deu o título a outro clube)"}


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_chn.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "chinachamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("\nProfessional Championship"):t.find("Number of Professional Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4})(?:/\d{2})?\s+(.+?)\s*$", linha)
        if not m:
            continue
        tp = m.group(1)
        if tp in SEM_CAMPEAO:
            assert re.search(r"(?i)not awarded", m.group(2)), (tp, m.group(2))
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None, "sem_campeao": SEM_CAMPEAO[tp]})
            continue
        saida.append({"temporada": tp, "campeao": _c(m.group(2).strip(), tp), "co_campeao": None, "vice": None,
                      "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", x["sem_campeao"][:40])
