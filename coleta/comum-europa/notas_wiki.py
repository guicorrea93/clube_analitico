"""Notas da tabela da Wikipédia en (note_XXX, hth_XXX) em português, para a observação da classificação final (revisão
QE-007, FR-014, DE-007, PT-015).

Fica em português o que explica a classificação: desempate (confronto direto), punição, rebaixamento ou permanência fora do
padrão, mudança de nome ou fusão. As notas de vaga europeia (classificação para copas, "would have qualified", Intertoto)
são descartadas: não dizem nada da classificação e muitas são hipotéticas (banimento inglês de 1985-1990).

Uso: traduzir(texto) -> texto em português ou None (descartada). As frases que as regras não cobrem estão em MANUAL; uma
nota nova sem regra nem tradução levanta erro no importador (para não entrar inglês no pacote).
"""
from __future__ import annotations

import re

NUMEROS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
           "eleven": 11, "twelve": 12, "fifteen": 15, "eighteen": 18, "thirty": 30}
EUROPA = re.compile(r"(?i)\b(qualif\w*|UEFA|Champions League|European Cup|Cup Winners|Fairs Cup|Intertoto|Europa League|"
                    r"Conference League|European competition|play-off round|gained entry|entered the 20|licen[cs]e)\b")


def _n(s: str) -> int:
    s = s.lower()
    return int(s) if s.isdigit() else NUMEROS[s]


def _menos(s: str) -> str:
    """"N pontos a menos", no singular quando é 1."""
    n = _n(s)
    return f"{n} ponto a menos" if n == 1 else f"{n} pontos a menos"


def _placares(s: str) -> str:
    return s.replace("–", "-").strip().rstrip(".")


def _pontos(s: str) -> str:
    """"Lecce: 10 pts, Reggina: 4 pts" / "Marítimo 12, Boavista 4" -> "Lecce 10, Reggina 4"."""
    s = re.sub(r"\s*:\s*", " ", s.strip().rstrip("."))
    s = re.sub(r"\s*\bpts?\b\.?|\s*\bpoints?\b", "", s)
    return re.sub(r"\s*;\s*", ", ", s)


REGRAS: list[tuple[re.Pattern, callable]] = [
    # desempate pelo confronto direto ("X were ahead of Y on head-to-head away goals scored: ...", Turquia)
    (re.compile(r"^(.+?) (?:were |are |is )ahead of (.+?) on head[- ]to[- ]head (points and goal difference|points|record|"
                r"goal difference|away goals scored|away goals)[:;,]?\s*(.*?)\.?$", re.I),
     lambda m: f"{m.group(1)} à frente de {m.group(2).replace(' and ', ' e ')} "
               + {"goal difference": "pelo saldo no confronto direto", "away goals scored": "pelos gols fora no confronto direto",
                  "away goals": "pelos gols fora no confronto direto",
                  "points and goal difference": "pelo confronto direto (pontos e saldo)"}.get(m.group(3).lower(), "pelo confronto direto")
               + (f": {_pontos(_placares(m.group(4)))}" if m.group(4) else "")),
    (re.compile(r"^(.+?) (?:were |are |is )ahead of (.+?) on overall goal difference\.?$", re.I),
     lambda m: f"{m.group(1)} à frente de {m.group(2)} pelo saldo de gols geral"),
    (re.compile(r"^(.+?) (?:finished|is|are ranked|ranked|placed)? ?ahead of (.+?) on head[- ]to[- ]head (points|record|goal difference|goals)[:;,]?\s*(.*?)\.?$", re.I),
     lambda m: f"{m.group(1)} à frente de {m.group(2).replace(' and ', ' e ')} pelo "
               + {"goal difference": "saldo no confronto direto", "goals": "gols no confronto direto"}.get(m.group(3).lower(), "confronto direto")
               + (f": {_pontos(_placares(m.group(4)))}" if m.group(4) else "")),
    (re.compile(r"^Head[- ]to[- ]head points:\s*(.*)$", re.I), lambda m: f"pontos no confronto direto: {_pontos(m.group(1))}"),
    (re.compile(r"^Positions? (?:determined|decided|defined) by head[- ]to[- ]head points[:.]?\s*(.*)$", re.I),
     lambda m: f"posições pelo confronto direto: {_pontos(m.group(1))}"),
    (re.compile(r"^Head[- ]to[- ]head (?:was used as a tie-breaker|record) between (.+?) and (.+?)\.?$", re.I),
     lambda m: f"{m.group(1)} e {m.group(2)} desempatados pelo confronto direto"),
    (re.compile(r"^(.+?) (?:finished |is |placed )?ahead of (.+?) on overall goal difference\.?$", re.I),
     lambda m: f"{m.group(1)} à frente de {m.group(2)} pelo saldo de gols geral"),
    (re.compile(r"^(.+?) finished ahead of (.+?) on head[-–]to[-–]head (?:away goals(?: scored)?|goal-difference)[:;,]?\s*(.*?)\.?$", re.I),
     lambda m: f"{m.group(1)} à frente de {m.group(2)} pelo confronto direto (saldo e gols fora)"
               + (f": {_placares(m.group(3))}" if m.group(3) else "")),
    (re.compile(r"^(.+?) finished ahead of (.+?) on goal difference\s*[:;,]?\s*(.*?)\.?$", re.I),
     lambda m: f"{m.group(1)} à frente de {m.group(2)} pelo saldo de gols" + (f": {_placares(m.group(3)).replace(' = ', ' ')}" if m.group(3) else "")),
    (re.compile(r"^(.+?) ahead on head-to-head record;\s*(.*?)\.?$", re.I),
     lambda m: f"{m.group(1)} à frente pelo confronto direto: {_placares(m.group(2))}"),
    (re.compile(r"^Head-to-head record:\s*(.*)$", re.I), lambda m: f"pontos no confronto direto: {_pontos(m.group(1))}"),
    (re.compile(r"^Head-to-head away goals(?: scored)?:\s*(.*?)\.?$", re.I),
     lambda m: f"gols fora no confronto direto: {m.group(1)}"),
    (re.compile(r"^(\S[^:]{1,40}): (\d+) points?$", re.I), lambda m: f"pontos no confronto direto: {m.group(1)} {m.group(2)}"),
    (re.compile(r"^(.+?) had (\w+) points? deducted\.?$", re.I), lambda m: f"{m.group(1)}: {_menos(m.group(2))}"),
    # confronto direto só com códigos e placares ("SEV 1–3 ATM; ATM 1–0 SEV", "OSA: 10 pts; CEL: 7 pts")
    (re.compile(r"^[A-ZÁÉÍÓÚÇ]{2,4}\b[A-ZÁÉÍÓÚÇ0-9:;,.()\s\-–→=+*]*(?:pts?\.?)?[A-ZÁÉÍÓÚÇ0-9:;,.()\s\-–→=+*pts]*$"),
     lambda m: "confronto direto: " + re.sub(r"\s*\bpts?\b\.?", "", m.group(0).replace("–", "-")).strip().rstrip(".")),
    # Grécia: "Head-to-head points (goal difference): Edessaikos 3 (+2), Athinaikos 3 (-2)"
    (re.compile(r"^Head[- ]to[- ]head points \(goal difference\):\s*(.*?)\.?$", re.I),
     lambda m: f"confronto direto (pontos e saldo): {m.group(1)}"),
    # Grécia: desempate simples ("7th place play-off: PAOK–Aris 0–0", "Relegation play-out: Panionios–Makedonikos 3–2")
    (re.compile(r"^(Championship play[-–]off|Relegation play-out|(\d+)(?:st|nd|rd|th)[- ]place play-off|"
                r"(\d+)(?:st|nd|rd|th)[–-](\d+)(?:st|nd|rd|th) place play-off):\s*([^,;]+?\d+[–-]\d+(?:,\s*[^,;]+?\d+[–-]\d+)*)"
                r"(?:\s*\(see below\))?\.?$", re.I),
     lambda m: ("desempate pelo título" if m.group(1).lower().startswith("champ") else
                "desempate contra o rebaixamento" if m.group(1).lower().startswith("releg") else
                f"desempate pelo {m.group(2)}º lugar" if m.group(2) else f"desempate do {m.group(3)}º ao {m.group(4)}º lugar")
               + f": {_placares(m.group(5)).replace('–', '-')}"),
    # punições
    (re.compile(r"^(.+?) (?:were|was|have been|had been) (?:docked|deducted) (\w+) points?\.?$", re.I),
     lambda m: f"{m.group(1)}: {_menos(m.group(2))}"),
    (re.compile(r"^(\w+) points? deducted\.?$", re.I), lambda m: f"{_menos(m.group(1))}"),
]

