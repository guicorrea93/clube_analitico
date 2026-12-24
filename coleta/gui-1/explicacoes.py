"""Correções e explicações da coleta da 1ª divisão da Guiné, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("guinea06", 406): ("abd Athlético", "awd Athlético",
                        "AS Kaloum Star x Atlético Coléah, abandonado aos 85' (0-0), foi dado 3-0 ao Kaloum (\"3-0 awarded\"): "
                        "vale o placar dado, que a tabela da fase final conta"),
    ("guinea06", 147): ("w-l  Soumba  [bt]", "l-w  Soumba  [lt]",
                        "CI Kamsar x Soumba FC (rodada 7): a página dá \"bt\" (vitória do Kamsar), mas a tabela da 1ª fase dos "
                        "dois clubes conta vitória do Soumba (Kamsar 5 vitórias e 7 derrotas, Soumba 3 e 7); só o vencedor é "
                        "conhecido, os gols não mudam"),
    ("guinea08", 41): ("Kaloum dns;", "Kaloum dns; annulled; Kaloum excluded]",
                       "a nota do COK x AS Kaloum Star continua na linha de baixo (\"annulled; Kaloum excluded\"): vai para "
                       "a linha do jogo dela"),
    ("guinea08", 42): ("annulled; Kaloum excluded]", "",
                       "(continuação da nota da linha de cima; sem isso o Horoya AC x Atlético Coléah saía anulado)"),
    ("guinea09", 122): ("abd AS Baraka", "0-1 AS Baraka",
                        "Espoir de Labé x AS Baraka Djoma, abandonado aos 88' com 0-1: \"result stood\" (o placar valeu, e a "
                        "tabela da página conta o jogo)"),
    ("guinea2011", 158): ("1-2 Ashanti GB", "0-1 Ashanti GB",
                          "ASFAG x Ashanti GB: a página dá 1-2 \"[or 0-1?]\"; o 0-1 fecha com a tabela final dos dois "
                          "clubes (18-16 e 19-17)"),
    # rodada 9 da fase final de 2004/05: "1t" é "lt" (vitória do visitante) digitado errado; as "Top table" de antes e de
    # depois da rodada (o Fello Star vai de 12 para 15 pontos, o AS Kaloum fica em 11) confirmam (GUI1-004)
    ("guinea05", 315): ("Horoya AC       1t  Fello Star", "Horoya AC  l-w  Fello Star  [lt]",
                        "Horoya AC x Fello Star (rodada 9 da fase final): \"1t\" é \"lt\" (vitória do visitante); o Fello "
                        "Star vai de 12 para 15 pontos nas \"Top table\" de antes e de depois da rodada"),
    ("guinea05", 316): ("AS Kaloum       1t  Hafia FC", "AS Kaloum  l-w  Hafia FC  [lt]",
                        "AS Kaloum Star x Hafia FC (rodada 9 da fase final): \"1t\" é \"lt\" (vitória do visitante); o AS "
                        "Kaloum fica com 11 pontos nas \"Top table\" de antes e de depois da rodada"),
    # rodada 22 de 2022/23: "Apr" é "May" (entre a rodada 21, de 05 a 20/05, e a 23, de 31/05); o Soccerway dá os 7 jogos
    # em 26, 27 e 28/05/2023, com os mesmos placares (GUI1-009)
    ("guinea2023", 332): ("[Apr 26]", "[May 26]", "rodada 22: \"Apr\" é \"May\" (entre a rodada 21, até 20/05, e a 23, de "
                                                  "31/05; o Soccerway dá 26/05/2023)"),
    ("guinea2023", 334): ("[Apr 27]", "[May 27]", "rodada 22: \"Apr\" é \"May\" (o Soccerway dá 27/05/2023)"),
    ("guinea2023", 338): ("[Apr 28]", "[May 28]", "rodada 22: \"Apr\" é \"May\" (o Soccerway dá 28/05/2023)"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # (GUI1-008) "Hafia FC 3-2 Fello Star [possibly later awarded 2-0]": a decisão não é certa; a tabela da RSSSF e a da
    # Wikipédia en contam o 3-2 (Hafia 44-23, Fello Star 27-32), e com ele as duas linhas fecham
    ("2017/18", "guinea2018:134"): {"oficial": None, "nota": "possibly later awarded 2-0 (a página não confirma; a tabela "
                                                             "conta o 3-2 do campo)",
                                    "motivo": "Hafia FC 3-2 Fello Star: o \"possibly later awarded 2-0\" não é certo; a "
                                              "tabela da RSSSF e a da Wikipédia en contam o 3-2 do campo (GUI1-008)"},
    # (GUI1-013) "[dates?]" na rodada 20 de 2018/19: o Soccerway dá 02/05/2019 para os dois jogos (a rodada começa em 28/04)
    ("2018/19", "guinea2019:304"): {"data": "2019-05-02", "nota": "data do Soccerway (a página: \"[dates?]\")",
                                    "motivo": "Eléphant Coléah x AS Kaloum Star (rodada 20, \"[dates?]\"): data do "
                                              "Soccerway, 02/05/2019 (GUI1-013)"},
    ("2018/19", "guinea2019:305"): {"data": "2019-05-02", "nota": "data do Soccerway (a página: \"[dates?]\")",
                                    "motivo": "ASFAG x Satellite FC (rodada 20, \"[dates?]\"): data do Soccerway, "
                                              "02/05/2019 (GUI1-013)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2008": ("AS Kaloum Star", "excluído na 1ª rodada (\"annulled; Kaloum excluded\"; a tabela da rodada 2: \"excluded\"; "
                               "a copa também: \"AS Kaloum Star excluded\") e rebaixado; os 4 jogos dele que a página traz "
                               "depois, marcados \"(?!)\" (dois com o Fello Star em dois dias), ficam anulados com os outros"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1998": ["só 3 jogos e as tabelas dos grupos com os pontos (sem a ordem final): a classificação é só o campeão da "
             "lista (AS Kaloum Star)"],
    "1999/00": ["jogos dos dois grupos incompletos e tabelas sem números (só a ordem): a classificação é só o campeão da "
                "lista (Horoya AC)"],
    "2001": ["só os jogos do Satellite FC e a final (Horoya AC 3-1 Satellite FC): a classificação é só o campeão da "
             "lista e o vice, o perdedor da final (GUI1-003; a página de 2004/05: \"runners-up in 2001\")"],
    "2002": ["só os jogos do Satellite FC, as duas primeiras rodadas e a final (abandonada; no jogo de novo, Satellite FC "
             "3-2 AS Kaloum Star): a classificação é só o campeão da lista e o vice, o perdedor da final (GUI1-003)"],
    "2003": ["só os jogos do Satellite FC e as tabelas da rodada 7 (só os pontos): a classificação é só o campeão da "
             "lista; a página: \"ASFAG entered African Champions league 2004 so presumably won championship\""],
    "2004/05": ["a classificação (D-74 A) é a tabela final da fase final em 1º a 6º (só os pontos; a 2ª volta foi "
                "boicotada pelos clubes) e, depois, os 12 eliminados da 1ª fase pela tabela da rodada 16 (guinea05, linhas "
                "181 a 205): primeiro os que têm pontos na página, pelos pontos (D-02 A), depois os sem pontos, pela "
                "posição no grupo (o grupo A antes do B no empate); rebaixados pela lista da página (\"Relegated: ...\", "
                "linhas 241 a 244): ASM Sangarédi, Gangan FC, CI Kamsar e Etoile de Guinée (GUI1-001)"],
    "2007": ["a página só traz o 1º e o 2º da tabela final (AS Kaloum Star 62, Fello Star 57) e os rebaixados, 15º e 16º "
             "(Soumba FC e Sifo FC): ficam nessas posições (GUI1-002) e os outros 12 clubes vão para a lista dos que "
             "jogaram fora da classificação final (D-38)"],
    "2008": ["a página só traz os três primeiros da tabela final (Fello Star 49, Horoya AC 45, CI Kamsar 45); os outros "
             "9 clubes vão para a lista dos que jogaram fora da classificação final (D-38); rebaixados pela página "
             "(\"Relegated: Club Olympique de Kankande and AS du Kaloum Star\"), no fim, com a marca e a nota \"posição "
             "desconhecida\": CO Kakandé em 13º (o último na tabela de 3 de junho; a de 17 de junho põe o ASM Sangarédi "
             "em 13º, sem o resto) e AS Kaloum Star em 14º (excluído na 1ª rodada; os jogos dele foram anulados) "
             "(GUI1-001)"],
    "2015/16": ["rebaixado o Flamme Olympique, 12º, que perdeu a repescagem para o Ashanti GB, 11º (2-0 em 03/08/2016; a "
                "página: \"NB: Flamme Olympique relegated\"); o jogo fica fora da tabela final, na fase \"Desempate do "
                "rebaixamento\" (GUI1-001)"],
    "2006": ["os eliminados da 1ª fase (7º a 20º) pelos pontos da campanha toda, depois o saldo e os gols pró (D-02 A; "
             "GUI1-010)"],
    "2008/09": ["a classificação é a \"Reported Final Table\" (só os pontos e o saldo); a tabela com os números é a "
                "\"based on known results\", que a conferência usa: o Espoir de Labé fica com 1 gol sofrido a menos "
                "(\"also reported\" nos placares do clube; sem terceira fonte)"],
    "2009/10": ["AS Baté Nafadji: 1 gol sofrido a mais nos jogos que na tabela (a página avisa: \"missing goals of a number "
                "of matches\"); sem terceira fonte"],
    "2017/18": ["Hafia FC 3-2 Fello Star (03/12/2017) fica com o placar do campo: o \"possibly later awarded 2-0\" da "
                "página não é certo, e a tabela da RSSSF e a da Wikipédia en contam o 3-2 (Hafia 44-23, Fello Star "
                "27-32); o Soccerway confirma o returno (Fello Star 0-2 Hafia FC, 14/04/2018). Com isso as duas linhas "
                "fecham (GUI1-008)"],
}
for _t in ("2012/13", "2013/14", "2014/15"):
    EXPLICACOES.setdefault(_t, []).append("mando repetido em algum confronto (é o da página; a tabela fecha)")
