"""Correções e explicações da coleta do campeonato nacional de Cabo Verde, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) ou que vêm de outra fonte (a lista de campeões
  da RSSSF e a federação, fcf.cv/<ano>/) e entram à mão, com a fonte. "linha" põe o jogo na ordem dos da página (a ida
  antes da volta); "cidade", "pen_m" e "pen_v" quando a fonte os dá.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha"). "obs" vai para a observação do jogo.
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

# (pesquisa de pendências de fonte de 25/12/2026: a página da final de cada ano no site da federação, fcf.cv/<ano>/, no
# Wayback de 07/2026, só com o placar e a cidade; a data dela é a da publicação, não a do jogo)
_FCF = "fcf:{a} (https://fcf.cv/{a}/)"
EXTRAS: dict[str, list[dict]] = {
    # 1977 (sem página da RSSSF): a final pela lista de campeões da RSSSF ("2-0 0-2 [4-3 pen]", linha 51), com o mando
    # e a cidade da federação (ida no Mindelo, volta na Praia, 4-3 nos pênaltis para o Mindelense) e a Wikipédia pt
    "1977": [
        {"mandante": "CS Mindelense", "visitante": "Sporting da Praia", "gm": 2, "gv": 0, "fase": "Final",
         "cidade": "Mindelo", "fonte_id": "rsssf:kaapvchamp:51 " + _FCF.format(a=1977),
         "obs": "1ª mão da final, sem data: lista de campeões da RSSSF (\"2-0 0-2\") e federação (mando e cidade)"},
        {"mandante": "Sporting da Praia", "visitante": "CS Mindelense", "gm": 2, "gv": 0, "pen_m": 3, "pen_v": 4,
         "fase": "Final", "cidade": "Praia", "fonte_id": "rsssf:kaapvchamp:51 " + _FCF.format(a=1977),
         "obs": "2ª mão da final, sem data: lista de campeões da RSSSF (\"2-0 0-2 [4-3 pen]\") e federação (mando, cidade "
                "e os pênaltis, 4-3 para o Mindelense); a Wikipédia pt também"},
    ],
    # 1991: a ida da final (a página só traz a volta, 1-0, em 4/8): a lista de campeões da RSSSF ("0-0 1-0", linha 65) e
    # a federação (Sporting 0-0 Desportivo Ribeira Brava, na Praia)
    "1991": [
        {"mandante": "Sporting da Praia", "visitante": "Desportivo Ribeira Brava", "gm": 0, "gv": 0, "fase": "Final",
         "linha": 18, "cidade": "Praia", "fonte_id": "rsssf:kaapvchamp:65 " + _FCF.format(a=1991),
         "obs": "1ª mão da final, sem data: lista de campeões da RSSSF (\"0-0 1-0\") e federação (mando e cidade)"},
    ],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2017, semifinal: "[tba]" (a data do jogo cancelado) era lido como autores dos gols do jogo de cima (o anulado)
    ("kaapv2017", 203): ("[tba]", "[date unknown]", "a data \"[tba]\" do jogo cancelado era lida como autores do jogo "
                                                    "de cima"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1976, 2ª mão da final: a página só diz que o Botafogo perdeu ("lt"); a lista de campeões da RSSSF ("0-0 3-0", linha
    # 50) e a federação (fcf.cv/1976/: "Mindelense 3-0 Botafogo", em São Filipe) dão o 3-0 do CS Mindelense, fora de
    # casa; a Wikipédia en também ("0–0, 3–0"). (A página põe o jogo na "Cidade da Praia"; a federação, em São Filipe)
    ("1976", "kaapv76:37"): {"esp": "", "gm": 0, "gv": 3, "nota": "",
                             "obs": "placar da lista de campeões da RSSSF e da federação (a página só diz \"lt\")",
                             "motivo": "a página só diz que o Botafogo perdeu (\"lt\"); o placar (0-3) vem da lista de "
                                       "campeões da RSSSF (\"0-0 3-0\") e da federação (fcf.cv/1976/: \"Mindelense 3-0 "
                                       "Botafogo\", em São Filipe); a Wikipédia en também (\"0–0, 3–0\"). A página põe "
                                       "o jogo na Cidade da Praia e a federação em São Filipe: sem cidade no pacote"},
    # 2003, semifinal: "Cutelinho FC  awd FC Ultramarina  [abandoned at 0-2 in 90' due / to aggression towards referee;
    # awarded 0-3 and Cutelinho disqualified]": a 2ª linha da nota não era lida
    ("2003", "kaapv03:140"): {"oficial": (0, 3),
                              "nota": "abandoned at 0-2 in 90' due to aggression towards referee; awarded 0-3 and "
                                      "Cutelinho disqualified",
                              "motivo": "a nota continua na linha de baixo (\"awarded 0-3 and Cutelinho disqualified\"): "
                                        "0-3 dado ao Ultramarina, abandonado a 0-2 aos 90'"},
    # 2017, semifinal: "Ultramarina  n/p Mindelense  [Mindelense dns; Mindelense disqualified]" (13/8): o Mindelense não
    # apareceu e foi desclassificado; o ogol dá "WO" ao Ultramarina
    ("2017", "kaapv2017:196"): {"esp": "wo_m",
                                "motivo": "o Mindelense não apareceu (\"Mindelense dns; Mindelense disqualified\"): W.O. "
                                          "para o Ultramarina, como o ogol (\"WO\")"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1994", "kaapv94:50"): "tabela do grupo A depois da 2ª rodada (de 3): não é a final",
    ("1994", "kaapv94:55"): "tabela do grupo B depois da 2ª rodada (de 5): não é a final",
}
_OGOL = ("Placar diferente no ogol em {n} (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da "
         "página{t}.")
EXPLICACOES: dict[str, list[str]] = {
    "2025": ["Vice: Boavista da Praia (a lista da RSSSF e a final da página: Boavista 0-0 GD Palmeira, 3-4 nos pênaltis); "
             "a Wikipédia en dá o Sporting da Praia (\"3-4\"): fica a RSSSF.", _OGOL.format(n="1 jogo", t="")],
    "1983": ["Vice: FC Derby (a lista da RSSSF, a final da página, Académica Operária 2-0 Derby, e a federação); a "
             "Wikipédia en dá o CS Mindelense: fica a RSSSF.",
             "Quartas de final: o 1º jogo da Académica Operária com o SC Morabeza foi abandonado na prorrogação, a 0-0, "
             "por falta de luz (\"abd aet due poor light\"); o replay (0-0) foi decidido nos pênaltis."],
    "1995": ["A fase final foi um triangular (Boavista da Praia, Académica Operária e Académica do Mindelo) com só um "
             "resultado conhecido (Boavista 1-0 Académica Operária): a página só diz \"FC Boavista (Praia) won "
             "championship\". Sem vice (a lista de campeões da RSSSF não tem); a ordem dos dois outros é a calculada."],
    "2003": ["Divergência que fica (sem fonte do jogo que a resolva): Batuque FC 1-1 Cutelinho FC (18/5) na página, e as "
             "linhas da tabela dos dois fecham com 0-0 (7-3 e 7-4 de gols, um a menos para cada); a Wikipédia en tem o "
             "mesmo 1-1 e a mesma tabela, e a tabela depois da 3ª rodada (a kaapv03 no Wayback de 05/06/2003, pesquisa de "
             "25/12) também fecha com 0-0. Fica o placar da página: as três são tabelas, nenhuma é o resultado do jogo.",
             "Semifinal Cutelinho FC x FC Ultramarina: abandonada a 0-2 aos 90' por agressão ao árbitro, 0-3 dado ao "
             "Ultramarina e o Cutelinho desclassificado; a volta não foi jogada (\"n/p\")."],
    "2008": ["Duas notas de placar da própria RSSSF: Desportivo Ribeira Brava 1-0 CD Corôa \"also reported 2-0\" e "
             "Fiorentina 1-2 Solpontense \"also reported 1-4\"; ficam os placares da página, que fecham com a tabela."],
    "2009": ["Nota de placar da própria RSSSF: Académica Operária 0-1 Vulcânico do Fogo \"also reported 0-4\"; fica o "
             "placar da página, que fecha com a tabela."],
    "2010": ["Scorpion Vermelho 2-0 Barreirense: a página diz \"also reported 4-0\" e o ogol dá 4-0; fica o 2-0, que fecha "
             "com a tabela da RSSSF (7-8 de gols do Scorpion Vermelho) e com a da Wikipédia en.",
             "SC Morabeza x Boavista da Praia: RSSSF 0-0, ogol 1-1; fica o da RSSSF, que fecha com a tabela (a da Wikipédia "
             "en também).",
             "O ogol põe a Académica da Boa Vista (\"Académica Boa Vista\") nos 7 jogos do Académico do Aeroporto (o campeão "
             "do Sal; mesmas datas e mesmos placares, os 5 do grupo B e as duas semifinais com o Boavista): ficam sem par "
             "no ogol; fica a RSSSF, cujas tabelas e participantes dão o Académico do Aeroporto (\"Académico do Aeroporto "
             "(Espargos) (champions Sal)\"); a pesquisa de 25/12 confirmou que é ele.",
             "Artilheiro: Fufuco (Boavista da Praia), 12 gols, pela lista de artilheiros da RSSSF (kaapvtops) e pelo "
             "Record de 10/07/2010 (https://www.record.pt/internacional/detalhe/boavista-da-praia-campeao-em-cabo-verde-"
             "451223); a Wikipédia en não tem o ano."],
    "2014": [_OGOL.format(n="2 jogos", t=" e com as da Wikipédia en")],
    "2015": ["O ogol dá Académico do Aeroporto 2-1 Sporting da Brava em 06/03 (dia e mês trocados); a RSSSF, 03/06: o jogo "
             "fica sem par no ogol.",
             "Artilheiro: Matxona (Boavista da Praia; \"Matchona\" na RSSSF), 6 gols, pela Wikipédia en e pela lista de "
             "artilheiros da RSSSF (kaapvtops); a página da temporada não tem o artilheiro da fase nacional."],
    "2012": ["Artilheiro: Gerson (SC Atlético), 13 gols, pela Wikipédia en e pela lista de artilheiros da RSSSF "
             "(kaapvtops); a página da temporada só tem os artilheiros das ilhas."],
    "2018": ["Artilheiro: Cholote (Académica do Porto Novo; \"Xolote\" na pesquisa), 7 gols, pela página da "
             "temporada (kaapv2018) e pela lista de artilheiros da RSSSF (kaapvtops; outro autor); a Wikipédia en não tem "
             "o ano.",
             "Sporting da Praia x Vulcânico do Fogo, 4ª rodada do grupo C (28/4): a RSSSF põe o Sporting da Praia em casa "
             "(1-0); o Soccerway e o ogol, o Vulcânico do Fogo. Fica o mando da RSSSF (sem terceira fonte)."],
    "2001": ["Artilheiro: nenhum. A Wikipédia en dá Di (Sporting da Praia), 9 gols, mas o Sporting da Praia não jogou a "
             "fase nacional de 2001 e a lista de artilheiros da RSSSF (kaapvtops) diz \"not known\": é erro da Wikipédia "
             "(os mesmos 9 gols do Di em 2002)."],
    "1976": ["Final: a federação (fcf.cv/1976/) dá a 2ª mão, Mindelense 3-0 Botafogo, em São Filipe; a página da RSSSF, na "
             "Cidade da Praia. O placar (0-3, Botafogo em casa) é o da lista de campeões da RSSSF e o da federação."],
    "1977": ["Final pela lista de campeões da RSSSF (\"2-0 0-2 [4-3 pen]\") e pela federação (fcf.cv/1977/: o mando, a "
             "cidade e os pênaltis), sem data; a Wikipédia pt também. Classificação: o campeão e o vice da final."],
    "1981": ["A federação (fcf.cv/1981/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só "
             "tem o placar e a cidade da final, sem data)."],
    "1990": ["A federação (fcf.cv/1990/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só "
             "tem o placar e a cidade da final, sem data)."],
    "1991": ["Final: a ida (Sporting da Praia 0-0 Desportivo Ribeira Brava, na Praia, sem data) pela lista de campeões da "
             "RSSSF (\"0-0 1-0\") e pela federação (fcf.cv/1991/); a volta (1-0, 4/8) é a da página. Onde a federação "
             "diverge da página na final, fica a RSSSF."],
    "1993": ["A federação (fcf.cv/1993/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só "
             "tem o placar e a cidade da final, sem data)."],
    "1994": ["A federação (fcf.cv/1994/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só "
             "tem o placar e a cidade da final, sem data).",
             "Classificação calculada (sem fonte: as tabelas da página são as da 2ª rodada)."],
    "1998": ["A fase final é um quadrangular na RSSSF (a tabela da página, com 4 clubes); há fonte que a dá como "
             "triangular (pesquisa de 25/12). Fica a RSSSF."],
    "2016": [_OGOL.format(n="1 jogo", t=" e com as da Wikipédia en")],
    "2022": [_OGOL.format(n="1 jogo", t="")],
    "2024": [_OGOL.format(n="4 jogos", t="")],
    "2017": ["Semifinal FC Ultramarina x CS Mindelense: a ida (27/6) não foi jogada (o estádio estava fechado; o 0-3 dado "
             "ao Mindelense foi revogado no recurso); a volta (2/7, 0-2) foi anulada; no novo jogo (13/8) o Mindelense não "
             "apareceu e foi desclassificado (W.O. para o Ultramarina); a última volta foi cancelada."],
}