# frases sem regra: a tradução (None = descartada). Chave = a nota como vem da Wikipédia (sem o ponto final).
MANUAL: dict[str, str | None] = {
    # Romênia (rou-1)
    'G 2-0 O; O 1-0 G; O 3-1 B; B 3-0 O; G 2-0 B; B 3-1 G': 'confronto direto: G 2-0 O; O 1-0 G; O 3-1 B; B 3-0 O; G 2-0 B; B 3-1 G',
    'A 2–0 P; P 1-0 A; A 3–1 R; R 2–1 A; P 4-1 R; R 2–1 P': 'confronto direto: A 2-0 P; P 1-0 A; A 3-1 R; R 2-1 A; P 4-1 R; R 2-1 P',
    'Rapid București had 1 point deducted for walking off in round 13':
        '1 ponto a menos por abandonar o campo na 13ª rodada',
    'OȚE: 8 pts; GLO: 5 pts; POL: 2 pts': 'confronto direto: Oțelul 8 pontos, Gloria 5, Politehnica 2',
    'Argeș Pitești 0-3 Național București; Național București 0-2 Argeș Pitești':
        'confronto direto: Argeș Pitești 0-3 Național București; Național București 0-2 Argeș Pitești',
    'Timișoara were docked 6 points after not respecting a ruling from CAS. However, this decision was revoked by the CAS on '
    '11 June 2009': '6 pontos a menos por não cumprir uma decisão do CAS; a punição foi anulada pelo CAS em 11/06/2009',
    'Oțelul Galați were deducted two points because of debts owed to agent Codoban Tătar Ionel':
        '2 pontos a menos por dívidas com o empresário Codoban Tătar Ionel',
    'OȚE 0-1 CEA; CEA 2-0 OȚE': 'confronto direto: Oțelul 0-1 Ceahlăul; Ceahlăul 2-0 Oțelul',
    'BRA: 8 pts; ACS: 4 pts; SĂG: 3 pts': 'confronto direto: Brașov 8 pontos, ACS Poli 4, Săgeata 3',
    'CFR Cluj were deducted ten points for failing to comply with licensing requirements':
        '10 pontos a menos por descumprir as regras de licenciamento',
    'Petrolul Ploiești were deducted six points for failing to comply with licensing requirements':
        '6 pontos a menos por descumprir as regras de licenciamento',
    'ACS Poli Timișoara were not relegated because the winners of 2015–16 Liga II, Rapid București, were excluded from Liga '
    'I after the club went to dissolution':
        'não caiu: o campeão da Liga II de 2015/16, o Rapid București, foi excluído da Liga I ao ser dissolvido',
    'CFR Cluj were deducted six points for failing to comply with licensing requirements':
        '6 pontos a menos por descumprir as regras de licenciamento',
    'Pandurii Târgu Jiu were deducted six points (three for failing to comply with licensing requirements and three as '
    'penalty points)': '6 pontos a menos (3 por descumprir as regras de licenciamento e 3 de punição)',
    'Poli Timișoara were deducted 14 points; eight points for failing to get enough points in the previous season and six '
    'points for failing to comply with licensing requirements':
        '14 pontos a menos: 8 por não ter feito pontos suficientes na temporada anterior e 6 por descumprir as regras de '
        'licenciamento',
    'Târgu Mureș were deducted nine points for failing to comply with licensing requirements':
        '9 pontos a menos por descumprir as regras de licenciamento',
    'Astra is ahead of Viitorul on head-to-head results: Astra–Viitorul 3–1, Viitorul–Astra 1–1':
        'à frente do Viitorul pelo confronto direto: Astra 3-1 Viitorul, Viitorul 1-1 Astra',
    'Concordia is ahead of Voluntari on head-to-head results: Voluntari–Concordia 0–1, Concordia–Voluntari 3–1':
        'à frente do Voluntari pelo confronto direto: Voluntari 0-1 Concordia, Concordia 3-1 Voluntari',
    'Astra Giurgiu were deducted 3 points due to financial reasons': '3 pontos a menos por razões financeiras',
    'Points in the regular season: UTA 37, Gaz 33, Viitorul 31':
        'pontos na fase regular: UTA 37, Gaz Metan 33, Viitorul 31',
    'Points w/o rounding: Argeș 31.0, Dinamo 30.5': 'pontos sem o arredondamento: Argeș 31,0, Dinamo 30,5',
    'Gaz Metan Mediaș were deducted 22 points due to financial reasons': '22 pontos a menos por razões financeiras',
    'Academica were deducted 44 points due to financial reasons. They later dissolved and restarted under a new name called '
    'HD Clinceni 2022': '44 pontos a menos por razões financeiras; depois o clube foi dissolvido e recomeçou como HD Clinceni 2022',
    'Gaz Metan Mediaș were deducted 50 points due to financial reasons. They later withdrew and completed under the name of '
    'ACS Mediaș 2022': '50 pontos a menos por razões financeiras; depois desistiu e terminou a temporada como ACS Mediaș 2022',
    'Hermannstadt was deposed with 9 points due to financial debts': '9 pontos a menos por dívidas',
    'Ranked on head-to-head points: Universitatea Craiova (4); Universitatea Cluj (1)':
        'à frente pelos pontos no confronto direto: Universitatea Craiova 4, Universitatea Cluj 1',
    'Ranked on head-to-head goal difference: Sepsi (+3); Hermannstadt (-3)':
        'à frente pelo saldo no confronto direto: Sepsi +3, Hermannstadt -3',
    'Ranked on head-to-head points: Politehnica Iași (4); Botoșani (1)':
        'à frente pelos pontos no confronto direto: Politehnica Iași 4, Botoșani 1',
    'Botoșani is ahead of Csíkszereda Miercurea Ciuc on points from the regular season':
        'à frente do Csíkszereda Miercurea Ciuc pelos pontos da fase regular',
    # Ucrânia (ukr-1)
    'Participant of the 1992 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 1992',
    'Participant of the 1993 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 1993',
    'Participant of the 1994 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 1994',
    'Participant of the 1995 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 1995',
    'Participant of the 1996 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 1996',
    'Participant of the 1997 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 1997',
    'Participants of the 1998 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 1998',
    'Participant of the 1999 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 1999',
    'Participant of the 2000 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 2000',
    'Participant of the 2001 Ukrainian Cup Final': 'finalista da Copa da Ucrânia de 2001',
    'Dynamo Kyiv is the winner of the 2025–26 Ukrainian Cup': 'campeão da Copa da Ucrânia de 2025/26',
    'Even on head-to-head points, away goals scored: Metalist +1, M. Zaporizhia 0':
        'empate nos pontos do confronto direto; à frente pelos gols fora nele: Metalist +1, Metalurh Zaporizhzhia 0',
    'Head to Head: Mariupol – Zorya +3=0-1, advantage Mariupol':
        'confronto direto: Mariupol 1 vitória, 0 empate e 1 derrota contra o Zorya (+3 no saldo), vantagem do Mariupol',
    'Head-to-head goal difference: Lviv +1, Oleksandriya -1':
        'à frente pelo saldo no confronto direto: FC Lviv +1, Oleksandriya -1',
    'Head-to-head points: Metalurh 7 pts, Metalist 9 pts, Dnipro 1 pt; On decision of the FFU executive committee, Metalurh '
    'had better head-to-head record with both Metalist and Dnipro separately (see #European qualifications case)':
        'pontos no confronto direto: Metalurh 7, Metalist 9, Dnipro 1; por decisão do comitê executivo da FFU, o Metalurh '
        'ficou à frente por ter o melhor confronto direto com o Metalist e com o Dnipro, separadamente',
    'Ranked on head-to-head points: Veres Rivne 4, Obolon Kyiv 1':
        'à frente pelos pontos no confronto direto: Veres Rivne 4, Obolon Kyiv 1',
    'Tied on head-to-head points, head-to-head goal difference, head-to-head goals scored':
        'empate nos pontos, no saldo e nos gols do confronto direto',
    'Between Round 26 and Round 28 Dynamo Kyiv and Shakhtar Donetsk had accumulated the same number of points. With the '
    'possibility that both teams could finish the competition on the same number of points, the administration of the '
    'Premier League decided on 2 May 2012 before Round 29, that if a Golden Match was to be played to decide the championship '
    'winner, the encounter would have taken place on 13 May 2012 in Zaporizhzhia at Slavutych Arena':
        'o Dynamo Kyiv e o Shakhtar Donetsk estavam empatados nos pontos entre as rodadas 26 e 28; a liga marcou um "jogo de '
        'ouro" para 13/05/2012 em Zaporizhzhia, caso terminassem empatados (não foi preciso)',
    'Chornomorets were docked 6 points for failing to satisfy contractual obligations with the Bosnian player Đorđe Inđić':
        '6 pontos a menos por não cumprir o contrato com o jogador bósnio Đorđe Inđić',
    'Desna Chernihiv and Mariupol confirmed that they cannot compete next season due to destroyed infrastructure and the '
    'difficult situation in their cities':
        'o Desna Chernihiv e o Mariupol não puderam disputar a temporada seguinte: estádios destruídos e a situação das '
        'cidades na guerra',
    'FC Dnipro was deducted a total of 12 points (six points by the FIFA Disciplinary Committee for failing to clear their '
    'debts with former coach Juande Ramos and his assistants, and six points by the Ukrainian Premier League for failing to '
    'comply with the decision of FIFA Disciplinary Committee to pay debts to former player Danilo Sousa Campos)':
        '12 pontos a menos: 6 da FIFA por dívidas com o ex-técnico Juande Ramos e os auxiliares, e 6 da liga por não pagar o '
        'ex-jogador Danilo Sousa Campos, como a FIFA mandou',
    'FC Dnipro was deducted a total of 24 points (six points by the FIFA Disciplinary Committee for failing to clear their '
    'debts with former coach Juande Ramos and his assistants, six points by the Ukrainian Premier League for failing to '
    'comply with the decision of FIFA Disciplinary Committee to pay debts to former player Danilo Sousa Campos, three more '
    'points by the FFU Control and Disciplinary Committee for failing execute one of the decisions of the committee, and 9 '
    'more points on 9 June 2017, after the end of the tournament.). On the decision of FIFA, FFU enforced relegation of FC '
    'Dnipro straight to the Second League, skipping the First League. In a near future FFU will adopt a decision which team '
    'will be replacing Dnipro in the First League':
        '24 pontos a menos: 6 da FIFA (dívidas com Juande Ramos), 6 da liga (dívida com Danilo Sousa Campos), 3 do comitê '
        'disciplinar da FFU e 9 em 09/06/2017, depois do fim do campeonato; por decisão da FIFA, rebaixado direto para a 3ª '
        'divisão',
    'Hoverla Uzhhorod had nine points deducted due to not complying with decisions of the FFU Control and Disciplinary '
    'Committee (CDC)': '9 pontos a menos por não cumprir decisões do comitê disciplinar da FFU',
    'Karpaty Lviv was deducted six points according to a decision by FIFA Disciplinary Committee on 4 March 2016':
        '6 pontos a menos por decisão do comitê disciplinar da FIFA de 04/03/2016',
    'Karpaty Lviv was expelled from the league for failing to appear to two games':
        'excluído da liga por não comparecer a dois jogos',
    'Karpaty Lviv were deducted a total of 9 points. Initially three points were deducted and then additional 6 points for '
    'non compliance with contractual agreements with player agents (regarding Martin Bogatinov)':
        '9 pontos a menos (3 e depois mais 6) por não cumprir acordos com empresários de jogadores (caso Martin Bogatinov)',
    'Metalist Kharkiv was stripped of their bronze award for this season by the Court of Arbitration for Sport in Lausanne '
    'in August 2013 for fixing of the match Karpaty Lviv – Metalist (of 19 April 2008)':
        'perdeu a medalha de bronze por decisão do CAS (agosto de 2013), pela manipulação do jogo Karpaty Lviv x Metalist de '
        '19/04/2008',
    'Metalurh Donetsk were deducted a total of 6 points on decision of the FIFA Disciplinary Committee (9 September 2014). '
    'After the season completed the president of FC Stal Dniprodzerzhynsk announced that the club will be merged with FC '
    'Metalurh Donetsk and replace them in the Premier League for the 2015&ndash;16 season. (14 June 2015)':
        '6 pontos a menos por decisão do comitê disciplinar da FIFA (09/09/2014); depois da temporada, fundiu-se com o Stal '
        'Dniprodzerzhynsk, que ficou com a vaga dele na Premier League de 2015/16 (14/06/2015)',
    'Oleksandriya were selected for the relegation play-offs as the replacement for the withdrawn Rukh Lviv. Officially, '
    'Rukh withdrew to concentrate on the youth football only, but rumors had that Rukh Lviv will be competing in the '
    'Ukrainian Second League. Later, they were indeed accepted to the Ukrainian Second League':
        'foi para a barragem de rebaixamento no lugar do Rukh Lviv, que desistiu (oficialmente, para se dedicar à base; '
        'depois foi aceito na 3ª divisão)',
    'On 20 May 2014, FC Volyn Lutsk were deducted three points by the FFU for breach of financial rules':
        '3 pontos a menos (FFU, 20/05/2014) por violar as regras financeiras',
    'On 6 May 2009 FC Kharkiv were docked 3 points by the Disciplinary Committee of the FPL (application fees)':
        '3 pontos a menos (comitê disciplinar da liga, 06/05/2009), por taxas de inscrição',
    'Tavria Simferopol were deducted 3 points for non compliance with contractual agreements with player agents (regarding '
    'Makhach Gadzhiyev)': '3 pontos a menos por não cumprir acordos com empresários de jogadores (caso Makhach Gadzhiyev)',
    'Volyn Lutsk was deducted six points on the request of Football Federation of Ukraine which received a letter from the '
    'FIFA Disciplinary Committee on 11 May 2017 urging to implement its decision of 15 March 2017, due to debts with former '
    'player Saša Stević':
        '6 pontos a menos, a pedido da FFU, para cumprir a decisão da FIFA de 15/03/2017 (dívidas com o ex-jogador Saša '
        'Stević)',
    'Volyn Lutsk were deducted a total of 9 points on decision of the FFU Control and Disciplinary Committee (24 February '
    '2015)': '9 pontos a menos por decisão do comitê disciplinar da FFU (24/02/2015)',
    'Volyn Lutsk were deducted a total of eighteen points. Twelve points were deducted initially by FIFA for non-payment of '
    'wages owed to former players (Issa Ndoye and Dušan Savić). An additional six points were deducted by the Football '
    'Federation of Ukraine due to the club not complying with FIFA directives. On 30 May 2016 some Ukrainian media announced '
    'that Volyn was issued the attestation for the next season without financial guarantees. Later same day a FFU '
    'representative confirmed that Volyn managed to provide financial guarantees and made all required pre pays on time':
        '18 pontos a menos: 12 da FIFA por salários não pagos a ex-jogadores (Issa Ndoye e Dušan Savić) e 6 da FFU por não '
        'cumprir a FIFA',
    'Vorskla Poltava was awarded the UPL Prestige Trophy for winning the consolation tournament':
        'ganhou o Troféu de Prestígio da liga, por vencer o grupo de rebaixamento',
    'Zorya Luhansk were initially deducted a total of 3 points on decision of the FFU Control Disciplinary Committee on 18 '
    'February 2015, but the decision was reversed and the FFU reinstated the three points to Zorya Luhansk. (17 June 2015)':
        'perdeu 3 pontos por decisão do comitê disciplinar da FFU (18/02/2015), mas a decisão foi revertida e os pontos '
        'devolvidos (17/06/2015)',
    # Azerbaijão (aze-1)
    'Matches won: Kapaz 8, Gabala 7': 'à frente pelo número de vitórias: Kəpəz 8, Qəbələ 7',
    'Matches won: Turan-Tovuz 17, Neftçi 16': 'à frente pelo número de vitórias: Turan Tovuz 17, Neftçi 16',
    # Israel (isr-1)
    "Bnei Sakhnin had 1 point deducted following riot in Hapoel Be'er Sheva match":
        "1 ponto a menos por tumulto no jogo com o Hapoel Be'er Sheva",
    "Hapoel Be'er Sheva had 2 points deducted following riot in Bnei Sakhnin match":
        "2 pontos a menos por tumulto no jogo com o Bnei Sakhnin",
    'Beitar Jerusalem deducted two points because of racial slurs by their fans':
        '2 pontos a menos por ofensas racistas da torcida',
    'Beitar Jerusalem had 1 point deducted following riot in Maccabi Haifa match':
        '1 ponto a menos por tumulto no jogo com o Maccabi Haifa',
    'Beitar Jerusalem were deducted two points for racist taunts from the crowd':
        '2 pontos a menos por ofensas racistas da torcida',
    'Bnei Sakhnin were deducted two points due to double contracts with players and staff':
        '2 pontos a menos por contratos duplos com jogadores e comissão técnica',
    'Deducted 1 point': '1 ponto a menos',
    'Deducted 2 points': '2 pontos a menos',
    'F.C. Ashdod received a technical loss of 3–0 to Bnei Yehuda for fielding an ineligible player. The original game '
    'finished in a 1–1 draw': 'derrota técnica de 0-3 para o Bnei Yehuda por escalar um jogador irregular (o jogo terminou 1-1)',
    'Four points deducted for violating budget rules': '4 pontos a menos por violar as regras de orçamento',
    'Hapoel Acre were deducted 2 points; 2 were deducted points due to violations of contract rules (reduced from the '
    'original 3 point deduction) and another 2 points due fielding 6 foreigners in a match against Maccabi Petah Tikva on '
    'fixture 10(was returned on the 20th of December)':
        '2 pontos a menos por violar regras de contratos (eram 3); outros 2, por escalar 6 estrangeiros contra o Maccabi '
        'Petah Tikva na 10ª rodada, foram devolvidos em 20 de dezembro',
    'Hapoel Petah Tikva were deducted nine points for entering administration':
        '9 pontos a menos por entrar em administração judicial',
    'Hapoel Ramat Gan were docked four points due to double contracts with players and staff in the previous year':
        '4 pontos a menos por contratos duplos com jogadores e comissão técnica no ano anterior',
    'Hapoel Tel Aviv deducted one point': '1 ponto a menos',
    'Hapoel Tel Aviv had 2 points deducted following riot in Maccabi Tel Aviv match':
        '2 pontos a menos por tumulto no jogo com o Maccabi Tel Aviv',
    'Hapoel Tel Aviv were deducted nine points for entering administration':
        '9 pontos a menos por entrar em administração judicial',
    'Hapoel Tel Aviv were deducted three points due to crowd riots in the match against Maccabi Tel Aviv':
        '3 pontos a menos por tumulto da torcida no jogo com o Maccabi Tel Aviv',
    'Maccabi Haifa had 1 point deducted following riot in Maccabi Tel Aviv match':
        '1 ponto a menos por tumulto no jogo com o Maccabi Tel Aviv',
    'Maccabi Petah Tikva were deducted three points after the team staff headbutted and kicked Hapoel Haifa player Ali '
    'El-Khatib after the match': '3 pontos a menos porque a comissão técnica agrediu o jogador Ali El-Khatib, do Hapoel Haifa, depois do jogo',
    'Maccabi Tel Aviv and Beitar Jerusalem each deducted one point': '1 ponto a menos (como o Beitar Jerusalem)',
    'Maccabi Tel Aviv and Hapoel Tel Aviv each deducted one point': '1 ponto a menos (os dois de Tel Aviv)',
    'Maccabi Tel Aviv had 1 point deducted. but after appeal the 1 point was returned':
        'perdeu 1 ponto, devolvido depois do recurso',
    'Maccabi Tel Aviv had four points deducted as Kfir Edri tested positive for Ephedrine':
        '4 pontos a menos pelo doping de Kfir Edri (efedrina)',
    'One point deducted for violating budget rules': '1 ponto a menos por violar as regras de orçamento',
    'The result of the match between Hapoel Petah Tikva and Beitar Tel Aviv (2–3) was annulled and no points were awarded':
        'o jogo Hapoel Petah Tikva 2-3 Beitar Tel Aviv foi anulado, sem pontos para ninguém',
    'Tie-Breaker: Hapoel Petah Tikva won Beitar Jerusalem 1–0 at home, drew 0–0 away':
        'desempate: confronto direto com o Beitar Jerusalem (1-0 em casa e 0-0 fora)',
    'Two points deducted for violating budget rules': '2 pontos a menos por violar as regras de orçamento',
    # Eslovênia (svn-1)
    'Olimpija have been deducted two points for missing a game in the Slovenian Second League':
        '2 pontos a menos por faltar a um jogo na 2ª divisão eslovena',
    'Head-to-head goal difference: Maribor +1, Olimpija −1': 'à frente pelo saldo no confronto direto: Maribor +1, Olimpija -1',
    'Ranked on head-to-head points: Mura 9, Domžale 3': 'à frente pelos pontos no confronto direto: Mura 9, Domžale 3',
    'Ranked on head-to-head points: Mura 9, Radomlje 3': 'à frente pelos pontos no confronto direto: Mura 9, Radomlje 3',
    # Eslováquia (svk-1)
    'Nitra was docked three points by the Slovak Football Association (Incident in match between FC Nitra – Spartak Trnava)':
        '3 pontos a menos (federação eslovaca), por um incidente no jogo Nitra x Spartak Trnava',
    'Dunajská Streda were deducted six points at the end of the season due to match-fixing':
        '6 pontos a menos no fim da temporada por manipulação de resultados',
    'Ranked on head-to-head points: Podbrezová 11, Ružomberok 9, Trenčín 8, Dukla Banská Bystrica 3':
        'ordem pelos pontos no confronto direto: Podbrezová 11, Ružomberok 9, Trenčín 8, Dukla Banská Bystrica 3',
    'Ranked on head-to-head points: Ružomberok (4); Trenčín (1)':
        'à frente pelos pontos no confronto direto: Ružomberok 4, Trenčín 1',
    'Ranked by head-to-head points: Trenčín 6, Košice 0': 'à frente pelos pontos no confronto direto: Trenčín 6, Košice 0',
    # Bulgária (bul-1)
    '2 points deducted due to the performance of their second team in its level three group':
        '2 pontos a menos pela campanha do time B no grupo da 3ª divisão',
    'Botev Plovdiv were expelled from the league during the winter break because they were unable to meet the criteria '
    'required to continue the season, and deducted six points for administrative irregularities. All of their remaining '
    'matches have been scratched and will be counted as a 3–0 win for their opponents':
        'excluído na pausa de inverno por não cumprir os critérios para seguir na temporada, com 6 pontos a menos por '
        'irregularidades administrativas; os jogos que faltavam valeram 3-0 para os adversários',
    'Chernomorets Burgas Sofia were docked three points for failing to register enough youth players':
        '3 pontos a menos por não inscrever jogadores jovens suficientes',
    'Following the end of the season, after allegations of match fixing and allocation of funds for briberies, Dunav and '
    'Chernomorets were relegated from the group, while the matches Slavia - Spartak Varna and Spartak Pleven - Tundzha '
    'were annulled':
        'depois da temporada, por manipulação de resultados e suborno, o Dunav e o Chernomorets foram rebaixados, e os jogos '
        'Slavia x Spartak Varna e Spartak Pleven x Tundzha foram anulados',
    'Head-to-head goals: Dobrudzha 4; Septemvri 2': 'à frente pelos gols no confronto direto: Dobrudzha 4, Septemvri 2',
    'Head-to-head points (GD): Beroe 3 (+3), Cherno More 3 (-3)':
        'à frente pelo confronto direto: Beroe 3 pontos (saldo +3), Cherno More 3 (-3)',
    'Head-to-head points (GD): Botev Vratsa 4, Etar 1': 'à frente pelos pontos no confronto direto: Botev Vratsa 4, Etar 1',
    'Head-to-head points (GD): Lokomotiv Plovdiv 4, CSKA Sofia 1':
        'à frente pelos pontos no confronto direto: Lokomotiv Plovdiv 4, CSKA Sofia 1',
    'Head-to-head points in the regular season: Etar 2, Tsarsko Selo 2; GD 3:3; Etar with more away goals':
        'confronto direto na fase regular empatado (2 pontos cada, 3-3 nos gols): o Etar à frente pelos gols fora',
    'Head-to-head points in the regular season: Levski 4, Lokomotiv Plovdiv 1':
        'à frente pelos pontos no confronto direto da fase regular: Levski 4, Lokomotiv Plovdiv 1',
    'Levski (Kyustendil) and CSKA (Sofia) awarded no points following April 11 match abandoned at half-time':
        'sem pontos para o Levski Kyustendil e o CSKA no jogo de 11 de abril, abandonado no intervalo',
    'Levski and CSKA are excluded from European competitions by Bulgarian Football Union for one season because a '
    'scandals during 1985 Bulgarian Cup final':
        'o Levski e o CSKA foram tirados das copas europeias por uma temporada pela federação, pelos incidentes na final da '
        'Copa da Bulgária de 1985',
    'Litex (Lovech) have changed name to Lovech': 'o Litex (Lovech) passou a se chamar Lovech',
    'Litex and Levski three points deducted for winning fixed matches against Metalurg':
        '3 pontos a menos para o Litex e o Levski por vitórias combinadas contra o Metalurg',
    'Lokomotiv Plovdiv were docked three points for failure to show in the round 17 match':
        '3 pontos a menos por não comparecer ao jogo da 17ª rodada',
    'Lokomotiv Sofia ahead of Litex Lovech on head-to-head away goals scored; Lokomotiv Sofia–Litex Lovech 2–0, Litex '
    'Lovech–Lokomotiv Sofia 4–2':
        'o Lokomotiv Sofia à frente do Litex pelos gols fora no confronto direto (2-0 e 2-4)',
    'Lokomotiv Sofia ahead of Rodopa Smolyan on head-to-head away goals scored; Lokomotiv Sofia–Rodopa Smolyan 1–0, Rodopa '
    'Smolyan–Lokomotiv Sofia 2–1':
        'o Lokomotiv Sofia à frente do Rodopa pelos gols fora no confronto direto (1-0 e 1-2)',
    'Lokomotiv Sofia were docked three points for failure to pay salaries to a former player':
        '3 pontos a menos por não pagar salários a um ex-jogador',
    'Rodopa Smolyan ahead of Pirin Blagoevgrad on head-to-head away goals scored; Rodopa Smolyan–Pirin Blagoevgrad 2–0, '
    'Pirin Blagoevgrad–Rodopa Smolyan 4–2':
        'o Rodopa à frente do Pirin pelos gols fora no confronto direto (2-0 e 2-4)',
    # Suécia (swe-1)
    'Malmö FF were excluded from Allsvenskan after thirteen rounds for breaking the amateur rules by paying their players. '
    'Their thirteen match results are not included in the table of the other teams':
        'excluído da Allsvenskan depois de 13 rodadas por pagar os jogadores (contra as regras do amadorismo); os 13 jogos '
        'dele não contam na tabela dos outros clubes',
    'Hammarby were docked three points for a tumult in their home game against Djurgården on August 28, 2006':
        '3 pontos a menos pelo tumulto no jogo em casa contra o Djurgården, em 28/08/2006',
    # Áustria (aut-1)
    'According to the competition rules of the Austrian FA, Rapid will always be ranked below any club with equal points '
    'due to the forced suspension of a match by the club':
        'pelo regulamento, o Rapid fica abaixo de qualquer clube com os mesmos pontos, por ter causado a suspensão de um jogo',
    'Admira were deducted eight points because of violations of licensing regulations and requirements. After an appeal, '
    'it was changed to five points':
        '5 pontos a menos por violar as regras de licenciamento (eram 8; reduzidos no recurso)',
    'LASK were deducted 12 points due to violation of pandemic restrictions':
        '12 pontos a menos por violar as restrições da pandemia',
    'LASK were deducted 12 regular season points for violating regulations with concern to the coronavirus. Because point '
    'totals are halved before the championship round, this resulted in a deduction of 6 championship round points. The '
    'punishment was later reduced to 4 points':
        'punido por violar as regras da pandemia: 12 pontos a menos na fase regular, 6 no grupo do título (com os pontos '
        'divididos por dois); depois reduzidos a 4',
    'Mattersburg filed for insolvency and withdrew from the Bundesliga on 5 August 2020, sparing WSG Tirol from relegation':
        'o Mattersburg pediu falência e saiu da liga em 05/08/2020; o WSG Tirol escapou do rebaixamento',
    'One fixture was unplayed (FK Austria Wien vs SC Libertas Wien); this game was recorded as a 0-0 LOSS against both '
    'sides, which explains why there appear to be two more losses than victories':
        'Austria Viena x Libertas não foi disputado e contou como derrota por 0-0 para os dois (por isso há duas derrotas '
        'a mais que vitórias)',
    # Suíça (sui-1)
    'Sion were deducted 36 points for fielding ineligible players':
        '36 pontos a menos por escalar jogadores irregulares',
    'Servette were docked three points for financial irregularities':
        '3 pontos a menos por irregularidades financeiras',
    # Chipre (cyp-1)
    'AEL: 4pts; Nea Salamina: 1pts':
        'confronto direto: AEL 4 pontos, Nea Salamina 1',
    'AEZ Zakakiou were deducted six points for suspicious betting activity':
        '6 pontos a menos por suspeita de manipulação de apostas',
    'APEP 4 points deducted':
        '4 pontos a menos',
    'APEP were docked six points because their players walked off the pitch before the end of a match against Ethnikos to protest the officiating':
        '6 pontos a menos porque os jogadores deixaram o campo antes do fim do jogo contra o Ethnikos, em protesto contra a arbitragem',
    'APOEL: 7 pts; AEL: 4 pts':
        'confronto direto: APOEL 7 pontos, AEL 4',
    'APOP were docked 6 points due to unpaid debts':
        '6 pontos a menos por dívidas',
    'Alki had 3 points deducted for failing to pay old debts to a former manager':
        '3 pontos a menos por não pagar dívidas antigas com um ex-treinador',
    'Anorthosis were deducted six points for use of unregistered player on a game against Apollon on 2 February 2019':
        '6 pontos a menos por escalar um jogador não inscrito contra o Apollon em 02/02/2019',
    'Cup winner':
        'campeão da copa',
    'Doxa ahead of Aris on head-to-head away goals scored: Doxa–Aris 2–1, Aris–Doxa 1–1, Doxa–Aris 1–1, Aris–Doxa 4–3':
        'Doxa à frente do Aris pelos gols fora de casa no confronto direto: Doxa 2-1 Aris, Aris 1-1 Doxa, Doxa 1-1 Aris, Aris 4-3 Doxa',
    'Enosis: 6pts; Apollon: 0pts':
        'confronto direto: Enosis 6 pontos, Apollon 0',
    'Ermis Aradippou were deducted six points for suspicious betting activity':
        '6 pontos a menos por suspeita de manipulação de apostas',
    'Head to head record: Doxa 2–1 Ermis, Ermis 1–2 Doxa, Doxa 2–3 Ermis, Ermis 2–1 Doxa':
        'confronto direto: Doxa 2-1 Ermis, Ermis 1-2 Doxa, Doxa 2-3 Ermis, Ermis 2-1 Doxa',
    'Head to head record: Doxa: 6 points (: +2), Karmiotissa: 6 points (: –2)':
        'confronto direto: Doxa 6 pontos (saldo +2), Karmiotissa 6 pontos (saldo -2)',
    'Head to head record: Omonia 3–1 Nea Salamis, Nea Salamis 1–0 Omonia':
        'confronto direto: Omonia 3-1 Nea Salamina, Nea Salamina 1-0 Omonia',
    'Head to head record: Paralimni 2–0 Alki, Alki 1–2 Paralimni':
        'confronto direto: Paralimni 2-0 Alki, Alki 1-2 Paralimni',
    'Head-to-head goal difference: APOEL +1, Doxa -1':
        'saldo no confronto direto: APOEL +1, Doxa -1',
    'Head-to-head: Alki 7 points; Aris 4 points; AEL 3 points':
        'confronto direto: Alki 7 pontos, Aris 4, AEL 3',
    'On 11 June 2012, AEP Paphos were deducted three points by CFA because they failed to meet the financial criteria. On 13 August 2012, AEP Paphos were deducted another three points by CFA because they failed again to meet the financial criteria. On 12 November 2012, AEP Paphos were deducted another three points by CFA because they failed to meet the financial criteria for the third time. On 13 May 2012, AEP Paphos were deducted another three points because of FIFA decision':
        '12 pontos a menos: 3 em 11/06/2012, 3 em 13/08/2012 e 3 em 12/11/2012 por não cumprir os critérios financeiros, e mais 3 por decisão da FIFA',
    'On 22 May 2012, Olympiakos Nicosia were deducted three points by CFA because they failed to meet the financial criteria':
        '3 pontos a menos em 22/05/2012 por não cumprir os critérios financeiros',
    'Pafos FC were deducted six points for use of unregistered player on a game against AEK Larnaca on 2 January 2019':
        '6 pontos a menos por escalar um jogador não inscrito contra o AEK Larnaca em 02/01/2019',
    'The round 22 match between Anorthosis and Apollon was declared void, as both teams were deemed guilty of the abandonment of the game; it was not rescheduled, and neither team got any points or goals attributed; it was counted in the matches played column but not in the matches lost column':
        'o jogo da 22ª rodada entre Anorthosis e Apollon foi anulado (os dois foram culpados pelo abandono); não foi remarcado e não deu pontos nem gols a ninguém; conta na coluna de jogos, mas não na de derrotas',
    # Dinamarca (den-1)
    'AB Copenhagen lost 9 points, by use of Ali Akida with fake passport':
        '9 pontos a menos por escalar Ali Akida com passaporte falso',
    'The April 26, 2007 match between Esbjerg and Silkeborg had the original scoreline of 1–2 altered by the Danish Football Association. Due to the use of ineligible player Jesper Lange, Esbjerg had one goal deducted and Silkeborg one added, changing the scoreline to 0–3':
        'o jogo de 26/04/2007 entre Esbjerg e Silkeborg (1-2 no campo) virou 0-3 por decisão da federação, porque o Esbjerg escalou um jogador irregular (Jesper Lange)',
    'Lyngby Boldklub were originally deducted 3 points on 22 September 2011 for failing to have had the contract of former player Lasse Rise approved by the Danish FA, however they appealed the verdict and were returned the 3 points on 19 October 2011':
        'perdeu 3 pontos em 22/09/2011 por não registrar o contrato de Lasse Rise na federação; o recurso devolveu os 3 pontos em 19/10/2011',
    # Noruega (nor-1)
    "VIF Fotball were deducted two points due to financial issues": "2 pontos a menos por problemas financeiros",
    "Odd Grenland were deducted 1 point for lack of financial control": "1 ponto a menos por falta de controle financeiro",
    "Lillestrøm started the season with a one point deduction due to poor financial reporting":
        "começou a temporada com 1 ponto a menos por falhas na prestação de contas",
    # Polônia (pol-1)
    'Two final day games (Wisła Kraków vs Legia Warsaw 0–6; ŁKS Łódź vs Olimpia Poznań 7–1) were cancelled':
        'dois jogos da última rodada (Wisła Kraków 0-6 Legia Varsóvia e ŁKS Łódź 7-1 Olimpia Poznań) foram anulados',
    'Legia Warsaw, ŁKS Łódź and Wisła Kraków had a 3 pts penalty at the start of the league':
        'Legia Varsóvia, ŁKS Łódź e Wisła Cracóvia começaram a liga com 3 pontos a menos (punição)',
    'Amica Wronki and Lech Poznań merged after the end of the season leaving Lech in the top division while Amica joined the third division as a feeder club for Lech':
        'Amica Wronki e Lech Poznań se fundiram depois da temporada: o Lech ficou na 1ª divisão e o Amica foi para a 3ª, como clube satélite do Lech',
    'Arka Gdynia was relegated to 2nd division due to a corruption scandal':
        'rebaixado para a 2ª divisão por um escândalo de corrupção',
    'Automatically relegated at end of season due to involvement in corruption scandal':
        'rebaixado no fim da temporada por envolvimento num escândalo de corrupção',
    'Automatically relegated at end of season to third league due to involvement in corruption scandal and also taking one of two last standings':
        'rebaixado no fim da temporada para a 3ª divisão, por envolvimento num escândalo de corrupção e por terminar entre os dois últimos',
    'Cracovia was deducted 5 points for match-fixing during the 2003–04 II liga season (second tier at the time)':
        '5 pontos a menos por manipulação de resultados na II liga de 2003/04 (a 2ª divisão da época)',
    'Górnik Zabrze were punished after the 26th round with a deduction of three points because of stadium destruction by the fans. The appeal against the penalty has been accepted on 22 March 2018':
        'punido depois da 26ª rodada com 3 pontos a menos pela destruição do estádio pela torcida; o recurso foi aceito em 22/03/2018',
    'Górnik Zabrze were punished with a deduction of one point during regular season for failing with licensing requirements':
        '1 ponto a menos na fase regular por não cumprir as exigências de licenciamento',
    'Górnik Zabrze were punished with a deduction of one point for failing with licensing requirements':
        '1 ponto a menos por não cumprir as exigências de licenciamento',
    'Górnik Łęczna was dissolved after the season and started playing in the new fourth league':
        'dissolvido depois da temporada; recomeçou na nova 4ª divisão',
    'Head-to-head in regular season record: Pogoń Szczecin 3–0 Lech Poznań, Lech Poznań 3–2 Pogoń Szczecin':
        'confronto direto na fase regular: Pogoń Szczecin 3-0 Lech Poznań e Lech Poznań 3-2 Pogoń Szczecin',
    'Head-to-head matches: Wisła Kraków 0–3 Wisła Płock, Wisła Płock 1–3 Wisła Kraków':
        'confronto direto: Wisła Kraków 0-3 Wisła Płock e Wisła Płock 1-3 Wisła Kraków',
    'Head-to-head record; Korona Kielce 10 pts, Piast Gliwice 6 pts, Podbeskidzie Bielsko-Biała 1 pt':
        'confronto direto: Korona Kielce 10 pontos, Piast Gliwice 6, Podbeskidzie Bielsko-Biała 1',
    'Lechia Gdańsk were deducted 5 points due to financial arrears':
        '5 pontos a menos por dívidas',
    'Lechia Gdańsk were punished with a deduction of one point during regular season for failing with licensing requirements. On 8 April 2016 the punishment was suspended by Polish Court of Arbitration for Sport.On 11 April 2016 an appeal against the original decision was withdrawn by the club':
        '1 ponto a menos na fase regular por não cumprir as exigências de licenciamento; a punição foi suspensa pelo tribunal arbitral do esporte em 08/04/2016 e o clube retirou o recurso em 11/04/2016',
    'Lechia Gdańsk were punished with a deduction of one point for failing with licensing requirements. On 8 April 2016 the punishment was suspended by Polish Court of Arbitration for Sport. On April 11 an appeal against the original decision was withdrawn by the club':
        '1 ponto a menos por não cumprir as exigências de licenciamento; a punição foi suspensa pelo tribunal arbitral do esporte em 08/04/2016 e o clube retirou o recurso em 11/04/2016',
    'Lechia Gdańsk were punished with a deduction of one point for failing with licensing requirements':
        '1 ponto a menos por não cumprir as exigências de licenciamento',
    'Pogoń Szczecin was relegated to 4th division':
        'rebaixado para a 4ª divisão',
    'Points in regular season: Cracovia 48 points, Jagiellonia Białystok 47 points':
        'pontos na fase regular: Cracovia 48, Jagiellonia Białystok 47',
    'Points in regular season: Górnik Zabrze - 41 pts, Raków Częstochowa - 41 pts, Zagłębie Lubin - 38 pts. Head-to-head away goals in regular season: Górnik Zabrze 1, Raków Częstochowa 0':
        'pontos na fase regular: Górnik Zabrze 41, Raków Częstochowa 41, Zagłębie Lubin 38; gols fora de casa no confronto direto: Górnik Zabrze 1, Raków Częstochowa 0',
    'Points in regular season: Śląsk Wrocław - 49 pts, Pogoń Szczecin - 45 pts':
        'pontos na fase regular: Śląsk Wrocław 49, Pogoń Szczecin 45',
    'Ranked based on head-to-head points: Motor Lublin 4 pts, GKS Katowice - 1 pt':
        'ordem pelos pontos no confronto direto: Motor Lublin 4, GKS Katowice 1',
    'Ranked based on head-to-head points: Piast Gliwice 4 pts, Korona Kielce - 1 pt':
        'ordem pelos pontos no confronto direto: Piast Gliwice 4, Korona Kielce 1',
    'Regular season record: Arka 31 pts, Cracovia 31 pts. Head-to-head record: Arka 1–0 Cracovia, Cracovia 1–1 Arka':
        'fase regular: Arka 31 pontos, Cracovia 31; confronto direto: Arka 1-0 Cracovia e Cracovia 1-1 Arka',
    'Regular season record: Jagiellonia 59 pts, Lech 55 pts, Lechia 53 pts':
        'fase regular: Jagiellonia 59 pontos, Lech 55, Lechia 53',
    'Regular season record: Pogoń 42 pts, Nieciecza 42 pts. Head-to-head record: Pogoń 5–0 Nieciecza, Nieciecza 2–0 Pogoń':
        'fase regular: Pogoń 42 pontos, Nieciecza 42; confronto direto: Pogoń 5-0 Nieciecza e Nieciecza 2-0 Pogoń',
    'Ruch Chorzów were punished with a deduction of four points due to financial problems':
        '4 pontos a menos por problemas financeiros',
    'Ruch Chorzów were punished with a deduction of one point during regular season for failing with licensing requirements':
        '1 ponto a menos na fase regular por não cumprir as exigências de licenciamento',
    'Ruch Chorzów were punished with a deduction of one point for failing with licensing requirements':
        '1 ponto a menos por não cumprir as exigências de licenciamento',
    'Tied on head-to-head points and goal difference. Overall goal difference: Korona Kielce 0, Motor Lublin –7':
        'empate nos pontos e no saldo do confronto direto; saldo geral: Korona Kielce 0, Motor Lublin -7',
    'Tied on head-to-head record, Pogoń Szczecin ahead on goal difference; Lechia Gdańsk – Pogoń Szczecin 0–1, Pogoń Szczecin – Lechia Gdańsk 0–1':
        'empate no confronto direto (Lechia Gdańsk 0-1 Pogoń Szczecin e Pogoń Szczecin 0-1 Lechia Gdańsk); Pogoń Szczecin à frente pelo saldo de gols',
    'Wisła Kraków were punished with a deduction of one point during regular season for failing with licensing requirements':
        '1 ponto a menos na fase regular por não cumprir as exigências de licenciamento',
    'Wisła Kraków were punished with a deduction of one point for failing with licensing requirements':
        '1 ponto a menos por não cumprir as exigências de licenciamento',
    'Zagłębie Lubin was docked 3 points due to bribery scandal in 2005–06 season':
        '3 pontos a menos por um escândalo de suborno na temporada 2005/06',
    "Jagiellonia Białystok were docked ten points at the start of the 2009–10 season as a consequence of the club's involvement in a corruption scandal":
        'começou a temporada 2009/10 com 10 pontos a menos, pelo envolvimento num escândalo de corrupção',
    'ŚLĄ 0-0 PIA; PIA 1-1 ŚLĄ':
        'confronto direto: Śląsk Wrocław 0-0 Piast Gliwice e Piast Gliwice 1-1 Śląsk Wrocław',
    'ŚLĄ 0–1 LEG; LEG 1–2 ŚLĄ':
        'confronto direto: Śląsk Wrocław 0-1 Legia Varsóvia e Legia Varsóvia 1-2 Śląsk Wrocław',
    # Inglês
    "Sunderland were deducted two points for fielding an unregistered player": "2 pontos a menos por escalar jogador não inscrito",
    "Blackburn Rovers were initially relegated but were later reprieved due to the First Division expanding to 18 teams for "
    "the following season": "rebaixado em campo, mas ficou na 1ª divisão, ampliada para 18 clubes na temporada seguinte",
    "Middlesbrough were docked three points for failing to fulfill their original fixture at Blackburn Rovers on 21 December "
    "1996": "3 pontos a menos por não comparecer ao jogo contra o Blackburn Rovers marcado para 21/12/1996",
    "Portsmouth were docked nine points for entering administration": "9 pontos a menos por entrar em recuperação judicial",
    "Everton were deducted eight points for breaching profitability and sustainability rules. They were originally deducted "
    "ten points but this was reduced to six after an appeal. The club were then deducted an additional two points for further "
    "PSR breaches": "8 pontos a menos por violar as regras financeiras (PSR): 10, reduzidos a 6 no recurso, e mais 2",
    "Nottingham Forest were deducted four points for breaching profitability and sustainability rules. The club appealed the "
    "decision but were unsuccessful": "4 pontos a menos por violar as regras financeiras (PSR); o recurso foi negado",
    # Espanhol
    "Head-to-head points and goal difference: Deportivo 4 (+4), Celta 4 (0), Valladolid 4 (–4)":
        "pontos e saldo no confronto direto: Deportivo 4 (+4), Celta 4 (0), Valladolid 4 (-4)",
    "Málaga did not show up for the match of the 27th round, against Almería, which was played in Algeciras after Málaga's La "
    "Rosaleda Stadium had been closed. The Royal Spanish Football Federation awarded a win to Almería, while Málaga were also "
    "penalized with a three-point deduction": "não compareceu ao jogo da 27ª rodada contra o Almería (em Algeciras, com o "
                                              "estádio La Rosaleda interditado): vitória dada ao Almería e 3 pontos a menos",
    "Racing Santander were docked one point deduction due to using foreign players exceeds the quota during a match against "
    "Osasuna on 14 December 2003": "1 ponto a menos por escalar estrangeiros acima da cota contra o Osasuna (14/12/2003)",
    "Almería was docked 3 points due to an unpayment of a transfer": "3 pontos a menos por não pagar uma transferência",
    "Elche administratively relegated by the LFP": "rebaixado administrativamente pela LFP",
    "Tied on head-to-head points. Almería finished ahead of Granada on overall goal difference":
        "empatados no confronto direto; Almería à frente de Granada pelo saldo de gols geral",
    "Tied on head-to-head points and goal difference. Real Sociedad placed ahead of Espanyol on overall goal difference":
        "empatados em pontos e saldo no confronto direto; Real Sociedad à frente de Espanyol pelo saldo de gols geral",
    "Real Sociedad finished ahead of Real Betis and Alavés on head-to-head points: Real Sociedad 6, Real Betis 5, Alavés 5. "
    "Real Betis finished ahead of Alavés on goal difference: Real Betis –8, Alavés –11":
        "Real Sociedad à frente de Real Betis e Alavés pelo confronto direto: Real Sociedad 6, Real Betis 5, Alavés 5; Real "
        "Betis à frente de Alavés pelo saldo de gols (-8 e -11)",
    # notas de tabelas que entram em outras temporadas e divisões
    'Bootle was liquidated at the end of the season': 'o clube foi liquidado no fim da temporada',
    'Middlesbrough Ironopolis was liquidated at the end of the season': 'o clube foi liquidado no fim da temporada',
    'The official Football League records originally showed Birmingham in 5th place and Arsenal in 6th place. In 1975 it was discovered that an error in the calculation of Goal Average had been made and the table was corrected': 'a liga registrou Birmingham em 5º e Arsenal em 6º; em 1975 achou-se um erro no cálculo da média de gols e a tabela foi corrigida',
    'Leeds City were expelled from the league after 8 games; Port Vale took their place and inherited their record': 'Leeds City expulso depois de 8 jogos; o Port Vale ficou com a vaga e a campanha',
    'Stockport County had two points deducted for fielding Joe Smith without FA permission on 26 March 1927': '2 pontos a menos por escalar Joe Smith sem autorização (26/03/1927)',
    'After this season, South Shields moved to Gateshead and became Gateshead A.F.C': 'depois desta temporada mudou-se para Gateshead e virou Gateshead AFC',
    'Peterborough United were deducted 19 points for making irregular payments to players': '19 pontos a menos por pagamentos irregulares a jogadores',
    'Due to financial irregularities, Port Vale were initially expelled from the league, but this punishment was later reduced to applying for re-election': 'expulso por irregularidades financeiras; a punição virou pedido de reeleição',
    'Newport County had one point deducted for fielding an ineligible player': '1 ponto a menos por escalar jogador irregular',
    'Scunthorpe United v. Exeter was never played; Exeter failed to turn up and Scunthorpe were awarded the points': 'Scunthorpe x Exeter não foi jogado (o Exeter não compareceu); pontos para o Scunthorpe',
    'Bradford City v. Lincoln City was abandoned after 40 mins; the result (0–0) stood': 'Bradford City x Lincoln City interrompido aos 40 minutos; valeu o 0-0',
    'Swindon Town were disqualified from promotion after being found guilty of making illegal payments, and the play-off runners-up Sunderland were promoted in their place': 'Swindon perdeu o acesso por pagamentos ilegais; subiu o Sunderland',
    "Aldershot resigned from the Football League on 25 March 1992 and subsequently folded; the club's playing record of Pld36 W3 D8 L25 GF21 GA63 Pts17 was expunged": 'Aldershot deixou a liga em 25/03/1992 e fechou; a campanha foi anulada',
    'Mestalla was ineligible for promotion, as they were the reserve team of Valencia': 'Mestalla não podia subir (time reserva do Valencia)',
    'España Industrial was ineligible for promotion, as they were the reserve team of Barcelona': 'España Industrial não podia subir (time reserva do Barcelona)',
    'For playing in La Liga, España Industrial resigned to continue being the reserve team of Barcelona and was renamed as Condal': 'o España Industrial desistiu da 1ª divisão para seguir como reserva do Barcelona, com o nome de Condal',
    'RCD Español was renamed RCD Espanyol in February 1995': 'o RCD Español passou a se chamar RCD Espanyol em fevereiro de 1995',
    'AC Sampierdarenese was called AC Liguria before the war': 'a Sampierdarenese se chamava AC Liguria antes da guerra',
    'Brescia lost Relegation tie-breaker 1–3 vs.Udinese on 12 June 1993 then relegated to 1993-94 Serie B': 'perdeu o desempate de rebaixamento para a Udinese (1-3, 12/06/1993) e caiu',
    'winner of relegation tie-breaker 1-1*(5:4) vs Genoa. (10 June 1995)': 'venceu o desempate de rebaixamento contra o Genoa (1-1, 5-4 nos pênaltis, 10/06/1995)',
    'Loser of relegation tie-breaker 1-1*(4:5) vs Padova. (10 June 1995). Relegated to 1995-96 Serie B': 'perdeu o desempate de rebaixamento para o Padova (1-1, 4-5 nos pênaltis, 10/06/1995) e caiu',
    'ROM 1-1 PAR; PAR 1-1 ROM Roma is ahead due to Goal difference': 'confronto direto: ROM 1-1 PAR; PAR 1-1 ROM; Roma à frente pelo saldo de gols',
    'Hellas Verona winner of 2000–01 Relegation tie-breaker against Reggina': 'venceu o desempate de rebaixamento contra a Reggina',
    "Messina were reprieved from relegation following Juventus's punishment": 'rebaixado em campo, ficou na Serie A com a punição da Juventus (Calciopoli)',
    'Atalanta were deducted 6 points due to involvement in the 2011–12 Italian football scandal': '6 pontos a menos pelo escândalo de apostas de 2011/12',
    'Internazionale finished ahead of Lazio on head-to-head: Internazionale 0–0 Lazio, Lazio 2–3 Internazionale': 'Internazionale à frente de Lazio pelo confronto direto: Internazionale 0-0 Lazio, Lazio 2-3 Internazionale',
    'Eintracht Frankfurt were docked two points because of licensing irregularities': '2 pontos a menos por irregularidades na licença',
    'Championship not considered official due to an unequal number of matches played between teams': 'campeonato não oficial: os clubes jogaram números diferentes de jogos',
    '2PT': None,
    '2 points deducted for failing to play a match against Spekholzerheide': '2 pontos a menos por não jogar contra o Spekholzerheide',
    'Owing to the war, Feijenoord were forced to play their home games on neutral grounds': 'por causa da guerra, o Feijenoord jogou em casa em campo neutro',
    'Changed name back to Juliana': 'voltou a se chamar Juliana',
    'Hermes DVS and Sparta Rotterdam were level on points after 26 games and played a play-off game to decide the league winners and entrance to the championship play-offs': 'Hermes DVS e Sparta empataram em pontos e fizeram um jogo de desempate pela vaga na fase final',
    '1 point deducted?': '1 ponto a menos (a fonte marca dúvida)',
    'Winners KNVB Cup': None,
    'relegated after losing promotion/relegation play-offs': 'rebaixado ao perder o play-off de acesso e rebaixamento',
    'Dumbarton and Rangers finished equal on points, and a play-off to determine the winner ended in a 2−2 draw so both teams were declared joint champions': 'Dumbarton e Rangers empataram em pontos e no jogo de desempate (2-2): campeões juntos',
    'Cowlairs failed re-election to compete in the league for the next season': 'Cowlairs não foi reeleito para a temporada seguinte',
    'Renton were expelled from the league in September 1890 for professionalism and their record was expunged': 'Renton expulso em setembro de 1890 por profissionalismo; a campanha foi anulada',
    # Francês
    "During World War II, Excelsior and Roubaix merged into CO Roubaix-Tourcoing, which took Excelsior's place in Division 1 "
    "after the war ended": "na guerra, Excelsior e Roubaix se fundiram no CO Roubaix-Tourcoing, que ficou com a vaga do "
                           "Excelsior na 1ª divisão depois da guerra",
    "During World War II, Lillois and Fives merged to form Lille OSC, which took both the clubs' place in Division 1 after the "
    "war ended": "na guerra, Olympique Lillois e Fives se fundiram no Lille OSC, que ficou com a vaga dos dois na 1ª divisão "
                 "depois da guerra",
    "Marseille and Valenciennes were deducted one point for their involvement in the French football bribery scandal":
        "Marseille e Valenciennes: 1 ponto a menos pelo escândalo de suborno (caso VA-OM)",
    "Metz were deducted one point by the Discipline Commission and ordered to play one match behind closed doors as a result "
    "of the racist insults inflicted by one of their fans on Valenciennes player Abdeslam Ouaddou. However, the decision of the "
    "point deduction was reversed on 27 March 2008": "1 ponto a menos (insultos racistas de torcedor), anulado em 27/03/2008",
    "On 9 August 2012, Ajaccio was docked two points, one suspended, by the Disciplinary Committee of the Ligue de Football "
    "Professionnel for the 2012–13 season because of incidents during a 2011–12 league match against Lyon":
        "2 pontos a menos (1 com suspensão) por incidentes num jogo contra o Lyon em 2011/12",
    "Monaco were deducted 2 points due to poor fan behavior in a match last season. However this was overturned on 13 August "
    "2013": "2 pontos a menos por conduta da torcida, anulados em 13/08/2013",
    "It was announced on 29 January 2015 that Lens' promotion from Ligue 2 at the end of the 2013–14 season has been ruled "
    "invalid, and will thus be automatically relegated to Ligue 2 for the 2015–16 season, regardless of where the team place "
    "this season. It has been confirmed by the French Football Federation that the decision of the Administrative Court of "
    "Besançon will be appealed": "o acesso de 2013/14 foi invalidado (29/01/2015): rebaixado à Ligue 2 qualquer que fosse a "
                                 "posição",
    "Originally, the 18th-placed Ligue 1 team would play in promotion-relegation play-offs at the end of the season with a "
    "team from Ligue 2 to decide whether they would remain in Ligue 1 for the 2020–21 season, but the play-offs were cancelled "
    "and the 18th-placed team remained in Ligue 1": "o 18º jogaria o play-off de rebaixamento, cancelado (covid-19): ficou na Ligue 1",
    "Lyon were deducted one point for uncontrolled crowd trouble that caused the abandonment of their match against Marseille":
        "1 ponto a menos por incidentes da torcida que interromperam o jogo contra o Marseille",
    "Nice were deducted one point for uncontrolled crowd trouble that caused the abandonment of their match against Marseille":
        "1 ponto a menos por incidentes da torcida que interromperam o jogo contra o Marseille",
    "Montpellier was deducted one point for uncontrolled crowd trouble that caused the abandonment of its match against "
    "Clermont": "1 ponto a menos por incidentes da torcida que interromperam o jogo contra o Clermont",
    # Alemão
    "Meidericher SV changed their name to MSV Duisburg during the season": "o Meidericher SV passou a se chamar MSV Duisburg "
                                                                            "durante a temporada",
    "Following the DFB investigation into match fixing, Arminia Bielefeld was automatically relegated. Records were expunged":
        "rebaixado pela DFB por manipulação de resultados; os jogos ficaram com 0 pontos para o Arminia",
    "Dynamo Dresden were docked four points because of financial irregularities": "4 pontos a menos por irregularidades financeiras",
    "1. FC Kaiserslautern were docked three points for financial irregularities": "3 pontos a menos por irregularidades financeiras",
    # Italiano
    "Atalanta was ranked last by the Federation due to a match fixing scandal, but later got acquitted":
        "posto em último pela federação por manipulação de resultados; depois absolvido",
    "Genoa was penalized of 18 points for bribery, and 10 more in the following season. The points for the following seasons "
    "were reduced to 7 in appeal": "18 pontos a menos por suborno (e mais 10 na temporada seguinte, reduzidos a 7 no recurso)",
    "After the title tie-breaker with Bologna (2–0)": "perdeu o desempate pelo título para o Bologna (0-2)",
    "6 points deducted for bribery": "6 pontos a menos por suborno",
    "3 points deducted for alleged bribery": "3 pontos a menos por suposto suborno",
    "Demoted in the last place for bribery by the Federation": "posto em último pela federação por suborno",
    "Bologna, Avellino and Perugia started the season with a 5-point penalisation because of the Totonero 1980 scandal":
        "Bologna, Avellino e Perugia começaram com 5 pontos a menos (escândalo Totonero de 1980)",
    "Juventus became the first team in Italian football to be awarded two golden stars, to commemorate their 20th title win":
        None,
    "Udinese was penalised 9 points from the start of the season for the Totonero 1986":
        "começou com 9 pontos a menos (escândalo Totonero de 1986)",
    "Empoli was penalised of 5 points from the start of the season": "começou com 5 pontos a menos",
    "Fiorentina relegated for head-to-head points (Brescia 5; Udinese 4; Fiorentina 3)":
        "rebaixado pelo confronto direto: Brescia 5, Udinese 4, Fiorentina 3",
    "Relegated to 1997-98 Serie B for direct matches": "rebaixado pelo confronto direto",
    "Empoli were docked two points due to attempted bribery of referee during a match against Sampdoria on 25 October 1998":
        "2 pontos a menos por tentativa de suborno do árbitro contra a Sampdoria (25/10/1998)",
    "Fiorentina was denied entry to the 2002–03 Serie B season, having entered administration. It was later admitted to the "
    "Lega Professionisti Serie C after bankruptcy": "falido, ficou fora da Serie B 2002/03; refundado, foi para a Serie C",
    "Ancona was denied entry to the 2004–05 Serie B season, having entered administration. It was later admitted to the Lega "
    "Professionisti Serie C after bankruptcy": "falido, ficou fora da Serie B 2004/05; refundado, foi para a Serie C",
    "Juventus were stripped of the title during the 2005–06 Serie A season, because of the 2006 Italian football scandal":
        "título revogado em 2006 (Calciopoli)",
    "Juventus were originally the first-placed team, but the title was put sub judice due to the Calciopoli scandal. After "
    "court hearings, Juventus were placed at the bottom of the league table (points were not deducted), relegating them to "
    "Serie B, while the title was assigned to Internazionale, the team taking the first place in the end":
        "terminou em 1º, mas foi posto em último pelo Calciopoli e rebaixado; o título foi dado à Inter",
    "Milan, Fiorentina and Lazio were docked 30 points, all for involvement in the Calciopoli":
        "Milan, Fiorentina e Lazio: 30 pontos a menos (Calciopoli)",
    "Fiorentina were docked 15 points, Reggina 11 points, Milan 8 points and Lazio 3 points, all for involvement in the 2006 "
    "Italian football scandal": "pontos a menos pelo Calciopoli: Fiorentina 15, Reggina 11, Milan 8 e Lazio 3",
    "Siena were given a one-point deduction for a delay in payment of social security contributions":
        "1 ponto a menos por atraso nas contribuições previdenciárias",
    "Cagliari was docked 3 points for filing an unauthorized lawsuit, but the penalty was later reversed":
        "3 pontos a menos por ação judicial não autorizada; a punição foi anulada depois",
    "Bologna were deducted a total 3 points: 1 point because of unpaid taxes, plus 2 points because of unpaid wages":
        "3 pontos a menos: 1 por impostos e 2 por salários atrasados",
    "Atalanta was docked 2 points due to involvement in the 2011–12 Italian football scandal":
        "2 pontos a menos pelo escândalo de apostas de 2011/12",
    "Sampdoria and Torino were docked 1 point due to involvement in the 2011–12 Italian football scandal":
        "Sampdoria e Torino: 1 ponto a menos pelo escândalo de apostas de 2011/12",
    "Siena was docked 6 points due to involvement in the 2011–12 Italian football scandal":
        "6 pontos a menos pelo escândalo de apostas de 2011/12",
    "Parma was docked 7 points for failing to pay over players' wages. Later the club announced bankruptcy, and it was "
    "recreated without professional status": "7 pontos a menos por salários atrasados; depois faliu e foi refundado como amador",
    "Chievo were deducted 3 points after being found guilty of false accounting": "3 pontos a menos por fraude contábil",
    "Juventus were deducted 10 points as punishment for capital gain violations":
        "10 pontos a menos por fraude nas plusvalenze (ganhos de capital)",
    # Holandês
    "Winners of the 1989–90 KNVB Cup": None,
    "Winners of the KNVB Cup": None,
    "won and remained in the 1995–96 Eredivisie": "venceu o play-off e ficou na Eredivisie",
    "Ajax won the 2005–06 KNVB Cup": None,
    "NAC Breda were docked 1 point because they were late with payment obligations to Contractspelers Fonds KNVB (CFK)":
        "1 ponto a menos por atraso nos pagamentos ao fundo de jogadores da KNVB",
    "FC Twente were deducted three points twice since they did not meet the financial standards set by the KNVB":
        "6 pontos a menos (3 duas vezes) por não cumprir as normas financeiras da KNVB",
    "Twente was excluded from European football for 3 years on 15 December 2015": None,
    "Twente were excluded from European football for 3 years on 15 December 2015": None,
    # Português
    "CUF Barreiro was temporarily renamed Unidos Futebol Clube, commonly known as Unidos do Barreiro":
        "a CUF jogou esta temporada com o nome de Unidos Futebol Clube (Unidos do Barreiro)",
    "Vitória de Setúbal: 4 points": "pontos no confronto direto: Vitória de Setúbal 4",
    "Belenenses were docked 3 points for fielding an ineligible player": "3 pontos a menos por escalar jogador irregular",
    "Paços de Ferreira were originally relegated but stayed in the league because of Boavista being relegated over the "
    "bribery scandal": "rebaixado em campo, mas ficou na liga: o Boavista foi rebaixado pelo Apito Final",
    "Porto were docked 6 points due to attempted bribery of referees in the 2003–04 season. However, the Council of Justice of "
    "the Portuguese Federation returned them in 2017": "6 pontos a menos por tentativa de suborno de árbitros em 2003/04 "
                                                       "(Apito Final); devolvidos pela federação em 2017",
    "Estoril is ahead of Chaves and Vitória de Setúbal on head-to-head points: Estoril 6 pts, Chaves 5 pts, Vitória de Setúbal "
    "5 pts. Chaves is ahead of Vitória de Setúbal on head-to-head goal difference":
        "Estoril à frente de Chaves e Vitória de Setúbal pelo confronto direto: Estoril 6, Chaves 5, Vitória de Setúbal 5; "
        "Chaves à frente de Vitória de Setúbal pelo saldo no confronto direto",
    # Escocês
    "Celtic, 3rd LRV and Cowlairs were deducted four points each for fielding ineligible players":
        "Celtic, 3rd LRV e Cowlairs: 4 pontos a menos cada um por escalar jogadores irregulares",
    "Dundee and Partick Thistle finished level on points but Dundee won a play-off match to determine ranking positions":
        "empatado em pontos com o Partick Thistle; ficou à frente por vencer o jogo de desempate",
    "Gretna were deducted 10 points for entering administration": "10 pontos a menos por entrar em recuperação judicial",
    "Teams in the bottom half at the time of the split may not overtake a team in the top 6 at the time of the split":
        "depois da divisão em dois grupos, os 6 de baixo não podem passar os 6 de cima",
    "Heart of Midlothian were deducted 15 points for entering administration":
        "15 pontos a menos por entrar em recuperação judicial",
    "Teams in the bottom six at the time of the split (33 games) cannot pass teams in the top six":
        "depois da divisão em dois grupos (33 rodadas), os 6 de baixo não podem passar os 6 de cima",
    "Dundee United were deducted three points for fielding an ineligible player in their win over Inverness Caledonian Thistle "
    "on 6 May 2016": "3 pontos a menos por escalar jogador irregular na vitória sobre o Inverness CT (06/05/2016)",
    # Bélgica
    "2 points deducted?": "2 pontos a menos (a Wikipédia marca como incerto)",
    "The championship was decided in a playoff (see below)": "título decidido em jogos-desempate",
    "The match between Charleroi and Standard Liège on 4 December was stopped after 68 minutes after supporters from both "
    "teams had been throwing objects and fireworks onto the pitch, with Standard leading 3–1. On 15 December, the Royal "
    "Belgian Football Association decided to award zero points to both teams. Standard appealed this decision, however the "
    "Belgian arbitration court for sports finally ruled that the decision would stand, meaning the 3–1 score was kept but no "
    "points were awarded. Standard Liège was however relieved of the penalty to play one match behind closed doors":
        "Charleroi x Standard Liège (04/12) parado aos 68 minutos por objetos e fogos das torcidas, com o Standard vencendo "
        "por 3-1; a federação manteve o placar e não deu ponto a nenhum dos dois",
    "Waasland-Beveren would have been relegated due to finishing last, however following legal proceedings the Belgian Pro "
    "League eventually voted in favour of expanding the 2020–21 Belgian First Division A to 18 teams, meaning "
    "Waasland-Beveren was spared and both OH Leuven and Beerschot were promoted from the 2019–20 Belgian First Division B":
        "último colocado, não caiu: depois de ação na Justiça, a liga aumentou a 1ª divisão de 2020/21 para 18 clubes",
    "Tied on Points and Points without half points added due to rounding. Regular Season finishing position: Genk 1, Union "
    "SG 2": "empatados nos pontos e nos pontos sem o arredondamento da metade; desempate pela fase regular (Genk 1º, Union SG 2º)",
    "Tied on Points and Points without half points added due to rounding. Regular Season finishing position: Standard Liège "
    "6, Westerlo 7": "empatados nos pontos e nos pontos sem o arredondamento da metade; desempate pela fase regular (Standard "
                     "Liège 6º, Westerlo 7º)",
    # Turquia
    "Beykoz and İzmirspor tied for 12th place after finishing on equal points and equal goals scored to goals allowed average "
    "(there were no other tiebreakers at the time)": "Beykoz e İzmirspor dividiram o 12º lugar: mesmos pontos e mesma média de "
                                                     "gols (não havia outro critério na época)",
    "Fenerbahçe were ahead of Beşiktaş and Sivasspor on head-to-head points and Beşiktaş were ahead of Sivasspor on "
    "head-to-head goal difference: Fenerbahçe: 12 pts; Beşiktaş: 3 pts, 5–7 (–2); Sivasspor: 3 pts, 4–8 (–4)":
        "Fenerbahçe à frente de Beşiktaş e Sivasspor pelo confronto direto, e Beşiktaş à frente de Sivasspor pelo saldo no "
        "confronto direto: Fenerbahçe 12, Beşiktaş 3 (5-7), Sivasspor 3 (4-8)",
    "Konyaspor ahead of Kasımpaşa and Kardemir Karabükspor on head-to-head points: Konyaspor 8 pts, Kasımpaşa 3 pts, Kardemir "
    "Karabükspor 3 pts. Kasımpaşa ahead of Kardemir Karabükspor on head-to-head goal difference":
        "Konyaspor à frente de Kasımpaşa e Kardemir Karabükspor pelo confronto direto (Konyaspor 8, Kasımpaşa 3, Kardemir "
        "Karabükspor 3); Kasımpaşa à frente de Kardemir Karabükspor pelo saldo no confronto direto",
    "On 7 October 2009, the Turkish Football Federation relegated Ankaraspor to the TFF First League with immediate effect due "
    "to the relationship of its governors with those of Ankaragücü being unsuitable for two teams competing in the same "
    "division. All of Ankaraspor's matches were scratched and counted as a 3–0 win for their opponents":
        "rebaixado pela federação em 07/10/2009, com efeito imediato, pela ligação dos dirigentes com os do Ankaragücü; todos "
        "os jogos dele valeram 3-0 para os adversários",
    "Reduction of 3 points by decision of the Turkish Federation": "3 pontos a menos por decisão da federação",
    "On 12 February 2023, Gaziantep and Hatayspor withdrew from the league following the 2023 Turkey–Syria earthquake and "
    "were not relegated at the end of the season": "Gaziantep FK e Hatayspor saíram da liga em 12/02/2023, depois do "
                                                   "terremoto na Turquia e na Síria, e não foram rebaixados",
    # Grécia
    "7th place play-off: PAOK–Aris 0–0, PAOK were placed ahead Aris due to the better goal average in regular season":
        "desempate pelo 7º lugar: PAOK 0-0 Aris; o PAOK ficou à frente pela média de gols na fase regular",
    "AEK Athens and Atromitos Piraeus were deducted 1 points each": "AEK Atenas e Atromitos Piraeus: 1 ponto a menos cada",
    "Apollon Kalamarias and Panionios were deducted 1 point each": "Apollon Kalamarias e Panionios: 1 ponto a menos cada",
    "PAOK and Egaleo were deducted 1 point each": "PAOK e Egaleo: 1 ponto a menos cada",
    "11th place play-off: Niki Volos–Apollon Kalamarias 3–2, Apollon Kalamarias–Aris 4–2, Niki Volos–Aris 0–0,Niki Volos 5pts, "
    "Apollon Kalamarias 4pts, Aris 3pts": "desempate pelo 11º lugar: Niki Volos 3-2 Apollon Kalamarias, Apollon Kalamarias 4-2 "
                                          "Aris, Niki Volos 0-0 Aris (Niki Volos 5 pontos, Apollon Kalamarias 4, Aris 3)",
    "Championship play-off: AEK Athens–Panathinaikos 3–3, AEK Athens become the champions due to the better total goal ratio. "
    "(see below)": "desempate pelo título: AEK Atenas 3-3 Panathinaikos; o AEK foi campeão pela média de gols",
    "Relegation play-out: Aris–Proodeftiki 3–1, Apollon Kalamarias–Panegialios 1–1, Panegialios–Aris 0–0, Apollon "
    "Kalamarias–Proodeftiki 1–1, Panegialios–Proodeftiki 1–0, Apollon Kalamarias–Aris 3–1,Apollon Kalamarias 7pts, Panegialios "
    "7pts, Aris 6pts, Proodeftiki 4pts":
        "desempate contra o rebaixamento: Aris 3-1 Proodeftiki, Apollon Kalamarias 1-1 Panegialios, Panegialios 0-0 Aris, Apollon "
        "Kalamarias 1-1 Proodeftiki, Panegialios 1-0 Proodeftiki, Apollon Kalamarias 3-1 Aris (Apollon Kalamarias 7 pontos, "
        "Panegialios 7, Aris 6, Proodeftiki 4)",
    "Relegation play-out: Niki Volos–Olympiacos Chalkida 1–1, Olympiacos Chalkida were relegated due to the worst total goal "
    "ratio": "desempate contra o rebaixamento: Niki Volos 1-1 Olympiacos Chalkida; o Olympiacos Chalkida caiu pela média de gols",
    "Relegation play-out: Niki Volos–Apollon Kalamarias 1–0, Panegialios–Apollon Kalamarias 2–1, Niki Volos–Panegialios "
    "2–1,Niki Volos 6pts, Panegialios 4pts, Apollon Kalamarias 2pts":
        "desempate contra o rebaixamento: Niki Volos 1-0 Apollon Kalamarias, Panegialios 2-1 Apollon Kalamarias, Niki Volos 2-1 "
        "Panegialios (Niki Volos 6 pontos, Panegialios 4, Apollon Kalamarias 2)",
    "Relegation play-out: Panserraikos–Panegialios 1–0, Panegialios–Proodeftiki 1–0, Proodeftiki–Panserraikos 2–1, Panegialios "
    "were relegated due to the worst goal average":
        "desempate contra o rebaixamento: Panserraikos 1-0 Panegialios, Panegialios 1-0 Proodeftiki, Proodeftiki 2-1 "
        "Panserraikos; o Panegialios caiu pela média de gols",
    "Panathinaikos were deducted 3 points and had 3 games penalty": "Panathinaikos: 3 pontos a menos e 3 jogos de punição",
    "AEK Athens pronounced champions, because Olympiacos did not show up for the play-off match":
        "AEK Atenas declarado campeão porque o Olympiacos não compareceu ao jogo-desempate",
    "Levadiakos were deducted 4 points because of attempting to fix a game in the previous season":
        "Levadiakos: 4 pontos a menos por tentar combinar um resultado na temporada anterior",
    "PAS Giannina were deducted 90 points (3 points per match) for having debts of €900,000 to former players":
        "PAS Giannina: 90 pontos a menos (3 por jogo) por dívidas de 900 mil euros com ex-jogadores",
    "Olympiacos and Panionios originally had three points deducted for the incidents before their match in the round 16 but "
    "these deductions were cancelled on appeal": "Olympiacos e Panionios perderam 3 pontos pelos incidentes antes do jogo da 16ª "
                                                 "rodada, mas a punição foi anulada no recurso",
    "Chalkidona were merged with Atromitos and therefore were replaced by them for the next season":
        "o Chalkidona fundiu-se com o Atromitos, que ficou com a vaga na temporada seguinte",
    "Aris had three points deducted for the incidents in the match against Iraklis in the matchday 29":
        "Aris: 3 pontos a menos pelos incidentes no jogo contra o Iraklis (29ª rodada)",
    "Ionikos had 2 points deducted for an attack by the club's chairman on the referee at matchday 6 and 3 points deducted for "
    "incidents at matchday 14. The game against Iraklis suspended at the 92nd minute after a violent attack to the assistant "
    "referee": "Ionikos: 2 pontos a menos pela agressão do presidente do clube ao árbitro (6ª rodada) e 3 pelos incidentes da 14ª "
               "rodada; o jogo contra o Iraklis foi interrompido aos 92 minutos depois da agressão a um assistente",
    "The match of Apollon Kalamarias against Olympiacos, originally ended 1–0 to the home side, but later was awarded to "
    "Olympiacos 0–3 by the Greek sports court giving Olympiacos the three points, on the basis that the home side fielded an "
    "ineligible player (Roman Wallner). Apollon were deducted by one point":
        "Apollon Kalamarias x Olympiacos: 1-0 em campo; o tribunal deu 0-3 ao Olympiacos porque o Apollon escalou um jogador "
        "irregular (Roman Wallner), e o Apollon perdeu também 1 ponto",
    "Panathinaikos was docked three points following severe crowd violence during a match against Olympiacos and lost the game "
    "0–3": "Panathinaikos: 3 pontos a menos pela violência da torcida no jogo contra o Olympiacos, e derrota por 0-3",
    "Aris was docked three points following an object thrown into the field during a match against Asteras Tripolis and lost "
    "the game 0–3": "Aris: 3 pontos a menos por um objeto atirado ao campo no jogo contra o Asteras Tripolis, e derrota por 0-3",
    "Panathinaikos started the league season with minus 2 points because of severe crowd violence during their home match "
    "against Olympiacos last year": "Panathinaikos começou com 2 pontos a menos pela violência da torcida no jogo contra o "
                                    "Olympiacos na temporada anterior",
    "AEK Athens were deducted 3 points because of severe crowd violence during their home match against Panthrakikos this year. "
    "They were also voluntarily relegated to the third division in order to enter the liquidation process and remove a big "
    "number of debts to the club": "AEK Atenas: 3 pontos a menos pela violência da torcida no jogo contra o Panthrakikos; o "
                                   "clube desceu por vontade própria para a 3ª divisão, para entrar em liquidação e se livrar "
                                   "das dívidas",
    "Panathinaikos were deducted 3 points due to extreme fan behavior": "Panathinaikos: 3 pontos a menos pelo comportamento da "
                                                                       "torcida",
    "OFI were deducted 29 points in total. From those, 10 points due to failure to pay over former players' wages":
        "OFI Creta: 29 pontos a menos no total, 10 deles por salários não pagos a ex-jogadores",
    "Niki Volos were deducted 13 points and have been disqualified from the League due to financial issues":
        "Niki Volos: 13 pontos a menos e excluído da liga por problemas financeiros",
    "Kerkyra relegated for illegal transfer of shares. Kerkyra was given the last position of the league table":
        "Kerkyra rebaixado pela transferência irregular de ações do clube e posto em último lugar",
    "Panathinaikos were deducted 3 points due to extreme fan behavior against Olympiacos. The match was awarded as a 3–0 win "
    "for Olympiacos": "Panathinaikos: 3 pontos a menos pelo comportamento da torcida contra o Olympiacos; o jogo valeu 3-0 "
                      "para o Olympiacos",
    "AEK were deducted 3 points due to extreme fan behavior against Atromitos":
        "AEK Atenas: 3 pontos a menos pelo comportamento da torcida contra o Atromitos",
    "PAOK were deducted 3 points due to extreme fan behavior against Olympiacos in Greek Cup semifinal match":
        "PAOK: 3 pontos a menos pelo comportamento da torcida contra o Olympiacos na semifinal da Copa da Grécia",
    "Atromitos were deducted 3 points due to extreme fan behavior against AEK":
        "Atromitos: 3 pontos a menos pelo comportamento da torcida contra o AEK",
    "PAOK were deducted three points as they did not show up to the second semi-final match against Olympiacos in last year's "
    "Greek Cup": "PAOK: 3 pontos a menos por não comparecer ao 2º jogo da semifinal da Copa da Grécia contra o Olympiacos, na "
                 "temporada anterior",
    "Iraklis were initially relegated to Football League due to the financial problems. However, the team decided not to "
    "participate in the second tier Football League, and play in the third tier Gamma Ethniki instead with the amateur team":
        "Iraklis rebaixado para a 2ª divisão por problemas financeiros; o clube preferiu jogar a 3ª divisão com o time amador",
    "PAOK were deducted 3 points by court decision": "PAOK: 3 pontos a menos por decisão da justiça desportiva",
    "Olympiacos were deducted 3 points due to crowd behavior against AEK on 4 February 2018":
        "Olympiacos: 3 pontos a menos pelo comportamento da torcida contra o AEK em 04/02/2018",
    "Panathinaikos were deducted 2 points due to crowd behavior against PAOK in a play-off match during the 2016–17 "
    "season.Panathinaikos were deducted 3 points for financial reasons on 11 April 2018. On 23 April 2018 another 3 points were "
    "deducted for the same occasion": "Panathinaikos: 2 pontos a menos pelo comportamento da torcida contra o PAOK num jogo do "
                                      "play-off de 2016/17, e 3 + 3 por razões financeiras (11/04 e 23/04/2018)",
    "PAOK were deducted 2 points by court decision": "PAOK: 2 pontos a menos por decisão da justiça desportiva",
    "AEK Athens were deducted 3 points by court decision": "AEK Atenas: 3 pontos a menos por decisão da justiça desportiva",
    "Panathinaikos were deducted 11 points. 6 points for financial reasons plus 5 points by court decision":
        "Panathinaikos: 11 pontos a menos (6 por razões financeiras e 5 por decisão da justiça desportiva)",
    "Xanthi were deducted 12 points for joint ownership": "Xanthi: 12 pontos a menos por dono em comum com outro clube",
    "Panionios were deducted 6 points for non-licensing": "Panionios: 6 pontos a menos por não obter a licença",
    # Tchecoslováquia
    "1. ČsŠK Bratislava were moved to the Slovak league in March 1939 after the annexation of Czechoslovakia by Germany":
        "o 1. ČsŠK Bratislava passou para a liga eslovaca em março de 1939, depois da ocupação da Tchecoslováquia pela "
        "Alemanha",
    "Sparta Prague has two points deducted": "Sparta Praga: 2 pontos a menos",
    "Dukla Banská Bystrica has two points deducted": "Dukla Banská Bystrica: 2 pontos a menos",
    "The 6 Slovak clubs moved to the Slovak Superliga after the end of this season":
        "os 6 clubes eslovacos foram para a Superliga Eslovaca depois desta temporada",
    # Tchéquia
    "Six points were taken off from Slovan Liberec as a result of proven corruption":
        "Slovan Liberec: 6 pontos a menos por corrupção comprovada",
    "Twelve points were taken off from Slovácko as a result of proven corruption":
        "Slovácko: 12 pontos a menos por corrupção comprovada",
    "Six points were taken off from SFC Opava as a result of proven corruption":
        "Opava: 6 pontos a menos por corrupção comprovada",
    "Bohemians Prague (Střížkov) were docked 20 points and fined six million koruna because they refused to play against "
    "Bohemians 1905 and accused Sigma Olomouc of bribery without presenting evidence. The points deduction was later reduced "
    "to 15 points": "Bohemians Střížkov: 20 pontos a menos (depois reduzidos a 15) e multa de 6 milhões de coroas, por se "
                    "recusar a jogar contra o Bohemians 1905 e acusar o Sigma Olomouc de suborno sem provas",
    "Sigma Olomouc were deducted 9 points following a disciplinary commission judgement regarding their 2009 corruption case":
        "Sigma Olomouc: 9 pontos a menos por decisão da comissão disciplinar no caso de corrupção de 2009",
    "Panathinaikos were deducted 3 points due to fan behavior against PAOK": "Panathinaikos: 3 pontos a menos pelo "
                                                                             "comportamento da torcida contra o PAOK",
    "PAOK were deducted 6 points due to fan behavior against AEK Athens in Greek Cup final":
        "PAOK: 6 pontos a menos pelo comportamento da torcida contra o AEK na final da Copa da Grécia",
    "Xanthi was punished with -7 points for the case of co-ownership and -5 points for not announcing the change in the "
    "shareholder structure of football club by the Primary Single Member Disciplinary body of the organization":
        "Xanthi: 7 pontos a menos por dono em comum com outro clube e 5 por não comunicar a mudança dos acionistas",
    # Hungria (hun-1)
    "FC Sopron couldn't finish the 2007–08 season, because of bankruptcy. All remaining matches will be counted as won for "
    "their opponents":
        "o Sopron não terminou a temporada 2007/08 (falência); os jogos que faltavam contaram como vitória dos adversários",
    "6 points deducted for not paying a transfer fee": "6 pontos a menos por não pagar uma transferência",
    "Deducted 1 points": "1 ponto a menos", "Deducted 3 points": "3 pontos a menos", "Deducted 15 points": "15 pontos a menos",
    "Dunaújváros deducted 1 point": "Dunaújváros: 1 ponto a menos",
    "Vasas were deducted 2 points due unauthorized play of Haris Mehmedagić":
        "Vasas: 2 pontos a menos por escalar Haris Mehmedagić sem condição de jogo",
    "Újpest were deducted three points due to federation decision": "Újpest: 3 pontos a menos por decisão da federação",
    # Croácia (cro-1)
    "Croatia Sesvete were docked 1 point due to unpaid debts to Imotski over player Darko Vučić":
        "Croatia Sesvete: 1 ponto a menos por dívida com o Imotski pela transferência de Darko Vučić",
    "Despite finishing 14th NK Zagreb eventually avoided relegation as only two second level clubs were granted first "
    "division licences by the Croatian Football Federation":
        "o NK Zagreb terminou em 14º, mas não caiu: só dois clubes da 2ª divisão receberam a licença da federação para a 1ª",
    "Hajduk Split were deducted 3 points for not showing up for the match against Dinamo Zagreb in the 16th round":
        "Hajduk Split: 3 pontos a menos por não comparecer ao jogo com o Dinamo Zagreb na 16ª rodada",
    "Head to head points (GD) = Rijeka 5 (+3), Dinamo Zagreb 5 (-3)":
        "confronto direto: Rijeka 5 pontos (saldo +3), Dinamo Zagreb 5 (saldo -3)",
    "Karlovac were deducted 1 point after they failed to appear on the match against Rijeka":
        "Karlovac: 1 ponto a menos por não comparecer ao jogo com o Rijeka",
    "Varaždin were deducted 1 point after they failed to play the match against Rijeka due to suspension":
        "Varaždin: 1 ponto a menos por não jogar a partida com o Rijeka (estava suspenso)",
    # Sérvia (srb-1)
    "Budućnost Podgorica were deducted 3 points due to leaving the pitch in protest 11 minutes before full time during "
    "their March 2006 match versus FK Zeta. In the match, FK Zeta had just scored an equalizer that Budućnost felt was "
    "offside":
        "Budućnost Podgorica: 3 pontos a menos por deixar o campo em protesto 11 minutos antes do fim do jogo com o Zeta "
        "(março de 2006), logo depois do empate do Zeta, num gol que o Budućnost achou impedido",
    "Head to head away goals: Javor 2, TSC 0": "à frente pelos gols fora de casa no confronto direto: Javor 2, TSC 0",
    "Kolubara got 6 points deducted due to match fixing, and was later relegated to the second tier due to multiple "
    "irregularities":
        "Kolubara: 6 pontos a menos por manipulação de resultado; depois, rebaixado à 2ª divisão por várias irregularidades",
    "Rad finished ahead of Dinamo on regular season points: Rad 21 pts, Dinamo 20 pts":
        "à frente do Dinamo pelos pontos da fase regular: Rad 21, Dinamo 20",
    "Radnički Niš finished ahead of Spartak Subotica on regular season points: Radnički 50 pts, Spartak 49 pts":
        "à frente do Spartak Subotica pelos pontos da fase regular: Radnički 50, Spartak 49",
    "Spartak Subotica were penalized two points": "Spartak Subotica: 2 pontos a menos",
    "Tekstilac Odžaci had 6 points deducted for an irregular match against IMT":
        "Tekstilac Odžaci: 6 pontos a menos por um jogo irregular com o IMT",
    "Vojvodina finished ahead of Proleter on regular season points: Vojvodina 39 pts, Proleter 38 pts":
        "à frente do Proleter pelos pontos da fase regular: Vojvodina 39, Proleter 38",
    "Voždovac finished ahead of Mačva on regular season points: Voždovac 37 pts, Mačva 32 pts":
        "à frente do Mačva pelos pontos da fase regular: Voždovac 37, Mačva 32",
    "Zemun were ahead of Mačva Šabac and Rad on regular season points: Zemun 35 pts, Mačva 31 pts, Rad 21 pts":
        "à frente do Mačva Šabac e do Rad pelos pontos da fase regular: Zemun 35, Mačva 31, Rad 21",
    # Iugoslávia (yug-1)
    "After the season, Croatian and Slovenian clubs left the Yugoslav federation and formed their own leagues. Dinamo Zagreb, "
    "Hajduk Split, Osijek and Rijeka joined 1992 Prva HNL, while Olimpija joined 1991–92 Slovenian PrvaLiga":
        "depois da temporada, os clubes croatas e eslovenos deixaram a federação iugoslava: Dinamo Zagreb, Hajduk Split, "
        "Osijek e Rijeka foram para a Prva HNL de 1992 e o Olimpija para a PrvaLiga eslovena de 1991/92",
    "After this season, BSK changed their name to OFK Belgrade, in an attempt to appeal to the rising numbers of fans in the "
    "younger generation": "depois desta temporada, o BSK passou a se chamar OFK Beograd",
    "Borac Zagreb merged into NK Zagreb at the end of the season": "o Borac Zagreb se fundiu no NK Zagreb no fim da temporada",
    "Budućnost and RNK Split had the same goal average so they played two play-off matches to decide who will enter the "
    "relegation play-offs. Budućnost won 4–0": "Budućnost e RNK Split empataram na média de gols e fizeram dois jogos de "
                                              "desempate pela vaga na barragem de rebaixamento; o Budućnost venceu (4-0)",
    "Hajduk Split were docked 5 points due to Planinić Affair": "Hajduk Split punido com a perda de 5 pontos (caso Planinić)",
    "Trešnjevka were docked 5 points due to Planinić Affair": "Trešnjevka punido com a perda de 5 pontos (caso Planinić)",
    "Željezničar were docked 6 points due to Planinić Affair": "Željezničar punido com a perda de 6 pontos (caso Planinić)",
    "It is unclear why Hajduk Split was ranked above BSK Beograd, as the results show that BSK had more wins than Hajduk, "
    "although they were still tied. One argument is that the goal differential determined that, however goal difference "
    "should only be taken into account if the two teams are equal in wins, draws and losses":
        "não se sabe por que o Hajduk Split ficou à frente do BSK, empatados em pontos (o BSK tem mais vitórias; o saldo de "
        "gols é a explicação provável)",
    "Politika reported that on the second round, SAŠK was suspended for having abandoned the match in the 8th minute of the "
    "second half when playing against BSK. Because of that, they were suspended for 3 months, however they were allowed to "
    "play the three matches left because none of them would have influence in the title":
        "segundo o Politika, o SAŠK abandonou o jogo contra o BSK no 2º tempo e foi suspenso por 3 meses, mas pôde jogar as "
        "três partidas que faltavam, sem influência no título",
    "Vardar was invited to the Balkans Cup": "o Vardar foi convidado para a Copa dos Bálcãs",
    # Rússia (rus-1)
    "FC Zhemchuzhina Sochi was called FC Zhemchuzhina-Kuban Sochi for part of the season":
        "chamou-se Zhemchuzhina-Kuban Sochi em parte da temporada",
    "FC Spartak-Alania Vladikavkaz renamed to FC Alania": "o Spartak-Alania Vladikavkaz passou a se chamar Alania",
    "FC Torpedo Moscow renamed to FC Torpedo-Luzhniki": "o Torpedo Moscow passou a se chamar Torpedo-Luzhniki",
    "FC Tekstilshchik Kamyshin renamed to FC Energiya-Tekstilshchik":
        "o Tekstilshchik Kamyshin passou a se chamar Energiya-Tekstilshchik",
    "KAMAZ-Chally were docked 6 points for failing to pay a transfer fee":
        "6 pontos a menos por não pagar uma transferência",
    "FC Torpedo-Luzhniki Moscow renamed to FC Torpedo": "o Torpedo-Luzhniki passou a se chamar Torpedo",
    "FC Dynamo-Gazovik Tyumen renamed to FC Tyumen": "o Dynamo-Gazovik Tyumen passou a se chamar Tyumen",
    "Terek had 6 points deducted for failing to pay transfer fee in time":
        "6 pontos a menos por não pagar uma transferência no prazo",
    "Head-to-head: Rostov 1–0 Ural, Ural 1–1 Rostov": "confronto direto: Rostov 1–0 Ural, Ural 1–1 Rostov",
    "Head-to-head: Anzhi 2–0 Tosno, Tosno 2–2 Anzhi": "confronto direto: Anzhi 2–0 Tosno, Tosno 2–2 Anzhi",
    "Lokomotiv and Dynamo tied on head-to-head criteria. Overall goal difference: Lokomotiv +8, Dynamo +4":
        "Lokomotiv e Dynamo empatados no confronto direto; saldo de gols geral: Lokomotiv +8, Dynamo +4",
    "Dynamo Makhachkala 4–1 Khimki, Khimki 1–1 Dynamo Makhachkala":
        "confronto direto: Dynamo Makhachkala 4–1 Khimki, Khimki 1–1 Dynamo Makhachkala",
    "Orenburg was originally relegated, then returned to Russian Premier League on 11 July 2025 to replace Torpedo Moscow "
    "which was originally promoted and then removed from the league for attempted match-fixing in the previous season":
        "caiu em campo, mas voltou à Premier Liga em 11/07/2025, no lugar do Torpedo Moscow, que tinha subido e foi excluído "
        "por tentativa de manipulação de resultados na temporada anterior",
    # Islândia (isl-1)
    "Since KR and Fram were tied on points they played a championship playoff, which was won by KR with a score of 8–2":
        "empatados em pontos, KR e Fram jogaram um desempate pelo título, que o KR venceu por 8-2",
    "Keflavík won the championship playoff match 4–0 over ÍBV on September 19 at Laugardalsvöllur after both teams finished "
    "level on points":
        "o Keflavík venceu o ÍBV por 4-0 no desempate pelo título, em 19 de setembro, no Laugardalsvöllur, depois de os dois "
        "terminarem empatados em pontos",
    # Irlanda (irl-1)
    "Limerick fielded an ineligible player during the match with St James's Gate. The original result – a 3-1 win to "
    "Limerick – was annulled and the match awarded to St James's Gate":
        "o Limerick escalou um jogador irregular contra o St James's Gate: o resultado de campo (3-1 para o Limerick) foi "
        "anulado e o jogo dado ao St James's Gate",
    "St Patrick's Athletic had 15 points deducted for fielding an ineligible player":
        "St Patrick's Athletic perdeu 15 pontos por escalar um jogador irregular",
    "After a protest the points for the drawn game between Cork Hibernians and Limerick were awarded to Cork Hibernians":
        "depois de um protesto, os pontos do empate entre Cork Hibernians e Limerick foram dados ao Cork Hibernians",
    "After the Limerick 2-1 Sligo Rovers game, both points were awarded to Sligo Rovers":
        "depois do Limerick 2-1 Sligo Rovers, os 2 pontos foram dados ao Sligo Rovers",
    "After the matches Cork Celtic 0-0 Limerick, Drogheda United 0-1 Finn Harps and Thurles Town 0-1 Cork Celtic, the "
    "league awarded 1 point to Limerick from Cork Celtic, 2 points to Drogheda United from Finn Harps and 2 points to "
    "Thurles Town from Cork Celtic":
        "depois dos jogos Cork Celtic 0-0 Limerick, Drogheda United 0-1 Finn Harps e Thurles Town 0-1 Cork Celtic, a liga "
        "passou 1 ponto do Cork Celtic ao Limerick, 2 pontos do Finn Harps ao Drogheda United e 2 pontos do Cork Celtic ao "
        "Thurles Town",
    "Albert Rovers F.C. changed their name to Cork Albert for next season":
        "o Albert Rovers passou a se chamar Cork Albert na temporada seguinte",
    "Bohemians were deducted three points for fielding Jason McGuinness while he was suspended":
        "Bohemians perdeu 3 pontos por escalar Jason McGuinness suspenso",
    "Bohemians were fined 2 points which were awarded to Fordsons":
        "Bohemians perdeu 2 pontos, dados ao Fordsons",
    "Cork Albert changed their club name to Cork Alberts":
        "o Cork Albert passou a se chamar Cork Alberts",
    "Cork Alberts changed their club name to Cork United for next season":
        "o Cork Alberts passou a se chamar Cork United na temporada seguinte",
    "Cork Celtic were expelled from the league at the end of the season":
        "Cork Celtic foi expulso da liga no fim da temporada",
    "Cork City F.C. were docked 3 points for fielding an ineligible player. The club went into liquidation in January "
    "1996 but were saved from extinction after moving from Bishopstown Stadium to Turners Cross":
        "Cork City perdeu 3 pontos por escalar um jogador irregular; o clube entrou em liquidação em janeiro de 1996, mas "
        "sobreviveu ao trocar o Bishopstown Stadium pelo Turners Cross",
    "Cork City were deducted ten points after going into administration":
        "Cork City perdeu 10 pontos ao entrar em recuperação judicial",
    "Cork City were expelled from Premier Division after its holding company was wound up by the High Court":
        "Cork City foi expulso da Premier Division depois que a holding do clube foi liquidada pela Justiça",
    "Cork Hibernians resigned from the league at the end of the season":
        "Cork Hibernians deixou a liga no fim da temporada",
    "Cork United went bankrupt and were expelled from the league the end of the season":
        "Cork United faliu e foi expulso da liga no fim da temporada",
    "Derry City were expelled from Premier Division after accusations of making extra payments to players using "
    "unofficial secondary contracts":
        "Derry City foi expulso da Premier Division por pagar os jogadores com contratos paralelos",
    "Despite losing play-off, Bray Wanderers retained their place in the Premier Division after Cork City and Derry City "
    "were relegated":
        "Bray Wanderers perdeu a barragem, mas ficou na Premier Division com a saída do Cork City e do Derry City",
    "Drogheda F.C. changed their club name to Drogheda United F.C. for next season":
        "o Drogheda passou a se chamar Drogheda United na temporada seguinte",
    "Drogheda United were deducted ten points after going into administration":
        "Drogheda United perdeu 10 pontos ao entrar em recuperação judicial",
    "Drogheda United were docked 1 point for a player registration irregularity":
        "Drogheda United perdeu 1 ponto por irregularidade no registro de um jogador",
    "Drumcondra were taken over by, and merged into, Home Farm and changed their club name to Home Farm Drumcondra for "
    "next season":
        "o Drumcondra foi absorvido pelo Home Farm, que passou a se chamar Home Farm Drumcondra na temporada seguinte",
    "Evergreen United changed their club name to Cork Celtic next season":
        "o Evergreen United passou a se chamar Cork Celtic na temporada seguinte",
    "Galway Rovers changed their club name to Galway United for next season":
        "o Galway Rovers passou a se chamar Galway United na temporada seguinte",
    "Galway United were originally relegated but subsequently withdrew from the league":
        "Galway United caiu e depois deixou a liga",
    "Home Farm Drumcondra changed their club name to Home Farm for next season":
        "o Home Farm Drumcondra passou a se chamar Home Farm na temporada seguinte",
    "Limerick United resigned from the league and were replaced by Limerick City for the season":
        "o Limerick United deixou a liga e foi substituído pelo Limerick City nesta temporada",
    "Limerick changed their club name to Limerick United for next season":
        "o Limerick passou a se chamar Limerick United na temporada seguinte",
    "Longford Town deducted 6 points for failing to meet licensing requirements":
        "Longford Town perdeu 6 pontos por não cumprir as exigências de licença",
    "Longford Town had 9 points deducted for fielding Avery John against Cork City, Bohemians and Bray Wanderers but this "
    "decision was revoked on appeal":
        "Longford Town perdeu 9 pontos por escalar Avery John contra Cork City, Bohemians e Bray Wanderers, mas a decisão foi "
        "revogada no recurso",
    "Shamrock Rovers deducted 8 points for financial irregularities":
        "Shamrock Rovers perdeu 8 pontos por irregularidades financeiras",
    "Shelbourne were deducted two points by the League":
        "Shelbourne perdeu 2 pontos por decisão da liga",
    "The points for the Athlone Town 1-0 Shelbourne match were awarded to Shelbourne":
        "os pontos do Athlone Town 1-0 Shelbourne foram dados ao Shelbourne",
    "Thurles Town resigned from the league at the end of the season":
        "Thurles Town deixou a liga no fim da temporada",
    "Transport and Sligo Rovers were not re-elected to the league for next season":
        "Transport e Sligo Rovers não foram reeleitos para a liga na temporada seguinte",
    "Waterford United lost promotion/relegation play-off but subsequently replaced Shelbourne for the 2007 season":
        "Waterford United perdeu a barragem, mas ficou com a vaga do Shelbourne em 2007",
    "Waterford changed their name to Waterford United for next season":
        "o Waterford passou a se chamar Waterford United na temporada seguinte",
    # Armênia (arm-1)
    "Championship was decided by a decision game (see below)": "título decidido num jogo-desempate",
    "Executive committee of the Football Federation of Armenia decided to allow Banants to participate in the Premier "
    "League next season despite the fact that FC Banants took the last place in the tournament and was supposed to leave "
    "it": "o comitê executivo da federação armênia deixou o Banants na Liga Premier da temporada seguinte, apesar do último "
          "lugar, que o rebaixaria",
    "Executive committee of the Football Federation of Armenia decided to allow Shirak to participate in the Premier "
    "League next season despite the fact that FC Shirak took the last place in the tournament and was supposed to leave "
    "it": "o comitê executivo da federação armênia deixou o Shirak na Liga Premier da temporada seguinte, apesar do último "
          "lugar, que o rebaixaria",
    "Games won: Noah 8, BKMA 7": "vitórias: Noah 8, BKMA 7",
    "Matches won: Ararat 3, Shirak 2": "vitórias: Ararat 3, Shirak 2",
    "On 7 May 2025, it was announced that West Armenia were on the verge of expulsion after a no show against "
    "Ararat-Armenia. On 17 May 2025, they were officially expelled and all games were awarded 3–0 to their opponents":
        "em 07/05/2025 o West Armenia ficou perto da expulsão, por não ir ao jogo com o Ararat-Armenia; em 17/05/2025 foi "
        "expulso, e os jogos dele foram dados por 3-0 aos adversários",
    "Round 19–27 matches involving Lori were all declared 3–0 forfeits in favor of the remaining 8 teams":
        "os jogos do Lori das rodadas 19 a 27 foram dados por 3-0 aos outros 8 clubes",
    "Shirak were deducted 12 points on decision of Disciplinary Committee, upheld on May 18, due to match fixing scandal":
        "12 pontos a menos ao Shirak, por decisão do comitê disciplinar mantida em 18 de maio, por manipulação de resultados",
    # Letônia (lva-1)
    "RĪG 2–2 LIE; LIE 2–2 RĪG": "confronto direto: FK Rīga 2-2 Liepājas Metalurgs e Liepājas Metalurgs 2-2 FK Rīga",
    "Dinaburg were excluded from the league due to match-fixing related to betting which involved Dinaburg's president "
    "Oļegs Gavrilovs and head coach Tamaz Pertia":
        "excluído da liga por manipulação de resultados ligada a apostas, com o envolvimento do presidente, Oļegs "
        "Gavrilovs, e do técnico, Tamaz Pertia",
    "Skonto FC have had 5 point(s) deducted": "Skonto: 5 pontos a menos",
    "FC Jūrmala have had 5 point(s) deducted": "Jūrmala: 5 pontos a menos",
    "Head-to-head record; Ventspils–Jelgava 1–0, Jelgava–Ventspils 4–3, Jelgava–Ventspils 2–0, Ventspils–Jelgava 1–2":
        "confronto direto: Ventspils 1-0 Jelgava, Jelgava 4-3 Ventspils, Jelgava 2-0 Ventspils, Ventspils 1-2 Jelgava",
    "On 19 April, Valmiera were deducted three points, with an additional six points and a suspended 25 points deduction "
    "being issued on 11 October due to licensing regulation breaches":
        "3 pontos a menos em 19 de abril e mais 6 em 11 de outubro (e 25 com a pena suspensa), por quebra das regras de "
        "licença",
    # Bósnia (bih-1)
    "Slavija awarded 3-0 Borac in week 11, Borac deducted 1 point":
        "W.O. de 3-0 para o Slavija contra o Borac na 11ª rodada; o Borac perdeu 1 ponto",
    "Zrinjski Mostar 1 point deducted for leaving the field in Round 23 match against Orašje":
        "Zrinjski Mostar: 1 ponto a menos por deixar o campo no jogo com o Orašje da 23ª rodada",
    "Orašje 2W 0D 2L GD+4; Čelik 2W 0D 2L GD–1; Borac 2W 0D 2L GD–3":
        "confronto direto: Orašje 2 vitórias e 2 derrotas, saldo +4; Čelik 2 e 2, saldo -1; Borac 2 e 2, saldo -3",
    "Čelik were initially relegated to the Prva Liga FBiH, but were then excluded from the league on 13 July 2020":
        "Čelik: rebaixado à Prva Liga FBiH e depois excluído dela em 13/07/2020",
    "Velež were deducted 3 points due to their match against Borac in Round 10 being stopped because of Velež's fans "
    "invading the pitch":
        "Velež: 3 pontos a menos porque o jogo com o Borac da 10ª rodada foi interrompido pela invasão de campo da torcida "
        "do Velež",
    "Sarajevo were deducted 3 points for having its players leave the pitch in protest of multiple officiating decisions "
    "during a Bosnian Cup game against Borac":
        "Sarajevo: 3 pontos a menos porque os jogadores deixaram o campo em protesto contra a arbitragem num jogo da Copa "
        "da Bósnia com o Borac",
    "Sloboda were deducted 3 points for its players walking off the pitch in protest against officiating decisions in a "
    "game against Posušje":
        "Sloboda: 3 pontos a menos porque os jogadores deixaram o campo em protesto contra a arbitragem no jogo com o "
        "Posušje",
    # Kosovo (kvx-1)
    "FC Prishtina deducted 6 points, for not playing against Kosova Vushtrri in the 33rd round according to "
    "borozani.com":
        "Prishtina com 6 pontos a menos, por não ter jogado contra o Kosova Vushtrri na 33ª rodada, segundo o "
        "borozani.com",
    "Ranked on head-to-head points (goal difference): Gjilani 5 (+1), Dukagjini 5 (–1)":
        "Classificados pelos pontos no confronto direto (saldo de gols): Gjilani 5 (+1), Dukagjini 5 (–1)",
    # Finlândia (fin-1)
    "Because of the tie between two top teams, a replay match was played between HIFK Helsinki and TPS Turku. "
    "HIFK Helsinki won the match 4–1":
        "Por causa do empate entre os dois primeiros, houve um jogo extra entre o HIFK e o TPS; o HIFK venceu "
        "por 4–1",
    # Cazaquistão (kaz-1)
    "Aktobe had six points deducted on 18 February 2019 as a punishment for unpaid debts to former player Dele "
    "Adeleye. On 14 March 2019, Aktobe were handed a further six point deduction for unpaid debts to former "
    "player Nemanja Nikolić":
        "o Aktobe perdeu 6 pontos em 18/02/2019, por dívidas com o ex-jogador Dele Adeleye; em 14/03/2019, "
        "perdeu mais 6, por dívidas com o ex-jogador Nemanja Nikolić",
    "Aktobe had six points deducted on 27 April 2018 as a punishment for unpaid debts to former player Danilo "
    "Neco":
        "o Aktobe perdeu 6 pontos em 27/04/2018, por dívidas com o ex-jogador Danilo Neco",
    "Akzhayik were penalized with two technical losses, due to not paying player salaries":
        "o Akzhayik foi punido com duas derrotas técnicas, por não pagar os salários dos jogadores",
    "Astana began the season as \"Lokomotiv Astana\" before being renamed in May 2011":
        "o Astana começou a temporada como \"Lokomotiv Astana\" e mudou de nome em maio de 2011",
    "Astana were docked three points for not paying transfer money to Okzhetpes and Alma-Ata, and for not paying "
    "salary to former manager Aleksandr Irkhin":
        "o Astana perdeu 3 pontos por não pagar transferências ao Okzhetpes e ao Alma-Ata e o salário do "
        "ex-técnico Aleksandr Irkhin",
    "Atyrau started the season with –9 points as a punishment for unpaid debts to former manager Zoran "
    "Filipović. On 24 April 2017, Atyrau had six points returned to after they cleared their debt to Filipović, "
    "with three points retained due to debts to Jonathas":
        "o Atyrau começou a temporada com -9 pontos, por dívidas com o ex-técnico Zoran Filipović; em "
        "24/04/2017, recebeu 6 pontos de volta, depois de pagar Filipović, e ficaram os 3 de punição pelas "
        "dívidas com Jonathas",
    "Atyrau were penalized with a technical loss due to fielding an in-eligible player":
        "o Atyrau foi punido com uma derrota técnica por escalar um jogador irregular",
    "Championship was decided in a decision game":
        "o título foi decidido num jogo de desempate",
    "CSKA Kairat deducted 3 points for not paying participation fee":
        "o CSKA Kairat perdeu 3 pontos por não pagar a taxa de inscrição",
    "Ekibastuzets were expelled from the Premier League for Match fixing, and as a result Okzheptes spared "
    "relegation":
        "o Ekibastuzets foi expulso da Premier Liga por manipulação de resultados, e com isso o Okzhetpes "
        "escapou do rebaixamento",
    "Esil were deducted 6 points due to a violation of transfer rules, whilst their last four games were awarded "
    "as technical losses due to being suspended on 23 October":
        "o Esil perdeu 6 pontos por violar as regras de transferência, e os últimos quatro jogos dele foram "
        "dados como derrotas técnicas, depois da suspensão de 23 de outubro",
    "Head-to-head record; Taraz–Akzhayik 0–1, Akzhayik–Taraz 2–1, Akzhayik–Taraz 2–0, Taraz–Akzhayik 2–1":
        "confronto direto: Taraz 0-1 Akzhayik, Akzhayik 2-1 Taraz, Akzhayik 2-0 Taraz, Taraz 2-1 Akzhayik",
    "Irtysh were penalized with two technical losses due to fielding an in-eligible player":
        "o Irtysh foi punido com duas derrotas técnicas por escalar um jogador irregular",
    "Kairat were docked three points for not paying back existing debts in a timely manner":
        "o Kairat perdeu 3 pontos por não pagar dívidas no prazo",
    "Kaisar were penalized with ten technical losses, due to leaving a match unfinished":
        "o Kaisar foi punido com dez derrotas técnicas, por abandonar um jogo antes do fim",
    "Kyzylzhar were docked seven points due to unpaid debts to FFK":
        "o Kyzylzhar perdeu 7 pontos por dívidas com a federação",
    "Okzhetpes were penalized with a technical loss (0-3), due to fielding an ineligible player":
        "o Okzhetpes foi punido com uma derrota técnica (0-3) por escalar um jogador irregular",
    "On 16 November 2008 FFK board decided not to change the competition format for the 2009 season, what meant "
    "that it would feature the same number of teams (16). Since there were four teams originally scheduled to be "
    "relegated at the end of the season, the board decided to save from relegation Esil Bogatyr (due to higher "
    "number of points) and Vostok (due to importance of the team for the development of football in the East "
    "region of Kazakhstan). However, after two withdrawals the 2009 season features 14 teams":
        "em 16/11/2008 a federação decidiu manter o formato em 2009, com 16 clubes; dos quatro que iam cair, "
        "salvou o Esil Bogatyr (pelo número de pontos) e o Vostok (pela importância do clube para o futebol no "
        "leste do Cazaquistão); depois de duas desistências, 2009 teve 14 clubes",
    "On 2 October 2008, the FFK revisited their decisions upon Shakhter and Vostok for playing a fixed match "
    "from 16 September 2008. Shakhter were docked nine points while Vostok were immediately expelled from the "
    "competition. The result of the game in question has been cancelled and all remaining Vostok games were "
    "counted as won by 3–0 for their opponents. The expulsion of Vostok from Kazakhstan Cup 2008 has been revoked":
        "em 02/10/2008 a federação reviu as punições do Shakhter e do Vostok pelo jogo manipulado de 16/09/2008: "
        "o Shakhter perdeu 9 pontos e o Vostok foi expulso na hora; o resultado do jogo foi anulado e os jogos "
        "restantes do Vostok foram dados por 3-0 aos adversários; a expulsão do Vostok da Copa do Cazaquistão de "
        "2008 foi revogada",
    "Taraz had six points deducted as a punishment for unpaid debts to former player Obiora Odita":
        "o Taraz perdeu 6 pontos por dívidas com o ex-jogador Obiora Odita",
    "Tobol have had 3 point(s) deducted":
        "o Tobol perdeu 3 pontos",
    "Vostok and Kazakhmys were both deducted three points due to unpaid debts to FFK":
        "o Vostok e o Kazakhmys perderam 3 pontos cada, por dívidas com a federação",
    "Zhenis deducted 3 points due to a violation of transfer rules":
        "o Zhenis perdeu 3 pontos por violar as regras de transferência",
    "Zhetysu and Akmola were initially relegated, but were later re-accepted to the league":
        "o Zhetysu e o Akmola tinham caído, mas depois foram aceitos de volta na liga",
    "Zhetysu had three points deducted on 10 March 2021 as a punishment for the unavailability of their "
    "nominated reserve stadium for their second match-day fixture":
        "o Zhetysu perdeu 3 pontos em 10/03/2021 porque o estádio reserva indicado por ele não estava disponível "
        "para o jogo da 2ª rodada",
    # Moldávia (mda-1)
    "According to section 10.5 of the Moldovan Football Championship Regulations, 2015-2016 Edition, an extra "
    "match was played to determine the Moldovan champions. The match was played on 29 May 2016 and was won by "
    "Sheriff Tiraspol who became league champions":
        "pelo artigo 10.5 do regulamento do campeonato de 2015/16, houve um jogo extra pelo título, em "
        "29/05/2016, vencido pelo Sheriff Tiraspol, que ficou com o título",
    "According to section 10.5 of the Moldovan Football Championship Regulations, 2016-2017 Edition, an extra "
    "match was played to determine the Moldovan champions. The match was played on 30 May 2017 and was won by "
    "Sheriff Tiraspol who became league champions":
        "pelo artigo 10.5 do regulamento do campeonato de 2016/17, houve um jogo extra pelo título, em "
        "30/05/2017, vencido pelo Sheriff Tiraspol, que ficou com o título",
    "Constructorul changed name to Constructorul-93 and were relocated from Chișinău to Cioburciu":
        "o Constructorul passou a se chamar Constructorul-93 e mudou-se de Chișinău para Cioburciu",
    "Constructorul-93 changed name to FC Tiraspol and were relocated from Cioburciu to Tiraspol":
        "o Constructorul-93 passou a se chamar FC Tiraspol e mudou-se de Cioburciu para Tiraspol",
    "Dinamo-Auto had 6 points deducted for match-fixing allegations":
        "Dinamo-Auto: 6 pontos a menos, por suspeita de manipulação de resultados",
    "Florești had 6 points deducted for alleged match-fixing":
        "Florești: 6 pontos a menos, por suspeita de manipulação de resultados",
    "Goal difference: Petrocub : +11, Bălți : +9":
        "saldo de gols: Petrocub +11, Bălți +9",
    "ISK: 4 pts, +0 gl; OLI: 4 pts, +0 gl":
        "confronto direto: Iskra-Stal 4 pontos, saldo 0; Olimpia 4 pontos, saldo 0",
    "NIS: 4 pts, +0 gl; SFÎ: 4 pts, +0 gl":
        "confronto direto: Nistru 4 pontos, saldo 0; Sfîntul Gheorghe 4 pontos, saldo 0",
    "Newly promoted side Petrocub-Condor from Sărata Galbenă changed name to FC Hîncești and relocated to "
    "Hîncești":
        "o Petrocub-Condor, de Sărata Galbenă, recém-promovido, passou a se chamar FC Hîncești e mudou-se para "
        "Hîncești",
    "Rapid Ghidighici were deducted two points because of debts owed to players Ovidiu Mendizov and Vladimir "
    "Livșiț":
        "Rapid Ghidighici: 2 pontos a menos, por dívidas com os jogadores Ovidiu Mendizov e Vladimir Livșiț",
    "Sportul Studențesc (Chișinău) merged with Universul (Trușeni) to form Unisport (Chișinău)":
        "o Sportul Studențesc (Chișinău) fundiu-se com o Universul (Trușeni) e formou o Unisport (Chișinău)",
    "Spumante Cricova were expelled from the championship after their second failure to show up for a match (in "
    "round 21 at Attila); they had disappeared at the end of the season":
        "o Spumante Cricova foi expulso do campeonato depois de faltar pela 2ª vez a um jogo (na 21ª rodada, "
        "contra o Attila) e acabou no fim da temporada",
    "Tighina (Bender) changed name to Dinamo (they are now the police team)":
        "o Tighina (Bender) passou a se chamar Dinamo (agora é o time da polícia)",
    "Victoria Cahul are exempt from relegation (because of the bus accident in round 9 on the way to Bălți)":
        "Victoria Cahul isento do rebaixamento (pelo acidente de ônibus a caminho de Bălți, na 9ª rodada)",
    # Albânia (alb-1)
    "Tied on head to head points. Head to head goal difference: Egnatia +3, Elbasani –3":
        "Empatados nos pontos do confronto direto. Saldo de gols no confronto direto: Egnatia +3, Elbasani –3",
    "Albania Tabak were changed name back to Sopoti during the interruption":
        "O Albania Tabak voltou ao nome de Sopoti durante a interrupção",
    "Bylis was excluded from the league and relegated to the Albanian First Division for the next season, after "
    "a violent incident during a match against Laçi in the 24th round":
        "Bylis excluído da liga e mandado para a 2ª divisão na temporada seguinte, depois de um incidente "
        "violento no jogo contra o Laçi na 24ª rodada",
    "Dinamo Tirana were deducted three points for not paying Dario Bodrušić":
        "Dinamo Tirana com 3 pontos a menos, por não ter pago Dario Bodrušić",
    "Elbasani were deducted three points for unpaid salaries to former player Darko Perić":
        "Elbasani com 3 pontos a menos, por salários não pagos ao ex-jogador Darko Perić",
    "Flamurtari were deducted four points for the crowd trouble in the last round":
        "Flamurtari com 4 pontos a menos, pela confusão da torcida na última rodada",
    "Flamurtari were deducted six points for failing to fulfill financial obligations":
        "Flamurtari com 6 pontos a menos, por não cumprir obrigações financeiras",
    "Flamurtari were deducted three points for leaving a match without finishing it":
        "Flamurtari com 3 pontos a menos, por ter abandonado um jogo antes do fim",
    "Flamurtari, Dinamo Tirana and 17 Nëntori were deducted three points":
        "Flamurtari, Dinamo Tirana e 17 Nëntori com 3 pontos a menos",
    "Kamza was excluded from the league and relegated to the Kategoria e Dytë for the next season, after a "
    "violent incident during a match against Laçi in the 24th round":
        "Kamza excluído da liga e mandado para a Kategoria e Dytë na temporada seguinte, depois de um incidente "
        "violento no jogo contra o Laçi na 24ª rodada",
    "Kastrioti were deducted three points because their players voluntarily left the pitch before the end of the "
    "match":
        "Kastrioti com 3 pontos a menos, porque os jogadores deixaram o campo antes do fim do jogo",
    "Laçi were deducted six points for crowd trouble":
        "Laçi com 6 pontos a menos, por confusão da torcida",
    "Pogradeci were deducted three points for crowd trouble":
        "Pogradeci com 3 pontos a menos, por confusão da torcida",
    "Ranked on head-to-head points (goal difference): Tirana 5 (+1), Teuta 5 (–1)":
        "Classificados pelos pontos no confronto direto (saldo de gols): Tirana 5 (+1), Teuta 5 (–1)",
    "Ranked on head-to-head points: Egnatia 6, Partizani 3":
        "Classificados pelos pontos no confronto direto: Egnatia 6, Partizani 3",
    "Shqiponja were withdrew before start of the final phase":
        "O Shqiponja desistiu antes do início da fase final",
    # Macedônia do Norte (mkd-1)
    "Vardar were deducted 3 points and fined 48,000 German marks for fielding a suspended player in the match "
    "against Sloga Jugomagnat in the 1st round":
        "3 pontos a menos e multa de 48.000 marcos alemães por escalar um jogador suspenso no jogo com o Sloga "
        "Jugomagnat na 1ª rodada",
    "Bregalnica Shtip were withdraw from First League after 18th round due to unknown reasons. Their matches "
    "from 14th round onwards were annulled":
        "saiu da 1ª divisão depois da 18ª rodada, por motivos desconhecidos; os jogos dele desde a 14ª rodada "
        "foram anulados",
    "Bregalnica Delchevo were deducted three points for not showing up for the match against Napredok in the 8th "
    "round":
        "3 pontos a menos por não ter ido ao jogo com o Napredok na 8ª rodada",
    "Cementarnica 55 were deducted three points for walking off at the match against Sileks in the 32nd round":
        "3 pontos a menos por abandonar o campo no jogo com o Sileks na 32ª rodada",
    "Horizont Turnovo were deducted three points for not showing up for the match against Metalurg in the 14th "
    "round":
        "3 pontos a menos por não ter ido ao jogo com o Metalurg na 14ª rodada",
    "Vardar were deducted three points for not showing up for the match against Metalurg in the 18th round":
        "3 pontos a menos por não ter ido ao jogo com o Metalurg na 18ª rodada",
    "Makedonija G.P. and Sloga Jugomagnat were suspended and expelled from Prva Liga for not appearing in two "
    "consecutive matches in the championship. Their matches from the 12th round onwards were expunged":
        "o Makedonija G.P. e o Sloga Jugomagnat foram suspensos e excluídos da Prva Liga por não irem a dois "
        "jogos seguidos; os jogos deles desde a 12ª rodada foram anulados",
    "Vardar were deducted three points for not showing up at the match against Turnovo in 4th round":
        "3 pontos a menos por não ter ido ao jogo com o Turnovo na 4ª rodada",
    "Shkëndija were deducted three points for leaving the pitch in the match against Teteks in the 19th round":
        "3 pontos a menos por abandonar o campo no jogo com o Teteks na 19ª rodada",
    "Gostivar were deducted 9 points due to the leaving of pitch at the 29th round match against Rabotnički. "
    "Later the club withdrew their participation. Since the club failed to appear for the second time in a row, "
    "a further nine points were deducted":
        "9 pontos a menos por abandonar o campo no jogo com o Rabotnički na 29ª rodada; depois, o clube "
        "abandonou o campeonato e, por não ir ao jogo pela segunda vez seguida, perdeu mais 9 pontos",
    "Voska Sport were deducted 9 points due to the leaving of pitch at the 28th round match against Vardar. "
    "Later the club withdrew their participation. Since the club failed to appear for the second time in a row, "
    "a further nine points were deducted":
        "9 pontos a menos por abandonar o campo no jogo com o Vardar na 28ª rodada; depois, o clube abandonou o "
        "campeonato e, por não ir ao jogo pela segunda vez seguida, perdeu mais 9 pontos",
    "Pobeda were suspended and expelled from Prva Liga. All their matches were expunged":
        "suspenso e excluído da Prva Liga; todos os jogos dele foram anulados",
    # Belarus (blr-1)
    "Dinamo Minsk placed above Gomel by better head-to-head record (1–0, 2–1)":
        "Dinamo Minsk à frente do Gomel pelo confronto direto (1-0 e 2-1)",
    "Winners of 2013–14 Belarusian Cup":
        "campeão da Copa da Bielorrússia de 2013/14",
    "Gomel placed above Shakhtyor Soligorsk by better head-to-head record (1–0, 1–0)":
        "Gomel à frente do Shakhtyor Soligorsk pelo confronto direto (1-0 e 1-0)",
    "Shakhtyor Soligorsk placed above Torpedo-BelAZ Zhodino by better head-to-head record (3 wins, 1 draw)":
        "Shakhtyor Soligorsk à frente do Torpedo-BelAZ Zhodino pelo confronto direto (3 vitórias e 1 empate)",
    "Head-to-head record; Naftan Novopolotsk–Neman Grodno 2–0, Neman Grodno–Naftan Novopolotsk 0–1":
        "confronto direto: Naftan Novopolotsk 2-0 Neman Grodno; Neman Grodno 0-1 Naftan Novopolotsk",
    "Head-to-head record; Granit Mikashevichi–Belshina Bobruisk 0–4, Belshina Bobruisk–Granit Mikashevichi 1–1":
        "confronto direto: Granit Mikashevichi 0-4 Belshina Bobruisk; Belshina Bobruisk 1-1 Granit Mikashevichi",
    "Slutsk was awarded a 3–0 win over BATE Borisov, which originally won 6-0. However the BFF canceled the "
    "decision of the Disciplinary Committee on October 12 following BATE appeal":
        "o Slutsk ganhou no tribunal o jogo com o BATE (6-0 para o BATE em campo), mas a federação anulou a "
        "decisão em 12/10, depois do recurso do BATE",
    "Krumkachy Minsk were excluded from the Premier League before the start of 2018 season after failing to "
    "provide necessary licensing documents and pay off the salary debts to the players. After a rejected appeal, "
    "the decision was made final on 19 March 2018":
        "excluído da 1ª divisão antes da temporada de 2018 por não entregar os documentos da licença e não pagar "
        "os salários dos jogadores; o recurso foi negado e a decisão ficou definitiva em 19/03/2018",
    "Torpedo Minsk folded after 15 games due to lack of funds. Their remaining matches were awarded to their "
    "opponents by 3-0":
        "desistiu depois de 15 jogos, por falta de dinheiro; os jogos restantes foram dados por 3-0 aos "
        "adversários",
    "Head-to-head goals scored: Energetik-BGU Minsk 3, Minsk 2":
        "gols no confronto direto: Energetik-BGU Minsk 3, Minsk 2",
    "Gorodeya withdrew from the league after the end of the season":
        "desistiu da liga depois da temporada",
    "Shakhtyor Soligorsk were deducted 35 points for match-fixing":
        "35 pontos a menos por manipulação de resultados",
    "Energetik-BGU Minsk were deducted 23 points for match-fixing":
        "23 pontos a menos por manipulação de resultados",
    "Belshina Bobruisk were deducted 11 points for match-fixing":
        "11 pontos a menos por manipulação de resultados",
    "After the season, Shakhtyor Soligorsk folded after being excluded due to financial issues":
        "depois da temporada, o Shakhtyor Soligorsk acabou, excluído por problemas financeiros",
    "Decision of the ABFF Control and Disciplinary and Ethics Committee dated 12.11.2025, football club "
    "\"Vitebsk\" was deprived of 3 tournament points in the Football Championship of the Republic of Belarus "
    "2025 among the top league teams":
        "3 pontos a menos, por decisão do Comitê Disciplinar e de Ética da federação de 12/11/2025",
    # Lituânia (ltu-1)
    "Atletas were docked 6 points at the start of the season due to irregularities in the licensing process":
        "Atletas: 6 pontos a menos no início da temporada por irregularidades no processo de licenciamento",
    "DFK Dainava started the season with 3 points deducted as the club had not met licensing criteria but were "
    "granted participation under the rule of exception":
        "DFK Dainava: começou a temporada com 3 pontos a menos por não cumprir os critérios de licenciamento, "
        "mas foi admitido pela regra de exceção",
    "Dainava were initially relegated, but were later readmitted by LFF":
        "Dainava: rebaixado de início, mas readmitido depois pela federação (LFF)",
    "FBK Kaunas were deducted six points before the start of the season because of outstanding debts to a former "
    "player":
        "FBK Kaunas: 6 pontos a menos antes do início da temporada por dívidas com um ex-jogador",
    "Head-to-head goal difference: Banga +1, Džiugas -1":
        "saldo de gols no confronto direto: Banga +1, Džiugas -1",
    "Jėgeriai were demoted to the lower league due to the regulations of LFF, as were a reserve team of FBK "
    "Kaunas":
        "Jėgeriai: rebaixado à divisão de baixo pelo regulamento da federação (LFF), por ser time reserva do FBK "
        "Kaunas",
    "Lokomotyvas were won the play-off, but later were withdrew from the league and dissolved":
        "Lokomotyvas: ganhou a barragem, mas depois saiu da liga e foi dissolvido",
    "Polonija were won the play-off, but were demoted to the lower league due to the regulations of LFF, as were "
    "a reserve team of Žalgiris":
        "Polonija: ganhou a barragem, mas foi rebaixado à divisão de baixo pelo regulamento da federação (LFF), "
        "por ser time reserva do Žalgiris",
    "SŪD: 3 pts, 1-1; ŽAL: 3 pts, 1–1":
        "confronto direto: Sūduva 3 pontos, 1-1; Žalgiris 3 pontos, 1-1",
    "ŽAL: 5 pts, 7–6; ATL: 5 pts, 6–7":
        "confronto direto: Žalgiris 5 pontos, 7-6; Atlantas 5 pontos, 6-7",
    "Žalgiris-2 were demoted to the lower league due to the regulations of LFF, as were a reserve team of "
    "Žalgiris":
        "Žalgiris-2: rebaixado à divisão de baixo pelo regulamento da federação (LFF), por ser time reserva do "
        "Žalgiris",
    # Gibraltar (gib-1)
    "Ranked by goal difference, head-to-head points: Mons Calpe 3, Europa FC 3.Head-to-head goal difference: "
    "Mons Calpe 0, Europa FC 0":
        "empate em pontos decidido pelo saldo de gols; confronto direto empatado (pontos: Mons Calpe 3, Europa "
        "3; saldo: Mons Calpe 0, Europa 0)",
    "Manchester 62 were deducted six points due to failure to comply with licensing requirements. A further six "
    "points were deducted on 6 February 2026":
        "12 pontos a menos por descumprir as regras de licenciamento (6 e mais 6 em 06/02/2026)",
    # Andorra (and-1)
    "FC Lusitanos were deducted 1 point due illegal lineup in match against UE Santa Coloma, compensated with 2 "
    "points":
        "FC Lusitanos: 1 ponto a menos por escalação irregular no jogo contra a UE Santa Coloma, que ganhou 2 "
        "pontos",
    "UE Engordany were deducted 3 points due illegal lineup in match against FC Encamp, compensated with 3 points":
        "UE Engordany: 3 pontos a menos por escalação irregular no jogo contra o FC Encamp, que ganhou 3 pontos",
    "Jenlai were deducted three points for failing to appear in a match against FC Santa Coloma":
        "Jenlai: 3 pontos a menos por não comparecer ao jogo contra o FC Santa Coloma",
    "FC Santa Coloma ahead on overall goal difference":
        "FC Santa Coloma à frente pelo saldo de gols geral",
    # Malta (mlt-1)
    "A decider was due to be played the following season but since St. George's did not form a team, Sliema were "
    "awarded a walk-over":
        "o desempate ficou para a temporada seguinte e foi dado ao Sliema por W.O., porque o St. George's não "
        "formou time",
    "St. George's and Sliema Wanderers finished equal on points, and a Championship tie-breaker to determine the "
    "winner was won by St. George's":
        "empatados em pontos com o Sliema Wanderers; o St. George's venceu o desempate pelo título",
    "1 bonus point awarded":
        "1 ponto de bônus",
    "1 point deducted":
        "1 ponto a menos",
    "2 bonus points awarded":
        "2 pontos de bônus",
    "A decider was due to be played but since Hibernians did not show, Sliema were awarded a walk-over":
        "o desempate foi dado ao Sliema por W.O., porque o Hibernians não apareceu",
    "Birkirkara and Hibernians finished equal on points, and a Championship play-off to determine the winner was "
    "won by Birkirkara":
        "empatados em pontos com o Hibernians; o Birkirkara venceu o desempate pelo título",
    "Deciding game":
        "jogo de desempate",
    "Floriana deducted 6 points":
        "6 pontos a menos",
    "Floriana won the sixth-place play-off against Marsa, played on 26 February 2002, 4–3 via a penalty "
    "shoot-out after the game had finished 0–0 after extra time":
        "o Floriana venceu o Marsa no desempate pelo 6º lugar (26/02/2002), 0-0 na prorrogação e 4-3 nos pênaltis",
    "Head-to-head goal difference: Naxxar Lions 1; Gżira United -1":
        "saldo no confronto direto: Naxxar Lions 1; Gżira United -1",
    "Marsaxlokk has 9 points deducted":
        "9 pontos a menos na tabela da 2ª fase: a metade dos pontos da 1ª fase (5) e a punição de 4 (RSSSF, "
        "malt2012.html: \"Marsaxlokk 4 points deducted\")",
    "Mosta were deducted five points for making illegal payments to a player registered as an amateur":
        "5 pontos a menos por pagamentos ilegais a um jogador registrado como amador",
    "Msida Saint-Joseph has 2 points deducted":
        "2 pontos a menos",
    "Msida Saint-Joseph were docked 10 points for failing to honour payments to their former coach and a number "
    "of former players":
        "10 pontos a menos por não pagar o ex-técnico e vários ex-jogadores",
    "Santa Lucia were originally relegated to 2022–23 Maltese Challenge League. On 16 June 2022 the Malta "
    "Football Association decide that they will play in the Premier League instead of Pembroke Athleta "
    "(originally Promoted) due to Financing Problems":
        "caiu em campo para a Challenge League de 2022/23, mas em 16/06/2022 a federação o manteve na Premier "
        "League no lugar do Pembroke Athleta (que tinha subido), por problemas financeiros deste",
    "Senglea Athletic and Tarxien Rainbows kept their place in the top-flight as relegations were scrapped for "
    "the league season":
        "o Senglea Athletic e o Tarxien Rainbows ficaram na 1ª divisão: o rebaixamento foi cancelado na temporada",
    "St. Andrews Relegated to the Third Division due to the refresh the team":
        "o St. Andrews foi para a 3ª divisão ao refazer o time",
    "The winners of the 2012–13 Maltese FA Trophy":
        "o campeão da Copa de Malta (FA Trophy) de 2012/13",
    "Valletta and Hibernians finished equal on points, and a championship play-off to determine the winner was "
    "won by Valletta":
        "empatados em pontos com o Hibernians; o Valletta venceu o desempate pelo título",
    "While Msida Saint-Joseph and Hamrun Spartans were relegated, they were returned to the Premier League in "
    "the wake of corruption scandals involving Vittoriosa Stars and Marsaxlokk":
        "o Msida Saint-Joseph e o Ħamrun Spartans caíram, mas voltaram à Premier League depois dos casos de "
        "corrupção do Vittoriosa Stars e do Marsaxlokk",
    "Ħamrun Spartans were banned from competing in European competitions for a match fixing case dating back to "
    "2013":
        "o Ħamrun Spartans foi impedido de jogar as copas europeias por um caso de manipulação de resultados de "
        "2013",
    # Estônia (est-1)
    "Viljandi stayed in the Meistriliiga as Pärnu JK withdrew from the 1992-93 Meistriliiga, changed their name "
    "to Viljandi Tulevik":
        "ficou na Meistriliiga porque o Pärnu JK desistiu da de 1992/93; mudou o nome para Viljandi Tulevik",
    "Sillamäe Kalev retained their Meistriliiga spot as Kohtla-Järve Keemik were disbanded after the season":
        "manteve a vaga na Meistriliiga porque o Kohtla-Järve Keemik foi dissolvido depois da temporada",
    "Champion was decided in a play-off match":
        "o título foi decidido num jogo de desempate",
    "Sillamäe Kalev withdrew after 18 matches. The remaining games were awarded to opponents with 0-0":
        "desistiu depois de 18 jogos; os jogos restantes foram dados aos adversários, com 0-0",
    "Club changed their name to Levadia Tallinn in 2004":
        "o clube passou a se chamar Levadia Tallinn em 2004",
    "Club changed their name to Levadia II Tallinn in 2004":
        "o clube passou a se chamar Levadia II Tallinn em 2004",
    "Levadia Maardu changed their name to Levadia Tallinn in 2004":
        "o Levadia Maardu passou a se chamar Levadia Tallinn em 2004",
    "Levadia Tallinn changed their name to Levadia II Tallinn in 2004":
        "o Levadia Tallinn passou a se chamar Levadia II Tallinn em 2004",
    "Relegation play-offs were not held as a league spot was vacated by the merger of FCI Tallinn and Levadia":
        "não houve a barragem de rebaixamento: uma vaga ficou livre com a fusão do FCI Tallinn e do Levadia",
    "Legion were deducted four points for failing to comply with club licensing procedures":
        "4 pontos a menos por não cumprir as regras de licenciamento de clubes",
    # Geórgia (geo-1)
    "Liakhvi Tskhinvali withdrew after Round 24 due to South Ossetia War":
        "o Liakhvi Tskhinvali desistiu depois da 24ª rodada, pela guerra da Ossétia do Sul",
    "Apparently withdrew due to War in Abkhazia":
        "desistiu, ao que parece, pela guerra da Abecásia",
    "Apparently withdrew":
        "desistiu, ao que parece",
    "Apparently withdrew due to Abkhazia status":
        "desistiu, ao que parece, pela situação da Abecásia",
    "Shevardeni were merged with Universiteti Tbilisi and from the following season played as TSU Tbilisi":
        "o Shevardeni fundiu-se com o Universiteti Tbilisi e, desde a temporada seguinte, jogou como TSU Tbilisi",
    "5 points deducted for fan violence; 2 points deducted later":
        "5 pontos a menos pela violência da torcida; depois, mais 2 pontos a menos",
    "WIT Georgia were docked 3 points for the Giorgi Chankotadze's assault on the referee in the round 10 match "
    "against Merani":
        "3 pontos a menos ao WIT Georgia pela agressão de Giorgi Chankotadze ao árbitro no jogo da 10ª rodada "
        "contra o Merani",
    "FC Tbilisi were previously called Dinamo-2 Tbilisi":
        "o FC Tbilisi se chamava Dinamo-2 Tbilisi",
    "FC Tbilisi was previously called Dinamo-2 Tbilisi":
        "o FC Tbilisi se chamava Dinamo-2 Tbilisi",
    "Merani were docked 3 points due to match fixing accusations for the match against Kolkheti":
        "3 pontos a menos ao Merani por suspeita de manipulação do jogo contra o Kolkheti",
    "Sioni were docked 3 points due to match fixing accusations for the match against Gorda":
        "3 pontos a menos ao Sioni por suspeita de manipulação do jogo contra o Gorda",
    "Head-to-head goal difference: Locomotive Tbilisi 6–5 (+1), Dila Gori 3–3 (0), Torpedo Kutaisi 4–5 (–1)":
        "saldo de gols no confronto direto: Locomotive Tbilisi 6–5 (+1), Dila Gori 3–3 (0), Torpedo Kutaisi 4–5 "
        "(–1)",
    "The championship was decided in a champions playoff":
        "o título foi decidido num jogo de desempate",
    "After the season, FC Tbilisi were merged with FC Rustavi and in the following season they were competed as "
    "Olimpi Rustavi":
        "depois da temporada, o FC Tbilisi fundiu-se com o FC Rustavi e, na temporada seguinte, jogou como "
        "Olimpi Rustavi",
    "Dinamo Sokhumi have like, a terrible financial situation. So, they were relegated to the lower divisions "
    "for bankruptcy":
        "o Dinamo Sokhumi, numa situação financeira muito ruim, foi rebaixado às divisões de baixo por falência",
    "Kolkheti-1913 Poti were originally staying up, but were relegated due to financial irregularities":
        "o Kolkheti-1913 Poti tinha escapado do rebaixamento, mas foi rebaixado por irregularidades financeiras",
    "Tskhinvali were relegated due to financial reasons despite winning the relegation playoffs":
        "o Tskhinvali foi rebaixado por razões financeiras, apesar de vencer a barragem",
    "Mglebi withdrew from the league. The club was merged with FC Baia Zugdidi":
        "o Mglebi desistiu da liga e fundiu-se com o FC Baia Zugdidi",
    "Meskheti withdrew from the league after the season concluded due to financial reasons. Therefore, Gagra and "
    "Spartaki Tskhinvali, who originally were to be demoted, were spared from relegation and play in the 2009–10 "
    "season of Umaglesi Liga":
        "o Meskheti desistiu da liga depois da temporada, por razões financeiras; com isso, o Gagra e o Spartaki "
        "Tskhinvali, que seriam rebaixados, ficaram na Umaglesi Liga de 2009/10",
    "Olimpi were docked 3 points due to the incidents that happened in the match against Zestaponi":
        "3 pontos a menos ao Olimpi pelos incidentes no jogo contra o Zestaponi",
    "Zestaponi were officially withdrawn from the league on 20 April 2015":
        "o Zestaponi foi retirado oficialmente da liga em 20/04/2015",
    "Shukura deducted 6 points due to violating the league's financial rules":
        "6 pontos a menos ao Shukura por violar as regras financeiras da liga",
    # Irlanda do Norte (nir-1)
    "After 33 games, clubs in the bottom half of the table at the split cannot climb into the top half, "
    "regardless of the number of points earned during matches 34–38":
        "depois de 33 rodadas, os 6 de baixo no split não podem passar os 6 de cima, quaisquer que sejam os "
        "pontos dos jogos 34 a 38",
    "After 33 games, clubs in the bottom half of the table at the split cannot climb into the top half, "
    "regardless of the results during matches 34–38":
        "depois de 33 rodadas, os 6 de baixo no split não podem passar os 6 de cima, quaisquer que sejam os "
        "resultados dos jogos 34 a 38",
    "Coleraine and Institute both fielded an ineligible player in the same match. The original 4–0 Coleraine win "
    "was voided with a 3–0 loss being recorded for both clubs, resulting in the final league table having two "
    "more losses than wins, and an overall goal difference of –6":
        "Coleraine e Institute escalaram um jogador irregular no mesmo jogo: a vitória de 4-0 do Coleraine foi "
        "anulada e o jogo contou como derrota de 0-3 para os dois (por isso a tabela tem duas derrotas a mais "
        "que vitórias e saldo total de -6)",
    "Portadown were deducted 12 points for a player registration breach":
        "12 pontos a menos por irregularidade no registro de jogadores",
    "The promotion/relegation play-off was cancelled due to the COVID-19 pandemic in Northern Ireland. "
    "Warrenpoint Town were reprieved from relegation":
        "a barragem de acesso e rebaixamento foi cancelada pela pandemia de covid-19 na Irlanda do Norte, e o "
        "Warrenpoint Town escapou do rebaixamento",
    # Montenegro (mne-1)
    "Sutjeska were docked 3 points for not playing match against Zeta in the 13th round":
        "3 pontos a menos ao Sutjeska por não ter jogado contra o Zeta na 13ª rodada",
    "Zeta were docked a total of 10 points over two separate incidents during the season.First, they were docked "
    "9 points because of their decision to field reserve players in their match against Mogren.Furthermore, they "
    "were docked one more point due to an incident in their match against Sutjeska. The referee refused to enter "
    "the pitch before the start of the match due to alleged verbal threats by Radojica Božović, Zeta's chairman, "
    "about Zeta must having to win in that match. Božović was also punished with a lifetime ban on performing "
    "any functions within competitions overseen by the Football Association of Montenegro (FSCG)":
        "10 pontos a menos ao Zeta por dois casos na temporada: 9 por ter escalado os reservas no jogo com o "
        "Mogren e 1 pelo jogo com o Sutjeska, em que o árbitro se recusou a entrar em campo por supostas ameaças "
        "do presidente do Zeta, Radojica Božović (banido para sempre das competições da federação montenegrina)",
    "Mornar were docked 1 point because they used ineligible player in the match against Kom":
        "1 ponto a menos ao Mornar por ter escalado um jogador irregular no jogo com o Kom",
    "Berane was deducted one point due to not appearing in the game of the 18th round, against Dečić":
        "1 ponto a menos ao Berane por não ter comparecido ao jogo da 18ª rodada, contra o Dečić",
    "Grbalj were deducted three points by FAM":
        "3 pontos a menos ao Grbalj, pela federação montenegrina",
    "Mogren were deducted three points by FAM":
        "3 pontos a menos ao Mogren, pela federação montenegrina",
    "Although they were lost the relegation play-offs, Mornar were saved from the relegation due to the "
    "withdrawal of Čelik":
        "o Mornar perdeu a barragem, mas ficou na 1ª divisão com a desistência do Čelik",
    "Zeta were deducted a total of six points for two separate disciplinary breaches":
        "6 pontos a menos ao Zeta, por duas infrações disciplinares",
    "Zeta were deducted 2 points for leaving the pitch in the round 9th match. This was later reduced to 1 point":
        "2 pontos a menos ao Zeta por ter deixado o campo no jogo da 9ª rodada, depois reduzidos a 1",
    "Head to head points :Petrovac 6, Dečić 3":
        "pontos no confronto direto: Petrovac 6, Dečić 3",
    "Head to head points : Mladost Donja Gorica 7, Arsenal Tivat 4":
        "pontos no confronto direto: Mladost Donja Gorica 7, Arsenal Tivat 4",
    # País de Gales (wal-1)
    "Mold Alexandra were docked three points for entering administration":
        "3 pontos a menos por entrar em administração judicial",
    "Inter Cardiff deducted one point for not fulfilling a fixture":
        "1 ponto a menos por não cumprir um jogo",
    "Conwy United deducted three points for not fulfilling a fixture":
        "3 pontos a menos por não cumprir um jogo",
    "Afan Lido deducted three points for fielding a suspended player":
        "3 pontos a menos por escalar um jogador suspenso",
    "Newtown deducted five points for fielding ineligible player":
        "5 pontos a menos por escalar jogador irregular",
    "Cwmbran Town deducted 13 points for fielding two ineligible players":
        "13 pontos a menos por escalar dois jogadores irregulares",
    "Cardiff Grange Quins deducted one point":
        "1 ponto a menos",
    "Porthmadog deducted 3 points":
        "3 pontos a menos",
    "Caernarfon Town were docked 3 points for fielding an ineligible player on 16 August 2008":
        "3 pontos a menos por escalar jogador irregular em 16/08/2008",
    "Aberystwyth Town deducted 1 point for fielding ineligible player":
        "1 ponto a menos por escalar jogador irregular",
    "Newtown deducted 3 points for fielding ineligible players":
        "3 pontos a menos por escalar jogadores irregulares",
    "Gap Connah's Quay deducted one point for fielding ineligible player":
        "1 ponto a menos por escalar jogador irregular",
    "Airbus UK Broughton were deducted one point over a registration of a player":
        "1 ponto a menos pelo registro de um jogador",
    "Aberystwyth Town were deducted three points for fielding a player under a yellow card suspension":
        "3 pontos a menos por escalar um jogador suspenso por cartões amarelos",
    "Carmarthen Town were deducted 3 points after fielding an ineligible player":
        "3 pontos a menos por escalar jogador irregular",
    "Connah's Quay Nomads were deducted 18 points for fielding an ineligible player in six matches":
        "18 pontos a menos por escalar jogador irregular em seis jogos",
    "Penybont were deducted six points for fielding ineligible players against Airbus UK Broughton on 3 January "
    "2023 and Cardiff Metropolitan University on 17 February 2023":
        "6 pontos a menos por escalar jogadores irregulares contra o Airbus UK Broughton em 03/01/2023 e o "
        "Cardiff Metropolitan University em 17/02/2023",
    "Airbus UK Broughton were deducted six points for fielding ineligible players against Caernarfon Town on 2 "
    "September 2022 and Pontypridd United on 11 February 2023":
        "6 pontos a menos por escalar jogadores irregulares contra o Caernarfon Town em 02/09/2022 e o "
        "Pontypridd United em 11/02/2023",
    "Cardiff Metropolitan University were deducted three points for fielding an ineligible player against Bala "
    "Town on 3 February 2024":
        "3 pontos a menos por escalar jogador irregular contra o Bala Town em 03/02/2024",
    "Penybont were deducted six points for fielding ineligible players":
        "6 pontos a menos por escalar jogadores irregulares",
    "Pontypridd United were deducted nine points for failing to pay players on time, failing to comply with "
    "contractual player obligations, failing to register players correctly, and fielding ineligible players":
        "9 pontos a menos por atrasar o pagamento dos jogadores, descumprir obrigações contratuais com eles, "
        "registrá-los de forma irregular e escalar jogadores irregulares",
    # San Marino (smr-1)
    "J/D 3–0 PEN; PEN 2–0 J/D":
        "confronto direto: Juvenes/Dogana 3-0 Pennarossa e Pennarossa 2-0 Juvenes/Dogana",
    "La Florita were deducted 5 points due to administrative irregularities":
        "5 pontos a menos à La Fiorita por irregularidades administrativas",
    "Murata were deducted 9 points due to administrative irregularities":
        "9 pontos a menos ao Murata por irregularidades administrativas",
    # URSS (urs-1)
    "1 point deducted (8 draw limit)":
        "1 ponto a menos (limite de 8 empates)",
    "1 point deducted (10 draw limit)":
        "1 ponto a menos (limite de 10 empates)",
    "2 points deducted (8 draw limit)":
        "2 pontos a menos (limite de 8 empates)",
    "2 points deducted (10 draw limit)":
        "2 pontos a menos (limite de 10 empates)",
    "3 points deducted (8 draw limit)":
        "3 pontos a menos (limite de 8 empates)",
    "3 points deducted (10 draw limit)":
        "3 pontos a menos (limite de 10 empates)",
    "4 points deducted (8 draw limit)":
        "4 pontos a menos (limite de 8 empates)",
    "4 points deducted (10 draw limit)":
        "4 pontos a menos (limite de 10 empates)",
    "5 points deducted (8 draw limit)":
        "5 pontos a menos (limite de 8 empates)",
    "6 points deducted (8 draw limit)":
        "6 pontos a menos (limite de 8 empates)",
    "1 point deducted (10 draw limited)":
        "1 ponto a menos (limite de 10 empates)",
    "2 points deducted (10 draw limited)":
        "2 pontos a menos (limite de 10 empates)",
    "No draw limit for Spartak M and Dinamo Mn":
        "sem limite de empates para o Spartak Moscou e o Dinamo Minsk",
    "Stalinets Leningrad merged with Zenit in 1939":
        "o Stalinets Leningrad se juntou ao Zenit em 1939",
    "CDKA Moscow was relegated to the Group B (second tier) for the next season, however, soon after playing "
    "only three games in the 1937 season, the team was returned to the top tier for the next 1937 season":
        "o CDKA caiu para o Grupo B, mas voltou ao Grupo A depois de 3 jogos da temporada de 1937",
    "Lokomoyiv Moscow beat Dinamo Tbilisi in the Cup final 2:0. The first Soviet Cup edition took place exactly "
    "between the spring and the fall parts of 1936 seasons":
        "o Lokomotiv venceu o Dinamo Tbilisi por 2-0 na final da Copa; a primeira Copa da URSS foi jogada entre "
        "a primavera e o outono de 1936",
    "Admiralteets Leningrad were disbanded after the season and they were replaced by Dynamo Leningrad":
        "o Admiralteyets Leningrad foi dissolvido depois da temporada e o Dinamo Leningrad ficou com a vaga",
    "Krylia Sovetov Kuybyshev were relegated because they were a worst ranked team from Russia":
        "o Krylia Sovetov caiu por ser o pior colocado entre os clubes da Rússia",
    "Trud Voronezh were relegated because they were a worst ranked team from Russia":
        "o Trud Voronezh caiu por ser o pior colocado entre os clubes da Rússia",
    "Shakhtyor Stalino played a relegation play-out match because they were a worst ranked team from Ukraine":
        "o Shakhtyor Stalino jogou a barragem de rebaixamento por ser o pior colocado entre os clubes da Ucrânia",
    "Pakhtakor Tashkent avoided relegation as it received a three-year guarantee of no relegation after the 1979 "
    "airplane crash":
        "o Pakhtakor não caiu: tinha a garantia de 3 anos sem rebaixamento depois do acidente aéreo de 1979",
    "Head-to-head goals ratio: Zaria advantage":
        "média de gols no confronto direto: vantagem do Zorya",
    "Dinamo Minsk wins head-to-head against Torpedo":
        "o Dinamo Minsk fica à frente do Torpedo pelo confronto direto",
    "Zenit had more head-to-head points than CSKA":
        "o Zenit fica à frente do CSKA pelos pontos no confronto direto",
    "Neftchi had more head-to-head points than Dynamo Moscow":
        "o Neftçi fica à frente do Dynamo Moscou pelos pontos no confronto direto",
    "Metallurg received more head-to-head points against Pakhtakor":
        "o Metalurh fica à frente do Pakhtakor pelos pontos no confronto direto",
    "Metallist placed last in total wins tie-breaker to Metallurg and Pakhtakor":
        "o Metalist fica atrás do Metalurh e do Pakhtakor pelo número de vitórias",
}



def traduzir(texto: str | None) -> str | None:
    if not texto:
        return None
    t = re.sub(r"\s+", " ", texto).strip()
    chave = t.rstrip(".")
    if chave in MANUAL:
        return MANUAL[chave]
    for regex, f in REGRAS:
        m = regex.match(t)
        if m:
            r = f(m)
            if re.search(r"\b(the|on|ahead|is|are|were|was|points|and|of)\b", r):   # sobrou inglês: vai para MANUAL
                raise KeyError(t)
            return r
    if EUROPA.search(t):
        return None
    raise KeyError(t)
