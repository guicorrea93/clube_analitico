"""Campeão de cada edição da liga das Ilhas Marianas do Norte.

Escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 33 edições): a lista de campeões da RSSSF inteira
(data/coleta/nmi-1/rsssf/nmarianaschamp.html, de Hans Schöggl, atualizada em 3/12/2026), de 2006/07 a 2026:
- os 31 títulos, um por torneio: até 2011 um por ano (2006/07, 2007, 2008 Spring e 2008 Fall, 2009, 2010, 2011); de 2012
  a 2025 dois por ano, Spring e Fall (2013/14 é o Fall longo de 2013, terminado em junho de 2014; não houve 2014
  Spring); 2026 um só (interrompido pelo tufão Sinlaku e terminado em dezembro);
- 2018 Fall (tufão Yutu) e 2020 Spring (covid-19), abandonados ("abandoned"), entram sem campeão, com a tabela do
  abandono.
Nomes das edições (decisão (1)): "2012 Spring", "2012 Fall"; os de torneio único com o ano ("2009", "2026"); os que
cruzam o ano "2006/07" e "2013/14". Ficam fora: 2005 ("cancelled"), 2015 Fall ("apparently not held", tufão Soudelor) e
2020 Fall ("not held").
2021 Fall (decisão (2)): o campeão é o "CNMI U-18" da RSSSF (o Teen Ayuyu, que ganhou a final do Tan Holdings nos
pênaltis); a Wikipédia diz "All Blue" (na observação da edição).
O campeão da lista é sempre o da edição; o vice sai do importar.py (o finalista ou o 2º da tabela).

Uso: lista() -> [{"temporada", "campeao", "nome_lista"}]; python coleta/nmi-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_nmi import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "nmi-1"
FORA = ("cancelled", "not held")


def lista() -> list[dict]:
    t = html.unescape(re.sub(r"<[^>]+>", "", (DADOS / "rsssf" / "nmarianaschamp.html").read_bytes().decode("latin-1")))
    t = t[t.find("2005"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)(?:\s+\((Spring|Fall)\))?\s+(.+?)\s*$", linha)
        if not m:
            continue
        tp = m.group(1) + (f" {m.group(2)}" if m.group(2) else "")
        nome = m.group(3).strip()
        if any(f in nome for f in FORA):
            continue
        if nome == "abandoned":
            saida.append({"temporada": tp, "campeao": None, "nome_lista": nome})
            continue
        c = clube(nome, tp)
        if c is None:
            raise SystemExit(f"clube sem regra na lista de campeões: {nome!r} ({tp}; acrescente em clubes_nmi.REGRAS)")
        saida.append({"temporada": tp, "campeao": c, "nome_lista": re.sub(r"\s+", " ", nome)})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    xs = lista()
    for x in xs:
        print(x)
    print(len(xs), "edições,", sum(1 for x in xs if x["campeao"]), "títulos")
