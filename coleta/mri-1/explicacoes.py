"""Correções e explicações da coleta do campeonato de Maurício, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1995/96: " 3,Cadets Club  22 12 5 5 38-23 41": a vírgula no lugar do ponto (a linha não era lida)
    ("mauri96", 18): (" 3,Cadets", " 3.Cadets", "vírgula no lugar do ponto depois da posição"),
    # 1997/98: " 5 Cadets Club (Quatre Bornes)  14  -  14": falta o ponto depois da posição
    **{("mauri98", n): (" 5 Cadets", " 5.Cadets", "falta o ponto depois da posição") for n in (21, 79)},
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2015/16: "Pamplemousses  5-0 Petite Rivière Noire  [abandoned at 5-0 in 67', Petite Rivière Noire had 6 players
    # left, result apparently stood]": o 5-0 valeu (a tabela conta 36 jogos de cada clube, e as linhas dos dois só
    # fecham com ele)
    ("2015/16", "mauri2016:71"): {"esp": "", "motivo": "abandonado com 5-0 aos 67' (o Petite Rivière Noire ficou com 6 "
                                                       "jogadores), mas o resultado valeu (\"result apparently stood\"; a "
                                                       "tabela conta o jogo nas linhas dos dois clubes)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # " -.Olympique de Moka  withdrew Jan 31, 2008; results annulled; record at withdrawal: 12 0 0 12 2-52 0" (decisão do
    # Guilherme, 24/12, opção A: a tabela da RSSSF, sem o Moka)
    "2007/08": ("Olympique de Moka", "desistiu em 31/01/2008 e teve os resultados anulados (\"withdrew Jan 31, 2008; "
                                     "results annulled\"; campanha até ali: 12 jogos, 12 derrotas, 2-52)"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "1957": ["Título dividido entre o FC Dodo e os Faucons (\"FC Dodo (Curepipe) and Faucons [shared]\"; as Wikipédias "
             "en, fr e pt também dão os dois): o FC Dodo na coluna campeao e os Faucons na co_campeao, sem vice (D-07)."],
    "2001": ["A RSSSF dá duas tabelas: a dos resultados conhecidos (linha 331), que fecha com os jogos, e a divulgada "
             "(\"Reported Table\", linha 345), que é a classificação e difere em 7 linhas. A página marca com \"?\" a "
             "alternativa de alguns placares, e quatro delas explicam quase tudo: Grand Port 3-0 US BBRH \"[0-3?]\" (a "
             "linha do US Beau-Bassin/Rose Hill fecha), Rivière du Rempart 3-1 Maurice Espoir \"[1-3?]\" (as linhas do "
             "AS Rivière du Rempart e do Maurice Espoir fecham), Quatre-Bornes 3-1 Black River \"[3-0?]\" (as linhas do "
             "AS Quatre-Bornes e do Black River FC fecham) e ASPL 2000 1-0 Maurice Espoir \"[4-0?]\" (a do AS Port-Louis "
             "2000 fecha). Sem terceira fonte (a tabela da Wikipédia fr é a divulgada), os placares ficam os da página."],
    "2002": ["Divergência que fica (sem terceira fonte; a tabela da Wikipédia fr é a da RSSSF): o Faucon Flacq SC tem na "
             "tabela uma vitória e 2 gols a mais e um empate a menos que nos jogos, e o AS Rivière du Rempart uma vitória "
             "e 2 gols a menos e um empate a mais; nenhum placar trocado faz as duas linhas fecharem (os dois jogos entre "
             "eles são 0-1 e 0-0)."],
    "2003": ["Divergência que fica (sem terceira fonte; a tabela da Wikipédia fr é a da RSSSF): o Grand Port United tem "
             "na tabela 1 gol pró e 3 gols contra a mais, e o AS Quatre-Bornes 1 gol pró e 3 contra a menos; a página "
             "também diz que o AS Port-Louis 2000 \"are reported to have scored 28 goals\" (26 na tabela e nos jogos). O "
             "Grand Port United x Savanne SC da 1ª rodada (4-3) foi anulado (o Grand Port escalou um suspenso) e não "
             "foi refeito: os dois têm 10 jogos na tabela."],
    "2005/06": ["Super League: a tabela marca com \"[*14]\" os clubes cujos gols não contam a 14ª rodada (\"w/o goals rd "
                "14\"), e dois jogos dessa rodada só têm o vencedor (\"lt\"); o Pointe-aux-Sables Mates x US "
                "Beau-Bassin/Rose Hill da 14ª rodada não tem placar (\"[draw?]\") e fica de fora, como na tabela (13 "
                "jogos de cada um). Divergência que fica: o US Beau-Bassin/Rose Hill tem na tabela 1 gol pró e 1 contra "
                "a mais que nos jogos (sem terceira fonte: a Wikipédia fr só tem a fase preliminar)."],
    "2006/07": ["Divergência que fica (sem terceira fonte; a tabela da Wikipédia fr é a da RSSSF): o Curepipe Starlight SC "
                "tem na tabela 1 gol pró e 1 contra a menos que nos jogos (48-16; os jogos dão 49-17)."],
    "2016/17": [_INV.format(n="2 jogos", q=" (Roche-Bois Bolton City x Petite Rivière Noire FC e AS Rivière du Rempart x "
                                          "Grande Rivière Sud Est Wanderers)"),
                "Petite Rivière Noire FC x AS Rivière du Rempart (25/01/2017): RSSSF 1-1, ogol 3-0; fica o da RSSSF, "
                "que fecha com a tabela."],
    "2017/18": ["O ogol dá a data marcada dos jogos adiados (a RSSSF: \"round 10 played after round 15\", \"round 12 "
                "played after round 15\", \"round 14 played after round 18\") e o ano anterior em 5 jogos de 14/01/2018 "
                "(\"2017-01-14\"): casados pelo par de clubes e pelo placar (3º passo do outras_fontes); fica a data da "
                "RSSSF."],
    "2018/19": ["O ogol dá a data marcada dos jogos adiados (9 jogos, de 2 a 7 semanas antes da data da RSSSF): casados "
                "pelo par de clubes e pelo placar; fica a data da RSSSF."],
    "2020/21": ["O ogol lista os 90 jogos da temporada: os 64 jogados (casados com a RSSSF) e 26 marcados \"ANU\" "
                "(anulados: não foram jogados, a temporada parou em 08/03/2021)."],
    "2024": [_INV.format(n="2 jogos", q=" (Savanne SC x AS Vacoas-Phoenix e AS Vacoas-Phoenix x Chebel Citizens SC)"),
             "O ogol só tem 59 dos 91 jogos (de 10/02 a 15/06/2024)."],
    "2024/25": ["O ogol dá 0-0 em 11 jogos de janeiro a março de 2025 que a RSSSF tem com outro placar (placar não "
                "preenchido no ogol) e o placar ao contrário, com o mesmo mando, em 5 jogos (abril e maio de 2025); fica o "
                "da RSSSF, que fecha com a tabela."],
}
