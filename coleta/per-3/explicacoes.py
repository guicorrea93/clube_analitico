"""Correções e explicações da coleta do 3º nível peruano (per-3), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

# PER3-006 (parecer de 23/12/2026, parte 2b): o Rauker FC (grupo C da Liga 3 2025) não se apresentou nas duas primeiras
# rodadas e foi desclassificado; a tabela da RSSSF (peru2025) lhe dá 16 derrotas por 0-3 ("Rauker FC lost the following
# matches and conceded a 0-3 defeat"), mas a página só lista 2 desses jogos (Nuevo San Cristóbal 3-0, rodada 2; Rauker 0-3
# UD Ascensión, rodada 3). Entram os 14 que faltam, sem data (não foram jogados), um em casa de cada clube (mando presumido)
_RAUKER_OBS = ("W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da "
               "RSSSF peru2025); jogo não disputado, sem data; mando presumido")
_RAUKER_ADV = ["Deportivo Ucrania", "Ucayali FC", "Nuevo San Cristóbal", "Sport Huancayo (reservas)", "ADT (reservas)",
               "UD Ascensión", "Ecosem Pasco", "Deportivo Municipal Pangoa"]
EXTRAS: dict[str, list[dict]] = {
    "2025": [*[{"mandante": "Rauker FC", "visitante": c, "gm": 0, "gv": 3, "esp": "awd", "fonte_id": "rsssf:peru2025:1657",
                "obs": _RAUKER_OBS} for c in _RAUKER_ADV if c != "UD Ascensión"],
             *[{"mandante": c, "visitante": "Rauker FC", "gm": 3, "gv": 0, "esp": "awd", "fonte_id": "rsssf:peru2025:1657",
                "obs": _RAUKER_OBS} for c in _RAUKER_ADV if c != "Nuevo San Cristóbal"]],
}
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
_DATA_2010 = ("PER3-005: a RSSSF (peru2010) dá \"First Legs [Dec 5]\" nas semifinais e \"Final, First Leg [Dec 12]\", o "
              "mesmo dia das voltas das semifinais; a Wikipédia em espanhol (\"Copa Perú 2010\", {{Partidos}} com estádio e "
              "árbitro) dá as idas das semifinais em 08/12/2010 e a ida da final em 15/12/2010 (volta em 19/12)")
CORRIGE: dict[tuple[str, str], dict] = {
    ("2010", "peru2010:1318"): {"data": "2010-12-08", "motivo": _DATA_2010},
    ("2010", "peru2010:1319"): {"data": "2010-12-08", "motivo": _DATA_2010},
    ("2010", "peru2010:1328"): {"data": "2010-12-15", "motivo": _DATA_2010},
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
             "desses jogos; os outros 14 entram como W.O. 3-0 para cada adversário, sem data e com o mando presumido (um "
             "jogo em casa de cada clube), pela nota da tabela do grupo C (PER3-006, parecer de 23/12/2026).",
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
# RC5-497 (30/12/2026): os grupos das Liguillas e a ordem abaixo do pódio pela Tabla Acumulada (D-74, D-263 item 4)
for _t, _txt in (
        ("2025", "RC5-497: os 48 jogos das Liguillas, que vinham todos no grupo \"4\" (o último título \"Group 4\" da RSSSF "
                 "antes das rodadas), ficam nos grupos A a D (as tabelas \"Group 1\" a \"Group 4\" da RSSSF, os mesmos clubes "
                 "dos grupos A a D da Wikipédia em espanhol). Entre os eliminados na mesma fase, a posição no grupo publicada "
                 "(com a bonificação da 1ª fase) e, na mesma posição, a Tabla Acumulada da Wikipédia em espanhol, no lugar dos "
                 "pontos do grupo: 7º Unión Santo Domingo e 8º Alianza Lima B (2ºs de grupo, caídos nas quartas; antes ao "
                 "contrário, pelo saldo do grupo); 9º Valle Sagrado e 10º Juventud Cautivo (3ºs); 15º Nuevo San Cristóbal e "
                 "16º Deportivo Lute (4ºs). Pódio e rebaixados iguais"),
        ("2026", "RC5-497: os 48 jogos das Liguillas, que vinham sem grupo (a Wikipédia dá o grupo numa coluna da seção "
                 "\"Resultados\"), ficam nos grupos A a D das tabelas da página; os 46 jogos da 1ª fase sem grupo também (o "
                 "Juventud Santo Domingo, fora da tabela do grupo A da RSSSF (16 J e 6-2-6 na linha), e os excluídos Corazón de León e "
                 "José María Arguedas, na linha \"-.\" do grupo D, pelo grupo dos adversários). Entre os eliminados na mesma "
                 "fase, a posição no grupo publicada (com a bonificação da 1ª fase: no grupo D o Melgar B é 1º com +2; pelos "
                 "jogos seria o Ecosem Pasco, pelo saldo) e, na mesma posição, a Tabla Acumulada, no lugar dos pontos do "
                 "grupo: 5º Melgar B e 6º Amigos Siempre Amigos (1ºs de grupo, caídos nas quartas); 11º Sporting Company e "
                 "12º Universitario B (3ºs); 13º Deportivo Ucrania e 14º Juan Aurich, 15º Cultural Volante e 16º UD "
                 "Ascensión (4ºs). Pódio e rebaixados iguais")):
    EXPLICACOES.setdefault(_t, []).append(_txt)
# PER3-011 (parte 3b do parecer de 23/12/2026): placares de volta da RSSSF que a Wikipédia em espanhol dá de outro jeito;
# o classificado é o mesmo nas duas. Sem 3ª fonte (a Wikipédia em inglês e os espelhos copiam a es; a busca em 25/12/2026 não
# achou súmula nem notícia dos jogos): fica a RSSSF, fonte de base de todos os jogos da edição
_PER3_011 = "placar da RSSSF x Wikipédia em espanhol, sem 3ª fonte (PER3-011): fica a RSSSF, com o mesmo classificado nas duas"
for _a, _jogos in {"2006": "Universidad Andina 3-0 Senati FC (es 3-1)",
                   "2007": "Sport Vallejo 1-0 Sport Pizarro (es 2-1), Cooperativa Bolognesi 1-1 Deportivo Hospital (es 0-1) e "
                           "Juan Aurich 1-0 Sport Vallejo (es 2-0)",
                   "2014": "Juventud América 2-2 Sport Loreto (es 0-0)"}.items():
    EXPLICACOES[_a] = EXPLICACOES.get(_a, []) + [f"{_PER3_011}: {_jogos}"]


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "1. Sport Vallejo ............  14  - 6 - 4 - 2 - 0 -  7 -  1   [Qualify to Etapa Nacional]":
        "copaperu06:133: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2. Hospital Pucallpa ........   9  - 6 - 2 - 3 - 1 - 10 -  8   [Qualify to Etapa Nacional]":
        "copaperu06:162: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Sport Victoria ...........  21  - 10 - 6 - 3 - 1 - 23 -  7   [Qualify to Etapa Nacional]":
        "copaperu06:225: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2. Sport Huamanga ...........  21  - 10 - 6 - 3 - 1 - 19 - 10   [Qualify to Etapa Nacional]":
        "copaperu06:226: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. León de Huánuco ..........   9  - 4 - 3 - 0 - 1 -  8 -  4   [Qualify to Etapa Nacional]":
        "copaperu06:249: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Senati F.C. ..............  10  - 4 - 3 - 1 - 0 - 15 -  2   [Qualify to Semifinals]":
        "copaperu06:286: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2. Deportivo G.E.R. .........   5  - 4 - 1 - 2 - 1 -  5 -  4   [Qualify to Semifinals]":
        "copaperu06:287: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Total Clean ..............  10  - 4 - 3 - 1 - 0 - 13 -  3   [Qualify to Semifinals]":
        "copaperu06:299: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Universidad Andina .......  14  - 6 - 4 - 2 - 0 - 18 -  6   [Qualify to Etapa Nacional]":
        "copaperu06:352: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Juan Aurich ..............  16  - 6 - 5 - 1 - 0 - 26 -  4   [Qualify to Etapa Nacional]":
        "copaperu06:58: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Corazón Micaelino ........  15  - 6 - 5 - 0 - 1 - 12 -  1   [Qualify to Etapa Nacional]":
        "copaperu06:78: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Sport Huamanga ...........   9  -  4 - 3 - 0 - 1 -  8 -  3   [Qualify to Etapa Nacional]":
        "copaperu07:205: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Sport Victoria ...........  12  -  5 - 4 - 0 - 1 -  9 -  6   [Qualify to Etapa Nacional]":
        "copaperu07:221: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Alianza Universidad ......  12  - 4 - 4 - 0 - 0 -  6 -  0   [Qualify to Etapa Nacional]":
        "copaperu07:259: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Unión Minas ..............   9  - 4 - 3 - 0 - 1 -  6 -  2   [Qualify to Semifinals]":
        "copaperu07:285: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Idunsa ...................  12  - 4 - 4 - 0 - 0 - 15 -  1   [Qualify to Semifinals]":
        "copaperu07:298: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Deportivo Garcilaso ......  15  - 6 - 5 - 0 - 1 - 16 -  5   [Qualify to Etapa Nacional]":
        "copaperu07:335: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Deportivo Curibamba ......  19  - 8 - 6 - 1 - 1 - 16 -  6   [Qualify to Etapa Nacional]":
        "copaperu07:363: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Juan Aurich ..............  14  - 6 - 4 - 2 - 0 - 28 -  6   [Qualify to Etapa Nacional]":
        "copaperu07:80: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Defensor Porvenir ........  13  - 6 - 4 - 1 - 1 - 12 -  6   [Qualify to Etapa Nacional]":
        "copaperu08:120: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Comerciantes Unidos ......  14  - 6 - 4 - 2 - 0 -  9 -  2   [Qualify to Etapa Nacional, and wins Region II]":
        "copaperu08:142: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2. Tecnológico Campo Verde ..   9  - 6 - 2 - 3 - 1 -  8 -  7   [Qualify to Etapa Nacional]":
        "copaperu08:171: tabela com hífens entre as colunas, que o leitor não lê; fica fora da conferência",
    "1. Sport Huamanga ...........  10  - 4 - 3 - 1 - 0 -  6 -  1   [Qualify to Etapa Nacional]":
        "copaperu08:274: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Cobresol FC ..............   9  - 4 - 3 - 0 - 1 - 16 -  4   [Qualify to Region VII Semifinals]":
        "copaperu08:295: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. IDUNSA ...................  10  - 4 - 3 - 1 - 0 - 15 -  3   [Qualify to Region VII Semifinals]":
        "copaperu08:308: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2. Atlético Huracán .........   4  - 4 - 1 - 1 - 2 -  9 - 10   [Qualify to Region VII Semifinals]":
        "copaperu08:309: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Policial Santa Rosa ......  13  - 6 - 4 - 1 - 1 - 12 -  6   [Qualify to Etapa Nacional]":
        "copaperu08:343: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Diablos Rojos ............  17  - 8 - 5 - 2 - 1 - 15 - 11   [Qualify to Etapa Nacional]":
        "copaperu08:373: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Sport Huancayo ................   6 - 3 - 2 - 0 - 1 -  4 -  2   [Promoted to Primera División]":
        "copaperu08:424: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2. Colegio Nacional de Iquitos ...   5 - 3 - 1 - 2 - 0 -  4 -  3   [Promoted to Primera División]":
        "copaperu08:425: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "3. Atlético Torino ...............   4 - 3 - 1 - 1 - 1 -  3 -  4   [To 2009 Segunda División]":
        "copaperu08:426: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "4. Cobresol F.C. .................   1 - 2 - 0 - 1 - 2 -  4 -  6   [To 2009 Segunda División]":
        "copaperu08:427: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Atlético Torino ..........  12  - 5 - 4 - 0 - 1 - 21 -  2   [Qualify to Etapa Nacional]":
        "copaperu08:65: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Renovación Pacífico .......  14  - 6 - 4 - 2 - 0 - 14 -  7   [Qualify to Etapa Nacional]":
        "copaperu08:85: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Universitario Trujillo .... 18  - 8 - 8 - 0 - 2 - 21 -  5   [Qualified to Etapa Nacional]":
        "copaperu09:118: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Tecnológico Campo Verde ..  13  - 6 - 4 - 1 - 1 - 15 - 11   [Qualified to Etapa Nacional]":
        "copaperu09:175: tabela com hífens entre as colunas, que o leitor não lê; fica fora da conferência",
    "1. Alianza Universidad ......  10  - 4 - 3 - 1 - 0 -  9 -  4   [Qualified to Etapa Nacional]":
        "copaperu09:214: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. León de Huánuco ..........  10  - 4 - 3 - 1 - 0 -  7 -  1   [Qualified to Etapa Nacional]":
        "copaperu09:227: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Deportivo Municipal ......  10  - 4 - 3 - 1 - 0 - 18 -  3   [Qualified to Etapa Nacional]":
        "copaperu09:264: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2  Olímpico Peruano .........   7  - 4 - 2 - 1 - 1 - 16 -  6":
        "copaperu09:265: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2. San Lino .................   5  - 4 - 1 - 2 - 1 -  3 -  5   [To Semifinal]":
        "copaperu09:289: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Unión Minas ..............  12  - 4 - 4 - 0 - 0 - 17 -  3   [To Semifinal]":
        "copaperu09:301: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. José María Arguedas ......  12  - 5 - 4 - 0 - 1 - 11 -  3   [Qualified to Etapa Nacional]":
        "copaperu09:339: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Diablos Rojos ............  10  - 6 - 2 - 1 - 2 - 17 -  9   [Qualified to Etapa Nacional]":
        "copaperu09:362: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Defensor San José ........  15  - 6 - 5 - 0 - 1 - 10 -  1   [Qualified to Etapa Nacional]":
        "copaperu09:55: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. San Francisco de Asís .....  13  - 6 - 4 - 1 - 1 - 11 -  7   [Qualified to Etapa Nacional]":
        "copaperu09:76: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Universitario de Trujillo .  9  - 4 - 3 - 0 - 1 -  9 -  2   [To Semfinals]":
        "peru2011:1019: tabela com hífens entre as colunas, que o leitor não lê; fica fora da conferência",
    "1. Huallaga FBC ..............  9  - 4 - 3 - 0 - 1 - 11 -  1  [To Semifinals]":
        "peru2011:1032: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2. Universidad Técnica .......  9  - 4 - 3 - 0 - 1 -  7 -  5  [To Semifinals - as best second place team]":
        "peru2011:1033: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Univ. Nacional de Ucayali .  7  - 3 - 2 - 1 - 0 - 11 -  4   [To Etapa Nacional]":
        "peru2011:1060: tabela com hífens entre as colunas, que o leitor não lê; fica fora da conferência",
    "1. Los Tigres ................  7  - 3 - 2 - 1 - 0 -  9 -  1   [To Etapa Nacional]":
        "peru2011:1072: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Alianza Universidad ......  14  - 6 - 4 - 2 - 0 - 13 -  4   [To Etapa Nacional]":
        "peru2011:1143: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Sport Victoria ...........  15  - 6 - 5 - 0 - 1 - 17 -  6   [To Etapa Nacional]":
        "peru2011:1174: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Defensor Zarumilla .......  13  - 6 - 4 - 1 - 1 - 12 -  4   [To Etapa Nacional]":
        "peru2011:1194: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Sportivo Huracán .........  15  - 6 - 5 - 0 - 1 - 23 -  4  [To Semifinals]":
        "peru2011:1227: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "2. Unión Minas ..............  12  - 6 - 4 - 0 - 2 -  8 -  6  [To Semifinals]":
        "peru2011:1228: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Real Garcilaso ...........  18  - 8 - 6 - 0 - 2 - 30 -  5   [To Etapa Nacional]":
        "peru2011:1291: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "1. Franciscano San Román ....  13  - 6 - 4 - 1 - 2 -  7 -  5   [To Etapa Nacional]":
        "peru2011:1314: tabela no formato \"Pts - J - V - E - D - GP - GC\" (Copa Perú, com pontilhado), que o "
        "leitor não lê; fica fora da conferência",
    "33.Unidos por el Progreso (Chachapoyas)  6  2  1  1    6- 6      7       70      0":
        "peru2015:1636: V+E+D (2+1+1 = 4) diferente de J (6) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "26. Estudiantil CNI (Iquitos)            6  2  3  0    4- 3    9":
        "peru2018:1751: V+E+D (2+3+0 = 5) diferente de J (6) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
}
