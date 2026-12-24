"""Hora local dos jogos da coleta Europa (PE-T1, decisão do Guilherme de 24/12/2026).

A coluna `hora` do pacote guarda a hora local do jogo, no fuso do país da liga, como no rus-1. As fontes dão a hora em
fusos diferentes:

- ogol (zerozero, www.ogol.com.br): no horário de Brasília (America/Sao_Paulo, com o horário de verão de antes de
  2019), conferido com a ESPN em mais de 90% dos jogos do rus-1;
- ESPN: em UTC (o campo `date` do placar diário);
- football-data.co.uk: no horário do Reino Unido (Europe/London);
- transfermarkt: no horário da Europa Central da página em inglês (Europe/Berlin), quando não diz outro;
- RSSSF e Wikipédia: a hora local, quando dão.

Uso: `hora_local(data, hora, "ogol", "nor-1")` -> "HH:MM" no fuso da liga, ou None. A data não muda: as fontes dão a
data do jogo no país (a hora é que vem no fuso delas), e, na Europa, a diferença para Brasília (3 a 8 horas) não leva
um jogo da tarde ou da noite para outro dia. Quando a conversão passa da meia-noite, a função devolve a hora e
`mudou_dia(...)` diz True, para o importador avisar no relatório.

O que a conversão das 58 ligas ensinou (24/12/2026; cada importador trata na sua função de hora):
- **Hora desconhecida do ogol:** o jogo sem horário aparece com a meia-noite da Europa vista de Brasília (19:00 a
  22:00) ou com "00:00" cru nas temporadas antigas. Convertida, cai entre 23:00 e 04:00 locais, quase sempre em outro
  dia (`mudou_dia`): esses jogos ficam sem hora, com o aviso no relatório. Hora local antes das 08:00 também fica sem
  hora.
- **Temporadas antigas do ogol na hora local:** em algumas ligas o ogol traz a hora local digitada, sem converter
  (sui-1 até 1969/70, aut-1 até 1964/65, por-1 1935/36 a 1953/54, fra-1 1946/47 a 1950/51, urs-1). O teste é o jogo de
  inverno de domingo à tarde: na hipótese de Brasília, ele cairia às 18:00 ou depois.
- **Erros de 1 hora:** o ogol erra 1 hora em parte das temporadas de algumas ligas (fra-1 1997/98 e 1998/99, pol-1
  1999/00 a 2003/04, nor-1 2000 a 2007, cze-1 2005/06); a ESPN erra no sábado antes da troca de horário europeia (até
  2012); o transfermarkt antigo (2005 a 2009) erra 1 hora em várias ligas. Antes de pôr uma hora nova, confira a
  temporada com outra fonte.
- **Fuso dentro do país:** o esp-1 dá a hora das Canárias nos jogos em casa do Las Palmas e do Tenerife, o por-1 a dos
  Açores nos do Santa Clara, e o urs-1 a de cada cidade (a que o ogol guarda), não a de Moscou.
"""
from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

# fuso de cada liga (o do país; na Rússia, o de Moscou, como no rus-1; no Cazaquistão, o de Almaty; o da URSS só vale
# para as fontes que dão outro fuso: o urs-1 guarda a hora de cada cidade, ver acima)
FUSO_LIGA: dict[str, str] = {
    "eng": "Europe/London", "esp": "Europe/Madrid", "ita": "Europe/Rome", "ger": "Europe/Berlin",
    "fra": "Europe/Paris", "por": "Europe/Lisbon", "ned": "Europe/Amsterdam", "sco": "Europe/London",
    "bel": "Europe/Brussels", "tur": "Europe/Istanbul", "gdr": "Europe/Berlin", "gre": "Europe/Athens",
    "cze": "Europe/Prague", "tch": "Europe/Prague", "pol": "Europe/Warsaw", "nor": "Europe/Oslo",
    "den": "Europe/Copenhagen", "cyp": "Asia/Nicosia", "sui": "Europe/Zurich", "aut": "Europe/Vienna",
    "hun": "Europe/Budapest", "cro": "Europe/Zagreb", "swe": "Europe/Stockholm", "rou": "Europe/Bucharest",
    "ukr": "Europe/Kyiv", "aze": "Asia/Baku", "isr": "Asia/Jerusalem", "svn": "Europe/Ljubljana",
    "svk": "Europe/Bratislava", "bul": "Europe/Sofia", "srb": "Europe/Belgrade", "yug": "Europe/Belgrade",
    "rus": "Europe/Moscow", "isl": "Atlantic/Reykjavik", "irl": "Europe/Dublin", "arm": "Asia/Yerevan",
    "lva": "Europe/Riga", "bih": "Europe/Sarajevo", "kvx": "Europe/Belgrade", "fin": "Europe/Helsinki",
    "kaz": "Asia/Almaty", "mda": "Europe/Chisinau", "fro": "Atlantic/Faroe", "alb": "Europe/Tirane",
    "mkd": "Europe/Skopje", "blr": "Europe/Minsk", "ltu": "Europe/Vilnius", "gib": "Europe/Gibraltar",
    "and": "Europe/Andorra", "mlt": "Europe/Malta", "est": "Europe/Tallinn", "geo": "Asia/Tbilisi",
    "nir": "Europe/Belfast", "lux": "Europe/Luxembourg", "mne": "Europe/Podgorica", "wal": "Europe/London",
    "smr": "Europe/San_Marino", "urs": "Europe/Moscow",
}

# fuso em que cada fonte dá a hora
FUSO_FONTE: dict[str, str] = {
    "ogol": "America/Sao_Paulo", "espn": "UTC", "football-data": "Europe/London", "transfermarkt": "Europe/Berlin",
}


def fuso(slug: str) -> ZoneInfo:
    return ZoneInfo(FUSO_LIGA[slug.split("-")[0]])


def _converter(data: str, hora: str, fonte: str, slug: str) -> datetime | None:
    if not data or not hora or fonte not in FUSO_FONTE:
        return None
    try:
        d = datetime.fromisoformat(f"{data[:10]}T{hora[:5]}")
    except ValueError:
        return None
    return d.replace(tzinfo=ZoneInfo(FUSO_FONTE[fonte])).astimezone(fuso(slug))


def hora_local(data: str | None, hora: str | None, fonte: str, slug: str) -> str | None:
    """A hora da fonte ("HH:MM", no fuso dela) na hora local da liga. Sem data ou sem hora: None. Fonte que já dá a hora
    local (RSSSF, Wikipédia): devolve a hora como veio."""
    if not hora:
        return None
    if fonte not in FUSO_FONTE:
        return hora[:5]
    d = _converter(data, hora, fonte, slug)
    return d.strftime("%H:%M") if d else None


def mudou_dia(data: str | None, hora: str | None, fonte: str, slug: str) -> bool:
    """True quando a hora local cai em outro dia (o importador avisa no relatório)."""
    d = _converter(data, hora, fonte, slug)
    return bool(d) and d.date().isoformat() != data[:10]
