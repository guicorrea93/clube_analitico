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
    "1992": ["Divergências que ficam (sem terceira fonte): Ferroviário de Maputo x Maxaquene, nos dois turnos, fecha com a "
             "tabela se um dos dois placares estiver invertido (1-0 e 1-2 na página); faltam 2 gols contra do Conseng e "
             "sobram 2 do Desportivo de Maputo."],
    "2004": ["A lista da Wikipédia pt dá o Ferroviário de Maputo campeão (vice: Desportivo de Maputo); a RSSSF e a "
             "Wikipédia en dão o Ferroviário de Nampula, o primeiro título de um clube de fora de Maputo: fica a RSSSF."],
    "2010": [_INV.format(n="4 jogos", q=" (os dois turnos do Ferroviário de Pemba com o Ferroviário da Beira e com o "
                                        "Desportivo de Maputo)")],
    "2012": [_INV.format(n="14 jogos", q=" (os dois turnos de seis confrontos do Ferroviário de Pemba e de Liga "
                                         "Desportiva x Incomáti)")],
    "2013": [_INV.format(n="2 jogos", q=" (Liga Desportiva de Maputo x Matchedje de Maputo, nos dois turnos)")],
    "2015": [_INV.format(n="1 jogo", q=" (Maxaquene x AD Vilankulo)")],
    "2016": [_INV.format(n="2 jogos", q=" (UD Songo x Maxaquene, nos dois turnos)")],
    "2017": [_INV.format(n="2 jogos", q=" (Maxaquene x UP Lichinga, nos dois turnos)")],
    "2021": [_INV.format(n="1 jogo", q=" (Liga Desportiva de Maputo x Costa do Sol)")],
    "2023": [_INV.format(n="1 jogo", q=" (Ferroviário de Lichinga x Baía de Pemba)")],
    "2026": [_INV.format(n="1 jogo", q=" (Ferroviário de Lichinga x AD Vilankulo)")],
}
