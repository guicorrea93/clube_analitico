"""Lê as páginas da RSSSF da liga de Macau (data/coleta/mac-1/rsssf/, pasta tablesm/ da RSSSF, autor Hans Schöggl; a
temporada de cada página é o título dela, em rsssf/paginas.json: "Macao 1999/2000" -> "1999/00", "Macao 2007/08" ->
"2007/08", "Macao 2010" -> "2010"). A página "macao09.html" tem o título "Macao 2008/09", mas a liga dela é a de 2009
(de janeiro a junho de 2009; o título da seção é "Primeira Divisão do Campeonato de Futebol de Macau 2009"): é a
edição 2009 (ARQUIVO_EXTRA; decisão do Guilherme de 23/12/2026, as temporadas de ano único com esse ano).

Cada página traz o ano inteiro do futebol de Macau: a liga é lida só no trecho dela (edicoes.FASES), com
pagina(tp, trecho). Formatos:
- tabela final (" 1.Lam Pak   14 12  2  0 52- 5 38  Champions"; "-.C.F.B. Macau   withdrew or excluded", sem números, fica
  de fora); tabela só com os jogos, os pontos e os gols (1999/00: " 2.Lam Pak   12   33-11  28", sem V/E/D), só com os
  jogos e os pontos (2002/03: " 1.Polícia ...   11   26") ou sem os gols (2003/04: "10  9  0  1   -   27"): o que
  falta fica None;
- jogos por data ("[Jan 4]" numa linha e "Alfândega      2-2 Va Luen" na de baixo, dentro das rodadas, "Round 1"); a
  data também no título da rodada ("Round 2 [Dec 2,3]"); os autores entre colchetes na linha de baixo
  ("  [Chong Kit Leong 47; Ho Wai Tong 17]");
- "awd" com "[awarded 0-3]" (jogo dado); "lt", "bt" e "drw" (o mandante perdeu, ganhou ou empatou; o placar não é
  conhecido, ou vem depois, "M Carlo  drw Serviços   4-4"), quase sempre "[inferred]" (tirado da tabela);
- jogo sem resultado ("Heng Tai   -  Autoridade M"), adiado ("ppd"), interrompido ("abd") e folga ("bye"): fora.
Datas: "[Dec 2,3]", "[Jan 27-29]", "[Feb 8?]", "[dates?]" e "[Dec]" não dão o dia exato: o jogo fica sem data e o texto
vai na observação (data_nota). O ano da data sem ano: o da temporada nas de ano civil; nas de dois anos (1999/00 a
2003/04, de novembro ou dezembro a abril; 2007/08, de dezembro de 2007 a maio de 2008), de julho a dezembro no ano de
início e de janeiro a junho no de fim.

Uso como biblioteca: pagina(temporada, trecho) -> {"tabelas": [...], "jogos": [...]}; texto(tp);
para ver: python coleta/mac-1/ler_rsssf.py <temporada>   (ex.: 2005; a página inteira)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "mac-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o|o/w)\s+({NOME})\s*(\[.*)$")
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(lt|bt|drw)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"
# tabela completa; "-." (sem posição) só com os números
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# tabelas incompletas das páginas antigas: só V/E/D do 1º (1999/00), sem os gols (2003/04), só os pontos (2002/03)
TABELA_SO_GOLS = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_GOLS = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+-\s+(-?\d+)\s*(.*)$")
TABELA_SO_PONTOS = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+(?:(\d+)\s+(\d+)\s+(\d+)\s+)?(-?\d+)\s*(.*)$")
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|unk|\?\?\?)(\s|$)")
# colchete de data que não dá o dia exato: dois dias, intervalo, "?", só o mês
DATA_VAGA = re.compile(r"\[\s*(dates?\s*\?|[A-Z][a-z]{2,8}\.?\s*(\d+\s*[,-]\s*\d+|\d+\s*\?|\d+,\s*[A-Z][a-z]+\s+\d+)?\??)\s*\]")

# temporada -> arquivo da RSSSF, pelo título da página ("Macao 1999/2000" -> "1999/00")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Macao (\d{4})(?:/(\d{2,4}))?", _t.strip())
        if _m and int(_m.group(1)) >= 1999:   # as páginas de 1952/53 a 1964/65 ficam fora do escopo
            ARQUIVO[_m.group(1) + (f"/{_m.group(2)[-2:]}" if _m.group(2) else "")] = _a
# a página "Macao 2008/09" (macao09.html) é a da liga de 2009
ARQUIVO_EXTRA = {"2009": "macao09.html"}
ARQUIVO.update(ARQUIVO_EXTRA)
ARQUIVO.pop("2008/09", None)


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
    """O ano de uma data sem ano: de julho a dezembro no ano de início; antes, no de fim."""
    ini, fim = anos(tp)
    if ini == fim:
        return ini
    return ini if mes >= 7 else fim


def _data(s: str, tp: str) -> str | None:
    """A data exata do colchete; None quando não há data ou ela é vaga (DATA_VAGA)."""
    if _vaga(s):
        return None
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def _vaga(s: str) -> str | None:
    """O colchete de data vaga ("[Dec 2,3]", "[Feb 8?]", "[dates?]", "[Dec]"), ou None."""
    m = DATA_VAGA.search(s)
    if not m:
        return None
    if re.fullmatch(r"\[\s*[A-Z][a-z]{2,8}\.?\s*\]", m.group(0)) and not re.match(
            r"(?i)\[\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", m.group(0)):
        return None   # "[inferred]" e outras notas
    if re.fullmatch(r"\[\s*[A-Z][a-z]{2,8}\.?\s*\d+\s*\]", m.group(0)):
        return None
    return m.group(0)


def _lado(s: str) -> list[tuple[str, int | None, str]] | None:
    """Os gols de um lado: "Keong Tai 51, 75, 80, Che Chi Man 65" -> [(nome, minuto, tipo)...]; "Ka Li Man 26pen" é
    pênalti; "Fulano og" ou "45og" gol contra; "Fulano (2)" são dois gols sem o minuto; o nome sem minuto é um gol;
    "90+2" fica 92; "~1" (minuto aproximado) fica 1; "Lee 1-1" e "0-3" (o placar depois do gol, 2003/04, 2007/08 e
    2009) são um gol sem o minuto, do jogador nomeado ou do anterior. None quando um item não se lê ("?")."""
    s = re.sub(r"~(\d)", r"\1", s)   # "Lei Fu Weng ~1"
    s = re.sub(r"\((\d+),\s*\d+\s*pen\)", r"(\1)", s)   # "(3, 1 pen)"
    s = re.sub(r"(\d)\s*\(\s*(pen|og|o\.g\.)\s*\)", r"\1\2", s)   # "45 (pen)"
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)   # "og 20"
    saida: list[tuple[str, int | None, str]] = []
    nome = None
    for item in (x.strip() for x in s.split(",")):
        if not item:
            continue
        pl = re.fullmatch(r"(.*?)\s*\b\d+-\d+", item)   # o gol que fez o placar, sem o minuto
        if pl:
            if pl.group(1).strip(" .'-"):
                nome = pl.group(1).strip(" .'-")
            elif nome is None:
                return None
            saida.append((nome, None, "normal"))
            continue
        item = re.sub(rf"^({L}[\w'. -]*?)\s+(pen|og)$", r"\1 (\2)", item)
        mm = re.fullmatch(r"(\d+)(?:\+(\d*))?\s*(pen|p|og|o\.g\.)?'?", item)
        if mm:   # minuto de mais um gol do jogador anterior
            if nome is None:
                return None
            tp = mm.group(3)
            saida.append((nome, int(mm.group(1)) + int(mm.group(2) or 0),
                          "contra" if tp and tp.startswith("o") else "penalti" if tp else "normal"))
            continue
        m = re.fullmatch(rf"({L}[\w'. -]*?)\s*(?:(\d+)(?:\+(\d*))?\s*(pen|p|og|o\.g\.)?'?)?\s*"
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
    """"[Chong Kit Leong 47; Ho Wai Tong 17]" -> ([(nome, minuto, tipo)...] do mandante, [...] do visitante); None
    quando não dá para separar os lados ou ler um gol. Os lados vêm separados por ";". O placar parcial no lugar do
    minuto ("[Cahu Koi Wá 1-0; Chiang Ioi 1-1, Chian Kin Hou 1-2]", 2003/04) é um gol sem o minuto."""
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
            return None
    else:   # um lado só
        s = s.replace(";", ",")
        lados = [s, ""] if gm else ["", s]
    saida = [_lado(x) if x.strip() else [] for x in lados]
    if saida[0] is None or saida[1] is None:
        return None
    return saida[0], saida[1]


def _tabela(linha: str, secao: str, i: int) -> dict | None:
    t = TABELA.match(linha)
    if t:
        return {"secao": secao, "pos": None if t.group(1) == "-" else int(t.group(1)), "nome": t.group(2).strip(),
                "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": int(t.group(9)), "obs": t.group(10).strip(),
                "_linha": i}
    t = TABELA_SEM_GOLS.match(linha)
    if t:
        return {"secao": secao, "pos": int(t.group(1)), "nome": t.group(2).strip(), "jogos": int(t.group(3)),
                "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)), "gp": None, "gc": None,
                "pontos": int(t.group(7)), "obs": t.group(8).strip(), "_linha": i}
    t = TABELA_SO_GOLS.match(linha)
    if t:
        return {"secao": secao, "pos": int(t.group(1)), "nome": t.group(2).strip(), "jogos": int(t.group(3)),
                "v": None, "e": None, "d": None, "gp": int(t.group(4)), "gc": int(t.group(5)),
                "pontos": int(t.group(6)), "obs": t.group(7).strip(), "_linha": i}
    t = TABELA_SO_PONTOS.match(linha)
    if t and int(t.group(3)) >= 5:
        return {"secao": secao, "pos": int(t.group(1)), "nome": t.group(2).strip(), "jogos": int(t.group(3)),
                "v": int(t.group(4)) if t.group(4) else None, "e": int(t.group(5)) if t.group(5) else None,
                "d": int(t.group(6)) if t.group(6) else None, "gp": None, "gc": None, "pontos": int(t.group(7)),
                "obs": t.group(8).strip(), "_linha": i}
    return None


def _autores_abaixo(linhas: list[str], i: int) -> tuple[str, int]:
    """Os autores na linha de baixo do jogo (entre colchetes, às vezes em duas linhas): (texto, próxima linha)."""
    k = i
    while k < len(linhas) and not linhas[k].strip():
        k += 1
    prox = linhas[k] if k < len(linhas) else ""
    if prox.strip().startswith("[") and prox[:1].isspace() and not mes_dia(prox) and not _vaga(prox):
        aut = prox.strip()
        while "]" not in aut and k + 1 < len(linhas) and linhas[k + 1].strip() and \
                not linhas[k + 1].strip().startswith("[") and not JOGO.match(linhas[k + 1]):
            k += 1
            aut += " " + linhas[k].strip()
        return aut, k + 1
    return "", i


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas e jogos do trecho (sem trecho: a página inteira, só para ver)."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos = [], []
    secao, data, nota = "", None, ""
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        x = _tabela(linha, secao, i)
        if x:
            tabelas.append(x)
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            k = i
            while "]" not in txt and k < len(linhas) and linhas[k].strip():   # a nota em duas linhas
                txt += " " + linhas[k].strip()
                k += 1
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                camp = re.search(r"abandoned at (\d+)-(\d+)", txt)
                jogos.append({"secao": secao, "data": _data(txt, tp) or data, "data_nota": nota,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)),
                              "awd": True, "campo": (int(camp.group(1)), int(camp.group(2))) if camp else None,
                              "sem_placar": None})
            continue
        sp = SEM_PLACAR.match(linha)
        if sp:
            resto = sp.group(4).strip()
            pl = re.match(r"^(\d+)-(\d+)\b", resto)
            jogos.append({"secao": secao, "data": data, "data_nota": nota, "mandante": sp.group(1).strip(),
                          "visitante": sp.group(3).strip(), "obs": resto, "linha": s, "autores": "",
                          "gm": int(pl.group(1)) if pl else None, "gv": int(pl.group(2)) if pl else None,
                          "awd": False, "campo": None, "sem_placar": None if pl else sp.group(2)})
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
            aut, i = _autores_abaixo(linhas, i)
            jogos.append({"secao": secao, "data": d, "data_nota": nota if d == data else "",
                          "mandante": j.group(1).strip(), "visitante": j.group(4).strip(), "obs": j.group(5).strip(),
                          "linha": s, "autores": aut, "gm": int(j.group(2)), "gv": int(j.group(3)), "awd": False,
                          "campo": None, "sem_placar": None})
            continue
        if s.startswith("[") or re.match(r"(?i)^(round|semi|final\b)(?!.*table)", s):
            vg = _vaga(s)
            d = None if vg else _data(s, tp)
            if re.match(r"(?i)^round", s):
                secao = s
                data, nota = d, vg or ""
                continue
            if d or vg or re.match(r"(?i)^\[\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", s):
                data, nota = d, vg or (s if not d else "")
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
    return {"tabelas": tabelas, "jogos": jogos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["gp"], x["gc"], x["pontos"], "|",
              x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["secao"][:20], x["data"], x["data_nota"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|",
              x["obs"][:30], "|", x["autores"][:50], x["sem_placar"] or "")
