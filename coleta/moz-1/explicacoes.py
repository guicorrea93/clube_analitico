"""Correções e explicações da coleta do campeonato nacional de Moçambique, edição a edição (entram no relatório).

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
    # 1984: os três últimos da tabela com "relegated", mas a nota de baixo: "no relegations and no promotions. Next season
    # championship played in 4 zones and after a final stage"
    **{("moz84", n): ("relegated", "", "a nota da página diz \"no relegations and no promotions\" (a temporada seguinte "
                                       "foi por zonas)") for n in (95, 96, 97)},
    # 1976, semifinal: "Académica de Maputo  1-0  0-2* Desportivo de Maputo  [* aet]": o asterisco da volta (prorrogação)
    # quebra a linha de ida e volta, e os dois jogos sumiam; sai (a prorrogação da volta fica na explicação)
    ("moz76", 50): ("0-2* Desportivo de Maputo          [* aet]", "0-2  Desportivo de Maputo",
                    "o asterisco da prorrogação da volta (\"0-2*\", \"[* aet]\") impedia a leitura da linha"),
    # 1981, Zona Norte: "Palmeiras" é o de Quelimane (a tabela da zona: "2.Palmeiras de Quelimane"); na Zona Centro e na
    # fase final, o da Beira
    **{("moz81", n): ("Palmeiras", "Palmeiras Quelimane", "na Zona Norte o \"Palmeiras\" é o de Quelimane (a tabela "
                                                         "da zona; o da Beira joga a Zona Centro)")
       for n in (62, 67, 74, 79, 82)},
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1991, fase final: "Clube Gaza  1-1 Costa do Sol  [referee´s error; to replay]", repetido em 3/11 (2-1 para o Costa
    # do Sol): o primeiro não vale (a tabela conta 6 jogos de cada clube)
    ("1991", "moz91:31"): {"esp": "anulado", "motivo": "jogo mandado repetir por erro do árbitro (\"to replay\"); a "
                                                       "repetição de 3/11 é a que vale (a tabela conta 6 jogos)"},
    # 1992: "Clube Gaza  0-1 Desp. Maputo  [0-1; abd due to rain]", repetido em 5/7 (a linha de baixo)
    ("1992", "moz92:61"): {"esp": "abd", "motivo": "abandonado pela chuva (\"abd due to rain\") e repetido em 5/7 (a "
                                                   "tabela conta 14 jogos de cada clube)"},
    # 1992, 5ª rodada ("[inferred]"): "Ferr. Maputo  1-0 Maxaquene"; a versão de 2003 da página (web.archive.org/web/
    # 20030626053836/http://www.rsssf.com:80/tablesm/moz92.html) dá "Ferr. Maputo lt Maxaquene" (o Maxaquene venceu); com
    # 0-1 as linhas dos dois clubes fecham com a tabela (pesquisa de 25/12: placar mínimo; o vencedor é certo, o placar não)
    ("1992", "moz92:58"): {"gm": 0, "gv": 1, "motivo": "a versão de 2003 da página da RSSSF dá a vitória do Maxaquene "
                                                      "(\"Ferr. Maputo lt Maxaquene\"; a de hoje, \"1-0\" numa rodada "
                                                      "\"[inferred]\"); 0-1, o placar mínimo, faz as linhas dos dois clubes "
                                                      "fecharem com a tabela (o placar exato não é conhecido)"},
    # 2013: "Desportivo Nacala  1-0 Ferroviário Maputo  [at Nampula; to be annulled and replayed]": não foi repetido (a
    # tabela conta o 1-0 nas duas linhas; o ogol tem o 1-0 em 21/04 e o 1-1 do returno)
    ("2013", "moz2013:96"): {"esp": "", "motivo": "a nota diz \"to be annulled and replayed\", mas o jogo valeu: a tabela "
                                                  "conta o 1-0 nas linhas dos dois clubes, e o ogol tem o mesmo 1-0"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1990", "moz90:82"): "tabela depois da 5ª rodada (de 22): não é a final",
    ("1995", "moz95:251"): "tabela da Zona Sul depois da 2ª rodada: não é a final",
    ("1996", "moz96:34"): "tabela da fase final depois da 2ª rodada (de 5): não é a final",
}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "1976": ["Semifinal Académica de Maputo x Desportivo de Maputo: a volta (0-2) foi na prorrogação (\"[* aet]\"); a "
             "marca saiu da linha para que ela fosse lida (ver CONSERTA_TEXTO)."],
    "1992": ["Ferroviário de Maputo x Maxaquene da 5ª rodada (\"[inferred]\" na página): a página de hoje dá 1-0, a versão "
             "de 2003 dá a vitória do Maxaquene (\"lt\"); entra 0-1, o placar mínimo, que faz as linhas dos dois clubes "
             "fecharem com a tabela (ver CORRIGE; pesquisa de 25/12). Divergência que fica (sem terceira fonte): faltam 2 "
             "gols contra do Conseng e sobram 2 do Desportivo de Maputo.",
             "Rebaixados: a versão de 2003 da página marcava o Chingale de Tete e o Conseng como \"Relegated\"; a de hoje "
             "tirou a marca. Sem outra fonte, ficam sem rebaixamento."],
    "2004": ["A lista da Wikipédia pt dá o Ferroviário de Maputo campeão (vice: Desportivo de Maputo); a RSSSF e a "
             "Wikipédia en dão o Ferroviário de Nampula: fica a RSSSF. A Wikipédia pt erra: o ogol (os 132 jogos) também "
             "dá o Ferroviário de Nampula em 1º (44 pontos), o Desportivo de Maputo em 2º (42) e o Ferroviário de Maputo em "
             "3º (35), e o Ferroviário de Nampula jogou a Liga dos Campeões da CAF de 2005 como campeão (pesquisa de "
             "25/12). É o único título do Ferroviário de Nampula (não o primeiro de um clube de fora de Maputo: o "
             "Textáfrica, de Chimoio, ganhou em 1976 e o Têxtil do Púnguè, da Beira, em 1981)."],
    "2009": ["Artilheiro: Jerry Sitoe (Ferroviário de Maputo), 16 gols, pela lista de artilheiros da RSSSF (moztops.html) "
             "e pela Wikipédia en (a página da temporada da RSSSF não dá artilheiro)."],
    "2010": [_INV.format(n="4 jogos", q=" (os dois turnos do Ferroviário de Pemba com o Ferroviário da Beira e com o "
                                        "Desportivo de Maputo)"),
             "Artilheiro fora do pacote: a lista da RSSSF (moztops.html) e a Wikipédia en dão Jerry Sitoe (Ferroviário de "
             "Maputo) com 16 gols, os mesmos números de 2009, e a pesquisa de 25/12 não achou outra fonte (confiança "
             "baixa)."],
    "2012": [_INV.format(n="14 jogos", q=" (os dois turnos de seis confrontos do Ferroviário de Pemba e de Liga "
                                         "Desportiva x Incomáti)")],
    "2013": [_INV.format(n="2 jogos", q=" (Liga Desportiva de Maputo x Matchedje de Maputo, nos dois turnos)"),
             "Artilheiro: Sonito (Liga Desportiva de Maputo, \"ex Liga Muçulmana\" na lista), 18 gols, pela lista de "
             "artilheiros da RSSSF (moztops.html) e pelo Jornal Domingo (\"revalidou o título de melhor marcador do "
             "Moçambola, desta vez abanando as redes adversárias por 18 vezes em 25 encontros\", \"o dianteiro da Liga "
             "Muçulmana\"; jornaldomingo.co.mz, \"Treinadores escolheram Rúben como melhor de 2013\")."],
    "2015": [_INV.format(n="1 jogo", q=" (Maxaquene x AD Vilankulo)")],
    "2016": [_INV.format(n="2 jogos", q=" (UD Songo x Maxaquene, nos dois turnos)")],
    "2017": [_INV.format(n="2 jogos", q=" (Maxaquene x UP Lichinga, nos dois turnos)")],
    "2021": [_INV.format(n="1 jogo", q=" (Liga Desportiva de Maputo x Costa do Sol)"),
             "Artilheiro: Ejaita Ifoni (Black Bulls), 17 gols, pela RSSSF (a página da temporada, \"17 Ejaita (Black "
             "Bulls)\", e a lista moztops.html) e pelo artigo do jogador na Wikipédia en (\"top scorer in the 2020–21 "
             "Moçambola, with seventeen goals in fourteen games\"; a pesquisa de 25/12 achou o mesmo na imprensa "
             "portuguesa, invictadeazulebranco.pt); a lista de artilheiros do artigo da liga na Wikipédia en dá 15."],
    "2022": ["Artilheiro fora do pacote: as fontes não fecham no número de gols do Isac de Carvalho (Ferroviário de "
             "Nampula): RSSSF 12, O País 11, Record 10 (a Wikipédia en: Lau King e Isac, 9; pesquisa de 25/12)."],
    "2023": [_INV.format(n="1 jogo", q=" (Ferroviário de Lichinga x Baía de Pemba)")],
    "2025": ["Temporada encerrada pela Liga Moçambicana de Futebol (LMF) depois da 24ª rodada de 26 (\"Realizaram-se apenas "
             "24 das 26 jornadas previstas\"; A Bola, 19/12/2025, \"Moçambola 2025 termina mais cedo devido a dificuldades "
             "financeiras\"): a LMF confirmou o UD Songo campeão e a descida do Textáfrica, do Desportivo de Nacala e do "
             "Desportivo da Matola, os três \"Relegated\" da tabela da RSSSF. Os 24 jogos que faltam não foram jogados (o "
             "ogol: 24 jogos \"ANU\", e os 4 \"DA\" são os 4 decididos fora de campo, que a RSSSF dá como \"awarded\")."],
    "2026": [_INV.format(n="1 jogo", q=" (Ferroviário de Lichinga x AD Vilankulo)")],
}
