"""Leitor das páginas de temporada da RSSSF da URSS (tabless/su36.html ... su91.html; cp1252 até 1977, UTF-16 desde
1978). Cada página traz a 1ª divisão e também as de baixo e a Copa: só se lê a seção "(First Level)" ("Group A", "First
Group", "Class A", "Class A - First Group", "Class A - Supreme Group", "Supreme League"), até os artilheiros ("Top
scorers") ou a seção seguinte. 1936: a página tem as duas temporadas (a 1ª seção "(First Level)" é a primavera, a 2ª o
outono); 1976: uma seção, com "Spring Championship" e "Autumn Championship".

Formato (Balitskiy e Dreiman):
     1.Dinamo Moskva             6   6  0  0  22- 5  18  Champions  [RUS]      (a tabela; o país de hoje entre colchetes)
       Dinamo Moskva            32  19  7  6  50-22  45  Golden Match [RUS]    (posição empatada: sem o número)
     --.CDSA Moskva              3   3  0  0   8- 4   6  Withdrawn     [RUS]   (desistente, fora da classificação)
     1.Ararat Yerevan           30  18  3/4  5  52-26  39                     (1973: empates vencidos/perdidos nos pênaltis)
     First Stage / Subgroup 1 / Second Stage / For places 1-6                   (as fases de 1960, 1961, 1962 e 1969)
     Round 1 [Apr 9]  /  [May 22]                                               (rodada e data, sem o ano)
     Dinamo L        3-1 Lokomotiv         [in Kharkov]                         (o jogo, com os nomes curtos)
       [Alexei Baryshev 33, Viktor Fyodorov 43 – Viktor Lavrov 5. Att: 12,000]  (autores, "–" separa os lados; público)
     Dinamo M        +:- Zenit                                                  (vitória dada fora de campo, sem gols)
     Dinamo Tb       1-1 Zarya      [pen 4-3]                                   (1973: os pênaltis do empate)
     Championship play-off [Nov 18, Tashkent. Att: 70,000]                      (desempate; repetido no fim da seção)

ler(txt, t) -> {"jogos": [...], "tabelas": [...], "notas": [...], "sem_ler": [...]}.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
MESES.update({"June": 6, "July": 7, "Sept": 9, "Okt": 10})


def texto(arq: Path) -> str:
    raw = arq.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        txt = raw.decode("utf-16")
    else:
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            txt = raw.decode("cp1252", "replace")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("\t", "    ")


def data_rs(s: str | None, ano: int) -> str | None:
    """"May 22", "Nov 18, Tashkent", "Sep 5" -> ISO, com o ano da temporada."""
    m = re.match(r"^\s*([A-Z][a-z]{2,4})\.? (\d{1,2})\b", s or "")
    if not m or m.group(1) not in MESES:
        return None
    return f"{ano}-{MESES[m.group(1)]:02d}-{int(m.group(2)):02d}"


ATT = r"\b(?:[Aa]tt(?:endance)?|Tt)\s*[:.]*\s*(?:Att\s*:\s*)?"


def publico_de(s: str) -> int | None:
    m = re.search(ATT + r"(\d{1,3}(?:[,.]\d{3})*|\d+)", s or "")
    return int(re.sub(r"\D", "", m.group(1))) if m else None


def cidade_de(s: str) -> str | None:
    """"[in Baku]", "[Nov 18, Tashkent. Att: 70,000]" -> a cidade do jogo."""
    m = re.search(r"(?i)\bin ([A-Z][\w\-' ]+?)\s*(?:[,;.\]]|$)", s or "")
    if m:
        return m.group(1).strip()
    m = re.match(r"^\s*[A-Z][a-z]{2,4}\.? \d{1,2}(?:\s*,\s*\d{1,2})?\s*,\s*([A-Z][\w\-' ]+?)\s*(?:[,;.\]]|$)", s or "")
    return m.group(1).strip() if m and not re.match(r"(?i)^att", m.group(1)) else None


LINHA_TAB = re.compile(r"^\s*(?:(\d+|--)\s*\.)?\s*([A-ZŠŽÇ][^\d\[]*?\S)\s+(\d+)\s+(\d+)\s+(\d+)(?:/(\d+))?\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+"
                       r"(\d+)\s*(.*)$")
JOGO = re.compile(r"^(\S.*?\S)\s+(\d+)\s*[-–—]\s*(\d+)\s+(\S.*?)\s*(\[[^\]]*\]?)?\s*$")
JOGO_WO = re.compile(r"^(\S.*?\S)\s+([+\-]):([+\-])\s+(\S.*?)\s*(\[[^\]]*\]?)?\s*$")


def _tabela(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """As linhas da tabela a partir de linhas[i] (pula as linhas em branco e de traços do meio)."""
    res = []
    while i < len(linhas):
        l = linhas[i]
        s = l.strip()
        if not s or re.match(r"^[-_ ]+$", s):
            if res and not s:
                # (a tabela continua depois de uma linha em branco só quando a seguinte é linha de tabela)
                k = i + 1
                while k < len(linhas) and re.match(r"^[-_ ]*$", linhas[k].strip()):
                    k += 1
                if k < len(linhas) and LINHA_TAB.match(linhas[k]):
                    i = k
                    continue
                break
            i += 1
            continue
        m = LINHA_TAB.match(l)
        if not m:
            break
        pos, nome, j, v, e, e2, d, gp, gc, p, resto = m.groups()
        pk = None
        if e2 is not None:   # 1973: "3/4" = empates vencidos/perdidos nos pênaltis
            pk = (int(e), int(e2))
            e = int(e) + int(e2)
        ant = res[-1]["posicao"] if res and res[-1]["posicao"] else 0
        res.append({"posicao": None if pos == "--" else int(pos) if pos else ant, "nome": nome.strip(), "jogos": int(j),
                    "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc),
                    "pontos": int(p), "pk": pk, "resto": resto.strip(), "retirado": pos == "--",
                    "pais": (re.findall(r"\[([A-Z]{3})\]", resto) or [None])[-1]})
        i += 1
    return res, i


def secao(linhas: list[str], t: str) -> tuple[int, int]:
    """O começo e o fim da 1ª divisão da temporada t."""
    ks = [i for i, l in enumerate(linhas) if "(First Level)" in l and not l[:1].isspace()]
    if not ks:
        raise SystemExit(f"{t}: seção '(First Level)' não achada na página da RSSSF")
    ini = ks[1] if t == "1936 outono" else ks[0]
    if t.startswith("1976"):
        rot = "Spring Championship" if t.endswith("primavera") else "Autumn Championship"
        ks2 = [i for i in range(ini, len(linhas)) if linhas[i].strip() == rot]
        ini = ks2[-1]
    fim = ini + 1
    while fim < len(linhas):
        s = linhas[fim].strip()
        if re.search(r"\((Second|Third|Fourth) Level\)", s) or re.match(r"^(Top scorers?|About this|Soviet Union Cup|"
                                                                         r"Promotion\s*/)", s) \
                or re.match(r"^\d{4}(?:/\d{2})? \((Cup|Spring Season|Fall Season|Championship)\)\s*$", s) \
                or (t.startswith("1976") and s == "Autumn Championship"):
            break
        fim += 1
    return ini, fim


def _autores(txt: str) -> dict:
    """"Alexei Baryshev 33, Viktor Fyodorov 43 – Viktor Lavrov 5. Att: 12,000" -> {"m": [...], "v": [...], "publico",
    "ok"}; cada gol = (nome, minuto, tipo). "og" = gol contra (o jogador do outro time, com a sigla dele entre
    parênteses), "pen" = pênalti, "Nome-2" = 2 gols sem minuto, "?" = minuto desconhecido."""
    pub = publico_de(txt)
    s = re.sub(r"[.,;]?\s*" + ATT + r"[\d,.]+\s*\.?", " ", txt).strip().rstrip(".").strip()
    s = re.sub(r"\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}\]?$", "", s)   # (a data que sobrou)
    s = re.sub(r"(\d|\bpen|\bog)\.\s+(?=[A-Z])", r"\1, ", re.sub(r"\s+", " ", s))   # ("Pasulko 72. Romanchuk 80")
    if not s:
        return {"m": [], "v": [], "publico": pub, "ok": True, "vazio": True}
    lados = re.split(r"\s+[–—-]\s+|^[–—-]\s+|\s+[–—-]$", s)
    if len(lados) > 2:
        return {"m": None, "v": None, "publico": pub, "ok": False}
    res = []
    for lado in lados:
        lista = []
        nome = None
        for p in [x.strip() for x in re.split(r",(?![^()]*\))", lado) if x.strip()]:
            # "Nome 33", "Nome 33 pen", "Nome (T) 54 og", "33", "88 pen", "Nome-2", "Nome ?", "Nome pen", "Nome", "?"
            p = re.sub(r"\s+(og|pen)-(\d)$", r"-\2 \1", p)   # ("Chertkov (S) og-2" = 2 gols contra)
            if p.startswith("?") and re.match(r"^\?\s*\d{1,3}$", p):   # autor desconhecido ("? 48")
                lista.append((None, p[1:].strip(), "normal"))
                nome = None
                continue
            m = re.match(r"^(?:(?P<nome>[^\d?]*?[^\d\s?-])\s*)?(?:-(?P<n>\d)\b)?\s*(?:\((?P<k>\d) pen\))?\s*"
                         r"(?P<min>\d{1,3}(?:\+\d?)?|\?)?\s*(?P<tipo>pen|og|p)?\s*(?P<tipo2>pen|og)?$", p)
            if not m:
                return {"m": None, "v": None, "publico": pub, "ok": False}
            if m.group("nome"):
                nome = m.group("nome").strip()
            if nome is None:
                return {"m": None, "v": None, "publico": pub, "ok": False}
            tipo = {"pen": "penalti", "p": "penalti", "og": "contra"}.get(m.group("tipo") or m.group("tipo2") or "", "normal")
            n = int(m.group("n") or 1)
            k_pen = int(m.group("k") or 0)
            mi = m.group("min")
            minuto = None if not mi or mi == "?" else mi
            nm = re.sub(r"\s*\([^)]*\)\s*$", "", nome).strip() if tipo == "contra" else nome
            if nm.endswith(" og"):
                nm, tipo = nm[:-3].strip(), "contra"
            for q in range(n):
                lista.append((nm, minuto, "penalti" if q < k_pen else tipo))
        res.append(lista)
    if len(res) == 1:
        res.append([])
        return {"m": res[0], "v": res[1], "publico": pub, "ok": True, "um_lado": True}
    return {"m": res[0], "v": res[1], "publico": pub, "ok": True}


def ler(txt: str, t: str) -> dict:
    linhas = txt.split("\n")
    ini, fim = secao(linhas, t)
    ano = int(t[:4])
    res = {"jogos": [], "tabelas": [], "notas": [], "sem_ler": [], "playoffs_vistos": set()}
    fase, grupo, rodada, data = "Liga", None, None, None
    bloco_po = None    # o desempate (data, cidade, público do título)
    ultimo = None
    i = ini + 1
    nota_aberta = False
    while i < fim:
        l = linhas[i].rstrip()
        s = l.strip()
        i += 1
        if not s:
            nota_aberta = False
            continue
        # notas ("Note:", "Notes:", "NB:") e as linhas de continuação, recuadas
        if re.match(r"^(Notes?\s*:|NB\s*:|\[[@*#]\])", s) and not l[0].isspace():
            res["notas"].append(re.sub(r"^(Notes?\s*:|NB\s*:|\[[@*#]\])\s*", "", s))
            nota_aberta = True
            continue
        if nota_aberta and l[0].isspace() and not s.startswith("["):
            res["notas"][-1] += " " + s
            continue
        nota_aberta = False
        if re.match(r"^[-_ ]+$", s) or "|" in s and not JOGO.match(l):
            continue
        # a tabela
        if LINHA_TAB.match(l):
            tb, i = _tabela(linhas, i - 1)
            if tb:
                res["tabelas"].append({"fase": fase, "grupo": grupo, "linhas": tb})
                continue
        if re.match(r"^(Final Tables?|Table)\s*:?\s*$", s):
            continue
        if not l[0].isspace():
            if re.match(r"(?i)^first stage\b", s):
                fase, grupo, rodada, data, bloco_po = "Primeira fase", None, None, None, None
                continue
            if re.match(r"(?i)^secon?d? stage\b", s):
                fase, grupo, rodada, data, bloco_po = "Segunda fase", None, None, None, None
                continue
            m = re.match(r"(?i)^subgroup (\d+)\s*$", s)
            if m:
                grupo, rodada, data, bloco_po = m.group(1), None, None, None
                continue
            m = re.match(r"(?i)^for places (\d+)\s*[-–]\s*(\d+)\s*$", s)
            if m:
                grupo, rodada, data, bloco_po = f"{m.group(1)}º ao {m.group(2)}º", None, None, None
                continue
            m = re.match(r"^Rou?nd (\d+)\s*(?:\[(.*?)\])?\s*$", s)
            if m:
                rodada, data, bloco_po = int(m.group(1)), data_rs(m.group(2), ano), None
                continue
            m = re.match(r"(?i)^(championship|relegation) play-?off\s*\[(.*?)\]\s*$|^(replay)\s*\[(.*?)\]\s*$", s)
            if m:
                tipo = (m.group(1) or "").lower() or ("replay" if m.group(3) else "")
                info = m.group(2) or m.group(4)
                bloco_po = {"tipo": tipo if tipo != "replay" else (bloco_po or {}).get("tipo", "championship"),
                            "replay": tipo == "replay", "data": data_rs(info, ano), "cidade": cidade_de(info),
                            "publico": publico_de(info), "info": info}
                continue
            m = re.match(r"^\[(.*?)\]\s*$", s)
            if m and data_rs(m.group(1), ano):
                data = data_rs(m.group(1), ano)
                continue
        # os autores (uma ou mais linhas recuadas, entre colchetes)
        if l[0].isspace() and s.startswith("["):
            corpo = s
            # (só as linhas recuadas de baixo, sem "[": a RSSSF às vezes esquece o "]")
            while corpo.count("[") > corpo.count("]") and i < fim and linhas[i][:1].isspace() and \
                    linhas[i].strip() and not linhas[i].strip().startswith("["):
                corpo += " " + linhas[i].strip()
                i += 1
            if ultimo is not None and ultimo.get("autores_txt") is None:
                ultimo["autores_txt"] = corpo[1:-1] if corpo.endswith("]") else corpo[1:]
            elif ultimo is not None:
                ultimo["autores_txt"] += " " + (corpo[1:-1] if corpo.endswith("]") else corpo[1:])
            continue
        if l[0].isspace():
            if ultimo is not None and ultimo.get("autores_txt") and re.search(r"[A-Za-z]", s):
                res["sem_ler"].append(s)
            continue
        m = JOGO.match(l) or JOGO_WO.match(l)
        if m:
            a, b = m.group(1).strip(), m.group(4).strip()
            nota = (m.group(5) or "").strip().strip("[]") or None
            if m.re is JOGO_WO:
                gm = gv = None
                vence = "m" if m.group(2) == "+" and m.group(3) == "-" else "v" if m.group(2) == "-" and m.group(3) == "+" else "nenhum"
            else:
                gm, gv, vence = int(m.group(2)), int(m.group(3)), None
            j = {"fase": fase, "grupo": grupo, "rodada": rodada, "data": data, "a": a, "b": b, "gm": gm, "gv": gv,
                 "vence": vence, "nota": nota, "autores_txt": None, "linha": s, "publico": None, "cidade": None,
                 "pen": None, "prorrogacao": False, "replay": False, "desempate": None}
            if nota:
                pm = re.search(r"(?i)pen\.?\s*(\d+)\s*[-:]\s*(\d+)", nota)
                if pm:
                    j["pen"] = (int(pm.group(1)), int(pm.group(2)))
                if re.search(r"(?i)\baet\b|extra time", nota):
                    j["prorrogacao"] = True
                c = cidade_de(nota)
                if c and re.search(r"(?i)\bin ", nota):
                    j["cidade"] = c
            if bloco_po:
                j.update({"fase": "Desempate", "grupo": None, "rodada": None, "data": bloco_po["data"],
                          "cidade": bloco_po["cidade"] or j["cidade"], "publico": bloco_po["publico"],
                          "replay": bloco_po["replay"], "desempate": bloco_po["tipo"]})
                chave = (bloco_po["tipo"], bloco_po["replay"], a, b, gm, gv)
                if chave in res["playoffs_vistos"]:   # (a RSSSF repete os desempates depois da tabela final)
                    ultimo = {"autores_txt": "-"}
                    continue
                res["playoffs_vistos"].add(chave)
            res["jogos"].append(j)
            ultimo = j
            continue
        if re.search(r"\d\s*-\s*\d", s) and not s.startswith(("NB", "[", "(")):
            res["sem_ler"].append(s)
    for j in res["jogos"]:
        txt_a = j["autores_txt"] or ""
        # notas no meio dos autores ("Original score 1-0 (...) annuled ...")
        if re.search(r"(?i)original score|annul|awarded|abandon|not played|replayed", txt_a):
            j["nota_autores"] = txt_a
            j["autores"] = None
            j["publico"] = j["publico"] or publico_de(txt_a)
            continue
        au = _autores(txt_a) if txt_a else None
        j["autores"] = au
        if au:
            j["publico"] = j["publico"] or au["publico"]
    del res["playoffs_vistos"]
    return res
