"""Lê as páginas da RSSSF da liga do Quirguistão (data/coleta/kgz-1/rsssf/, pasta tablesk/ da RSSSF; a temporada de
cada página é o título dela, em rsssf/paginas.json: "Kyrgyzstan 2003" -> "2003"). Cópia adaptada do
coleta/tkm-1/ler_rsssf.py (o Turcomenistão, outra ex-república soviética, com páginas do mesmo jeito).

Cada página traz a liga e, depois, outras competições do ano (a copa, a supercopa, a 2ª divisão, a repescagem), que vão
para `fora`. As páginas de 2010 em diante começam por um índice ("Premier League", "Cup", "First League"), antes da
liga. A liga vem nestes formatos:
- tabela final (" 1.Alga Bishkek   22 18  2  2  70-16  38"; "-." para o excluído no meio da temporada; a linha sem número
  para o empatado, "   Polyot Bishkek  22 14 ..." em 1999);
- tabela de confrontos ("Crosstable", 1992 a 1996): a linha dos códigos ("ALG  SKA  ALA ...") e uma linha por clube
  (" 1. Alga Bishkek   XXX  3-0  4-2 ..."), mandante na linha; "+:-" e "-:+" são jogos dados (W.O.), que as tabelas
  finais contam por 3-0 (em 1994 a RSSSF dá também os "real goals", sem os gols dos W.O.);
- de 1997, a lista com o traço entre os clubes e o placar no fim ("Alga-PVO    - AiK         0:1"), com os autores entre
  parênteses e o minuto com apóstrofo ("(Asanov'17, Irgeshev'40/'45/'60 - Ubaydullayev'35, Bekir'89pen)"), às vezes
  em duas linhas;
- rodadas com os jogos ("Round 1 [Apr 24]", "CAG-Dinamo  3-0 Dordoy  [Obolbek uulu 3, Ivanov 58]"; a data também numa
  linha própria, "[Oct 13]"), os autores entre colchetes na mesma linha ou nas de baixo (1998: com o apóstrofo,
  "[Zhumagulov'28/'85, Salo'88]"; 2025 e 2026: ";" entre os lados);
- jogo dado: "Alay   awd Alga   [awarded 0-3; originally 1-0]" (com o placar dado), "Dinamo A-B awd Aldiyer [awarded,
  Aldiyer didn't appear]" (sem o placar: o 3-0 para quem compareceu), "Alay  w/o Neftchi" e "Neftchi  o/w Alay" (W.O. para
  o primeiro e para o segundo, em 2007: "awarded a 0-0 loss", a vitória sem gols);
- resultado sem placar: "CAG-Dinamo-MVD bt Dinamo A" (venceu), "X lt Y" (perdeu), "X drw Y" (empatou): a tabela da RSSSF
  conta o resultado e não os gols ("[*] missing goals one match").
O ano da data é o da temporada (a liga é de ano civil).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...]}; para ver:
python coleta/kgz-1/ler_rsssf.py <temporada>   (ex.: 2002)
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
from explicacoes import CONSERTA_TEXTO, CORTE  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "kgz-1" / "rsssf"
L = r"[^\W\d_]"   # letra (com as do quirguiz em letras latinas, de 2022 em diante: "Ş", "ı", "İ", "Ö", "ñ")
NOME = rf"(?:{L}|')[\w'.,&()/+ -]*?[\w.)'+]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?=\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
# 1997: "Alga-PVO    - AiK         0:1", "KVT Dinamo - Zhashtyk    5:2 (Asanov'17, ...)"
JOGO_TRACO = re.compile(rf"^\s*({NOME})\s+-\s+({NOME})\s+(\d+)\s*[:-]\s*(\d+)(?=\s|$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|awd awd)\s+({NOME})\s*(\[.*)?$")
# W.O. e resultado sem placar: "Alay  w/o Neftchi", "Neftchi  o/w Alay", "A bt B", "A lt B", "A drw B"; "A -/- B" é
# a derrota dada aos dois
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(w/o|o/w|bt|lt|drw|-/-)\s+({NOME})\s*(\[.*)?$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/+ -]|(?<=[\w -])\d)*?(?:{L}|[.)'+]|(?<=[\w -])\d)"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bcup\b|super ?cup|second division|first league|second level|natsional|uluttuk|"
                          r"division one|best player|promotion|federation|friendl|awards|topscorers|top scorers|"
                          r"relegation/promotion|^first division\b")
# "[?]", "[dates?]" e o intervalo da rodada ("[Sep 16-20]", 2009): a data fica vazia
SEM_DATA = re.compile(r"^\[\s*(\?|dates?\s*\?|date unknown|[A-Z][a-z]{2,8}\.? \d{1,2}\s*-\s*\d{1,2})\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|won|lst|w/o|o/w|ppd|rep|abd|awd|n/p|\?\?\?)(\s|$)")
# a nota entre colchetes que não é de autores: jogo dado, abandonado, campo neutro, adiado
NOTA = re.compile(r"(?i)^\[?\s*(awarded|abandoned|annulled|in [A-Z]|played|at [A-Z]|ppd|postponed|aet|\d+-\d+\s*pen|"
                  r"att\s*:|originally|replay|technical result|also reported|this was|result stood|both legs|"
                  r"missed pk|saved pk|match stopped|stopped|suspended|award of|awraded)")

# temporada -> arquivo da RSSSF, pelo título da página ("Kyrgyzstan 1992" -> "1992")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Kyrgyzstan (\d{4})", _t.strip())
        if _m:
            ARQUIVO[_m.group(1)] = _a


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
        except UnicodeDecodeError:
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    # o trecho da página que não é da liga e não tem título que o corte (explicacoes.CORTE: as rodadas soltas de 1996,
    # que repetem a tabela de confrontos com outros nomes)
    for marca in CORTE.get(tp, ()):
        i = t.find(marca)
        assert i >= 0, (tp, marca)
        j = t.find("\n\n\n", i)
        t = t[:i] + t[j if j > 0 else len(t):]
    return t


def _data(s: str, tp: str) -> str | None:
    if re.search(r"[A-Z][a-z]{2,8}\.? \d{1,2}\s*-\s*\d{1,2}\]", s):   # o intervalo da rodada ("[Sep 16-20]", 2009): sem a data
        return None
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    ini, fim = anos(tp)
    return datetime.date(ano_escrito or (ini if ini == fim or mes >= 8 else fim), mes, dia).isoformat()


_MES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
_MX = r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
_FAIXA = re.compile(rf"(?i)^{_MX}\s+\d{{1,2}}(?:\s*(?:,|-|&|/)\s*(?:{_MX}\s+)?\d{{1,2}})+\s*\??$")
_INCERTO = re.compile(rf"(?i)^{_MX}\s+\d{{1,2}}\s*\?$")


def marca_data(s: str, tp: str) -> dict:
    """A marca da data do 1º colchete de s (só o colchete inteiro de data): {"entre": (1º dia, último dia)} no intervalo
    da rodada ("[Jun 5,6]", "[Sep 16-20]"; D-228), {"incerto": dia} no dia com "?" ("[Sep 5?]"; D-246); {} nos outros."""
    m = re.search(r"\[([^\]]*)\]", s or "")
    if not m:
        return {}
    c = m.group(1).strip()
    ini, fim = anos(tp)
    iso = lambda mes, dia: datetime.date(ini if ini == fim or mes >= 8 else fim, mes, dia).isoformat()
    if _FAIXA.match(c):
        ps = re.findall(r"(?i)(?:([a-z]{3})[a-z]*\.?\s+)?(\d{1,2})", c)
        m1 = _MES[ps[0][0].lower()]
        m2 = next((_MES[a.lower()] for a, _ in reversed(ps) if a), m1)
        try:
            d1, d2 = iso(m1, int(ps[0][1])), iso(m2, int(ps[-1][1]))
        except ValueError:
            return {}
        return {"entre": (d1, d2)} if d2 > d1 else {}
    if _INCERTO.match(c):
        md = mes_dia("[" + c + "]")
        return {"incerto": iso(md[0], md[1])} if md else {}
    return {}


def _apostrofo(s: str) -> str:
    """O formato de 1997 e 1998 ("Irgeshev'40/'45/'60", "Bekir'89pen", "Teplyakov'57own") no formato comum
    ("Irgeshev 40, 45, 60", "Bekir 89 pen", "Teplyakov 57 og")."""
    s = re.sub(r"'(\d)", r" \1", s)
    s = re.sub(r"(?<=\d)\s*own\b", " og", s)
    s = re.sub(r"(?<=\d)(pen|og)\b", r" \1", s)
    s = re.sub(r"\s*/\s*(?=\d)", ", ", s)
    return s


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Malikov 57, 83, 88 pen - Bazarov 77]" -> ([(nome, minuto, tipo)...] do mandante, [...] do visitante); None
    quando não dá para separar os lados ou ler os nomes. Os lados vêm separados por " - " (de 2025 em diante, ";" separa
    os autores de cada lado: "Cristiano Santos 7; Mykyta Peterman 45+1") ou, em 2007, por ";"."""
    s = texto_.strip()
    if s.startswith(("[", "(")):
        s = s[1:]
    s = re.split(r"[\])]\s*$", s)[0] if re.search(r"[\])]\s*$", s) else s
    s = s.rsplit("]", 1)[0]
    s = _apostrofo(s)
    # o resto depois dos autores: público, pênalti perdido ou defendido, árbitro, expulsão
    # e, de 2025 em diante, o estádio ("... Vladyslav Chomutov 90. Manas"): a frase nova depois do último minuto
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Saved|Ref|Sent|Red)\b|\bAtt\s*:|\b(?:Missed|Saved) PK\b|(?<=\d)\.\s+(?=[^\W\d_])",
                 s)[0]
    s = re.sub(r"(?<=\d)\+(?!\d)", "", s)   # "90+" sem o acréscimo
    s = re.sub(r"\s*\((?:[^\W\d_][^\W\d_'.]{0,5})\)", "", s)   # o clube do gol contra ("Suleymanov(Z) 49 og")
    s = s.strip(" .;,")
    if not s:
        return None
    if gm and gv:
        lados = re.split(r"\s+-\s+|\s-(?=[^\W\d_])", s)
        if len(lados) != 2:   # 2007: ";" entre os lados ("[Orozaliev 13, Skidanov 30; Zhumagulov 83, Kasymov 85]")
            lados = s.split(";")
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols, ultimo = [], None
        for item in (x.strip() for x in re.split(r"[,;]", lado)):
            if not item:
                continue
            m = re.fullmatch(rf"((?:{L}|')[^\d?]*?)-(\d+)", item)
            if m:   # "Aleksandr Merzlikin-2" (sem o minuto)
                ultimo = m.group(1).strip(" .'-")
                gols += [(ultimo, None, "normal")] * int(m.group(2))
                continue
            m = re.fullmatch(rf"((?:{L}|')[^\d]*?)\s*((?:\d+(?:\+\d+)?\s*(?:pen|p|og|o\.g\.)?\s*)+)", item)
            if m and m.group(1).strip(" .'-"):
                ultimo = m.group(1).strip(" .'-")
                for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", m.group(2)):
                    tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                    gols.append((ultimo, int(mi) + int(ac or 0), tipo))
                continue
            m = re.fullmatch(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", item)
            if m and ultimo:   # "Malikov 57, 83": outro gol do de antes
                tipo = "contra" if m.group(3) and m.group(3).lower().startswith("o") else "penalti" if m.group(3) else "normal"
                gols.append((ultimo, int(m.group(1)) + int(m.group(2) or 0), tipo))
                continue
            m = re.fullmatch(rf"((?:{L}|')[^\d?]*?)(\s+(?:pen|og))?", item)
            if m and len(m.group(1).strip()) >= 3:   # "Chikishev" (um gol, sem o minuto; 2004 e 2007)
                ultimo = m.group(1).strip(" .'-")
                tipo = "penalti" if m.group(2) and "pen" in m.group(2) else "contra" if m.group(2) else "normal"
                gols.append((ultimo, None, tipo))
                continue
            return None   # "?", "???" ou outra coisa: sem autores
        saida.append(gols)
    return saida[0], saida[1]


def _cruzada(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """A tabela de confrontos cuja linha dos códigos ("ALG  SKA  ALA ...") é linhas[i]: os jogos e a linha onde ela
    termina. Cada linha de clube: " 1. Alga Bishkek   XXX  3-0  4-2 ..." (o número, o nome, as casas); "XXX" na
    diagonal; "+:-" é o jogo dado ao mandante e "-:+" ao visitante (W.O., 3-0 como contam as tabelas)."""
    cods = linhas[i].split()
    if len(cods) < 4 or not all(re.fullmatch(r"[A-Z]{2,4}", c) for c in cods):
        return [], i + 1
    linhas_t = []
    k = i + 1
    while k < len(linhas) and linhas[k].strip():
        m = re.match(r"^\s*\d+\.\s*(\S.*?)\s{2,}(XXX\s.*|\S+\s.*)$", linhas[k].rstrip())
        if not m:
            break
        tudo = linhas[k].split()
        cel = tudo[-len(cods):]
        # o nome pode terminar com uma casa colada ("Shakhtyor Task-Kumyr      0-10 0-6"): as casas são as últimas
        nome = re.sub(r"^\s*\d+\.\s*", "", linhas[k].rstrip())
        for c in reversed(cel):
            nome = nome.rstrip()
            assert nome.endswith(c), (linhas[k], c)
            nome = nome[:-len(c)]
        linhas_t.append((nome.strip(), cel))
        k += 1
    jogos = []
    if len(linhas_t) == len(cods):
        for a, (mand, cel) in enumerate(linhas_t):
            for b, c in enumerate(cel):
                if a == b:
                    continue
                r = re.fullmatch(r"(\d+)-(\d+)", c)
                if r:
                    jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": int(r.group(1)),
                                  "gv": int(r.group(2)), "awd": False, "vencedor": None, "marca": c})
                elif c in ("+:-", "-:+"):   # W.O.: as tabelas finais contam 3-0 (1994: "real goals" à parte)
                    jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": 3 if c == "+:-" else 0,
                                  "gv": 0 if c == "+:-" else 3, "awd": True, "vencedor": None, "wo": True, "marca": c})
                elif c in ("-:-",):
                    jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": None, "gv": None, "awd": True,
                                  "vencedor": None, "dupla": True, "marca": c})
    return jogos, k


