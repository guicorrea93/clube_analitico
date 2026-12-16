"""Correções e explicações da coleta da 1ª divisão de Santa Lúcia, edição a edição (entram no relatório).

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
    # 2000, quartas de final: ida e volta numa linha só, com a volta (ou a ida) sem placar ("1-0  lt", "drw  bt"): fica o jogo
    # que a página diz (o outro não tem placar nem quem ganhou)
    ("stlucia00", 36): ("1-0  l-w  Roots Alley Ballers (Vieux Fort)  [lt]", "1-0  Roots Alley Ballers (Vieux Fort)  [1st leg]",
                        "ida e volta numa linha só, a volta sem placar"),
    ("stlucia00", 38): ("drw  w-l  Orion (Gros Ilet)  [bt]", "w-l  Orion (Gros Ilet)  [bt]",
                        "ida e volta numa linha só, a ida empatada sem placar"),
    # 2005/06: o nome da final em minúscula ("canaries  2-2 Anse La Raye"): o leitor não pegava o jogo
    ("stlucia05", 358): ("canaries ", "Canaries ", "nome em minúscula"),
    # 2017: a tabela final só com a ordem, o 3º lugar dividido sem número (" .Ti Rocher", " .VSADC") e o Survivals, que não
    # jogou ("-.Survivals": "defending champions Survivals did not enter")
    ("stlucia2017", 36): (" .Ti Rocher", " 3.Ti Rocher", "3º lugar dividido sem número"),
    ("stlucia2017", 37): (" .VSADC", " 3.VSADC", "3º lugar dividido sem número"),
    ("stlucia2017", 42): ("-.Survivals", "[Survivals did not enter]", "clube que não jogou, na tabela"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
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
             "Ballers só a ida (1-0; a volta, que o Roots Alley Ballers ganhou, sem placar) e do Square United x Orion só a "
             "volta (vitória do Square United sem placar; a ida empatada sem placar); o vice é o perdedor da final",
             "empate com gols: 2 pontos; 0-0: 1 ponto (a tabela dá \"empates com gols/0-0\")"],
    "2001": ["a página só tem um jogo das quartas de final, as semifinais, o 3º lugar e a final"],
    "2002": ["a página só tem os grupos (sem tabela), um jogo e o campeão"],
    "2003/04": ["a página tem parte dos jogos e tabelas do meio do campeonato (só os primeiros); a \"Final Round\" de março "
                "(Police, VBCC, Ciceron, Bisee Lions, Spartans: a página não sabe se são da 1ª divisão) fica de fora"],
    "2005/06": ["as duas zonas (Norte e Sul) com quase todos os jogos e as tabelas; das quartas de final a página não sabe os "
                "jogos; o vice é o perdedor da final (Anse La Raye); o torneio de classificação de abril fica de fora",
                "empate com gols: 2 pontos; 0-0: 1 ponto"],
    "2006/07": ["a página só tem a final e a disputa do 3º lugar"],
    "2010": ["a página tem 2 jogos da fase de liga, a tabela de 23/08 (6 das 14 rodadas: fora da classificação), as "
             "semifinais, o 3º lugar e a final"],
    "2011": ["a página tem parte dos jogos (a maioria das 14 rodadas) e tabelas do meio do campeonato; a classificação é o "
             "campeão e o vice da última tabela (\"Top of Table\", com 13 jogos)"],
    "2015": ["a President's Cup, o título da lista: das fases de zona a página só tem os participantes; do quadrangular "
             "final, as quartas de final e as semifinais (do 1º ao 4º e do 5º ao 8º lugar), sem a final; a classificação é "
             "a ordem final da página"],
    "2016": ["a página tem parte dos jogos e só os 3 primeiros da tabela final"],
    "2017": ["a página tem 2 jogos e a tabela final só com a ordem (3º lugar dividido entre Ti Rocher e VSADC); o "
             "Survivals, campeão de 2016, não jogou"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
