"""Correções e explicações da coleta do campeonato nacional do Togo, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- OBS_JOGO: observação de um jogo, pela fonte: (temporada, fonte_id) -> texto (2011/12: os placares do Flashscore que não
  fecham com a tabela da RSSSF).
- NOTAS_PESQUISA: as notas da pesquisa de pendências de fonte de 25/12/2026 (Flashscore, artilheiros, o que ficou sem
  fonte), somadas às EXPLICACOES.
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1997: "11.Gbohloe-su (Aného)  22   3 10  8  11-21  19": vitórias, empates e derrotas somam 21 em 22 jogos (o leitor
    # recusava a linha e o clube sumia da tabela); os pontos (19 = 3 x 3 + 10) e a tabela inteira (79 vitórias e 78
    # derrotas) pedem uma derrota a mais
    ("togo97", 24): ("22   3 10  8", "22   3 10  9",
                     "a linha soma 21 jogos (3 + 10 + 8) em 22; os pontos (19) e a tabela inteira (79 vitórias, 78 derrotas) "
                     "pedem 9 derrotas"),
}
_CAS = ("o resultado dado foi revogado pelo CAS em fevereiro de 2010 (\"awarded revoked by CAS in Feb 2010\"): vale o "
        "placar de campo, como na tabela final (o Maranatha campeão)")
CORRIGE: dict[tuple[str, str], dict] = {
    # 2001, Super Division: "AS Douanes  awd Maranatha  [abandoned at 1-1 in 89' ...; awarded 0-3 to Maranatha]": a nota
    # em três linhas; o leitor lia uma derrota para os dois
    ("2001", "togo01:226"): {"oficial": (0, 3), "motivo": "vitória de 3-0 dada ao Maranatha (\"awarded 0-3 to Maranatha\"; "
                                                          "abandonado com 1-1 aos 89' por invasão de campo), como na tabela"},
    # 2005/06: "Sémassi  n/p Tchaoudjo  [3-0 awarded; Tchaoudjo dns]": o "n/p" é a vitória dada ao Semassi
    ("2005/06", "togo06:309"): {"oficial": (3, 0), "motivo": "vitória de 3-0 dada ao Semassi (\"3-0 awarded; Tchaoudjo "
                                                            "dns\"), como na tabela (28 jogos do Semassi)"},
    # 2009: os dois jogos do Maranatha com jogador irregular, dados aos adversários e devolvidos pelo CAS
    ("2009", "togo09:282"): {"oficial": None, "motivo": _CAS},
    ("2009", "togo09:295"): {"oficial": None, "motivo": _CAS},
    # 2013: "Tchaoudjo  0-3 Maranatha  [apparently awarded; originally reported 0-1]": o 0-3 é o placar dado e o 0-1 o
    # de campo (o leitor lia o contrário)
    ("2013", "togo2013:98"): {"oficial": (0, 3), "campo": (0, 1),
                              "motivo": "o 0-3 é o placar dado (\"apparently awarded\") e o 0-1 o de campo (\"originally "
                                        "reported 0-1\"); a tabela conta o 0-3"},
    # 2014: "ASKO  awd Gbikinti  [awarded 0-3 against both clubs; both forfeited]": a tabela conta 3 gols contra cada um
    ("2014", "togo2014:255"): {"gc_ambos": 3, "motivo": "derrota por 0-3 para os dois (\"awarded 0-3 against both clubs\"): a "
                                                        "tabela conta um jogo, uma derrota e 3 gols contra para cada"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # 2005/06: "16. Kakadlé FC (Défalé)  Withdrew  Relegated": não jogou nenhum jogo (os três primeiros "n/p", "Kakadlé
    # dns") e não conta na tabela
    "2005/06": ("Kakadlé", "desistiu no começo da temporada (\"Withdrew\"; os jogos com \"Kakadlé dns\") e caiu"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
_OG_ANO = ("O ogol (2ª fonte) põe {n} jogos um ano depois ({q}) e dá outra data, de dias ou semanas, a outros {m}; fica a "
           "data da RSSSF (os jogos casam pelo par de clubes e pelo placar).")
EXPLICACOES: dict[str, list[str]] = {
    "2017/18": [_OG_ANO.format(n=15, q="as rodadas de 23 a 30 de dezembro de 2017 em dezembro de 2018", m=4),
                "O jogo do ogol que não casa é Kotoko de Lavié x Maranatha (0-3): é o placar dado pelo tribunal; a RSSSF "
                "tem o 0-0 de campo, com o 0-3 dado (\"awarded 0-3; originally 0-0\")."],
    "2018/19": ["O ogol dá outra data (de 4 a 22 dias antes da RSSSF) a 20 jogos; fica a data da RSSSF."],
    "2023/24": ["O ogol dá outra data, de 35 a 48 dias antes da RSSSF, a 39 jogos (31 deles em maio de 2024); fica a "
                "data da RSSSF. Dois jogos do ogol não casam: Gomido x Unisport de Sokodé (0-1, "
                "abandonado pela chuva na RSSSF) e Gbohloé-Su x Gbikinti de Bassar (0-0; 3-0 dado ao Gbohloé-Su na "
                "RSSSF, \"Gbikinti forfeited\")."],
    "2024/25": ["O ogol dá 0-0 em 13 jogos que a RSSSF tem com outro placar (10 deles de janeiro de 2025: parece placar "
                "não lançado) e outro placar em 2 (ASKO Kara x Unisport de Sokodé, 1-0 no ogol e 1-1 na RSSSF; Espoir x "
                "Tambo, 0-1 e 1-1); fica o da RSSSF, que fecha com a tabela final. O ogol dá outra data (7 dias antes) a 6 "
                "jogos de maio de 2025; fica a da RSSSF."],
    "2025/26": ["O ogol dá outro placar em 3 jogos (Gomido x Entente II, 0-0 no ogol e 0-1 na RSSSF; AS OTR x AC "
                "Barracuda, 1-1 e 0-1; ASKO Kara x ASC Kara, 0-1 e 1-1); fica o da RSSSF, que fecha com a tabela final."],
    "1997": ["Linha consertada (ver CONSERTA_TEXTO): o Gbohloé-Su tem 22 jogos e 3 vitórias, 10 empates e 8 derrotas na "
             "página (21); os 19 pontos e a tabela inteira (79 vitórias e 78 derrotas) pedem 9 derrotas. Mesmo assim a "
             "tabela não fecha nos gols (237 marcados e 234 sofridos)."],
    "2004/05": ["Divergência que fica (erro da tabela da RSSSF): na poule A da 1ª fase a tabela dá 4-8 nos gols do OC "
                "Agaza, e a soma da poule não fecha (24 gols marcados e 23 sofridos); os seis jogos do Agaza dão 4-9."],
    "2009": ["Depois da temporada o Maranatha perdeu cerca de 20 jogos por 0-3 (fraude na licença de um jogador) e foi "
             "rebaixado, mas ganhou no CAS em fevereiro de 2010 e ficou campeão (RSSSF; a Wikipédia en cita a RFI: "
             "\"Maranatha sacré champion du Togo sur décision du TAS\"). A página marca como dados só dois jogos (com o "
             "Gomido e com o Etoile Filante), com \"awarded revoked by CAS in Feb 2010\": valem os placares de campo, como "
             "na tabela final (ver CORRIGE)."],
}

# ---------------------------------------------------------------- pesquisa de pendências de fonte (25/12/2026)
# 2011/12: os jogos do Flashscore (flashscore.py; decisão do Guilherme, 26/12/2026: importar com a divergência
# registrada, a classificação pela tabela da RSSSF). Os quatro jogos cujo placar, trocado, faz as cinco linhas que não
# fecham (AS OTR, Gomido, AC Barracuda, Foadan e Okiti) fecharem com a tabela (hipótese da pesquisa, sem prova: não
# aplicada; fica o placar do Flashscore, com a nota no jogo). OBS_JOGO: (temporada, fonte_id) -> observação do jogo
_FS_HIP = ("a tabela da RSSSF não fecha com este placar (a hipótese é {p}): com 1-1 em Gomido x AS Douane, 0-1 em AS "
           "Togo-Port x AS Douane, 0-2 em Foadan x AS Douane e 3-0 em Okiti x Foadan, as linhas do AS OTR (então AS "
           "Douane), do Gomido, do AC Barracuda (então AS Togo-Port), do Foadan e do Okiti fechariam (hipótese da pesquisa "
           "de 25/12/2026, sem 3ª fonte: não aplicada); fica o placar do Flashscore{x}")
_FS_GOMIDO = "; o Flashscore põe o Gomido mandante nos dois jogos com o AS Douane"
OBS_JOGO: dict[tuple[str, str], str] = {
    ("2011/12", "flashscore:GGGOOKHp"): _FS_HIP.format(p="1-1", x=_FS_GOMIDO),
    ("2011/12", "flashscore:vDrGH99O"): _FS_HIP.format(p="0-1", x=""),
    ("2011/12", "flashscore:8juxB4iG"): _FS_HIP.format(p="0-2", x=""),
    ("2011/12", "flashscore:E1idcft0"): _FS_HIP.format(p="3-0", x=""),
}
_UMA_FONTE = "Artilheiro de uma fonte só (não entra no pacote): {t}."
_SEM_FONTE = "Sem fonte achada na pesquisa de 25/12/2026 (o Internet Archive estava fora do ar): {t}."
NOTAS_PESQUISA: dict[str, list[str]] = {
    "2011/12": ["Jogos do Flashscore (decisão do Guilherme, 26/12/2026): a página da RSSSF (togo2012) só traz a tabela "
                "final, que continua a classificação (Dynamic Togolais campeão, AS Douane, hoje AS OTR, vice). Os 240 jogos "
                "(34 rodadas no Flashscore, de 22/10/2011 a 21/10/2012) são do feed da página de resultados do Flashscore "
                "(132 no HTML e o resto nas duas páginas seguintes do feed, com o cabeçalho x-fsign), guardado em "
                "data/coleta/tog-1/flashscore/ (flashscore.py). O Etoile Filante e o US Masséda, que desistiram "
                "(\"WITHDREW\"), não têm jogos no Flashscore nem números na tabela.",
                "Divergência que fica: 11 das 16 linhas da tabela da RSSSF fecham com os jogos do Flashscore; não fecham AS "
                "OTR (então AS Douane), Gomido, AC Barracuda (então AS Togo-Port), Foadan e Okiti. Quatro placares, "
                "trocados, fazem as cinco fecharem (hipótese da pesquisa de 25/12, sem prova; não aplicada): Gomido 3-0 AS "
                "Douane (flashscore:GGGOOKHp) com 1-1, AS Togo-Port 1-0 AS Douane (vDrGH99O) com 0-1, Foadan 2-0 AS Douane "
                "(8juxB4iG) com 0-2 e Okiti 1-0 Foadan (E1idcft0, 20ª rodada) com 3-0. O Flashscore põe o Gomido mandante "
                "nos dois jogos com o AS Douane. Fica o placar do Flashscore, com a nota no jogo; a classificação é a da "
                "tabela.",
                _SEM_FONTE.format(t="o artilheiro (Euloge Placca Fessou, OC Agaza, 19 gols, só nas Wikipédias)")],
    "2016/17": ["Flashscore (2ª fonte, pesquisa de 25/12/2026): os 182 jogos com o mesmo placar da RSSSF; 22 com outra "
                "data, fica a da RSSSF. Nas outras temporadas conferidas no Flashscore (2009, 2013 e 2014) nada muda.",
                _UMA_FONTE.format(t="Ashraf Agoro (Unisport de Sokodé), 13 gols, só a Wikipédia en dá os gols")],
    "2017/18": ["Artilheiro com duas fontes: Koudagba Kossi (ASC Kara), 18 gols (RSSSF e togofoot, "
                "https://togofoot.tg/d1-asck-un-parcours-de-champion/; outro artigo do togofoot dá 13)."],
    "2018/19": [_UMA_FONTE.format(t="Koudagba Kossi, 11 gols")],
    "2019/20": [_UMA_FONTE.format(t="Yéré e Akakpo, 7 gols cada")],
    "2021": [_UMA_FONTE.format(t="Nane Richard, 14 gols")],
    "2021/22": ["Artilheiro com duas fontes: Abdoul Razak Coulibaly (ASC Kara), 14 gols (Wikipédia en e togofoot de "
                "08/11/2022)."],
    "2022/23": ["Artilheiro com duas fontes: Justin Yéré Barowheou (ASKO Kara), 17 gols (Wikipédia en e togofoot de "
                "05/06/2023)."],
    "2023/24": ["Artilheiro com duas fontes: Bruno Kokou Avotor (AS OTR), 18 gols (togofoot, resumo da 30ª rodada de "
                "08/07/2024, https://togofoot.tg/d1-lonato-j30-recapitulatif-resultats-buteurs-et-classement-2/, e "
                "Flashscore); a Wikipédia en dá 15."],
    "2024/25": [_UMA_FONTE.format(t="Akoro Bilali, 12 gols")],
    "2025/26": [_UMA_FONTE.format(t="Souleymane Coulibaly, 13 gols")],
    "2004/05": [_UMA_FONTE.format(t="Koumaï Madjabaou (AS Douane), sem os gols"),
                _SEM_FONTE.format(t="os gols do OC Agaza na poule A")],
    "2006/07": [_UMA_FONTE.format(t="Mawuli Houedakor (Togo Telecom), sem os gols")],
    "2001": [_SEM_FONTE.format(t="as rodadas 4, 6 e 7 da 1ª fase")],
    "2002": [_SEM_FONTE.format(t="os resultados que faltam nas rodadas 16 e 20")],
}
for _t, _ns in NOTAS_PESQUISA.items():
    EXPLICACOES.setdefault(_t, []).extend(_ns)
