"""Lê as páginas da RSSSF da liga das Maldivas (data/coleta/mdv-1/rsssf/, pasta tablesm/ da RSSSF; a temporada de cada
página é o título dela, em rsssf/paginas.json: "Maldives 2003" -> "2003", "Maldives 2019/20" -> "2019/20"; a página
"maled2023.html" tem o título "Maldives 2022/23", mas a liga dela é a "Dhivehi Premier League 2023", a edição 2023 da
lista de campeões: ARQUIVO_EXTRA).

Cada página traz o ano inteiro do futebol das Maldivas: a Malé League e os torneios dos atóis (de 2001 a 2008, as
classificatórias da Dhivehi League), a Dhivehi League ou a Dhivehi Premier League, o playoff do campeonato nacional (a
President's Cup), as copas e as divisões de baixo. A liga é lida só no trecho dela (edicoes.FASES: do título da fase até
o título seguinte), com pagina(tp, trecho). Formatos:
- tabela final (" 1.Victory SC (Malé)  10  8  0  2  27-10  24  Malé League Champions"; "-.Victory SC" para o excluído
  de 2019/20, sem posição);
- jogos por data ("[Aug 6]" numa linha e "Hurriya         3-1     Valencia" na de baixo; de 2001 em diante dentro das
  rodadas, "Round 1"); os autores entre colchetes na linha de baixo, às vezes em duas ou três linhas, com os lados
  separados por ";" ou " - " ("[Ali Umar 31pen, Ali Shiham 55, 89; Ediri Channa 39pen]"); "awd" com "[awarded 2-0]";
- a tabela de confrontos sem a linha dos códigos ("Buru Sports     xxx 3-2 2-1 ...", 2025/26; cruzada_sem_cab).
O ano da data sem ano: o da temporada nas de ano civil; nas de dois anos (2019/20, de junho de 2019 a março de 2020;
2020/21, de dezembro de 2020 a março de 2021; 2025/26, de setembro de 2025 a fevereiro de 2026), do mês de começo
(JANELA) a dezembro no ano de início e antes dele no de fim.

Uso como biblioteca: pagina(temporada, trecho) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...]}; texto(tp);
para ver: python coleta/mdv-1/ler_rsssf.py <temporada>   (ex.: 2003; a página inteira)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "mdv-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"
# "-." para o time excluído no meio da temporada: sem posição
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown|not played)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|unk|\?\?\?)(\s|$)")

# temporada -> arquivo da RSSSF, pelo título da página ("Maldives 2019/20" -> "2019/20")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Maldives (\d{4})(?:/(\d{2,4}))?", _t.strip())
        if _m:
            ARQUIVO[_m.group(1) + (f"/{_m.group(2)[-2:]}" if _m.group(2) else "")] = _a
# a página "Maldives 2022/23" (maled2023.html) é a da liga de 2023 (de maio a dezembro de 2023)
ARQUIVO_EXTRA = {"2023": "maled2023.html"}
ARQUIVO.update(ARQUIVO_EXTRA)
ARQUIVO.pop("2022/23", None)
# primeiro mês das temporadas de dois anos
JANELA: dict[str, int] = {"2019/20": 6, "2020/21": 7, "2025/26": 7}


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
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def ano_da_data(mes: int, tp: str) -> int:
    """O ano de uma data sem ano: do mês de começo (JANELA) a dezembro no ano de início; antes dele, no de fim."""
    ini, fim = anos(tp)
    if ini == fim:
        return ini
    return ini if mes >= JANELA.get(tp, 7) else fim


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def _lado(s: str) -> list[tuple[str, int | None, str]] | None:
    """Os gols de um lado: "Fidadi Mohamed 10, 15pen, 41, Friday Grebni 31" -> [(nome, minuto, tipo)...]; "Fazeel (2)"
    são dois gols sem o minuto; "Fidadi Mohamed (pen)" é um pênalti sem o minuto; o nome sem minuto é um gol; "90+",
    "45+" ficam 90 e 45. None quando um item não se lê ("?")."""
    s = re.sub(r"\((\d+),\s*\d+\s*pen\)", r"(\1)", s)   # "(3, 1 pen)"
    s = re.sub(r"(\d)\s*\(\s*(pen|og|o\.g\.)\s*\)", r"\1\2", s)   # "45 (pen)"
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)   # "og 20"
    s = re.sub(r"~(\d)", r"\1", s)   # "Mohamed Fasir ~85" (minuto aproximado, 2009)
    saida: list[tuple[str, int | None, str]] = []
    nome = None
    for item in (x.strip() for x in s.split(",")):
        if not item:
            continue
        # o tipo sem o minuto: "Ismail Anil og", "Ibrahim Saleem pen" (2003)
        item = re.sub(r"^([A-Za-z'][A-Za-z'. -]*?)\s+(pen|og)$", r"\1 (\2)", item)
        mm = re.fullmatch(r"(\d+)(?:\+(\d*))?\s*(pen|p|og|o\.g\.)?'?", item)
        if mm:   # minuto de mais um gol do jogador anterior
            if nome is None:
                return None
            tp = mm.group(3)
            saida.append((nome, int(mm.group(1)) + int(mm.group(2) or 0),
                          "contra" if tp and tp.startswith("o") else "penalti" if tp else "normal"))
            continue
        m = re.fullmatch(r"([A-Za-z'][A-Za-z'. -]*?)\s*(?:(\d+)(?:\+(\d*))?\s*(pen|p|og|o\.g\.)?'?)?\s*"
                         r"(?:\((\d+)\)|\((pen|og)\))?", item)
        if not m or not m.group(1).strip(" .'-"):
            return None
        nome = m.group(1).strip(" .'-")
        if nome.lower() in ("og", "pen"):
            return None
        tp = m.group(4) or m.group(6)
        tipo = "contra" if tp and tp.startswith("o") else "penalti" if tp else "normal"
        if m.group(2):
            saida.append((nome, int(m.group(2)) + int(m.group(3) or 0), tipo))
        else:
            saida += [(nome, None, tipo)] * int(m.group(5) or 1)
    return saida


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Noh Alam Shah 18, 29; Sutee Suksomkit 8, 45]" -> ([(nome, minuto, tipo)...] do mandante, [...] do visitante);
    None quando não dá para separar os lados ou ler um gol. Os lados vêm separados por ";" (ou " - ")."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\s+", " ", s).strip()
    if not s or "?" in s:
        return None
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            lados = re.split(r"\s+[-–]\s+", s)
        if len(lados) != 2:
            return None
    else:   # um lado só: o ";" separa os jogadores ("Ahmed Sunain 23,88; Ibrahim Fazeel 80", 2003)
        s = s.replace(";", ",")
        lados = [s, ""] if gm else ["", s]
    saida = [_lado(x) if x.strip() else [] for x in lados]
    if saida[0] is None or saida[1] is None:
        return None
    return saida[0], saida[1]


def cruzada_sem_cab(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """A tabela de confrontos sem a linha dos códigos ("Buru Sports     xxx 3-2 2-1 1-1 ...", 2025/26): o mandante na
    linha, as colunas na ordem das linhas."""
    linhas_t = []
    k = i
    while k < len(linhas):
        m = re.match(r"^(\S.*?)\s{2,}((?:(?:xxx|\d+-\d+|-)\s+)*(?:xxx|\d+-\d+|-))\s*$", linhas[k].rstrip())
        if not m or "xxx" not in m.group(2).split():
            break
        linhas_t.append((m.group(1).strip(), m.group(2).split()))
        k += 1
    jogos = []
    n = len(linhas_t)
    if n >= 3 and all(len(c) == n and c[a] == "xxx" for a, (_, c) in enumerate(linhas_t)):
        for a, (mand, cel) in enumerate(linhas_t):
            for b, c in enumerate(cel):
                r = re.match(r"^(\d+)-(\d+)$", c)
                if a != b and r:
                    jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": int(r.group(1)),
                                  "gv": int(r.group(2))})
    return jogos, max(k, i + 1)


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas, jogos e tabelas de confrontos do trecho (sem trecho: a página inteira, só para ver)."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos, cruzadas = [], [], []
    secao, data = "", None
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        if re.match(r"(?i)^cross-table", s):
            k = i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            if k < len(linhas) and "xxx" not in linhas[k]:   # a linha dos códigos ("Bur Eag Gre ..."): fica de fora
                k += 1
            jj, fim = cruzada_sem_cab(linhas, k)
            if jj:
                cruzadas.append(jj)
                i = fim
            continue
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1 or
                            tabelas[-1].get("_linha") == i - 2 and re.fullmatch(r"[\s-]*", linhas[i - 2]))
        tsp = TABELA_SEM_POS.match(linha) if logo else None
        if tsp:
            g = [int(x) for x in tsp.groups()[1:8]]
            tabelas.append({"secao": secao, "pos": tabelas[-1]["pos"], "nome": tsp.group(1).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6],
                            "obs": tsp.group(9).strip(), "_linha": i, "empatado": True})
            continue
        t = TABELA.match(linha)
        if t:
            tabelas.append({"secao": secao, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": t.group(2).strip(), "jogos": int(t.group(3)), "v": int(t.group(4)),
                            "e": int(t.group(5)), "d": int(t.group(6)), "gp": int(t.group(7)), "gc": int(t.group(8)),
                            "pontos": int(t.group(9)), "obs": t.group(10).strip(), "_linha": i})
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                camp = re.search(r"abandoned at (\d+)-(\d+)", txt)
                jogos.append({"secao": secao, "data": _data(txt, tp) or data, "mandante": a.group(1).strip(),
                              "visitante": a.group(2).strip(), "obs": txt.strip(" []"), "linha": s, "autores": "",
                              "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(camp.group(1)), int(camp.group(2))) if camp else None})
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas não é jogo (pelas palavras do inglês)
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by|the)\b", n)
                     for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(5), tp) or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp) and not SEM_DATA.match(prox):
                aut = prox
                # a continuação na linha de baixo; para na data ou no jogo seguinte (colchete sem fechar)
                while "]" not in aut and k + 1 < len(linhas) and not linhas[k + 1].strip().startswith("[") \
                        and not JOGO.match(linhas[k + 1]) and linhas[k + 1].strip():
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            obs = j.group(5).strip()
            jogos.append({"secao": secao, "data": d, "mandante": j.group(1).strip(), "visitante": j.group(4).strip(),
                          "obs": obs, "linha": s, "autores": aut, "gm": int(j.group(2)), "gv": int(j.group(3)),
                          "awd": False, "campo": None})
            continue
        d = _data(s, tp)
        if d:
            data = d
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
            continue
        if SEM_DATA.match(s):
            data = None
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|playoff)", s):
                data = None
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": cruzadas}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["e"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["obs"][:30], "|",
              x["autores"][:50])
    for c in p["cruzadas"]:
        print("C", len(c))
