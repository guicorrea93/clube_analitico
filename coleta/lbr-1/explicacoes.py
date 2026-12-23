"""Correções e explicações da coleta do campeonato nacional da Libéria, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- DESCARTA_CLUBE: clube cujos jogos ficam fora do pacote (decisão de escopo): temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- TABELA_FINAL: edições com várias tabelas no meio da temporada: temporada -> ["página:linha"] das que valem (as outras
  ficam fora da conferência e da classificação, como tabelas do meio da temporada).
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2009, tabela final: " 8.UMC Roots  32  11 13  9  37-21  45": 11 + 13 + 9 = 33, não 32; com 12 empates fecham os
    # jogos (32) e os pontos (11 x 3 + 12 = 45). Sem a troca, a linha não era lida e a tabela se partia em duas
    ("liber09", 529): ("32  11 13  9  37-21  45", "32  11 12  9  37-21  45",
                       "11 + 13 + 9 dá 33 jogos; com 12 empates fecham os 32 jogos e os 45 pontos da própria linha"),
}
_WO08 = "W.O. ({q} dns); a nota do alto da página: \"walkovers awarded 2-0 wins\""
_DNS = "decidido fora de campo sem placar (\"awd\", \"{q} dns\"): vitória do {v}, sem placar conhecido"
CORRIGE: dict[tuple[str, str], dict] = {
    # 2008: "FC AK Liberia  w/o NPA Anchors  [NPA dns]" e "Mighty Blue Angels  w/o Devereaux FC  [Devereaux dns]", sem
    # placar; a página: "NB: walkovers awarded 2-0 wins"
    ("2008", "liber08:35"): {"oficial": (2, 0), "motivo": _WO08.format(q="NPA Anchors")},
    ("2008", "liber08:50"): {"oficial": (2, 0), "motivo": _WO08.format(q="Devereux FC")},
    # 2009: "awd" sem placar, com quem não compareceu na nota: a vitória é do outro (o leitor contava derrota para os dois)
    ("2009", "liber09:338"): {"esp": "wo_v", "motivo": _DNS.format(q="PYC Jubilee", v="Gedi & Sons")},
    ("2009", "liber09:433"): {"esp": "wo_m", "motivo": _DNS.format(q="FC AK Liberia", v="Barrack Young Controllers")},
    ("2009", "liber09:504"): {"esp": "wo_m", "motivo": _DNS.format(q="Invincible Eleven", v="Mighty Barrolle")},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
DESCARTA_CLUBE: dict[str, tuple[str, str]] = {
    # decisão do Guilherme (23/12, opção A): os jogos do Jubilee FC ficam de fora; vale a tabela final de 14 clubes
    "2025/26": ("Jubilee FC", "incluído pela CAS depois da 9ª rodada e excluído depois da 24ª, com todos os resultados "
                              "anulados (\"excluded; all results annulled\"); decisão do Guilherme (23/12): os jogos ficam "
                              "de fora"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
TABELA_FINAL: dict[str, list[str]] = {
    "2002": ["liber02:19", "liber02:34", "liber02:161", "liber02:176"],   # os grupos; a do "Big 8" é da 5ª rodada (de 7)
    "2004": ["liber04:17", "liber04:129"],
    "2005": [],   # a tabela final da página não tem os gols (classificação incompleta); a outra é da RSSSF
    "2006": ["liber06:242"],
    "2007": ["liber07:342"],   # a da RSSSF com os resultados conhecidos e inferidos (12 de setembro)
    "2009": ["liber09:522"],
    "2010/11": [],
    "2015": ["liber2015:166", "liber2015:177"],   # os grupos com os resultados conhecidos (a de 112/123 é da 7ª rodada)
    "2016": ["liber2016:24", "liber2016:266"],   # a "Reported Final Table" (a de baixo dela é a correção da RSSSF)
    "2016/17": ["liber2017:26", "liber2017:370"],   # a de 10 de setembro, depois do W.O. dado ao LPRC Oilers
}
EXPLICACOES: dict[str, list[str]] = {
    "2002": ["Na tabela do grupo 1, a linha do Young Survivors está errada na página (\"11  0  3  8  5-18  8  [3?]\"; "
             "\"record Young Survivors erroneous\"): fica como a página traz, com os 8 pontos."],
    "2016": ["A RSSSF traz duas tabelas finais: a publicada (\"Reported Final Table\"), que é a classificação, e uma "
             "correção dela (\"the above standings show a number of inconsistencies ... the correct final standings may "
             "look like this\"), que fica fora: muda a campanha do Keitrace, do Mighty Dragons e do NPA Anchors, não a "
             "ordem."],
    "2016/17": ["A tabela de 10 de agosto (\"Table at Conclusion of League\") fica fora: o jogo LPRC Oilers x FC Fassell "
                "da 19ª rodada foi dado ao LPRC Oilers um mês depois do fim, e a tabela de 10 de setembro (\"Final (?!) "
                "Table\") é a que vale: o Mighty Barrolle cai no lugar do LPRC Oilers."],
    "2021/22": ["Nimba United 2-1 LPRC Oilers (6/1/2022) tem a nota \"[awarded 3-0?]\": a tabela da RSSSF conta o 2-1 "
                "de campo e a da Wikipédia o 3-0 dado; fica o 3-0 (a nota e a Wikipédia), e a classificação usa os "
                "números dos jogos (os pontos são os mesmos).",
                "Dois jogos do ogol ficam sem par: Freeport 0-3 LISCR e Watanga 0-0 Mighty Barrolle, com data de março de "
                "2023 (um ano depois); a RSSSF tem Freeport FC 3-3 LISCR FC (27/3/2022) e Watanga FC 4-1 Mighty "
                "Barrolle (3/4/2022), e a tabela fecha com eles.",
                "Os play-offs do rebaixamento entram (só clubes da 1ª divisão): o 1º entre o 9º e o 10º (MC Breweries 0-2 "
                "Invincible Eleven e Invincible Eleven 2-3 MC Breweries, 4-3 no total: o Invincible Eleven fica) e o 2º, um triangular entre o MC Breweries e os dois "
                "últimos (Heaven Eleven e Sandi FC ficam, o MC Breweries cai)."],
}
