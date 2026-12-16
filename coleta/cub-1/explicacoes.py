"""Correções e explicações da coleta da 1ª divisão de Cuba, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2008/09 e 2009/10: a 2ª linha da nota ("... qualify for / quarterfinals") parecia o título das quartas, e a fase de
    # grupos inteira ia para as quartas de final
    ("cuba09", 49): ("quarterfinals", "quarterfinals (end of note)", "2ª linha de nota lida como título de fase"),
    ("cuba2010", 57): ("quarterfinals", "quarterfinals (end of note)", "2ª linha de nota lida como título de fase"),
    ("cuba2010", 649): ("quarterfinals", "quarterfinals (end of note)", "2ª linha de nota lida como título de fase"),
    ("cuba2010", 672): ("quarterfinals", "quarterfinals (end of note)", "2ª linha de nota lida como título de fase"),
    # 2002/03: uma nota com "48-38" e "86-15" (os gols do Ciudad La Habana) era lida como jogo
    ("cuba03", 500): ("record of 48-38 (adding", "record of 48 to 38 (adding", "nota lida como jogo"),
    ("cuba03", 501): ("obtains 86-15", "obtains 86 to 15", "nota lida como jogo"),
    # jogos sem data que herdavam a de cima: 2001/02, a disputa do 3º lugar (a data era a das semifinais); 2003, "Other
    # known results rounds 4-5" (a data era a da rodada anterior)
    ("cuba02", 415): ("Third Place Match", "Third Place Match [date unknown]", "jogos sem data"),
    ("cuba03a", 56): ("Other known results rounds 4-5", "Other known results rounds 4-5 [date unknown]", "jogos sem data"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2003", "cuba03a:157"): "tabela do grupo A da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    ("2003", "cuba03a:163"): "tabela do grupo B da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    ("2003", "cuba03a:169"): "tabela do grupo C da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    ("2003", "cuba03a:175"): "tabela do grupo D da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    ("2003", "cuba03a:177"): "tabela do grupo D da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    ("2003", "cuba03a:195"): "tabela da 2ª fase: faltam jogos na página e o Ciego de Ávila x Santiago de Cuba tem o placar trocado",
    # 1999/00 a 2002/03 e 2004/05: as páginas não têm todos os jogos (e os empates decididos nos pênaltis às vezes não dizem
    # quem ganhou): as tabelas que não fecham com os jogos ficam fora da conferência
    ("1999/00", "cuba00:36"): "grupo C: faltam jogos na página", ("1999/00", "cuba00:43"): "grupo D: faltam jogos na página",
    ("1999/00", "cuba00:410"): "tabela repetida do grupo D: faltam jogos na página",
    ("1999/00", "cuba00:251"): "tabela repetida do grupo C: faltam jogos na página",
    ("1999/00", "cuba00:258"): "tabela repetida do grupo D: faltam jogos na página",
    ("2000/01", "cuba01:249"): "tabela repetida da 2ª fase: faltam jogos na página",
    ("2000/01", "cuba01:44"): "grupo A da 1ª fase: a página só tem alguns resultados",
    ("2000/01", "cuba01:51"): "grupo B da 1ª fase: a página só tem alguns resultados",
    ("2000/01", "cuba01:58"): "grupo C da 1ª fase: a página só tem alguns resultados",
    ("2000/01", "cuba01:65"): "grupo D da 1ª fase: a página só tem alguns resultados",
    ("2000/01", "cuba01:81"): "2ª fase: faltam jogos na página",
    ("2001/02", "cuba02:18"): "grupo A da 1ª fase: faltam jogos na página", ("2001/02", "cuba02:25"): "grupo B: faltam jogos",
    ("2001/02", "cuba02:32"): "grupo C: faltam jogos", ("2001/02", "cuba02:39"): "grupo D: faltam jogos",
    ("2001/02", "cuba02:225"): "2ª fase: faltam jogos na página",
    ("2002/03", "cuba03:241"): "2ª fase: faltam jogos na página", ("2002/03", "cuba03:258"): "tabela repetida da 2ª fase",
    ("2001/02", "cuba02:193"): "tabela repetida do grupo A", ("2001/02", "cuba02:200"): "tabela repetida do grupo B",
    ("2001/02", "cuba02:207"): "tabela repetida do grupo C", ("2001/02", "cuba02:214"): "tabela repetida do grupo D",
    ("2001/02", "cuba02:390"): "tabela repetida da 2ª fase",
    ("2002/03", "cuba03:442"): "tabela repetida da 2ª fase", ("2002/03", "cuba03:459"): "tabela repetida da 2ª fase",
    ("2004/05", "cuba04:29"): "falta o jogo Sancti Spíritus x Santiago de Cuba",
    ("2004/05", "cuba04:35"): "falta o jogo Sancti Spíritus x Santiago de Cuba",
    ("2004/05", "cuba04:303"): "tabela repetida: falta o jogo Sancti Spíritus x Santiago de Cuba",
    ("2004/05", "cuba04:309"): "tabela repetida: falta o jogo Sancti Spíritus x Santiago de Cuba",
    ("2003", "cuba03a:358"): "tabela repetida da 2ª fase: faltam jogos e um placar trocado",
}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1917": ["a página só tem dois jogos da 1ª rodada e a tabela final; campeão Real Iberia (Iberia FBC na lista)"],
    "1927": ["Juventud Asturiana e Fortuna empataram em 1º; os quatro jogos de desempate (o 3º anulado depois de protesto)"],
    "1930": ["o Campeonato Nacional 1930 da página: Deportivo Español (campeão de Oriente) bt Juventud Asturiana (campeão de "
             f"La Habana); {_BT}"],
    "1932": ["o desempate do Campeonato de La Habana: Centro Gallego 3-1 Iberia"],
    "1956": ["o título de 1956 da lista (Casino Español) é o Torneo Nacional de la Confederación de Balompié de dezembro de "
             "1955 (semifinais e final); o Campeonato Cubano Profesional de 1956, na mesma página, fica de fora"],
    "1966": ["as datas vêm no começo do jogo na página (\"20-Nov-66 Matanzas 6-3 Vegueros\")"],
    "1967": ["as datas vêm no começo do jogo na página (\"8-Oct-67 Habana 0-0 Oriente\")"],
    "1982": ["só a tabela final da página (a lista dá também o vice e o 3º)"],
    "1998": ["a página tem as tabelas da 1ª fase, só parte dos resultados do hexagonal e a final: a classificação é o "
             "campeão e o vice da lista"],
    "1999/00": ["empates decididos nos pênaltis com ponto extra (3-2-1-0); as tabelas dos grupos C e D ficam fora da "
                "conferência (faltam jogos na página)"],
    "2000/01": ["da 1ª fase a página só tem alguns resultados: as tabelas dos grupos ficam fora da conferência; empates nos "
                "pênaltis (3-2-1-0)"],
    "2001/02": ["empates nos pênaltis (3-2-1-0); faltam jogos na página: as tabelas ficam fora da conferência"],
    "2002/03": ["empates nos pênaltis (3-2-1-0); faltam jogos da 2ª fase: a tabela fica fora da conferência",
                "uma nota com \"48-38\" e \"86-15\" (os gols do Ciudad La Habana) era lida como jogo: consertada"],
    "2003": ["da 1ª fase a página só tem parte dos resultados; na 2ª fase faltam jogos e o Ciego de Ávila x Santiago de Cuba "
             "tem o placar trocado em relação à tabela: as tabelas ficam fora da conferência"],
    "2004/05": ["falta na página um jogo Sancti Spíritus x Santiago de Cuba: as tabelas dos dois ficam fora da conferência"],
    "2008/09": ["a 2ª linha de uma nota (\"quarterfinals\") parecia o título das quartas: consertada"],
    "2009/10": ["a 2ª linha de três notas (\"quarterfinals\") parecia o título das quartas: consertada"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
