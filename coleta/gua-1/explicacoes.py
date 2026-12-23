"""Correções e explicações da coleta da 1ª divisão da Guatemala, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
_NOTA24 = "nota do W.O. de Municipal x Mixco partida em três linhas: junta na linha do jogo (GUA1-008)"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("guat2024", 333): ("originally 0-0,", "originally 0-0, Municipal fielded five foreign players simultaneously]", _NOTA24),
    ("guat2024", 334): ("Zacapa                 Municipal fielded five foreign", "Zacapa", _NOTA24),
    ("guat2024", 335): ("[Feb 4]                                          players simultaneously]", "[Feb 4]", _NOTA24),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1998/99", "guat99:319"): "tabela acumulada (fase regular + grupo do rebaixamento); a página dá parte dos jogos do grupo do "
                               "rebaixamento só com o resultado (\"home win\", \"draw\"), sem placar",
    ("1998/99", "guat99:380"): "a mesma tabela acumulada, repetida no fim (fase regular + grupo do rebaixamento); a página dá parte dos jogos do grupo do "
                               "rebaixamento só com o resultado (\"home win\", \"draw\"), sem placar",
}
EXPLICACOES: dict[str, list[str]] = {
    "1998/99": ["o \"Relegation Playoff\" da página (l.315) é o grupo do rebaixamento (10 rodadas): fase da liga, entra na soma; "
                "como 12 jogos dele só têm o resultado (\"home win\", \"draw\"), o 7º ao 12º vêm da tabela acumulada publicada "
                "(32 jogos; Xelajú MC 12º, rebaixado) (RC5-111)",
                "a copa da temporada ('Guatemala Cup [\"Aqua Cup\"] 1998/99', l.426) fica fora: o trecho para no título dela "
                "(antes, 37 jogos da copa entravam como fases da liga) (RC5-111)"],
    "2008 Clausura": ["o Heredia perdeu a repescagem em campo, mas ganhou no tribunal o 1º jogo (3-0) e ficou na 1ª divisão: "
                      "não é rebaixado (nota da guat08, l.493-496) (RC5-110)"],
}


# Vice por outra fonte, onde a lista de campeões da RSSSF não tem ou erra (revisão de 03/12/2026): temporada -> (vice, fonte).
# GUA1-002: o vice saía como o 2º da fase regular; o certo é o da fase final (RSSSF onde a página a tem; Wikipédia es nos outros)
VICES_OUTRAS_FONTES: dict[str, tuple[str, str]] = {
    # GUA1-001 (reconferência de 10/12): edições só com a tabela, mas a guat2012 traz as finais
    "2011 Apertura": ("Comunicaciones", "RSSSF guat2012 (final: Municipal 2-0 e 2-0 Comunicaciones)"),
    "2012 Clausura": ("Municipal", "RSSSF guat2012 (final: Xelajú 2-1 Municipal, prorrogação, 3-1 nos pênaltis)"),
    "1957/58": ("Municipal", "RSSSF guat58 (Second Place Playoff: Municipal 2-1 Aurora) e Wikipédia es"),
    "1969/70": ("Aurora", "RSSSF guat70 (Hexagonal Final: 2.Aurora) e Wikipédia es"),
    "1975": ("Comunicaciones", "RSSSF guat75 (Triangular Final: 2.Comunicaciones) e Wikipédia es"),
    "1977": ("Municipal", "Wikipédia es (subcampeón 1977-78)"),
    "1979/80": ("Cobán Imperial", "Wikipédia es"),
    "1980": ("Juventud Retalteca", "Wikipédia es"),
    "1981": ("Xelajú MC", "Wikipédia es"),
    "1985/86": ("Juventud Retalteca", "Wikipédia es (subcampeón 1985)"),
    "1989/90": ("Suchitepéquez", "Wikipédia es"),
    "1990/91": ("Municipal", "Wikipédia es"),
    "1992/93": ("Comunicaciones", "Wikipédia es"),
    "1993/94": ("Escuintla", "RSSSF guat94 (Championship Playoff: Municipal x Escuintla) e Wikipédia es"),
    "1994/95": ("Aurora", "Wikipédia es"),
    "1998/99": ("Municipal", "RSSSF guat99 (Title Playoff: 2.Municipal) e Wikipédia es"),
}


# Rebaixamento que a página desfaz (reconferência de 15/12, RC5-110): temporada -> (nome, motivo). A nota é de várias linhas e
# a frase "Heredia relegated" vem antes do "however ... thereby escaping relegation"
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {
    # guat08 l.493-496: "NB: Universidad promoted, Heredia relegated; however, Heredia had protested against Universidad's use
    # ot two suspended players in the first leg and had it awarded 3-0 to them, thereby escaping relegation; they were renamed
    # Heredia-Jaguares for 2008/09" (joga o Apertura 2008, 7º)
    "2008 Clausura": ("Heredia", "ganhou no tribunal o 1º jogo da repescagem contra o Universidad (3-0, escalação irregular) e "
                                 "ficou na 1ª divisão (RSSSF guat08)"),
}
