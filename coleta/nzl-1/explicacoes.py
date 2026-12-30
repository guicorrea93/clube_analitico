"""Correções e decisões da coleta da Nova Zelândia (nzl-1), sempre com o motivo.

- CONSERTA_TEXTO: (página, linha) -> (trecho, troca, motivo): erro de digitação da página corrigido antes da leitura;
- MATRIZ_NOME: nome da linha da matriz de resultados -> nome da tabela, quando a semelhança não basta;
- CORRIGE: (página, linha[, mandante, visitante]) -> ({campo: valor}, motivo), ou None para descartar o jogo;
- TABELAS_FORA: (página, linha) das tabelas que não são da edição (ou que não servem de conferência);
- EXPLICACOES: temporada -> texto das divergências que ficam (erro da própria página).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("nz89", 35): ("4-0*2-1", "3-0 2-1", "Christchurch United x Manurewa: a matriz traz 4-0 com a nota \"other sources give "
                   "Christchurch vs Manurewa as 3-0\"; a tabela da página (e a da Wikipédia) conta 3-0 (o asterisco colado também "
                   "impedia a leitura da matriz)"),
}

MATRIZ_NOME: dict[str, str] = {
    "Mirmar Rangers": "Miramar",   # nz81: erro de digitação na matriz
}

CORRIGE: dict[tuple, tuple[dict, str] | None] = {
    ("nz01", 322): None,   # "Final [8 Sep, 2:45 pm]": título lido como jogo (a hora parece placar)
    # finais com a data na página num formato que o leitor não pega (revisão de 03/12, NZL1-004)
    ("nz93", 224): ({"data": "1993-10-17"}, "data da final na linha de cima (\"Oct 17, McKinlay Park, Auckland\")"),
    ("nz96", 273): ({"data": "1996-05-19"}, "data da final no aviso de cima (\"Next week - Sunday 19 May 1996\")"),
    ("nz98", 230): ({"data": "1998-04-18"}, "a página não dá a data; ultimatenzsoccer (\"1998 Grand Final\", Jeremy Ruane): "
                    "\"Grand Final at Park Island on April 18\" (a de 1994 não está em nenhuma fonte achada)"),
    ("nz97", 406): ({"data": "1997-04-06"}, "data da final no título (\"6 April 1997 - Grand Final\")"),
    ("nz01", 326): ({"data": "2001-09-08"}, "data da final no título (\"Final [8 Sep, 2:45 pm]\")"),
    ("nz03", 349): ({"data": "2003-06-15"}, "data da final na linha de cima (\"(June 15, 14:00, North Harbour Stadium...)\")"),
    # mata-matas com a data no título da seção, que o leitor não pega (pesquisa de 09/12; Guilherme, 10/12/2026)
    ("nz96", 248): ({"data": "1996-05-05"}, "data das semifinais no título (\"Semi Finals - 5 May 1996\")"),
    ("nz96", 255): ({"data": "1996-05-05", "nota": "9-8 pens.; o ultimatenzsoccer dá 2-2 (também 9-8 nos pênaltis); vale "
                     "o 0-0 da RSSSF e da Wikipédia en"}, "data das semifinais no título (\"Semi Finals - 5 May 1996\")"),
    ("nz96", 263): ({"data": "1996-05-12"}, "data no título (\"Preliminary Final - 12 May 1996\")"),
    ("nz97", 387): ({"data": "1997-03-22"}, "data no título (\"22 March 1997 - Major Semi Final\")"),
    ("nz97", 394): ({"data": "1997-03-22", "nota": "data aproximada (Wikipédia en)"},
                    "a página não dá a data; a Wikipédia en (\"1996–97 National Summer Soccer League\", que só cita a RSSSF) "
                    "põe 22/03/1997, o dia da outra semifinal"),
    ("nz97", 399): ({"data": "1997-03-28"}, "data no título (\"28 March 1997 - Preliminary Final\")"),
    # D-245 (revisão de 29/12/2026, RC5-424): a página dá "[Apr 15 or 16]" e a Wikipédia en, o dia dentro do intervalo
    ("nz06", 312): ({"data": "2006-04-15", "nota": "winner goes to the Final; data entre 15 e 16/04 (a página dá só o "
                     "intervalo; dia da Wikipédia)"},
                    "a Wikipédia en (\"2005–06 New Zealand Football Championship\", Round 3) dá \"April-15th\""),
    ("nz03", 342): ({"data": "2003-06-08"}, "data na linha \"[Jun 8]\", acima do título do jogo; o ultimatenzsoccer também "
                    "dá 8/6"),
    ("nz00", 137): ({"visitante": "Miramar"}, "a página põe \"Metro 0-4 Manawatu\", mas os quatro autores (Patrick, George, "
                    "Longley, Bernard) são do Miramar Rangers, e assim Manawatu e Miramar ficam com os 18 jogos da tabela"),
    ("nz97", 224): ({"gv": 0}, "Napier City Rovers 3-2 Waitakere City na página, sem autor dos gols do Waitakere; a tabela da "
                    "mesma página conta 3-0 (gols do Waitakere e sofridos do Napier 2 a menos)"),
    ("nz78", 34, "Hamilton", "Woolston"): ({"gm": 2}, "a matriz traz Hamilton 3-3 Woolston, mas a tabela da página (igual à da "
                                            "Wikipédia) dá derrota do Hamilton e vitória do Woolston, com um gol a menos do "
                                            "Hamilton: 2-3 (o outro jogo entre os dois, 0-3, não explica a diferença)"),
    ("nz82", 38, "Napier City Rovers", "Manurewa"): ({"gm_of": 0, "gv_of": 1, "especial": "awd"},
                                                     "1-1 em campo; o resultado virou 0-1 para o Manurewa porque o Napier escalou "
                                                     "jogador sem registro (Wikipédia, citando Hilton 1991); a tabela da página já "
                                                     "conta assim"),
    ("nz87", 172, "Mt Maunganui", "Christchurch Utd"): ({"gv": 2}, "a matriz traz 0-1; a lista da 5ª rodada, na mesma página, traz "
                                                         "0-2, e é o que a tabela conta (60 gols do Christchurch United)"),
    ("wikipedia", "2024", "Birkenhead United", "Auckland City"): (
        {"gm": 1, "gv": 3, "data": "2024-08-07", "nota": ""},
        "a matriz da Wikipédia traz Birkenhead 3-1 Auckland City; a tabela da RSSSF e a da própria Wikipédia contam vitória do "
        "Auckland City por 3-1 (placar invertido na matriz); o soccerassociation.com também dá 1-3, em 07/08/2024 (a data)"),
    ("nz07", 72): ({"especial": "wo_m", "gm": 0, "gv": 1}, "vitória dada ao Waitakere United sem gols (\"awarded 0-0 win\"); "
                   "em campo, 0-1 (o Auckland City escalou jogador irregular)"),
    # placar da matriz da Wikipédia que não fecha com a tabela da RSSSF; o do soccerassociation.com fecha (Guilherme, 10/12/2026)
    ("wikipedia", "2023", "Petone", "Wellington Olympic"): (
        {"gm": 4, "gv": 0, "nota": ""}, "a matriz da Wikipédia traz 0-0; o soccerassociation.com dá 4-0, e assim Petone e Wellington "
                                        "Olympic fecham com a tabela da RSSSF"),
    ("wikipedia", "2023", "Stop Out", "Wellington Olympic"): (
        {"gm": 3, "gv": 2, "nota": ""}, "a matriz da Wikipédia traz 3-3; o soccerassociation.com dá 3-2, e assim Stop Out e Wellington "
                                        "Olympic fecham com a tabela da RSSSF"),
    ("wikipedia", "2023", "Wellington Olympic", "Western Suburbs"): (
        {"gm": 8, "gv": 3, "nota": ""}, "a matriz da Wikipédia traz 0-2; o soccerassociation.com dá 8-3, e assim Wellington Olympic e "
                                        "Western Suburbs fecham com a tabela da RSSSF"),
    ("wikipedia", "2024", "FC Twenty 11", "Ferrymead Bays"): (
        {"gm": 1, "gv": 4, "nota": ""}, "a matriz da Wikipédia traz 1-5; o soccerassociation.com dá 1-4, e assim FC Twenty 11 e "
                                        "Ferrymead Bays fecham com a tabela da RSSSF"),
    # o ogol lista duas vezes Dunedin City Royals 0-4 Coastal Spirit (rodada 10): na data marcada (21/06) e na remarcada (26/07,
    # a do soccerassociation.com); a tabela da RSSSF conta um jogo só
    ("ogol", 11141189): None,
    # 2021 (D-304, só a fase regional, pela Wikipédia): 4 casas da matriz da Northern League que não fecham com a tabela da
    # própria Wikipédia; o Ultimate NZ Soccer (Northern_2021, no cache da nzl-2) fecha: Auckland United x Birkenhead United
    # "DNP" (a Wikipédia põe 5-0), Bay Olympic 3-1 Northern Rovers (6-2) e os dois Manukau United x Melville United trocados
    ("wikipedia", "2021", "Auckland United", "Birkenhead United"): None,
    ("wikipedia", "2021", "Bay Olympic", "Northern Rovers"): (
        {"gm": 3, "gv": 1, "nota": ""}, "a matriz da Wikipédia traz 6-2; o Ultimate NZ Soccer dá 3-1, e assim os dois fecham com "
                                        "a tabela da Wikipédia"),
    ("wikipedia", "2021", "Manukau United", "Melville United"): (
        {"gm": 0, "gv": 1, "nota": ""}, "a matriz da Wikipédia traz 3-5 (o placar do outro jogo); o Ultimate NZ Soccer dá 0-1, e "
                                        "assim os dois fecham com a tabela da Wikipédia"),
    ("wikipedia", "2021", "Melville United", "Manukau United"): (
        {"gm": 5, "gv": 3, "nota": ""}, "a matriz da Wikipédia traz 0-1 (o placar do outro jogo); o Ultimate NZ Soccer dá 5-3, e "
                                        "assim os dois fecham com a tabela da Wikipédia"),
    # 2026 (pela Wikipédia; conferir.py --fontes): os dois jogos que ficavam sem data
    ("wikipedia", "2026", "Auckland FC Reserves", "Birkenhead United"): (
        {"data": "2026-06-06", "nota": "jogado no campo do Birkenhead United (Shepherds Park)"},
        "a Wikipédia (nota da matriz) e o Ultimate NZ Soccer dão o Auckland FC Reserves como mandante, num jogo \"played at "
        "Birkenhead United's home ground of Shepherds Park on 6 June 2026\"; o soccerassociation.com e o ogol trazem os dois "
        "jogos como Birkenhead United 2-0 Auckland FC Reserves (06/04 e 06/06). Fica o mando da Wikipédia, com a data da nota"),
    ("wikipedia", "2026", "Birkenhead United", "Auckland FC Reserves"): (
        {"data": "2026-04-06"}, "o outro Birkenhead United 2-0 Auckland FC Reserves do soccerassociation.com e do ogol (rodada 4, "
                                "06/04; o de 06/06 é o jogo do Auckland FC Reserves como mandante)"),
    ("wikipedia", "2026", "Cashmere Technical", "Wānaka"): (
        {"data": "2026-09-12"}, "jogo adiado da 13ª rodada, depois do fim da Southern League; o soccerassociation.com não tem; "
                                "a data é a do ogol (12/09) e a do infobox da Southern League na Wikipédia (\"12 September\")"),
}

# jogos das ligas regionais que o ogol não tem, do soccerassociation.com: temporada -> [(grupo, mandante, visitante, gm, gv,
# data, motivo)] (Guilherme, 10/12/2026)
JOGOS_SA: dict[str, list[tuple]] = {
    "2025": [
        ("Centro", "Petone", "Wellington Phoenix Reserves", 2, 1, "2025-07-26",
         "o jogo que faltava (a Central League 2025 tinha 89 dos 90): do soccerassociation.com; fecha a tabela da RSSSF"),
        ("Sul", "Wanaka", "Nelson Suburbs", 0, 5, "2025-09-13",
         "o jogo que o ogol não tem: do soccerassociation.com; a tabela da RSSSF dá um gol a mais ao Wanaka (23) e um sofrido a "
         "mais ao Nelson Suburbs (27), que nenhum jogo das fontes explica"),
    ],
}

# ligas regionais cuja matriz de resultados da Wikipédia não serve (os jogos ficam de fora; a tabela da RSSSF fica)
WIKI_FORA: dict[tuple[str, str], str] = {
    ("2025", "Sul"): "a matriz da Southern League 2025 na Wikipédia tem só 9 dos 10 clubes da tabela (falta o University of "
                     "Canterbury); entram os jogos do ogol",
    ("2025", "Centro"): "a matriz da Central League 2025 na Wikipédia foi preenchida no começo da temporada (\"update=12 April "
                        "2025\") e não fecha nem com a tabela da própria página: 8 dos 10 clubes divergem",
}

# nomes que o calendário do ogol troca: (temporada, nome no ogol) -> (nome certo, motivo). Só para casar os jogos do ogol
# (data, rodada, conferência); a grafia errada não entra nos nomes_fonte do clube
OGOL_NOMES: dict[tuple[str, str], tuple[str, str]] = {
    ("2026", "Auckland City B"): ("Auckland FC Reserves", "o ogol de 2026 chama o time reserva do Auckland FC de \"Auckland "
                                 "City B\" (22 jogos na Northern League e 10 na fase nacional, os do Auckland FC Reserves "
                                 "na Wikipédia, no soccerassociation.com e no Ultimate NZ Soccer)"),
    ("2026", "North Shore Utd"): ("Northern AFC", "o ogol de 2026 põe o \"North Shore Utd\" (Auckland) na Southern League, "
                                  "nos 18 jogos do Northern AFC (Dunedin)"),
    ("2026", "Manukau City"): ("Manukau United", "o ogol de 2026 usa o nome antigo do Manukau United"),
}

TABELAS_FORA: dict[tuple[str, int], str] = {
    ("nz2021", 95): "tabela do meio da temporada (Halfway Table)",
}

_UM_GOL = ("um gol de diferença entre a matriz de resultados e a tabela da mesma página (a tabela é igual à da Wikipédia): {x}; "
           "não dá para saber em qual dos jogos. Ficam os placares da matriz; a classificação é a tabela")
EXPLICACOES: dict[str, str] = {
    "1973": _UM_GOL.format(x="o Wellington United tem um gol a mais contra o Eastern Suburbs (3-1 e 1-4)"),
    "1982": _UM_GOL.format(x="o Miramar Rangers tem um gol a mais contra o Christchurch United (0-2 e 1-3)"),
    "1988": _UM_GOL.format(x="um gol do Miramar Rangers aparece como do Manawatu United nos jogos entre os dois (1-2 e 2-3)"),
    "1990": _UM_GOL.format(x="o Waikato United tem um gol a mais contra o Waitakere City, e o Wellington United dois a mais a "
                             "favor e dois a mais contra"),
    "1991": _UM_GOL.format(x="o Manurewa tem um gol a mais contra o New Plymouth Rangers (2-0 e 1-1)"),
    "1992": "a tabela da RSSSF não fecha consigo mesma (581 gols pró x 580 contra) e erra os gols de 5 clubes; a da Wikipédia "
            "fecha com os jogos da matriz e é a usada na classificação",
    "1993": "fase nacional: a página traz Wellington Olympic 3-0 Christchurch Rangers e a tabela conta um gol do Rangers (3-1?); "
            "fica o placar da página",
    "2024": "Central League: Wellington Phoenix Reserves x Waterside Karori (2-2 e 2-1 na matriz da Wikipédia e no "
            "soccerassociation.com) com 2 gols a menos para cada lado do que nas tabelas da RSSSF e da Wikipédia. Ficam os jogos "
            "das fontes e a classificação é a tabela da RSSSF",
    "2025": "Southern League pelo ogol e pelo soccerassociation.com (a matriz da Wikipédia não serve): Wanaka 0-5 Nelson "
            "Suburbs no soccerassociation, e a tabela da RSSSF dá um gol a mais ao Wanaka; a classificação é a tabela da RSSSF",
    "2026": "sem a página da RSSSF, pela Wikipédia (conferir.py --fontes): os 367 placares das ligas regionais e da fase "
            "nacional são os mesmos no Ultimate NZ Soccer, e nenhum diverge no soccerassociation.com (356 jogos; faltam as "
            "rodadas 10 e 11 da fase nacional e o Cashmere Technical x Wānaka adiado) nem no ogol (367); os dois trazem o "
            "Auckland FC Reserves x Birkenhead United com o mando trocado (ver as correções); as quatro tabelas da Wikipédia fecham com os "
            "jogos, e as três regionais são iguais às do Ultimate NZ Soccer. A tabela da fase nacional do Ultimate NZ Soccer dá "
            "ao Napier City Rovers 20 gols pró e 26 contra (Wikipédia: 18 e 25), mas a matriz da mesma página tem os 55 placares "
            "da Wikipédia: vale a tabela da Wikipédia. Datas: o soccerassociation.com e o ogol divergem em 8 jogos (o ogol um "
            "dia antes): vale a do soccerassociation.com, como em 2022-2025; as rodadas 10 e 11 da fase nacional têm só a data "
            "do ogol. Final: Wikipédia (artigo próprio), Ultimate NZ Soccer e lista de campeões da RSSSF dão o mesmo placar e "
            "os mesmos pênaltis (o infobox do artigo da final escreve 2025 na data: vale o 13/12/2026 do football box)",
}

# autores de jogos em que a RSSSF não os dá, de outra fonte: (página, linha) -> (texto no formato da RSSSF, fonte, de onde).
# NZL1-004 (busca de 30/12/2026): a final de 1994 pelo Ultimate NZ Soccer (Jeremy Ruane, sem ligação com a RSSSF), "National
# League Grand Finals": "1994 North Shore United S. Nickson (2), M. Elrick Auckland 3-1 Napier City Rovers "oggie""; o gol
# do Napier é contra (sem o nome)
AUTORES: dict[tuple[str, int], tuple[str, str, str]] = {
    ("nz94", 124): ("og - S Nickson 2, M Elrick", "Ultimate NZ Soccer", "https://www.ultimatenzsoccer.com/NZRepSoccer/id154.htm"),
}
