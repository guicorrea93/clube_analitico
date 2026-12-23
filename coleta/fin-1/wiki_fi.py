"""Leitor dos artigos da Wikipédia em finlandês da fin-1: a era de copa ("Jalkapallon suomenmestaruuskilpailut 1908" a
1929, a copa de 1940 e a de 1942), as ligas internas da SPL de 1945 a 1947 e as fases finais SPL x TUL.

Copa: cada fase numa seção ("== Alkuerät ==", "== Puolivälierät ==", "== Välierät ==", "== Loppuottelu =="), os jogos
numa tabela ("|9.8.||align=right| '''[[Vaasan Palloseura]]''' || 10–2 || align=left| [[Vasa IS]]": a data, o mandante, o
placar e o visitante; o vencedor em negrito; "luovutus" = W.O.; "ja." = prorrogação) ou num modelo {{Jalkapallo-ottelu}}
(a data, os times, o placar, os autores dos gols, o estádio, o público e o árbitro). A linha "Uusintaottelu" na tabela
marca os jogos seguintes como desempate (o jogo anterior do par empatou). As linhas de nota ("|colspan=6 | ''ottelu
julistettiin ...''") vão para o jogo de cima.

Liga (1945 a 1947): a tabela {{Sarjataulukko joukkue (2p-1p-0p) par|1 |[[Vasa IFK|VIFK]] | 14 | 10 | 2 | 2 | 46 | 18 }} e
a matriz {{Fb r header |nt=8 |[[A]] |[[B]] ...}} {{fb r team |t=[[A]]}} {{fb r |gf=3|ga=3}} ... ({{fb r |r=null}} = sem
jogo).

Uso como biblioteca:
  limpo(txt) -> o wikitexto sem as referências e os comentários
  copa(txt, ano) -> [{"fase_fi", "data", "a", "na", "b", "nb", "gm", "gv", "negrito", "wo", "aet", "replay", "nota", ...}]
  partidas(txt, ano) -> os modelos {{Jalkapallo-ottelu}} do texto (com a seção)
  tabelas(txt) -> [[{"posicao", "alvo", "nome", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra"}]]
  matrizes(txt) -> [{"clubes": [(alvo, nome)], "jogos": [(i, k, gm, gv)]}]
"""
from __future__ import annotations

import re
from datetime import date

MESES = {"tammikuuta": 1, "helmikuuta": 2, "maaliskuuta": 3, "huhtikuuta": 4, "toukokuuta": 5, "kesäkuuta": 6,
         "heinäkuuta": 7, "elokuuta": 8, "syyskuuta": 9, "lokakuuta": 10, "marraskuuta": 11, "joulukuuta": 12}
LINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]")


def limpo(txt: str) -> str:
    txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
    txt = re.sub(r"<ref[^>]*/>", "", txt)
    txt = re.sub(r"<ref[^>]*>.*?</ref>", "", txt, flags=re.S)
    return txt


def _fecha(s: str, i: int) -> int:
    n, k = 0, i
    while k < len(s):
        if s.startswith("{{", k):
            n += 1
            k += 2
        elif s.startswith("}}", k):
            n -= 1
            k += 2
            if n == 0:
                return k
        else:
            k += 1
    return len(s)


def _campos(bloco: str) -> dict[str, str]:
    """Os campos de primeiro nível do modelo (os "|" dentro de [[...]] e {{...}} não separam)."""
    corpo = bloco[2:-2]
    partes, atual, prof, k = [], "", 0, 0
    while k < len(corpo):
        dois = corpo[k:k + 2]
        if dois in ("{{", "[["):
            prof += 1
            atual += dois
            k += 2
            continue
        if dois in ("}}", "]]"):
            prof -= 1
            atual += dois
            k += 2
            continue
        if corpo[k] == "|" and prof == 0:
            partes.append(atual)
            atual = ""
        else:
            atual += corpo[k]
        k += 1
    partes.append(atual)
    res, pos = {}, 0
    for p in partes[1:]:
        if "=" in p and re.match(r"^\s*[\wäöåÄÖÅ \-]+\s*=", p):
            k_, _, v = p.partition("=")
            res[k_.strip().lower()] = v.strip()
        else:
            pos += 1
            res[str(pos)] = p.strip()
    return res


