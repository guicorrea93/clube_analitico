"""Correções e explicações da coleta da 1ª divisão de São Vicente e Granadinas, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) ou que vêm de outra fonte, e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha"). "obs_extra" vai para a observação do jogo.
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
- POSICOES_OUTRAS_FONTES: posições (e pontos) de outra fonte na edição sem tabela: temporada -> [(pos, nome, J, pts, fonte)].
- ORDEM_MANUAL: ordem final de outra fonte (ou da D-02) que a tabela da página não dá: temporada -> ([clubes], nota).
- FONTE_CLASSIFICACAO: fonte de uma linha da classificação: (temporada, clube) -> texto.
- NUM_CLUBES: número de clubes da edição quando a fonte diz mais do que os jogos mostram: temporada -> (n, motivo).
"""
from __future__ import annotations

import re as _re
import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parent.parent / "comum-concacaf"))
import rsssf_concacaf as _rc  # noqa: E402

_sys.path.insert(0, str(_Path(__file__).resolve().parent))
from clubes_vin import clube  # noqa: E402
import outras_fontes as _of  # noqa: E402

# 2004/05 (D-143): os jogos do 1º turno do System 3 que a stvin03 também traz (com as datas um ano antes: a "System 3 National
# League 2003/04" da página é a liga de nov/2004 a fev/2005). Na grade da stvin06 o jogo fica uma vez só, com a data da
# stvin03 (ano + 1); o Samba 1-0 Buccament Bay Warriors (06/11/2004, a abertura) tem a data da stvin04
_DATAS_2004 = {
    frozenset(("System 3", "Hotspurs (São Vicente)")): ("2004-11-07", "stvin03:145"),
    frozenset(("System 3", "Rose Place")): ("2004-11-14", "stvin03:147"),
    frozenset(("System 3", "Buccament Bay Warriors")): ("2005-01-20", "stvin03:149"),
    frozenset(("System 3", "Prospect United")): ("2005-01-23", "stvin03:151"),
    frozenset(("System 3", "Hope International")): ("2005-01-26", "stvin03:153"),
    frozenset(("System 3", "Samba")): ("2005-01-28", "stvin03:155"),
    frozenset(("System 3", "Stingers")): ("2005-02-01", "stvin03:157"),
    frozenset(("Samba", "Buccament Bay Warriors")): ("2004-11-06", "stvin04:16"),
}


def _grade_2004() -> list[dict]:
    """2004/05: a "Cross-Table (first half season only)" da página stvin06 (linhas 18 a 26) é a grade dos resultados do 1º
    turno, com cada jogo duas vezes (na linha de cada clube, do lado dele) e "F" no lado de quem perdeu por W.O. ("3-F").
    Vale a metade de cima da grade (o clube da linha antes do da coluna), sem o mando (a página não diz); a data só nos jogos
    que a stvin03 e a stvin04 também trazem (_DATAS_2004). O System 3 x sub-20 ("F" para os dois: não jogado no 1º turno)
    fica de fora: foi jogado depois (1-1, a stvin03, linha 159, que entra pelo trecho)."""
    ls = _rc.texto(_Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "vin-1" / "rsssf" / "stvin06.html")
    linhas = []
    for l in ls[18:27]:
        m = _re.match(r"^\s*\d+\.(\S.*?)\s{2,}(\S.*)$", l)
        linhas.append((m.group(1).strip(), _re.findall(r"xxx|F-\d|\d-F|\d-\d|\bF\b", m.group(2))))
    saida = []
    for i, (casa, cels) in enumerate(linhas):
        assert len(cels) == len(linhas), (casa, cels)
        for k in range(i + 1, len(linhas)):
            c, fora = cels[k], linhas[k][0]
            x = {"mandante": clube(casa, 2004), "visitante": clube(fora, 2004), "data": None, "fonte_id": f"rsssf:stvin06:{18 + i}",
                 "obs": "grade de resultados do 1º turno (Cross-Table): mando não informado"}
            dt = _DATAS_2004.get(frozenset((x["mandante"], x["visitante"])))
            if dt:
                x["data"] = dt[0]
                x["fonte_id"] += f" rsssf:{dt[1]}"
                x["obs"] += (f"; data da stvin04" if dt[1].startswith("stvin04") else
                             "; data da lista dos jogos do System 3 (stvin03), com o ano corrigido (D-143)")
            if c == "F":   # "F" nos dois lados (System 3 x Under-20): não jogado no 1º turno; o jogo de depois vem da stvin03
                assert {x["mandante"], x["visitante"]} == {"System 3", "SVG Under-20"}, x
                continue
            elif "F" in c:   # "3-F": o da linha venceu por W.O.; "F-3": o da coluna
                saida.append({**x, "gm": None, "gv": None, "esp": "wo_m" if c.endswith("F") else "wo_v",
                              "obs": x["obs"] + f"; W.O. (\"{c}\" na grade)"})
            else:
                a, b = (int(v) for v in c.split("-"))
                saida.append({**x, "gm": a, "gv": b})
    return saida


