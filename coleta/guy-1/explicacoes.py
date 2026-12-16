"""Correções e explicações da coleta da 1ª divisão da Guiana, edição a edição (entram no relatório).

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
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2015/16", "guyana2015:381"): "tabela acumulada das fases regulares do Genesis e do Finale (sem os playoffs)",
}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1991/92": ["Champions of Champions 1991/92 (\"national championship\"): a página só tem um resultado (Pele lt Santos) e as "
                "semifinais sem placar; campeão Santos pela página e pela lista",
                f"Pele lt Santos: {_BT}"],
    "1992": ["Champion of Champions 1992, mata-mata entre dez campeões regionais",
             "quartas Topp XX x Pouderoyen \"drw\" (\"aet, Topp XX on pen\"): empate sem placar, fica de fora (os empates sem "
             "placar não entram)",
             f"Topp XX bt Beacons, Thomas United bt Uitvlugt e a final Topp XX bt Thomas United: {_BT}"],
    "1994/95": ["Carib National League (\"considered the national club championship\", nota da lista): da 1ª fase em dois "
                "grupos, só parte dos resultados; semifinais e final completas"],
    "1995/96": ["Carib National League: só parte dos resultados da 1ª fase; final Milerock bt Pele FC",
                f"\"bt\" e \"lt\": {_BT}"],
    "1998": ["NBIC Football Tournament 1998/99 (mata-mata nacional, final em 24/01/1999): a lista o dá como o título de 1998",
             "a página: \"it reportedly was Santos' third consecutive title: they also won 1990 and 1991\""],
    "2000/01": ["National Football League (\"Federation Cup\"), 1ª edição: o torneio classificatório (Qualifying Tournament) "
                "fica de fora; a página tem 101 dos 132 jogos do turno final, e a classificação é a tabela publicada"],
    "2009/10": ["GFF Super League 2009: os playoffs classificatórios regionais ficam de fora; fase de liga, semifinais, 3º "
                "lugar e final"],
    "2012": ["National Football League 2012: o playoff classificatório fica de fora; a página só tem as duas primeiras "
             "rodadas e a tabela final (o \"Top 8\" está sem resultados): a classificação é a tabela publicada"],
    "2013/14": ["Premier League 2013/14: empate decidido nos pênaltis, e o vencedor ganha um ponto a mais; a tabela dá os "
                "empates como \"vencidos/perdidos nos pênaltis\" (\"1/2\"), que viram a soma, e o ponto extra entra no ajuste"],
    "2015/16": ["Elite League 2015/16: League Genesis e League Finale (fases da edição, cada uma com fase de liga, semifinais, "
                "3º lugar e final) e o Championship Playoff entre os dois campeões (Slingerz FC 1-0 Alpha United) decide o "
                "título; a tabela acumulada (sem os playoffs) fica fora da conferência"],
    "2016/17": ["Elite League 2016/17: só a fase de liga (o campeão é o 1º da tabela); o \"League Leaders Tournament\" e o "
                "\"Big Four\" (\"not for the championship\") ficam de fora"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
