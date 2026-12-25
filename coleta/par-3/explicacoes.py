"""Correções e explicações da coleta do 3º nível paraguaio (par-3, Primera B), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- AJUSTE_PONTOS: pontos tirados (ou dados) sem jogo identificável: temporada -> clube -> (pontos, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- OBS_EDICAO: observação da edição no pacote.
- NOTA_CLASSIF: observação da linha de um clube na classificação: temporada -> clube -> texto.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("para03", 1072): ("1-1 *", "1-1 [* Fernando de la Mora qualify on season record]",
                       "semifinal de ida e volta com a marca da nota no fim da linha: vai para a nota"),
    ("para03", 1078): ("1-0  2-4 pen", "1-0  [2-4 pen]",
                       "final de ida e volta com os pênaltis na mesma linha: vão para a nota, para o leitor ver os dois jogos"),
}
_REP = "a página repete o confronto (o jogo de volta com o mandante da ida) e deixa o inverso de fora"
CORRIGE: dict[tuple[str, str], dict] = {
    ("2008", "para08:1238"): {"m": "Club Oriental (Paraguai)", "v": "3 de Febrero de Asunción",
                              "motivo": _REP.replace("a página", "a RSSSF") + " (3 de Febrero x Oriental na rodada 4 e na 15): "
                                        "na 15 o mandante é o Oriental; 1-1"},
    ("2025", "wiki-es_2025:1666"): {"m": "Benjamín Aceval", "v": "29 de Setiembre",
                                    "motivo": _REP + " (29 de Setiembre x Benjamín Aceval na rodada 4 e na 21): na 21 o "
                                              "mandante é o Benjamín Aceval e o 3-0 é dele, como a tabela da página conta"},
    ("2025", "wiki-es_2025:2434"): {"m": "Atlético Colegiales", "v": "3 de Noviembre",
                                    "motivo": _REP + " (3 de Noviembre x Colegiales na rodada 16 e na 33): na 33 o mandante é "
                                              "o Colegiales; 2-2"},
}
AJUSTE_PONTOS: dict[str, dict[str, tuple[int, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
OBS_EDICAO: dict[str, str] = {}
NOTA_CLASSIF: dict[str, dict[str, str]] = {}
_W = "a tabela da Wikipédia em espanhol não bate com os resultados da própria página"
_PROT = ("protestos ganhos no tribunal mudam os pontos (nota da tabela da Wikipédia), mas a tabela continua contando o "
         "placar de campo nas vitórias, empates e derrotas: os jogos ficam com o placar de campo")
EXPLICACOES: dict[str, list[str]] = {
    "1964": ["A RSSSF dá só a tabela de pontos das duas séries (Serie A e Serie B, sem os jogos): entram o desempate da Serie "
             "A (Atlético Juventud 2-0 Sport América) e a final (Atlético Juventud 4-0 Oriental). O desempate de promoção contra "
             "o General Genes (2º nível) fica de fora."],
    "2000": ["A RSSSF dá \"Silvio Pettirossi (Encarnación)\" na Primera B, que é da região de Assunção; o Pettirossi da "
             "Primera B em 2001 é o de Assunção (Barrio Republicano) e o de Encarnación joga a liga do interior: fica o de "
             "Assunção (a conferir com uma terceira fonte)."],
    "2002": ["A final (Sportivo Trinidense x General Caballero de Campo Grande) não tem placar na RSSSF (\"beat\"): entram só "
             "as semifinais."],
    "2005": ["Cerro Corá 1-2 Resistencia (rodada 1): as duas tabelas (RSSSF e Wikipédia) dão a vitória ao Cerro Corá com os gols "
             "de campo (pontos dados no tribunal, sem nota); o jogo fica com o placar de campo. A RSSSF ainda dá 48 pontos ao "
             "Resistencia (12 vitórias e 9 empates fazem 45, como na Wikipédia)."],
    "2006": ["Sportivo San Lorenzo: as duas tabelas dão 37-27 de gols e os jogos da RSSSF somam 35-25 (dois gols a mais de cada "
             "lado em algum jogo, sem nota)."],
    "2008": [f"{_W}: Atlántida e Pilcomayo com 23 jogos (são 22) e o Atlético Tembetary com uma derrota a mais. A tabela da "
             "RSSSF fecha."],
    "2010": ["Silvio Pettirossi: as duas tabelas dão 23-16 de gols e os jogos somam 24-17 (um gol a mais de cada lado em algum "
             "jogo, sem nota)."],
    "2016": ["Quatro protestos ganhos no tribunal (nota da tabela da Wikipédia): Benjamín Aceval contra o 29 de Setiembre "
             "(rodada 13), Recoleta contra o Oriental (19) e contra o Cerro Corá (18), Capitán Figari contra o Cerro Corá. A "
             "tabela fecha com os jogos da página (os placares já vêm como o tribunal deu)."],
    "2017": [f"{_W} em 12 clubes (até 7 gols de diferença; os jogos são 306, os de todas as rodadas, sem confronto repetido). "
             f"Há três {_PROT} (Colegiales x Sport Colombia, rodada 3; Ameliano x Cerro Corá, 26; San Lorenzo x Pilcomayo, "
             "27), mas eles não explicam o resto: sem outra fonte, ficam os jogos da página.",
             "O repechaje pela permanência (Benjamín Aceval x Sportivo Limpeño) está só no texto da página, sem placar."],
    "2018": [f"Dois {_PROT} (Colegiales x Capitán Figari, rodada 18; Presidente Hayes x Cristóbal Colón de Ñemby, 17). No "
             "segundo, a tabela também tira os três gols do Cristóbal Colón no 3-3: daí os 3 gols de diferença dos dois."],
    "2019": [f"{_W} em 11 clubes (1 a 4 gols e duas vitórias do Atlético Tembetary; sem nota de protesto e sem confronto "
             "repetido): sem outra fonte, ficam os jogos da página."],
    "2022": [f"{_W} por 1 gol num jogo do Atlético Tembetary contra o General Caballero (a página não diz qual)."],
    "2023": [f"{_W} por 1 gol num jogo do 3 de Noviembre contra o Sportivo Limpeño (a página não diz qual)."],
    "2024": [f"{_W} em 4 clubes (Deportivo Capiatá, River Plate, Benjamín Aceval e 3 de Febrero: 1 ou 2 gols e um resultado). "
             "Sem outra fonte, ficam os jogos da página."],
}


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "6.Atlántida              22  8  5 10  27-38 26  [Barrio Obrero]":
        "para08:1088: V+E+D (8+5+10 = 23) diferente de J (22) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "9.Pilcomayo              22  5  9  9  21-31 24  [Mariano Roque Alonso]":
        "para08:1091: V+E+D (5+9+9 = 23) diferente de J (22) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
}