def _k(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower())


def _nota_awd(txt: str, m: str, v: str) -> dict | None:
    """"[awarded 0-3; originally 1-0]": o placar dado; "[awarded 0-0 win to X]": a vitória sem gols; "[awarded, Aldiyer
    didn't appear]": o 3-0 para quem compareceu."""
    dado = re.search(r"(?i)awarded (\d+)\s*[-:]\s*(\d+)(?!\s*(?:win|loss))", txt)
    win = re.search(r"(?i)awarded 0-0 win to ([^;,\]]+)", txt)
    if win:
        quem = win.group(1).strip()
        lado = "m" if _k(quem)[:5] == _k(m)[:5] else "v" if _k(quem)[:5] == _k(v)[:5] else None
        return {"gm": None, "gv": None, "vencedor": lado}
    if dado:
        return {"gm": int(dado.group(1)), "gv": int(dado.group(2)), "vencedor": None}
    falta = re.search(r"(?i)([^\W\d_][\w' -]*?)\s+(?:didn't|did not|failed to) (?:appear|show)|([^\W\d_][\w' -]*?)\s+dns", txt)
    if falta:
        quem = _k(falta.group(1) or falta.group(2))
        if quem.endswith(_k(v)) or _k(v).startswith(quem[-6:]):
            return {"gm": 3, "gv": 0, "vencedor": None}
        if quem.endswith(_k(m)) or _k(m).startswith(quem[-6:]):
            return {"gm": 0, "gv": 3, "vencedor": None}
    return None


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas, jogos e tabelas de confrontos da página. Com trecho (as linhas de uma fase; parte2.py), lê só elas, sem
    o corte das outras competições."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos, cruzadas = [], [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    marca: dict = {}   # a marca da data corrente (marca_data: o intervalo da rodada, D-228; o dia com "?", D-246)
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        if re.match(r"(?i)^cross-?table", s) and not fora:
            k = i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            jj, fim = _cruzada(linhas, k)
            if jj:
                cruzadas.append([dict(j, titulo=secao or s, bloco=bloco) for j in jj])
                viu_liga = True
            i = fim
            continue
        logo = tabelas and tabelas[-1].get("_linha") == i - 1
        tsp = TABELA_SEM_POS.match(linha) if logo else None
        if tsp:
            g = [int(x) for x in tsp.groups()[1:8]]
            tabelas.append({"secao": secao, "bloco": bloco, "pos": tabelas[-1]["pos"], "nome": tsp.group(1).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6],
                            "obs": tsp.group(9).strip(), "fora": fora, "_linha": i, "empatado": True})
            continue
        t = TABELA.match(linha)
        if t:
            tabelas.append({"secao": secao, "bloco": bloco, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": t.group(2).strip(),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                            "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": int(t.group(9)),
                            "obs": t.group(10).strip(), "fora": fora, "_linha": i})
            viu_liga = viu_liga or not fora
            continue
        a = AWD.match(linha)
        if a:
            txt, k = a.group(3), i
            if txt is None:   # a nota na linha de baixo ("Abdış-Ata  awd  Bars" / "  [Awarded 0-0 win to Bars, ...]", 2026)
                while k < len(linhas) and not linhas[k].strip():
                    k += 1
                txt = linhas[k].strip() if k < len(linhas) and linhas[k].strip().startswith("[") else "["
                k += 1
            while "]" not in txt and k < len(linhas):   # a nota partida em duas linhas
                txt += " " + linhas[k].strip()
                k += 1
            i = k
            d = _nota_awd(txt, a.group(1), a.group(2))
            if not fora:
                if d is None:
                    raise SystemExit(f"jogo dado sem placar: {s!r} ({tp}; explicacoes.CONSERTA_TEXTO)")
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp) or data,
                              "marca_data": marca_data(txt, tp) if _data(txt, tp) else marca,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": d["gm"], "gv": d["gv"], "awd": True, "campo": None,
                              "vencedor": d["vencedor"]})
                viu_liga = True
            continue
        sp = SEM_PLACAR.match(linha) if not fora else None
        if sp:
            tipo, nota = sp.group(2), (sp.group(4) or "").strip(" []")
            j = {"secao": secao, "bloco": bloco, "fora": fora, "data": _data(nota, tp) or data,
                 "marca_data": marca_data(nota, tp) if _data(nota, tp) else marca,
                 "mandante": sp.group(1).strip(), "visitante": sp.group(3).strip(), "obs": nota, "linha": s,
                 "autores": "", "campo": None, "marca": tipo}
            if tipo == "-/-":   # "Neftchi  -/- Shoro  [Awarded 0-3 both]" (2004): a derrota dada aos dois
                j.update(gm=None, gv=None, awd=True, vencedor=None, dupla=True)
            elif tipo in ("w/o", "o/w"):   # W.O. (só em 2007: "awarded a 0-0 loss"): a vitória sem gols
                j.update(gm=None, gv=None, awd=True, vencedor="m" if tipo == "w/o" else "v", wo=True)
            else:   # o resultado sem o placar
                j.update(gm=None, gv=None, awd=False, vencedor={"bt": "m", "lt": "v", "drw": "e"}[tipo])
            jogos.append(j)
            viu_liga = True
            continue
        jt = JOGO_TRACO.match(linha) if not fora else None
        j = JOGO.match(linha) if not jt else None
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas não é jogo (pelas palavras do inglês)
        if (j or jt) and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by|the)\b", n)
                             for n in ((j or jt).group(1), (j or jt).group(2 if jt else 4))):
            j = jt = None
        if (j or jt) and not re.match(r"^\s*\d+\.", linha):
            if jt:
                mand, vis, gm, gv, resto = jt.group(1), jt.group(2), int(jt.group(3)), int(jt.group(4)), jt.group(5)
            else:
                mand, vis, gm, gv, resto = j.group(1), j.group(4), int(j.group(2)), int(j.group(3)), j.group(5)
            d = _data(resto, tp) or data
            mk = marca_data(resto, tp) if _data(resto, tp) else marca
            aut, obs = "", resto.strip()
            r0 = resto.strip()
            if r0.startswith("[") and not _data(r0, tp) and not NOTA.match(r0):
                # os autores na mesma linha, às vezes continuados nas de baixo
                aut, k = r0, i
                while "]" not in aut and k < len(linhas):
                    aut += " " + linhas[k].strip()
                    k += 1
                i, obs = k, ""
            elif r0.startswith("(") and not re.match(r"(?i)^\(\s*(awarded|annulled|abandoned)", r0):
                # 1997: os autores entre parênteses, com o minuto e apóstrofo, às vezes continuados nas de baixo
                aut, k = r0, i
                while aut.count("(") > aut.count(")") and k < len(linhas):
                    aut += " " + linhas[k].strip()
                    k += 1
                i, obs = k, ""
            else:
                k = i
                while k < len(linhas) and not linhas[k].strip():
                    k += 1
                prox = linhas[k].strip() if k < len(linhas) else ""
                if prox.startswith("[") and not _data(prox, tp) and not SEM_DATA.match(prox) and \
                        not re.match(r"(?i)^\[(played|postponed|moved|rescheduled)", prox):
                    aut = prox
                    while "]" not in aut and k + 1 < len(linhas):
                        k += 1
                        aut += " " + linhas[k].strip()
                    i = k + 1
            if NOTA.match(aut.lstrip("([")):   # "[Awarded; ...]" na linha de baixo: nota, não autores
                obs, aut = (obs + " " + aut).strip(), ""
            awd = bool(re.search(r"(?i)\bawarded\b|^\[?technical result", obs))
            campo = None
            dado = re.search(r"(?i)awarded (\d+)\s*-\s*(\d+)", obs)
            if dado and (int(dado.group(1)), int(dado.group(2))) != (gm, gv):
                campo, gm, gv = (gm, gv), int(dado.group(1)), int(dado.group(2))
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d, "marca_data": mk, "mandante": mand.strip(),
                          "visitante": vis.strip(), "obs": obs, "linha": s, "autores": aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo, "vencedor": None})
            viu_liga = viu_liga or not fora
            continue
        d = _data(s, tp)
        if d:
            data, marca = d, marca_data(s, tp)
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if FORA_DA_LIGA.search(cab) and viu_liga and not linha[:1].isspace() and trecho is None:
                    fora = True
            continue
        if SEM_DATA.match(s):
            data, marca = None, marca_data(s, tp)   # "[Sep 16-20]" (2009): sem a data, com o intervalo
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff|postponed|"
                        r"moved|rescheduled)", s):
                data, marca = None, {}
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at|"
                            r"postponed|moved|rescheduled|known scores|standings)", s):
                bloco = s
            if FORA_DA_LIGA.search(s) and viu_liga and trecho is None:
                fora = True
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": cruzadas}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|",
              x["autores"][:60], "|", x["obs"][:40])
    for c in p["cruzadas"]:
        print("C", c[0]["titulo"], len(c))
