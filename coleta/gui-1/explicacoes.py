"""Correções e explicações da coleta da 1ª divisão da Guiné, edição a edição (entram no relatório).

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
    ("guinea06", 406): ("abd Athlético", "awd Athlético",
                        "AS Kaloum Star x Atlético Coléah, abandonado aos 85' (0-0), foi dado 3-0 ao Kaloum (\"3-0 awarded\"): "
                        "vale o placar dado, que a tabela da fase final conta"),
    ("guinea06", 147): ("w-l  Soumba  [bt]", "l-w  Soumba  [lt]",
                        "CI Kamsar x Soumba FC (rodada 7): a página dá \"bt\" (vitória do Kamsar), mas a tabela da 1ª fase dos "
                        "dois clubes conta vitória do Soumba (Kamsar 5 vitórias e 7 derrotas, Soumba 3 e 7); só o vencedor é "
                        "conhecido, os gols não mudam"),
    ("guinea08", 41): ("Kaloum dns;", "Kaloum dns; annulled; Kaloum excluded]",
                       "a nota do COK x AS Kaloum Star continua na linha de baixo (\"annulled; Kaloum excluded\"): vai para "
                       "a linha do jogo dela"),
    ("guinea08", 42): ("annulled; Kaloum excluded]", "",
                       "(continuação da nota da linha de cima; sem isso o Horoya AC x Atlético Coléah saía anulado)"),
    ("guinea09", 122): ("abd AS Baraka", "0-1 AS Baraka",
                        "Espoir de Labé x AS Baraka Djoma, abandonado aos 88' com 0-1: \"result stood\" (o placar valeu, e a "
                        "tabela da página conta o jogo)"),
    ("guinea2011", 158): ("1-2 Ashanti GB", "0-1 Ashanti GB",
                          "ASFAG x Ashanti GB: a página dá 1-2 \"[or 0-1?]\"; o 0-1 fecha com a tabela final dos dois "
                          "clubes (18-16 e 19-17)"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2008": ("AS Kaloum Star", "excluído na 1ª rodada (\"annulled; Kaloum excluded\"; a tabela da rodada 2: \"excluded\"; "
                               "a copa também: \"AS Kaloum Star excluded\") e rebaixado; os 4 jogos dele que a página traz "
                               "depois, marcados \"(?!)\" (dois com o Fello Star em dois dias), ficam anulados com os outros"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1998": ["só 3 jogos e as tabelas dos grupos com os pontos (sem a ordem final): a classificação é só o campeão da "
             "lista (AS Kaloum Star)"],
    "1999/00": ["jogos dos dois grupos incompletos e tabelas sem números (só a ordem): a classificação é só o campeão da "
                "lista (Horoya AC)"],
    "2001": ["só os jogos do Satellite FC e a final (Horoya AC 3-1 Satellite FC): a classificação é só o campeão da "
             "lista"],
    "2002": ["só os jogos do Satellite FC, as duas primeiras rodadas e a final (abandonada; no jogo de novo, Satellite FC "
             "3-2 AS Kaloum Star): a classificação é só o campeão da lista"],
    "2003": ["só os jogos do Satellite FC e as tabelas da rodada 7 (só os pontos): a classificação é só o campeão da "
             "lista; a página: \"ASFAG entered African Champions league 2004 so presumably won championship\""],
    "2004/05": ["a classificação é a tabela final da fase final (6 clubes, só os pontos; a 2ª volta foi boicotada pelos "
                "clubes); os rebaixados da 1ª fase (ASM Sangarédi, Gangan FC, CI Kamsar e Etoile de Guinée) não estão "
                "nela"],
    "2007": ["a página só traz o 1º e o 2º da tabela final (AS Kaloum Star 62, Fello Star 57) e os rebaixados (Soumba FC e "
             "Sifo FC)"],
    "2008": ["a página só traz os três primeiros da tabela final (Fello Star 49, Horoya AC 45, CI Kamsar 45); rebaixados "
             "pela página: CO Kakandé e AS Kaloum Star (excluído na 1ª rodada; os jogos dele foram anulados), fora da "
             "classificação"],
    "2008/09": ["a classificação é a \"Reported Final Table\" (só os pontos e o saldo); a tabela com os números é a "
                "\"based on known results\", que a conferência usa: o Espoir de Labé fica com 1 gol sofrido a menos "
                "(\"also reported\" nos placares do clube; sem terceira fonte)"],
    "2009/10": ["AS Baté Nafadji: 1 gol sofrido a mais nos jogos que na tabela (a página avisa: \"missing goals of a number "
                "of matches\"); sem terceira fonte"],
    "2017/18": ["Hafia FC e Fello Star não fecham com a tabela (44-23 x 43-21 e 27-32 x 25-31), que a Wikipédia confirma: "
                "o Hafia FC 3-2 Fello Star (\"possibly later awarded 2-0\") ou o Fello Star 0-2 Hafia FC está diferente "
                "na fonte da tabela; sem fonte para dizer qual, ficam os placares da página"],
}
for _t in ("2012/13", "2013/14", "2014/15"):
    EXPLICACOES.setdefault(_t, []).append("mando repetido em algum confronto (é o da página; a tabela fecha)")
