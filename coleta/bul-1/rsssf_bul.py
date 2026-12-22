"""Leitor da página bulghist.html da RSSSF (Bulgária, 1923 a 2009): o mata-mata do Campeonato Estatal e do Campeonato da
República (1924/25 a 1947/48).

secao(txt, t): o texto da temporada (o bloco que começa na linha "1929/30", às vezes com espaço antes: " 1933/34"; a
última vez que ela aparece: a primeira é o índice do topo).
mata(txt, t): os confrontos, fase a fase, na ordem da página:
    Round 1                                                    (fase; também "Round 2 (1/4 finals)", "Final")
    Note: The teams shown in first place were hosts in the first legs.     (desta fase em diante: ida e volta)
    Vladislav (Varna) - Slava (Yambol)                       7:1
    Slavia (Sofia) - Botev (Plovdiv)                         2:1 aet
    Tsar Krum (Byala Slatina) - Levski (Plovdiv)             0:0; 2:2; 1:1, 2:3 aet *   (ida, volta, 3º jogo: 1:1 no
                                                                                          tempo normal, 2:3 na prorrogação)
    FK 13 (Sofia) - Vladislav (Varna)                        3:0 awd; 3:0 awd *         (dado fora de campo)
    Slavia (Sofia) - Vladislav (Varna)                       npd *                      (não disputado)
    Botev (Plovdiv)                                          bye                        (passou sem jogo)
    [21 Sep 1941] - 1st leg                                                             (data do jogo da linha seguinte)
  Os placares são do ponto de vista do primeiro time da linha (a Wikipédia confirma: "Napredak - ZhSK 1:3; 2:1" é 3-4 no
  total). As notas "* - ..." da fase vão para o confronto com a mesma marca; "[some sources give 5:0]", também.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

MESES = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
PLACAR = re.compile(r"^(\d+):(\d+)(?:\s*,\s*(\d+):(\d+))?\s*(aet|awd|annulled)?$")
# (o nome termina na cidade entre parênteses; o placar às vezes encosta nele: "Angel Kanchev-Levski (Ruse) 0:2")
JOGO = re.compile(r"^(\S.*?\))\s+-\s+(\S.*?\))\s+((?:\d|npd|ppd)\S*.*?)\s*$")
BYE = re.compile(r"^(\S.*?\))\s+bye\s*$")
DATA = re.compile(r"^\[(\d{1,2}) ([A-Za-z]{3})\w* (\d{4})\](?:\s*-\s*(\d)(?:st|nd|rd|th) leg)?")


def texto(arq: Path) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))).replace("\r", "")


def secao(txt: str, t: str) -> str:
    ks = list(re.finditer(rf"(?m)^[ \t]*{re.escape(t)}[ \t]*$", txt))
    if not ks:
        return ""
    i = ks[-1].end()
    prox = re.search(r"(?m)^[ \t]*\d{4}(?:/\d{2})?[ \t]*$", txt[i:])
    return txt[i:i + prox.start()] if prox else txt[i:]


def _placar(s: str) -> dict | None:
    """'2:1', '2:1 aet', '1:1, 2:3 aet', '3:0 awd', '1:0 annulled', 'npd', 'ppd' -> {gm, gv, aet, awd, npd, anulado,
    normal} ('npd': não disputado; 'ppd': adiado, o jogo vem depois noutra linha)."""
    s = s.strip()
    if s in ("npd", "ppd"):
        return {"gm": None, "gv": None, "aet": False, "awd": False, "npd": True, "anulado": False, "normal": None}
    m = PLACAR.match(s)
    if not m:
        return None
    a, b = int(m.group(1)), int(m.group(2))
    if m.group(3):   # "1:1, 2:3 aet": o tempo normal e o placar depois da prorrogação
        return {"gm": int(m.group(3)), "gv": int(m.group(4)), "aet": True, "awd": False, "npd": False, "anulado": False,
                "normal": (a, b)}
    return {"gm": a, "gv": b, "aet": m.group(5) == "aet", "awd": m.group(5) == "awd", "npd": False,
            "anulado": m.group(5) == "annulled", "normal": None}


def mata(txt: str, t: str) -> list[dict]:
    """[{fase, ordem_fase, ida_volta, nm, nv, jogos: [placar + data, perna], marca, nota, notas, bye}]."""
    res, fase, k_fase, ida_volta, datas, local = [], None, 0, False, [], None
    rodape: dict[tuple[int, str], str] = {}
    sec = secao(txt, t)
    linhas = sec.split("\n")
    i = 0
    while i < len(linhas):
        s = linhas[i].rstrip()
        e = s.strip()
        i += 1
        if re.match(r"^(Round \d+(?: \(1/\d+ finals?\))?|Final|Semifinals?|Quarterfinals?)\s*$", e):
            fase, k_fase, datas = e, k_fase + 1, []
            continue
        if fase is None or not e:
            continue
        if e.startswith("Note:") and "first legs" in e:
            ida_volta = True
            continue
        m = re.match(r"^(\*+)\s+-\s+(.*)$", e)
        if m:   # nota de rodapé da fase: até a linha em branco
            partes = [m.group(2)]
            while i < len(linhas) and linhas[i].strip() and not re.match(r"^\*+\s+-", linhas[i].strip()):
                partes.append(linhas[i].strip())
                i += 1
            rodape[(k_fase, m.group(1))] = re.sub(r"\s+", " ", " ".join(partes)).strip()
            continue
        m = re.match(r"^(?:replay )?in ([A-Z][\w ]+?):$|^replay:$", e)
        if m:   # "replay in Pavlikeni:", "in Sofia:": o local do jogo da linha seguinte
            local = m.group(1)
            continue
        d = DATA.match(e)
        if d:
            datas.append((f"{d.group(3)}-{MESES[d.group(2).lower()]:02d}-{int(d.group(1)):02d}", d.group(4)))
            continue
        b = BYE.match(s.strip())
        if b:
            res.append({"fase": fase, "ordem_fase": k_fase, "ida_volta": False, "nm": b.group(1), "nv": None, "jogos": [],
                        "marca": None, "nota": None, "bye": True})
            continue
        m = JOGO.match(s.strip())
        if not m or " - " not in s:
            continue
        resto = m.group(3)
        nota = None
        n = re.search(r"\s*\[(.*?)\]\s*$", resto)
        if n:
            nota, resto = n.group(1), resto[:n.start()]
        marca = None
        n = re.search(r"\s*(\*+(?:/\*+)*)\s*$", resto)
        if n:
            marca, resto = n.group(1), resto[:n.start()]
        jogos = [_placar(p) for p in resto.split(";")]
        if any(j is None for j in jogos):
            raise SystemExit(f"{t}: placar da RSSSF que o leitor não entende: {s.strip()!r}")
        if datas:   # a data vale para a linha seguinte (a final: uma linha por jogo)
            jogos[0]["data"], jogos[0]["perna_rs"] = datas.pop(0)
        if local:
            jogos[0]["local"], local = local, None
        res.append({"fase": fase, "ordem_fase": k_fase, "ida_volta": ida_volta and fase != "Final", "nm": m.group(1).strip(),
                    "nv": m.group(2).strip(), "jogos": jogos, "marca": marca, "nota": nota, "bye": False})
    for x in res:
        x["notas"] = [rodape[(x["ordem_fase"], k)] for k in (x["marca"] or "").split("/") if (x["ordem_fase"], k) in rodape]
    return res


def detalhes(txt: str, t: str) -> str:
    """O texto de antes dos participantes ("Change", "Competition system"), para o relatório."""
    sec = secao(txt, t)
    return re.sub(r"\s+", " ", sec.split("Participants", 1)[0]).strip()
