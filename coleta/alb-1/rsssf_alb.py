"""Leitor da RSSSF para a Albânia (tablesa): as páginas de temporada (alba30.html ... alba99.html, alba00.html ... alba09.html,
alba2010.html ...; alba49a.html = 1949).

O que cada página traz (só a 1ª divisão: a leitura para na 2ª divisão, na copa e nas barragens):
- as tabelas ("Final Table:", "Final Tables:" com "Grupi A", "Champions Group", "Relegation Group", "First Stage Table:",
  "Top-4 Playoff"), com a linha sem número de quem empatou na posição de cima (" 1. Skënderbeu ... 14" e "    SK. Tirana
  ... 14"), os bônus de 1989/90 e 1995/96 entre parênteses ("19(3)") e o ajuste entre colchetes ("[-2]", "[28*]");
- a matriz ("Cross-Table:", de 1930 a 1949 e 2011/12): "SK.Tirana  xxx 0-0 1-1 ...", com "2*0" = W.O. dado ao mandante e
  "0*2" ao visitante e "n/p" = não jogado; a de 2011/12 sem o "xxx" (a casa do próprio clube em branco);
- os jogos rodada a rodada (desde 1994/95): "Round 1 [Aug 27]", "[Sep 17]", "Bylis   3-1 Apolonia", com os autores dos gols
  na linha de baixo ("  [Hamdi Salihi 30, 54; Erind Tetova 83]", de 1999/00 a 2008/09) e, em 1994/95, o placar depois dos
  dois clubes ("Besëlidhja Lezhë   Partizani Tiranë   0-2");
- as decisões depois da tabela: "Championship Playoff", "Championship Final" (com "First Leg [Jun 29, in Korçë]"),
  "Relegation Playoff [Feb 27, 1938, in Kavajë]", "Top-4 Playoff" (semifinais, 3º lugar e final de 2023/24 e 2024/25),
  e a barragem com a 2ª divisão ("Promotion/Relegation Playoff"), que o importador deixa de fora.

Uso como biblioteca:
  texto(arq) -> texto sem HTML
  tabelas(texto) -> [{"secao": str, "linhas": [{"posicao", "nome", "jogos", ..., "pontos", "resto"}]}]
  cruzadas(texto) -> [{"secao", "a", "b", "gm", "gv", "awd", "np"}]
  jogos(texto, temporada) -> [{"rodada", "data", "m", "v", "gm", "gv", "nota", "secao", "gols_txt", "awd", "mao"}]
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
        t = b.decode("cp1252", errors="replace")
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


def ano_do_mes(temporada: str, mes: int) -> int:
    """O ano de um mês da temporada: "1962/63" -> julho a dezembro em 1962, o resto em 1963; ano civil, o próprio ano."""
    a = int(temporada[:4])
    return a + (1 if "/" in temporada and mes < 7 else 0)


def data_colchete(txt: str, temporada: str) -> str | None:
    """"[Aug 27]", "[Feb 27, 1938, in Kavajë]", "[Jun 29, in Korçë]", "[May 19, Laç]" -> a data; "[Sep 20,21]" (dois
    dias) -> None."""
    m = re.match(r"^\[?\s*([A-Za-z]+)\.?\s+(\d{1,2})\s*(?:,\s*(\d{4}))?\s*(?:,\s*([^\]\d][^\]]*))?\]?\s*$", txt.strip())
    if not m or not mes_de(m.group(1)):
        return None
    mes = mes_de(m.group(1))
    ano = int(m.group(3)) if m.group(3) else ano_do_mes(temporada, mes)
    return data_valida(ano, mes, int(m.group(2)))


# fim da parte da 1ª divisão: a 2ª divisão, a copa, a supercopa, a barragem com a 2ª divisão, a lista de artilheiros
FIM = re.compile(r"(?i)^(second level|liga e (par|dyt|tret)|kupa e shqip|super ?cup|promotion/relegation|"
                 r"prom(otion)?/releg|topscorer|top ?scorers|\d{4}\.$|\d{4}/\d{2}\.$|list of champions|about this document)")
NUM = r"(\d+)(?:\s?\((\d+)\))?"   # ("19(3)" em 1989/90, "19 (7)" em 1995/96: o número do bônus)
LINHA_TAB = re.compile(r"^\s*(\d+\.|-\.)?\s*(\S.*?[^\W\d_].*?)\s+(\d+)\s+" + NUM + r"\s+(\d+)\s+" + NUM +
                       r"\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)(.*)$")


def _inicio(linhas: list[str]) -> int:
    """A primeira linha da 1ª divisão (as páginas novas abrem com o menu: "Kupa e Shqipërisë", "Liga e parë")."""
    for i, l in enumerate(linhas):
        if re.match(r"(?i)^\s*(final tables?|first (stage|phase)|regular stage|round\s+1\b|cross-?tables?|played )", l) \
                or LINHA_TAB.match(l):
            return i
    return 0


def _corpo(t: str) -> list[str]:
    linhas = t.split("\n")
    res = []
    for l in linhas[_inicio(linhas):]:
        if FIM.match(l.strip()) and not l[:1].isspace():
            break
        res.append(l)
    return res


def tabelas(t: str) -> list[dict]:
    """As tabelas da 1ª divisão, na ordem da página, cada uma com o título da seção ("Grupi A", "Champions Group / Final
    Table", "Top-4 Playoff / Final Table"); a mesma tabela repetida (antes e depois das rodadas) fica uma vez só."""
    res, linhas, titulos = [], [], []
    ultimo_pos = 0

    def fecha():
        nonlocal linhas
        if linhas:
            chave = [(x["nome"], x["pontos"]) for x in linhas]
            if not any(chave == [(y["nome"], y["pontos"]) for y in r["linhas"]] for r in res):
                res.append({"secao": " / ".join(titulos), "linhas": linhas})
            linhas = []
    for l in _corpo(t):
        s = l.strip()
        m = LINHA_TAB.match(l)
        if m and not re.match(r"(?i)^round\b", s):
            pos, nome, j, v, vb, e, d, db, gp, gc, p, resto = m.groups()
            if pos and pos != "-.":
                posicao = int(pos[:-1])
            else:
                posicao = ultimo_pos   # (empatado com o de cima, sem número)
            if linhas and pos and pos != "-." and posicao <= linhas[-1]["posicao"] and posicao == 1:
                fecha()
            linhas.append({"posicao": posicao, "nome": nome.strip(), "jogos": int(j), "vitorias": int(v), "empates": int(e),
                           "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(p),
                           "resto": resto.strip(), "bonus_v": int(vb) if vb else None, "bonus_d": int(db) if db else None})
            ultimo_pos = posicao
            continue
        if not s or re.match(r"^[-=\s]+$", s):
            continue
        if linhas:
            fecha()
            titulos = []
        if re.match(r"(?i)^(nb|\[\*\])", s) or l[:1].isspace():
            continue
        if re.match(r"(?i)^round\s+\d", s):
            continue
        titulos = (titulos + [s.rstrip(":")])[-2:]
    fecha()
    return res


def cruzadas(t: str) -> list[dict]:
    """As matrizes de resultados ("Cross-Table:"): cada jogo (mandante = a linha, visitante = a coluna)."""
    res = []
    corpo = _corpo(t)
    em, secao, bloco = False, "", []

    def fecha():
        nonlocal bloco
        if not bloco:
            return
        n = len(bloco)
        for i, (nome, toks) in enumerate(bloco):
            if len(toks) == n - 1:   # sem o "xxx" (2011/12): a casa do próprio clube em branco
                toks = toks[:i] + ["xxx"] + toks[i:]
            if len(toks) != n:
                raise ValueError(f"matriz da RSSSF com {len(toks)} casas na linha {nome!r} (esperadas {n})")
            for k, tok in enumerate(toks):
                if k == i or tok == "xxx":
                    continue
                if tok == "n/p":
                    res.append({"secao": secao, "a": nome, "b": bloco[k][0], "gm": None, "gv": None, "awd": False,
                                "np": True})
                    continue
                mm = re.match(r"^(\d+)([-*])(\d+)$", tok)
                res.append({"secao": secao, "a": nome, "b": bloco[k][0], "gm": int(mm.group(1)), "gv": int(mm.group(3)),
                            "awd": mm.group(2) == "*", "np": False})
        bloco = []
    for l in corpo:
        s = l.rstrip()
        if re.match(r"(?i)^\s*cross-?tables?\s*:?\s*$", s):
            em = True
            continue
        if not em:
            continue
        toks = re.findall(r"\d+[-*]\d+|xxx|n/p", s)
        cab = re.match(r"^(\S.*?)\s{2,}((?:[A-ZÇË0-9ÜÖ]{2,4}\s*)+)$", s)
        if cab and not toks:
            fecha()
            secao = cab.group(1).strip()
            continue
        if not s.strip():
            continue
        if l[:1].isspace() or re.match(r"(?i)^nb\W", s):   # (as notas: "NB: matches listed as 2*0 were awarded ...")
            fecha()
            continue
        if toks:
            nome = re.split(r"\s+(?:\d+[-*]\d+|xxx|n/p)", s, maxsplit=1)[0].strip()
            bloco.append((nome, toks))
            continue
        if re.match(r"^\s*[A-Z]{2,4}(\s+[A-Z0-9ÇË]{2,4})+\s*$", s):   # (a linha dos códigos sem título)
            fecha()
            continue
        fecha()
        em = False
    fecha()
    return res


JOGO = re.compile(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*\]?|\(.*\))?\s*$")
JOGO_94 = re.compile(r"^(\S.*?)\s{2,}(\S.*?)\s{2,}(\d+)\s*-\s*(\d+)\s*(\[.*\])?\s*$")   # (1994/95: o placar no fim)
AWD = re.compile(r"^(\S.*?)\s+(awd|w/o|o/w)\s+(\S.*?)\s*(\[.*)?$")
SECAO = re.compile(r"(?i)^(championship (playoff|final|group)( replay)?|relegation playoff( replay)?|top-4 playoff|"
                   r"intertoto playoff|barrage for intertoto|"
                   r"semi-?finals?|third place match|final(?=\s*(?:\[|$))|first leg|second leg|replay)\b")


