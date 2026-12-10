"""Correções e explicações da coleta da 1ª divisão sudanesa, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha" ou "ogol:<id>").
- ANULA_CLUBE: clube que desistiu ou foi excluído no meio do campeonato (jogos anulados): (clube, motivo) ou lista.
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
# 2026: a RSSSF parou na decisão de 13/07 (clássico de 10/06 dado 2-0 ao Al-Merreikh); em novembro o comitê de recursos
# da federação a anulou, o 0-1 de campo voltou a valer e o título ficou com o Al-Hilal (como no ogol e na Wikipédia); o
# Al-Merreikh recorreu ao CAS (pendente). A tabela e a lista de campeões vão com o 0-1
_CAS_2026 = "decisão de novembro do comitê de recursos: vale o 0-1 de campo no clássico de 10/06; título do Al-Hilal"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    **{("soed2026", n): ("1.Al-Merreikh (Omdurman)          7   7  0  0  23- 3  21       Champions",
                         "1.Al-Hilal (Omdurman)             7   7  0  0  16- 1  21       Champions", _CAS_2026)
       for n in (469, 539)},
    **{("soed2026", n): ("2.Al-Hilal (Omdurman)             7   6  0  1  15- 3  18",
                         "2.Al-Merreikh (Omdurman)          7   6  0  1  21- 4  18", _CAS_2026) for n in (470, 540)},
    ("soedchamp", 108): ("2026   Al-Merreikh (Omdurman)                  Al-Hilal (Omdurman)",
                         "2026   Al-Hilal (Omdurman)                     Al-Merreikh (Omdurman)", _CAS_2026),
}
_N2009 = ("{} {}; fica a RSSSF, que fecha com a tabela da página (SDN1-005)")
CORRIGE: dict[tuple[str, str], dict] = {
    ("2009", "soed09:286"): {"nota": _N2009.format("a Wikipédia en (matriz de resultados de 2009) e o ogol dão", "1-0"), "motivo": "placar diferente na Wikipédia e no ogol (nota)"},
    ("2009", "soed09:98"): {"nota": _N2009.format("a Wikipédia en (matriz de resultados de 2009) dá", "3-0"), "motivo": "placar diferente na Wikipédia (nota)"},
    ("2022/23", "soed2023:484"): {"descartar": True, "motivo": "nota (\"Rounds ... not played\") lida como jogo"},
    ("2026", "soed2026:534"): {"gm": 0, "gv": 1, "oficial": None,
                               "nota": "dado 2-0 ao Al-Merreikh em 13/07 (o Al-Hilal escalou 8 estrangeiros; o limite é 5); "
                                       "em novembro o comitê de recursos da federação anulou a decisão e o 0-1 de campo "
                                       "voltou a valer; o Al-Merreikh recorreu ao CAS",
                               "motivo": "a RSSSF parou na decisão de julho (2-0, título do Al-Merreikh); ogol, Wikipédia e "
                                         "as notícias de novembro (goal.com, panafricafootball.com) dão o 1-0 de campo e o "
                                         "título ao Al-Hilal; o recurso ao CAS segue pendente"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    **{t: ["A lista de campeões da Wikipédia em inglês (\"Championship history\", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado)."] for t in ("1967", "1968", "1969", "1971", "1973", "1975", "1978")},
    "1988": ["As Wikipédias en, fr e ar dão o Al-Mawrada campeão; a RSSSF dá o Al-Hilal de Omdurman, com o Al-Merreikh "
             "vice. Fica a RSSSF (decisão D-44 do Guilherme, 09/12/2026), com esta nota."],
    "2018/19": ["Os jogos da fase final e do grupo do rebaixamento anteriores a 20/06 foram anulados (\"all matches played "
                "prior to Jun 20 were annulled\") e ficam fora do pacote."],
    "2025": ["Três clubes empataram com 14 pontos na fase final; a ordem é a do confronto direto (RSSSF). O ogol não tem o "
             "Al-Merreikh de El Obeid x Al-Merreikh dado 0-3 (jogador irregular) e põe o Al-Ahli de Wad Medani em 2º: o "
             "vice fica com a RSSSF, a única fonte que dá a ordem."],
    "2026": ["O clássico de 10/06 (Al-Merreikh 0-1 Al-Hilal) foi dado 2-0 ao Al-Merreikh em 13/07 (o Al-Hilal escalou 8 "
             "estrangeiros; o limite é 5), e a RSSSF dá o título ao Al-Merreikh. Em novembro de 2026 o comitê de recursos "
             "da federação anulou essa decisão: vale o 0-1 de campo, e o Al-Hilal é o campeão, como no ogol, na Wikipédia "
             "e nas notícias (goal.com, panafricafootball.com). O Al-Merreikh recorreu ao CAS; se o CAS mudar, a "
             "correção sai (explicacoes.py)."],
}
