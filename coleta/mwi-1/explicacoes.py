"""Correções e explicações da coleta do campeonato do Malawi, edição a edição (entram no relatório).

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
    # 2004, "Top of Final Table": " 2.MTL Wanderers (Blantyre)   18 points behind" era lido como 18 pontos; vira nota
    ("malaw04", 371): ("18 points behind", "[18 points behind]", "\"18 points behind\" é a distância para o campeão, não "
                                                                 "os pontos do clube"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2005/06: "CIVO  n/p  Bullets  [both forfeited]", e a nota da tabela: "2 more losses than wins as CIVO-Bullets match
    # was awarded a forfeit against both" (a SULOM "declared the match forfeited for both")
    ("2005/06", "malaw05:370"): {"esp": "awd", "motivo": "não jogado e dado como derrota para os dois (\"SULOM eventually "
                                                         "declared the match forfeited for both\"; a tabela tem 2 "
                                                         "derrotas a mais que vitórias)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "1983": ["O campeão da lista é o \"Berec Power Pack (Blantyre)\", o mesmo clube do MDC United (\"Berec Power Pack "
             "were renamed MDC United\", página de 1986; a Wikipédia en: \"Berec Power Pack who, through a new sponsorship "
             "agreement, changed to MDC United\"). A contagem da lista da RSSSF separa os dois (decisão do Guilherme, "
             "23/12: um clube só)."],
    "2004": ["O MTL Wanderers fica em 2º sem pontos: \"18 points behind\" é a distância para o campeão (ver "
             "CONSERTA_TEXTO)."],
    "2008": ["Silver Strikers x CIVO United e ESCOM United x Eagle Strikers, marcados para 25/05 e não jogados (\"n/p\"), "
             "foram jogados depois (0-0 e 4-0, que a página também traz): as linhas de 25/05 ficam como não jogadas."],
    "2013/14": ["Mighty Wanderers x Silver Strikers de 28/12 (abandonado com 0-1 aos 61', tumulto com uma morte) foi "
                "repetido em 18/02 (1-2), que vale; as duas datas da repetição que não se cumpriram (05/01 e 26/01, "
                "\"n/p\") ficam como não jogadas. As punições viraram pontos tirados na temporada seguinte (ver 2014)."],
    "2014": ["A tabela da página já tira 9 pontos do Silver Strikers e 6 do Mighty Wanderers (\"because of scandal "
             "surrounding their final league match last season\"): fica como ajuste de pontos."],
    "2015": ["O play-off do rebaixamento (os três últimos pela vaga a mais da liga de 16, em março de 2016) entra como "
             "grupo do rebaixamento: FISD Wizards 2-1 Airborne Rangers; os outros dois jogos não foram jogados (o Dedza "
             "Young Soccer se recusou a jogar). O FISD Wizards ficou; o Airborne Rangers e o Dedza Young Soccer caíram "
             "(SITUACAO_FIXA)."],
    "2023": ["O ogol dá \"Mighty Wanderers 1-0 Karonga United\" em 04/11, onde a RSSSF tem o Mighty Tigers (o ogol já tem "
             "os dois jogos do Wanderers com o Karonga, em 04/06 e 20/09): erro de nome do ogol, fica a RSSSF. Os 4 "
             "placares diferentes no ogol ficam com a RSSSF (a tabela da página fecha com os jogos dela)."],
    "2024": [_INV.format(n="1 jogo", q=" (Silver Strikers x Civil Service United, 0-0, em 27/10)"),
             "Bangwe All Stars 1-0 Moyale Barracks (03/11): o ogol dá Moyale Barracks 1-0 Bangwe All Stars (o mando e o "
             "vencedor trocados); fica a RSSSF (a tabela da página fecha com os jogos dela).",
             "O ogol dá 0-0 em 12 jogos em que a RSSSF tem outro placar (e outros 2 placares diferentes) e outra data em "
             "8 jogos adiados (a RSSSF os põe na rodada, com a data em que foram jogados): fica a RSSSF, cuja tabela fecha "
             "com os jogos dela. O ogol não tem ficha do FOMO e do Creck Sporting (código \"999999\"), mas dá os nomes: "
             "os jogos casam pelo nome."],
}
