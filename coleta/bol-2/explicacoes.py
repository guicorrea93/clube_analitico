"""Correções e explicações da coleta da 2ª divisão boliviana (bol-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # BOL2-006 (23/12/2026): a volta da promoção de 2024 (Wikipédia em espanhol: "Abandonado", que o leitor descarta;
    # RSSSF bol2024: "Totora Real Oruro abd Royal Pari [abandoned at 3-0 in 81', Royal Pari walked off]", "CD Totora Real
    # Oruro promoted, Royal Pari relegated")
    "2024": [{"mandante": "Real Oruro", "visitante": "Royal Pari", "gm": 3, "gv": 0, "esp": "abd", "data": "2024-12-23",
              "fonte_id": "rsssf:bol2024:1110",
              "fase": "Desempate da promoção (contra a 1ª divisão)",
              "obs": "abandonado aos 81' com 3-0, o Royal Pari saiu de campo; o Real Oruro subiu (RSSSF bol2024 e Wikipédia em "
                     "espanhol, que dá os gols de Bravo 9', Pérez 34' contra e Gustavo Ribeiro 38')"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("bol2025", 1357): ("4.3 der Febrero", "4.3 de Febrero",
                        "\"3 der Febrero\" (erro de digitação): a linha da tabela não era lida (revisão de 23/12, item 3)"),
    ("bol99", 930): ("Second Leg [Dec 15 or 16]", "Second Leg",
                     "a data da volta da promoção é incerta (15 ou 16/12): fica sem data, e não com a da ida"),
    ("bol01", 979): ("", "Promotion Playoff",
                     "a página não põe título antes da promoção contra o Iberoamericana (24/11 e 01/12): sem ele, os dois jogos "
                     "iam para a Final"),
    ("bol03", 1122): ("3.1º de Mayo", "3.Primero de Mayo",
                      "\"3.1º de Mayo\": o número do clube grudado na posição partia a tabela do grupo C em duas"),
    ("bol2021", 913): ("Round 2", "Third Round",
                       "a segunda rodada da Segunda Fase (as llaves da \"Tercera fase\" da Wikipédia) vem só como \"Round 2\""),
    ("bol2023", 1371): ("Gropo B", "Grupo B", "erro de digitação"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # BOL2-004 (23/12/2026): os dois placares de 2012/13 em dúvida na RSSSF ("[3-1?]", "[0-0?]"): o Soccerway dá os da RSSSF
    # (1-2 e 2-2), e com eles as tabelas dos grupos B e C da RSSSF fecham: duas fontes contra a Wikipédia
    ("2012/13", "wiki-es_2012-13:832"): {"gm": 1, "gv": 2, "obs": "placar da RSSSF e do Soccerway; a Wikipédia em espanhol dá 3-1",
                                         "motivo": "RSSSF (1-2) e Soccerway contra a Wikipédia (3-1); a tabela do grupo B da "
                                                   "RSSSF fecha com 1-2 (BOL2-004)"},
    ("2012/13", "wiki-es_2012-13:1124"): {"gm": 2, "gv": 2, "obs": "placar da RSSSF e do Soccerway; a Wikipédia em espanhol dá 0-0",
                                          "motivo": "RSSSF (2-2) e Soccerway contra a Wikipédia (0-0); a tabela do grupo C da "
                                                    "RSSSF fecha com 2-2 (BOL2-004)"},
    # BOL2-005: semifinal de 2020, volta: a Wikipédia dá 0-1 no campo "resultado", mas os gols dela mesma são 2 do Tomayapo
    # (Javier Martínez 67', Matías Vicedo 90+4') e 1 do Fancesa (Ronald Gallegos 58'); a RSSSF dá 2-1 [5-4 pen]; e só há
    # pênaltis se a série empatou (a ida foi 1-2)
    ("2020", "wiki-es_2020:1639"): {"gm": 2, "gv": 1, "obs": "placar da RSSSF e dos gols da própria Wikipédia, que dá 0-1 no "
                                                            "resultado",
                                    "motivo": "RSSSF 2-1 [5-4 pen] e os três gols da Wikipédia contra o \"0:1\" do campo "
                                              "resultado dela (BOL2-005)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2012/13": [
        "Fase de grupos: os jogos são os da Wikipédia (ela tem os 60; a RSSSF, 56). Dois placares divergem entre as fontes, "
        "e a própria RSSSF marca a dúvida: Universitario de Cochabamba x Guabirá, 1-2 na RSSSF (\"[3-1?]\") e 3-1 na "
        "Wikipédia; Ciclón x García Agreda, 2-2 na RSSSF (\"[0-0?]\") e 0-0 na Wikipédia. O Soccerway dá os da RSSSF, e com "
        "eles as tabelas dos grupos B e C da RSSSF fecham: ficam 1-2 e 2-2 (BOL2-004, 23/12/2026; antes ficava o da "
        "Wikipédia).",
    ],
}
