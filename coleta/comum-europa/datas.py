"""Datas das fontes: correções comuns a todas as ligas."""
from __future__ import annotations


def data_ogol(data: str | None, ano_inicio: int, ano_civil: bool = False) -> str | None:
    """A data do link do ogol, para os importadores. Nos jogos antigos o ogol grava o ano como "0000" (SCO1-001):
    "0000-MM-DD" fica com o ano pela temporada (de julho em diante, o ano de início; senão, o seguinte; numa liga de ano
    civil, o próprio ano) e "0000-00-00" fica sem data. O calendário guarda a data como o ogol dá."""
    if not data or not data.startswith("0000"):
        return data
    mes = data[5:7]
    if mes == "00" or data[8:10] == "00":
        return None
    return f"{ano_inicio if ano_civil or int(mes) >= 7 else ano_inicio + 1}{data[4:]}"
