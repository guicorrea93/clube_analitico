"""Campeão e vice de cada temporada da liga dos Emirados pela Wikipédia em inglês (página "UAE Pro League", seção "List of
champions", em data/coleta/uae-1/wikipedia/en_uae_pro_league.txt), conferidos com a lista da RSSSF (uaechamp.html).

A tabela da Wikipédia usa "rowspan": um campeão (ou vice) escrito uma vez vale para as linhas de baixo ("rowspan=2 |Al
Ahli" em 1974–75 vale também para 1975–76). A leitura repete a célula nas linhas que ela cobre.

Uso como biblioteca: lista() -> [{"temporada": "1973/74", "fim": 1974, "campeao": nome de exibição ou None, "vice": ...,
"situacao": "" | "cancelada"}]; rsssf() -> {fim: nome de exibição do campeão}.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_uae import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "uae-1"


def _c(txt: str) -> str:
    txt = re.sub(r"'''?|\{\{[^}]*\}\}|\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", lambda m: m.group(1) or "", txt).strip()
    c = clube(txt)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r}")
    return c


def lista() -> list[dict]:
    t = (DADOS / "wikipedia" / "en_uae_pro_league.txt").read_text(encoding="utf-8")
    t = t[t.find("==List of champions=="):]
    t = t[:t.find("\n|}")]
    saida, pend = [], {"campeao": (0, None), "vice": (0, None)}   # célula com rowspan: (linhas que faltam, clube)
    for bloco in t.split("\n|-")[1:]:
        cel = [re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c).strip()   # "[[1974–75 UAE Football League|1974–75]]"
               for c in re.split(r"\n\|", "\n" + bloco.strip()) if c.strip()]
        m = next((re.search(r"(\d{4})\s*[–-]\s*(\d{2})", c) for c in cel if re.search(r"^\d{4}\s*[–-]\s*\d{2}$", c)), None)
        if not m:
            continue
        ini = int(m.group(1))
        i = next(k for k, c in enumerate(cel) if re.search(r"^\d{4}\s*[–-]\s*\d{2}$", c))
        resto = cel[i + 1:]
        if any("Cancelled" in c for c in resto):
            saida.append({"temporada": f"{ini}/{(ini + 1) % 100:02d}", "fim": ini + 1, "campeao": None, "vice": None,
                          "situacao": "cancelada"})
            continue
        valores = {}
        for campo in ("campeao", "vice"):
            n, c = pend[campo]
            if n > 0:
                valores[campo] = c
                pend[campo] = (n - 1, c)
                continue
            if not resto:
                valores[campo] = None
                continue
            celula = resto.pop(0)
            rs = re.search(r'rowspan="?(\d+)"?\s*\|(.*)$', celula)
            nome = _c(rs.group(2) if rs else celula)
            valores[campo] = nome
            if rs:
                pend[campo] = (int(rs.group(1)) - 1, nome)
        saida.append({"temporada": f"{ini}/{(ini + 1) % 100:02d}", "fim": ini + 1, "campeao": valores["campeao"],
                      "vice": valores["vice"], "situacao": ""})
    return saida


def rsssf() -> dict[int, str | None]:
    b = (DADOS / "rsssf" / "uaechamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("National Championship"):t.find("Number of Wins")]   # fora a liga amadora de Dubai, mais abaixo
    saida = {}
    for m in re.finditer(r"^(\d{4})/(\d{2})\s+(.+?)\s*(?:\[.*)?$", t, flags=re.M):
        nome = m.group(3).strip()
        saida[int(m.group(1)) + 1] = None if re.search(r"(?i)not completed|abandoned|cancel", nome) else _c(nome)
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    r = rsssf()
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["situacao"],
              "" if r.get(x["fim"], "?") == x["campeao"] else f"<< RSSSF: {r.get(x['fim'], '?')}")
