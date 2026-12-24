"""Leitores das fontes da revisão de 24/12/2026 (achados CRO1-001 a CRO1-012), usados por baixar.py para gravar o que
o importador lê em data/coleta/cro-1/<fonte>/*.json (as páginas inteiras ficam em data/cache/):

  hnl            arquivo oficial da liga (hnl.hr/povijest/rezultati-i-poretci/?sid=N): jogos (fase, rodada, data, placar)
                 e as tabelas oficiais de cada fase;
  transfermarkt  calendário (gesamtspielplan, com a rodada e a data de cada jogo) e artilheiros (torschuetzenliste);
  hns            PDF oficial da federação com os gols de cada jogador em cada temporada da 1ª divisão ("Strijelci
                 SuperSport HNL - bez AG").
"""
from __future__ import annotations

import html
import re


def _conserta(s: str) -> str:
    """Algumas páginas da hnl.hr têm o texto em UTF-8 lido como cp1250 ("Ĺ ibenik")."""
    if "Ĺ" in s or "Ä" in s or "Â" in s:
        try:
            return s.encode("cp1250").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            return s
    return s


def _limpa(s: str) -> str:
    return _conserta(html.unescape(re.sub(r"<[^>]+>", "", s))).replace("\xa0", " ").strip()


def _num(x: str) -> int | None:
    x = x.replace("+", "").strip()
    return int(x) if re.fullmatch(r"-?\d+", x) else None


def _linha_hnl(cs: list[str]) -> dict:
    if len(cs) >= 10 and cs[7] == "" and _num(cs[8]) is not None:   # 2011/12: coluna vazia entre G+ e G-
        cs = cs[:7] + [cs[8], "", cs[9]] + cs[10:]
    return {"posicao": cs[0].rstrip("."), "clube": cs[1], "jogos": _num(cs[2]), "vitorias": _num(cs[3]),
            "empates": _num(cs[4]), "derrotas": _num(cs[5]), "gols_pro": _num(cs[6]), "gols_contra": _num(cs[7]),
            "pontos": _num(cs[9])}