def data_fi(s: str, ano: int) -> str | None:
    """"27.9.", "30.9.–1.10." (o 1º dia), "3.10..", "23.8. Hippos", "17. lokakuuta 1908" -> a data ISO."""
    s = re.sub(r"\[\[([^\]|]+\|)?([^\]]*)\]\]", r"\2", s or "").strip()
    m = re.search(r"(\d{1,2})\.\s*(\d{1,2})\.(?:(\d{4}))?", s)
    if m:
        a = int(m.group(3)) if m.group(3) else ano
        try:
            return date(a, int(m.group(2)), int(m.group(1))).isoformat()
        except ValueError:
            return None
    m = re.search(r"(\d{1,2})\.\s*([a-zäö]+kuuta)\s*(\d{4})?", s)
    if m and m.group(2) in MESES:
        try:
            return date(int(m.group(3) or ano), MESES[m.group(2)], int(m.group(1))).isoformat()
        except ValueError:
            return None
    return None


def _time(cel: str) -> tuple[str | None, str, bool]:
    """A célula do clube: (alvo do link, nome, em negrito)."""
    negrito = "'''" in cel
    c = re.sub(r"<sup>.*?</sup>|</?sup>", "", cel)
    c = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", c, flags=re.I)
    c = re.sub(r"'{2,}", "", c).strip()
    c = re.sub(r"^\s*align\s*=\s*\w+\s*\|", "", c).strip()
    m = LINK.search(c)
    if m:
        return m.group(1).strip(), (m.group(2) or m.group(1)).strip(), negrito
    nome = re.sub(r"\{\{.*?\}\}", "", c).strip(" *")
    return None, nome, negrito


PLACAR = re.compile(r"^(\d+)\s*[–\-−]\s*(\d+)")


def _placar(cel: str) -> dict:
    c = re.sub(r"'{2,}", "", cel).strip()
    res = {"gm": None, "gv": None, "wo": False, "aet": False, "pen": None, "texto": c}
    if re.search(r"(?i)luovutus|luov\.|w\.?\s?o\.?|walk", c):
        res["wo"] = True
        return res
    m = PLACAR.match(c)
    if m:
        res["gm"], res["gv"] = int(m.group(1)), int(m.group(2))
    if re.search(r"(?i)\bja\.?\b|jatkoaika", c):
        res["aet"] = True
    mp = re.search(r"(?i)(?:rp\.?|rangaistuspotku\w*|vl\.?)\s*(\d+)\s*[–\-]\s*(\d+)|(\d+)\s*[–\-]\s*(\d+)\s*(?:rp|rangaistus)", c)
    if mp:
        a, b = (mp.group(1), mp.group(2)) if mp.group(1) else (mp.group(3), mp.group(4))
        res["pen"] = (int(a), int(b))
    return res


SECAO = re.compile(r"(?m)^(={2,4})\s*(.*?)\s*\1\s*$")


def _secoes(txt: str) -> list[tuple[str, int, int]]:
    """As seções do texto: (título, início, fim)."""
    ms = list(SECAO.finditer(txt))
    res = []
    for i, m in enumerate(ms):
        res.append((re.sub(r"'{2,}", "", m.group(2)).strip(), m.end(), ms[i + 1].start() if i + 1 < len(ms) else len(txt)))
    return res


def _linhas_tabela(corpo: str) -> list[str]:
    return [r for r in re.split(r"\n\|-[^\n]*", corpo)]


def copa(txt: str, ano: int) -> list[dict]:
    """Os jogos das tabelas de cada seção (fora as de "Suomen mestarit", "Lähteet" e as escalações)."""
    txt = limpo(txt)
    res = []
    for titulo, ini, fim in _secoes(txt):
        corpo = txt[ini:fim]
        for n_tab, mt in enumerate(re.finditer(r"\{\|(.*?)\n\|\}", corpo, flags=re.S)):
            replay = False
            for n_lin, linha in enumerate(_linhas_tabela(mt.group(1))):
                l = " ".join(x.strip() for x in linha.split("\n") if x.strip() and not x.strip().startswith("!"))
                if not l:
                    continue
                if re.search(r"(?i)colspan", l) and "align=right" not in l:
                    nota = re.sub(r"(?i)^\|?\s*(align\s*=\s*\w+\s*)?colspan\s*=\s*\d+\s*\|", "", l).strip()
                    nota_l = re.sub(r"'{2,}", "", nota).strip()
                    if re.match(r"(?i)^uusinta", nota_l):
                        replay = True
                    elif res and nota_l:
                        res[-1]["nota"] = "; ".join(x for x in (res[-1].get("nota"), nota_l) if x)
                    continue
                m = re.search(r"align\s*=\s*right\s*\|(.*?)\|\|(.*?)\|\|\s*align\s*=\s*left\s*\|(.*?)(?:\|\||$)", l)
                if not m:
                    continue
                antes = l[:m.start()].strip().strip("|").strip()
                a, na, ba = _time(m.group(1))
                b, nb, bb = _time(m.group(3))
                pl = _placar(m.group(2))
                resto = [x.strip() for x in l[m.end(3):].split("||")]
                res.append({"fase_fi": titulo, "data": data_fi(antes, ano), "data_txt": antes, "a": a, "na": na, "b": b,
                            "nb": nb, "negrito": "a" if ba and not bb else "b" if bb and not ba else None,
                            "replay": replay, "nota": None, "estadio": None, "publico": None, "arbitro": None,
                            "gols": ([], []), **pl, "resto": resto, "tab": f"{titulo}#{n_tab}", "linha": n_lin})
        for mm in re.finditer(r"\{\{\s*Jalkapallo-ottelu", corpo):
            res.append(dict(ottelu(corpo[mm.start():_fecha(corpo, mm.start())], ano), fase_fi=titulo))
    return res


