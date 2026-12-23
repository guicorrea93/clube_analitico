"""Correções e explicações da coleta do campeonato nacional de Comores, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2007, disputa do 3º lugar: "Fomboni Club  awd Ngazi Sports  [awarded to Ngazi; originally 1-0 but Fomboni used
    # ineligible player]": o leitor comum não acha o placar dado e deixava a vitória de campo (1-0) do Fomboni
    ("2007", "como07:31"): {"esp": "wo_v",
                            "motivo": "o jogo foi dado ao Ngazi (\"awarded to Ngazi; originally 1-0 but Fomboni used "
                                      "ineligible player\"): pontos para o Ngazi Sport, sem placar dado; o 1-0 de campo "
                                      "fica na observação"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1992/93": ["Campeão: US Zilimadjou, como a lista da RSSSF (que conta o título entre os 34 conhecidos), a Wikipédia "
                "en e fr e o ogol; a própria RSSSF diz \"unclear whether 1993 title was official\" (decisão do "
                "Guilherme, 23/12: entra, com a nota). A Wikipédia pt não dá campeão."],
    "1998/99": ["Campeão: Volcan Club, como a lista da RSSSF, a Wikipédia en e o ogol; a Wikipédia fr (\"1998-2000 "
                "Inconnu\") e a pt não dão campeão."],
    "2003/04": ["Divergência de campeão que fica: a lista da RSSSF dá a Belle Lumière (\"other source: Elan Club\"), como "
                "a Wikipédia fr; a página como04 da própria RSSSF (\"Champions: Elan Club (other source: Belle Lumière)\"), "
                "a Wikipédia en e o ogol dão o Elan Club; a pt não dá campeão. Fica a lista da RSSSF (decisão do Guilherme, "
                "23/12), que diz também que o Elan \"won the above 3 championships and no others\" (1994/95, 1995/96 e "
                "2010)."],
    "2005": ["Campeão: Coin Nord, como a lista da RSSSF, a Wikipédia en, fr e pt e o ogol; a página dá \"other sources: "
             "Elan Club or Chirazienne\". A \"Coupe de Champions 2005\" entre os campeões das ilhas (Djoiezi, 23 a "
             "27/12/2005: Belle Lumière x Chirazienne, Volcan Club 1-0 Belle Lumière e a final Chirazienne 1-0 Volcan) fica "
             "de fora (decisão do Guilherme, 23/12): o Volcan aparece como campeão de Ngazidja \"[??]\" (pela lista das "
             "ilhas, foi o Coin Nord) e a nota diz que o torneio também foi dado como final da Coupe des Comores."],
    "2007": ["Disputa do 3º lugar: Fomboni Club 1-0 Ngazi Sport em campo, mas o jogo foi dado ao Ngazi (o Fomboni usou "
             "jogador irregular): entra como W.O. para o Ngazi, sem placar dado (a página não traz)."],
    "2008": ["Sem disputa do 3º lugar: a ordem do 3º (Fomboni FC, empate na semifinal, eliminado nos pênaltis) e do 4º "
             "(Ouragan Club de Bangoma, derrota na semifinal) é a calculada."],
    "2018": ["A tabela publicada põe o Fomboni FC em 1º e o Volcan Club sem posição, os dois com 5 pontos (8 menos 3): o "
             "título foi decidido no desempate (Fomboni 0-3 Volcan, dado: o Fomboni não apareceu), e o Volcan fica em 1º "
             "e o Fomboni em 2º. A Wikipédia en tem a mesma tabela, com a dedução."],
}
