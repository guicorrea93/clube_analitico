"""Correções e explicações da coleta do 3º nível argentino (arg-3), edição a edição (entram no relatório).

- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo); troca None tira a linha.
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são classificação da edição.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str | None, str]] = {
    # 2010/11: o playoff 2ª/3ª da página anual tem dois confrontos; o do Desamparados (Argentino A, o 3º nível do interior)
    # contra o San Martín de Tucumán fica de fora (escopo A: só a Primera B Metropolitana)
    ("arg2011", 1501): ("Svo Desamparados", None, "confronto do 3º nível do interior (Argentino A): fora do escopo"),
    ("arg2011", 1505): ("Svo Desamparados", None, "confronto do 3º nível do interior (Argentino A): fora do escopo"),
    # 2017/18: o jogo Español x Sacachispas está quebrado em duas linhas (visitante e decisão na linha de baixo)
    ("arg2018", 1786): ("0-1                                        abandoned at 0-0 in 45m+3 (90m+9), awarded",
                        "0-1      Sacachispas FC   [abandoned at 0-0 in 45m+3, awarded on Jan 24]",
                        "o visitante (Sacachispas) e a data da decisão estão na linha de baixo da página"),
    ("arg2018", 1787): ("                                       0-0      Sacachispas FC                    on Jan 24",
                        "", "continuação da linha de cima (já juntada)"),
    # 1993/94: a volta da final do campeonato (Chacarita x Tigre) vem com a mesma data da ida ("[May 28]", os dois jogos no
    # River): erro da página; a volta fica sem data
    ("arg3-94", 654): ("[May 28]", "", "a volta da final traz a data da ida (erro da página): fica sem data"),
    # 2015: a tabela do reducido vem antes das rodadas do campeonato, com o título "Reducido" sozinho: o leitor abria o bloco
    # do reducido e punha a temporada inteira nele
    ("arg2015a", 1894): ("Reducido", "Reducido Table", "título da tabela do reducido, antes das rodadas do campeonato"),
    ("arg2015a", 1867): ("Championship", "Championship Table", "título da tabela do campeonato (não é a fase final)"),
    # 2021: o índice do alto da seção ("Championship Final", "Torneo Reducido"...) mudava a fase dos jogos de baixo
    **{("arg2021", n): (t, "", "linha do índice da seção (não é título de fase)") for n, t in (
        (1944, "Torneo Apertura - Opening Tournament"), (1945, "Torneo Clausura - Closing Tournament"),
        (1946, "Championship Final"), (1947, "Torneo Reducido - Second Promotion Tournament"),
        (1948, "Torneo Complemento - Complement Tournament"))},
    # ARG3-012 (23/12/2026): o leitor comum lê "not continued" como "continued" (e junta o jogo com o seguinte do mesmo par)
    # e, no "continued Mar 14", passa a nota de um jogo para o outro em cadeia: as linhas ficam sem a nota (ela vai em CORRIGE)
    ("arg3-89", 355): ("[Suspended in 83'; not continued]", "", "a nota fazia o leitor apagar o jogo e passá-la ao Morón x "
                       "Arsenal do Reducido (a nota vai na observação do jogo, CORRIGE)"),
    ("arg2012", 2383): ("Suspended in 45'; continued Mar 14", None, "1º tempo de Nueva Chicago x Acassuso (suspenso aos 45'); "
                        "o jogo, completado em 14/03, está na linha 2393 (a nota fazia o leitor apagar os dois e passá-la à "
                        "final do Reducido)"),
    # RC5-413 (29/12/2026): o leitor comum passou a ler a data no colchete do fim da linha do jogo; aqui o "[Sep 29]" é o dia
    # em que o resto (23') foi jogado, não o início do jogo (D-259: a data é a do início, que a página só dá como o
    # intervalo da rodada 5): a data sai da linha e fica na nota do CORRIGE ("arg3-99:70")
    ("arg3-99", 70): ("    [Sep 29]", "", "o [Sep 29] é o dia em que o resto do jogo suspenso foi jogado (ARG3-020, D-259)"),
    # ARG3-020: datas impossíveis da página (a rodada com a data de outra, com os mesmos clubes): os jogos ficam sem data
    ("arg3-88", 318): ("[Dec 12]", "[dates?]", "rodada 21 com a data da rodada 20 ([Dec 12]): erro da página, sem data"),
    ("arg3-93", 147): ("[Dec 12]", "[dates?]", "rodada 8 em [Dec 12], entre a 7 (22/08) e a 9 (05/09): erro da página, sem data"),
    ("arg3-01", 84): ("[Sep 12]", "[dates?]", "rodada 6 em [Sep 12], o dia dos jogos adiados da rodada 1, com os mesmos clubes "
                      "(Talleres, Merlo, Español, Brown e Colegiales com dois jogos no dia): sem data"),
    ("arg3-2010", 570): ("[Apr 27]", "[dates?]", "jogos da rodada 34 (26/03) em 27/04, o dia da rodada 40, com os mesmos clubes "
                         "(provável 27/03): sem data"),
    ("arg3-2010", 575): ("[Apr 28]", "[dates?]", "jogos da rodada 34 (26/03) em 28/04, véspera da rodada 40 com os mesmos clubes "
                         "(provável 28/03): sem data"),
    ("arg2018", 2177): ("[Jun 5, Tue]", "[May 5, Sat]", "quartas do Reducido em 5 de maio (Wikipédia es 2017-18; a página dá junho, "
                        "depois das semifinais de 10 e 15/05)"),
    ("arg2018", 2180): ("[Jun 6, Wed]", "[May 6, Sun]", "quartas do Reducido em 6 de maio (Wikipédia es 2017-18; a página dá junho)"),
}
# ARG3-010: faixas de linhas cujos jogos ficam noutro ano (o leitor põe julho/agosto no ano de início): temporada ->
# [(página, linha inicial, linha final, ano)]
ANO_FIXO: dict[str, list[tuple[str, int, int, int]]] = {
    "1997/98": [("arg3-98", 815, 872, 1998)],   # Reducido depois do Clausura (que acaba em 18/07/1998): 26/07 a 22/08/1998
}
# ARG3-015: faixas de linhas da fase de grupos em que o grupo sai da zona dos dois clubes (tabelas das zonas da mesma
# página): mesma zona -> o grupo; zonas diferentes -> interzonal (sem grupo). Os títulos "Zone B [Aug 20]" (com a data)
# não eram lidos como grupo, e os jogos seguintes ficavam no grupo de cima
GRUPO_PELA_ZONA: dict[str, tuple[str, int, int]] = {
    "2005/06": ("arg3-06", 40, 556),
}
CORRIGE: dict[tuple[str, str], dict] = {
    ("2017/18", "arg2018:1786"): {"esp": "awd", "motivo": "abandonado no intervalo com 0-0; o tribunal deu 0-1 contra o "
                                                          "Español e 0-0 para o Sacachispas (nota da página, como na arg-2 em "
                                                          "2016/17)"},
    # ARG3-011 (23/12/2026): "Score allowed to stand": o placar do abandono valeu (as tabelas da RSSSF e da Wikipédia es
    # contam o jogo); a página escreve "abd"/"awd" no lugar do placar
    ("1998/99", "arg3-99:111"): {"esp": "", "gm": 3, "gv": 1,
                                 "obs": "abandonado aos 89' com 3-1; o placar valeu (\"score allowed to stand\")",
                                 "motivo": "abandonado aos 89' com 3-1, \"score allowed to stand\": vale o 3-1 (as tabelas "
                                           "contam: Tristán Suárez 34 J 51-33) (ARG3-011)"},
    ("2002/03", "arg3-03:113"): {"esp": "", "gm": 0, "gv": 1,
                                 "obs": "abandonado aos 90' com 0-1; o placar valeu (\"score allowed to stand\")",
                                 "motivo": "abandonado aos 90' com 0-1, \"score allowed to stand\": vale o 0-1 (as tabelas "
                                           "contam: All Boys 22 J no Apertura) (ARG3-011)"},
    ("2001/02", "arg3-02:433"): {"esp": "", "gm": 0, "gv": 5,
                                 "obs": "abandonado aos 83' com 0-5; o placar valeu (\"score allowed to stand\")",
                                 "motivo": "abandonado aos 83' com 0-5, \"score allowed to stand\": vale o 0-5 (as tabelas da "
                                           "RSSSF e da Wikipédia es só fecham assim: Sportivo Italiano 42 J 67-46, Sarmiento "
                                           "42 J 62-72) (mesmo caso do ARG3-011)"},
    # o Laferrere x All Boys do Clausura é o jogo de volta, não a repetição do jogo do Apertura
    ("2002/03", "arg3-03:782"): {"nota": "", "motivo": "jogo do Clausura, não a repetição do abandonado do Apertura (a nota "
                                                       "\"jogo repetido\" sai) (ARG3-011)"},
    ("1987/88", "arg3-88:352"): {"esp": "awd", "gm": 0, "gv": 1,
                                 "obs": "pontos para o Atlanta (decisão fora de campo: \"later Deportivo Laferrere lost points "
                                        "(0-1)\"); placar em campo 1-1, suspenso aos 55'",
                                 "motivo": "suspenso aos 55' com 1-1; depois o Laferrere perdeu os pontos (0-1): as tabelas "
                                           "contam a derrota (Atlanta 10-9-11) (ARG3-011)"},
    ("2005/06", "arg3-06:532"): {"esp": "awd", "gm": None, "gv": None,
                                 "obs": "não jogado; o tribunal deu derrota aos dois (\"awarded 0-1 against both\"): a tabela "
                                        "publicada conta derrota para o San Telmo e para o Talleres",
                                 "motivo": "não jogado, derrota para os dois (\"awarded 0-1 against both\"): sem placar; a "
                                           "tabela publicada conta a derrota dos dois (Talleres 15-6-13 42-44) (ARG3-011)"},
    # ARG3-012: jogos que faltavam (o leitor apagava a linha; ver CONSERTA_TEXTO)
    ("1988/89", "arg3-89:355"): {"obs": "suspenso aos 83' e não continuado; o placar valeu (as tabelas da RSSSF e da Wikipédia "
                                        "es contam o 3-0: Morón 30 J 41-40, Arsenal 30 J 31-40)",
                                 "motivo": "suspenso aos 83' e não continuado: vale o 3-0, que as tabelas contam (ARG3-012)"},
    # QU-005 (29/12/2026, parte 4): critério único para jogo suspenso e completado depois: a data em que começou
    ("2011/12", "arg2012:2393"): {"data": "2012-03-03",
                                  "obs": "suspenso em 03/03/2012 (aos 45', rodada 29) e completado em 14/03/2012 (QU-005)",
                                  "motivo": "suspenso aos 45' e completado em 14/03 (a Wikipédia es: fecha 29, Nueva Chicago "
                                            "2-0 Acassuso, 14/03/2012) (ARG3-012)"},
    # ARG3-020: o resto (23') de Temperley x Laferrere foi jogado em 29/09/1998 (a data ao lado do placar)
    # QU-005 (29/12/2026, parte 4): pelo critério único vale a data em que o jogo começou, que a página só dá como o
    # intervalo da rodada 5 ([Sep 26-29]): o jogo fica sem data (D-228), com a nota da suspensão e do dia em que terminou
    ("1998/99", "arg3-99:70"): {"obs": "suspenso aos 67', com 2-2, pela chuva, num dia da rodada 5 (a página dá só o "
                                       "intervalo de 26/09 a 29/09/1998) e completado em 29/09/1998 (os 23' que faltavam) "
                                       "(QU-005, ARG3-020)",
                                "motivo": "o resto do jogo (23') foi em 29/09/1998, a data ao lado do placar na página; o "
                                          "jogo começou na rodada 5, que a página dá como intervalo: sem data (D-228, QU-005, "
                                          "ARG3-020)"},
    # ARG3-025: o único placar que fecha as duas linhas da tabela (RSSSF e Wikipédia es, iguais entre si)
    ("1997/98", "arg3-98:159"): {"gm": 3, "gv": 0,
                                 "obs": "placar trocado: a página da RSSSF dá 0-0; as tabelas da RSSSF e da Wikipédia es só "
                                        "fecham com 3-0 (Deportivo Armenio 52-39, San Telmo 31-45)",
                                 "motivo": "0-0 na página; o 3-0 é o único placar que fecha as tabelas da RSSSF e da es "
                                           "(ARG3-025)"},
    ("2000/01", "arg3-01:18"): {"gm": 0, "gv": 0,
                                "obs": "placar trocado: a página da RSSSF dá 0-1; as tabelas da RSSSF e da Wikipédia es só "
                                       "fecham com 0-0 (Defensores de Belgrano 57-40, Deportivo Morón 32-32)",
                                "motivo": "0-1 na página; o 0-0 é o único placar que fecha as tabelas da RSSSF e da es "
                                          "(ARG3-025)"},
    # RC5-407 (parecer de 30/12/2026): "awd" sem gols com vencedor é "wo"; a 2ª linha da nota ("[Deportivo Armenio won
    # the match]") era lida como autores dos gols
    ("1999/00", "arg3-00:375"): {"esp": "wo_v", "nota": "", "gols_texto": "",
                                 "obs": "a AFA deu a derrota ao Leandro N. Alem, que não pagou a segurança policial (a página: "
                                        "\"Deportivo Armenio won the match\")",
                                 "motivo": "\"L.N. Alem awd Deportivo Armenio\": a AFA deu a vitória ao Deportivo Armenio, sem "
                                           "placar (RC5-407)"},
    # RC5-421 (parecer de 30/12/2026): a punição em português, como as outras notas ("com N pontos a menos"); o trecho
    # da suspensão fica, para o rsssf_sul.suspenso trocar pela nota "suspenso em ... e completado em ..."
    ("1994/95", "arg3-95:390"): {"nota": "Suspended in 62'; continued Feb 8][Argentino de Rosario com 2 pontos a menos",
                                 "motivo": "\"Argentino (Rosario) deducted 2 points\" em português (RC5-421)"},
}
# ARG3-020 (29/12/2026, parte 4): a nota na observação de cada jogo que fica sem data pelas datas impossíveis da página
# (CONSERTA_TEXTO acima; antes o motivo estava só no relatório)
for _t, _pg, _ns, _txt in (
        ("1987/88", "arg3-88", range(319, 327), "a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos "
                                                 "clubes (erro da página)"),
        ("1992/93", "arg3-93", range(148, 157), "a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) "
                                                 "(erro da página)"),
        ("2000/01", "arg3-01", range(85, 93), "a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, "
                                               "com os mesmos clubes (erro da página)"),
        ("2009/10", "arg3-2010", (571, 572, 573, 574), "a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da "
                                                       "rodada 40, com os mesmos clubes (provável 27/03; erro da página)"),
        ("2009/10", "arg3-2010", (576, 577, 578, 579), "a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera "
                                                       "da rodada 40, com os mesmos clubes (provável 28/03; erro da página)")):
    for _n in _ns:
        assert (_t, f"{_pg}:{_n}") not in CORRIGE
        CORRIGE[(_t, f"{_pg}:{_n}")] = {"obs": f"sem data: {_txt} (ARG3-020)", "motivo": f"sem data: {_txt} (ARG3-020)"}
EXTRAS: dict[str, list[dict]] = {}
# tabelas da página que não são classificação da edição: (página, linha da tabela) -> motivo
TABELAS_FORA: dict[tuple[str, int], str] = {
    ("arg3-06", 15): "tabela parcial no alto da página (32 dos 34 jogos); a final é a da linha 794",
}   # jogos que a página traz em texto corrido (à mão, com a fonte)
EXPLICACOES: dict[str, list[str]] = {
    "2005/06": ["1ª fase em duas zonas com rodadas interzonais: as tabelas das zonas (11 clubes, 20 jogos entre eles) contam "
                "também os 2 jogos interzonais de cada clube; por isso as linhas delas têm 2 jogos a mais que os jogos da zona. "
                "A tabela do alto da página (32 jogos) é parcial e fica fora (a final, com os 34, fecha).",
                "ARG3-015 (23/12/2026): o grupo de cada jogo da 1ª fase sai da zona dos dois clubes (os títulos \"Zone B [Aug "
                "20]\", com a data, não eram lidos, e os jogos ficavam no grupo de cima); a 2ª fase (turno único contra os 11 "
                "da outra zona) fica sem grupo (antes, toda no grupo B).",
                "ARG3-011: San Telmo x Talleres (11/02/2006) não foi jogado e o tribunal deu derrota aos dois (\"awarded 0-1 "
                "against both\"): o jogo fica sem placar, e os números da fase regular na classificação vêm da tabela final "
                "publicada (34 jogos, com as duas derrotas), mais os do Reducido."],
    "2004/05": ["ARG3-001 (23/12/2026): a página da RSSSF e a Wikipédia es não trazem os jogos do Apertura e do Clausura; as "
                "três tabelas da página (Apertura, Clausura e \"Total\") não eram lidas (a posição vem sem ponto)."],
    "2019/20": ["D-154 (23/12/2026, ARG3-006 e ARG3-007): só o Apertura e o Clausura interrompido; o Torneo Transición é a "
                "edição 2020. Antes, numa edição de 2019 a 2021, o leitor punha o Clausura (jan-mar/2020) em 2021 e o "
                "Transición de dezembro de 2020 em 2019."],
}


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "19.Deportivo Español           21  5  5 10 24-32 20":
        "arg3-04:34: V+E+D (5+5+10 = 20) diferente de J (21) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "1.Sportivo Italiano                   40  19 19  4  48-30  74  Promoted":
        "arg3-09:16: V+E+D (19+19+4 = 42) diferente de J (40) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "3. Nueva Chicago                    30  16  16   4  40  25  36  [Qualified Torneo Zonal Noroeste]":
        "arg3-88:34: V+E+D (16+16+4 = 36) diferente de J (30) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
}
