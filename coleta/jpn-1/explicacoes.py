"""Correções e decisões da coleta do Campeonato Japonês (jpn-1), sempre com o motivo.

- CONSERTA_JSL: erros de digitação das páginas da RSSSF da JSL, corrigidos antes da leitura:
  {ano da página: {(número da linha, texto errado): (texto certo, motivo)}}.
- AWD: jogos com o resultado decidido fora de campo (id do jogo na J.League -> motivo): entram como "awd", com o placar
  oficial; o de campo e os autores dos gols ficam na observação e em gols_texto (os gols não entram em gols.csv, porque
  não fecham com o placar oficial).
- ARTILHEIRO_GOLS: gols do artilheiro corrigidos na lista da Wikipédia: {temporada: (gols, motivo)}.
- EXPLICACOES: divergências e casos especiais de cada edição, já explicados (vão para a observação da edição e para o
  relatório): {temporada: texto}.
- TABELA_JSL: números da classificação que vêm do livro oficial da JSL (日本サッカーリーグ全史, pela Wikipédia em japonês)
  e não da tabela da RSSSF: {temporada: {clube: {coluna: valor}}}. O tabelas_publicadas.csv fica com a da RSSSF.
- SUSPENSO: jogos suspensos e completados depois (D-259): {id do jogo na J.League: (data do início, hora ou None, nota)};
  o jogo fica com a data do início e a nota; a do complemento (a do site da J.League) só ordena o id (data_ordem);
  a hora do complemento sai (RC5-606).
- SAIU_SEM_CAIR: clubes fora da edição seguinte sem rebaixamento: {(temporada, clube): nota na classificação}.
- MESMO_JOGADOR: o mesmo jogador com dois nomes nos autores da J.League, juntos só com prova (D-313):
  {(temporada, clube, nome na J.League): nome que fica}.
"""
from __future__ import annotations

CONSERTA_JSL: dict[int, dict[tuple[int, str], tuple[str, str]]] = {}

EXPLICACOES: dict[str, str] = {
    "1966": "a tabela de confrontos da RSSSF dá 4 gols a menos ao Yawata (Nippon Steel Yawata) contra o Hitachi (Kashiwa "
            "Reysol) do que a tabela final (33-16 e 24-28, iguais na Wikipédia em japonês, que cita o livro oficial da JSL): "
            "um dos dois jogos entre eles (Yawata 2-1 Hitachi ou Hitachi 1-2 Yawata) deveria ter 4 gols a mais do Yawata, sem "
            "mudar o vencedor. Nenhuma fonte pública tem o placar; os jogos ficam como a RSSSF escreve e a classificação é a "
            "tabela final",
    "1971": "a tabela de confrontos da RSSSF tem 2 gols a menos que a tabela final: um do Furukawa (JEF United Chiba) e um do "
            "Nippon Kokan (NKK), sofridos pelo Yanmar (Cerezo Osaka) e pelo Hitachi (Kashiwa Reysol), um cada. Há dois jeitos "
            "de encaixar (Furukawa x Yanmar e Nippon Kokan x Hitachi, ou Furukawa x Hitachi e Nippon Kokan x Yanmar), sem mudar "
            "vencedor; nenhuma fonte pública tem o placar. Os jogos ficam como a RSSSF escreve e a classificação é a tabela final",
    "1973": "a tabela de confrontos da RSSSF tem 1 gol a menos para o Yanmar (Cerezo Osaka) e 1 a menos para o Furukawa (JEF "
            "United Chiba) do que a tabela final: um dos jogos entre os dois (Furukawa 0-0 Yanmar ou Yanmar 1-2 Furukawa) deveria "
            "ter um gol a mais de cada lado, sem mudar o resultado. Nenhuma fonte pública tem o placar; os jogos ficam como a "
            "RSSSF escreve e a classificação é a tabela final",
    "1980": "a tabela da RSSSF (igual à soma da tabela de confrontos) tem 1 gol a mais de cada lado num jogo entre a Fujita "
            "(Shonan Bellmare) e o Furukawa (JEF United Chiba): o livro oficial da JSL (日本サッカーリーグ全史, pela Wikipédia "
            "em japonês) dá 33-19 e 26-21, e a média de 2,92 gols por jogo (263 em 90) que ele publica só fecha assim. "
            "Nenhuma fonte pública tem o placar; os jogos ficam como a RSSSF escreve e a classificação usa os gols do livro "
            "(revisão de 03/12/2026, JPN1-001)",
    "1981": "a tabela da RSSSF (igual à soma da tabela de confrontos) tem 1 gol a mais do Hitachi (Kashiwa Reysol) contra a "
            "Mazda (Sanfrecce Hiroshima): o livro oficial da JSL (日本サッカーリーグ全史, pela Wikipédia em japonês) dá 22-27 e "
            "15-27, e a média de 2,38 gols por jogo (214 em 90) que ele publica só fecha assim. Nenhuma fonte pública tem o "
            "placar; os jogos ficam como a RSSSF escreve e a classificação usa os gols do livro (revisão de 03/12/2026, "
            "JPN1-001)",
}

