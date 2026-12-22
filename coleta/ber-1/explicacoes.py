"""Correções e explicações da coleta da 1ª divisão de Bermudas, edição a edição (entram no relatório).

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
# 1974/75: as "Final Standings" só dão os jogos e os pontos de quase todos (três linhas com a campanha e dois com os gols): todas
# ficam com os jogos e os pontos, para a ordem da página entrar inteira (a tabela só com pontos, classificacao_comum)
_SO_PONTOS = "linha da tabela só com os jogos e os pontos, como as outras"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("berm75", 18): ("18            39-25  24", "18                   24", _SO_PONTOS),
    ("berm75", 19): ("18            43-30  24", "18                   24", _SO_PONTOS),
    ("berm75", 23): ("18   8  3  7  30-28  19", "18                   19", _SO_PONTOS),
    ("berm75", 24): ("18   5  8  5  32-22  18", "18                   18", _SO_PONTOS),
    ("berm75", 27): ("18   0  0 18  11-67   0", "18                    0", _SO_PONTOS),
    # 2000/01: a data do jogo de desempate ("[Dec 21?, replay]", com o fim da nota de cima na mesma linha) não era lida, e o
    # jogo herdava a data do abandonado (15/12)
    ("berm01", 64): ("[Dec 21?, replay]                      failure]", "[date unknown]", "data com \"?\" e nota na mesma linha"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1997/98", "berm98:14"): "tabela depois da 9ª rodada: não é a classificação (a lista dá o campeão e o vice)",
    ("1997/98", "berm98:91"): "a mesma tabela da 9ª rodada, repetida no fim da seção: não é a classificação",
}
EXPLICACOES: dict[str, list[str]] = {
    "1963/64": ["a página tem a tabela final e parte dos jogos (a tabela é a classificação)"],
    "1995/96": ["os jogos vêm como \"Southampton-Vasco 1-3\" (os nomes ligados por hífen): lidos como jogo; a tabela diverge "
                "dos jogos em 4 clubes (placares da página que não fecham com ela)"],
    "1996/97": ["a Dudley Eve Cup (os 4 primeiros depois de 9 rodadas), na mesma seção da página, fica de fora"],
    "1998/99": ["a página tem a tabela e 4 jogos; a grade dos resultados conhecidos (\"home/away not sure\") fica de fora"],
    "2000/01": ["jogos sem placar na página (\"drw\", \"bt\", \"lt\"): os empates sem placar ficam de fora, e a tabela diverge "
                "em empates e gols de 6 clubes"],
    "2001/02": ["placares que não fecham com a tabela (a página marca alguns com \"?\") e jogos que faltam: a tabela diverge "
                "nos gols de 8 clubes"],
    "2007/08": ["PHC Zebras x North Village: a tabela dá uma vitória a mais ao PHC e um empate a mais ao North Village do que "
                "os jogos da página (um placar que não fecha)"],
    "2020/21": ["campeonato abandonado (pandemia de covid-19), sem campeão; a classificação é a tabela da parada"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {
    "2000/01": ("Devonshire Colts", "o \"Relegated\" da página (berm01, linha 348) é do Devonshire Colts da 2ª divisão (First "
                                    "Division), não do 3º colocado da Premier Division"),
}
