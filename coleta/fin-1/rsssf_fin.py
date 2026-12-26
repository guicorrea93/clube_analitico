"""Leitor da RSSSF para a Finlândia (tablesf): a lista de tabelas de 1930 a 2019, com as semifinais e as finais da era de
copa (finhist.html), e as páginas de temporada (fin93.html ... fin09.html, fin2010.html ... fin2025.html).

finhist.html, uma seção por título ("Premier Division (Mestaruussarja) 1930", "..., Preliminary Stage", "..., Championship
Group", "Finnish Championship 1908, Final Rounds", "SPL Internal Premier Division (Mestaruussarja) 1945, Group A"): as
tabelas sem a posição ("HIFK Helsinki   7   5   2   0   22 -   7   12", o bônus entre parênteses no fim), os desempates
("Championship replay: HIFK Helsinki - TPS Turku  4-1", "Replay for 10th place: ..."), os jogos de mata-mata sob
"SEMIFINALS", "FINAL", "QUARTERFINALS", "MATCHES FOR THIRD PLACE" ("Unitas Helsinki - HJK Helsinki    2-2, replay 7-4",
"... walk-over", "1-1, 4-5 pen.", "3-3 aet., 6-5 pen.") e as notas. As seções "Premier Division/Division One ...,
Promotion/Relegation ..." (barragens com a 2ª divisão) ficam marcadas como "fora".

Páginas de temporada: a tabela ("Final Table:", " 1.Haka Valkeakoski    27 13  9  5  46-31  48  Champions") e os jogos
rodada a rodada ("Round 1 [May 2-4]", "Haka Valkeakoski    1-1  FinnPa Helsinki", a data do jogo remarcado no fim, "[May
6]"), com os autores dos gols na linha de baixo ("  [Lehkosuo 29, 57; Koskela 47]", de 1999 a 2006). A leitura para na
primeira seção que não é da 1ª divisão (a barragem, a copa, a 2ª divisão, os artilheiros).

Uso como biblioteca:
  texto(arq) -> texto sem HTML
  hist(arq) -> {temporada: [{"titulo", "fase", "grupo", "linhas", "replays", "mata", "notas", "fora"}]}
  jogos(texto, ano) -> [{"rodada", "data", "m", "v", "gm", "gv", "nota", "secao", "gols_txt", "awd"}]
  tabelas(texto) -> [[linha, ...], ...] (as tabelas da 1ª divisão)
  autores(txt, gm, gv) -> (gols do mandante, gols do visitante) ou None
"""
from __future__ import annotations

import html
import re
from datetime import date
from pathlib import Path

NOMES_MES = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november",
             "december"]


def texto(arq: Path) -> str:
    b = arq.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\x96", "-").replace("–", "-")


def mes_de(palavra: str) -> int | None:
    p = palavra.lower().rstrip(".")
    for i, n in enumerate(NOMES_MES, 1):
        if p in (n, n[:3]) or (i == 9 and p == "sept"):
            return i
    return None


def data_valida(a: int, m: int, d: int) -> str | None:
    try:
        return date(a, m, d).isoformat()
    except ValueError:
        return None


# ------------------------------------------------------------------ finhist.html
CAB = re.compile(r"^(Premier Division[^\n]*?|Finnish Championship[^\n]*?|SPL Internal[^\n]*?)\s((?:19|20)\d\d(?:/(?:19|20)\d\d)?)"
                 r"(?:,\s*(.*?))?\s*$")
LINHA_HIST = re.compile(r"^(\S.*?)\s*\*?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)(?:\s+\((\d+)\))?\s*\*?\s*$")
# "A - B   2-2, replay 7-4"; "A - B   0-0, replays 0-0 and 4-0"; "A - B   1-1, 4-5 pen."; "A - B   3-3 aet., 6-5 pen."
JOGO_HIST = re.compile(r"^(\S.*?\S)\s+-\s+(\S.*?\S)\s{2,}(\d+)-(\d+)(\s*aet\.?)?(?:,\s*(\d+)-(\d+)\s*pen\.?)?"
                       r"(?:,\s*replays?\s+(\d+)-(\d+)(?:\s+and\s+(\d+)-(\d+))?)?\s*$")
