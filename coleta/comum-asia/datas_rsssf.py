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


def ano_na_temporada(mes: int, dia: int, fim: int, virou: bool) -> int:
    """Ano de uma data sem ano numa página de temporada que termina em `fim`, sempre entre 01/07 do ano de início e 31/08
    do ano de fim: setembro a dezembro no ano de início; janeiro a junho no ano de fim; julho e agosto no ano de início até
    a página passar por uma data de janeiro a junho (`virou`), e no ano de fim depois (Irã: temporadas que começam em
    julho, e 2019/20, que acabou em agosto, pela covid).

    Revisão de 03/12/2026 e reconferência de 10/12 (RC5-051 a 053): a versão anterior guardava a última data lida e a
    levava adiante com max(); um jogo remarcado no meio da página empurrava as rodadas seguintes um ano para a frente
    (cerca de 350 jogos na Arábia, nos Emirados e no Irã). Agora o ano não depende da ordem dos jogos, só da virada."""
    if mes >= 9:
        return fim - 1
    if mes <= 6:
        return fim
    return fim if virou else fim - 1
