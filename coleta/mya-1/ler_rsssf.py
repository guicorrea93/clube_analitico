"""Lê as páginas da RSSSF da liga de Mianmar (data/coleta/mya-1/rsssf/, pasta tablesm/ da RSSSF; a temporada de cada
página é o título dela, em rsssf/paginas.json: "Myanmar 2005/06" -> "2005/06", "Myanmar 2013" -> "2013").

Cada página traz a liga e, depois, as outras competições do ano (copas, MNL-2, campeonato dos estados, torneios de
ministérios e do exército, Charity Cup), que ficam fora. O trecho da liga:
- nas páginas da Premier League de Rangum (1999/00 a 2008/09), pelos títulos de começo e de fim em TRECHO;
- nas páginas da MNL (2009/10 em diante), que começam por um índice das competições ("MNL 2016 / General Aung San Shield
  2016 / MFF Charity Cup 2016/17 / MNL II 2016"): do título da liga, na segunda vez, até o título seguinte do índice ou
  até os links do pé da página ("2015", "2017", "list of champions").

Dentro do trecho:
- tabelas (" 1.Finance and Revenue  13  11  1  1  49- 7  34  Champions"), com o título de cima ("Final Table:",
  "Halfway Table:", "Table (Mar):"); as linhas "-.Zwekapin United   withdrew; all results annulled;" ficam fora;
- jogos por rodada ("Round 1", "Week 9", "Rund 10"), com a data entre colchetes na linha de cima ("[Sep 5]", "[Jun 29,
  2004]"); "bye", "n/p" e os jogos sem placar ("YCDC   -  Banner") ficam fora; "[annulled]" fica na observação; o jogo dado
  ("Nay Pyi Taw   awd Ayeyawady United   [awarded 0-3, Nay Pyi Taw forfeited]") vem com o placar dado;
- os autores na linha de baixo, entre colchetes e recuados ("  [Marla (3), Tun Soe Naing, Bo Bo Aung; Maung Maung
  Htay]"), só em 2002/03 e 2008/09.

O ano das datas sem ano: de julho a dezembro, o ano de início; de janeiro a junho, o de fim (as temporadas de dois anos
vão de setembro a março, e as de um ano ficam no mesmo ano).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...]}; para ver:
python coleta/mya-1/ler_rsssf.py <temporada>   (ex.: 2005/06)
"""
from __future__ import annotations

import datetime
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-asia"))
from datas_rsssf import mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "mya-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/=` -]*?[\w.)'`]"   # "Padamya Naga (= Ruby Dragon)", "Army  (B)"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NOME_T = rf"(?:{L}|'|\")(?:{L}|['.,&()/=? \"-]|(?<=[\w -])\d)*?(?:{L}|[.)'\"?]|(?<=[\w -])\d)"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)(?!\d)\s*(.*)$")
RODADA = re.compile(r"(?i)^(?:round|rund|week)\s+(\d+)")
RODAPE = re.compile(r"^(\d{4}(?:/\d{2})?|list of champions|list of cup winners|About this document)$")

# temporada -> arquivo da RSSSF, pelo título da página ("Myanmar 2005/06" -> "2005/06")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Myanmar (\d{4}(?:/\d{2})?)", _t.strip())
        if _m:
            ARQUIVO[_m.group(1)] = _a
# o trecho da liga nas páginas da Premier League de Rangum (sem índice): (título de começo, título de fim)
TRECHO = {
    "1999/00": (r"^Premier League:$", r"^Ministry of Finance and Revenue also won"),
    "2002/03": (r"^Premier League 2002/03$", r"^Second Level 2002/03$"),
    "2003/04": (r"^Premier League 2003/04$", r"^Cup Tournaments 2004/05$"),
    "2004/05": (r"^Premier League 2004/05$", r"^Various Cup Tournaments"),
    "2005/06": (r"^Premier League$", r"^State & Division League"),
    "2007/08": (r"^Premier League$", r"^2006/07$"),
    "2008/09": (r"^Premier League 2008/09$", r"^Cups 2008$"),
}


def anos(tp: str) -> tuple[int, int]:
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)