WO_HIST = re.compile(r"^(\S.*?\S)\s+-\s+(\S.*?\S)\s{2,}walk-?over\s*$", re.I)
REPLAY = re.compile(r"^(Championship replay|Relegation replay|SPL internal championship replay|"
                    r"Replay for (\d+)(?:st|nd|rd|th) place)\s*:\s*"
                    r"(\S.*?\S)\s+-\s+(\S.*?\S)\s+(\d+)-(\d+)(\s*aet\.?)?(?:,\s*(\d+)-(\d+)\s*pen\.?)?\s*$", re.I)
FASE_MATA = {"QUARTERFINALS": "Quartas de final", "SEMIFINALS": "Semifinal", "FINAL": "Final", "FINALS": "Final",
             "MATCHES FOR THIRD PLACE": "Disputa do 3º lugar", "MATCH FOR THIRD PLACE": "Disputa do 3º lugar"}


def _temporada(rot: str) -> str:
    """"1930" -> "1930"; "1940/1941" -> "1941" (a liga 1940/41 deu o título de 1941); "1945/1946" -> "1946"."""
    return rot[-4:]


def hist(arq: Path) -> dict[str, list[dict]]:
    t = texto(arq)
    t = t.split("About this document")[0]
    res: dict[str, list[dict]] = {}
    sec = None
    fase_mata = None
    for l in t.split("\n"):
        s = l.rstrip()
        m = CAB.match(s)
        if m:
            titulo = s.strip()
            rot = m.group(2)
            fora = bool(re.search(r"Division (?:Two|One)|Promotion/Relegation", titulo)) or (
                titulo.startswith("SPL Internal") and rot == "1947/1948")
            sec = {"titulo": titulo, "rotulo": rot, "sufixo": (m.group(3) or "").strip(), "linhas": [], "separadores": [],
                   "replays": [], "mata": [], "notas": [], "fora": fora}
            res.setdefault(_temporada(rot), []).append(sec)
            fase_mata = None
            continue
        if sec is None:
            continue
        st = s.strip()
        if not st:
            continue
        if re.match(r"^-{10,}$", st):
            sec["separadores"].append(len(sec["linhas"]))
            continue
        if st.upper() in FASE_MATA:
            fase_mata = FASE_MATA[st.upper()]
            continue
        mr = REPLAY.match(st)
        if mr:
            sec["replays"].append({"tipo": mr.group(1), "lugar": int(mr.group(2)) if mr.group(2) else None,
                                   "a": mr.group(3), "b": mr.group(4), "gm": int(mr.group(5)), "gv": int(mr.group(6)),
                                   "aet": bool(mr.group(7)),
                                   "pen": (int(mr.group(8)), int(mr.group(9))) if mr.group(8) else None})
            continue
        ml = LINHA_HIST.match(s)
        if ml and not fase_mata:
            nome, j, v, e, d, gp, gc, p, b = ml.groups()
            if sec["linhas"] and (sec["notas"] or sec["replays"]) and sec.get("_n_notas") != len(sec["notas"]):
                # (uma tabela depois das notas: outra tabela da seção, como as campanhas anuladas de 1943/44)
                sec.setdefault("outras", []).append([])
            alvo = sec["outras"][-1] if sec.get("outras") else sec["linhas"]
            sec["_n_notas"] = len(sec["notas"])
            alvo.append({"posicao": len(alvo) + 1, "nome": nome.strip().rstrip("*").strip(),
                                  "jogos": int(j), "vitorias": int(v), "empates": int(e), "derrotas": int(d),
                                  "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(p),
                                  "bonus": int(b) if b else 0})
            continue
        # (a final sem o título "FINAL": "SPL Internal Championship Final 1945"; o jogo extra "Replay: A - B  5-1" de 1946)
        fase_j = fase_mata or ("Final" if re.search(r"(?i)championship final|^finnish championship 1946$", sec["titulo"])
                               else None)
        extra = bool(re.match(r"(?i)^replay\s*:", st))
        st = re.sub(r"(?i)^replay\s*:\s*", "", st)
        mw = WO_HIST.match(st)
        if mw and fase_j:
            sec["mata"].append({"fase": fase_j, "a": mw.group(1), "b": mw.group(2), "placares": [], "wo": True})
            continue
        mj = JOGO_HIST.match(re.sub(r"\s+aet\.?$", " aet.", st))
        if mj and fase_j:
            pls = [(int(mj.group(3)), int(mj.group(4)))]
            for k in (8, 10):
                if mj.group(k):
                    pls.append((int(mj.group(k)), int(mj.group(k + 1))))
            sec["mata"].append({"fase": fase_j, "a": mj.group(1), "b": mj.group(2), "placares": pls,
                                "aet": bool(mj.group(5)), "extra": extra,
                                "pen": (int(mj.group(6)), int(mj.group(7))) if mj.group(6) else None, "wo": False})
            continue
        sec["notas"].append(st)
    return res


