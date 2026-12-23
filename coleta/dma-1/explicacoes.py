"""Correções e explicações da coleta da 1ª divisão de Dominica, edição a edição (entram no relatório).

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
_NOTA = "nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)"
_STOOD = ("nota do jogo quebrada em duas linhas; \"result apparently stood\" vira \"result stood (apparently)\", que o leitor "
          "comum entende (fica o placar do momento do abandono, como a tabela conta)")
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # W.O. com "o/w" (o leitor só conhece "w/o"): 1967 a vitória é do visitante; 2018/19 tem o placar dado na nota
    ("domi67", 34): ("o/w", "l-w", "W.O. para o visitante (\"o/w\")"),
    ("domi2019", 97): ("o/w", "awd", "W.O. para o visitante (\"o/w\"), com o placar dado na nota (\"awarded 0-3\")"),
    # 1997: o "+" de "C+M Motors Potters" impedia a leitura da linha da tabela
    ("domi97", 22): ("C+M Motors Potters", "C and M Motors Potters", "o \"+\" no nome impedia a leitura da linha da tabela"),
    # 1999: data entre parênteses ("(Sep 19)") saía com o ano errado
    ("domi99", 16): ("(Sep 19)", "[Sep 19]", "data entre parênteses"),
    # 1999: a última rodada não tem data e herdava a de 19/9 (o último jogo do 1º turno): o Harlem com 2 jogos no mesmo dia
    ("domi99", 19): ("Last Round", "[date unknown]", "rodada sem data (herdava a data de 19/9, do último jogo do 1º turno)"),
    # 2009/10: a nota abaixo do jogo ("[third loss for Dublanc, ...]") era lida como os autores dos gols
    ("domi2010", 43): ("[third loss for Dublanc", "[NB: third loss for Dublanc", "nota lida como os autores dos gols"),
    # notas quebradas em duas linhas: o resto da nota vai para a linha do jogo
    ("domi73", 35): ("G.C. walked off;", "G.C. walked off; awarded to Spartans]", _NOTA),
    ("domi73", 36): ("awarded to Spartans]", "", _NOTA),
    ("domi77", 28): ("Rovers walked off;", "Rovers walked off; awarded to Kensborough U.]", _NOTA),
    ("domi77", 29): ("awarded to Kensborough U.]", "", _NOTA + " (a data \"[Sep 6]\" do jogo de baixo não era lida)"),
    ("domi88", 87): ("78', Guinness Stars", "78', Guinness Stars walked off; result stood]", _NOTA),
    ("domi88", 88): ("walked off; result stood]", "", _NOTA + " (a data \"[Oct 2]\" do jogo de baixo não era lida)"),
    ("domi2010", 75): ("award to Icons; originally 3-0,", "awarded to Icons; originally 3-0, Harlem used ineligible player]",
                       _NOTA + "; \"award to\" vira \"awarded to\", que o leitor entende"),
    ("domi2010", 76): ("Harlem used ineligible player]", "", _NOTA),
    ("domi2014", 30): ("Bath Estate walked off;", "Bath Estate walked off; result stood (apparently)]", _STOOD),
    ("domi2014", 31): ("result apparently stood]", "", _NOTA),
    ("domi2016", 112): ("because sprinklers on the field", "because sprinklers on the field kept popping up; result stood]", _NOTA),
    ("domi2016", 113): ("kept popping up; result stood]", "", _NOTA),
    ("domi2017", 157): ("Kensbro fielded", "Kensbro fielded a number of ineligible players]", _NOTA),
    ("domi2017", 158): ("a number of ineligible players]", "", _NOTA + " (a data \"[Nov 22]\" do jogo de baixo não era lida)"),
    ("domi2017", 168): ("Middleham fielded", "Middleham fielded five unregistered players]", _NOTA),
    ("domi2017", 169): ("five unregistered players]", "", _NOTA + " (a data \"[Nov 27]\" do jogo de baixo não era lida)"),
    ("domi2019", 157): ("originally 1-0, Bath", "originally 1-0, Bath Estate fielded ineligible player]", _NOTA),
    ("domi2019", 158): ("Estate fielded ineligible player]", "", _NOTA),
    ("domi2021", 49): ("Bombers fielded", "Bombers fielded a suspended player]", _NOTA),
    ("domi2021", 50): ("a suspended player]", "", _NOTA + " (a data \"[Apr 10]\" do jogo de baixo não era lida)"),
    ("domi2021", 100): ("LA Stars fielded", "LA Stars fielded ineligible player]", _NOTA),
    ("domi2021", 101): ("ineligible player]", "", _NOTA + " (a data \"[May 15]\" do jogo de baixo não era lida)"),
    ("domi2021", 147): ("half-time due to", "half-time due to inclement weather]", _NOTA),
    ("domi2021", 148): ("inclement weather]", "", _NOTA + " (a data \"[Jun 26]\" do jogo de baixo não era lida)"),
    ("domi2023", 121): ("due to injury to", "due to injury to Dublanc 'keeper Jerome Burkard]", _NOTA),
    ("domi2023", 122): ("Dublanc 'keeper Jerome Burkard]", "", _NOTA),
    ("domi2024", 93): ("due to waterlogged", "due to waterlogged pitch]", _NOTA),
    ("domi2024", 94): ("pitch]", "", _NOTA),
    ("domi2025", 163): ("due to an altercation", "due to an altercation between two DS players; result stood (apparently)]", _STOOD),
    ("domi2025", 164): ("between two DS players; result apparently stood]", "", _NOTA + " (a data \"[Jul 11]\" do jogo de baixo não era lida)"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1979 (turno único): Kensborough United x Harlem Bombers aparece duas vezes ("[Oct 21] Harlem Bombers 2-3 Kensborough
    # United" e "[Oct ?] Kensborough United 3-2 Harlem Bombers"); as duas tabelas da página contam um jogo só
    ("1979", "domi79:28"): {"descartar": True, "motivo": "o mesmo jogo de 21/10 (Harlem Bombers 2-3 Kensborough United) repetido "
                                                       "com o mando trocado e sem data; as tabelas da página contam um só"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
}
_KNOWN = ("a página tem só os jogos conhecidos (\"Known results\") e a tabela feita com eles (\"Table (based on known "
          "results)\"), que a classificação usa, com o campeão da lista no topo")
EXPLICACOES: dict[str, list[str]] = {
    "1962": ["a página tem só o campeão (\"Arsenals\") e um jogo, \"Known result (possibly part of 1962/3 season)\": Blackburns "
             "1-1 Combermere, em setembro, talvez já da temporada seguinte (fica em 1962, como a página)"],
    "1963": [_KNOWN + "; ela fecha com os jogos"],
    "1964": ["\"Combermere SC withdrew before start\"; a página tem uma tabela de 16/10 (\"Reported Table\", que conta jogos que "
             "a página não traz) e só a linha do campeão na tabela final (Thunderbirds, 8 jogos, 13 pontos): a classificação é "
             "a tabela de 16/10"],
    "1965": [_KNOWN,
             "o empate sem placar \"Blackburns drw Combermere\" fica de fora (como em Belize e na Nicarágua): a tabela da página "
             "tem um jogo e um empate a mais para os dois; a linha do Spartans na tabela tem 8 jogos e 5-3-1 (9 jogos), como os "
             "jogos lidos"],
    "1966": ["\"Thunderbirds renamed Domfruit Rovers\" (1965): o Cedar United"],
    "1967": [_KNOWN + "; ela fecha com os jogos",
             "\"Celtic United o/w Domfruit Rovers\": W.O. para o Domfruit Rovers (a tabela conta a vitória)"],
    "1968": ["\"After problems between the clubs and the Football Association only two clubs participated in Div. I\": um jogo "
             "só (Cedar United 4-2 L.I.A.T., o Combermere); o 'Keep Fit' League, dos clubes que ficaram fora da liga oficial, "
             "fica de fora"],
    "1969": [_KNOWN + "; ela fecha com os jogos; a 1ª tabela (\"Reported Table\", 19/9) tem \"various arithmetical "
             "inconsistencies\" (a página)", "\"Combermere SC renamed Emeralds SC\""],
    "1970": [_KNOWN + "; ela fecha com os jogos"],
    "1971": ["a página não tem tabela: \"Champions: Celtic United [one point ahead of Spartans and Saints]\"; a classificação "
             "é só o campeão"],
    "1972": [_KNOWN, "a tabela da página dá 7-7 nos gols do Spartans; os jogos dão 7-6 (o erro é da tabela)"],
    "1973": [_KNOWN, "a tabela não fecha com os jogos em 4 clubes (Halcyon, Kensborough United, Saints e Paragons: um gol, ou "
             "um jogo que ela deixa de fora de um lado e conta do outro): erros da própria tabela; o vice é o Kensborough United, "
             "2º no topo da tabela final (\"Top Final Table\")"],
    "1974": [_KNOWN, "Harlem Rovers x Spartans (21/7), abandonado com 3-1 (\"awd\"): a página não diz a quem os pontos foram "
             "dados; fica decidido fora de campo, sem placar e fora das somas (a tabela da página também não o conta)",
             "a tabela dos jogos conhecidos deixa de fora o \"Harlem Rovers bt Potters United\" (sem data); a tabela final da "
             "página tem só os 3 primeiros (Harlem Rovers, Kensborough United e Spartans): a classificação é a dos jogos "
             "conhecidos, com o campeão e o vice da tabela final no topo"],
    "1977": [_KNOWN, "o Harlem Rovers saiu da liga depois do abandono de 4/9 (os 11 jogadores suspensos; o jogo foi dado ao "
             "Kensborough United); a página diz \"matches Harlem Rovers presumably annulled\", mas a tabela dela ainda os conta, "
             "e os jogos ficam",
             "a tabela não fecha com os jogos em 3 clubes (Kensborough United, Gutter Crowns/Potters United e Saints: um empate "
             "ou um jogo a mais ou a menos): erros da própria tabela; o campeão da lista e da página é o Kensborough United, 3º "
             "na tabela dos jogos conhecidos (o ACS Kens, outro clube, é o 1º dela)"],
    "1978": [_KNOWN + "; ela fecha com os jogos", "\"Harlem Rovers renamed DCP Harlem Bombers\""],
    "1979": ["Kensborough United x Harlem Bombers aparece duas vezes (\"[Oct 21] Harlem Bombers 2-3 Kensborough United\" e, sem "
             "data, \"Kensborough United 3-2 Harlem Bombers\", num turno único): fica o de 21/10",
             "a tabela dos jogos conhecidos não conta o Spartans 8-3 7up Potters; a classificação é a tabela final publicada "
             "(\"Reported Final Table\", 6 jogos por clube; a página avisa \"total goal difference +2\")"],
    "1985": ["título dividido entre Kensborough United e Harlem Bombers (lista da RSSSF: \"(shared)\"; D-07): o Kensborough "
             "United fica no campeão e o Harlem United (o Harlem Bombers) no co-campeão"],
    "1986": ["a página tem só um jogo (Guinness Stars 15-1 Celtic United: os 6 gols de Earl White ficam no texto dos autores, "
             "sem os outros 9) e o campeão (Heineken Saints)"],
    "1987": ["a tabela final dá só os jogos e os pontos de cada clube (o campeão, Guinness Stars, também 8-2-1); a página: "
             "\"missing matches not played\""],
    "1988": ["a temporada completa (36 jogos); Guinness Stars x Saint Joseph (1/10) foi abandonado com 1-2 e o placar ficou "
             "(\"result stood\")"],
    "1997": ["a página avisa: \"the total goal difference is -3\" (erro da tabela)"],
    "1998": ["o vice é o Pointe Michel (\"runners-up were Point Michel\"; o ACS Zebians foi campeão invicto)"],
    "1999": ["a página tem só o último jogo do 1º turno, o da última rodada e a linha do campeão na tabela final; o vice "
             "(Superwoods United, de Dublanc) vem da tabela final, sem números; os outros 7 clubes aparecem só pelo nome e "
             "ficam fora da classificação"],
    "2000": ["um jogo (Harlem Bombers 1-2 Dublanc Strikers) e o topo da tabela (os dois com 13 pontos)"],
    "2001/02": ["a fase de grupos (dois grupos de 5) e o playoff final (6 clubes, \"decided by end of January 2002\"), só com "
                "as tabelas: a classificação é a tabela do playoff final e, depois, os outros 4 clubes dos grupos, por pontos; "
                "o St. Joseph, campeão do playoff, é o Kubuli All Stars da lista; o Strikers (Dublanc), 2º do grupo A, não está "
                "no playoff"],
    "2002/03": ["só o jogo de 29/12/2002 (Harlem United 2-0 ACS Zebians), que deu o título ao Harlem United (\"Harlem United "
                "(Newtown) [aka Harlem Bombers] champions\")"],
    "2004/05": ["a tabela final e um jogo (Dublanc 1-0 Bombers, 6/3/2005); o \"Labour Bath Estate\", rebaixado, é o Bath "
                "Estate FC (volta à 1ª divisão em 2006/07 como 4D Bath Estate)"],
    "2005/06": ["duas tabelas do meio do campeonato (a 1ª com \"2 more goals scored than conceded\"; a 2ª sem os gols) e o topo "
                "da tabela final (Harlem United 29 pontos, Indian River Inn Bombers 28): a classificação é a 2ª tabela, com o "
                "campeão e o vice da tabela final no topo; Harlem U. x Itassi não foi jogado (\"n/p\")"],
    "2006/07": ["dois jogos abandonados, sem valer (ACS Zebbians x Fone Shack Bombers, com 1-0, e Harlem United x Fone Shack "
                "Bombers, por falta de segurança); o topo da tabela final tem só o campeão (Sagicor South East United, 31 "
                "pontos), o vice (Fone Shack Bombers United, 29) e o ACS Zebbians rebaixado (8º, sem os números)"],
    "2009": ["a página tem parte dos jogos (de fevereiro a maio de 2009), sem tabela: \"Champions: Bath Estate\"; \"Bath "
             "Estate won 2 matches; Sagicor drew 1 match\" (25 e 26/4) fica de fora, sem os adversários"],
    "2009/10": ["o Harlem United x Quick Zone Icons de 21/2 (3-0 em campo) foi dado ao Quick Zone Icons (\"Harlem used "
                "ineligible player\"); Bath Estate x Quick Zone Icons (3/10) foi abandonado com 4-1; dois \"bt\" sem o "
                "adversário (\"Quick Zone Icons bt [?]\", \"Dublanc Strikers bt [?]\") ficam de fora; campeão Bath Estate e vice "
                "Harlem United (a página)"],
    "2011/12": [_KNOWN + "; ela fecha com os jogos (\"[*] missing goals of one match\": os \"bt\", sem placar); \"Harlem United bt "
                "Wacky Rollers [reported 3-1 in Oct 2011 but apparently not valid for league]\""],
    "2013/14": ["a página tem os jogos das 9 primeiras rodadas e parte das outras 5 (os outros vêm com \"-\", sem placar) e a "
                "tabela depois da 9ª rodada; da tabela final, só os dois primeiros (Northern Concrete & Steel Bombers, campeão em "
                "23/2, e Exodus): a classificação é a tabela da 9ª rodada, com o campeão e o vice no topo",
                "Bombers x Bath Estate (31/8) foi abandonado com 3-0 e o placar ficou (\"result apparently stood\")"],
    "2015/16": ["o Aicons desistiu no returno (\"all remaining matches awarded 0-3 against them\"); Harlem United x Bath Estate "
                "foi abandonado com 4-0 e o placar ficou (\"result stood\")"],
    "2016/17": ["o empate sem placar \"South East drw Exodus\" (16ª rodada) fica de fora: a tabela da página (\"based on known "
                "results\") tem um jogo e um empate a mais para os dois",
                "o Kensbro foi suspenso depois de três W.O. seguidos e perdeu os outros jogos por W.O. (\"awarded 3-0\"); "
                "Pointe Michel x Bombers (7/1) não foi jogado (\"postponed due to colour clash uniforms\") e depois foi dado ao "
                "Pointe Michel"],
    "2017/18": ["campeonato abandonado depois de 4 rodadas (os estragos do furacão Maria): a classificação é a tabela da página; o "
                "\"[C]\" da tabela marca o campeão anterior (Dublanc), não um título"],
    "2018/19": ["a tabela final não fecha com os jogos em 9 clubes, todos por jogos sem placar: os \"bt\"/\"lt\" (a página diz "
                "só quem venceu; a tabela conta os gols, que não se sabem) e os dois empates sem placar (\"Exodus drw Wacky "
                "Rollers\" e \"South East drw Bath Estate\"), que ficam de fora",
                "Wacky Rollers x Bath Estate não foi jogado (\"presumably not refixtured\"): os dois ficam com 17 jogos; Soca "
                "Strikers x Harlem United (16/2) foi abandonado com 2-1 e completado em 28/3 (fica o placar final, 2-1)"],
    "2020": ["a página \"2019/20\" (\"Premier League 2020\", de janeiro a outubro de 2020, com a parada da covid-19); aqui "
             "\"2020\", como a lista"],
    "2021": ["campeonato abandonado (lista: \"abandoned\"): a classificação é a tabela da parada (\"Table at abandonment\"); o "
             "\"[C]\" da tabela marca o campeão anterior (Sagicor South East), não o de 2021"],
    "2025": ["DS FC x Bombers (julho) foi abandonado com 0-5 e o placar ficou (\"result apparently stood\")"],
    "2026": ["Harlem United x WE United (18/6) foi abandonado (falta de luz) e depois dado ao Harlem United (3-0, 1/7)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
