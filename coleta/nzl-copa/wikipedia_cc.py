"""Jogos das páginas da Wikipédia em inglês da Chatham Cup (data/coleta/nzl-copa/wikipedia/<ano>.wiki), um por
{{football box}} (ou {{footballbox collapsible}}), com a seção em que está ("Third round", "Semi-final (Island Finals)").

Campos: data, times, placar (com prorrogação e pênaltis), autores dos gols, estádio, cidade, público, árbitro. O nome do
time sai do texto do link ("[[Eden (soccer)|Eden]]" -> "Eden"), sem o nível entre parênteses dos anos recentes
("Bucklands Beach (4)"), com a cidade entre parênteses quando a página põe ("Rangers (Christchurch)").

Uso como biblioteca: jogos(ano) -> [dict]; uso direto: python coleta/nzl-copa/wikipedia_cc.py ano
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "nzl-copa" / "wikipedia"
MESES = {m: k for k, m in enumerate("january february march april may june july august september october november december".split(), 1)}
MESES.update({m[:3]: k for m, k in list(MESES.items())} | {"sept": 9})   # "27 Sept. 1992", "Aug" (revisão de 23/12, NZLC-014)
_CAIXA = re.compile(r"\{\{\s*(?:football ?box(?: collapsible)?)\s*\|", re.I)


def _fecha(txt: str, k: int) -> int:
    """Posição logo depois do }} que fecha o {{ aberto em k (chaves aninhadas contadas)."""
    nivel = 0
    while k < len(txt):
        if txt.startswith("{{", k):
            nivel, k = nivel + 1, k + 2
        elif txt.startswith("}}", k):
            nivel, k = nivel - 1, k + 2
            if nivel == 0:
                return k
        else:
            k += 1
    return k


def _campos(bloco: str) -> dict[str, str]:
    """Campos do bloco, separados pelas barras de fora de [[...]] e {{...}} (as de dentro são do link ou da predefinição)."""
    corpo = bloco[bloco.index("|") + 1:-2]
    partes, atual, nivel_c, nivel_l, k = [], [], 0, 0, 0
    while k < len(corpo):
        if corpo.startswith("{{", k):
            nivel_c += 1
            atual.append("{{")
            k += 2
            continue
        if corpo.startswith("}}", k):
            nivel_c -= 1
            atual.append("}}")
            k += 2
            continue
        if corpo.startswith("[[", k):
            nivel_l += 1
            atual.append("[[")
            k += 2
            continue
        if corpo.startswith("]]", k):
            nivel_l -= 1
            atual.append("]]")
            k += 2
            continue
        c = corpo[k]
        if c == "|" and nivel_c == 0 and nivel_l == 0:
            partes.append("".join(atual))
            atual = []
        else:
            atual.append(c)
        k += 1
    partes.append("".join(atual))
    out = {}
    for p in partes:
        if "=" in p:
            chave, valor = p.split("=", 1)
            out[chave.strip().lower()] = valor.strip()
    return out


def _limpa(v: str) -> str:
    v = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->", "", v or "", flags=re.S)
    v = re.sub(r"<br\s*/?>", " ", v, flags=re.I)
    return re.sub(r"<[^>]+>", "", v).replace("'''", "").replace("''", "").replace("&nbsp;", " ").strip()


def nome(v: str) -> str:
    """Texto do time: o rótulo do link, mais o que vem fora dele ("(Christchurch)"); sem o nível "(4)" nem predefinições."""
    v = _limpa(v)
    v = re.sub(r"\{\{[^{}]*\}\}", "", v)
    v = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", v)
    v = re.sub(r"\s*\(\s*\d{1,2}\s*\)", "", v)
    return re.sub(r"\s+", " ", v).strip(" *†‡")


def alvo(v: str) -> str | None:
    """O artigo para onde o nome do time aponta ("[[Brooklyn Northern United AFC|Institute Old Boys]]" -> "Brooklyn
    Northern United AFC"); None quando o nome não tem link."""
    m = re.search(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]", _limpa(v))
    return m.group(1).strip().replace("_", " ") if m else None


def intervalo(v: str) -> str | None:
    """"23/24 June", "16–17 August", "11/12 May 2013" -> "data entre 23 e 24/06 (a página dá só o intervalo)": o jogo fica
    sem data (D-228; revisão de 26/12/2026, RC5-224: antes ficava com o 2º dia, sem nota)."""
    m = re.search(r"(\d{1,2})\s*(?:[/–\-−&]|and)\s*(\d{1,2})\s+([A-Za-z]+)", _limpa(v or ""))
    if m and m.group(3).lower() in MESES and int(m.group(1)) < int(m.group(2)) <= 31:
        return f"data entre {int(m.group(1))} e {int(m.group(2))}/{MESES[m.group(3).lower()]:02d} (a página dá só o intervalo)"
    return None


def _data(v: str, ano: int) -> str | None:
    # {{Start date|2022|9|11}} (finais de 2022 em diante; revisão de 23/12, NZLC-014)
    if (m := re.search(r"\{\{\s*start date\s*\|\s*(\d{4})\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})", v or "", re.I)):
        return f"{int(m.group(1)):04d}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    v = _limpa(v)
    m = re.search(r"(\d{1,2})\s+([A-Za-z]+)\.?\s*(\d{4})?", v) or None
    # o ano antes do ano da edição é erro da página ("29 July 2022" nas quartas de 2023; NZLC-013): vale o da edição
    a_ok = lambda a: int(a) if a and int(a) >= ano else ano
    if m and m.group(2).lower() in MESES:
        return f"{a_ok(m.group(3)):04d}-{MESES[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    m = re.search(r"([A-Za-z]+)\.?\s+(\d{1,2}),?\s*(\d{4})?", v)
    if m and m.group(1).lower() in MESES:
        return f"{a_ok(m.group(3)):04d}-{MESES[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    return None


def placar(v: str) -> dict:
    """"2 – 3", "1–1 (aet)", "1 – 1 (4–3 p)", "w/o", "0 – 0*" -> {gm, gv, aet, pen_m, pen_v, wo, texto}."""
    t = _limpa(v)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\{\{\s*(?:aet|a\.e\.t\.?)\s*\}\}", " aet", t, flags=re.I)
    t = re.sub(r"\{\{[^{}]*\}\}", "", t)
    out = {"gm": None, "gv": None, "aet": bool(re.search(r"\ba\.?e\.?t\b|extra time", t, re.I)), "pen_m": None, "pen_v": None,
           "wo": bool(re.search(r"w/o|walkover|default", t, re.I)), "texto": t}
    m = re.match(r"^\s*(\d{1,2})\s*[–\-−—]\s*(\d{1,2})", t)
    if m:
        out["gm"], out["gv"] = int(m.group(1)), int(m.group(2))
    p = re.search(r"(\d{1,2})\s*[–\-−—]\s*(\d{1,2})\s*(?:p\b|pen|on pen|\(?pens?\)?)", t[m.end():] if m else t, re.I)
    if p:
        out["pen_m"], out["pen_v"] = int(p.group(1)), int(p.group(2))
    return out


def gols(v: str) -> list[tuple[str, int | None, str]]:
    """"*Thompson {{goal|14||26}}" -> [(Thompson, 14, normal), (Thompson, 26, normal)]; "o.g." = contra, "pen." = pênalti.
    Texto corrido sem predefinição ("Smith, Jones 2") fica sem minuto."""
    v = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->", "", v or "", flags=re.S)
    v = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", v)
    cartao_rx = r"\{\{\s*(?:yel|yellow card|sent off|red card|ycard|rcard|suspended|sub on|sub off)[^{}]*\}\}"
    # no box com {{goal}}, a linha sem {{goal}} é só de cartão ("*di Palma {{yel|22}}", 2023): não é autor (NZLC-015)
    com_goal = bool(re.search(r"\{\{\s*goals?\s*\|", v, re.I))
    out = []
    for item in re.split(r"\n\s*\*|<br\s*/?>|^\s*\*", v, flags=re.I | re.M):
        # a linha com cartão e sem {{goal}} nunca é de autor, também no lado sem nenhum gol ("*Paul {{yel|60}}" do Warkworth
        # no 8-0 de 2023; revisão de 24/12/2026, NZLC-015)
        cartao = bool(re.search(cartao_rx, item, re.I))
        item = re.sub(cartao_rx, "", item, flags=re.I).strip()
        if not item:
            continue
        g = re.search(r"\{\{\s*goals?\s*\|(.*?)\}\}", item, re.I)
        jog = _limpa(re.sub(r"\{\{.*?\}\}", "", item)).strip(" ,;")
        if not jog or not re.search(r"[A-Za-z]", jog):
            continue
        if not g and (com_goal or cartao):
            continue
        if not g:   # texto corrido: "Cox ×2, Baber", "Hearsey (pen.), C. Dawber", "(Nicholls og.)"; "?" = autor desconhecido
            for pedaco in re.split(r"\s*[,;]\s*|\s+and\s+", jog):
                pedaco = pedaco.strip()
                if (mp := re.fullmatch(r"\((.*)\)", pedaco)):   # "(Nicholls og.)": o gol contra entre parênteses
                    pedaco = mp.group(1)
                if not pedaco or not re.search(r"[A-Za-z]", pedaco):
                    continue
                tipo = "contra" if re.search(r"\bo\.?g\.?\b|own goal", pedaco, re.I) else \
                    "penalti" if re.search(r"\bpen\b|\bpen\.|penalty", pedaco, re.I) else "normal"
                # "Cox ×2", "Kay 2", "B. White 2 (1 pen)": o número de gols depois do nome
                vezes = re.search(r"[×x]\s*(\d)\b", pedaco) or re.search(r"[A-Za-z.]\s+(\d)(?=\s*(?:\(|$))", pedaco)
                limpo = re.sub(r"\(.*?\)|[×x]\s*\d\b|(?<=[A-Za-z.])\s+\d(?=\s*(?:\(|$))|\bo\.?g\.?|\bpen\.?|[()]", "", pedaco,
                               flags=re.I).strip(" .*†")
                if limpo and re.search(r"[A-Za-z]", limpo):
                    out += [(limpo, None, tipo)] * (int(vezes.group(1)) if vezes else 1)
            continue
        partes = [p.strip() for p in g.group(1).split("|")]
        k = 0
        while k < len(partes):
            if re.fullmatch(r"\d{1,3}(\+\d+)?'?", partes[k]):
                tipo = partes[k + 1].lower() if k + 1 < len(partes) else ""
                tipo = "contra" if "o.g" in tipo or "og" == tipo else "penalti" if "pen" in tipo else "normal"
                out.append((jog, int(re.match(r"\d+", partes[k]).group()), tipo))
                k += 2
            else:
                k += 1
    return out


def jogos(ano: int) -> list[dict]:
    arq = PASTA / f"{ano}.wiki"
    if not arq.exists():
        return []
    txt = arq.read_text(encoding="utf-8")
    final = PASTA / f"{ano}-final.wiki"   # a final em artigo próprio (2024 em diante), no lugar do "{{:2026 Chatham Cup final}}"
    if final.exists():
        corpo = final.read_text(encoding="utf-8")
        corpo = re.sub(r"\{\{\s*(?:Infobox|football kit)[^{}]*(?:\{\{[^{}]*\}\}[^{}]*)*\}\}", "", corpo, flags=re.I | re.S)
        corpo = re.sub(r"^=+.*?=+\s*$", "", corpo, flags=re.M)   # os títulos do artigo da final ("Match") não trocam a fase
        txt = txt.replace(f"{{{{:{ano} Chatham Cup final}}}}", corpo)
    out = []
    for m in _CAIXA.finditer(txt):
        fim = _fecha(txt, m.start())
        c = _campos(txt[m.start():fim])
        secoes = re.findall(r"^(=+)\s*(.*?)\s*=+\s*$", txt[:m.start()], re.M)
        secao = secoes[-1][1] if secoes else ""
        p = placar(c.get("score", ""))
        p["aet"] = p["aet"] or _limpa(c.get("aet", "")).lower() not in ("", "no", "n")   # "| aet = 5-3" (1929): prorrogação (revisão de 23/12, NZLC-007)
        out.append({"ano": ano, "pos": m.start(), "linha": txt.count("\n", 0, m.start()) + 1, "secao": secao,
                    "data": None if intervalo(c.get("date", "")) else _data(c.get("date", ""), ano),
                    "mandante": nome(c.get("team1", "")),
                    "visitante": nome(c.get("team2", "")), "alvo_m": alvo(c.get("team1", "")),
                    "alvo_v": alvo(c.get("team2", "")), **p, "gols_m": gols(c.get("goals1", "")),
                    "gols_v": gols(c.get("goals2", "")), "estadio": nome(c.get("stadium", "")) or None,
                    "cidade": nome(c.get("location", "")) or None,
                    "publico": int(re.sub(r"\D", "", _limpa(c.get("attendance", "")))) if re.search(r"\d", _limpa(c.get("attendance", ""))) else None,
                    "arbitro": nome(c.get("referee", "")) or None,
                    "nota": "; ".join(x for x in (" ".join(x for x in (_limpa(c.get("scorenote", "")),
                                                                        _limpa(c.get("event", ""))) if x),
                                                   intervalo(c.get("date", ""))) if x),
                    "nota_placar": _limpa(c.get("scorenote", "")), "evento": _limpa(c.get("event", ""))})
    # {{OneLegResult|time 1||placar|time 2}} (2015): só os times e o placar, numa linha
    for m in re.finditer(r"\{\{\s*OneLegResult\s*\|", txt, re.I):
        fim = _fecha(txt, m.start())
        corpo = txt[m.end():fim - 2]
        partes = [p for p in re.split(r"\|(?![^\[]*\]\])", corpo)]
        partes = [p for p in partes if p.strip() != ""]
        if len(partes) < 3:
            continue
        t1, sc, t2 = partes[0], partes[1], partes[2]
        secoes = re.findall(r"^(=+)\s*(.*?)\s*=+\s*$", txt[:m.start()], re.M)
        p = placar(sc)
        out.append({"ano": ano, "pos": m.start(), "linha": txt.count("\n", 0, m.start()) + 1,
                    "secao": secoes[-1][1] if secoes else "", "data": None, "mandante": nome(t1), "visitante": nome(t2),
                    "alvo_m": alvo(t1), "alvo_v": alvo(t2), **p, "gols_m": [], "gols_v": [], "estadio": None, "cidade": None,
                    "publico": None, "arbitro": None, "nota": "", "nota_placar": "", "evento": ""})
    return out


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    for j in jogos(int(sys.argv[1])):
        print(j["secao"], "|", j["data"], j["mandante"], j["gm"], j["gv"], j["visitante"], "| aet" if j["aet"] else "",
              (j["pen_m"], j["pen_v"]) if j["pen_m"] is not None else "", "| w/o" if j["wo"] else "", "|", j["estadio"], j["cidade"],
              j["publico"], "|", j["gols_m"], j["gols_v"], "|", j["texto"] if j["gm"] is None else "", j["nota"])


if __name__ == "__main__":
    main()