def _placares(cel: str) -> list[int | None]:
    """A célula de placar da chave: "5", "{{Nowrap|&nbsp; 4&nbsp; <nowiki>|&nbsp; </nowiki>12&nbsp; }}" (dois jogos: o
    empate e o jogo extra) -> [4, 12]; "wo" -> [None]."""
    c = re.sub(r"\{\{\s*nowrap\s*\|", "", cel or "", flags=re.I).replace("}}", "")
    c = re.sub(r"&nbsp;|</?nowiki>|<[^>]+>|'{2,}", " ", c)
    nums = re.findall(r"\d+", c)
    if nums:
        return [int(x) for x in nums]
    return [None] if re.search(r"(?i)\bwo\b|luov", c) else []


def chaves(txt: str, ano: int) -> list[dict]:
    """Os jogos das chaves: {{4RoundBracket-Byes |RD1=Neljännesvälierät ... |RD1-seed01=30.8. |RD1-team01='''[[A]]
    |RD1-score01=3 ...}} (o par 01/02, 03/04...; a data do 1º jogo no seed do 1º clube e a do jogo extra no do 2º) e
    {{Turnauspuu16 ...}} (linhas "|data ou lugar|A|gols|B|gols", 8 oitavas, 4 quartas, 2 semifinais e a final; dois
    placares separados por "|" são o jogo e o extra). O vencedor em negrito."""
    txt = limpo(txt)
    res = []
    for mm in re.finditer(r"\{\{\s*(4RoundBracket-Byes|Turnauspuu16[^|\n]*)", txt):
        bloco = txt[mm.start():_fecha(txt, mm.start())]
        secao = next((s for s, i, f in _secoes(txt) if i <= mm.start() < f), "")
        if mm.group(1).startswith("4Round"):
            c = _campos(bloco)
            for r in range(1, 5):
                fase = c.get(f"rd{r}", "")
                for k in range(1, 17, 2):
                    t1, t2 = c.get(f"rd{r}-team{k:02d}", ""), c.get(f"rd{r}-team{k + 1:02d}", "")
                    if not t1.strip() or not t2.strip():
                        continue
                    a, na, ba = _time(t1)
                    b, nb, bb = _time(t2)
                    s1, s2 = _placares(c.get(f"rd{r}-score{k:02d}")), _placares(c.get(f"rd{r}-score{k + 1:02d}"))
                    datas = [data_fi(c.get(f"rd{r}-seed{k:02d}", ""), ano), data_fi(c.get(f"rd{r}-seed{k + 1:02d}", ""), ano)]
                    res += _jogos_chave(fase, secao, a, na, ba, b, nb, bb, s1, s2, datas,
                                        [c.get(f"rd{r}-seed{k:02d}", ""), c.get(f"rd{r}-seed{k + 1:02d}", "")])
        else:
            corpo = re.sub(r"<nowiki>\|</nowiki>", "¦", bloco[2:-2])
            linhas = [l for l in corpo.split("\n")[1:] if l.startswith("|")]
            fases = ["Neljännesvälierät"] * 8 + ["Puolivälierät"] * 4 + ["Välierät"] * 2 + ["Loppuottelu"]
            for fase, l in zip(fases, linhas):
                cel = []
                atual, prof = "", 0
                for k_, ch in enumerate(l[1:] + "|"):
                    if ch in "[{":
                        prof += 1
                    elif ch in "]}":
                        prof -= 1
                    if ch == "|" and prof == 0:
                        cel.append(atual)
                        atual = ""
                    else:
                        atual += ch
                if len(cel) < 5:
                    continue
                lugar, t1, g1, t2, g2 = cel[:5]
                a, na, ba = _time(t1)
                b, nb, bb = _time(t2)
                s1 = _placares(g1.replace("¦", " "))
                s2 = _placares(g2.replace("¦", " "))
                if "¦" in lugar:   # "1.Turussa¦2.Helsingissä": o lugar de cada jogo
                    lugares = lugar.split("¦")
                else:
                    lugares = [lugar]
                datas = [data_fi(x, ano) for x in lugares] + [None]
                res += _jogos_chave(fase, secao, a, na, ba, b, nb, bb, s1, s2, datas[:2], lugares)
    return res