def jogos(t: str, temporada: str) -> list[dict]:
    """Os jogos da página: as rodadas da liga ("secao" = "liga") e as decisões depois dela ("secao" = o título:
    "Championship Playoff", "Relegation Playoff", "Top-4 Playoff / Semifinals", "Top-4 Playoff / Final"...)."""
    res, rodada, data, secao, mao = [], None, None, "liga", None
    em_rodadas = False
    bloco_pos = None   # ("Top-4 Playoff", "Championship Final"...: o título do bloco depois da liga)
    for l in _corpo(t):
        s = l.strip()
        if not s:
            continue
        m = re.match(r"(?i)^round\s+(\d+)\b\s*(\[.*\])?", s)
        if m and not l[0].isspace():
            rodada, em_rodadas, secao, bloco_pos, mao = int(m.group(1)), True, "liga", None, None
            data = data_colchete(m.group(2), temporada) if m.group(2) else None
            continue
        ms = SECAO.match(s)
        if ms and not l[0].isspace() and not re.search(r"\d\s*-\s*\d", re.sub(r"\[.*?\]", "", s)):
            titulo = re.sub(r"\s*\[.*$", "", s).strip().rstrip(":")
            if re.match(r"(?i)^(first|second) leg", titulo):
                mao = 1 if titulo.lower().startswith("first") else 2
            elif re.match(r"(?i)^(semi|third|final$|replay)", titulo) and bloco_pos:
                secao, mao = f"{bloco_pos} / {titulo}", None
            else:
                bloco_pos = titulo
                secao, mao = titulo, None
            rodada = None
            mb = re.search(r"\[.*?\]", s)
            data = data_colchete(mb.group(0), temporada) if mb else None
            continue
        if re.match(r"(?i)^(final tables?|regular stage|first (stage|phase)|champions group|relegation group)", s):
            if em_rodadas:
                rodada = None
            continue
        if s.startswith("[") and not l[0].isspace() and re.match(r"^\[[A-Za-z]+\.?\s+\d", s):
            data = data_colchete(s, temporada)
            continue
        if res and (l[0].isspace() or s.startswith("[")) and res[-1].get("_aberto"):
            res[-1]["gols_txt"] = ((res[-1].get("gols_txt") or "") + " " + s).strip()
            if "]" in s:
                res[-1]["_aberto"] = False
            continue
        if re.match(r"^\s*\d+\.", l) or re.match(r"(?i)^(nb|cross)", s):
            continue
        if "xxx" in s or len(re.findall(r"\d+[-*]\d+", s)) >= 3:   # (linha da matriz de resultados)
            continue
        if secao == "liga" and not em_rodadas:
            continue
        awd = None
        ma = AWD.match(s)
        if ma:
            pl = re.search(r"(?i)awarded (\d+)-(\d+)", ma.group(4) or "")
            if not pl:
                continue
            awd = (ma.group(4) or "").strip("[] ")
            s = f"{ma.group(1)}  {pl.group(1)}-{pl.group(2)}  {ma.group(3)}"
        m = JOGO_94.match(s) if not awd else None
        m_col = None if (m or awd) else re.match(r"^(\S.{20}) (\S.*?)\s{2,}(\d+)\s*-\s*(\d+)\s*(\[.*\])?\s*$", s)
        if m_col and not re.search(r"\d\s*-\s*\d", m_col.group(1) + " " + m_col.group(2)):
            # (1994/95, em colunas: o 1º clube com 21 letras, sem os dois espaços: "Shqiponja Gjirokastër Tomori Berat")
            a, b, gm, gv, nota = m_col.group(1).strip(), m_col.group(2), m_col.group(3), m_col.group(4), m_col.group(5)
        elif m and not re.search(r"\d\s*-\s*\d", m.group(1) + " " + m.group(2)):
            a, b, gm, gv, nota = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        else:
            m = JOGO.match(s)
            if not m or (l[0].isspace() and not awd):
                if s.startswith("[") and res:
                    res[-1]["gols_txt"] = s
                    res[-1]["_aberto"] = "]" not in s
                continue
            a, gm, gv, b, nota = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        if re.search(r"\d+-\d+\s*$", a):   # (dois jogos na mesma linha: "Puna Berat 2-1 1-4 Puna Kavajë", da 2ª divisão)
            continue
        nota = (nota or "").strip("[]() ") or None
        res.append({"rodada": rodada if secao == "liga" else None, "data": data, "m": a.strip(), "v": b.strip(),
                    "gm": int(gm), "gv": int(gv), "nota": awd or nota, "secao": secao, "gols_txt": None,
                    "awd": bool(awd), "mao": mao if secao != "liga" else None, "_aberto": False})
    for j in res:
        j.pop("_aberto", None)
    return res


def autores(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Hamdi Salihi 30, 54, Suad Lici 45; Erind Tetova 83]" -> (gols do mandante, gols do visitante), cada gol
    (jogador, minuto, acréscimo, tipo); antes do ";", os do mandante. Sem ";", de quem marcou (o outro fez 0). None se a
    conta não fecha com o placar (copiado do leitor da Islândia, coleta/isl-1/rsssf_isl.py)."""
    corpo = re.sub(r"^\[|\]\s*$", "", (txt or "").strip()).strip()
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
            if mo:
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
            mi = int(m.group(2))
            gols.append((nome, mi if mi <= 130 else None, int(m.group(3)) if m.group(3) else None, tipo))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return res[0], res[1]
