"""Data entre colchetes das páginas da RSSSF ("[Oct 24]", "[Sat, Sept 5]", "[March 3, 1990]"), comum aos leitores da Ásia.

Aceita só o nome do mês inteiro ou abreviado, sem letra colada ("Jun" e "June" sim; "Junior", "Marzooq", "Janmaleki"
não), seguido do dia 1-31, validado com datetime. Antes (revisão de 03/12/2026, KSA1-001 e IRN1-001) bastavam as 3
primeiras letras: "[Junior 6, Fahad Al-Mehallel 15]" virava 6 de junho, a linha de autores passava a ser a data dos jogos
seguintes e os autores se perdiam.

Uso: mes_dia(texto) -> (mês, dia, ano escrito ou None) da primeira data entre colchetes do texto, ou None.
"""
from __future__ import annotations

import datetime
import re

MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
MES_RX = r"(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|oct(?:ober)?|" \
       r"nov(?:ember)?|dec(?:ember)?)"
DIA_SEMANA_RX = r"(?:(?:mon|tue|tues|wed|thu|thur|thurs|fri|sat|sun)[a-z]*\.?,?\s+)?"
DATA = re.compile(rf"\[\s*{DIA_SEMANA_RX}{MES_RX}(?![a-z])\.?\s+(\d{{1,2}})(?!\d)([^\]]*)\]", re.I)


def mes_dia(texto: str) -> tuple[int, int, int | None] | None:
    for m in DATA.finditer(texto or ""):
        mes, dia = MESES[m.group(1).lower()[:3]], int(m.group(2))
        a = re.search(r"\b(19\d\d|20\d\d)\b", m.group(3))
        try:
            datetime.date(int(a.group(1)) if a else 2000, mes, dia)   # 2000: ano bissexto, aceita 29/02
        except ValueError:
            continue
        return mes, dia, int(a.group(1)) if a else None
    return None


def ano_na_temporada(mes: int, dia: int, fim: int, ultima: datetime.date | None) -> int:
    """Ano de uma data sem ano numa página de temporada que termina em `fim`, pela ordem da página: a 1ª data fica no ano
    de início (julho em diante) ou no ano de fim; as seguintes ficam no ano de início enquanto não voltarem mais de 75
    dias em relação à última data lida, e passam ao ano de fim quando voltariam. A janela fixa "agosto a julho" errava as
    temporadas que começam em julho (Irã 2012/13 a 2018/19) e as que acabam em agosto (Irã 2019/20, covid)."""
    if ultima is None:
        return fim - 1 if mes >= 7 else fim
    for ano in (fim - 1, fim):
        try:
            d = datetime.date(ano, mes, dia)
        except ValueError:
            continue
        if d >= ultima - datetime.timedelta(days=75):
            return ano
    return fim
