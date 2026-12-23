"""Correções e explicações da coleta do campeonato nacional do Gabão, edição a edição (entram no relatório).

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
    # 1993, tabela final: "5. ASMO/Football Canon 105 (Libreville)15" (os pontos colados no nome)
    ("gab93", 132): ("(Libreville)15", "(Libreville)  15", "os pontos colados no nome (\"(Libreville)15\")"),
    # 1999, tabela na interrupção (no alto e no fim da página): "14.Stade Akébé  24  5  3 17  14-47  18" (5+3+17 = 25
    # jogos; a nota de baixo, "[2 more wins than losses ...]", conta as 17 derrotas); a linha não era lida e a tabela se
    # partia (o AS Scolaire ficava numa tabela à parte e o Stade d'Akébé era calculado com os jogos da página)
    **{("gab99", n): ("24   5  3 17", "25   5  3 17", "jogos digitados errados na tabela (5 + 3 + 17 = 25, não 24; a "
                                                    "nota \"2 more wins than losses\" conta as 17 derrotas)")
       for n in (28, 214)},
    # 2016/17, tabela final: " -.Port-Gentil FC (Port-Gentil)  13  4  3  6  9-19  15  Expelled" (o excluído sem posição):
    # a linha não era lida e o clube entrava calculado; vira o 14º, como a página o põe
    **{("gab2017", n): (" -.Port-Gentil FC", "14.Port-Gentil FC", "o clube excluído vem sem posição (\"-.\"); fica em 14º, "
                                                               "no fim da tabela, como na página")
       for n in (34, 371)},
    # 2001, a tabela do jornal (no alto e no fim da página): "11.Stade d'Akébé  30  9  8 12 43-44 35" (9+8+12 = 29
    # jogos, mas os 35 pontos são 9 vitórias e 8 empates; a tabela dos jogos conhecidos da RSSSF: "30  9  8 13"); a
    # linha não era lida e a tabela se partia
    **{("gab01", n): ("30  9  8 12 43-44", "30  9  8 13 43-44", "derrotas digitadas erradas na tabela do jornal (9 + 8 + "
                                                              "12 = 29 jogos, não 30; a tabela da RSSSF dos jogos "
                                                              "conhecidos: 9 8 13)") for n in (32, 503)},
    # 2001, rodada 9: "USM  unk  Pétrosport  [table suggests awarded 0-2 against both]": a RSSSF não sabe o resultado e
    # deduz da tabela a derrota dada aos dois; o leitor lia a nota como nome de clube
    ("gab01", 208): ("unk Pétrosport        [table suggests awarded 0-2 against both]",
                     "awd Pétrosport        [awarded 0-2 against both; table suggests]",
                     "resultado desconhecido (\"unk\"): a RSSSF deduz da tabela a derrota dada aos dois (\"table suggests "
                     "awarded 0-2 against both\")"),
}
_MANGA = ("derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, "
          "mas a LINAF não reconheceu (\"award of 0-3 revoked\"): a tabela final da LINAF, a da lista de campeões (Stade "
          "Mandji campeão), conta a derrota")
CORRIGE: dict[tuple[str, str], dict] = {
    # 2008/09: os 5 jogos do Mangasport das rodadas 6 a 10 (a página dá o placar de campo e "[award of 0-3 revoked]")
    ("2008/09", "gab09:127"): {"oficial": (0, 3), "motivo": _MANGA},
    ("2008/09", "gab09:133"): {"oficial": (0, 3), "motivo": _MANGA},
    ("2008/09", "gab09:146"): {"oficial": (3, 0), "motivo": _MANGA},
    ("2008/09", "gab09:158"): {"oficial": (3, 0), "motivo": _MANGA},
    ("2008/09", "gab09:175"): {"oficial": (3, 0), "motivo": _MANGA},
    # 2005, grupo A: "Téléstar  1-0 Missiles  [match to replay]", repetido depois ("[replay]": 2-3)
    ("2005", "gab05:165"): {"esp": "anulado", "motivo": "jogo mandado repetir (\"match to replay\"); vale a repetição, "
                                                       "2-3 (a tabela do grupo conta 12 jogos de cada clube)"},
    # 2002, rodada 4: "Pétrosport  0-0 USM  [temporarily awarded 0-3, revoked]": a vitória dada foi revogada; vale o 0-0
    # (a tabela conta o empate nas linhas dos dois)
    ("2002", "gab02:72"): {"oficial": None, "motivo": "vitória de 3-0 dada ao USM e depois revogada (\"temporarily awarded "
                                                     "0-3, revoked\"): vale o 0-0 de campo, como na tabela"},
    # 2006: "Franceville  n/p Munadji 76  [awarded 3-0; Munadji 76 dns]": W.O., não jogo não realizado (a tabela conta a
    # vitória do Franceville por 3-0)
    ("2006", "gab06:299"): {"esp": "awd", "motivo": "W.O. do Munadji 76 (\"awarded 3-0; Munadji 76 dns\"): a tabela conta "
                                                   "a vitória de 3-0 do Franceville"},
    # 2016/17: "Port-Gentil  awd Bitam  [awarded 0-3, Port-Gentil forfeited; annulled]": do 2º turno do Port-Gentil FC,
    # anulado com a exclusão (o leitor ficava com o W.O.)
    ("2016/17", "gab2017:278"): {"esp": "anulado", "motivo": "W.O. do 2º turno do Port-Gentil FC, anulado com a exclusão "
                                                            "do clube (\"annulled\"; a tabela final não o conta)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # 1996: 6 clubes desclassificados com três W.O. e todos os resultados anulados; a página só traz um jogo de um
    # deles (FC 105 x Wongosport, "n/p"; "Wongosport forfait; all results annulled")
    "1996": ("Wongosport", "desclassificado com três W.O. e todos os resultados anulados, como o Aigles Verts, o Anges "
                           "ABC, o Ndzimba FC, o Stade d'Akébé e o USM (\"6 clubs accumulated 3 forfeits and were "
                           "disqualified, with all their results being annulled\")"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2008/09", "gab09:323"): ("tabela da FEGAFOOT, invalidada (\"Final Table (FEGAFOOT - invalidated)\"), sem as derrotas "
                               "dadas ao Mangasport: fecha com os placares de campo"),
}
EXPLICACOES: dict[str, list[str]] = {
    "1977/78": ["Artilheiros: a RSSSF dá dois, com 5 gols (Tapoyo, do FC 105, e Endeng, do Sogara); a lista da Wikipédia "
                "en junta os dois num jogador só (\"Tapoyo Endeng\"): fica sem artilheiro (só os de duas fontes, "
                "COD1-009)."],
    "1991/92": ["Os pontos de bônus da página não fecham com as vitórias e os empates (o Shellsport, com 13 vitórias e 5 "
                "empates, tem 38 pontos e \"9 bonus points\"): ficam os pontos da página, com a diferença no ajuste."],
    "1997": ["As Wikipédias (en, fr e pt) dão o FC 105 campeão (a fr e a pt contam 11 títulos do FC 105); a lista da "
             "RSSSF diz \"championship abandoned\" e não conta o título: sem campeão (decisão do Guilherme, 23/12, "
             "opção A)."],
    "1999": ["O Pétrosport, 1º na interrupção, fica em 2º: o título foi para o FC 105 (\"Champions, because Petrosport "
             "dns\"; a lista da RSSSF e a Wikipédia dão o FC 105). Na tabela da página, o USM tem 1 ponto a mais e o "
             "Ndzimba FC 1 a menos que as vitórias e os empates (ficam no ajuste)."],
    "2001": ["A tabela do jornal (a classificação) não fecha com os jogos da página em 10 clubes, quase todos por 1 a 5 "
             "gols, e nem consigo mesma (\"2 more wins than losses; 6 more goals scored than conceded\"). A tabela da "
             "RSSSF dos resultados conhecidos e deduzidos fecha com os jogos menos em 4 clubes: o Pétrosport e o USM "
             "(ela não conta a derrota dada aos dois no jogo entre eles, que a própria página deduz da tabela: \"table "
             "suggests awarded 0-2 against both\"), o AS Scolaire (1 gol pró e 1 contra) e o Stade Mbombey (3 gols "
             "contra). Sem terceira fonte para os placares."],
    "2002": ["Divergências que ficam (sem terceira fonte): a tabela conta um jogo a mais do US Bitam (derrota por 1-2) e "
             "do JS Libreville (vitória por 2-1), o 2º jogo entre os dois, que a página não traz (só o 1-1 da rodada "
             "4); o AO Evizo e o Aigles de Bélinga têm 2 gols pró e 2 contra de diferença cada um, em jogos diferentes."],
    "2003": ["O título primeiro não foi dado (o Bitam ganharia no saldo de gols): o jogo US Bitam x JS Libreville de 13/9 "
             "foi comprado, e dirigentes do FC 105 tentaram subornar o árbitro do jogo com o TP Akwembé; \"following "
             "pressure of CAF, the title was awarded to US Bitam after all\". Fica o US Bitam campeão (decisão do "
             "Guilherme, 23/12, opção A; a lista da RSSSF e a Wikipédia também)."],
    "2004": ["Liga parada depois da 15ª rodada para começar mais cedo a temporada seguinte (\"championship stopped after "
             "15th round, in order to have the 2004/05 championship started earlier\"); o Mangasport, 1º, ficou com o "
             "título."],
    "2006": ["Divergências que ficam (sem terceira fonte): a página traz um jogo a mais do Stade Mandji (as derrotas por "
             "0-1 para o Delta Téléstar e para o US Oyem) e um a menos do Sogéa FC (os dois jogos com o Wongosport vêm "
             "sem resultado, \"---\") do que a tabela conta; a diferença dos dois é uma derrota por 0-1."],
    "2016/17": ["O ogol traz 38 jogos, de fevereiro a julho de 2017, com a data 4 a 18 dias diferente da RSSSF (rodadas "
                "inteiras deslocadas); fica a da RSSSF. Os jogos são casados pelo par de clubes com o mesmo mando, que só "
                "se repete uma vez na temporada."],
    "2024/25": ["O ogol traz 3 placares diferentes da RSSSF (Stade Mandji x US Bitam: 2-0, a RSSSF 3-1; Bouenguidi x "
                "Vautour Club e US Bitam x AS Pélican: 0-0, a RSSSF 0-1 e 1-0); fica o da RSSSF, com que a tabela final "
                "fecha."],
    "2019": ["O ogol dá 1-9 no Stade Mandji x US Bitam de 25/5 (a RSSSF: 1-0; a tabela da fase final fecha com o 1-0)."],
    "2026": ["O ogol junta o Oyem AC e o US Oyem num clube só (\"US Oyem\", com o mesmo código, 54239, nos jogos dos dois): "
             "os jogos do Oyem AC casam pelo outro nome (outras_fontes.OUTRO_NOME). Na última rodada (4/7) o ogol traz 4 "
             "placares diferentes da RSSSF (três 0-0 e um 1-1); fica o da RSSSF, com que a tabela final fecha."],
}