# ------------------------------------------------------------------ páginas de temporada
JOGO = re.compile(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*\]?|\(.*\))?\s*$")
AWD = re.compile(r"^(\S.*?)\s+awd\s+(\S.*?)\s*(\[.*)$")
# o fim da 1ª divisão na página: a barragem, a copa, a 2ª divisão, os artilheiros, os campeões, a vaga europeia
FIM_LIGA = re.compile(r"(?i)^\s*(premier division/division one|promotion/relegation|(?:suomen |finland |finnish )?cup\b|"
                      r"suomen cup|finland cup|finland league cup|liigacup|league cup|ykkönen|ykkösliiga|kakkonen|"
                      r"second level|third level|division one|topscorers?|top ?scorers|goal ?scorers|all goal scorers|"
                      r"champions\b|europa league playoff|conference league playoff|list of champions|promoted:)")
DATA = re.compile(r"^\[([A-Za-z]+)\.?\s+(\d{1,2})(?:\s*-\s*(?:[A-Za-z]+\.?\s+)?\d{1,2})?(?:\s*,\s*([^\]\d][^\]]*))?\]\s*$")


def _data(txt: str, ano: int) -> tuple[str | None, str | None]:
    """"[Jun 12]" ou "[Aug 31, Hietalahti]" -> ("1998-06-12", None); "[May 2-4]" (a rodada de vários dias) -> o 1º dia, que
    não é a data de cada jogo: devolve None."""
    s = txt.strip()
    if re.match(r"^\[[A-Za-z]+\.?\s+\d{1,2}\s*-\s*", s):   # (a rodada em vários dias: sem a data do jogo)
        return None, None
    m = DATA.match(s)
    if not m or not mes_de(m.group(1)):
        return None, None
    return data_valida(ano, mes_de(m.group(1)), int(m.group(2))), (m.group(3) or "").strip() or None


def intervalo(txt: str | None, ano: int) -> tuple[str, str] | None:
    """D-228 (Guilherme, 25/12/2026): a rodada em vários dias ("[May 2-4]", "[May 30-Jun 1]") -> ("1998-05-02",
    "1998-05-04"); os jogos dela ficam sem data, com "data entre ... (a página dá só o intervalo)". None se não for um
    intervalo (de 1 a 31 dias)."""
    m = re.match(r"^\[([A-Za-z]+)\.?\s+(\d{1,2})\s*-\s*(?:([A-Za-z]+)\.?\s+)?(\d{1,2})\]\s*$", (txt or "").strip())
    if not m or not mes_de(m.group(1)) or (m.group(3) and not mes_de(m.group(3))):
        return None
    a = data_valida(ano, mes_de(m.group(1)), int(m.group(2)))
    b = data_valida(ano, mes_de(m.group(3) or m.group(1)), int(m.group(4)))
    if not a or not b or not 1 <= (date.fromisoformat(b) - date.fromisoformat(a)).days <= 31:
        return None
    return a, b