def _jogos_chave(fase, secao, a, na, ba, b, nb, bb, s1, s2, datas, txt_datas) -> list[dict]:
    base = {"fase_fi": fase, "secao": secao, "a": a, "na": na, "b": b, "nb": nb,
            "negrito": "a" if ba and not bb else "b" if bb and not ba else None, "replay": False, "nota": None,
            "estadio": None, "publico": None, "arbitro": None, "gols": ([], []), "aet": False, "pen": None, "resto": [],
            "chave": True}
    if s1 == [None] or s2 == [None] or (not s1 and not s2):
        return [dict(base, data=datas[0], data_txt=txt_datas[0] if txt_datas else "", gm=None, gv=None, wo=True,
                     texto="wo")]
    out = []
    for i, (x, y) in enumerate(zip(s1, s2)):
        out.append(dict(base, data=datas[i] if i < len(datas) else None,
                        data_txt=txt_datas[i] if i < len(txt_datas) else "", gm=x, gv=y, wo=False, texto=f"{x}-{y}",
                        replay=i > 0))
    return out


def rodada2(txt: str, ano: int) -> list[dict]:
    """1945: a 2ª rodada na coluna da direita da tabela da 1ª ("||rowspan=2| '''EKV'''<br>HaPa||rowspan=2|
    '''5<br>3'''"): o jogo entre os vencedores das duas linhas, na ordem delas, com os nomes curtos e o placar."""
    txt = limpo(txt)
    res = []
    for titulo, ini, fim in _secoes(txt):
        corpo = txt[ini:fim]
        for n_tab, mt in enumerate(re.finditer(r"\{\|(.*?)\n\|\}", corpo, flags=re.S)):
            linhas = _linhas_tabela(mt.group(1))
            # o título da tabela (a linha em negrito antes dela: "'''SPL:n karsintaottelut'''")
            antes = corpo[:mt.start()].rstrip().split("\n")[-1]
            sub = re.sub(r"'{2,}", "", antes).strip()
            for i, linha in enumerate(linhas):
                l = " ".join(x.strip() for x in linha.split("\n") if x.strip() and not x.strip().startswith("!"))
                m = re.search(r"\|\|\s*rowspan\s*=\s*2\s*\|(.*?)\|\|\s*rowspan\s*=\s*2\s*\|(.*)$", l)
                if not m:
                    continue
                nomes = [re.sub(r"'{2,}", "", x).strip() for x in re.split(r"<br\s*/?>", m.group(1))]
                gols = [re.sub(r"\D", "", x) for x in re.split(r"<br\s*/?>", m.group(2))]
                negr = ["'''" in x for x in re.split(r"<br\s*/?>", m.group(1))]
                if len(nomes) != 2 or len(gols) != 2 or not all(gols):
                    continue
                res.append({"secao": titulo, "subtitulo": sub, "tab": f"{titulo}#{n_tab}", "linha": i, "nomes": nomes, "gm": int(gols[0]),
                            "gv": int(gols[1]), "negrito": "a" if negr[0] and not negr[1] else "b" if negr[1] and not negr[0]
                            else None})
    return res


def _gols(txt: str) -> list[tuple]:
    """"[[Lauri Tanner|L.Tanner]] {{pallo}} <small>3'</small><br />... 71' {{pallo}} 85'" -> [(nome, minuto, acréscimo, tipo)];
    "oma maali (HIFK)" = gol contra; "(rp.)" = pênalti."""
    out = []
    for pedaco in re.split(r"<br\s*/?>", txt or ""):
        if not pedaco.strip():
            continue
        nome = LINK.search(pedaco)
        nome = (nome.group(2) or nome.group(1)).strip() if nome else re.sub(r"\{\{.*?\}\}|<[^>]+>|\d+'.*$", "", pedaco).strip()
        contra = bool(re.search(r"(?i)oma maali", pedaco))
        nome = re.sub(r"\s*\(rp\.?\)\s*", "", nome or "").strip() or None
        if contra or (nome and "?" in nome):   # (o autor desconhecido, "? (rp.)": sem nome)
            nome = None
        mins = re.findall(r"(\d+|\?)(?:\+(\d+))?'?\s*(\(rp\.?\))?", re.sub(r"\[\[.*?\]\]|\{\{.*?\}\}|<[^>]+>", " ", pedaco)
                          .replace(nome or "\0", " "))
        mins = [x for x in mins if x[0]]
        for mi, ac, rp in mins or [("?", "", "")]:
            out.append((nome, int(mi) if mi.isdigit() and int(mi) <= 130 else None, int(ac) if ac else None,
                        "contra" if contra else "penalti" if rp else "normal"))
    return out