def hnl(texto: str) -> dict:
    """Página de uma temporada no arquivo da hnl.hr: {"jogos": [{fase, rodada, data, mandante, visitante, gm, gv}],
    "tabelas": [{fase, linhas: [...]}]}. A data é a do jogo ou, às vezes, a da rodada."""
    a, b, c = texto.find('id="tabContent1"'), texto.find('id="tabContent2"'), texto.find('id="pnlRightAfter"')
    res, tab = texto[a:b], texto[b:c]
    jogos, fase, rodada = [], "", None
    for m in re.finditer(r'<h2[^>]*>(.*?)</h2>|<th colspan="6">(.*?)</th>|<tr><td>([^<]*)</td><td>(.*?)</td><td>(.*?)'
                         r'</td><td>\s*:\s*</td><td>(.*?)</td><td>(.*?)</td>', res, re.S):
        if m.group(1) is not None:
            fase = _limpa(m.group(1))
            continue
        if m.group(2) is not None:
            rodada = _limpa(m.group(2))
            continue
        d = _limpa(m.group(3))
        dm = re.match(r"(\d\d)\.(\d\d)\.(\d{4})", d)
        jogos.append({"fase": fase, "rodada": rodada, "data": f"{dm.group(3)}-{dm.group(2)}-{dm.group(1)}" if dm else d,
                      "mandante": _limpa(m.group(4)), "gm": _num(_limpa(m.group(5))), "gv": _num(_limpa(m.group(6))),
                      "visitante": _limpa(m.group(7))})
    tabelas = []
    achadas = list(re.finditer(r'<h2[^>]*>(.*?)</h2>\s*<div id="ljestvica"[^>]*>\s*<table class="table1">(.*?)</table>',
                               tab, re.S))
    pares = [(_limpa(m.group(1)), m.group(2)) for m in achadas] or \
            [("", m.group(1)) for m in re.finditer(r'<table class="table1">(.*?)</table>', tab, re.S)]
    for nome, corpo in pares:
        linhas = []
        for r in re.finditer(r"<tr>(.*?)</tr>", corpo, re.S):
            cs = [_limpa(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", r.group(1), re.S)]
            if len(cs) >= 10:
                linhas.append(_linha_hnl(cs))
        tabelas.append({"fase": nome, "linhas": linhas})
    return {"jogos": jogos, "tabelas": tabelas}


def tm_calendario(texto: str) -> list[dict]:
    """Página "gesamtspielplan" do transfermarkt: [{rodada, data, mandante, visitante, gm, gv}] (a data vale para os
    jogos seguintes da rodada até a próxima)."""
    out = []
    for bloco in re.split(r'<div class="content-box-headline">', texto)[1:]:
        m = re.match(r"\s*([^<]+)</div>", bloco)
        rot = m.group(1).strip() if m else ""
        mr = re.match(r"(\d+)\.Matchday", rot)
        rodada = int(mr.group(1)) if mr else rot
        data = None
        for tr in re.findall(r"<tr>(.*?)</tr>", bloco, re.S):
            md = re.search(r"datum/(\d{4}-\d{2}-\d{2})", tr)
            if md:
                data = md.group(1)
            casa = re.findall(r'class="text-right no-border-rechts hauptlink">.*?title="([^"]+)"', tr, re.S)
            fora = re.findall(r'class="no-border-links hauptlink">.*?title="([^"]+)"', tr, re.S)
            res = re.search(r'href="/[^"]*/index/spielbericht/(\d+)">([^<]+)</a>', tr)
            if casa and fora and res:
                mm = re.match(r"(\d+):(\d+)", res.group(2).strip())
                out.append({"rodada": rodada, "data": data, "mandante": html.unescape(casa[0]),
                            "visitante": html.unescape(fora[0]), "gm": int(mm.group(1)) if mm else None,
                            "gv": int(mm.group(2)) if mm else None, "id": res.group(1)})
    return out


def tm_artilheiros(texto: str) -> list[dict]:
    """Página "torschuetzenliste" do transfermarkt: [{posicao, jogador, clube, jogos, gols}]."""
    out = []
    corpo = texto[texto.find("<tbody>"):]
    for tr in re.split(r'<tr class="(?:odd|even)">', corpo)[1:]:
        pos = re.match(r'\s*<td class="zentriert">(\d+)</td>', tr)
        jog = re.search(r'<td class="hauptlink">\s*<a title="([^"]+)"', tr)
        clube = re.search(r'href="/[^"]+/startseite/verein/\d+[^"]*"><img[^>]*alt="([^"]+)"', tr)
        nums = re.findall(r'href="/[^"]+/leistungsdaten/spieler/\d+/saison/\d+/wettbewerb/KR1">(\d+)</a>', tr)
        if jog and len(nums) >= 2:
            out.append({"posicao": int(pos.group(1)) if pos else None, "jogador": html.unescape(jog.group(1)),
                        "clube": html.unescape(clube.group(1)) if clube else None, "jogos": int(nums[0]),
                        "gols": int(nums[-1])})
    return out


def _rotulo_hns(c: str) -> str:
    """Rótulo da coluna do PDF da HNS no rótulo do pacote: "24/25" -> "2024/25", "99/2000" -> "1999/00"."""
    if c in ("1992", "2000/01") or re.fullmatch(r"\d{4}/\d{2}", c):
        return c
    if c == "99/2000":
        return "1999/00"
    a, b = c.split("/")
    return f"20{a}/{b}"


def hns_strijelci(caminho) -> dict[str, dict[str, int]]:
    """PDF da HNS: {"SOBRENOME NOME": {temporada: gols}}. As colunas das temporadas são as do cabeçalho de cada página
    ("UKUPNO 24/25 23/24 ... 1992"); cada número vai para a coluna mais perto, pela posição no texto (modo "layout")."""
    import pypdf
    jog: dict[str, dict[str, int]] = {}
    for p in pypdf.PdfReader(str(caminho)).pages:
        ls = p.extract_text(extraction_mode="layout").split("\n")
        cab = next(l for l in ls if "UKUPNO" in l)
        cols = [(m.start() + len(m.group(0)) / 2, _rotulo_hns(m.group(0)))
                for m in re.finditer(r"\d{2,4}/\d{2,4}|(?<=\s)1992(?=\s|$)", cab)]
        for l in ls:
            m = re.match(r"^\s*([^\d\s(][^\d(]*?(?:\s*\([^)]*\))?)\s{1,}(\d+)(?=\s|$)", l)
            if not m or "UKUPNO" in l:
                continue
            por = {}
            for x in re.finditer(r"\d+", l[m.end():]):
                pos = m.end() + x.start() + len(x.group(0)) / 2
                por[min(cols, key=lambda q: abs(q[0] - pos))[1]] = int(x.group(0))
            if sum(por.values()) == int(m.group(2)):   # só as linhas lidas por inteiro (a soma dá o total)
                jog[re.sub(r"\s+", " ", m.group(1)).strip()] = por
    return jog
