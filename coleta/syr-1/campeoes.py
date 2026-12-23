"""Campeão, vice e 3º de cada temporada da liga da Síria pela lista da RSSSF (data/coleta/syr-1/rsssf/syrchamp.html:
"1966/67  Al-Ahly (Aleppo)         Soori (Aleppo)           Ghazy (Deir ez-Zor)", em colunas de largura fixa), de
1966/67 a 2025/26 (escopo de 23/12/2026, opção A: as 55 edições de "Number of Titles (55)"; 2026/27, em andamento, fica
de fora). Os anos "no tournament" (1970/71, 1971/72, 1973/74, 1977/78 e 1980/81) não entram. Não houve 2012/13: depois
da 2011/12 vêm as temporadas de ano civil "2013" e "2014", e a 2014/15.

2010/11 fica sem campeão (decisão do Guilherme de 23/12/2026, como a Wikipédia e a federação, que cancelou o título em
11/08/2011): a liga parou na 15ª rodada pela guerra civil, e a final Al-Shorta x Al-Jaish de setembro só deu a vaga na
Copa da AFC. A RSSSF dá o título ao Al-Shorta ("criteria for qualification unclear") e conta 55; o pacote conta 54.

Uso como biblioteca: lista() -> [{"temporada": "1966/67", "campeao", "co_campeao", "vice", "terceiro": nome de exibição
ou None, "sem_campeao": ""}]; para conferir: python coleta/syr-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_syr import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "syr-1"
# temporada -> motivo (sem campeão); o campeão da RSSSF vai para "campeao_rsssf"
SEM_CAMPEAO = {
    "2010/11": "a liga parou na 15ª rodada (último jogo em 20/03/2011) pela guerra civil; a federação cancelou o título "
               "em 11/08/2011 (a Wikipédia: \"No Championship\"); a final Al-Shorta x Al-Jaish de setembro (0-0 e 1-0) "
               "só deu a vaga na Copa da AFC (decisão do Guilherme de 23/12/2026; a RSSSF dá o título ao Al-Shorta, "
               "\"criteria for qualification unclear\")",
}


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_syr.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "syrchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")
    t = t[:t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s", linha)
        if not m or "no tournament" in linha:
            continue
        tp = m.group(1)
        col = [linha[9:34].strip(), linha[34:59].strip(), linha[59:].strip()]
        camp, vice, terc = (_c(x, tp) for x in col)
        x = {"temporada": tp, "campeao": camp, "co_campeao": None, "vice": vice, "terceiro": terc, "sem_campeao": ""}
        if tp in SEM_CAMPEAO:
            x.update(campeao=None, vice=None, campeao_rsssf=camp, sem_campeao=SEM_CAMPEAO[tp])
        saida.append(x)
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["terceiro"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