LIGA_SEC = re.compile(r"(?i)^(regular stage|playoff stage|championship playoff|relegation playoff|championship group|"
                      r"relegation group|preliminary stage|extra round \d+|first stage|moved matches)")


def jogos(t: str, ano: int) -> list[dict]:
    res, rodada, data, secao = [], None, None, "liga"
    iv = None   # (o intervalo de dias da rodada, D-228)
    em_rodadas = False
    for l in t.split("\n"):
        s = l.strip()
        if not s:
            continue
        if em_rodadas and FIM_LIGA.match(s) and not l[0].isspace():
            break
        mx = LIGA_SEC.match(s)
        if mx and not l[0].isspace() and not re.search(r"\d\s*-\s*\d", s):
            secao = "liga" if not re.search(r"(?i)group|playoff|extra", s) else re.sub(r"\s*\[.*$", "", s).strip()
            if re.match(r"(?i)extra round", s):   # (2006: as "Extra Round 1 a 3" são rodadas da liga)
                rodada = None
                mb = re.search(r"\[.*\]", s)
                data = _data(mb.group(0), ano)[0] if mb else None
                iv = intervalo(mb.group(0), ano) if mb else None
                em_rodadas = True
            continue
        m = re.match(r"(?i)^round\s+(\d+)\b\s*(\[.*\])?", s)
        if m and not l[0].isspace():
            rodada, em_rodadas = int(m.group(1)), True
            data = _data(m.group(2), ano)[0] if m.group(2) else None
            iv = intervalo(m.group(2), ano) if m.group(2) else None
            continue
        d_, _ = _data(s, ano) if s.startswith("[") else (None, None)
        if not l[0].isspace() and s.startswith("[") and (d_ or DATA.match(s) or re.match(r"^\[[A-Za-z]+\.?\s+\d", s)):
            data, iv = d_, (None if d_ else intervalo(s, ano))
            continue
        if not em_rodadas:
            continue
        if res and (l[0].isspace() or s.startswith("[")) and (s.startswith("[") or (res[-1].get("gols_txt") and
                                                                                    "]" not in res[-1]["gols_txt"])):
            if not JOGO.match(s) or s.startswith("["):
                res[-1]["gols_txt"] = ((res[-1].get("gols_txt") or "") + " " + s).strip()   # autores do jogo de cima
                continue
        if re.match(r"^\s*\d+\.", l) or re.match(r"(?i)^(bye|other teams|no match)", s):
            continue
        if re.search(r"\sabd\s", s):
            continue
        awd = None
        ma = AWD.match(s)
        if ma:
            pl = re.search(r"(?i)awarded (\d+)-(\d+)", ma.group(3))
            if not pl:
                continue
            awd = ma.group(3).strip("[] ")
            s = f"{ma.group(1)}  {pl.group(1)}-{pl.group(2)}  {ma.group(2)}"
        m = JOGO.match(s)
        if not m or l[0].isspace() and not awd:
            continue
        nota = (m.group(5) or "").strip() or None
        data_j, iv_j = data, iv
        if nota and nota.startswith("["):   # (a data do jogo remarcado: "[May 6]")
            dj, _ = _data(nota, ano)
            if dj:
                data_j, iv_j, nota = dj, None, None
        res.append({"rodada": rodada, "data": data_j, "intervalo": None if data_j else iv_j, "m": m.group(1).strip(),
                    "v": m.group(4).strip(),
                    "gm": int(m.group(2)), "gv": int(m.group(3)), "nota": awd or (nota.strip("[]() ") if nota else None),
                    "secao": secao, "gols_txt": None, "awd": bool(awd)})
    return res


LINHA_TAB = re.compile(r"^\s*(\d+)\.\s*([^\W\d].*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)(.*)$")


