"""Correções e explicações da coleta da 1ª divisão de Santa Lúcia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- GRUPO_DO_JOGO, NUM_GRUPOS, ELIMINADOS_TABELA, NOTAS_CLASSIFICACAO: ver o comentário de cada um.
- CORRIGE aceita também "data" (AAAA-MM-DD, tira a nota do intervalo) e "obs" (vai para a observação do jogo).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

# 2000, quartas de final (revisão de 24/12: o "drw" entra como empate sem placar conhecido): a ida do Square United x Orion,
# "drw" na mesma linha da volta ("drw  bt"), entra à mão; a linha fica com a volta (abaixo, CONSERTA_TEXTO)
EXTRAS: dict[str, list[dict]] = {
    "2000": [{"mandante": "Square United", "visitante": "Orion (Santa Lúcia)", "gm": None, "gv": None, "fase": "Quartas de final",
              "esp": "emp", "fonte_id": "rsssf:stlucia00:38 (ida)",
              "obs": "ida e volta numa linha só (\"drw  bt\"): a ida, empatada sem placar conhecido"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2000, quartas de final: ida e volta numa linha só, com a volta (ou a ida) sem placar ("1-0  lt", "drw  bt"). "1-0  lt":
    # fica a ida (a volta não tem placar). "drw  bt": a linha fica com a volta (vitória do Square United sem placar, mando do
    # Orion presumido, como nas outras voltas), e a ida "drw" entra pelo EXTRAS
    ("stlucia00", 36): ("1-0  l-w  Roots Alley Ballers (Vieux Fort)  [lt]", "1-0  Roots Alley Ballers (Vieux Fort)  [1st leg]",
                        "ida e volta numa linha só, a volta sem placar"),
    ("stlucia00", 38): ("Square United (Vieux Fort)      drw  w-l  Orion (Gros Ilet)  [bt]",
                        "Orion (Gros Ilet)      l-w  Square United (Vieux Fort)  [lt; ida e volta numa linha só; mando da volta "
                        "presumido]",
                        "ida e volta numa linha só, a ida empatada sem placar (entra pelo EXTRAS)"),
    # 2005/06: o nome da final em minúscula ("canaries  2-2 Anse La Raye"): o leitor não pegava o jogo
    ("stlucia05", 358): ("canaries ", "Canaries ", "nome em minúscula"),
    # 2017: a tabela final só com a ordem, o 3º lugar dividido sem número (" .Ti Rocher", " .VSADC") e o Survivals, que não
    # jogou ("-.Survivals": "defending champions Survivals did not enter")
    ("stlucia2017", 36): (" .Ti Rocher", " 3.Ti Rocher", "3º lugar dividido sem número"),
    ("stlucia2017", 37): (" .VSADC", " 3.VSADC", "3º lugar dividido sem número"),
    ("stlucia2017", 42): ("-.Survivals", "[Survivals did not enter]", "clube que não jogou, na tabela"),
}
_WIKI_2011 = "data: Wikipédia en (2011 Saint Lucia Gold Division, Round 4); a RSSSF dá a rodada em \"Jul 9-10\""
_WIKI_2016 = ("a Wikipédia en (2016 SLFA First Division) diz que a temporada terminou em 08/12/2016{}; fica a data da RSSSF "
              "(\"[Dec 14]\") até uma 3ª fonte")
CORRIGE: dict[tuple[str, str], dict] = {
    # 2003/04 (LCA1-005): o bloco "[date unknown]" depois da tabela de 27/11 repete, com placar e mando, dois jogos do
    # "[Nov 29,30]" (linhas 57 e 58); turno e returno não repetem mando: fica a primeira vez
    ("2003/04", "stlucia03:74"): {"descartar": True, "motivo": "repete o Orion 3-0 Pakis do \"[Nov 29,30]\" (linha 58), mesmo "
                                                               "placar e mando (LCA1-005)"},
    ("2003/04", "stlucia03:75"): {"descartar": True, "motivo": "repete o Northern United 4-0 Nyabinghi do \"[Nov 29,30]\" (linha "
                                                               "57), mesmo placar e mando (LCA1-005)"},
    ("2003/04", "stlucia03:76"): {"obs": "pode ser repetição do Pioneers 1-1 VSADC de 19/11/2003 ou de 03/12/2003 (a página dá o "
                                         "mesmo placar três vezes)",
                                  "motivo": "1-1 sem data que pode repetir o de 19/11 ou o de 03/12 (LCA1-005): fica, com a nota"},
    # 2011 (LCA1-011): a rodada 4 em dois dias ("Round 4 [Jul 9-10]"); a Wikipédia en dá o dia de cada jogo
    ("2011", "stlucia2012:45"): {"data": "2011-07-09", "obs": _WIKI_2011, "motivo": "data da Wikipédia en (LCA1-011)"},
    ("2011", "stlucia2012:46"): {"data": "2011-07-09", "obs": _WIKI_2011, "motivo": "data da Wikipédia en (LCA1-011)"},
    ("2011", "stlucia2012:47"): {"data": "2011-07-10", "obs": _WIKI_2011, "motivo": "data da Wikipédia en (LCA1-011)"},
    ("2011", "stlucia2012:48"): {"data": "2011-07-10", "obs": _WIKI_2011, "motivo": "data da Wikipédia en (LCA1-011)"},
    # 2016 (LCA1-008): "Platinum FC n/p Ciceron Seagulls [Ciceron dns]": o Ciceron não apareceu, W.O. para o Platinum
    ("2016", "stlucia2016:43"): {"esp": "wo_m", "gm": None, "gv": None,
                                 "motivo": "\"n/p\" com \"[Ciceron dns]\": o Ciceron Seagulls não apareceu, W.O. para o Platinum FC "
                                           "(LCA1-008)"},
    # 2016 (LCA1-012): os dois jogos de 14/12 da RSSSF; a Wikipédia en dá o fim da temporada em 08/12
    ("2016", "stlucia2016:53"): {"obs": _WIKI_2016.format(""), "motivo": "data divergente na Wikipédia en (LCA1-012)"},
    ("2016", "stlucia2016:54"): {"obs": _WIKI_2016.format(" e dá este jogo nesse dia (\"Platinum 3-0 RV Juniors (8 Dec 2016)\")"),
                                 "motivo": "data divergente na Wikipédia en (LCA1-012)"},
    # 2005/06: "[Nov 19 (replay Aug 27?)]": o leitor comum (revisão de 24/12) lê a data (19/11) e o parêntese se perde; antes
    # ele ia, como nota, para o jogo de cima (Rovers United x Vieux Fort South)
    ("2005/06", "stlucia05:299"): {"obs": "a página dá a data como \"Nov 19 (replay Aug 27?)\"",
                                   "motivo": "o resto da data da página, que o leitor não guarda"},
    # 2002 (LCA1-014): o único jogo é do Group B da fase de grupos (os grupos A e B, "top-2 qualify")
    ("2002", "stlucia02:40"): {"fase": "Primeira fase", "motivo": "jogo do Group B da fase de grupos (LCA1-014)"},
}
# grupo do jogo que a página dá pelo título da lista de clubes, sem tabela: (temporada, "página:linha") -> grupo (o grupo de
# preparar() vem das tabelas, e 2002 não tem tabela)
GRUPO_DO_JOGO: dict[tuple[str, str], str] = {("2002", "stlucia02:40"): "B"}
# fase com grupos de que os jogos da página trazem só um: (temporada, fase) -> número de grupos (2002: Group A e Group B)
NUM_GRUPOS: dict[tuple[str, str], int] = {("2002", "Primeira fase"): 2}
# eliminados na 1ª fase de edição com a ordem pela fase alcançada (D-02) que a página dá numa tabela fora da conferência:
# temporada -> (página, linha do título da tabela, nota). 2010 (D-134 A, LCA1-001): do 5º ao 8º pela tabela de 23/08
ELIMINADOS_TABELA: dict[str, tuple[str, int, str]] = {
    "2010": ("stlucia2011", 84, "eliminado na 1ª fase; ordem e números da tabela de 23/08/2010, com 6 das 14 rodadas "
                                "(tabela parcial; D-02, D-134)"),
}
# nota de uma linha da classificação: (temporada, clube) -> nota
NOTAS_CLASSIFICACAO: dict[tuple[str, str], str] = {
    ("2017", "Ti Rocher"): "3º lugar dividido com o VSADC (a página dá os dois sem número, logo abaixo do 2º)",
    ("2017", "VSADC"): "3º lugar dividido com o Ti Rocher (a página dá os dois sem número, logo abaixo do 2º)",
    ("2017", "Young Roots"): ("abaixo da linha de corte da página e fora da edição de 2018 (os 8 da stlucia2018), mas a página não "
                              "diz \"Relegated\": sem a marca de rebaixado (LCA1-013)"),
}
_MEIO = "tabela do meio do campeonato (a página não tem a final): não é a classificação"
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2003/04", "stlucia03:64"): "tabela de 27/11/2003, do meio do campeonato (só os 4 primeiros): não é a classificação",
    ("2010", "stlucia2011:86"): "tabela de 23/08/2010, com 6 das 14 rodadas: não é a classificação (os 4 primeiros foram às "
                                "semifinais, e a página tem as semifinais, o 3º lugar e a final)",
    ("2011", "stlucia2012:66"): "tabela depois da 6ª rodada: " + _MEIO,
    ("2011", "stlucia2012:115"): "tabela depois da 12ª rodada, com linhas sem os números: " + _MEIO,
    ("2011", "stlucia2012:118"): "tabela depois da 12ª rodada, com linhas sem os números: " + _MEIO,
    ("2011", "stlucia2012:120"): "tabela depois da 12ª rodada, com linhas sem os números: " + _MEIO,
}
EXPLICACOES: dict[str, list[str]] = {
    "1997": ["a página só tem a final e a disputa do 3º lugar"],
    "1999": ["a página tem a tabela final só com os pontos (todos os clubes com 11 jogos) e três resultados"],
    "2000": ["dos grupos só as tabelas; as quartas de final em ida e volta (duas na mesma linha): do DCYO x Roots Alley "
             "Ballers só a ida (1-0; a volta, que o Roots Alley Ballers ganhou, sem placar); do Square United x Orion a ida "
             "\"drw\" (empate sem placar conhecido, à mão) e a volta (vitória do Square United sem placar, mando do Orion "
             "presumido); o vice é o perdedor da final",
             "empate com gols: 2 pontos; 0-0: 1 ponto (a tabela dá \"empates com gols/0-0\")"],
    "2001": ["a página só tem um jogo das quartas de final, as semifinais, o 3º lugar e a final"],
    "2002": ["a página só tem os grupos (sem tabela), um jogo e o campeão"],
    "2003/04": ["a página tem parte dos jogos e tabelas do meio do campeonato (só os primeiros); a \"Final Round\" de março "
                "(Police, VBCC, Ciceron, Bisee Lions, Spartans: a página não sabe se são da 1ª divisão) fica de fora"],
    "2005/06": ["as duas zonas (Norte e Sul) com quase todos os jogos e as tabelas; das quartas de final a página não sabe os "
                "jogos; o vice é o perdedor da final (Anse La Raye); o torneio de classificação de abril fica de fora",
                "empate com gols: 2 pontos; 0-0: 1 ponto"],
    "2006/07": ["a página só tem a final e a disputa do 3º lugar"],
    "2010": ["a página tem 2 jogos da fase de liga, a tabela de 23/08 (6 das 14 rodadas: fora da conferência), as "
             "semifinais, o 3º lugar e a final; a classificação vai pela fase alcançada (D-02): do 1º ao 4º pelo mata-mata e do "
             "5º ao 8º os eliminados na 1ª fase, na ordem da tabela de 23/08 (D-134; Roots Alley Ballers e GSYO rebaixados pela "
             "página: \"Relegated: Roots Alley Ballers FC, GSYO FC\")"],
    "2011": ["a página tem parte dos jogos (a maioria das 14 rodadas) e tabelas do meio do campeonato; a classificação é o "
             "campeão e o vice da última tabela (\"Top of Table\", com 13 jogos)"],
    "2015": ["a President's Cup, o título da lista: das fases de zona a página só tem os participantes; do quadrangular "
             "final, as quartas de final e as semifinais (do 1º ao 4º e do 5º ao 8º lugar), sem a final; a classificação é "
             "a ordem final da página"],
    "2016": ["a página tem parte dos jogos e só os 3 primeiros da tabela final (a Wikipédia en: \"It is unknown who finished 4th "
             "through 8th\"); rebaixados pela página: Ciceron Seagulls e Rovers United (\"Relegated: Ciceron Seagulls, Rovers "
             "United\"), sem posição: entram rebaixados no fim da classificação, sem números (D-134, D-38; LCA1-001; o Rovers "
             "United não tem jogo com placar)"],
    "2017": ["a página tem 2 jogos e a tabela final só com a ordem (3º lugar dividido entre Ti Rocher e VSADC); o "
             "Survivals, campeão de 2016, não jogou"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