def ottelu(bloco: str, ano: int) -> dict:
    c = _campos(bloco)
    g = lambda *ks: next((c[k] for k in ks if c.get(k)), "")  # noqa: E731
    a, na, _ = _time(g("joukkue1"))
    b, nb, _ = _time(g("joukkue2"))
    pl = _placar(g("tulos"))
    rp = re.match(r"(\d+)\s*[–\-]\s*(\d+)", re.sub(r"'{2,}", "", g("rpotkut")))
    if rp:
        pl["pen"] = (int(rp.group(1)), int(rp.group(2)))
    estadio = re.sub(r"\[\[([^\]|]+\|)?([^\]]*)\]\]", r"\2", g("stadion", "stadium")).strip() or None
    publico = re.sub(r"\D", "", g("yleisömäärä", "yleisöä")) or None
    arb = re.sub(r"\[\[([^\]|]+\|)?([^\]]*)\]\]", r"\2", g("tuomari")).strip() or None
    return {"data": data_fi(g("päivämäärä", "päivä"), ano), "data_txt": g("päivämäärä", "päivä"), "a": a, "na": na,
            "b": b, "nb": nb, "negrito": None, "replay": False, "nota": None, "estadio": estadio,
            "publico": int(publico) if publico else None, "arbitro": arb,
            "gols": (_gols(g("maalit1")), _gols(g("maalit2"))), **pl, "resto": []}


def partidas(txt: str, ano: int) -> list[dict]:
    txt = limpo(txt)
    res = []
    for titulo, ini, fim in _secoes(txt) or [("", 0, len(txt))]:
        corpo = txt[ini:fim]
        for mm in re.finditer(r"\{\{\s*Jalkapallo-ottelu", corpo):
            res.append(dict(ottelu(corpo[mm.start():_fecha(corpo, mm.start())], ano), fase_fi=titulo))
    return res


def tabelas(txt: str) -> list[list[dict]]:
    txt = limpo(txt)
    res = []
    for bloco in re.findall(r"\{\{\s*Sarjataulukko alku\s*\}\}(.*?)\{\{\s*Sarjataulukko loppu\s*\}\}", txt, flags=re.S):
        linhas = []
        for m in re.finditer(r"\{\{\s*Sarjataulukko joukkue", bloco):
            c = _campos(bloco[m.start():_fecha(bloco, m.start())])
            cel = [c[str(k)] for k in range(1, 9) if str(k) in c]
            if len(cel) < 8:
                continue
            alvo, nome, _ = _time(re.sub(r"'''\(.\)'''", "", cel[1]))
            nums = [int(re.sub(r"\D", "", x) or 0) for x in cel[2:8]]
            linhas.append({"posicao": int(cel[0]), "alvo": alvo, "nome": nome, "jogos": nums[0], "vitorias": nums[1],
                           "empates": nums[2], "derrotas": nums[3], "gols_pro": nums[4], "gols_contra": nums[5]})
        if linhas:
            res.append(linhas)
    return res


def matrizes(txt: str) -> list[dict]:
    txt = limpo(txt)
    res = []
    for mh in re.finditer(r"\{\{\s*Fb r header", txt, flags=re.I):
        cab = txt[mh.start():_fecha(txt, mh.start())]
        clubes = [(m.group(1).strip(), (m.group(2) or m.group(1)).strip()) for m in LINK.finditer(cab)]
        fim = txt.find("Fb r footer", mh.end())
        fim = fim if fim > 0 else len(txt)
        corpo = txt[mh.end():fim]
        jogos = []
        i = -1
        for m in re.finditer(r"\{\{\s*fb r team\s*\|[^}]*\}\}|\{\{\s*fb r\s*\|([^}]*)\}\}", corpo, flags=re.I):
            if m.group(0).lower().replace(" ", "").startswith("{{fbrteam"):
                i += 1
                k = -1
                continue
            k += 1
            par = dict(re.findall(r"(\w+)\s*=\s*([^|}]*)", m.group(1) or ""))
            if par.get("gf", "").strip().isdigit() and par.get("ga", "").strip().isdigit():
                jogos.append((i, k, int(par["gf"]), int(par["ga"])))
        res.append({"clubes": clubes, "jogos": jogos})
    return res
