"""Correções e explicações da coleta do campeonato nacional do Níger, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- NOTA_JOGO: nota que vai para a observação do jogo, sem mudar nada nele (outra fonte que diverge, o intervalo da data
  que outra fonte dá): (temporada, "página:linha") -> nota.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1991: "10.Alkali Nassara  18   disqualified  Relegated": o 18 (os jogos) era lido como os pontos do clube
    ("niger91", 23): ("18   disqualified", "disqualified", "a linha do Alkali Nassara não tem números (\"disqualified\"): "
                                                           "o 18 dos jogos era lido como pontos"),
    # 2004/05, grupo B: " 3. Dan Gourmou FC (Tahoua)  12  5  2  4 13-14 20": 5+2+4 são 11 jogos, e os 20 pontos são de 6
    # vitórias; os jogos da página dão 6-2-4, 13-14 (a mesma linha no topo e no fim da página)
    **{("niger05", n): ("12  5  2  4 13-14 20", "12  6  2  4 13-14 20",
                        "a linha do Dan Gourmou diz 5 vitórias, mas 5+2+4 = 11 jogos e os 20 pontos são de 6 vitórias; os "
                        "jogos dão 6-2-4") for n in (34, 270)},
    # 2010: " -.Askia   apparently excluded" (grupo A, tabela depois da 15ª rodada): sem número, a linha não era lida
    ("niger2010", 89): (" -.Askia", "10.Askia", "a linha do Askia (excluído) vem sem a posição; ele é o 10º do grupo A"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2003, rodada 12: "Sahel  awd Entente  [abandoned at 8-0 when Entente / withdrew; awarded to Entente / for fraud with
    # player license / by Sahel]": a nota continua nas linhas de baixo; a vitória é do Entente (a tabela: 5 vitórias)
    ("2003", "niger03:250"): {"esp": "wo_v", "gm": None, "gv": None,
                              "motivo": "vitória dada ao Entente (\"awarded to Entente for fraud with player license by "
                                        "Sahel\"; abandonado com 8-0 para o Sahel quando o Entente saiu de campo); a "
                                        "tabela conta a vitória do Entente, sem gols"},
    # 2003, rodada 15: "Olympic  awd AS CBK  [abandoned at 2-0 when AS CBK / withdrew, AS CBK 1 point deducted]": o 2-0
    # valeu (a tabela: 12 vitórias do Olympic e os 2 gols no saldo do AS CBK)
    ("2003", "niger03:313"): {"esp": "", "gm": 2, "gv": 0,
                              "motivo": "abandonado com 2-0 quando o AS CBK saiu de campo; o placar valeu (a tabela conta "
                                        "a vitória do Olympic e os 2 gols contra o AS CBK)"},
    # 2015/16, rodada 26: "Olympic FC  1-1 AS Police" duas vezes, em 29/07 e em 01/08 (a rodada traz oito jogos para 14
    # clubes; a tabela conta um só)
    ("2015/16", "niger2016:405"): {"descartar": True,
                                   "motivo": "o mesmo jogo (Olympic FC 1-1 AS Police) aparece de novo em 01/08, depois do "
                                             "de 29/07, na mesma rodada; a tabela conta um só (fica o de 29/07)"},
    # 2024/25: "Jangorzo FC  awd Olympic FC  [awarded win to Olympic; original / scoreline of 1-0 to Jangorzo not / changed
    # in goal records]": os pontos para o Olympic e o 1-0 do campo nos gols (a tabela conta assim)
    ("2024/25", "niger2025:50"): {"esp": "wo_v", "gm": 1, "gv": 0,
                                  "motivo": "vitória dada ao Olympic; o 1-0 do Jangorzo em campo fica nos gols (\"original "
                                            "scoreline of 1-0 to Jangorzo not changed in goal records\")"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # 2004, grupo A: "due to the disqualification of JST, OFC and Entente (because of forfeiting more than three times in
    # the first stage), the table of poule A only takes the other 5 teams into account"
    "2004": [(c, "desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele")
             for c in ("Olympic FC", "JS Ténéré", "Entente FC")],
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2006/07", "niger07:89"): "tabela com só os jogos que a página conhece, depois da 9ª rodada: não é a final",
    ("2009", "niger09:363"): "tabela da fase final depois da 7ª rodada (de 14): não é a final",
    ("2010", "niger2010:50"): "tabela do grupo A depois da 2ª rodada: não é a final",
    ("2010", "niger2010:78"): "tabela do grupo A depois da 15ª rodada (de 18): não é a final (fica na classificação)",
    ("2010", "niger2010:120"): "tabela do grupo B depois da 2ª rodada: não é a final",
    ("2010", "niger2010:145"): "tabela do grupo B depois da 15ª rodada (de 18): não é a final (fica na classificação)",
    ("2010/11", "niger2011:307"): "tabela depois da 20ª rodada (de 30): não é a final",
    ("2012/13", "niger2013:202"): "tabela do meio da temporada (17 a 19 jogos): não é a final",
    ("2012/13", "niger2013:231"): "\"Reported Table\" depois da 24ª rodada (de 26): não é a final (fica na classificação)",
    ("2012/13", "niger2013:270"): "a tabela final só traz o campeão (fica na classificação)",
}
# pesquisa de pendências de fonte (25/12/2026): a RFI (2010/11) e a FENIFOOT (2025/26) como 2ª fonte
_R30 = ("data entre 23/07/2011 e 24/07/2011 (RFI: a 30ª rodada foi disputée les 23 et 24 juillet)")
NOTA_JOGO: dict[tuple[str, str], str] = {
    # 2010/11, rodada 30 (sem data na página): a RFI de 25/07/2011 dá o fim de semana; fica sem data (D-228)
    **{("2010/11", f"niger2011:{n}"): _R30 for n in range(364, 372)},
    # (o Soccerway arquivado dá 5-1; a RSSSF 1-1, que fecha a tabela)
    ("2010/11", "niger2011:366"): _R30 + "; Soccerway 5-1; fica o 1-1",
    # 2025/26, rodada 4: a FENIFOOT dá 0-1; o 0-2 da RSSSF é o que fecha a tabela (a da FENIFOOT é a mesma)
    ("2025/26", "niger2026:95"): "FENIFOOT 0-1; fica o 0-2 da RSSSF, que fecha a tabela",
}
_DATA = ("O ogol dá outra data em {n} jogos{q}; fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo "
         "placar).")
_DADO = ("Nos jogos com a vitória dada fora de campo e os gols do campo mantidos (\"awarded as win to ...; goal records "
         "unchanged\"), o ogol registra um placar com a vitória do clube que ganhou os pontos ({q}); fica o placar do "
         "campo, que as tabelas da RSSSF contam nos gols.")
EXPLICACOES: dict[str, list[str]] = {
    "1993": ["2 pontos por vitória no playoff: confirmado (pesquisa de 25/12/2026; a tabela do playoff só fecha assim: "
             "Zumunta 9 vitórias e 18 pontos, Olympic 8 e 16, Sahel 7 e 14)."],
    "2006/07": ["Classificação com as posições da página (a tabela depois da 28ª rodada pula posições: \"...\" no lugar "
                "do Espoir, do AS Police, do Zumunta, do Jangorzo e do Akokana): AS GNN 8º, AS Douanes 10º, Olympic 11º, "
                "Entente 13º, US Gendarmerie 14º, Dan Baskoré 15º e ASAF 16º; Sahel 1º, Espoir 2º (a nota da página) "
                "e Urana, AS FAN e Malbaza do 3º ao 5º.",
                "ASAF: \"16. ASAF Zinder 27 ?? Relegated\": os 27 são os jogos; os pontos a página não sabe (\"??\")."],
    "1996": ["A página traz um autor só do jogo (\"3-2 89' Douramane Yacouba\"): o gol da vitória; os outros não."],
    "2003": ["Os gols de três jogos dados fora de campo (USGN x JST, \"originally 1-1\"; Jangorzo x Olympic, \"originally "
             "2-2\"; Jangorzo x Nassara, \"originally 3-1\") ficam de fora, como nas tabelas (\"w/o goals of various "
             "matches\"): a vitória entra sem placar."],
    "2010/11": ["2ª fonte do topo da tabela: a RFI de 25/07/2011 (\"ASGNN est sacré champion du Niger\", arquivada no "
                "web.archive.org): AS GNN 62 pontos, Dan Kassawa 53, AS FAN 48, como a RSSSF.",
                "A rodada 30 (sem data na página) fica sem data, com a nota \"data entre 23/07/2011 e 24/07/2011\" (a "
                "RFI: \"disputée les 23 et 24 juillet\"; D-228). Jangorzo x Alkali Nassara: o Soccerway arquivado dá "
                "5-1; fica o 1-1 da RSSSF."],
    "2013/14": ["Artilheiro: nenhum. O Moctar Yacouba da RSSSF não tem 2ª fonte independente (a Wikipédia fr parece "
                "copiar a RSSSF; COD1-009)."],
    "2023/24": ["Artilheiro: nenhum. Adebayor (AS GNN) é o artilheiro nas fontes, mas elas divergem nos gols (22 e 29)."],
    "2024/25": ["Artilheiro: nenhum. Addae (AS FAN) é o artilheiro nas fontes, mas elas divergem nos gols (15 e 18)."],
    "2025/26": ["2ª fonte: a FENIFOOT (fenifoot.football, Super Ligue): a tabela final igual nas 16 linhas e 196 dos "
                "199 jogos com placar iguais. Sahel SC x US Gendarmerie (4ª rodada): FENIFOOT 0-1; fica o 0-2 da "
                "RSSSF, que fecha a tabela.",
                "Artilheiro: nenhum. Osman Ibrahim (17 gols) só na Wikipédia."],
    "2016/17": [_DATA.format(n=17, q=" (9 com até 9 dias de diferença; 1 com 26 dias; 7 com o ano errado, dezembro de "
                                       "2017 no lugar de 2016)")],
    "2017/18": [_DATA.format(n=35, q=" (22 com até 9 dias de diferença; 13 com 17 a 37 dias, a do ogol mais cedo)")],
    "2018/19": [_DATA.format(n=22, q=" (21 com até 9 dias de diferença)")],
    "2020/21": [_DATA.format(n=4, q=" (a 1ª rodada em 07/09/2020, que a RSSSF dá em 07/12/2020)"),
                _DADO.format(q="seis jogos: Jangorzo x Espoir, JS Ader x Espoir, Nigelec x Sahel, SONIDEP x Gendarmerie, "
                               "Nigelec x Jangorzo e Urana x AS GNN")],
    "2021/22": [_DADO.format(q="Racing x Gendarmerie, 1-0 no ogol")],
    "2022/23": [_DATA.format(n=7, q=" (com o ano errado: janeiro e fevereiro de 2022 no lugar de 2023)")],
}
