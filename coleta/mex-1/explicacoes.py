"""Correções e explicações da coleta da 1ª divisão mexicana, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("mex77", 109): ("2.3", "2-3", "ponto no lugar do hífen no placar (U. de Curtidores 2-3 U. de G.); a tabela final fecha com 2-3"),
    ("mex02", 145): ("U.N.A.M:", "U.N.A.M ", "dois-pontos depois do nome do mandante (U.N.A.M. 5-0 Celaya)"),
    ("mex81", 1152): ("U.A.G   .", "U.A.G.   ", "ponto solto depois do nome do mandante (U.A.G. 0-0 Cruz Azul, grupo semifinal)"),
}
_TIGRES20 = ("o Tigres foi excluído depois de não comparecer aos três últimos jogos e todos os jogos dele foram anulados "
             "(mex20 l.76: «Tigres ejected ...; all its matches were annulled»): fora da soma; a tabela final da página tem 5 "
             "jogos por clube (RC5-158)")
_W_O_ANULADO20 = ("W.O. dado ao adversário do Tigres e depois anulado (\"awarded match ... 1-0; afterwards annulled\"; mex20 l.76: "
                  "todos os jogos do Tigres foram anulados): fora da soma, sem o placar dado (RC5-158)")
CORRIGE: dict[tuple[str, str], dict] = {
    # RC5-158: 1919/20, a "Round 1 (annulled)" (o España de Veracruz desistiu com o Real Club España) e os jogos do Tigres
    ("1919/20", "mex20:22"): {"esp": "anulado", "motivo": "1ª rodada anulada (mex20 l.17: «Round 1 (annulled)»; o España de "
                                                          "Veracruz desistiu): fora da soma (RC5-158)"},
    ("1919/20", "mex20:26"): {"esp": "anulado", "motivo": _TIGRES20},
    ("1919/20", "mex20:41"): {"esp": "anulado", "motivo": _TIGRES20},
    ("1919/20", "mex20:59"): {"esp": "anulado", "gm_of": None, "gv_of": None, "motivo": _W_O_ANULADO20},
    ("1919/20", "mex20:68"): {"esp": "anulado", "gm_of": None, "gv_of": None, "motivo": _W_O_ANULADO20},
    ("1919/20", "mex20:77"): {"esp": "anulado", "gm_of": None, "gv_of": None, "motivo": _W_O_ANULADO20},
    ("2006 Apertura", "mex07:336"): {"descartar": True, "motivo": "Necaxa x Morelia suspenso aos 40' (1-1) e completado depois "
                                                                  "(os 50' restantes): fica só a linha da continuação, com o placar final"},
    ("2017 Apertura", "mex2018:289"): {"descartar": True, "motivo": "Monterrey x Santos suspenso aos 12' (0-0, tempestade) e "
                                                                    "completado em 9/11 (os 79' restantes): fica só a linha da "
                                                                    "continuação, com o placar final (1-1)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1940/41", "mex41:283"): "tabela de campo, de antes da decisão de 5/2/1941 que deu ao Selección Jalisco, ao Atlante e ao "
                              "América os jogos contra o Asturias (jogador irregular); vale a tabela oficial logo abaixo",
}
# clube que a página põe no fim da tabela final, sem números ("-. Tigres ... (ejected)", "-. España Veracruz ... (withdrew)",
# mex20 l.136-138): os jogos dele foram anulados; fica no fim, sem números, com o motivo (RC5-158). temporada -> [(clube, nota)]
FIM_SEM_NUMEROS: dict[str, list[tuple[str, str]]] = {
    "1919/20": [("Tigres (1918)", "excluído (\"ejected\") depois de não comparecer aos três últimos jogos; todos os jogos dele "
                                  "foram anulados (RSSSF mex20)"),
                ("España de Veracruz", "desistiu (\"withdrew\") com o Real Club España depois da 1ª rodada, que foi anulada "
                                       "(RSSSF mex20)")],
}
EXPLICACOES: dict[str, list[str]] = {
    "1919/20": ["a 1ª rodada (Club México 1-3 España de Veracruz) e os jogos do Tigres, excluído (os três W.O. dados aos "
                "adversários também), foram anulados e ficam fora da soma: a classificação fecha com a tabela final da página "
                "(5 jogos por clube); Tigres e España de Veracruz no fim, sem números (RC5-158)"],
    # MEX1-010: a Wikipédia es (Liga Mexicana de Football Amateur Association 1902-03, com notas do The Mexican Herald; texto
    # em data/coleta/mex-1/wiki/) diverge em 3 jogos; a RSSSF dá o campo de cada um, coerente com o mandante dela
    "1902/03": ["divergência com a Wikipédia es (notas do The Mexican Herald): ela põe Reforma 5-0 México CC (a RSSSF: México "
                "CC 0-5 Reforma, no campo do México Cricket Club), Pachuca 0-1 Orizaba em 01/01/1903 (a RSSSF: Orizaba 1-0 "
                "Pachuca, no Campo Santa Gertrudis de Orizaba; a nota do jornal citada é a lista de jogos marcados) e British x "
                "Pachuca em 08/12/1902 (a RSSSF: 07/12). Fica a RSSSF."],
}


# Caiu em campo e ficou na 1ª divisão por compra ou mudança de franquia (reconferência de 15/12, RC5-112): temporada -> (clube,
# motivo). Fica "rebaixado" (a queda em campo é certa) com o motivo na observação da linha e da edição.
CAIU_E_FICOU: dict[str, tuple[str, str]] = {
    # mex88 l.2199-2205: "Relegated from first level: U.A.Tamaulipas" e "NB: U.A. Tamaulipas had been relegated, however bought
    # the franchise of Deportivo Neza and remains at first level"
    "1987/88": ("Correcaminos UAT", "caiu em campo, mas ficou na 1ª divisão em 1988/89 com a franquia do Deportivo Neza, que "
                                    "comprou; a franquia rebaixada foi para Ciudad Nezahualcóyotl como Potros Neza (RSSSF mex88)"),
    # mex2013 l.1059: "Querétaro 1.0196 Relegated" (tabela de porcentagem); mex2014 l.28: "-Jaguares Chiapas moved to Querétaro"
    "2013 Clausura": ("Querétaro", "caiu em campo (tabela de porcentagem), mas ficou na 1ª divisão no Apertura 2013 com a "
                                   "franquia do Jaguares de Chiapas, que se mudou para Querétaro (RSSSF mex2013 e mex2014)"),
}
