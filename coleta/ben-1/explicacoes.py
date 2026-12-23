"""Correções e explicações da coleta do campeonato nacional do Benin, edição a edição (entram no relatório).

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
    # 2003, Poule A (a tabela do topo e a de depois das rodadas): a ordem é a dos pontos (Tonnerre 16, ASACO 12,
    # Panthères 11, Cavaliers 6), mas os números das posições vêm trocados ("9.Tonnerre", "7.ASACO", "6.Panthères",
    # "8.Cavaliers"); a posição segue a ordem da página
    **{("benin03", n): (" 9.Tonnerre", " 6.Tonnerre", "posição trocada na página (a ordem e os pontos dizem 6º)")
       for n in (29, 374)},
    **{("benin03", n): (" 6.Panthères", " 8.Panthères", "posição trocada na página (a ordem e os pontos dizem 8º)")
       for n in (31, 376)},
    **{("benin03", n): (" 8.Cavaliers", " 9.Cavaliers", "posição trocada na página (a ordem e os pontos dizem 9º)")
       for n in (33, 378)},
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2014/15, rodada 2: "JSA  1-1 ASPAC  [result for JSA stood but awarded 0-1 loss against ASPAC as they fielded
    # ineligible players]" e "Mogas 90  2-2 Ayéma  [result for Mogas stood but awarded 0-2 loss against Ayéma ...]": o
    # empate vale para o mandante e a derrota dada para o visitante ("2 more losses than wins and overall goal difference
    # of -3 due to two awarded matches in round 2")
    ("2014/15", "benin2015:61"): {"lados": {"m": (1, 1), "v": (0, 1)},
                                  "obs": "o 1-1 valeu para o JS Agonlin (empate); o ASPAC perdeu por 0-1 (escalou jogador "
                                         "irregular)",
                                  "motivo": "\"result for JSA stood but awarded 0-1 loss against ASPAC\": empate para o JSA "
                                            "e derrota por 0-1 para o ASPAC, como a tabela conta"},
    ("2014/15", "benin2015:65"): {"lados": {"m": (2, 2), "v": (0, 2)},
                                  "obs": "o 2-2 valeu para o Mogas 90 (empate); o Ayéma perdeu por 0-2 (escalou jogador "
                                         "irregular)",
                                  "motivo": "\"result for Mogas stood but awarded 0-2 loss against Ayéma\": empate para o "
                                            "Mogas 90 e derrota por 0-2 para o Ayéma, como a tabela conta"},
    # 2013/14, rodada 20: "Avrankou  abd ASPAC  [abandoned at 0-0; result initially / Energie FC  1-1 Dragons FC
    # allowed to stand but later annulled]": o fim da nota do jogo de cima, na coluna da direita, fazia do Energie x
    # Dragons um jogo anulado; ele valeu (a tabela conta 24 jogos dos dois)
    ("2013/14", "benin2014:279"): {"esp": "", "motivo": "a nota \"later annulled\" é do Avrankou x ASPAC, da linha de cima "
                                                        "(a página põe o fim dela na coluna da direita): o 1-1 valeu, como "
                                                        "a tabela conta"},
    # 2007: "Panthères  awd Tonnerre  [abd at 1-1; match awarded 0-0 / to Tonnerre]" e "Espoir  awd Buffles  [abandoned
    # at 1-0 in 16', Buffles walked off; / to be awarded 0-0 to Espoir]" (a nota continua na linha de baixo): vitória
    # dada sem gols (o leitor lia empate dado); a tabela da RSSSF conta a vitória
    ("2007", "benin07:306"): {"esp": "wo_v", "gm": None, "gv": None, "motivo": "abandonado com 1-1 e dado ao Tonnerre (\"match awarded 0-0 to "
                                                       "Tonnerre\"): vitória sem gols, como a tabela conta"},
    ("2007", "benin07:471"): {"esp": "wo_m", "gm": None, "gv": None, "motivo": "abandonado com 1-0 aos 16', o Buffles saiu de campo (\"to be awarded "
                                                       "0-0 to Espoir\"): vitória sem gols do Espoir, como a tabela conta"},
    # 2003, Poule A, rodada 2: "Panthères  0-1 ASACO  [originally awarded 3-0, ASACO forfeited, but later rescheduled]":
    # o 3-0 dado não valeu, o jogo foi remarcado (24/10) e o 0-1 é o que a tabela conta
    ("2003", "benin03:79"): {"oficial": None, "motivo": "a vitória dada ao Panthères (3-0, \"ASACO forfeited\") não valeu: "
                                                         "o jogo foi remarcado (\"but later rescheduled\") e a tabela conta "
                                                         "o 0-1"},
    # 2003, Poule A, rodada 18: "JS Pobè  awd Cavaliers  [awarded 0-3 loss to both teams; referees dns]": a tabela conta
    # a derrota por 0-3 para os dois
    ("2003", "benin03:356"): {"gc_ambos": 3, "motivo": "derrota por 0-3 dada aos dois (\"awarded 0-3 loss to both teams; "
                                                      "referees dns\"): a tabela conta 3 gols contra de cada um"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
# clube excluído com todos os resultados anulados e fora da tabela oficial: os jogos dele ficam de fora do pacote (decisão
# do Guilherme, 23/12, opção A, para a Police em 2018/19; pela mesma regra, o JS Ouidah em 2024/25 e o Vautours em 2005/06)
DESCARTA_CLUBE: dict[str, dict[str, str]] = {
    "2005/06": {"Vautours d'Ilacondji": "desistiu na 1ª fase (\"Withdrew\") e os jogos dele foram anulados (\"[annulled]\"); "
                                        "a tabela da Poule A não o conta"},
    "2018/19": {"AS Police Républicaine": "desclassificada depois de dois W.O. (\"disqualified; all results annulled\", 14 jogos); a "
                             "tabela oficial não a conta"},
    "2024/25": {"JS Ouidah": "rebaixado para a 3ª divisão depois do 1º turno por escalar jogadores irregulares (\"all their "
                             "results were annulled\", 17 jogos); a tabela oficial não o conta"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2001/02", "benin02:455"): "tabela não oficial da RSSSF (\"(Unofficial) Table including head-to-head preliminary "
                                "round\"), que soma os jogos da 1ª fase entre os 8 da fase final: não vale (decisão do "
                                "Guilherme, 23/12)",
    ("2016", "benin2016:303"): "tabela da fase final, que não começou (\"season abandoned before start final stage\"): os "
                               "8 classificados com 0 jogos",
    ("2021", "benin2021:1180"): "tabela do grupo A/B da \"Super Ligue Suite\" depois da 9ª rodada (de 12): não é a final",
    ("2021", "benin2021:1194"): "tabela do grupo C/D da \"Super Ligue Suite\" depois da 9ª rodada (de 12): não é a final",
}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "1996": ["A classificação é só a ordem do \"Championship Playoff\" (Mogas 90, Dragons de l'Ouémé, Buffles du Borgou, "
             "Energie Sport, Postel Sport e o Toffa, desclassificado); os outros 10 clubes da 1ª fase (Olympic de "
             "Porto-Novo, Requins, ASACO, Vautour, Lions d'Atakora, Entente Forces Armées, Etoile de Porto-Novo, UNB, "
             "Panthères e Cheminots) ficam de fora: a página não dá a ordem deles."],
    "1997": ["Os outros participantes (Requins, Energie Sport, Postel Sport, Lions d'Atakora, Etoile Porto-Novo e Buffles) "
             "e os rebaixados (Olympic de Porto-Novo e Entente Forces Armées) ficam de fora: a página não dá a ordem deles."],
    "2001/02": ["Divergências que ficam (sem terceira fonte; a tabela da Wikipédia fr do grupo B é de outra fonte, com "
                "outros números para quase todos os clubes): o Soleil FC tem 1 gol pró e 2 contra a mais nos jogos que na "
                "tabela, e o Vautours d'Ilacondji 1 gol pró e 2 contra a menos; não há jogo entre os dois cuja troca de "
                "placar feche as duas linhas.",
                "A fase final (\"Super-Ligue\") é a tabela oficial: os 8 só jogam contra os do outro grupo, e a tabela "
                "somada da RSSSF (com os confrontos da 1ª fase) não é oficial (decisão do Guilherme, 23/12)."],
    "2003": ["A fase final (\"Super-Division\") é a tabela oficial: os 8 só jogam contra os do outro grupo (decisão do "
             "Guilherme, 23/12)."],
    "2005/06": ["A fase final (\"Super-League\") é a tabela oficial (10 clubes, os 4 ou 5 primeiros de cada grupo); o "
                "\"Barrage\" (os de baixo dos dois grupos, menos o Vautours, que desistiu) é o grupo do rebaixamento. As "
                "tabelas da página vêm \"w/o some goals\" e com jogos não disputados (\"---\") nas duas fases."],
    "2012/13": ["A lista da Wikipédia pt dá o \"JS Cotonou\" campeão; a RSSSF e as Wikipédias en e fr dão o JA Plateau "
                "(Pobè), hoje JA Kétou: é erro da pt (a lista dela não entra na conferência)."],
    "2014/15": [_INV.format(n="1 jogo", q=" (Dragons de l'Ouémé x AS Sobemap, 15/3/2015)"),
                "O ogol traz o calendário inteiro (182 jogos), com \"ADI\" (adiado) nos que não foram jogados depois "
                "da interrupção: só os 68 jogados casam com a RSSSF."],
    "2021": [_INV.format(n="1 jogo", q=" (AS Police Républicaine x ASPAC, 31/1/2021)"),
             "Divergência que fica (sem terceira fonte): o Réal Sport tem 1 gol pró e 1 contra a mais na tabela do grupo "
             "A/B da \"Super Ligue Suite\" que nos jogos; o jogo dele da 10ª rodada (\"Réal Sport drw Dadjè\") não tem "
             "placar na página (\"[*] missing goals round 10\")."],
    "2023/24": ["O ogol troca o adversário do Requins de l'Atlantique em 25/11/2023 (\"Requins 2-1 AS Cotonou\"; a RSSSF: "
                "Requins 2-1 Aïnonvi FC): fica a RSSSF.",
                "O ogol dá 0-0 em 37 jogos (de fevereiro a junho de 2024) que a RSSSF tem com outro placar, e outro placar "
                "em mais 9: o 0-0 é o que o ogol põe nos jogos sem resultado. Fica a RSSSF, cuja soma dos jogos fecha com "
                "todas as tabelas da temporada."],
    "2024/25": ["Divergência que fica (sem terceira fonte): o Coton Sport de Ouidah tem 2 gols pró e 2 contra a mais na tabela "
                "da Zona B que nos jogos (talvez o 1-1 anulado contra o JS Ouidah, \"[1-1]\", contado pela página, e "
                "mais um gol de cada lado em outro jogo).",
                "O ogol usa o código do antigo US Kraké (o AS Sobemap) para o USS Kraké novo, e chama o AS Sobemap de "
                "\"USSK\" (2024/25 e 2025/26).",
                "O ogol dá 0-0 em 35 jogos que a RSSSF tem com outro placar, e outro placar em mais 19 (quase sempre com "
                "menos gols): fica a RSSSF, cuja soma dos jogos fecha com as duas tabelas (menos a linha do Coton Sport). "
                "Os jogos do JS Ouidah, anulados, o ogol marca \"ANU\"."],
}
