"""Correções e explicações da coleta da 1ª divisão peruana, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations


def _ida_volta(a: str, b: str, ida: tuple[int, int] | None, volta: tuple[int, int] | None, fase: str, fonte: str,
               datas: tuple[str | None, str | None] = (None, None), pen: tuple[int, int] | None = None, obs_ida: str = "",
               obs_volta: str = "", nota: str = "") -> list[dict]:
    """"A - B 3-0 / 2-3": os dois placares com os gols de A primeiro; o mando da volta (B) é presumido. Opcionais (parte 3b
    do parecer de 23/12/2026): `ida` ou `volta` None (a página não dá o placar desse jogo: ele não entra), as datas dos dois
    jogos, os pênaltis da volta `pen` = (de A, de B) e notas próprias de cada jogo ou dos dois (`nota`)."""
    obs = "confronto de ida e volta numa linha só (\"A - B 3-0 / 2-3\"); mando da volta presumido" + (f"; {nota}" if nota else "")
    saida = []
    if ida:
        saida.append({"mandante": a, "visitante": b, "gm": ida[0], "gv": ida[1], "fase": fase, "fonte_id": f"rsssf:{fonte}",
                      "obs": obs + (f"; {obs_ida}" if obs_ida else ""), **({"data": datas[0]} if datas[0] else {})})
    if volta:
        saida.append({"mandante": b, "visitante": a, "gm": volta[1], "gv": volta[0], "fase": fase, "fonte_id": f"rsssf:{fonte}",
                      "obs": obs + (f"; {obs_volta}" if obs_volta else ""), **({"data": datas[1]} if datas[1] else {}),
                      **({"pen_m": pen[1], "pen_v": pen[0]} if pen else {})})
    return saida


# parte 3b do parecer de 23/12/2026: os confrontos de ida e volta numa linha só de 1986, 1989 e 1990, que estavam em
# LINHAS_NAO_LIDAS como "FALTA NA COLETA". Placar, pênaltis e classificado da própria linha; o classificado da coluna da
# direita confere a soma (por pontos: uma vitória para cada lado vai aos pênaltis, como em 1986 Unión Huaral 4-1 / 0-4 Unión
# Minas). Os campeões e vices das edições não mudam (campeão pela lista da RSSSF, vice pela lista da Wikipédia).
_PG_86 = "torneio de classificação para o Descentralizado (\"Qualification Playoffs [Oct 23, 26]\")"
_PG_89 = "Torneo Plácido Galindo (meio do ano, durante a Copa América)"
_OCT_90 = "\"Octogonal\" do Regional I (\"Octogonal [Aug 5,12,16]\": três datas para dois jogos)"
_OCT_90B = "\"Octogonal\" do Regional II (\"Octogonal [Jan 6,13]\")"
_ENTRE_90 = "data entre 05/08/1990 e 16/08/1990 (a página dá só o intervalo)"   # D-228: sem data
_EXTRAS_IDA_VOLTA: dict[str, list[dict]] = {
    "1986": [
        *_ida_volta("Sport Boys", "Los Espartanos", (0, 0), (1, 1), "Repechaje", "peru86:63", ("1986-10-23", "1986-10-26"),
                    pen=(8, 7), nota=f"{_PG_86}; Sport Boys classificado"),
        *_ida_volta("Unión Huaral", "Unión Minas", (4, 1), (0, 4), "Repechaje", "peru86:64", ("1986-10-23", "1986-10-26"),
                    pen=(2, 3), nota=f"{_PG_86}; uma vitória para cada lado: Unión Minas classificado nos pênaltis"),
        *_ida_volta("Juventud La Palma", "Alfonso Ugarte", (1, 0), (0, 3), "Repechaje", "peru86:65",
                    ("1986-10-23", "1986-10-26"), pen=(3, 2),
                    nota=f"{_PG_86}; uma vitória para cada lado: Juventud La Palma classificado nos pênaltis"),
    ],
    "1989": [
        *_ida_volta("Universitario", "Cienciano", (2, 0), (1, 2), "Quartas de final do Plácido Galindo", "peru89:383",
                    nota=f"{_PG_89}; Universitario classificado"),
        *_ida_volta("Alianza Atlético", "Defensor Lima", None, (1, 2), "Quartas de final do Plácido Galindo", "peru89:385",
                    nota=f"{_PG_89}; a página não dá o placar da ida; Defensor Lima classificado"),
        *_ida_volta("Unión Tarapoto", "Unión Huaral", None, (0, 4), "Quartas de final do Plácido Galindo", "peru89:386",
                    nota=f"{_PG_89}; a página não dá o placar da ida; Unión Huaral classificado"),
        *_ida_volta("Alianza Lima", "Universitario", (0, 2), (1, 0), "Semifinal do Plácido Galindo", "peru89:390",
                    nota=f"{_PG_89}; Universitario classificado"),
        *_ida_volta("Defensor Lima", "Universitario", (1, 1), (1, 1), "Final do Plácido Galindo", "peru89:395",
                    ("1989-09-23", "1989-09-30"), pen=(5, 4),
                    nota=f"{_PG_89}; Defensor Lima campeão do torneio (vaga nos playoffs da Liguilla do Regional II)"),
    ],
    "1990": [
        *_ida_volta("Melgar", "Alianza Lima", (2, 0), (1, 3), "Octogonal do Regional", "peru90:150", pen=(5, 4),
                    nota=f"{_OCT_90}; {_ENTRE_90}; uma vitória para cada lado: Melgar classificado nos pênaltis (a página "
                         f"escreve \"(4-5)p\", com os do mandante da volta primeiro: o Melgar é o classificado da linha e está "
                         f"na tabela da Liguilla Final Regional I)"),
        *_ida_volta("Deportivo Junín", "Universitario", (1, 0), (1, 6), "Octogonal do Regional", "peru90:151",
                    nota=f"{_OCT_90}; {_ENTRE_90}; Universitario classificado"),
        *_ida_volta("Deportivo Hospital", "Unión Huaral", (1, 1), (1, 5), "Octogonal do Regional", "peru90:152",
                    nota=f"{_OCT_90}; {_ENTRE_90}; Unión Huaral classificado"),
        *_ida_volta("Sport Boys", "Sport Pacífico", (0, 0), None, "Octogonal do Regional", "peru90:153",
                    nota=f"{_OCT_90}; {_ENTRE_90}; o Sport Pacífico desistiu e a volta não foi jogada (\".-.\"): Sport "
                         f"Boys classificado"),
        *_ida_volta("Universitario", "Unión Tarapoto", (5, 0), (1, 1), "Octogonal do Regional II", "peru90:224",
                    ("1991-01-06", "1991-01-13"), nota=f"{_OCT_90B}; Universitario classificado"),
        *_ida_volta("ADT", "Alianza Lima", (0, 1), (0, 6), "Octogonal do Regional II", "peru90:225",
                    ("1991-01-06", "1991-01-13"), nota=f"{_OCT_90B}; Alianza Lima classificado"),
        *_ida_volta("Melgar", "Sport Boys", (2, 1), (0, 1), "Octogonal do Regional II", "peru90:226",
                    ("1991-01-06", "1991-01-13"), pen=(4, 5),
                    nota=f"{_OCT_90B}; uma vitória para cada lado: Sport Boys classificado nos pênaltis"),
        *_ida_volta("Unión Huaral", "Alianza Atlético", (1, 1), (0, 1), "Octogonal do Regional II", "peru90:227",
                    ("1991-01-06", "1991-01-13"), nota=f"{_OCT_90B}; Alianza Atlético classificado"),
    ],
}


# RC5-395 (revisão de 29/12/2026): os "Playoffs" do Regional de 1984 (peru84, linhas 383 e 385: "U.T.C. - Dep. Municipal
# 2-2, 1-1 (Pen: 5-3)" e "Bolognesi - Atlético Chalaco 1-1, 2-1"), ida e volta numa linha com vírgula, que o leitor comum não
# lê (o "Bolognesi 2-1 Atlético Chalaco" de antes era a linha lida pela metade, como "Semifinal"). Os quatro jogos entram com
# o placar da página e a data, o mando, o estádio e os gols da Wikipédia em espanhol ("Play-offs de Clasificación",
# data/coleta/per-1/wikipedia/es_1984.txt, linhas 609-686), que dá os mesmos placares na outra ordem (1º jogo 2-1 em Tacna, 2º
# 1-1 em Lima). Vencedores UTC (pênaltis 5-3) e Coronel Bolognesi (3-2 no agregado), como a coluna "[D]" da página
_PO_84 = ("\"Playoffs\" do Regional de 1984 pelas vagas no Descentralizado (RSSSF peru84:{l}, \"{t}\"); data, mando, estádio "
          "e gols da Wikipédia em espanhol (Play-offs de Clasificación); {c} classificado")
_EXTRAS_84 = [
    {"mandante": "UTC", "visitante": "Deportivo Municipal", "gm": 1, "gv": 1, "fase": "Repechaje do Regional",
     "data": "1984-06-29", "estadio": "Estadio Héroes de San Ramón", "cidade": "Cajamarca", "fonte_id": "rsssf:peru84:383",
     "gols": [("UTC", "Leo Saavedra", 42, "normal"), ("Deportivo Municipal", "Alberto Castillo", 84, "penalti")],
     "obs": _PO_84.format(l=383, t="U.T.C. - Dep. Municipal 2-2, 1-1 (Pen: 5-3)", c="UTC")},
    {"mandante": "Deportivo Municipal", "visitante": "UTC", "gm": 2, "gv": 2, "fase": "Repechaje do Regional",
     "data": "1984-07-01", "estadio": "Estadio Alejandro Villanueva", "cidade": "Lima", "fonte_id": "rsssf:peru84:383",
     "pen_m": 3, "pen_v": 5,
     "gols": [("Deportivo Municipal", "Enrique Shioda", None, "normal"), ("Deportivo Municipal", "Eduardo Saavedra", None, "normal"),
              ("UTC", "Juan Sánchez", None, "normal"), ("UTC", "David Delgado", None, "normal")],
     "obs": _PO_84.format(l=383, t="U.T.C. - Dep. Municipal 2-2, 1-1 (Pen: 5-3)", c="UTC")},
    {"mandante": "Coronel Bolognesi", "visitante": "Atlético Chalaco", "gm": 2, "gv": 1, "fase": "Repechaje do Regional",
     "data": "1984-06-29", "estadio": "Estadio Jorge Basadre", "cidade": "Tacna", "fonte_id": "rsssf:peru84:385",
     "gols": [("Coronel Bolognesi", "Víctor Barzola", 63, "normal"), ("Coronel Bolognesi", "Juan José Oré", 80, "penalti"),
              ("Atlético Chalaco", "Dimas Cuevas", 28, "normal")],
     "obs": _PO_84.format(l=385, t="Bolognesi - Atlético Chalaco 1-1, 2-1", c="Coronel Bolognesi")},
    {"mandante": "Atlético Chalaco", "visitante": "Coronel Bolognesi", "gm": 1, "gv": 1, "fase": "Repechaje do Regional",
     "data": "1984-07-01", "estadio": "Estadio Alejandro Villanueva", "cidade": "Lima", "fonte_id": "rsssf:peru84:385",
     "gols": [("Atlético Chalaco", "Adhemir Arroé", 73, "penalti"), ("Coronel Bolognesi", "Juan José Oré", 80, "normal")],
     "obs": _PO_84.format(l=385, t="Bolognesi - Atlético Chalaco 1-1, 2-1", c="Coronel Bolognesi")},
]

EXTRAS: dict[str, list[dict]] = {
    **_EXTRAS_IDA_VOLTA,
    "1984": _EXTRAS_84,
    "1991": [
        *_ida_volta("Unión Huayllaspanca", "Universitario", (0, 0), (0, 4), "Quartas de final do Regional", "peru91:83"),
        *_ida_volta("Melgar", "Alianza Lima", (3, 0), (2, 3), "Quartas de final do Regional", "peru91:84"),
        *_ida_volta("Alianza Atlético", "Universitario", (1, 3), (1, 4), "Quartas de final do Regional II", "peru91:194"),
        *_ida_volta("Melgar", "Sporting Cristal", (3, 1), (0, 5), "Quartas de final do Regional II", "peru91:195"),
        *_ida_volta("Sport Boys", "León de Huánuco", (1, 0), (3, 2), "Quartas de final do Regional II", "peru91:196"),
        *_ida_volta("CNI", "Defensor Lima", (1, 1), (1, 2), "Quartas de final do Regional II", "peru91:197"),
    ],
    # PE-017 (23/12/2026): a rodada 22 do Apertura na página (peru99) não traz Juan Aurich x Alianza Atlético; a tabela do
    # Apertura da própria página (Juan Aurich 22 4-6-12 21-38; Alianza Atlético 22 6-7-9 35-38) só fecha com 2-0 para o
    # Juan Aurich, o placar da matriz do Apertura na Wikipédia em espanhol (match_JA_AAS=2–0); data não publicada
    "1999": [
        {"mandante": "Juan Aurich", "visitante": "Alianza Atlético", "gm": 2, "gv": 0, "fase": "Apertura", "rodada": 22,
         "fonte_id": "wikipedia:Campeonato_Descentralizado_1999",
         "obs": "jogo que falta na rodada 22 da RSSSF; placar da Wikipédia em espanhol, o único com que a tabela do Apertura "
                "da RSSSF fecha; data não publicada (a rodada foi de 16 a 20/06/1999)"},
    ],
}

# "December 16   Lima     Sporting Cristal - Alianza Lima   1-0": data e cidade antes dos clubes
_DATA_CIDADE = "data e cidade antes dos clubes (\"December 16  Lima  A - B  1-0\"): a linha vira \"Dec 16  A  1-0  B\""
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("peru90", 248): ("Regional II Championship Match", "Regional Championship Match",
                      "PE-010: o jogo do título do Regional II (Universitario 1-0 Alianza Lima) é a final do torneio, não mais um "
                      "jogo da liguilla"),
    ("peru90", 251): ("Final [Feb 3] [between winners or Regional I and Regional II Championships]", "National Final [Feb 3]",
                      "PE-010: a final nacional (Universitario 4-2 Sport Boys, 3/2/1991, Estádio Nacional, como a Wikipédia em "
                      "espanhol) fecha o Regional II e leva a data do título"),
    ("peru98", 701): ("December 16   Lima     Sporting Cristal - Alianza Lima              1-0",
                      "Dec 16  Sporting Cristal  1-0  Alianza Lima", _DATA_CIDADE),
    ("peru98", 737): ("December 20   Lima     Sporting Cristal - Universitario             2-1",
                      "Dec 20  Sporting Cristal  2-1  Universitario", _DATA_CIDADE),
    ("peru98", 739): ("December 23   Lima     Universitario - Sporting Cristal             2-1  [4-2 pen]",
                      "Dec 23  Universitario  2-1  Sporting Cristal  [4-2 pen]", _DATA_CIDADE),
    ("peru2025", 1058): ("35 -  9 - 20 - 16", "35 -  9 - 10 - 16", "Comerciantes Unidos com 20 empates na tabela acumulada "
                         "(9+20+16 não dá 35 jogos); são 10, como na soma do Apertura e do Clausura"),
    ("peru75", 406): ("Union Huaraz", "Unión Huaral", "\"Union Huaraz\" não está na tabela de 1975; é o Unión Huaral, o único "
                                                      "clube da tabela sem esse jogo contra o Juan Aurich"),
}

_RESUMO_68 = ("RC5-133 (parecer de 23/12/2026, parte 2b): o resumo no topo da página (tabela final e desempates) repete os "
              "dois desempates, que estão de novo depois da rodada 26 (linhas 359 e 362, já em 1969: \"[Jan 15]\" depois do "
              "\"1969:\" da página); a cópia do topo saía em 15/01/1968, antes do 1º jogo da temporada, e o jogo contava duas "
              "vezes: fica a de baixo, em 15/01/1969")
# RC5-396 e RC5-397 (revisão de 29/12/2026): a Liguilla Regional de 1986 (peru86, linhas 67-92). A "Preliminary Round [Oct 22,
# 24]" entrava no "Repechaje" (o título dela não é de fase conhecida e ficava a fase do "Qualification Playoffs" de cima) e as
# "Quarterfinals" como "Quartas de final" do campeonato (nível 4, acima da "Fase final" do Descentralizado: os eliminados nas
# quartas do Regional subiam na classificação e o Sport Boys caía de 5º para 9º). Ficam "Fase preliminar do Regional" e
# "Quartas de final do Regional", como a "Semifinal do Regional" e a "Final do Regional" logo abaixo (e as quartas do Regional
# de 1985 e 1991). Datas: a página dá "[Oct 22, 24]" para os três jogos; a Wikipédia em espanhol (es_1986.txt, linhas 896-954)
# dá 22/10 para Hungaritos Agustinos 2-0 ADT e Deportivo Municipal 4-0 Cienciano, e 24/10 para o replay San Agustín 1-0
# Coronel Bolognesi (o 1º jogo, em 22/10, terminou 0-1 e foi anulado: nota 4 da página). Fica um jogo só, o replay
_PRELIM_86 = ("RC5-396: rodada preliminar da Liguilla Regional (\"Preliminary Round [Oct 22, 24]\"), não o repechaje para o "
              "Descentralizado; data de 22/10/1986 pela Wikipédia em espanhol (RC5-397)")
_QUARTAS_86 = ("RC5-396: quartas de final da Liguilla Regional (\"Quarterfinals [Oct 26]\"), torneio do Regional, como a semifinal "
               "e a final logo abaixo; não são fase do Descentralizado")
_REPLAY_86 = ("jogo repetido: o 1º, em 22/10/1986, terminou 0-1 (gol do Coronel Bolognesi) e foi anulado pela Comissão de Justiça "
              "da ADFP, porque o Coronel Bolognesi, com o voo atrasado, jogou sob protesto (nota 4 da página; Wikipédia em "
              "espanhol); o replay foi em 24/10/1986")
_CORRIGE_86: dict[tuple[str, str], dict] = {
    ("1986", "peru86:72"): {"fase": "Fase preliminar do Regional", "data": "1986-10-22", "motivo": _PRELIM_86},
    ("1986", "peru86:73"): {"fase": "Fase preliminar do Regional", "data": "1986-10-24", "nota": _REPLAY_86,
                            "motivo": "RC5-396 e RC5-397: rodada preliminar da Liguilla Regional; é o replay, de 24/10/1986 (o "
                                      "\"24\" do \"[Oct 22, 24]\" da página; Wikipédia em espanhol), não de 22/10"},
    ("1986", "peru86:74"): {"fase": "Fase preliminar do Regional", "data": "1986-10-22", "motivo": _PRELIM_86},
    **{("1986", f"peru86:{n}"): {"fase": "Quartas de final do Regional", "motivo": _QUARTAS_86} for n in (78, 79, 80, 81)},
    # revisão de 30/12/2026 (agente 4): a nota da página em inglês ("[4-2 pen]") traduzida nas quartas, semifinais e final do
    # Regional, como nas outras ligas ("pênaltis 4-2"; a página e a Wikipédia em espanhol não dão prorrogação). D-245: a
    # página dá 26/10 à rodada ("Quarterfinals [Oct 26]"); a Wikipédia em espanhol (es_1986.txt, linhas 955-1010, com a hora
    # e os cobradores) dá 25/10/1986, 15h30, a Alianza Lima x Hungaritos Agustinos e 26/10 aos outros três: fica o dia dela
    ("1986", "peru86:78"): {"fase": "Quartas de final do Regional", "data": "1986-10-25",
                            "nota": "pênaltis 4-2; a página dá 26/10/1986 (\"Quarterfinals [Oct 26]\", a data da rodada); dia "
                                    "da Wikipédia em espanhol (25/10/1986, 15h30)",
                            "motivo": _QUARTAS_86 + "; D-245: dia da Wikipédia em espanhol (25/10), com a nota"},
    **{("1986", f"peru86:{n}"): {"fase": "Quartas de final do Regional", "nota": f"pênaltis {p}", "motivo": _QUARTAS_86}
       for n, p in ((80, "4-3"), (81, "3-0"))},
    **{("1986", f"peru86:{n}"): {"nota": f"pênaltis {p}", "motivo": "nota da página em inglês (\"[4-3 pen]\") traduzida"}
       for n, p in ((85, "4-3"), (86, "4-3"), (90, "3-1"))},
}
CORRIGE: dict[tuple[str, str], dict] = {
    **_CORRIGE_86,
    ("1968", "peru68:34"): {"descartar": True, "motivo": _RESUMO_68},
    ("1968", "peru68:37"): {"descartar": True, "motivo": _RESUMO_68},
    # parte 3b do parecer de 23/12/2026 (jogos possivelmente repetidos, recado de 25/12)
    ("1975", "peru75:494"): {"descartar": True, "motivo": "exemplo da nota (2) das reclamações (\"NB: ... for example: "
                             "Universitario 1-3 Atlético Grau\"): repete o jogo da rodada 1 (linha 43), que já está; contava "
                             "duas vezes (Universitario e Atlético Grau com 35 jogos; a tabela da 1ª fase dá 34)"},
    ("1996", "peru96:209"): {"inverte": True,
                             "motivo": "não é jogo repetido: é o returno (rodada 18 = rodada 3 + 15) com o mando trocado na "
                                       "página (as outras 7 partidas da rodada 18 invertem o mando da rodada 3; esta fica "
                                       "\"Cienciano 1-1 Melgar\" de novo); a matriz da Wikipédia em espanhol dá os dois "
                                       "jogos, match_CIE_MEL=1–1 e match_MEL_CIE=1–1: Melgar 1-1 Cienciano"},
    ("1996", "peru96:274"): {"inverte": True,
                             "motivo": "não é jogo repetido: é o returno (rodada 25 = rodada 10 + 15) com o mando trocado na "
                                       "página (as outras 7 partidas da rodada 25 invertem o mando da rodada 10); a matriz da "
                                       "Wikipédia em espanhol dá os dois jogos, match_CRI_LOR=2–0 e match_LOR_CRI=0–2: La "
                                       "Loretana 0-2 Sporting Cristal"},
    ("1990", "peru90:226"): {"descartar": True, "motivo": "ida e volta numa linha (\"FBC Melgar - Sport Boys 2-1 / 0-1(4-5p)\") "
                             "que o leitor comum lia como um jogo sem clube: os dois jogos entram pelos EXTRAS (parte 3b)"},
    # PE-011 (08/12/2026): os dois desempates de 1987 fora da liguilla final do Regional
    ("1987", "peru87:242"): {"fase": "Desempate do 1º lugar", "grupo": "Metropolitana",
                             "motivo": "\"First place playoff\" da Zona Metropolitana (Universitario e Unión Huaral empatados)"},
    ("1987", "peru87:545"): {"fase": "Desempate do título do Regional",
                             "motivo": "\"Regional Championship playoff\": Universitario e Unión Huaral empatados em 7 pontos na "
                                       "liguilla final do Regional"},
    # PE-012: o "Final Group (in Lima)" do Descentralizado "B" (4 dos 6 jogos, sem data); o resto do "B" já fica de fora
    **{("1988", f"peru88:{n}"): {"descartar": True, "motivo": "grupo final do Descentralizado \"B\" (o vencedor, o Alianza "
                                                             "Lima, ia para o grupo final): sem data, como o resto do \"B\""}
       for n in (679, 680, 683, 687)},
    ("2004", "peru04:367"): {"esp": "", "gm": 1, "gv": 1, "motivo": "Cienciano 1-1 Universitario, abandonado nos acréscimos "
                             "(Universitario com 6 jogadores): o resultado ficou, como contam a tabela do Apertura (26 jogos, "
                             "Cienciano 53-28, Universitario 31-25) e a Wikipédia em espanhol (PE-017)"},
    ("2021", "peru2021:542"): {"esp": "", "gm": 2, "gv": 2, "motivo": "Cusco FC 2-2 Cienciano: o TAS (21/01/2022) anulou a vitória "
                                                               "dada ao Cusco (PE-007)"},
    **{("2017", f"peru2017:{n}"): {"fase": "Final do Torneo de Verano", "motivo": "final do Torneo de Verano (maio), não a do "
                                                                              "campeonato (PE-013)"} for n in (396, 400)},
    **{("2018", f"peru2018:{n}"): {"fase": "Final do Torneo de Verano", "motivo": "final do Torneo de Verano (abril), não a do "
                                                                              "campeonato (PE-013)"} for n in (393, 397)},
    **{("1991", f"peru91:{n}"): {"descartar": True, "motivo": "confronto de ida e volta numa linha só: entra como dois jogos "
                                                              "(EXTRAS)"} for n in (83, 84, 194, 195, 196, 197)},
    ("1988", "peru88:640"): {"descartar": True, "motivo": "linha da tabela de confrontos do Descentralizado \"B\" (não é jogo)"},
    ("1988", "peru88:641"): {"descartar": True, "motivo": "linha da tabela de confrontos do Descentralizado \"B\" (não é jogo)"},
    **{("1935", f"peru35:{n}"): {"esp": "n/p", "motivo": "vitória dada fora de campo que a FPF não validou: a tabela só conta "
                                                         "os jogos disputados (nota da página)"} for n in (56, 58, 65)},
    **{("1929", f"wiki-es_1929:{n}"): {"esp": "anulado", "motivo": "jogo do Alianza Lima, desclassificado depois da 7ª rodada por "
                                                                 "não ceder jogadores à seleção (Wikipédia); a tabela final não "
                                                                 "conta seus jogos"} for n in (365, 375, 388, 402, 416, 436, 449)},
    ("1997", "peru97:349"): {"descartar": True, "motivo": "nota (\"Teams 2-7 qualify for Liguilla Pre-Libertadores\"), não é jogo"},
    ("1999", "peru99:640"): {"descartar": True, "motivo": "nota sobre o jogo anterior (Cienciano 2-0 Sporting Cristal), não é jogo"},
    **{("2025", f"peru2025:{n}"): {"esp": "anulado", "motivo": "jogo do Binacional no Clausura: o clube foi desfiliado pela FPF por "
                                                               "ordem judicial e todos os seus jogos do Clausura foram anulados "
                                                               "(nota da página)"} for n in (605, 632, 666, 686, 702)},
    **{("2003", f"peru03:{n}"): {"esp": "anulado", "motivo": "rodadas 16 e 17 do Clausura, jogadas com sub-20 e amadores durante "
                                                             "a greve dos profissionais; o campeonato foi encerrado no fim de "
                                                             "novembro e as tabelas publicadas não contam esses jogos"}
       for n in (672, 674, 676, 679, 687, 689, 693, 696, 699)},
    ("2021", "peru2021:79"): {"esp": "anulado", "motivo": "jogo anulado pela FPF: o FC Carlos Stein foi rebaixado por decisão do "
                                                       "CAS (nota da página)"},
    ("2025", "peru2025:978"): {"esp": "awd", "gm_of": 0, "gv_of": 3,
                               "motivo": "Ayacucho 1-0 Comerciantes Unidos em campo; as tabelas publicadas (Clausura e acumulada) "
                                         "contam 0-3, vitória dada ao Comerciantes Unidos (a página não traz a nota)"},
    # RC5-407 (30/12/2026; plano de coleta e D-229): "awd" sem placar com vencedor é "wo" (o "awd" sem gols é a derrota para
    # os dois: o Tarapacá ficava em 6º em 1934, a página dá 5º)
    ("1934", "peru34:63"): {"esp": "wo_m", "motivo": "\"Sportivo Tarapacá FFCC were declared winners\" (peru34): com vencedor "
                                                     "é \"wo\" (RC5-407)"},
    ("1934", "peru34:87"): {"esp": "wo_m", "motivo": "\"Sport Boys  awd  Circolo Sportivo Italiano\" (peru34, rodada 7), com a "
                                                     "nota da página: \"Circolo Sportivo Italiano disbanded after 3 matches. "
                                                     "Hence, their 5 remaining matches were awarded to their opponents\": W.O. do "
                                                     "Sport Boys (RC5-407; com ele o Sport Boys fecha com a tabela, 8 J 19 pts, e "
                                                     "o Tarapacá fica em 5º, como a página)"},
    ("1975", "peru75:173"): {"esp": "wo_m", "motivo": "\"Deportivo Junín  w/o  Unión Tumán (1)\", nota (1): \"Unión Tumán didn't "
                                                      "show, points awarded to Deportivo Junín\" (peru75): W.O. do Deportivo "
                                                      "Junín (RC5-407)"},
    ("1987", "peru87:317"): {"esp": "wo_m", "motivo": "\"Hungaritos Agustinos  awd  Atletico Torino [2-0 walkover]\" (peru87): "
                                                      "W.O. do Hungaritos Agustinos (RC5-407)"},
    # revisão de 30/12/2026 (agente 4): "Union Minas  awd  FBC Aurora" (peru91:306, "Relagation Playoff (in Lima)"), sem
    # placar, e o Unión Minas segue ("Union Minas [To Decentralizado 1992]", linha 308). DECISÃO DO GUILHERME (30/12/2026):
    # vale a Wikipédia em espanhol ("Play-off Revalidación", es_1991.txt, linhas 1704-1720 e 1749): o jogo foi disputado,
    # 1-1 em 30/11/1991, 15h30, no Estádio Nacional (Lima), público 1.253, árbitro Leo Ramirez, gols de José Sihuas (45') e
    # Jorge Tapia (32'), e o Unión Minas venceu nos pênaltis por 4-2. Antes ficava a base (a RSSSF, "awd"), como "wo".
    # O título "Relagation Playoff" (assim, com a letra trocada) não casava com a fase "Desempate do rebaixamento" e o jogo
    # herdava a fase, o grupo e a rodada de cima ("Regional II", "Oriente", rodada 3)
    ("1991", "peru91:306"): {"esp": "", "gm": 1, "gv": 1, "pen": (4, 2), "data": "1991-11-30", "hora": "15:30",
                             "estadio": "Estadio Nacional de Lima", "cidade": "Lima", "publico": 1253,
                             "gols_wiki": [("Unión Minas", "José Sihuas", 45, "normal"), ("FBC Aurora", "Jorge Tapia", 32, "normal")],
                             "fase": "Desempate do rebaixamento", "grupo": "", "rodada": None,
                             "nota": "jogo pela última vaga no Descentralizado de 1992 (\"Play-off Revalidación\"); placar, "
                                     "pênaltis, data, hora, estádio, público, árbitro (Leo Ramirez) e gols da Wikipédia em "
                                     "espanhol; a RSSSF (peru91:306) dá \"awd\" (vitória dada ao Unión Minas, sem placar); vale "
                                     "a Wikipédia em espanhol por decisão do Guilherme de 30/12/2026",
                             "motivo": "decisão do Guilherme (30/12/2026): vale a Wikipédia em espanhol, jogo disputado, 1-1 e "
                                       "Unión Minas nos pênaltis (4-2); a RSSSF dá \"awd\""},
    # RC5-466 (revisão de 30/12/2026): 1997, rodada 9, "Pesquero  0-0 Cristal  [May 14?]" (peru97:114) ficava na data da
    # rodada (26/04) sem nota: pela D-246 fica o dia com "?" (14/05: nenhum dos dois joga outro jogo perto) e a nota
    ("1997", "peru97:114"): {"data": "1997-05-14", "nota": "data incerta (a página: 14/05?)",
                             "motivo": "D-246: dia marcado como incerto na página (\"[May 14?]\"), com a nota (RC5-466)"},
    # RC5-466: a página dá 30/04 a dois jogos do Unión Minas ("Minas  0-0 Cristal  [Apr 30]", rodada 7, peru97:96, e
    # "Alianza  0-0 Minas  [Apr 30]", rodada 9, peru97:113); a Wikipédia em espanhol (es_1997.txt, linhas 533 e 573) só dá
    # as datas das rodadas (12-13/04 e 26-27/04). Um dos dois dias está errado e não há fonte para saber qual: os dois
    # ficam sem data, com a nota (como a D-246 faz com o dia que cria clube com 2 jogos no mesmo dia)
    **{("1997", f"peru97:{n}"): {"data": None,
                                 "nota": f"sem data: a página dá 30/04/1997 a este jogo e a {outro}, os dois do Unión Minas; "
                                         "um dos dois dias está errado e nenhuma outra fonte dá o dia (a Wikipédia em espanhol "
                                         "só dá as datas das rodadas)",
                                 "motivo": "RC5-466: o Unión Minas com dois jogos em 30/04/1997 na página"}
       for n, outro in ((96, "Alianza Lima x Unión Minas (rodada 9)"), (113, "Unión Minas x Sporting Cristal (rodada 7)"))},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1932": ['placar da RSSSF x Wikipédia em espanhol (PE-017): '
             'Ciclista Lima 2-2 Sporting Tabaco (es 0-0): fica a RSSSF, com a qual a tabela publicada fecha'],
    "1933": ['placar da RSSSF x Wikipédia em espanhol (PE-017): '
             'Sportivo Unión 1-6 Tarapacá (es 1-3): fica a RSSSF, com a qual a tabela publicada fecha para os dois clubes'],
    "1941": ['placar da RSSSF x Wikipédia em espanhol (PE-017): '
             'Telmo Carbajo 0-0 Chalaco (es 1-1): fica a RSSSF, com a qual a tabela publicada fecha'],
    "1975": ['placar da RSSSF x Wikipédia em espanhol (PE-017): '
             'Melgar 1-1 Alianza Lima (07/12/1975): não há divergência de placar. A matriz da primeira fase da Wikipédia em '
             'espanhol também dá 1-1 (match_MEL_ALI=1—1); o 0-1 que a revisão comparou é o jogo da Liguilla Final, que a es '
             'escreve como Melgar 0-1 Alianza Lima e a RSSSF como Alianza Lima 1-0 Melgar (15/02/1976): mesmo resultado, só o '
             'mando muda. A linha do Alianza Lima na tabela publicada (34 19-12-3 62-25) fecha com o 1-1 (conferido 23/12/2026)'],
    "1981": ['placar da RSSSF x Wikipédia em espanhol (PE-017): '
             'Torino 0-2 Melgar (es 1-2): fica a RSSSF, com a qual as tabelas publicadas fecham'],
    "1995": ['placar da RSSSF x Wikipédia em espanhol (PE-017): '
             'San Agustín 1-1 Alianza Lima, fase final (es 1-2): fica a RSSSF, com a qual as tabelas publicadas fecham'],
    "1999": ['placar da RSSSF x Wikipédia em espanhol (PE-017): '
             'Juan Aurich 3-1 Alianza Atlético, Clausura (08/12/1999): a matriz do Clausura da Wikipédia em espanhol também dá '
             '3-1 (match_JA_AAS=3–1), e a linha do Alianza Atlético na tabela do Clausura (22 7-6-9 36-28) fecha com ele. O 2-0 '
             'que a revisão comparou é o Juan Aurich x Alianza Atlético do Apertura, que faltava na rodada 22 da RSSSF: entra com '
             '2-0, o placar da es, o único com que a tabela do Apertura da RSSSF fecha para os dois clubes (Juan Aurich 22 4-6-12 '
             '21-38; Alianza Atlético 22 6-7-9 35-38); data não publicada (conferido 23/12/2026)'],
    "2000": ['placar da RSSSF x Wikipédia em espanhol (PE-017): '
             'Deportivo Wanka 3-2 Alianza Lima e Wanka 1-0 Universitario (es 0-1 e 0-0): fica a RSSSF, com a qual as tabelas publicadas fecham para o Wanka'],
    "2004": ['placar da RSSSF x Wikipédia em espanhol (PE-017): '
             'Cienciano 2-0 Universitario, Clausura (es 1-1): fica a RSSSF, com a qual a tabela do Clausura fecha; o 1-1 da es é o jogo do Apertura (abandonado e mantido, agora contado)'],
    "1914": ["vice Jorge Chávez N°1 pela página peru1914; a Wikipédia dá o Sport Alianza (2 fontes x 1: fica a RSSSF) (PE-026)"],
    "2022": ["pontos pela tabela acumulada da Wikipédia em espanhol (PE-018, 08/12/2026): Alianza Lima 75, Ayacucho 26 e César "
             "Vallejo 60 (-3, Resolución N° 046-CCL-FPF-2022); a tabela da RSSSF dá 77, 27 e 61, com ajustes sem origem conhecida"],
    "1996": ["artilheiros Waldir Sáenz (Alianza Lima) e Adrián Czornomaz (Universitario), 20 gols cada, como as Wikipédias em "
             "espanhol e em inglês e o national-football-teams.com; a lista da RSSSF (perutops) dá só Sáenz, com 19 (PE-015)"],
    "1977": ["artilheiros pela lista da RSSSF (perutops), igual à Wikipédia em inglês; a es diverge em alguns anos (1934, 1977, "
             "1980, 1981, 1986-1988): fica a RSSSF até uma 3ª fonte (PE-016)"],
    "1929": ["a página da Wikipédia traz os jogos duas vezes (lista das rodadas 1-9 e tabela de confrontos); em três "
             "confrontos os placares das duas não batem (Universitario x Ciclista Lima, Universitario x Unión Buenos Aires, "
             "Hidroaviación x Ciclista Lima) e os dois jogos ficam; falta um jogo do Atlético Chalaco"],
    "1931": ["a tabela publicada soma pontos de bônus da liga de reservas (um quarto dos pontos dela); a conferência usa só "
             "J V E D GP GC",
             "RC5-476 e D-267 (Guilherme, 30/12/2026): a ordem é a da tabela oficial (peru31, \"PT + bonus = PTS\"; D-74): "
             "3º Alianza Frigorífico (25 + 6,75 = 31,75), 4º Universitario (21 + 7,50), 5º Atlético Chalaco (25 + 3); "
             "abaixo, 7º Unión Buenos Aires, 8º Sportivo Unión, 9º Hidroaviación, 11º Lawn Tennis e 12º Ciclista Lima, como "
             "a página. Universitario e Ciclista Lima com -1 ponto (nota 2 da página: \"deducted 1 point because of walk-over "
             "defeats\"). Os números continuam os dos jogos (a tabela não fecha com eles: gols do Chalaco, do Tarapacá, do "
             "Unión Buenos Aires e do Sportivo Unión); o bônus, fracionário, vai na observação de cada clube"],
}
EXPLICACOES.setdefault("1932", []).append(
    "D-267 (30/12/2026): a tabela oficial (peru32) soma o bônus da liga de reservas; a ordem com o bônus é a mesma da tabela "
    "sem ele (Ciclista Lima 16,50, Sportivo Unión e Sport Progreso 15,25): nada muda; o bônus vai na observação de cada clube")
EXPLICACOES.setdefault("1933", []).append(
    "RC5-476 e D-267 (Guilherme, 30/12/2026): a ordem é a da tabela oficial (peru33, com o bônus da liga de reservas; D-74): "
    "3º Ciclista Lima (17 + 5,50 = 22,50), 4º Mariscal Sucre (19 + 3,25), 5º Sport Boys (19 + 3). Os números continuam os "
    "dos jogos (a página dá 9 J ao Sport Progreso e ao Circolo, 8 no pacote); o bônus vai na observação de cada clube")
EXPLICACOES.setdefault("1934", []).append(
    "RC5-501 (30/12/2026): Circolo Sportivo Italiano com 4 pontos, como a tabela oficial (ajuste -5): \"their 5 remaining "
    "matches were awarded to their opponents, Circolo gaining 0 pts\" (peru34); o 9º lugar não muda. D-267: a ordem já era a "
    "da tabela oficial, com o bônus da liga de reservas (ORDEM_DA_PAGINA); o bônus vai na observação de cada clube")
# RC5-592 (revisão de 02/01/2027; D-74 e D-229): a classificação de 1931, 1933 e 1934 passa a ter também J, V, E, D e gols
# da tabela oficial (importar.NUMEROS_DA_PAGINA); posições, campeão e vice iguais
EXPLICACOES["1931"].append(
    "RC5-592 (02/01/2027; D-74): J, V, E, D e gols da classificação pela tabela oficial (peru31): Atlético Chalaco 27-25 "
    "(jogos 26-24), Sportivo Tarapacá 20-25 (19-24), Unión Buenos Aires 19-25 (19-24) e Sportivo Unión 18-20 (18-21): "
    "diferença de 1 gol sem explicação na página (nenhum W.O. nem nota a explica); os jogos ficam como a página os dá")
EXPLICACOES["1933"].append(
    "RC5-592 (02/01/2027; D-74 e D-229): J, V, E, D e gols da classificação pela tabela oficial (peru33): Sport Progreso 9 J "
    "3-1-5 13-21 e Circolo 9 J 1-3-5 11-14 (jogos: 8 J, 12-20 e 10-13). A página conta o Circolo x Sport Progreso "
    "(\"originally 1-1, considered W.O. per both\") como derrota dos dois, com os gols de campo, e -1 ponto pelo W.O. "
    "(\"walkover -1 pt\"): ajuste -1 aos dois, pontos iguais (15 e 13). No jogo fica \"awd\" sem gols (D-229)")
EXPLICACOES["1934"].append(
    "RC5-592 (02/01/2027; D-74 e D-229): gols da classificação pela tabela oficial (peru34): Universitario 14-8 (jogos "
    "11-5), Sporting Tabaco 13-14 (11-12) e Ciclista Lima 6-20 (5-19): a página conta os gols de campo dos W.O. Sporting "
    "Tabaco x Universitario (\"finished 2-2\") e Universitario x Ciclista Lima (\"finished 1-1\"); nos jogos os W.O. ficam "
    "sem gols (D-229)")
# RC5-395 e RC5-396 (revisão de 29/12/2026): o que muda na classificação
EXPLICACOES.setdefault("1984", []).append(
    "RC5-395: os quatro jogos dos \"Playoffs\" do Regional (peru84, \"U.T.C. - Dep. Municipal 2-2, 1-1 (Pen: 5-3)\" e "
    "\"Bolognesi - Atlético Chalaco 1-1, 2-1\", ida e volta numa linha) entram como \"Repechaje do Regional\", com data, "
    "mando, estádio e gols da Wikipédia em espanhol. A classificação continua a tabela final do Descentralizado (CNI 3º, "
    "2º da tabela e da Liguilla); Deportivo Municipal e Atlético Chalaco, eliminados no repechaje, vêm depois (15º e 16º). "
    "Numa versão anterior a linha \"Bolognesi - Atlético Chalaco\" era lida pela metade, como \"Semifinal\" (Coronel "
    "Bolognesi 2-1 Atlético Chalaco), e mexia no 3º lugar")
EXPLICACOES.setdefault("1986", []).append(
    "RC5-396: a preliminar e as quartas da Liguilla Regional são fases do Regional (\"Fase preliminar do Regional\", "
    "\"Quartas de final do Regional\"), não do Descentralizado; do 3º ao 6º fica a ordem da Liguilla do Descentralizado "
    "(peru86: 3. Dep. Municipal, 4. Sport Boys, 5. Sporting Cristal, 6. U.T.C.). RC5-397: a preliminar \"[Oct 22, 24]\" "
    "fica com 22/10 nos dois jogos do dia e 24/10 no replay San Agustín 1-0 Coronel Bolognesi (Wikipédia em espanhol); o "
    "1º jogo, 0-1, anulado, não entra")


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "10. Juan Aurich            44  7 16 22  43-80  37":
        "peru00:793: V+E+D (7+16+22 = 45) diferente de J (44) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "1. Universitario de Deportes          10 - 5 - 2 - 0 - 3 - 13 - 10 -  19   8.0    27     [To Semifinals]":
        "peru81:202: tabela com hífens entre as colunas, que o leitor não lê; fica fora da conferência",
    "2. Deportivo Municipal (Lima)         10 - 6 - 0 - 1 - 3 - 13 -  8 -  18   7.5    25.5   [To Semifinals]":
        "peru81:203: tabela com hífens entre as colunas, que o leitor não lê; fica fora da conferência",
    "5. Hostal Rey             16  3  5  9  16-27  11  [I]":
        "peru84:372: V+E+D (3+5+9 = 17) diferente de J (16) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "Sport Boys - Los Espartanos         0-0 / 1-1 (8-7)p          Sport Boys [To Descentralizado]":
        "peru86:63: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Unión Huaral - Unión Minas          4-1 / 0-4 (2-3)p         Unión Minas [To Descentralizado]":
        "peru86:64: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Juventud La Palma - Alfonso Ugarte  1-0 / 0-3 (3-2)p   Juventud La Palma [To Descentralizado]":
        "peru86:65: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Atletico Grau      -  0-0 0-0 0-3 1-0 1-2 1-1":
        "peru88:597: linha de tabela de confrontos, formato que o leitor comum não lê (a conferência dessa "
        "fase fica sem ela)",
    "6. Hungaritos Iquitos          12- 9 ( 9-15)  3 3 6 Rel":
        "peru88:610: tabela no formato \"pontos-contra (gols) V E D\": o leitor não lê; fica fora da "
        "conferência",
    "Alipio Ponce       -  1-2 1-0 2-2 0-0 3-0":
        "peru88:616: linha de tabela de confrontos, formato que o leitor comum não lê (a conferência dessa "
        "fase fica sem ela)",
    "Dep.Pucallpa       x   x  0-1  -  0-1 0-1":
        "peru88:619: linha de tabela de confrontos (Central Group do Regional de 1988; o \"x\" é W.O.), formato que o "
        "leitor comum não lê (a conferência dessa fase fica sem ela; antes estava como \"FALTA NA COLETA\")",
    "6. Deportivo Pucallpa          10- 2 ( 2-16)  0 2 8 Rel":
        "peru88:631: tabela no formato \"pontos-contra (gols) V E D\": o leitor não lê; fica fora da "
        "conferência",
    "Alfonso Ugarte     -  1-0 0-0 1-1 7-1 0-1":
        "peru88:636: linha de tabela de confrontos, formato que o leitor comum não lê (a conferência dessa "
        "fase fica sem ela)",
    "3. Alianza Naval               10-12 ( 7- 9)  5 2 3 Rel":
        "peru88:647: tabela no formato \"pontos-contra (gols) V E D\": o leitor não lê; fica fora da "
        "conferência",
    "Alianza Lima       -  2-0 3-2 1-1 1-0 0-1":
        "peru88:657: linha de tabela de confrontos, formato que o leitor comum não lê (a conferência dessa "
        "fase fica sem ela)",
    "Sporting Cristal Lima-Universitario Lima 2-1 aet":
        "peru88:946: resumo do campeão: repete a final da linha 941 (Sporting Cristal 2-1 Universitario, com "
        "prorrogação), já lida",
    "2. FBC Melgar           6   3   0   2   1    8    2    11":
        "peru89:276: V+E+D (3+0+2 = 5) diferente de J (6) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "3. Coronel Bolognesi    5   1   1   1   2    2    7     6":
        "peru89:277: V+E+D (1+1+1 = 3) diferente de J (5) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "Universitario    - Cienciano            2-0 / 1-2             Universitario [To Semifinals]":
        "peru89:383: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Alianza Atlético - Defensor Lima            / 1-2             Defensor Lima [To Semifinals]":
        "peru89:385: ida e volta numa linha só com o placar da volta (\"A - B   / 1-2\"), que o leitor comum não lê: "
        "a volta entra pelos EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Union Tarapoto   - Union Huaral             / 0-4             Union Huaral [To Semifinals]":
        "peru89:386: ida e volta numa linha só com o placar da volta (\"A - B   / 1-2\"), que o leitor comum não lê: "
        "a volta entra pelos EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Alianza Lima     - Universitario        0-2 / 1-0             Universitario [To Final]":
        "peru89:390: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Defensor Lima - Universitario           1-1 / 1-1 (5-4)p":
        "peru89:395: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "FBC Melgar     -Alianza Lima   2-0 / 1-3(4-5)p          FBC Melgar    to Liguilla":
        "peru90:150: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Deportivo Junin-Universitario  1-0 / 1-6                Universitario to Liguilla":
        "peru90:151: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Dep. Hospìtal  -Union Huaral   1-1 / 1-5                Union Huaral  to Liguilla":
        "peru90:152: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Sport Boys     -Sport Pacifico 0-0 / .-.                Sport Boys*   to Liguilla":
        "peru90:153: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Universitario - Union Tarapoto   5-0 / 1-1              Universitario to Liguilla":
        "peru90:224: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "A.D. Tarma    - Alianza Lima     0-1 / 0-6              Alianza Lima  to Liguilla":
        "peru90:225: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "Union Huaral  - Alianza Atletico 1-1 / 0-1              Alianza Atl.  to Liguilla":
        "peru90:227: ida e volta numa linha (\"A - B   x-y / z-w\"), que o leitor comum não lê: os jogos entram pelos "
        "EXTRAS (_EXTRAS_IDA_VOLTA, parte 3b do parecer de 23/12/2026)",
    "4.Alianza Lima           44 21 15  9  70-38  75":
        "peru98:721: V+E+D (21+15+9 = 45) diferente de J (44) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
}
