"""Quem estava na 1ª divisão numa temporada, para marcar "rebaixado" (= não está na temporada seguinte).

Revisão de 03/12/2026 (NOR1-002, SUI1-001, AUT1-001): juntar os clubes de TODAS as tabelas do artigo da temporada
seguinte (2ª divisão, grupo de acesso, play-off com a 2ª divisão) faz quem caiu parecer que ficou. Aqui:
- pelos jogos (ogol): membro da liga é quem joga nos primeiros 45 dias da temporada ou tem pelo menos a metade da mediana
  de jogos; quem só jogou o play-off ou o grupo de acesso (no fim da temporada) fica de fora;
- pelas tabelas da Wikipédia (sem jogos): só as tabelas fora de seções de play-off, acesso, rebaixamento ou outra divisão.
Fusões e retiradas não são queda (D-18): NAO_REBAIXADOS de cada importador. Os excluídos no meio da temporada seguinte
contam como presentes (BEL1-001).
"""
from __future__ import annotations

import re
from collections import Counter
from datetime import date, timedelta

# seções de outra competição no artigo da temporada; "play-off" sozinho não (o grupo final do título também é play-off)
OUTRA_SECAO = re.compile(r"(?i)elegation|promotion|qualif|kvalifik|second|2\. ?liga|2\. ?divis|1\. ?divisjon|"
                         r"first league|nationalliga b|challenge|regional|landesliga|middle|mittler")


def clubes_pelos_jogos(jogos: list[dict], m: str = "m", v: str = "v", dias: int = 45) -> set:
    """Quem joga nos primeiros 45 dias da temporada (todos os clubes da liga começam juntos; o play-off e o grupo de acesso
    com a 2ª divisão ficam no fim: sui-1 nos anos 1990), mais quem tem pelo menos a metade da mediana de jogos (sem data).
    Com grupo final (tur-1 1962/63), quem só jogou a 1ª fase também começou no início."""
    n = Counter(c for j in jogos for c in (j[m], j[v]))
    if not n:
        return set()
    ks = sorted(n.values())
    mediana = ks[len(ks) // 2]
    res = {c for c, k in n.items() if k * 2 >= mediana}
    datas = sorted(j["data"] for j in jogos if j.get("data"))
    if datas:
        limite = (date.fromisoformat(datas[0]) + timedelta(days=dias)).isoformat()
        res |= {c for j in jogos if j.get("data") and j["data"] <= limite for c in (j[m], j[v])}
    return res


def clubes_pelas_tabelas(tbs: list[dict]) -> set:
    """Clubes das tabelas da 1ª divisão do artigo (o caminho de seções sem play-off, acesso ou outra divisão)."""
    boas = [tb for tb in tbs if not any(OUTRA_SECAO.search(s or "") for s in (tb.get("caminho") or []))]
    return {x["clube"] for tb in (boas or tbs) for x in tb["times"]}
