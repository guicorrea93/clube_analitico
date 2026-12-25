"""Correções e explicações da coleta da 1ª divisão das Ilhas Cayman, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido ou só na tabela de confrontos (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo) ou lista.
- NOTAS_LINHA: observação de uma linha da classificação: (temporada, clube) -> nota.
- ORDEM_DESEMPATE: desempate que decide a posição de dois clubes: temporada -> [(vencedor, perdedor, nota)].
- MEIO_TEMPORADA: de onde vêm a posição e os números da classificação quando a tabela não é a final (observação da edição).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # (1970/71: os dois empates Scotia x Police, que entravam aqui à mão como 2-2, agora vêm do leitor comum como "emp"; o
    # 2-2 da tabela de confrontos vai pelo CORRIGE, para não ficar uma linha a mais por jogo: revisão de 24/12)
}
_DRW_1971 = ("a página dá só \"drw\" (empate); o 2-2 vem da tabela de confrontos (\"2?2\") e da nota (os dois empates "
             "somaram 4-4)")
_COLUNA = "o fim da nota do jogo de cima, na coluna da direita, grudava neste jogo"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("cayman71", 158): ("scoreline of 4-4; possibly both matches finished", "", _COLUNA),
    ("cayman71", 159): ("2-2, or the match was played once and counted twice]", "", _COLUNA),
    ("cayman93", 141): ("insultation of referee by Bodden Town player]", "", _COLUNA),
    ("cayman2010", 168): ("Tigers used ineligible players]", "", _COLUNA),
    ("cayman2017", 101): ("Cayman Athletic refused to leave the playing area]", "", _COLUNA),
    ("cayman2019", 58): ("sent off following a fight]", "", _COLUNA),
    ("cayman2020", 123): ("by a Bodden Town player; result stood]", "", _COLUNA),
    # (varredura do revisor, 22/12) blocos sem data certa que davam a data de cima (ou o 1º dia do intervalo) a todos os
    # jogos: clubes com dois jogos no mesmo dia; viram "[date unknown]", como na grn-1 ("[Jul 11-13]")
    ("cayman72", 119): ("[Nov 27,28]", "[date unknown]", "jogos de dois dias (27 ou 28/11): o The Aliens jogou nos dois"),
    ("cayman72", 129): ("[Dec 18,19]", "[date unknown]", "jogos de dois dias (18 ou 19/12): o Cable & Wireless jogou nos dois"),
    ("cayman72", 139): ("[Jan 8,9]", "[date unknown]", "jogos de dois dias (8 ou 9/01): Cable & Wireless e Police jogaram nos dois"),
    ("cayman74", 216): ("[w/o date]", "[date unknown]", "W.O. sem data (\"w/o date\"): não herda a data de cima"),
    ("cayman74", 231): ("[w/o date]", "[date unknown]", "W.O. sem data (\"w/o date\"): não herda a data de cima"),
    ("cayman86", 158): ("replayed May 10]", "", _COLUNA + " (a data de 23/03 não era lida e os jogos herdavam a de 12/03)"),
    ("cayman02", 255): ("[inferred, dates unknown]", "[date unknown]", "jogos remarcados sem data (\"dates unknown\"): não herdam "
                                                                       "a data da 22ª rodada"),
    ("cayman03", 21): ("[Mar 19-24; inferred; home/away unclear]", "[date unknown]",
                       "jogos de um intervalo de 6 dias (19 a 24/03): Sunset e Bodden Town jogaram duas vezes nele"),
    ("cayman04", 93): ("Week 12", "Week 12 [date unknown]", "rodada sem data: não herda a da 9ª rodada"),
    ("cayman04", 118): ("[Jan ?]", "[date unknown]", "data só com o mês e \"?\": não herda a da 15ª rodada"),
    ("cayman04", 129): ("[Feb ?]", "[date unknown]", "data só com o mês e \"?\": não herda a de 27/01"),
    ("cayman04", 133): ("Week 22", "Week 22 [date unknown]", "rodada sem data: não herda a de 27/01"),
    ("cayman04", 158): ("[Mar ?]", "[date unknown]", "data só com o mês e \"?\": não herda a de 07/03"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1970/71: os dois "Scotia drw Police" (rodadas 7 e 16): a tabela de confrontos dá "2?2" nos dois e a nota diz que somaram
    # 4-4; entram como 2-2, como a tabela conta (obs_extra vai para a observação do jogo)
    ("1970/71", "cayman71:90"): {"esp": "", "gm": 2, "gv": 2, "obs_extra": _DRW_1971,
                                 "motivo": "\"drw\" sem placar; 2-2 pela tabela de confrontos (\"2?2\") e pela nota (4-4 nos dois)"},
    ("1970/71", "cayman71:157"): {"esp": "", "gm": 2, "gv": 2, "obs_extra": _DRW_1971,
                                  "motivo": "\"drw\" sem placar; 2-2 pela tabela de confrontos (\"2?2\") e pela nota (4-4 nos dois)"},
    # 1970/71: o W.O. dado ao The Braves contra o George Town Wanderers também foi anulado com os outros jogos dele
    ("1970/71", "cayman71:133"): {"esp": "anulado", "motivo": "o George Town Wanderers desistiu e todos os jogos dele foram "
                                                             "anulados (\"awarded 0-4, Wanderers forfeited; annulled\")"},
    # 2018/19: "Tigers awd North Side [awarded a 0-3 loss against both ...]": derrota para os dois, sem vencedor
    ("2018/19", "cayman2019:56"): {"esp": "awd", "gm": None, "gv": None,
                                   "motivo": "derrota por 0-3 dada aos dois clubes (\"awarded a 0-3 loss against both\"; a briga "
                                             "com 10 expulsões): sem vencedor; a tabela conta a derrota para os dois"},
    # 2005/06: os 3 jogos de 05/02 depois da final, que a página diz não serem da liga ("apparently not part of the league")
    ("2005/06", "cayman06:191"): {"descartar": True, "motivo": "jogo depois da final que a página diz não ser da liga"},
    ("2005/06", "cayman06:192"): {"descartar": True, "motivo": "jogo depois da final que a página diz não ser da liga"},
    ("2005/06", "cayman06:193"): {"descartar": True, "motivo": "jogo depois da final que a página diz não ser da liga"},
    # 2006/07: o WD United foi expulso e "all their results were annulled": dois jogos dele vêm sem a marca "[annulled]"
    ("2006/07", "cayman07:24"): {"esp": "anulado", "motivo": "o WD United foi expulso em 16/03 e todos os jogos dele foram "
                                                            "anulados (\"w/o ... [annulled]\")"},
    ("2006/07", "cayman07:101"): {"esp": "anulado", "motivo": "o WD United foi expulso em 16/03 e todos os jogos dele foram "
                                                             "anulados (\"all their results were annulled\"); a página não "
                                                             "marca este"},
    # 1993/94: "West Bay United 9-0 Soweto United" (21/09) está na 1ª divisão e também na "Division Two", na mesma data: é da 2ª
    ("1993/94", "cayman94:42"): {"descartar": True, "motivo": "jogo da 2ª divisão (\"National League Division Two\", 21/09, "
                                                             "o mesmo placar): West Bay United e Soweto United não estão nas "
                                                             "tabelas da 1ª"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2001/02", "cayman02:24"): "campanha do East End FC até desistir (\"record\"): os jogos dele foram anulados",
    ("2001/02", "cayman02:276"): "campanha do East End FC até desistir (\"record\"): os jogos dele foram anulados",
    # 2006/07: as tabelas das zonas em 26/02, ainda com o WD United (expulso em 16/03, jogos anulados); valem as de 03/04
    ("2006/07", "cayman07:153"): "tabela da zona leste em 26/02, do meio da temporada (vale a de 03/04)",
    ("2006/07", "cayman07:163"): "tabela da zona oeste em 26/02, do meio da temporada e ainda com o WD United, expulso em 16/03 "
                                 "(vale a de 03/04)",
}
_INC = ("fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, \" - \") e "
        "tabelas de outros momentos; a classificação é a tabela mais completa da página")
_TOPO = "; o topo da tabela final (\"Top Final Table\") vai por cima, na ordem da página"
EXPLICACOES: dict[str, list[str]] = {
    "1970/71": ["a 1ª temporada da liga da CIFA (fundada em agosto de 1970)",
                "o George Town Wanderers desistiu na 14ª rodada e todos os jogos dele foram anulados (\"[annulled]\"): ficam "
                "nos jogos, sem valer, e fora da classificação",
                "os dois empates Scotia x Police vêm sem placar (\"drw\"); a nota da página diz que somaram 4-4 e a tabela de "
                "confrontos dá \"2?2\" nos dois: entram como 2-2 (CORRIGE nos dois jogos lidos, uma linha por jogo), e a tabela fecha",
                "os 4-0 \"probably awarded\" (provavelmente pontos dados, a página não confirma) ficam como placar, como a tabela "
                "conta; a tabela de confrontos (que repete os jogos) sai da leitura",
                "Royal Eagles é o Hadsphaltic Eagles (o mesmo clube: Royal Eagles, Eagles United, Hadsphaltic Eagles)"],
    "1971/72": ["o The Braves e o West Bay United desistiram e os jogos deles foram anulados (ficam nos jogos, sem valer, e fora "
                "da classificação), como o \"Extra Match\" de 16/10; Royal Eagles virou Eagles United no fim de setembro"],
    "1972/73": ["Lions x Juventus (o returno) nunca foi jogado e foi anulado: os dois ficam com 13 jogos, como na tabela; West "
                "Bay Lions jogou como Fiat Lions; o The Cosmos desistiu (sem jogos que contem); a \"Division 'B'\" da página "
                "é a 2ª divisão e fica de fora"],
    "1973/74": ["dois clubes com dois times na liga: By-Rite Stars 'A' e 'B', Lions 'A' e 'B'; o 'A' é o próprio clube "
                "(By-Rite Stars, West Bay Lions) e o 'B' fica à parte (By-Rite Stars B, West Bay Lions B)",
                "a página corrige os gols da tabela publicada no jornal (Saprissa, Lions 'B', East End): fica a tabela da página, "
                "que fecha com os jogos"],
    "1974/75": [_INC + _TOPO, "By-Rite Stars jogou como Benfica (o mesmo clube)"],
    "1975/76": [_INC + _TOPO, "By-Rite Stars jogou como Benfica (o mesmo clube); o Ajax desistiu e os jogos que faltavam "
                "foram dados aos adversários"],
    "1976/77": [_INC + "; a ordem final (\"Final Standings\", com os pontos de alguns) vai por cima"],
    "1977/78": [_INC],
    "1978/79": [_INC + _TOPO,
                "depois do 1º turno a liga se dividiu em duas metades de seis (\"Division One\", que disputou o título, e "
                "\"Division Two\"), com os pontos do 1º turno: aqui as duas são fases da edição (\"Fase final\" e \"Grupo do "
                "rebaixamento\"); Innkeepers jogou como Holiday Inn Strikers e Mariculture virou Cayman Turtle Farm",
                "Woods United (de Spot Bay, em Cayman Brac) campeão pela média de gols (\"goal average\"), empatado em pontos com o CNB"],
    "1979/80": [_INC + _TOPO + " (com os números dos três primeiros)",
                "o Woods United desistiu e os jogos que faltavam foram dados aos adversários (4-0)"],
    "1980/81": [_INC + " (as tabelas da página são de outubro e novembro)"],
    "1981/82": [_INC + _TOPO, "o Barclays Eagles e o NETFA foram expulsos no meio da temporada (os jogos deles valeram)"],
    "1983/84": [_INC + _TOPO, "\"Bodden Town Nissan\" é o Nissan United (presumido pelo patrocinador)"],
    "1984/85": ["fonte de jornal: a página tem 52 jogos e só o topo da tabela final (\"Top Final Table\": o campeão com a "
                "campanha, o 2º e o 3º só com a posição); a classificação fica só com esses três (os outros clubes não estão "
                "em tabela nenhuma da página)"],
    "1985/86": [_INC + " (\"Reported Final Table\")"],
    "1987": [_INC + " (a tabela final, com 3 pontos por vitória: SR Strikers 7-4-1, 25 pontos)",
             "nominalmente a temporada 1986/87, mas começou em janeiro de 1987: \"1987\", como na lista",
             "os desempates do 2º e do 5º lugar não foram jogados (\"teams did not show\"); Innkeepers jogou como DJ Lions"],
    "1988": ["temporada curta (começou em janeiro de 1988): dois grupos de quatro e mata-mata com os dois primeiros de cada; "
             "Ramoon's Rangers campeão na final contra o Police (3-1 na prorrogação)"],
    "1988/89": [_INC + _TOPO, "o CNB está na tabela sem a campanha (\"no record given\") e fica fora da classificação; o "
                "McAlpine desistiu antes da temporada"],
    "1989/90": [_INC + "; o quadrangular final (\"Final Four\") dá a ordem dos quatro primeiros, com os números da tabela "
                "da fase de liga (19/01)",
                "o empate Scholars x Strikers do quadrangular vem sem placar (\"drw\") e entra como empate sem placar "
                "conhecido (a tabela do quadrangular também não tem os gols dele: \"missing goals match Apr 29\"); o desempate "
                "do rebaixamento (Boca Juniors 3-2 Nissan United) é entre clubes da 1ª divisão e entra como fase",
                "Boca Juniors 7º e Nissan United 8º pelo desempate do rebaixamento (\"Nissan and Boca (tied for seventh) play "
                "off against eighth place and relegation\"; Boca 3-2, 06/06), com os números da tabela de 19/01 (CAY1-005)",
                "o Soweto United, 9º, caiu (\"Soweto (ninth) relegated\"); o Nissan United perdeu o desempate mas ficou na 1ª "
                "(\"relegated but reprieved\")"],
    "1990/91": [_INC + _TOPO + " (tabela da metade do campeonato, 27/12)"],
    "1991/92": [_INC + " (a tabela final)"],
    "1992/93": [_INC + " (a tabela de 25/01, já com o campeão); o Boca Juniors desistiu"],
    "1993/94": [_INC + _TOPO + " (tabela da metade do campeonato, 20/10)",
                "o West Bay United 9-0 Soweto United de 21/09, listado também na 1ª divisão, é da 2ª (está na \"Division "
                "Two\", na mesma data, e os dois não estão nas tabelas da 1ª): fica de fora"],
    "1994/95": [_INC + " (a tabela final; a partir daqui 3 pontos por vitória)"],
    "1995/96": [_INC + " (\"Reported Table\" de 05/03, com saldo total +1)"],
    "1996/97": [_INC + " (tabela de 17/03); o Strikers e o Yobbo Rangers se fundiram no George Town SC antes da temporada"],
    "1997/98": [_INC + " (a tabela final)", "o empate ia aos pênaltis, com um ponto a mais para quem ganhava (a tabela dá "
                "\"2/0\" nos empates: aqui a soma)"],
    "1998/99": [_INC + " (faltam 4 jogos e há placares que não fecham com a tabela final)",
                "o empate ia aos pênaltis, com um ponto a mais para quem ganhava"],
    "1999/00": [_INC + " (a tabela final da fase regular)",
                "o quadrangular final (\"Playoff Stage\") tem só o último jogo (Western Union 0-0 Scholars, Western Union nos "
                "pênaltis); o empate ia aos pênaltis, com um ponto a mais para quem ganhava"],
    "2000/01": ["a página tem só a tabela final e um jogo (Scholars 4-2 Bodden Town)"],
    "2001/02": ["o East End FC desistiu depois de 15 jogos e todos os jogos dele foram anulados: ficam nos jogos, sem valer, e "
                "fora da classificação (a campanha dele fica fora da conferência)",
                "nas semifinais os pontos foram dados ao Future (o Scholars usou jogador irregular) e o Scholars não foi ao "
                "desempate (\"Semifinal Playoff\", dado ao Future); George Town SC campeão na final"],
    "2002/03": ["a página não tem a tabela final: só a 23ª semana, as tabelas das zonas em 24/03 e o mata-mata; a "
                "classificação vai pela fase alcançada e, dentro dela, pelas tabelas das zonas"],
    "2003/04": [_INC + " (as tabelas finais das zonas); a classificação vai pela fase alcançada (semifinais e final)"],
    "2004/05": [_INC + " (as tabelas das zonas; temporada adiada pelo furacão Ivan); a classificação vai pela fase "
                "alcançada; Western Union campeão nos pênaltis"],
    "2005/06": [_INC + " (as tabelas finais das zonas); a classificação vai pela fase alcançada",
                "os três jogos de 05/02 listados depois da final ficam de fora: a página diz que não são da liga",
                "Western Union jogou como Money Express"],
    "2006/07": [_INC + " (as tabelas das zonas em 03/04); a classificação vai pela fase alcançada",
                "o WD United (ex-Money Express, ex-Western Union) foi expulso em 16/03 e todos os jogos dele foram anulados: "
                "fica fora da classificação; as tabelas de 26/02 (ainda com ele) ficam de fora",
                "Scholars campeão na final, 2-2 e 6-5 nos pênaltis"],
    "2007/08": [_INC + " (a tabela de 23/05, a de 08/05 completada pela página com os jogos seguintes)"],
    "2009/10": ["Elite x Roma foi abandonado (briga) e jogado de novo (1-0): fica o 2º jogo"],
    "2011/12": ["a página tem só a tabela final (nenhum jogo da 1ª divisão): os 84 jogos vêm do ogol (CAY1-007, regra da "
                "D-78/D-139) e a tabela da RSSSF é a classificação; ela diverge dos jogos nos gols de três clubes (abaixo)"],
    "2015/16": ["Scholars x Sunset foi abandonado (chuva) e jogado de novo (4-0): fica o 2º jogo"],
    "2017/18": ["a 1ª e a 2ª divisão juntas num turno único de 14 clubes (13 jogos cada)"],
    "2018/19": ["Tigers x North Side (04/11/2018) foi abandonado depois de uma briga (10 expulsos) e a derrota por 0-3 foi "
                "dada aos dois (\"awarded a 0-3 loss against both\"): o jogo fica sem vencedor e a tabela da página, que conta "
                "a derrota para os dois, é a classificação (por isso a tabela diverge em um jogo para os dois clubes)"],
    "2019/20": ["parou em março pela covid-19 e terminou em agosto de 2020 (a 11ª rodada)"],
    "2022": [_INC + " (a tabela final)", "\"2022\" no lugar da 2021/22, como na lista (temporada de janeiro a maio)"],
    "2022/23": [_INC + " (a tabela final)"],
    "2023/24": ["Elite x Academy foi abandonado no intervalo (tiroteio) e jogado de novo (2-1): fica o 2º jogo"],
    "2024/25": ["a página tem só a tabela final (nenhum jogo); o Alliance desistiu no meio da temporada e o Cayman Brac e o "
                "Roma United, da 2ª divisão, foram chamados para a 1ª"],
    "2025/26": ["campeão o Elite SC, um ponto à frente do Academy"],
}
# (1989/90 Soweto United, 1990/91 Hadsphaltic Eagles e Ramoon's Rangers, 2013/14 Academy SC: o leitor comum já lê as notas
# da página desde 24/12, CAY1-001 a CAY1-003; nada a pôr aqui)
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo) ou [(nome, motivo), ...]
# (CAY1-004; regra do 56be6d25: rebaixamento desfeito não marca; precedente D-140)
NAO_REBAIXADOS: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2008/09": ("Roma United", "a página de 2009/10 diz \"Roma FC enter instead of Latinos FC as the latter failed to meet "
                               "certain requirements of the football association\" (cayman2010): jogou a 1ª divisão de 2009/10"),
    "2016/17": ("Cayman Athletic SC", "a página diz \"later Cayman Brac were promoted (along with all other second level "
                                      "clubs and relegated Cayman Athletic) as the top level was extended to 14 clubs\" "
                                      "(cayman2017): jogou a 1ª divisão de 2017/18"),
}
# observação na linha da classificação: (temporada, clube) -> nota (CAY1-004: rebaixado pela tabela da página, que joga a 1ª
# divisão da temporada seguinte sem a página dizer por quê)
NOTAS_LINHA: dict[tuple[str, str], str] = {
    ("1991/92", "East End United"): "joga a 1ª divisão de 1992/93 (a página marca \"Relegated\" e não explica: a liga "
                                    "seguinte tem os mesmos 8 clubes, sem o Hurlstone FC e com o Bodden Town)",
    ("2000/01", "Sunset FC"): "joga a 1ª divisão de 2001/02 (liga ampliada: de 8 para 13 clubes, em duas zonas)",
    ("2023/24", "Future SC"): "joga a 1ª divisão de 2024/25 (liga ampliada: de 8 para 10 clubes, com Tigers, East End e "
                              "Sunset promovidos)",
}
# desempate que decide a posição de dois clubes com os mesmos pontos (D-02, plano 2.2): temporada -> [(vencedor, perdedor,
# nota)]; o vencedor fica logo acima do perdedor
ORDEM_DESEMPATE: dict[str, list[tuple[str, str, str]]] = {
    # CAY1-005: "Nissan and Boca (tied for seventh) play off against eighth place and relegation"; Boca 3-2 Nissan (06/06/1990)
    "1989/90": [("Boca Juniors (Ilhas Cayman)", "Nissan United",
                 "7º e 8º pelo desempate do rebaixamento (Boca Juniors 3-2 Nissan United, 06/06/1990); os números são da "
                 "tabela de 19/01")],
}
# CAY1-006: de onde vêm a posição e os números da classificação nas edições com parte dos jogos em que a tabela não é a
# final (vai para a observação da edição, depois de "classificação: ")
MEIO_TEMPORADA: dict[str, str] = {
    "1974/75": "a posição dos 2 primeiros é a do topo da tabela final (\"Top Final Table\"); os números de todos e a ordem dos "
               "outros são da tabela de 04/11/1974, do meio da temporada (4 a 7 jogos por clube)",
    "1975/76": "a posição dos 2 primeiros é a do topo da tabela final (\"Top Final Table\"); os números de todos e a ordem dos "
               "outros são da tabela de 11/03/1976, de antes do fim (13 a 18 jogos por clube)",
    "1976/77": "a posição é a da ordem final da página (\"Final Standings\"); os números são da tabela de 22/02/1977, de "
               "antes do fim (11 a 13 jogos por clube)",
    "1977/78": "a posição e os números são da tabela da metade do campeonato (\"Halfway Table\", 21/02/1978; 11 jogos por "
               "clube); a página não tem a tabela final",
    "1978/79": "a posição dos 2 primeiros é a do topo da tabela final (\"Top Final Table\"); os números de todos e a ordem dos "
               "outros são da tabela da divisão da liga em duas, depois do 1º turno (\"Table at split\", 11 jogos por clube)",
    "1979/80": "os 3 primeiros com a posição e os números do topo da tabela final (\"Top Final Table\"); os outros 7 com a "
               "ordem e os números da tabela de 11/03/1980, de antes do fim (13 a 18 jogos por clube)",
    "1980/81": "a posição e os números são da tabela de 11/11/1980, do começo do campeonato (2 a 5 jogos por clube); a "
               "página não tem a tabela final",
    "1981/82": "a posição dos 4 primeiros é a do topo da tabela final (\"Top Final Table\"); os números de todos e a ordem dos "
               "outros são da tabela de 25/11/1981, do meio da temporada (5 a 7 jogos por clube)",
    "1983/84": "a posição dos 2 primeiros é a do topo da tabela final (\"Top Final Table\"); os números de todos e a ordem dos "
               "outros são da tabela de 13/02/1984, do meio da temporada (7 a 9 jogos por clube)",
    "1984/85": "só os 3 primeiros têm posição (o topo da tabela final, \"Top Final Table\": o campeão com a campanha, o 2º e "
               "o 3º só com a posição); os outros 10 clubes jogaram (estão nos jogos) e ficam fora da classificação (D-38)",
    "1988/89": "a posição dos 2 primeiros é a do topo da tabela final (\"Top Final Table\"); os números de todos e a ordem dos "
               "outros são da tabela de 17/02/1989, do meio da temporada (7 a 9 jogos por clube)",
    "1989/90": "a posição dos 4 primeiros é a do quadrangular final (\"Final Four\"); a dos outros, a da tabela de 19/01/1990, "
               "do meio da fase de liga (4 a 7 jogos por clube), de onde são os números de todos; 7º e 8º pelo desempate do "
               "rebaixamento",
    "1990/91": "a posição dos 3 primeiros é a do topo da tabela final (\"Top Final Table\"); os números de todos e a ordem dos "
               "outros são da tabela da metade do campeonato (\"Reported Halfway Table\", 27/12/1990; 7 jogos por clube): por "
               "isso o campeão CNB aparece com 9 pontos, atrás de dois clubes com 10",
    "1992/93": "a posição e os números são da tabela de 25/01/1993 (11 a 12 jogos por clube), que já dá o campeão; a página "
               "não tem a tabela final",
    "1993/94": "a posição dos 2 primeiros é a do topo da tabela final (\"Top Final Table\"); os números de todos e a ordem dos "
               "outros são da tabela da metade do campeonato (\"Halfway Table\", 20/10/1993; 6 jogos por clube)",
    "1995/96": "a posição e os números são da tabela de 05/03/1996 (\"Reported Table\"; 13 a 14 jogos por clube), a última "
               "da página, que não a dá como final",
    "1996/97": "a posição e os números são da tabela de 17/03/1997 (13 a 14 jogos por clube), a última da página, que não a "
               "dá como final",
    "2006/07": "a fase alcançada e, dentro dela, as tabelas das zonas de 03/04/2007 (16 a 18 jogos por clube), as últimas da "
               "página, que não as dá como finais",
    "2007/08": "a posição e os números são da tabela de 23/05/2008 (a de 08/05 completada pela página com os jogos seguintes; "
               "19 a 20 jogos por clube), que não é dada como final",
}
