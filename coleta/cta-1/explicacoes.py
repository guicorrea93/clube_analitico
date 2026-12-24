"""Correções e explicações da coleta do campeonato da República Centro-Africana, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição (as do meio da temporada): (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
_GRUPO_2003 = "a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo"
CORRIGE: dict[tuple[str, str], dict] = {
    # 2002, 1ª rodada: "Anges de Fatima awd ASOPT  [Anges forfeited the match; ...]": o leitor lia "decidido fora de campo"
    # sem vencedor (derrota para os dois)
    ("2002", "cafr02:24"): {"esp": "wo_v", "motivo": "o Anges de Fatima perdeu por W.O. (\"Anges forfeited the match\"): "
                                                     "vitória do ASOPT"},
    # 2003, 11ª rodada: "AS Tempête Mocaf awd ASCOM [ASCOM forfeit]" e a nota de baixo: "the match was awarded against them
    # but it may be reprogrammed"; o jogo foi remarcado ("Moved match [Oct 12] AS Tempête Mocaf 3-0 ASCOM")
    ("2003", "cafr03:69"): {"esp": "anulado", "motivo": "o W.O. contra o ASCOM (o time sofreu um acidente de carro a 500 "
                                                        "metros do estádio) foi substituído pelo jogo remarcado de 12/10 "
                                                        "(\"Moved match\", 3-0)"},
    ("2003", "cafr03:31"): {"grupo": "B", "motivo": _GRUPO_2003},
    ("2003", "cafr03:32"): {"grupo": "A", "motivo": _GRUPO_2003},
    ("2003", "cafr03:33"): {"grupo": "B", "motivo": _GRUPO_2003},
    ("2003", "cafr03:34"): {"grupo": "A", "motivo": _GRUPO_2003},
    ("2003", "cafr03:35"): {"grupo": "A", "motivo": _GRUPO_2003},
    # 2013/14, 15ª rodada: "Comboni 0-1 Olympique [to replay]" e, logo abaixo, "[tba] Comboni - Olympique" (a repetição,
    # sem resultado)
    ("2013/14", "cafr2013:201"): {"esp": "anulado", "motivo": "jogo mandado repetir (\"to replay\"); a repetição não tem "
                                                              "resultado na página"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
_MEIO = "tabela do meio da temporada"
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2006", "cafr06:181"): f"{_MEIO} (\"based on known and inferred results\", de 7 a 10 jogos)",
    ("2013/14", "cafr2013:96"): f"{_MEIO} (depois da 4ª rodada)",
    ("2013/14", "cafr2013:138"): f"{_MEIO} (depois da 6ª rodada, \"w/o some goals\")",
    ("2015/16", "cafr2015:38"): ("a \"Reported Final Table\" do topo da página, partida pelo leitor na linha que não fecha "
                                 "(a classificação é a mesma tabela, lida inteira)"),
    ("2015/16", "cafr2015:41"): ("a \"Reported Final Table\" do topo da página, partida pelo leitor na linha que não fecha "
                                 "(a classificação é a mesma tabela, lida inteira)"),
    ("2015/16", "cafr2015:86"): f"{_MEIO} (2 de maio, \"based on known results\")",
    ("2015/16", "cafr2015:196"): ("a \"Reported Final Table\", partida pelo leitor na linha que não fecha (a classificação "
                                  "é a mesma tabela, lida inteira)"),
    ("2015/16", "cafr2015:199"): ("a \"Reported Final Table\", partida pelo leitor na linha que não fecha (a classificação "
                                  "é a mesma tabela, lida inteira)"),
    ("2016", "cafr2016:145"): f"{_MEIO} (depois da 11ª rodada)",
    ("2016/17", "cafr2017:68"): f"{_MEIO} (depois da 3ª rodada, \"based on known results\")",
    ("2019/20", "cafr2020:85"): f"{_MEIO} (7 de outubro, depois da 3ª rodada)",
    ("2019/20", "cafr2020:218"): "o topo da tabela de 16/03 (só os quatro primeiros)",
    ("2019/20", "cafr2020:221"): "o topo da tabela de 16/03 (só os quatro primeiros)",
    ("2020/21", "cafr2021:454"): ("tabela da RSSSF com os resultados que ela conhece (\"based on available reported "
                                  "results\"), não a da federação"),
    ("2020/21", "cafr2021:467"): ("tabela da RSSSF com os resultados que ela conhece (\"based on available reported "
                                  "results\"), não a da federação"),
}
_CONF = ("A tabela do meio da temporada da página ({t}) fecha com os jogos lidos até ela (conferência à parte, fora do "
         "pacote): a leitura dos jogos está certa.")
EXPLICACOES: dict[str, list[str]] = {
    "1993/94": ["A tabela da página depois da 13ª rodada (\"Halfway Table\") e a última (até a 21ª, com os jogos sem "
                "resultado fora) fecham com os jogos lidos. O título é do Tempête Mocaf pela lista da RSSSF (a página não "
                "diz como terminou)."],
    "2003": ["ogol (edição \"2004\", 3 jogos da fase final): casa o Tempête Mocaf 5-0 DFC8, com outra data (11/09 no ogol, "
             "11/11 na RSSSF; fica a da RSSSF); nos outros dois, o ogol põe o Réal Comboni no lugar do Olympique Réal "
             "(o Tempête 1-0 de 09/11, que a RSSSF só dá como vitória do Tempête, e o 0-0 com o DFC8 de 18/11): ficam a "
             "RSSSF e o Olympique Réal, que a página dá como classificado do grupo A."],
    "2006": ["A tabela do meio da temporada da página (\"Table (based on known and inferred results)\") fecha com os "
             "jogos lidos até ela em 8 das 12 linhas; as outras 4 (Sporting Club de Bangui, ASCOM, Asset de Gobongo e "
             "Stade Centrafricain) só diferem pelos dois jogos da 10ª rodada que a página põe antes dela, mas com data "
             "posterior (\"[Oct 11?]\"): a leitura dos jogos está certa (conferência à parte, fora do pacote)."],
    "2013/14": [_CONF.format(t="depois da 4ª e da 6ª rodadas")],
    "2016": [_CONF.format(t="depois da 11ª rodada")],
    "2016/17": [_CONF.format(t="depois da 3ª rodada")],
    "2019/20": [_CONF.format(t="7 de outubro")],
    "2020/21": ["As tabelas da RSSSF com os resultados que ela conhece (\"based on available reported results\") fecham "
                "com os jogos lidos no grupo A; no grupo B, só diferem o FC FDS e o JS Boeing, pelo jogo FC FDS 1-3 JS "
                "Boeing (03/02): a tabela conta 3-1 para o FC FDS. Sem terceira fonte; fica o placar da linha do jogo."],
    "2021/22": ["A \"Halfway Table\" da página também fecha com os jogos das 11 primeiras rodadas."],
    "2024/25": ["A \"Halfway Table\" da página também fecha com os jogos das 11 primeiras rodadas."],
}