def tabelas(t: str) -> list[list[dict]]:
    """As tabelas da 1ª divisão ("Table:", "Final Table:"), até a primeira seção de fora (a barragem, a copa, a 2ª
    divisão); a mesma tabela repetida (no começo e no fim da página) fica uma vez só."""
    corpo, comecou = [], False
    for l in t.split("\n"):
        if re.match(r"(?i)^\s*(round\s+\d+|(final\s+)?table\s*:)", l):
            comecou = True
        if comecou and FIM_LIGA.match(l) and not l[:1].isspace():
            break
        corpo.append(l)
    partes = re.split(r"(?im)^\s*(?:final\s+)?tables?\b[^\n]*:\s*$", "\n".join(corpo))
    res = []
    for p in partes[1:]:
        linhas = []
        for l in p.split("\n"):
            m = LINHA_TAB.match(l)
            if not m:
                if linhas and l.strip() and not re.match(r"^\s*[-=\s]+$", l) and not l[:1].isspace():
                    break
                continue
            pos, nome, j, v, e, d, gp, gc, pts, resto = m.groups()
            if linhas and int(pos) < linhas[-1]["posicao"]:
                break
            linhas.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v), "empates": int(e),
                           "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(pts),
                           "resto": resto.strip()})
        if linhas and not any([(x["nome"], x["pontos"]) for x in linhas] == [(y["nome"], y["pontos"]) for y in r]
                              for r in res):
            res.append(linhas)
    return res


def autores(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Lehkosuo 29, 57, Turpeinen 71; Koskela 47]" -> (gols do mandante, gols do visitante), cada gol (jogador, minuto,
    acréscimo, tipo); antes do ";", os do mandante. Sem ";", de quem marcou (o outro fez 0). None se a conta não fecha."""
    corpo = re.sub(r"^\[|\]\s*$", "", (txt or "").strip()).strip()
    corpo = re.sub(r"\s+", " ", corpo)
    if not corpo or "]" in corpo or "[" in corpo:
        return None
    lados = [x.strip() for x in corpo.split(";")]
    if len(lados) == 1:
        if gm and gv:
            return None
        lados = [lados[0], ""] if gm else ["", lados[0]]
    if len(lados) != 2:
        return None
    res = []
    for lado in lados:
        gols, nome = [], None
        for tok in [x.strip() for x in lado.split(",") if x.strip()]:
            mo = re.match(r"(?i)^(og|o\.g\.|own goal)\s*(\d+)?(?:\+(\d+))?'?$", tok)
            if mo:   # gol contra sem o nome ("own goal 4")
                gols.append((None, int(mo.group(2)) if mo.group(2) else None, int(mo.group(3)) if mo.group(3) else None,
                             "contra"))
                continue
            mm = re.match(r"^([^\d()]+?)\s*\((\d)\)$", tok)
            if mm:
                gols += [(mm.group(1).strip(), None, None, "normal")] * int(mm.group(2))
                nome = mm.group(1).strip()
                continue
            m = re.match(r"^(.*?)\s*(\d+)(?:\+(\d*))?\s*'?\s*(pen|p|og|o\.g\.)?\.?$", tok, re.I)
            if not m:
                mp = re.match(r"^([^\d\[\]()]+?)(pen|og)?$", tok)
                if not mp:
                    return None
                tipo = {"pen": "penalti", "og": "contra"}.get(mp.group(2) or "", "normal")
                gols.append((mp.group(1).strip(), None, None, tipo))
                nome = mp.group(1).strip()
                continue
            if m.group(1):
                nome = m.group(1).strip()
            if not nome or re.search(r"\d", nome):
                return None
            tipo = {"pen": "penalti", "p": "penalti", "og": "contra", "o.g.": "contra"}.get((m.group(4) or "").lower(), "normal")
            gols.append((nome, int(m.group(2)), int(m.group(3)) if m.group(3) else None, tipo))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return res[0], res[1]