def texto(tp: str) -> str:
    arq = PASTA / ARQUIVO.get(tp, "-")
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        t = b.decode("utf-16")
    else:
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:   # as páginas antigas: latin-1
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")
    t = t.replace("\t", "    ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    # a nota depois do nome na tabela ("Okkthar Utdthar United    20 ... [*2]") fica no fim; antes do nome não há
    return t


def trecho(tp: str) -> list[str]:
    """As linhas da liga na página (o corte das outras competições)."""
    linhas = texto(tp).split("\n")
    if not linhas:
        return []
    if tp in TRECHO:
        ini, fim = TRECHO[tp]
        a = next(i for i, l in enumerate(linhas) if re.match(ini, l.strip()))
        b = next((i for i in range(a + 1, len(linhas)) if re.match(fim, linhas[i].strip())), len(linhas))
        return linhas[a:b]
    # o índice: as linhas depois do título "Myanmar 2013" (que vem duas vezes) até a primeira que se repete
    cheias = [(i, l.strip()) for i, l in enumerate(linhas) if l.strip()]
    k = 0
    while k < len(cheias) and cheias[k][1] == f"Myanmar {tp}":
        k += 1
    indice: list[str] = []
    while k < len(cheias) and cheias[k][1] not in indice:
        indice.append(cheias[k][1])
        k += 1
    if k >= len(cheias):
        return []
    a = cheias[k][0]
    b = next((i for i in range(a + 1, len(linhas)) if linhas[i].strip() in indice[1:] or RODAPE.match(linhas[i].strip())
              or re.match(r"(?i)^topscorers?:?$", linhas[i].strip())), len(linhas))
    return linhas[a:b]


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= 7 else fim


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Soe Myat Min 90; Tin win Aung]" -> ([(nome, minuto, tipo)...] do mandante, [...] do visitante), só com os
    autores que têm o minuto; None quando não dá para separar os lados. Os lados vêm separados por ";"."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    if not s.strip():
        return None
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols = []
        for parte in re.finditer(r"([A-Za-z'][^\d;,()]*?)\s+((?:\d+(?:\+\d+)?\s*(?:pen|p|og)?\s*,?\s*)+)", lado):
            nome = parte.group(1).strip(" .'-;")
            if not nome or nome.lower() in ("og", "pen"):
                continue
            for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d+))?\s*(pen|p|og)?", parte.group(2)):
                tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                gols.append((nome, int(mi) + int(ac or 0), tipo))
        saida.append(gols)
    return saida[0], saida[1]


def pagina(tp: str) -> dict:
    """Tabelas e jogos do trecho da liga."""
    linhas = trecho(tp)
    tabelas, jogos = [], []
    secao, data = "", None
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        t = TABELA.match(linha)
        if t:
            tabelas.append({"secao": secao, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": re.sub(r"\s+", " ", t.group(2)).strip(),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                            "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": int(t.group(9)),
                            "obs": t.group(10).strip(), "_linha": i})
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                jogos.append({"secao": secao, "data": data, "mandante": a.group(1).strip(), "visitante": a.group(2).strip(),
                              "obs": txt.strip(" []"), "linha": s, "autores": "", "gm": int(dado.group(1)),
                              "gv": int(dado.group(2)), "awd": True, "campo": None})
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"^\s*\d+\.", linha):
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp) and linhas[k][:1].isspace():
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            obs = j.group(5).strip()
            jogos.append({"secao": secao, "data": _data(obs, tp) or data, "mandante": re.sub(r"\s+", " ", j.group(1)).strip(),
                          "visitante": re.sub(r"\s+", " ", j.group(4)).strip(), "obs": obs, "linha": s, "autores": aut,
                          "gm": int(j.group(2)), "gv": int(j.group(3)), "awd": False, "campo": None})
            continue
        d = _data(s, tp)
        if d and s.startswith("["):
            data = d
            continue
        if re.match(r"(?i)^\[\s*\?\s*\]", s):
            data = None
            continue
        if s.startswith("[") or linha[:1].isspace():
            continue
        if len(s) < 70 and not re.search(r"\d+\s*-\s*\d+", s) and not re.search(r"\s(bye|n/p|bt|-)(\s|$)", s) \
                and not s.startswith(("NB", "(", "*", "-", "=")) and s[:1].isupper():
            secao = re.sub(r"\s*\[[^\]]*\]", "", s)
            if RODADA.match(s) or re.match(r"(?i)^(final table|halfway|table|known results)", s):
                data = d   # "Round 22 [Oct 29]": a data no título da rodada
    return {"tabelas": tabelas, "jogos": jogos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"], x["pontos"],
              "|", x["obs"][:30])
    for x in p["jogos"]:
        print("J", x["secao"][:12], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["obs"][:30], "|",
              x["autores"][:50])
    print(len(p["tabelas"]), "linhas de tabela,", len(p["jogos"]), "jogos")
