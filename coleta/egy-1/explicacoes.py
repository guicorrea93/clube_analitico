"""Correções e explicações da coleta da 1ª divisão egípcia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha" ou "ogol:<id>").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

_CRUZADA = "egy63: tabela cruzada (cada par jogou uma vez, sem data; a ordem é a da tabela, linha x coluna)"
EXTRAS: dict[str, list[dict]] = {
    # 1962/63: os desempates vêm em tabela cruzada, que o leitor não lê; com estes jogos, as tabelas dos dois desempates fecham
    "1962/63": [{"mandante": m, "visitante": v, "gm": a, "gv": b, "fase": f, "fonte_id": _CRUZADA}
                for m, v, a, b, f in [
                    ("Ismaily", "Tersana", 0, 1, "Desempate do grupo B"), ("Ismaily", "Zamalek", 0, 1, "Desempate do grupo B"),
                    ("Tersana", "Zamalek", 0, 1, "Desempate do grupo B"),
                    ("Al-Ahly", "Qanah", 1, 1, "Fase final"), ("Al-Ahly", "Tersana", 0, 2, "Fase final"),
                    ("Al-Ahly", "Zamalek", 1, 1, "Fase final"), ("Qanah", "Tersana", 1, 2, "Fase final"),
                    ("Qanah", "Zamalek", 1, 2, "Fase final"), ("Tersana", "Zamalek", 3, 3, "Fase final")]],
    # jogos do turno que faltam no calendário do ogol (a base destes anos); o placar sai da diferença entre a tabela da
    # RSSSF e a soma dos jogos, que fecha com os dois clubes; sem data
    "1990/91": [{"mandante": "Al-Ahly", "visitante": "Ismaily", "gm": 1, "gv": 0, "fase": "",
                 "fonte_id": "egy91: tabela final e a lista de resultados do Ismaily (\"2 losses: Ahly, Tersana\")",
                 "obs": "jogo do turno que falta no ogol (o Ismaily x Al-Ahly da 24ª rodada foi 1-1); o placar 1-0 sai da tabela"}],
    "2011/12": [{"mandante": "Al-Masry", "visitante": "Al-Ahly", "gm": 3, "gv": 1, "fase": "", "data": "2012-02-01", "rodada": 17,
                 "fonte_id": "egy2012: tabela no abandono (a Wikipédia traz a mesma)",
                 "obs": "o jogo da tragédia do estádio de Port Said (74 mortos, depois do apito final); o ogol o marca como "
                        "anulado, mas a tabela no abandono conta o 3-1"}],
    "1993/94": [{"mandante": "Al-Ahly", "visitante": "Ismaily", "gm": 1, "gv": 1, "fase": "",
                 "fonte_id": "egy94: tabela final",
                 "obs": "jogo do returno que falta no ogol (o da 6ª rodada também foi 1-1); o placar sai da tabela"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("egy94", 27): ("13.Marrekh       26  2 14  9", "13.Marrekh       26  3 14  9",
                    "a linha soma 25 jogos e não era lida; com 3 vitórias fecha os 26 jogos e os 20 pontos (2 por vitória "
                    "em 1993/94), como os jogos do ogol e a tabela da Wikipédia em inglês (a fr diz 2-14-10, que dá 18 "
                    "pontos) (EGY1-003)"),
}
# 2010/11 (só o ogol tem os jogos): oito jogos em que a Wikipédia en (matriz de resultados) e o transfermarkt concordam
# entre si e não com o ogol (EGY1-008, revisão de 03/12); o placar do ogol fica na observação
_W2011 = "a Wikipédia en (matriz de resultados) e o transfermarkt dão {}; o ogol dá {}"


def _c2011(ogol: str, certo: str, m: str | None = None, v: str | None = None) -> dict:
    gm, gv = (int(x) for x in certo.split("-"))
    c = {"gm": gm, "gv": gv, "nota": _W2011.format(f"{m + ' ' if m else ''}{certo}{' ' + v if v else ''}", ogol),
         "motivo": _W2011.format(certo, ogol)}
    if m:
        c.update({"m": m, "v": v})
    return c


CORRIGE: dict[tuple[str, str], dict] = {
    ("2010/11", "ogol:1277607"): _c2011("Wadi Degla 0-1 Haras El-Hodoud (mando trocado)", "1-0", "Haras El-Hodoud", "Wadi Degla"),
    ("2010/11", "ogol:1277727"): _c2011("Haras El-Hodoud 5-0 Wadi Degla (mando trocado)", "0-5", "Wadi Degla", "Haras El-Hodoud"),
    ("2010/11", "ogol:1277621"): _c2011("2-0", "2-1"),
    ("2010/11", "ogol:1277678"): _c2011("2-1", "3-1"),
    ("2010/11", "ogol:1277675"): _c2011("1-0", "1-1"),
    ("2010/11", "ogol:1277699"): _c2011("1-2", "0-2"),
    # rodada 17: o ogol troca os visitantes dos dois jogos (Wadi Degla x Al-Mokawloon e El-Entag x Misr Lel Makkasa, que já
    # tinham sido jogados no 1º turno)
    ("2010/11", "ogol:1277662"): _c2011("Wadi Degla 1-1 Al-Mokawloon Al-Arab", "1-1", "Wadi Degla", "Misr Lel Makkasa"),
    ("2010/11", "ogol:1277660"): _c2011("El-Entag El-Harby 1-1 Misr Lel Makkasa", "1-1", "El-Entag El-Harby", "Al-Mokawloon Al-Arab"),
    # 2000/01: a página põe o mesmo mandante na ida e na volta; o ogol e o transfermarkt dão a ida com o mando invertido
    # (EGY1-008, reconferência de 10/12). O Al-Ittihad x Sohag: o ogol não tem o jogo, mas o transfermarkt guardado pela
    # revisão (data/cache/revisao/AFA/tm_EGY1_2000.html, rodada 3) dá o Sohag em casa, e a página põe o Al-Ittihad em casa
    # nos dois turnos (impossível em turno e returno)
    ("2000/01", "egy01:36"): {"m": "El-Qanah", "v": "Al-Mokawloon Al-Arab", "gm": 0, "gv": 1,
                              "nota": "a RSSSF dá Al-Mokawloon Al-Arab 1-0 El-Qanah (o mesmo mando da volta, 24/12)",
                              "motivo": "mando invertido: o ogol (El Qanah 0-1 El Mokawloon, 15/09/2000) e o transfermarkt "
                                        "dão o El-Qanah em casa na ida (EGY1-008)"},
    ("2000/01", "egy01:71"): {"m": "Dina Farms", "v": "Al-Masry", "gm": 0, "gv": 1,
                              "nota": "a RSSSF dá Al-Masry 1-0 Dina Farms (o mesmo mando da volta, 18/01/2001)",
                              "motivo": "mando invertido: o ogol (Dina Farms 0-1 Al-Masry, 27/09/2000) e o transfermarkt dão "
                                        "o Dina Farms em casa na ida (EGY1-008)"},
    ("2000/01", "egy01:69"): {"m": "Sohag", "v": "Al-Ittihad de Alexandria", "gm": 0, "gv": 1,
                              "nota": "a RSSSF dá Al-Ittihad de Alexandria 1-0 Sohag (o mesmo mando da volta, 3-1 em "
                                      "18/01/2001)",
                              "motivo": "mando invertido: o transfermarkt (rodada 3: 'SH Sohag 0:1 Ittihad Alex', 27/09/2000, "
                                        "no mesmo bloco de 'Dina Farms 0:1 El Masry') dá o Sohag em casa na ida; a página "
                                        "põe o Al-Ittihad em casa nos dois turnos (EGY1-008)"},
    # 2018/19: o último jogo da rodada 34 ("[Jul 28] Ahly 1-0 Zamalek", depois de "[Jun 3]") é de 2019; o acerto de ano pela
    # janela o punha em 2018-07-28, antes da 1ª rodada (2018-07-31) (EGY1-001, reconferência de 16/12)
    ("2018/19", "egy2019:599"): {"data": "2019-07-28",
                                 "motivo": "Al-Ahly 1-0 Zamalek da rodada 34 é de 28/07/2019 (a página: 'Round 34 ... [Jun 3] "
                                           "... [Jul 28] Ahly 1-0 Zamalek'); o acerto de ano pela janela dava 2018-07-28, "
                                           "antes da 1ª rodada (EGY1-001)"},
    ("1948/49", "egy49:43"): {"data": None, "motivo": "desempate do 2º lugar sem data na página (a data lida era a da "
                                                      "rodada de cima)"},
    ("2023/24", "egy2024:479"): {"descartar": True, "motivo": "Pyramids x Smouha (28/6/2025) foi interrompido aos 50' com 1-1 "
                                                              "(incêndio no estádio) e completado em 2/7: fica só a linha da "
                                                              "continuação, com o placar final"},
    ("2023/24", "egy2024:485"): {"nota": "interrompido aos 50' com 1-1 em 28/6/2025 (incêndio no estádio); os 40 minutos que "
                                         "faltavam foram jogados em 2/7/2025",
                                 "motivo": "a página escreve o jogo em duas linhas (interrupção e continuação)"},
    # 2011/12 (abandonada em 1/2/2012): o ogol põe 0-0 em jogos que não aconteceram; a tabela no abandono (RSSSF e
    # Wikipédia, iguais) não os conta, e sem eles as linhas dos clubes fecham
    ("2011/12", "ogol:6940584"): {"descartar": True, "motivo": "Ismaily 0-0 Ghazl El-Mahalla (6/3/2012): jogo adiado da "
                                                               "10ª rodada, marcado depois do abandono; nunca foi jogado"},
    ("2011/12", "ogol:6940585"): {"descartar": True, "motivo": "Al-Ahly 0-0 Wadi Degla (6/3/2012): jogo adiado da 10ª "
                                                               "rodada, marcado depois do abandono; nunca foi jogado"},
    ("2011/12", "ogol:6940640"): {"esp": "abd", "motivo": "Zamalek x Ismaily (1/2/2012): interrompido (o ogol traz 0-0); "
                                                          "a tabela no abandono não o conta"},
    ("2011/12", "ogol:6940586"): {"descartar": True, "motivo": "Al-Masry 0-0 Petrojet (30/12/2011): a tabela no abandono não "
                                                               "conta este jogo (adiado); sem ele, os dois clubes fecham"},
    ("2011/12", "ogol:6940587"): {"descartar": True, "motivo": "Zamalek 0-0 Haras El-Hodoud (30/12/2011): a tabela no abandono "
                                                               "não conta este jogo (adiado); sem ele, os dois clubes fecham"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2000/01": ["três jogos da ida em que a página repete o mandante da volta (Al-Mokawloon x El-Qanah, Al-Masry x Dina "
                "Farms, Al-Ittihad de Alexandria x Sohag) entram com o mando invertido: o transfermarkt (e o ogol, nos dois "
                "primeiros) dá o outro clube em casa; o placar da RSSSF fica na observação (EGY1-008)"],
    "1992/93": ["a tabela da RSSSF dá 26 jogos a El-Merreikh e El-Minya, com uma derrota a mais para cada um (e 5 gols "
                "sofridos a mais para o Merreikh); o ogol e a tabela da Wikipédia dão 25 jogos aos dois. O jogo entre eles "
                "não aparece em nenhuma fonte de jogos (provavelmente decidido fora de campo, com derrota para os dois). A "
                "classificação usa os números dos jogos; faltam 1 dos 182 jogos esperados pela tabela da RSSSF"],
    "1974/75": ["a tabela da RSSSF troca os números de Plastic e Suez (12º e 13º, os dois com 28 pontos); o ogol e a tabela "
                "da Wikipédia dão a cada um os seus. A classificação usa os números dos jogos"],
}
