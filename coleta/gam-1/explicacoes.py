"""Correções e explicações da coleta do campeonato nacional da Gâmbia, edição a edição (entram no relatório).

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
    # 2003/04: " 9. Starlight Gunners FC  18  2  5 10  14-32  11" (2+5+10 não dá 18): a linha não era lida e a tabela se
    # partia; os jogos da página e a Wikipédia dão 11 derrotas (os 11 pontos fecham com 2 vitórias e 5 empates)
    **{("gamb04", n): ("18  2  5 10  14-32", "18  2  5 11  14-32",
                       "erro de digitação: 2+5+10 não dá 18 jogos; a soma dos jogos da página e a tabela da Wikipédia dão "
                       "11 derrotas") for n in (27, 243)},
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2000/01, rodada 3: "SL Gunners  awd Gamtel  [awarded to Gamtel as SL Gunners used ineligible player]": a vitória é do
    # Gamtel (o leitor comum lia o "awd" sem placar como derrota dos dois)
    ("2000/01", "gamb01:43"): {"vitoria": "v", "motivo": "vitória dada ao Gamtel (\"awarded to Gamtel as SL Gunners used "
                                                         "ineligible player\"), sem placar"},
    # 2007, rodada 16: "Real  awd Wallidan  [awarded to Real; originally 1-1]": o leitor comum tomava o 1-1 de campo pelo
    # placar dado (empate); a tabela final conta a vitória do Real sem gols (Real 10-5-3, 15-6; Wallidan 9-5-4, 16-12)
    ("2007", "gamb07:214"): {"vitoria": "m", "motivo": "vitória dada ao Real de Banjul (\"awarded to Real; originally "
                                                       "1-1\"); a tabela final conta a vitória sem os gols"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1998/99", "gamb99:16"): "tabela depois da 9ª rodada (de 18): não é a final (é a classificação incompleta)",
    ("1998/99", "gamb99:100"): "tabela depois da 9ª rodada (de 18), repetida: não é a final",
    ("1999/00", "gamb00:16"): "tabela de 07/06 (14 rodadas de 18): não é a final (dá do 4º ao 10º da classificação)",
    ("1999/00", "gamb00:111"): "tabela de 07/06 (14 rodadas de 18), repetida: não é a final",
    ("2000/01", "gamb01:131"): "tabela depois da 13ª rodada (de 18): não é a final",
    ("2002/03", "gamb03:146"): "tabela calculada pela RSSSF com os jogos conhecidos (\"based on known results\"): não é a final",
    ("2007", "gamb07:162"): "tabela depois da 11ª rodada (de 18): não é a final",
}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "1995/96": ["A classificação traz o campeão (Hawks) em 1º e os outros participantes na ordem da página, sem posição; "
                "os rebaixados (Flamenins e Saraba) pela marca \"(relegated)\" da página."],
    "1996/97": ["A classificação traz o campeão (Real de Banjul) em 1º e os outros participantes na ordem da página, sem "
                "posição; os rebaixados (Armed Forces e Augustinians) pela marca \"(relegated)\" da página."],
    "1997/98": ["A classificação traz o campeão (Real) em 1º e os outros participantes na ordem da página, sem posição; os "
                "rebaixados pela nota da página (SITUACAO_FIXA). O jogo da rodada final \"Mass Sosseh --- Wallidan\" "
                "fica de fora (sem resultado)."],
    "1998/99": ["A classificação é a tabela depois da 9ª rodada: as posições valem, os números (9 jogos) ficam na "
                "observação; os rebaixados pela nota da página (SITUACAO_FIXA). Sem vice: a página só diz \"ahead of "
                "Wallidan and Real\". Os jogos da 4ª rodada \"[inferred]\" (inferidos pela RSSSF) e o \"Wallidan 3-0 Steve "
                "Biko [originally reported 1-4; awarded?]\" entram como a página dá. Os jogos de 23/05 (\"Wallidan - Ports "
                "Authority\" e outros, sem resultado) ficam de fora."],
    "1999/00": ["Classificação: o 1º ao 3º pelo topo da tabela final (Real 35, Hawks 34, Wallidan 30, com jogos, vitórias, "
                "empates e derrotas, sem os gols); do 4º ao 10º, as posições da tabela de 07/06 (os números dela ficam na "
                "observação). Os \"Missing Matches (home/away unknown)\" e as rodadas 7 e 9 trazem muitos jogos só com o "
                "vencedor (\"bt\"/\"lt\") ou só \"drw\"; os \"Missing Matches\" entram com o mando da página, que a própria "
                "página diz não saber."],
    "2000/01": ["A classificação é a tabela final da página, sem os gols (jogos, vitórias, empates, derrotas e pontos). Os "
                "jogos com \"---\" ou \"-\" (sem resultado) ficam de fora; o SL Gunners x Gamtel da 3ª rodada é vitória "
                "dada ao Gamtel (CORRIGE)."],
    "2001/02": ["Classificação: o 1º ao 3º (com jogos, vitórias, empates, derrotas e pontos) e o 8º ao 10º (só os jogos) pela "
                "tabela final da página; do 4º ao 7º, a ordem da tabela depois da 11ª rodada (Bakau United 17 pontos, "
                "GAMTEL 15, GPA 15, Steve Biko 13), que fica na observação."],
    "2002/03": ["A classificação é a tabela da 14ª rodada (só os pontos, na observação); o vice (Sait Matty) e os rebaixados "
                "(GAMTEL e Flamemins) pelas notas da página (VICE_PAGINA, SITUACAO_FIXA): na tabela da 14ª rodada o GAMTEL "
                "estava em 8º, acima da linha do rebaixamento."],
    "2003/04": ["A linha do Starlight na tabela final (\"18  2  5 10\", que não soma 18) foi consertada para 11 derrotas, "
                "como a soma dos jogos da página e a tabela da Wikipédia (CONSERTA_TEXTO)."],
    "2005": ["A tabela final (\"w/o some goals\") fecha com a soma dos jogos: os seis jogos só com o vencedor contam como "
             "vitória sem gols; o saldo real entre colchetes da página fica de fora."],
    "2006": ["A tabela da página fecha com a soma dos 81 jogos conhecidos (é a tabela deles, não a final completa); é a "
             "classificação, com o GPA campeão."],
    "2007": ["A tabela final fecha com a soma dos jogos depois do CORRIGE do Real x Wallidan da 16ª rodada (vitória dada ao "
             "Real, sem os gols); os nove jogos só com o vencedor (\"bt\"/\"lt\", alguns \"by 1 goal?\") contam sem gols, "
             "como a tabela (\"missing goals from 12 matches\")."],
    "2009": ["O Sait Matty virou Africell em 08/04/2009 (\"on Apr 8 Africell-Sait Matty FC changed name to Africell FC\"): "
             "os jogos com os dois nomes são do mesmo clube (o Africell da tabela final)."],
    "2021/22": ["O play-off de acesso e rebaixamento (o 14º, GAMTEL, com clubes da 2ª divisão) fica de fora (decisão do "
                "Guilherme); o GAMTEL ganhou e ficou (\"all remain at former level\").",
                "O ogol tem \"Steve Biko 1-0 Gambia Ports Auth\" em 02/02/2022, que não casa: a RSSSF dá \"Gambia Ports "
                "Authority 0-1 Steve Biko\" em 25/01 (o mesmo jogo com o mando trocado e outra data); fica a RSSSF.",
                "O ogol chama o Elite United de \"Sporting Real FC\" (os 19 jogos batem em data e placar)."],
    "2017/18": ["Bombada x Brikama United: abandonado em 25/11/2017 com 0-2 e repetido em 15/02/2018 (1-2, \"[replay]\"); "
                "o ogol põe o 1-2 da repetição na data do abandonado."],
    "2023": ["O play-off de acesso e rebaixamento fica de fora; o GAMTEL, 14º, perdeu e caiu (\"Bombada promoted, GAMTEL "
             "relegated\": SITUACAO_FIXA).",
             _INV.format(n="1 jogo", q=" (Brikama United x Greater Tomorrow, 1-1 em 24/04)"),
             "O ogol põe sete jogos da rodada de 23 e 24/05 em 24 a 26/04, e o Waa Banjul x Marimoo de 26/04 em 24/05: "
             "casados pelo par de clubes e pelo placar (3º passo do outras_fontes); ficam as datas da RSSSF. Os dois "
             "placares diferentes no ogol (Fortune x Samger, Greater Tomorrow x Hawks) não mudam nada: a tabela da "
             "RSSSF fecha com os placares dela."],
    "2024/25": ["O play-off de acesso e rebaixamento fica de fora; o Gambia Armed Forces, 14º, perdeu e caiu (\"Gambia "
                "Armed Forces relegated\": SITUACAO_FIXA)."],
    "2025/26": ["O Today Makes Tomorrow, 14º, foi para o play-off de rebaixamento (\"Relegation Playoff\"), que a página "
                "não traz: fica sem situação.",
                "O ogol põe três jogos de 05/02/2026 em 05/01: casados pelo par de clubes e pelo placar; ficam as datas "
                "da RSSSF. BST Galaxy x Bombada (22/06): RSSSF 4-1, ogol 0-0; fica a RSSSF, que fecha com a tabela."],
    "2023/24": ["O play-off de acesso e rebaixamento fica de fora; o Wallidan, 14º, perdeu e caiu (\"Wallidan relegated\": "
                "SITUACAO_FIXA).",
                "Dois placares diferentes no ogol (Steve Biko x Marimoo, 0-0 na RSSSF e 0-4 no ogol; BST Galaxy x "
                "Bombada, 1-0 e 1-1): fica a RSSSF, que fecha com a tabela."],
    "2016/17": ["Samger 0-1 GPA: a página anota \"possibly later awarded to Samger\"; fica o 0-1, que fecha com a tabela "
                "final."],
}
