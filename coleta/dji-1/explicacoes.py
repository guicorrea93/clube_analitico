"""Correções e explicações da coleta do campeonato do Djibuti, edição a edição (entram no relatório).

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
CORRIGE: dict[tuple[str, str], dict] = {}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2005/06", "dji06:31"): ("tabela depois da 3ª rodada, só com a linha do 1º completa (as outras sem os números): não "
                              "é a final"),
}
_CDE = ("O campeão da lista é o CDE (AS Compagnie Djibouti-Ethiopie, CDE/Colas): pela decisão do Guilherme (24/12, opção "
        "A), é o mesmo clube do AS Arta/Solar7 (\"AS CDE/Arta were renamed Arta/SIHD\", 2016/17).")
_FNS = ("O campeão da lista é a Force Nationale Securité (FNS): pela decisão do Guilherme (24/12, opção A), é o mesmo "
        "clube da Force Nationale de Police (a lista: \"Force Nationale de Police [includes Force Nationale Securité]\").")
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}; fica o mando da RSSSF."
_DATAS = ("O ogol dá outra data (de {d}) em {n} jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento "
          "foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).")
_PLACAR = ("O ogol dá outro placar em {n}{q}; fica o da RSSSF, que fecha com a tabela final da página.")
EXPLICACOES: dict[str, list[str]] = {
    "1988": [_CDE],
    "1994": [_FNS],
    "1995": [_FNS],
    "1996": [_FNS + " A RSSSF e a Wikipédia en rotulam \"1996\" e depois \"1996/97\" (o ogol: 1995/96 e 1996/97)."],
    "1996/97": ["As Wikipédias fr e pt dão a FNP/FNS campeã; a RSSSF (que diz seguir a federação desde 1996/97) e a "
                "Wikipédia en dão as Forces Armées Djiboutiennes (FAD): fica a RSSSF (decisão do Guilherme, 24/12, "
                "opção A)."],
    "1997/98": ["As Wikipédias fr e pt dão a FNP/FNS campeã; a RSSSF e a Wikipédia en dão o CDE: fica a RSSSF (decisão do "
                "Guilherme, 24/12, opção A).", _CDE],
    "1998/99": ["A Wikipédia pt chama o campeão de Force Nationale Securité; a RSSSF, de Force Nationale de Police: o mesmo "
                "clube."],
    "1999/00": ["A Wikipédia fr dá o AS Arta/Solar7 (o CDE) campeão e a pt o CDE; a RSSSF e a Wikipédia en dão o AS "
                "Boreh: fica a RSSSF (decisão do Guilherme, 24/12, opção A)."],
    "2001/02": ["\"Barwako\" (Osman Darar 2-4 Barwako, rodada 14) é o Fratacci: \"Fratacci (Balbala) (new name for promoted "
                "club FC Barwaqo)\". O \"M2I Bilal\" dos jogos e das tabelas é o \"ETS Bilal\" da lista dos participantes."],
    "2003/04": ["O \"Al-Gamil\" da tabela de 31/03 é o FC Kartileh (na copa de 2007/08: \"Kartileh-Al Gamil\"; em 2004/05 a "
                "página dá \"Al Gamil (?)\" num jogo do Poste, com o Kartileh na lista de jogos): a conferir."],
    "2004/05": [_CDE],
    "2006/07": [_CDE],
    "2007/08": ["O 2º, \"Kartileh FC (aka Sheraton Hôtel (?))\", fica como o FC Kartileh (a própria página duvida do "
                "\"aka Sheraton Hôtel\"; o Sheraton Hôtel de 2005/06 fica separado)."],
    "2009/10": ["A tabela da página é \"Top Final (?) Table\", com o 2º e o 3º com 17 jogos: o vice (AS Ali Sabieh, à "
                "frente da Guelleh Batal com os mesmos 32 pontos) é o da página."],
    "2013/14": ["O ogol chama o Horizon Djibouti de \"Onead\" (com o código do ONEAD, que não jogou a 1ª divisão em "
                "2013/14) nos 18 jogos dele: mesmas datas e mesmos placares da RSSSF.",
                _INV.format(n="1 jogo (AS Ali Sabieh x Gendarmerie Nationale, 21/02/2014)")],
    "2017/18": [_DATAS.format(d="10 a 15 dias", n=5)],
    "2019/20": [_DATAS.format(d="29/06/2020, um mês antes", n=5)],
    "2020/21": [_INV.format(n="2 jogos (Q5 x AS Ali Sabieh, 27/02/2021, e AS Port x AS Ali Sabieh, 15/04/2021)")],
    "2021/22": [_PLACAR.format(n="1 jogo", q=" (AS Ali Sabieh x EAD, 07/04/2022: o ogol 1-0, a RSSSF 0-1)")],
    "2023/24": [_PLACAR.format(n="12 jogos", q=" (9 deles 0-0)"),
                _DATAS.format(d="2 a 5 semanas antes, nos jogos de 15/04 a 11/05/2024", n=19)],
    "2024/25": [_PLACAR.format(n="4 jogos", q=" (2 deles 0-0)"), _DATAS.format(d="15 a 21 dias antes", n=2)],
    "2025/26": [_PLACAR.format(n="3 jogos", q=""), _DATAS.format(d="14 dias antes", n=2),
                _INV.format(n="1 jogo (Garde Républicaine x Garde Côtes, 03/01/2026)") +
                " Um jogo do ogol vem sem placar (Gendarmerie x AS Arta/Solar7)."],
}
