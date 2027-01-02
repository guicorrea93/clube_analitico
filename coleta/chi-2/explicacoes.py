"""Correções e explicações da coleta da 2ª divisão chilena (chi-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

# CHI2-010 e CHI2-016 (25/12/2026): 2021, Cobreloa x San Marcos de Arica da rodada 17 (29/08/2021, Zorros del Desierto) está
# na página da Wikipédia com "# - #" (sem placar); a nota "Sanciones" da mesma página: "Cobreloa fue sancionado con un
# marcador de 0-3 frente a San Marcos de Arica, tras el fallo del Tribunal de Disciplina de la ANFP"
_SANCOES_21 = "Wikipédia em espanhol (Primera B de Chile 2021, seção \"Sanciones\")"
EXTRAS: dict[str, list[dict]] = {
    "2021": [{"mandante": "Cobreloa", "visitante": "San Marcos de Arica", "gm": None, "gv": None, "esp": "wo_v",
              "data": "2021-08-29", "fonte_id": "wikipedia:es_2021:2082",
              "obs": "rodada 17 (Zorros del Desierto); sem placar na página (\"# - #\"): o Tribunal de Disciplina da ANFP deu "
                     "o 0-3 ao San Marcos de Arica (" + _SANCOES_21 + ")"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("chile09", 2170): ("Dep.  Concepción", "Dep. Concepción", "espaço duplo no nome partia o visitante em \"Dep\""),
    # 25/12/2026 (a "Badminton 1971" do recado de 24/12): a rodada 25 de 1972 traz "Lister Rossel 1-1 Bádminton"; o Bádminton
    # de Curicó caiu em 1971 ("Relegated: Bádminton (Curicó)", chile71:890; ficha da es de 1971, "descendidos") e não está na
    # tabela de 1972; o clube que falta na rodada é o San Luis, e com o jogo a linha dele fecha com a tabela (39 jogos, 9
    # empates, 50-71)
    ("chile72", 673): ("Bádminton", "San Luis", "o Bádminton caiu em 1971 e não joga 1972; o San Luis é o clube que falta "
                                               "na rodada 25 e a linha dele na tabela fecha com o jogo"),
    # CHI2-023 (parte 3b, 25/12/2026): autores com erro de digitação da página (o leitor juntava o resto ao nome, sem minuto)
    ("chile02", 1366): ("Quintanilla 78-pen", "Quintanilla 78pen", "\"78-pen\": pênalti aos 78'"),
    ("chile02", 1756): ("Jirón 39pe,", "Jirón 39pen,", "\"39pe\": pênalti aos 39'"),
    ("chile03", 1938): ("[abandoned in 83';", "[abandoned in 83'; result stood]",
                        "o \"result stood]\" da linha de baixo (a dos autores) é o fim da nota do jogo"),
    ("chile03", 1939): ("Sergio Núñez 53]                   result stood]", "Sergio Núñez 53]",
                        "o \"result stood]\" vai para a nota do jogo (linha de cima)"),
    ("chile05", 1573): ("David Bascuñant 82pe]", "David Bascuñant 82pen]", "\"82pe\": pênalti aos 82'"),
    ("chile05", 1743): ("Leonardo Bascur 33)9]", "Leonardo Bascur]", "\"33)9\": minuto ilegível (33 ou 39), fica sem minuto"),
    ("chile05", 1836): ("[abandoned in 91'; score", "[abandoned in 91'; score stood]",
                        "o \"stood]\" da linha de baixo (a dos autores) é o fim da nota do jogo"),
    ("chile05", 1837): ("Cristián Vera 90]            stood]", "Cristián Vera 90]", "o \"stood]\" vai para a nota do jogo"),
    ("chile06", 1510): ("Héctor Pericás 26)]", "Héctor Pericás 26]", "parêntese que sobra"),
    ("chile06", 1901): ("Carlos Galdames 20)]", "Carlos Galdames 20]", "parêntese que sobra"),
    ("chile07", 1777): ("Marco González 86}", "Marco González 86]", "\"}\" no lugar do \"]\""),
    ("chile09", 1743): ("Carlos Escudero 34] ´", "Carlos Escudero 34]", "acento solto depois do colchete"),
    ("chile09", 2192): ("Pablo López   [38]", "Pablo López 38]", "colchete a mais antes do minuto"),
    ("chile2010", 1658): ("Marcelo Corrales 1 (40\")]", "Marcelo Corrales]",
                          "\"1 (40\\\")\": minuto ilegível (1 ou 40), fica sem minuto"),
    # RC5-620 (02/01/2027): 1967, rodada 25: a RSSSF põe o Antofagasta duas vezes ("Iberia 1-0 Antofagasta" e "Colchagua
    # 1-1 Antofagasta", linhas 674 e 676) e o Deportes Concepción nenhuma; o par Colchagua x Antofagasta já jogou nas rodadas
    # 10 e 23. Com o Concepción, a Final Table (chile67:691) fecha: Concepción 26 J 18-6-2 50:21 e Antofagasta 26 J 8-12-6
    # 30:30 (o Colchagua não muda: 26 J 8-6-12 39:45)
    ("chile67", 676): ("Colchagua               1-1 Antofagasta", "Colchagua               1-1 Concepción",
                       "clube trocado na rodada 25 (o Antofagasta aparece duas vezes, o Concepción nenhuma); com a troca a "
                       "Final Table da página fecha (RC5-620)"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # RC5-620 (02/01/2027): a nota do jogo trocado no CONSERTA_TEXTO (chile67:676)
    ("1967", "chile67:676"): {"obs": "a RSSSF escreve Colchagua 1-1 Antofagasta; a tabela da página fecha com o Deportes "
                                     "Concepción, que não joga na rodada 25 (o Antofagasta jogaria duas vezes) (RC5-620)",
                              "motivo": "Colchagua 1-1 Deportes Concepción (rodada 25): a RSSSF escreve Antofagasta; com o "
                                        "Concepción a Final Table fecha (RC5-620)"},
    # CHI2-016: o 0-3 do San Marcos contra o Barnechea (25/07/2021) é do tribunal; em campo, 2-1 (transfermarkt): D-59
    ("2021", "wiki-es_2021:1769"): {"gm": 2, "gv": 1, "esp": "wo_v",
                                    "motivo": "0-3 do Tribunal de Disciplina da ANFP (\"San Marcos de Arica fue sancionado con "
                                              "un marcador de 0-3 frente a Barnechea\", " + _SANCOES_21 + "); em campo 2-1 "
                                              "(transfermarkt)"},
    # CHI2-016 (parte 3b, 25/12/2026; D-59): jogos de mesa de 2023 e 2024 que a Wikipédia dá com o placar do tribunal
    ("2023", "wiki-es_2023:2678"): {"gm": 0, "gv": 0, "esp": "wo_v",
                                    "motivo": "0-3 do Tribunal de Disciplina da ANFP (05/10/2023: o La Serena escalou Henry "
                                              "Sanhueza, suspenso); em campo 0-0 (nota da Wikipédia em espanhol, Primera B de "
                                              "Chile 2023)"},
    **{("2024", f"wiki-es_2024:{n}"): {"gm": None, "gv": None, "esp": esp,
                                       "obs": f"não disputado (cancelado): o Tribunal Autónomo de Disciplina deu a vitória ao "
                                              f"{venc} (\"Barnechea es perdedor de este partido por el marcador de 3 - 0\")",
                                       "motivo": "cancelado; 0-3 do Tribunal Autónomo de Disciplina contra o Barnechea (nota "
                                                 "da Wikipédia em espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)"}
       for n, esp, venc in ((2170, "wo_v", "Deportes Recoleta"), (2228, "wo_m", "Rangers de Talca"),
                            (2288, "wo_v", "Deportes La Serena"))},
    ("2024", "wiki-es_2024:2896"): {"gm": None, "gv": None, "esp": "wo_v",
                                    "obs": "não disputado (falta de garantias de segurança): o Tribunal deu a vitória à "
                                           "Universidad de Concepción (\"Santiago Wanderers es perdedor de este partido por el "
                                           "marcador de 0 - 3\")",
                                    "motivo": "não disputado; 0-3 do tribunal contra o Santiago Wanderers (nota da Wikipédia em "
                                              "espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)"},
    # CHI2-017 (parte 3b): a Wikipédia dá La Serena 2-1 Santiago Morning (31/07/2024); a tabela da RSSSF (chile2024:793), a
    # da própria Wikipédia (es_2024, gf_SER=42, gc_SER=15) e o transfermarkt dão 1-0 (com o 2-1 as duas tabelas não fecham
    # por um gol de cada lado)
    ("2024", "wiki-es_2024:2217"): {"gm": 1, "gv": 0,
                                    "motivo": "1-0 pela tabela da RSSSF (chile2024:793), pela tabela da própria Wikipédia "
                                              "(Deportes La Serena 42-15, Santiago Morning 35-35) e pelo transfermarkt; a "
                                              "linha do jogo na Wikipédia dá 2-1"},
    # 2002 (o "Sixth Place Playoff" do grupo A, CHI2-024 da parte 3a): Deportes Melipilla x Deportes La Serena, empatados em
    # 6º (17 pontos), jogaram a vaga em 15/09 ("Sixth Place Playoff [Sep 15 in Viña del Mar; played with youth teams]",
    # chile02:1658): desempate, fora da tabela do grupo e da campanha
    ("2002", "chile02:1659"): {"fase": "Desempate do 6º lugar", "grupo": "", "rodada": None,
                               "motivo": "\"Sixth Place Playoff\" (chile02:1658), desempate entre os empatados em 6º do grupo A: "
                                         "fora da tabela do grupo (que fecha com os 14 jogos de cada um)"},
    # RC5-407 (30/12/2026; plano de coleta e D-229): "San Luis  awd  Dep. Copiapó S.A. [in Limache; awarded 0-3, originally
    # 2-0]" (chile09:1507-1508): com vencedor é "wo" (o "awd" sem gols é a derrota para os dois: o Copiapó ficava com 27
    # pontos, a página dá 30); o 2-0 de campo vai para a observação.
    # RC5-500 (30/12/2026): a página dá o placar oficial, 0-3, e a tabela dela o conta (Copiapó 27-54 gols, chile09; com o
    # 2-0 de campo, 24-56): é "awd" 0-3 (plano de coleta: "os gols são o placar oficial"), o 2-0 de campo na observação
    ("2009", "chile09:1519"): {"gm": 0, "gv": 3, "esp": "awd", "obs": "placar em campo 2-0",
                               "motivo": "vitória dada ao Deportes Copiapó, 0-3 (\"awarded 0-3, originally 2-0\", chile09; a "
                                         "tabela da página conta o 0-3: Copiapó 27-54) (RC5-407, RC5-500)"},
}
# CHI2-018 (parte 3b, 25/12/2026; D-75): artilheiro só onde a lista "Goleadores por torneo" da Wikipédia em espanhol (artigo
# "Liga de Ascenso de Chile", es_principal.txt) e a página da temporada da RSSSF dão o mesmo jogador com os mesmos gols. Nas
# outras temporadas a RSSSF não tem artilheiro (1952-1995: "list of topscorers" é a da 1ª divisão), dá só o de um torneio
# (2000, 2008, 2011, 2013 Transición) ou outro número (2009: Vildozo 26 x 27; 2010: Pereyra 17 x 19); 1997 e 1998 a es não tem.
# temporada -> (jogador, clube como na RSSSF, gols, página:linha da RSSSF)
ARTILHEIROS_D75: dict[str, tuple[str, str, int, str]] = {
    "1996": ("Sergio Salgado", "Cobresal", 27, "chile96:1153"),
    "1999": ("Marco Olea", "Prov. Osorno", 22, "chile99:1364"),
    "2001": ("Carlos Cáceres", "Antofagasta", 23, "chile01:1201"),
    "2002": ("Rodrigo Garrido", "Dep. La Serena", 25, "chile02:2192"),
    "2003": ("Claudio Videla", "O'Higgins", 23, "chile03:2132"),
    "2004": ("Claudio Videla", "O'Higgins", 18, "chile04:2362"),
    "2005": ("Esteban Paredes", "Stgo. Morning", 25, "chile05:2250"),
    "2006": ("Patricio Morales", "Lota Schwager", 18, "chile06:2063"),
    "2007": ("Mario Núñez", "P. Osorno", 19, "chile07:2175"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2020", "wiki-es_2020:2798"): "tabela da Wikipédia com vitórias, empates e derrotas zerados (a da RSSSF, chile2020, "
                                   "fecha com os jogos)",
}
_TAB = ("as linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página "
        "(ou de um jogo que falta nela); sem outra fonte com os jogos")
# RC5-391 (29/12/2026): "só o campeão" era de antes dos vices das Wikipédias (CHI2-020, D-199 B)
_SO_CAMPEAO = "Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes."
_VICE_WIKI = " Vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020)."
EXPLICACOES: dict[str, list[str]] = {
    **{t: [f"Serie B: {_SO_CAMPEAO} A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final."
           + _VICE_WIKI] for t in ("1935", "1936", "1937", "1938", "1940", "1941")},
    # D-199 B (23/12/2026): 1943-1948 com o nome "División de Ascenso"; 1946, 1950 e 1951 novas
    **{t: ["División de Ascenso: " + _SO_CAMPEAO + " A RSSSF chama o torneio de División de Honor Amateur; o nome é o das "
           "Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão."]
       for t in ("1943", "1944", "1945", "1948")},
    "1947": ["División de Ascenso: " + _SO_CAMPEAO + " A RSSSF chama o torneio de División de Honor Amateur; o nome é o das "
             "Wikipédias em espanhol e em inglês (D-199 B). Vice Walter Müller só pela lista da RSSSF (fonte única: as "
             "Wikipédias não dão o vice de 1947)."],
    "1946": ["División de Ascenso: campeão Fortín Mapocho pelos historiais das Wikipédias em espanhol e em inglês (a lista "
             "da RSSSF diz \"1946 not held\"); sem vice nem jogos nas fontes (D-199 B)."],
    "1949": [f"División de Honor Amateur: {_SO_CAMPEAO} Vice Maestranza Central pelas Wikipédias em espanhol e em inglês."],
    **{t: [f"División de Honor Amateur: campeão {c} e vice {v} pelos historiais das Wikipédias em espanhol (com nota de La "
           f"Nación) e em inglês (a lista da RSSSF diz \"1950-51 not held\"); sem jogos nas fontes (D-199 B)."]
       for t, c, v in (("1950", "Maestranza Central", "Rangers"), ("1951", "Thomas Bata (o Soinca Bata de Peñaflor)",
                                                                  "Maestranza Central"))},
    "1941": ["Serie B: o campeão é o Magallanes B (time reserva do Magallanes da 1ª): entra como \"Magallanes (reservas)\". "
             + _SO_CAMPEAO + _VICE_WIKI],
    "1954": ["Campeão O'Higgins Braden, clube à parte do O'Higgins (D-198 A, 23/12/2026): o O'Higgins de Rancagua nasceu em "
             "1955 da fusão do América com o O'Higgins Braden e não conta o título (Wikipédia es); a lista da RSSSF soma os "
             "dois (\"O'Higgins-Braden\")."],
    "1972": ["Rodada 25: \"Lister Rossel 1-1 Bádminton\" na RSSSF é o jogo do San Luis (o Bádminton caiu em 1971 e não joga "
             "1972; com o jogo a linha do San Luis fecha com a tabela): CONSERTA_TEXTO."],
    "2017 Transición": ["A final da Liguilla de Promoción (Unión La Calera x Santiago Wanderers, o último da 1ª divisão) "
                        "é a promoção contra a 1ª divisão: fase \"Desempate da promoção\", fora da campanha; o Wanderers sai "
                        "da classificação (CHI2-006). A semifinal (San Marcos de Arica x La Calera) é interna da 2ª e fica."],
    "1974": ["A lista de campeões da RSSSF dá o Everton; a página da temporada da própria RSSSF (chile74, \"Santiago Morning "
             "- Champions\" na tabela final) e a Wikipédia em espanhol (as duas finais, com a revista Estadio) dão o Santiago "
             "Morning, com o Everton de vice: fica o Santiago Morning."],
    **{t: ["De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o \"Campeonato de Apertura\" (torneio sem título, com bônus "
           "para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas "
           "tabelas (o ajuste vai para a classificação)."] for t in ("1969", "1970", "1971", "1979", "1980", "1981", "1982")},
    "1983": ["O Campeonato de Apertura e a copa curta entre clubes da 2ª divisão (linhas 1558-1645) ficam de fora; o trecho "
             "começa no Campeonato Oficial."],
    **{t: ["Só as tabelas da RSSSF (as páginas de 1984 a 1986 são as da Copa Chile; a \"Second Level Cup\" fica de fora)."]
       for t in ("1984", "1985", "1986")},
    **{t: ["A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas "
           "de acesso e de descenso."] for t in ("1987", "1988", "1989", "1990", "1991")},
    "1992": ["A RSSSF não tem a 2ª divisão de 1992 (nem tabela); a Wikipédia em espanhol também não tem os jogos. "
             "Só o campeão."],
    "1962": ["A \"Regional Zona Central (Fourth Level)\" da página (linha 703 em diante) fica de fora."],
    "1996": ["A Tercera División da página (linha 1177 em diante) fica de fora."],
    "1998": ["A Tercera División da página (linha 1002 em diante) fica de fora."],
    "2000": ["O \"APERTURA\" (fase de grupos) e o \"NACIONAL\" (o campeonato de 30 rodadas) estão juntos na página: o "
             "Apertura vira fase (\"Apertura\")."],
    "2009": ["Apertura e Clausura com a etapa regional (zonas Norte e Sul) e a nacional: a tabela de cada torneio inteiro é "
             "conferida com as duas etapas. " + _TAB + "."],
    "2012": ["A RSSSF e a Wikipédia em espanhol só têm as tabelas e as fases finais da Primera B de 2012."],
    "2013/14": ["A RSSSF e a Wikipédia em espanhol só têm as tabelas e a liguilla do 2º acesso."],
    "2015/16": ["Os jogos são os da Wikipédia em espanhol (primeira e segunda rodada e a liguilla pós-temporada); da RSSSF "
                "ficam as tabelas e os jogos que a Wikipédia não traz (o mesmo jogo com outro nome de fase sai)."],
    "2020": ["A tabela da Wikipédia em espanhol (linha 2798) vem com vitórias, empates e derrotas zerados: fica fora da "
             "conferência; a da RSSSF fecha com os jogos."],
    "2021": ["Os jogos são os da Wikipédia em espanhol; a tabela da RSSSF difere em gols de alguns clubes (sem outra fonte "
             "com os jogos).",
             "San Marcos de Arica (CHI2-010, CHI2-016): o Tribunal de Disciplina da ANFP tirou 23 pontos (caso Zederick Vega, "
             "jogador mal inscrito em 12 jogos) e deu 0-3 ao Barnechea (em campo 2-1, 25/07); o Cobreloa x San Marcos da "
             "rodada 17 (\"# - #\" na página) foi dado 0-3 ao San Marcos. Com isso a campanha dá os 16 pontos das tabelas da "
             "RSSSF e da Wikipédia (" + _SANCOES_21 + "). O \"[-1]\" da RSSSF no San Marcos sai (é a outra forma de chegar aos "
             "16); o do Cobreloa fica (marca explícita da RSSSF; a Wikipédia não tem punição do Cobreloa).",
             "A promoção Deportes Copiapó x Huachipato (22 e 26/01/2022, seção \"Promoción\") é contra o 15º da 1ª divisão: "
             "fase \"Desempate da promoção (contra a 1ª divisão)\", fora da campanha (CHI2-006)."],
}
# (1967 saiu em 02/01/2027: a tabela fecha desde o RC5-620)
for _t in ("1952", "1957", "1958", "1960", "1961", "1968", "1970", "1972", "1973", "1975", "1977", "1978", "1979",
           "1980", "1981", "1982", "1983", "1996", "1997 Apertura", "1997 Clausura", "2002", "2003", "2004", "2005", "2008",
           "2010", "2024"):
    EXPLICACOES.setdefault(_t, []).append(_TAB[0].upper() + _TAB[1:] + ".")


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "3.Deportes Ovalle            6   2  3  2  10-10   8":
        "chile05:1422: V+E+D (2+3+2 = 7) diferente de J (6) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "3.Trasandino           14  7  2  6  26-20  16  (Los Andes) - Classified":
        "chile74:1054: V+E+D (7+2+6 = 15) diferente de J (14) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "3.Ñublense             14  5  6  4  14-13  16  (Chillán) - Classified":
        "chile74:1064: V+E+D (5+6+4 = 15) diferente de J (14) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "19.Malleco Unido        42 12  9 20  49-69  0  33  (Angol)":
        "chile81:914: V+E+D (12+9+20 = 41) diferente de J (42) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "6.Regional Atacama      10           12-16  31  [24]":
        "chile89:186: linha de tabela sem as colunas V-E-D (só J, gols e pontos): formato que o leitor não lê",
    "2.Regional Atacama      18           30-22  22":
        "chile91:750: linha de tabela sem as colunas V-E-D (só J, gols e pontos): formato que o leitor não lê",
    "3.Deportes Iquique      18           34-30  22":
        "chile91:751: linha de tabela sem as colunas V-E-D (só J, gols e pontos): formato que o leitor não lê",
    "3.Soinca Bata           18           21-14  22  Promotion Playoff":
        "chile91:780: linha de tabela sem as colunas V-E-D (só J, gols e pontos): formato que o leitor não lê",
    "7.Antofagasta               28 12  9  9 36-34 48  [ 5]":
        "chile99:1016: V+E+D (12+9+9 = 30) diferente de J (28) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
}

# CHI2-003 (24/12/2026): com 1984-1986 lidos como trechos (as duas zonas, as liguillas e as finais), a tabela da Zona Norte
# de 1985 entra no leitor
LINHAS_NAO_LIDAS.update({
    "5.Santiago Wanderers     18           23-19  18  Qualified":
        "chilecup85:128: a página não traz V, E e D do Santiago Wanderers na Zona Norte de 1985 (só J 18, gols 23-19 e 18 "
        "pontos; sem como saber a divisão): a linha fica fora da tabela; o clube entra pela Liguilla Ascenso Norte",
})

# parte 3b do parecer de 23/12/2026 (25/12/2026): o que se soma ao relatório de cada edição
for _t, _x in {
    "1975": ["CHI2-018 (D-75): o artilheiro da ficha da Wikipédia em espanhol (Jaime Fonseca, 24) saiu: fonte única (a "
             "RSSSF não tem o artilheiro da 2ª divisão de 1975)."],
    "2002": ["CHI2-023: autores com erro de digitação da página (\"78-pen\", \"39pe\") corrigidos no texto (CONSERTA_TEXTO).",
             "O \"Sixth Place Playoff\" do grupo A (Deportes Melipilla 2-1 Deportes La Serena, 15/09, em Viña del Mar, com "
             "juvenis; chile02:1658) é desempate do 6º lugar: sai da tabela do grupo e da campanha."],
    "2014/15": ["CHI2-025: as datas dos jogos da fase regular vêm do anexo da Wikipédia em espanhol (\"Anexo:Primera B de "
                "Chile 2014-2015 - Resultados de la Fase Regular\", es_2014-15-resultados.txt), pelo mesmo mandante, "
                "visitante e placar.",
                "CHI2-025 (reconferência de 29/12/2026): os 3 jogos da Fecha 23 que o anexo data de \"18 de enero de 2014\" "
                "(Curicó Unido 0-1 Rangers, Santiago Morning 1-3 Deportes Temuco e San Luis 1-2 Everton; linhas 2288, 2318 "
                "e 2333) ficam com 18/01/2015 e uma nota: o ano é erro de digitação, os outros jogos da rodada são de 17 e "
                "18/01/2015."],
    "2015/16": ["CHI2-026: as liguillas pós-temporada da Wikipédia em espanhol são do Apertura (\"primera rueda\") e do "
                "Clausura (\"segunda rueda\"): \"Apertura: Semifinal/Final\" e \"Clausura: Semifinal/Final\"; a \"Final de la "
                "Liguilla por el 2º Ascenso\" (Everton x Deportes Puerto Montt) é a \"Final da promoção\"."],
    "2017 Transición": ["CHI2-025: os pênaltis da volta da final da promoção (Santiago Wanderers 0-1 Unión La Calera, 4-5) já "
                        "estavam no pacote desde a parte 1c (leitor comum da Wikipédia, {{small}})."],
    "2023": ["CHI2-016: La Serena x Deportes Iquique (23/09) foi 0-0 em campo; o Tribunal de Disciplina deu o 0-3 ao Iquique "
             "(La Serena escalou um suspenso): sem gols, pontos para o Iquique (D-59).",
             "CHI2-017: Deportes Puerto Montt 0-0 Cobreloa e San Luis 1-0 Deportes Temuco (06/03) ficam: a tabela da RSSSF "
             "(chile2023) fecha com os dois placares da Wikipédia; o transfermarkt (1-2 e 0-3) fica sozinho."],
    "2024": ["CHI2-016: os três jogos cancelados do Barnechea (com Recoleta, Rangers e La Serena) e Santiago Wanderers x "
             "Universidad de Concepción (não disputado) são decisão do tribunal: W.O. sem gols (D-59), com a nota.",
             "CHI2-017: La Serena x Santiago Morning (31/07) é 1-0 (tabela da RSSSF, tabela da Wikipédia e transfermarkt), "
             "não 2-1 como a linha do jogo na Wikipédia."],
    **{t: ["CHI2-023: autores com erro de digitação da página (colchete, parêntese ou \"pe\" a mais) corrigidos no texto "
           "(CONSERTA_TEXTO); \"result stood\" vai para a nota do jogo."] for t in ("2003", "2005", "2006", "2007", "2009",
                                                                                   "2010")},
}.items():
    EXPLICACOES.setdefault(_t, []).extend(_x)
