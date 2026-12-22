"""Correções e explicações da coleta do 3º nível peruano (per-3), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # oitavas de 2014: a ida Sport Aguila x Player Villafuerte (2-1 no campo) foi dada 3-0 ao Sport Aguila; a nota da
    # página ("* Sport Aguila won the game board by 3-0 ...") era lida como jogo
    ("peru2014", 1730): ("2-1*/ 2-0", "2-1 / 2-0  [Awd 3-0]",
                         "a ida (2-1 no campo) foi dada 3-0 ao Sport Aguila (nota * da página): o asterisco quebrava a linha"),
    ("peru2014", 1734): ("* Sport Aguila won the game board by 3-0 because they did not meet Villafuerte Player fielding an "
                         "Under-18 player .", "",
                         "nota da página (a ida dada 3-0 ao Sport Aguila), não é jogo: entra na linha da ida"),
}
_VICE = "o link do jogo na Wikipédia é o Deportivo Municipal de Vice (Piura), não o de Lima"
_PANGOA = "o link do jogo na Wikipédia é o Deportivo Municipal Pangoa (Junín), não o de Lima"
CORRIGE: dict[tuple[str, str], dict] = {
    # 2024: dois "Deportivo Municipal" nos dezesseis avos da Copa Perú (o nome mostrado é o mesmo; o link, não)
    ("2024", "wiki-es_2024:2261"): {"m": "Deportivo Municipal de Vice", "motivo": _VICE},
    ("2024", "wiki-es_2024:2275"): {"v": "Deportivo Municipal de Vice", "motivo": _VICE},
    ("2024", "wiki-es_2024:2638"): {"m": "Deportivo Municipal Pangoa", "motivo": _PANGOA},
    ("2024", "wiki-es_2024:2653"): {"v": "Deportivo Municipal Pangoa", "motivo": _PANGOA},
    # 2026: os dois jogos José María Arguedas x ANBA Perú (7ª e 16ª rodadas) foram dados 0-3 depois da exclusão do José
    # María Arguedas; a página põe o da 7ª sob "[Oct 10]", a data da 16ª: ele fica sem data
    ("2026", "peru2026:2002"): {"data": None, "motivo": "jogo da 7ª rodada não jogado (dado 0-3 depois da exclusão do "
                                "José María Arguedas): a página o põe sob \"[Oct 10]\", a data da 16ª rodada; fica sem data"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_ETAPA = ("Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e "
          "departamental ficam de fora")
_NACIONAL = ("Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, "
             "sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora")
_IDA_VOLTA = ("ida e volta numa linha só na RSSSF (\"Nov 04/12  A - B  1-0 / 0-1\"): os dois placares do lado do primeiro "
              "clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta")
EXPLICACOES: dict[str, list[str]] = {
    **{str(a): [_ETAPA + "; das oitavas à final.", _IDA_VOLTA] for a in range(2006, 2015)},
    "2008": [_ETAPA + "; das oitavas às quartas e a fase final (um quadrangular em Lima: a \"Final\" da página).", _IDA_VOLTA],
    "2012": [_ETAPA + "; das oitavas à final, com a pré-semifinal U.T.C. x Académicos Alfred Nobel (jogo extra mandado "
             "pela federação: nota 2 da página). O Binacional foi desclassificado e o Deportivo Credicoop passou às quartas "
             "(nota 1).", _IDA_VOLTA],
    "2015": [_NACIONAL + "; da repescagem (segunda fase) à final.", _IDA_VOLTA],
    "2016": [_NACIONAL + "; da repescagem às quartas e a fase final (um quadrangular: a \"Final\" da página).", _IDA_VOLTA],
    "2017": [_NACIONAL + "; da repescagem às quartas e a fase final (quadrangular).", _IDA_VOLTA],
    "2018": [_NACIONAL + "; da repescagem às quartas e a fase final (quadrangular). A liguilla da promoção (o vice e o 3º "
             "da Copa Perú contra clubes da Liga 2) fica de fora.", _IDA_VOLTA],
    "2019": [_NACIONAL + "; dos dezesseis avos às quartas e a fase final (quadrangular). A liguilla da promoção (contra "
             "clubes da Liga 2) fica de fora.", _IDA_VOLTA],
    "2021": ["Copa Perú da pandemia, com formato próprio: entram as fases nacionais (segunda e terceira fases, em jogo "
             "único; a liguilla de 8 em Lima; os play-offs: preliminar, semifinal e final). A primeira fase (regional, ida e "
             "volta) fica de fora (opção B).",
             "ADT x Unión Juventud (segunda fase): 0-0 e 5-6 nos pênaltis no campo; dado 3-0 ao ADT (\"[Awd 3-0]\" da página)."],
    "2022": [_NACIONAL + "; dos dezesseis avos às quartas e a fase final (quadrangular).", _IDA_VOLTA],
    "2023": [_NACIONAL + "; dos dezesseis avos à final, da Wikipédia em espanhol (a RSSSF não tem um jogo dos dezesseis avos)."],
    "2024": [_NACIONAL + "; dos dezesseis avos à final, da Wikipédia em espanhol (a página da RSSSF não tem a Copa Perú)."],
    "2025": ["Liga 3 inteira. O Rauker FC desistiu: a tabela publicada lhe dá 16 derrotas por 0-3, mas a página só lista 2 "
             "desses jogos; daí as diferenças da tabela do grupo C (os clubes que \"perdem\" 2 jogos são os que tinham o "
             "Rauker pela frente).",
             "O desempate pela vaga na Liga 2 (\"Requalification\": o vice Estudiantil CNI contra o ANBA Perú, da Copa Perú) "
             "é a fase \"Desempate do acesso\": não conta na tabela, e o ANBA Perú fica fora da classificação."],
    "2026": ["Liga 3: a primeira fase da RSSSF; a segunda fase (a RSSSF tem 44 dos jogos; a Wikipédia, 47), as quartas, as "
             "semifinais e a final da Wikipédia em espanhol (na RSSSF, ainda \"?  -  ?\"). A \"Tradición Copera 2026\" que vem "
             "depois na página (torneio da LINFA) fica de fora.",
             "Mudanças de nome durante a temporada (notas da RSSSF): Construcción Civil -> Ucayali FC, Juventud Alfa -> Valle "
             "Sagrado FC, Alto Rendimiento JVM -> Corazón de León, FCR San Antonio -> Sporting Company: um clube só, com o "
             "nome de 2026. O José María Arguedas (junho) e o Corazón de León (agosto) foram excluídos pela LINFA: os jogos "
             "que faltavam saem 0-3 (\"awarded\")."],
}