# 2014/15 (D-144): os grupos da fase de zonas (Searchlight de 12/09/2014: o K&R Strikers, que o ogol não tem, no A; o
# Predators, "North Leeward FC" no ogol, no B)
_GRUPOS_2014 = {"A": {"Camdonia Chelsea", "Layou FC", "Parkside Rollers", "BESCO Pastures", "Prospect United", "Richmond Hill",
                      "Sion Hill", "K&R Strikers"},
                "B": {"Avenues United", "Bequia United", "Hope International", "Jebelle", "North Leeward Predators", "SV United",
                      "System 3", "Jugglers"}}

EXTRAS: dict[str, list[dict]] = {
    # 2003/04 (D-143): a final da 2004 Guinness National Club Championship (Searchlight de 07/05/2004, "Samba snuffs out Nemwil
    # Hope": Samba 1-0, gol de Bevan Burgin aos 15 min, em Victoria Park, na sexta 30/04/2004)
    "2003/04": [{"mandante": "Samba", "visitante": "Hope International", "gm": 1, "gv": 0, "fase": "Final", "data": "2004-04-30",
                 "estadio": "Victoria Park", "cidade": "Kingstown", "gols": [("Samba", "Bevan Burgin", 15, "normal")],
                 "fonte": "Searchlight", "fonte_id": "searchlight:2004-05-07 (https://www.searchlight.vc/sports/2004/05/07/samba-snuffs-out-nemwil-hope/)",
                 "obs": "final em campo neutro (Victoria Park); a stvin03 traz o jogo sem placar (\"Nemwill Hope - Samba\")"}],
    "2004/05": _grade_2004(),
    # 2013/14: o jogo da 5ª rodada do Super 8 que a página traz sem placar ("Camdonia Chelsea - Layou", 17/01/2014); o
    # Searchlight de 21/01/2014: "Campdonia Chelsea finished fourth with 12 points, as they laced Layou 8-2 on Friday night"
    "2013/14": [{"mandante": "Camdonia Chelsea", "visitante": "Layou FC", "gm": 8, "gv": 2, "fase": "Fase final", "rodada": 5,
                 "data": "2014-01-17", "fonte": "Searchlight",
                 "fonte_id": "searchlight:2014-01-21 (https://www.searchlight.vc/sports/2014/01/21/pastures-take-premier-division-football-title-avenues-dethroned) rsssf:stvin2014:140",
                 "obs": "placar do Searchlight (21/01/2014); a página traz o jogo sem placar"}],
    "2014/15": _of.jogos_ogol(78880, 2014, "2014-11-01", _GRUPOS_2014),
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2009/10: espaço duplo no nome ("Digicel Jebelle  FC"): o "FC" virava o visitante
    ("stvin2010", 112): ("Digicel Jebelle  FC", "Digicel Jebelle FC", "espaço duplo no nome"),
    # 2004/05 (D-143): o 2º "[Feb 5]" da lista do System 3 (o 3-0 no Rose Place, depois do jogo de 26/02) está fora de ordem e
    # repete a data do jogo com a sub-20: fica sem data
    ("stvin03", 174): ("[Feb 5]", "[date unknown]", "data fora de ordem, repetida do jogo de cima (VIN1-001)"),
    # 2024/25: a nota do SV United x Avenues United continua à direita dos dois jogos de baixo (VIN1-010)
    ("stvin2025", 71): ("[awarded 0-3; originally 4-2,", "[awarded 0-3; originally 4-2, SV United fielded ineligible player]",
                        "nota de três linhas, à direita dos jogos de baixo"),
    ("stvin2025", 72): ("Hope International       SV United fielded ineligible", "Hope International",
                        "o fim da nota do jogo de cima"),
    ("stvin2025", 73): ("[Jan 10]                                             player]", "[Jan 10]", "o fim da nota do jogo de cima"),
}
_SEM_MANDO = "mando não informado (a página dá só a lista dos jogos do System 3)"
CORRIGE: dict[tuple[str, str], dict] = {
    # 2004/05 (D-143): os 7 jogos do 1º turno do System 3 que a grade da stvin06 também tem (mesmo par e placar): ficam só na
    # grade, com a data daqui
    **{("2004/05", f"stvin03:{n}"): {"descartar": True, "motivo": "jogo repetido na grade do 1º turno (stvin06), que fica com a "
                                                                    "data desta lista (D-143)"}
       for n in (145, 147, 149, 151, 153, 155, 157)},
    # os outros 9 (o 1-1 com a sub-20, adiado do 1º turno, e os 8 do 2º turno): sem mando
    **{("2004/05", f"stvin03:{n}"): {"obs_extra": _SEM_MANDO, "motivo": "lista dos jogos do System 3: mando não informado"}
       for n in (161, 163, 165, 167, 169, 171, 173, 175)},
    ("2004/05", "stvin03:159"): {"obs_extra": _SEM_MANDO + "; jogo do 1º turno (a grade da stvin06 dá \"F\" para os dois: não "
                                              "tinha sido jogado na metade do campeonato)",
                                 "motivo": "jogo adiado do 1º turno; mando não informado"},
    # 2013/14: "Jebelle l-w Avenues United" (19/01/2014): o Searchlight de 21/01/2014 dá o placar ("Avenues ... strolled past
    # Je Belle 3-nil"; VIN1-004)
    ("2013/14", "stvin2014:143"): {"gm": 0, "gv": 3, "esp": "",
                                   "obs_extra": "placar do Searchlight (21/01/2014); a página diz só que o Avenues United venceu",
                                   "motivo": "placar do Searchlight de 21/01/2014 (a página dá só o vencedor)"},
    # 2013/14: o replay "[Jan 12?]" fica sem data (data com interrogação, regra comum), com a data provável na observação
    ("2013/14", "stvin2014:116"): {"obs_extra": "data provável 12/01/2014 (a página dá \"[Jan 12?]\")",
                                   "motivo": "data com interrogação na página (VIN1-011)"},
    # 1998/99: "Semifinals (?)" (VIN1-012)
    **{("1998/99", f"stvin98:{n}"): {"obs_extra": "a página chama a fase de \"Semifinals (?)\" (não tem certeza)",
                                     "motivo": "fase com interrogação na página"} for n in (15, 16)},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2010/11", "stvin2011:46"): "tabela dos resultados conhecidos (1 ou 2 jogos por clube): não é a classificação",
}
EXPLICACOES: dict[str, list[str]] = {
    "1998/99": ["o \"Hairoun Club Championship\": as semifinais (\"Semifinals (?)\" na página), a final e a classificação final "
                "(só a ordem dos 5 primeiros)"],
    "2003/04": ["D-143 (VIN1-001): a 2004 Guinness National Club Championship, só com a final (Searchlight); campeão Samba, vice "
                "Hope International; a lista da RSSSF dá 2003/04 ao Hope International por causa da \"System 3 National League "
                "2003/04\" da stvin03, que é a National League de 2004/05 (as datas da página estão um ano antes)"],
    "2004/05": ["D-143 (VIN1-001): a 1ª National League (Premiership, nov/2004 a fev/2005); os jogos do 1º turno saem da grade de "
                "resultados da stvin06 (\"Cross-Table (first half season only)\"), com cada jogo uma vez e sem o mando; \"F\" "
                "na grade = W.O.; os jogos do 2º turno são só os do System 3 (a lista da stvin03, com o ano corrigido: 2004/05, "
                "não 2003/04), sem o mando; os 7 jogos da lista que repetem a grade ficam só na grade, com a data da lista; o "
                "1-1 do System 3 com a sub-20 (05/02/2005) é o jogo do 1º turno que a grade dá como não jogado; o 3-0 no Rose "
                "Place fica sem data (a página repete o \"[Feb 5]\" fora de ordem); a classificação é a tabela final da "
                "stvin06; a lista da RSSSF dá o título de 2004/05 ao Samba (o campeão de 2004, edição 2003/04)"],
    "2007/08": ["campeonato abandonado (\"apparently abandoned\"): parte dos jogos e a tabela da página, sem campeão; os jogos "
                "preliminares (\"probably not part of league\") ficam de fora"],
    "2010/11": ["a página tem parte dos jogos e uma tabela só dos resultados conhecidos (fora da classificação); a seleção "
                "sub-20 do país jogou (a página não sabe se valia para a tabela); a classificação tem só o campeão e as "
                "posições do Searchlight de 12/04/2011 (4º System 3, 5º Jebelle, 8º BESCO Pastures; VIN1-006); sem artilheiro "
                "(10 jogos de 66: a contagem não é a da liga; VIN1-007)"],
    "2012": ["vice BESCO Pastures e 3º Layou FC pelo Searchlight de 21/12/2012 (VIN1-006); o rebaixado (Carib Warriors, pela "
             "stvin2014) só na nota da edição, porque é uma fonte só"],
    "2013/14": ["fase de zonas (Zone A e B, tabelas da página) e Super 8 (parte dos jogos; a página não tem a tabela final): "
                "campeão BESCO Pastures; a classificação vai pela fase alcançada e, no Super 8, pela ordem final do Searchlight "
                "de 21/01/2014 (2º Avenues United, 3º System 3, 4º Camdonia Chelsea) e pela tabela do Super 8 da página com os "
                "jogos de 17 e 19/01 (5º Jebelle, 6º Layou FC, 7º Hope International, 8º Prospect United; o Hope x Prospect de "
                "17/01 não tem resultado conhecido) (D-02, VIN1-004); os números são os da fase de zonas; o Camdonia Chelsea "
                "8-2 Layou FC (17/01) e o placar do Jebelle 0-3 Avenues United (19/01) são do Searchlight"],
    "2014/15": ["D-144 (VIN1-005): os 77 jogos do ogol (49 da fase de zonas e os 28 do Super 8); a classificação vai pela fase "
                "alcançada (D-02): o Super 8 pelos pontos do Super 8 (Hope International 21, Camdonia Chelsea 18, System 3 15), "
                "depois os eliminados nas zonas pelos pontos; o K&R Strikers (grupo A, sem jogos no ogol) fica fora; os 4 "
                "rebaixados que o Searchlight anuncia não têm nome"],
    "2016": ["a \"Final Table\" só tem os 4 primeiros (13 jogos); os outros entram com os números da tabela de abril e na ordem "
             "final do Searchlight de 29/04/2016 (5º Jebelle, 6º Sion Hill, 7º Avenues United, 8º BESCO Pastures, 9º Greggs, "
             "10º SV United; VIN1-003)"],
    "2018/19": ["a página tem 128 dos 132 jogos e gols que não fecham com a tabela: a classificação é a tabela final; o Camdonia "
                "Chelsea x Bequia United de 09/03/2019 (\"drw\" nos \"Moved Matches\") entra como empate sem placar (VIN1-008)"],
    "2020/21": ["campeonato abandonado depois de 4 rodadas (pandemia de covid-19), sem campeão"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}

_SL_2012 = "Searchlight de 21/12/2012 (https://www.searchlight.vc/sports/2012/12/21/avenues-3peats-ncc-premier-division-football-title)"
_SL_2011 = "Searchlight de 12/04/2011 (https://www.searchlight.vc/sports/2011/04/12/avenues-takes-premier-division-football-title-again/)"
POSICOES_OUTRAS_FONTES: dict[str, list[tuple[int, str, int | None, int | None, str]]] = {
    "2012": [(1, "Avenues United", None, 16, f"lista de campeões da RSSSF (stvinchamp.html); pontos: {_SL_2012}"),
             (2, "BESCO Pastures", None, 16, f"{_SL_2012}: empatado em pontos com o campeão, perdeu pelo saldo"),
             (3, "Layou FC", 8, 15, _SL_2012)],
    "2010/11": [(1, "Avenues United", 11, 29, f"lista de campeões da RSSSF (stvinchamp.html); jogos e pontos: {_SL_2011}"),
                (4, "System 3", None, 20, _SL_2011), (5, "Jebelle", None, None, _SL_2011),
                (8, "BESCO Pastures", None, 12, _SL_2011)],
}
ORDEM_MANUAL: dict[str, tuple[list[str], str]] = {
    "2016": (["System 3", "Bequia United", "Hope International", "Camdonia Chelsea", "Jebelle", "Sion Hill", "Avenues United",
              "BESCO Pastures", "Greggs", "SV United", "Jugglers", "Prospect United", "Parkside Rollers", "Doves"],
             "posição pela ordem final do Searchlight de 29/04/2016 (os números são os da tabela de abril da página)"),
    "2013/14": (["BESCO Pastures", "Avenues United", "System 3", "Camdonia Chelsea", "Jebelle", "Layou FC", "Hope International",
                 "Prospect United", "K&R Strikers", "Sion Hill", "Bequia United", "Jugglers", "Parkside Rollers", "Pride and Joy",
                 "North Leeward Predators"],
                "posição pelo Super 8 (D-02): 2º a 4º pelo Searchlight de 21/01/2014, 5º a 8º pela tabela do Super 8 da página "
                "com os jogos de 17 e 19/01 (os números são os da fase de zonas)"),
}
FONTE_CLASSIFICACAO: dict[tuple[str, str], str] = {
    ("2003/04", "Samba"): "Searchlight de 07/05/2004 (campeão: a final de 30/04/2004; a lista da RSSSF dá o título ao Hope "
                          "International, D-143)",
    ("2003/04", "Hope International"): "Searchlight de 07/05/2004 (o vice: o perdedor da final de 30/04/2004)",
}
NUM_CLUBES: dict[str, tuple[int, str]] = {
    # RC5-154: a edição tem só a final no pacote (os 2 finalistas); o campeonato teve 28 clubes
    "2003/04": (28, "28 clubes na 2004 Guinness National Club Championship (Searchlight de 30/04 e 07/05/2004, D-143); o "
                    "pacote tem só a final"),
    "2010/11": (12, "\"12-team table\" (Searchlight de 12/04/2011)"),
    "2014/15": (16, "16 clubes em 2 grupos de 8 (Searchlight de 12/09/2014); o ogol não tem o K&R Strikers"),
}
