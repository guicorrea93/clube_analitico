"""Campeão de cada temporada da liga chinesa pela lista da RSSSF (data/coleta/chn-1/rsssf/chinachamp.html: "1994
Dalian Wanda"), de 1951 em diante (escopo de 16/12/2026, opção C, em duas partes: 1994 a 2026 e 1951 a 1993). O vice e
o 3º de 1951 a 1986 vêm da lista de campeões da Wikipédia (wikipedia/en_campeoes.txt, "Champions | Runners-up | Third
place"); nas outras temporadas, o vice é o 2º da classificação (importar.py).

- Anos sem campeonato ("not held": 1952, 1959, 1967 a 1972 e 1975) não entram;
- sem campeão: 1966 ("not completed", parado pela Revolução Cultural), 1976 ("not finished") e 1983 (sem campeão
  nacional por causa dos Jogos Nacionais: "Tianjin (Northern Group) / Guangdong (Southern Group)", os vencedores dos dois
  grupos); 2003 (título do Shanghai Shenhua cassado em fevereiro de 2013 por manipulação de resultados: "[*] the 2003
  title won by Shanghai Shenhua was revoked in February 2013 for match fixing");
- "2021/22" na lista: a temporada de 2021, que terminou em janeiro de 2022, é a "2021" do ogol e da Wikipédia.

Uso como biblioteca: lista() -> [{"temporada": "1994", "campeao", "co_campeao", "vice", "terceiro": nome de exibição ou
None, "sem_campeao": motivo ou ""}]; para conferir: python coleta/chn-1/campeoes.py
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
SEM_CAMPEAO = {
    "1966": "campeonato parado na primeira fase pela Revolução Cultural (RSSSF: \"not completed\"; \"tournament suspended "
            "during First Round because of Cultural Revolution\")",
    "1976": "campeonato não terminado (RSSSF: \"not finished\"; só a primeira fase)",
    "1983": "sem campeão nacional por causa dos Jogos Nacionais: Tianjin venceu o grupo norte e Guangdong o grupo sul "
            "(RSSSF: \"No Overall Champion because of National Games\")",
    "2003": "título do Shanghai Shenhua cassado em fevereiro de 2013 por manipulação de resultados (RSSSF: \"the 2003 "
            "title won by Shanghai Shenhua was revoked in February 2013 for match fixing\"; a federação não deu o título "
            "a outro clube)",
}


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_chn.REGRAS)")
    return c


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c)
    return re.sub(r"'{2,3}|\{\{[^}]*\}\}|\(\d+\)", "", c).strip(" |")


def wiki_podio() -> dict[str, tuple[str, str, str]]:
    """{ano: (campeão, vice, 3º)} da lista de campeões da Wikipédia, de 1951 a 1986 (grafias da Wikipédia)."""
    t = (DADOS / "wikipedia" / "en_campeoes.txt").read_text(encoding="utf-8")
    t = t[:t.find("=== Semi-professional era")]
    saida = {}
    for bloco in re.split(r"\n\|-", t):
        m = re.search(r"\{\{center\|(\d{4})\}\}", bloco)
        if m:
            cel = [_limpa(c) for c in re.split(r"\n\|", bloco[m.end():]) if c.strip()]
            saida[m.group(1)] = tuple(cel[:3])
    return saida


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "chinachamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("Championship of China"):t.find("Number of Professional Titles")]
    podio = wiki_podio()
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4})(?:/\d{2})?\s+(.+?)\s*$", linha)
        if not m or re.search(r"(?i)not held", m.group(2)):
            continue
        tp = m.group(1)
        vice = terceiro = None
        if tp in podio:
            vice, terceiro = (_c(x, tp) for x in podio[tp][1:3])
        if tp in SEM_CAMPEAO:
            assert re.search(r"(?i)not awarded|not completed|not finished|northern group", m.group(2)), (tp, m.group(2))
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None, "terceiro": None,
                          "sem_campeao": SEM_CAMPEAO[tp]})
            continue
        saida.append({"temporada": tp, "campeao": _c(re.sub(r"\s*\(.*$", "", m.group(2)).strip(), tp), "co_campeao": None,
                      "vice": vice, "terceiro": terceiro, "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", x["sem_campeao"][:40])
