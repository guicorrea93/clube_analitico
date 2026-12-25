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
}
CORRIGE: dict[tuple[str, str], dict] = {
    # CHI2-016: o 0-3 do San Marcos contra o Barnechea (25/07/2021) é do tribunal; em campo, 2-1 (transfermarkt): D-59
    ("2021", "wiki-es_2021:1769"): {"gm": 2, "gv": 1, "esp": "wo_v",
                                    "motivo": "0-3 do Tribunal de Disciplina da ANFP (\"San Marcos de Arica fue sancionado con "
                                              "un marcador de 0-3 frente a Barnechea\", " + _SANCOES_21 + "); em campo 2-1 "
                                              "(transfermarkt)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2020", "wiki-es_2020:2798"): "tabela da Wikipédia com vitórias, empates e derrotas zerados (a da RSSSF, chile2020, "
                                   "fecha com os jogos)",
}
_TAB = ("as linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página "
        "(ou de um jogo que falta nela); sem outra fonte com os jogos")
_SO_CAMPEAO = "Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes."
EXPLICACOES: dict[str, list[str]] = {
    **{t: [f"Serie B: {_SO_CAMPEAO} A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final."]
       for t in ("1935", "1936", "1937", "1938", "1940", "1941")},
    # D-199 B (23/12/2026): 1943-1948 com o nome "División de Ascenso"; 1946, 1950 e 1951 novas
    **{t: ["División de Ascenso: " + _SO_CAMPEAO + " A RSSSF chama o torneio de División de Honor Amateur; o nome é o das "
           "Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão."]
       for t in ("1943", "1944", "1945", "1947", "1948")},
    "1946": ["División de Ascenso: campeão Fortín Mapocho pelos historiais das Wikipédias em espanhol e em inglês (a lista "
             "da RSSSF diz \"1946 not held\"); sem vice nem jogos nas fontes (D-199 B)."],
    "1949": [f"División de Honor Amateur: {_SO_CAMPEAO} Vice Maestranza Central pelas Wikipédias em espanhol e em inglês."],
    **{t: [f"División de Honor Amateur: campeão {c} e vice {v} pelos historiais das Wikipédias em espanhol (com nota de La "
           f"Nación) e em inglês (a lista da RSSSF diz \"1950-51 not held\"); sem jogos nas fontes (D-199 B)."]
       for t, c, v in (("1950", "Maestranza Central", "Rangers"), ("1951", "Thomas Bata (o Soinca Bata de Peñaflor)",
                                                                  "Maestranza Central"))},
    "1941": ["Serie B: o campeão é o Magallanes B (time reserva do Magallanes da 1ª): entra como \"Magallanes (reservas)\". "
             + _SO_CAMPEAO],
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
for _t in ("1952", "1957", "1958", "1960", "1961", "1967", "1968", "1970", "1972", "1973", "1975", "1977", "1978", "1979",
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
