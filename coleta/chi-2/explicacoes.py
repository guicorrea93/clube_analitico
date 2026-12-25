"""Correções e explicações da coleta da 2ª divisão chilena (chi-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("chile09", 2170): ("Dep.  Concepción", "Dep. Concepción", "espaço duplo no nome partia o visitante em \"Dep\""),
}
CORRIGE: dict[tuple[str, str], dict] = {}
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
    **{t: [f"División de Honor Amateur: {_SO_CAMPEAO}"] for t in ("1943", "1944", "1945", "1947", "1948", "1949")},
    "1941": ["Serie B: o campeão é o Magallanes B (time reserva do Magallanes da 1ª): entra como \"Magallanes (reservas)\". "
             + _SO_CAMPEAO],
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
             "com os jogos)."],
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