TABELA_JSL: dict[str, dict[str, dict[str, int]]] = {
    "1980": {"Shonan Bellmare": {"gols_pro": 33, "gols_contra": 19}, "JEF United Chiba": {"gols_pro": 26, "gols_contra": 21}},
    "1981": {"Kashiwa Reysol": {"gols_pro": 22}, "Sanfrecce Hiroshima": {"gols_contra": 27}},
}

AWD: dict[str, str] = {
    "25153": "placar de campo 2-3; a J.League registra 0-3 para o Shonan (a tabela oficial conta 0-3, e o ogol marca o jogo "
             "como decisão administrativa)",
}

# parecer da revisão de 02/01/2027 (RC5-662, D-313): o site da J.League escreve o Frank Ordenewitz (JEF United Ichihara)
# de dois jeitos, pelo apelido "Otze" (7 gols em 1993; 15 em 1994) e "Ordenewitz" (15 em 1994). A Wikipédia en (Frank
# Ordenewitz, wikipedia/en_Frank_Ordenewitz.txt) dá o apelido ("Mach et, Otze!") e, no JEF, 7 gols na J1 de 1993 e 30
# na de 1994, artilheiro da liga (J-League Top Scorer: 1994, 30 goals): 7 + 15 + 15. Fica "Ordenewitz", o nome dos
# outros gols dele
MESMO_JOGADOR: dict[tuple[str, str, str], str] = {
    ("1993", "JEF United Chiba", "Otze"): "Ordenewitz",
    ("1994", "JEF United Chiba", "Otze"): "Ordenewitz",
}

ARTILHEIRO_GOLS: dict[str, tuple[int, str]] = {
    "2001": (24, "a lista de campeões da Wikipédia dá 20 gols ao Will (Consadole Sapporo); os jogos oficiais da J.League "
                 "somam 24, como a página da temporada na Wikipédia em inglês e a ficha dele na Wikipédia em japonês"),
}


# RC5-606 (D-259): o site da J.League dá os dois com a data do complemento (e o público do início); as datas, as horas e os
# públicos são os da Wikipédia em japonês, "Jリーグの試合中止例" (data/cache/revisao/RC6/AS22/jawiki_Jleague_chushi.txt)
SUSPENSO: dict[str, tuple[str, str | None, str]] = {
    "11840": ("2009-09-12", "19:04",
              "suspenso em 12/09/2009 (1-3, parado aos 74' pela chuva) e completado em 07/10/2009; público do jogo de "
              "12/09 (no complemento, 3.895) (Wikipédia ja, Jリーグの試合中止例; a en, 2009 J.League Division 1, igual)"),
    "30700": ("2024-08-24", None,
              "suspenso em 24/08/2024 (1-0 no intervalo, pelo temporal com raios) e completado em 22/11/2024 (o 2º tempo); público do "
              "jogo de 24/08 (no complemento, 20.214) (Wikipédia ja, Jリーグの試合中止例)"),
}

# saídas sem rebaixamento (a marca de rebaixado sai do "não está na edição seguinte"; a nota vai para a classificação)
SAIU_SEM_CAIR: dict[tuple[str, str], str] = {
    ("1976", "Eidai Industries"): "desfeito no fim de 1976; o Fujitsu ficou com a vaga (RSSSF jap76: \"Disbanded: Eidai "
                                  "Industries; replaced by Fujitsu\")",
    ("1998", "Yokohama Flügels"): "fechou no fim de 1998, na fusão com o Yokohama Marinos (RSSSF jap98: \"at the end of "
                                  "the season Yokohama Marinos (former Nissan) will merge with Yokohama Flugels\")",
}
# 1991/92, a última JSL: os 4 que não entraram na J.League de 1993 foram para a JFL (não é rebaixamento; RSSSF jap92)
_JFL = "não entrou na J.League de 1993 e foi para a 1ª divisão da JFL (RSSSF jap92: \"{}; to JFL1\")"
SAIU_SEM_CAIR.update({
    ("1991/92", "Júbilo Iwata"): _JFL.format("became Jubilo Iwata"),
    ("1991/92", "Consadole Sapporo"): _JFL.format("later into Consadole Sapporo"),
    ("1991/92", "Kashiwa Reysol"): _JFL.format("became Kashiwa Reysol"),
    ("1991/92", "Honda FC"): _JFL.format("became Honda Giken Hamamatsu"),
})
