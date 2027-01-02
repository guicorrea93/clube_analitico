"""Lê as páginas da RSSSF da liga do Tajiquistão (data/coleta/tjk-1/rsssf/, pasta tablest/ da RSSSF; a temporada de
cada página é o título dela, em rsssf/paginas.json: "Tajikistan 2003" -> "2003"). Cópia adaptada do
coleta/tkm-1/ler_rsssf.py (que veio do vie-1).

Cada página traz a liga e, depois, outras competições do ano (a copa, a supercopa, a copa da federação "FFT Cup", a
copa da liga, a 2ª e a 3ª divisões "Liga Avval"/"Pervaya Liga"/"Vtoraya Liga"/"Ligai Yakum", a repescagem), que vão
para `fora`. As páginas de 2010 em diante começam por um índice ("Tajik Championship", "Tajik Cup", "Liga Avval"), antes
da liga; o corte só vale depois de ver a liga. A liga vem nestes formatos:
- tabela final (" 1.Pamir Dushanbe        20 16  1  3  61-15  33"), às vezes repetida no fim da página;
- rodadas com os jogos ("Round 1 [Mar 11]", "Nuri Vakhsh   1-6 Khuja Karimov"; a data também numa linha própria,
  "[Apr 6]"), os autores entre colchetes na mesma linha ou nas de baixo ("[Odinayev 10, 56, Ashurmamadov 62 - Shishkov
  13]"), às vezes partidos em várias linhas, e, de 2007 em diante, com o público ("Att: 500") e a cidade ("In Hisor");
- de 1997 e 1998, a lista com o traço entre os clubes e o placar no fim ("Sitora      - Bokhtar        3:1");
- jogos sem placar, só com o resultado ("Ravshan       bt. FK Khujand", "Lokomotiv lt. Khuja Karim", "Aviator     drw
  Vahsh"): entram sem os gols, com o resultado ("esp": "vit_m", "vit_v" ou "emp"; regra comum (a) da revisão de
  02/01/2027, como o coleta/alg-1); "bye", "n/p", "ppd" ficam de fora;
- jogo dado: "Ravshan     3-0 Lokomotiv   [awarded; away team didn't appear]" ou "Nuri Vakhsh   awd Isravshan   [both
  teams awarded an 0-3 loss]" (a derrota dada aos dois).
- 2010: o placar sem o hífen, com o travessão  do cp1252 ("Energetik    11 SSKA Pomir"), que vira "-".
O ano da data é o da temporada (a liga é de ano civil).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...]}; para ver:
python coleta/tjk-1/ler_rsssf.py <temporada>   (ex.: 2002)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "tjk-1" / "rsssf"
L = r"[^\W\d_]"   # letra (com os diacríticos do tajique latino: "ö", "ç", "ş")
NOME = rf"(?:{L}|')[\w'.,&()/+ -]*?[\w.)'+]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?=\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
# 1996 a 1998/99: "Bezmeyin  - Nissa     0:2", "Nebitchi - Dagdan 3-2 [D.Meredov 49 pen, ...]"
JOGO_TRACO = re.compile(rf"^\s*({NOME})\s+-\s+({NOME})\s+(\d+)\s*[:-]\s*(\d+)(?=\s|$)(.*)$")
# "abd" (abandonado) só vale como jogo dado quando a nota diz o resultado dado ("[abandoned at 1-1 in 81'; awarded 0-0
# loss to both]", 2012); sem a nota, _nota_awd não acha nada e o jogo fica de fora
# "-/-" é a derrota dada aos dois ("Uroteppa    -/- Saf.Karimov  [Awarded 0-3 against both]", 2004)
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o|abd|-/-)\s+({NOME})\s*(\[.*)$")
# só o resultado, sem o placar: "Ravshan       bt. FK Khujand" (o mandante venceu), "Lokomotiv     lt. Khuja Karim" (o
# visitante venceu), "Aviator     drw Vahsh" (empate); regra comum (a) de 02/01/2027
SO_RESULTADO = re.compile(rf"^\s*({NOME})\s+((?:bt|lt|drw)\.?)\s+({NOME})\s*(\[.*)?$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/+ -]|(?<=[\w -])\d)*?(?:{L}|[.)'+]|(?<=[\w -])\d)"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bcup\b|super ?cup|liga avval|pervaya liga|vtoraya liga|first league|second league|"
                          r"division one|\bjomi\b|superjomi|ligai (?:jakumi|yakum)|best player|promotion|relegation play|"
                          r"friendl|awards|top ?scorers|federation")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|won|lst|w/o|o/w|ppd|rep|abd|awd|n/p|\?\?\?)(\s|$)")
# a nota entre colchetes que não é de autores: jogo dado, abandonado, campo neutro, adiado
NOTA = re.compile(r"(?i)^\[?\s*(awarded|abandoned|annulled|in [A-Z]|played|at [A-Z]|ppd|postponed|aet|\d+-\d+\s*pen|"
                  r"att\s*:|originally|replay|technical result|also reported|this was|result stood)")

# temporada -> arquivo da RSSSF, pelo título da página ("Tajikistan 2003" -> "2003")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Tajikistan (\d{4})(?:/(\d{2,4}))?", _t.strip())
        if _m:
            ARQUIVO[_m.group(1) + (f"/{_m.group(2)[-2:]}" if _m.group(2) else "")] = _a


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
        except UnicodeDecodeError:   # latin-1, com as letras tajiques em entidades HTML
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def _data(s: str, tp: str) -> str | None:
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
    da rodada ("Round 7 [Jun 2,3]", "Round 36 [Nov 27-28]"; D-228), {"incerto": dia} no dia com "?" ("[Oct 6?]"; D-246); {} nos outros."""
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


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Airapetyan 2, Valkov(N) 75 og - Dayanch Urazov 11, Seyidov 26]" -> ([(nome, minuto, tipo)...] do mandante,
    [...] do visitante); None quando não dá para separar os lados ou ler os nomes. Os lados vêm separados por " - " (e,
    de 2025 em diante, os autores de cada lado por ";") ou, nas páginas antigas, por ";". Sem o minuto, "A.Meredov-2" são
    dois gols e "V.Alekperov", um (2003); "Shikhiyev-pen" é um pênalti."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    # o resto depois dos autores: público, pênalti perdido ou defendido, árbitro, expulsão e, de 2025 em diante, o
    # estádio ("... Welmyrat Ballakow 67. Aşgabat, ..."): a frase nova depois do último minuto
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Saved|Ref|Sent|Red)\b|\bAtt\s*:|\b(?:Missed|Saved) PK\b|(?<=\d)\.\s+(?=[^\W\d_])|"
                 r"(?<=pen)\.\s+(?=[^\W\d_])|(?<=og)\.\s+(?=[^\W\d_])",
                 s)[0]
    s = re.sub(r"\s*\((?:[^\W\d_][^\W\d_'.]{0,5})\)", "", s)   # o clube do gol contra ("Valkov(N) 75 og", "(Asg)")
    s = s.strip(" .;,")
    if not s:
        return None
    if gm and gv:
        lados = re.split(r"\s+-\s+", s)
        if len(lados) != 2:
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
            m = re.fullmatch(rf"((?:{L}|')[^\d]*?)\s+((?:\d+(?:\+\d+)?\s*(?:pen|p|og|o\.g\.)?\s*)+)", item)
            if m:
                ultimo = m.group(1).strip(" .'-")
                for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", m.group(2)):
                    tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                    gols.append((ultimo, int(mi) + int(ac or 0), tipo))
                continue
            m = re.fullmatch(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", item)
            if m and ultimo:   # "Bagdasaryan 83, 90+2": outro gol do de antes
                tipo = "contra" if m.group(3) and m.group(3).lower().startswith("o") else "penalti" if m.group(3) else "normal"
                gols.append((ultimo, int(m.group(1)) + int(m.group(2) or 0), tipo))
                continue
            m = re.fullmatch(rf"((?:{L}|')[^\d?]*?)-(\d+|pen)", item)
            if m:   # "A.Meredov-2", "Shikhiyev-pen" (sem o minuto)
                ultimo = m.group(1).strip(" .'-")
                n = 1 if m.group(2) == "pen" else int(m.group(2))
                gols += [(ultimo, None, "penalti" if m.group(2) == "pen" else "normal")] * n
                continue
            m = re.fullmatch(rf"((?:{L}|')[^\d?]*?)(\s+(?:pen|og))?", item)
            if m and len(m.group(1).strip()) >= 3:   # "V.Alekperov" (um gol, sem o minuto)
                ultimo = m.group(1).strip(" .'-")
                tipo = "penalti" if m.group(2) and "pen" in m.group(2) else "contra" if m.group(2) else "normal"
                gols.append((ultimo, None, tipo))
                continue
            return None   # "?", "???" ou outra coisa: sem autores
        saida.append(gols)
    return saida[0], saida[1]


def _cruzada(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """A tabela de confrontos cuja linha dos códigos ("KOP  NEB  AKH ...") é linhas[i]: os jogos e a linha onde ela
    termina. Cada linha de clube: " 1. Kopetdag Ashabad   XXX  0-1  1-0 ..." (o número, o nome, as casas); "XXX" na
    diagonal; "+:-" é o jogo dado ao mandante e "-:+" ao visitante, sem placar (W.O.)."""
    cods = linhas[i].split()
    if len(cods) < 4 or not all(re.fullmatch(r"[A-ZÜÖÇŞÄÝ]{2,4}", c) for c in cods):
        return [], i + 1
    linhas_t = []
    k = i + 1
    while k < len(linhas) and linhas[k].strip():
        m = re.match(r"^\s*\d+\.\s*(\S.*?)\s{2,}(XXX\s.*|\S+\s.*)$", linhas[k].rstrip())
        if not m:
            break
        cel = m.group(2).split()
        nome = m.group(1).strip()
        # o nome pode terminar com uma casa colada ("Kolhozchi Turkmen-Kala  1-14 0-2", no tkm-1): as casas são as últimas
        if len(cel) != len(cods):
            tudo = linhas[k].split()
            cel = tudo[-len(cods):]
        linhas_t.append((nome, cel))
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
                elif c in ("+:-", "-:+"):
                    jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": None, "gv": None, "awd": True,
                                  "vencedor": "m" if c == "+:-" else "v", "marca": c})
    return jogos, k


def _nota_awd(txt: str, m: str, v: str) -> dict | None:
    """"[awarded 0-0 win to Balkan]": a vitória sem gols; "[awarded 3-0; ...]", "[awarded 0-3, ...]": o placar dado."""
    # "[both teams awarded an 0-3 loss]" (1999), "[Awarded 0-3 against both]" (2004), "awarded 0-0 loss to both" (2012)
    if re.search(r"(?i)\bboth\b", txt) and re.search(r"(?i)\bloss\b|\bagainst\b", txt):
        return {"gm": None, "gv": None, "vencedor": None, "dupla": True}
    dado = re.search(r"(?i)awarded (\d+)\s*[-:]\s*(\d+)(?!\s*(?:win|loss))", txt)
    win = re.search(r"(?i)awarded 0-0 win to ([^;,\]]+)", txt)
    if win:
        quem = win.group(1).strip()
        k = lambda s: re.sub(r"[^a-z]", "", s.lower())[:5]
        lado = "m" if k(quem) == k(m) else "v" if k(quem) == k(v) else None
        return {"gm": None, "gv": None, "vencedor": lado}
    if dado:
        return {"gm": int(dado.group(1)), "gv": int(dado.group(2)), "vencedor": None}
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
                cruzadas.append([dict(j, titulo=secao or s) for j in jj])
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
        sr = SO_RESULTADO.match(linha) if not fora else None
        if sr:
            nota = (sr.group(4) or "").strip()
            # o colchete só com o mês na linha de cima ("[Dec ?]", 2006; a leitura do jogo de cima o toma como nota): o
            # dia não se sabe
            ant = next((x.strip() for x in reversed(linhas[:i - 1]) if x.strip()), "")
            so_mes = ant if re.fullmatch(r"\[\s*[A-Za-z]{3}\s*\?\s*\]", ant) else ""
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(nota, tp) or (None if so_mes else data),
                          "marca_data": marca_data(nota, tp) if _data(nota, tp) else {} if so_mes else marca,
                          "mandante": sr.group(1).strip(), "visitante": sr.group(3).strip(),
                          "obs": nota.strip(" []") or (f"a página dá só o mês, sem o dia: {so_mes}" if so_mes else ""),
                          "linha": s, "autores": "", "gm": None, "gv": None, "awd": False, "campo": None,
                          "vencedor": None, "esp": {"bt": "vit_m", "lt": "vit_v", "drw": "emp"}[sr.group(2).rstrip(".")],
                          "marca_resultado": sr.group(2)})
            viu_liga = True
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            k = i
            while "]" not in txt and k < len(linhas):   # a nota partida em duas linhas (2015)
                txt += " " + linhas[k].strip()
                k += 1
            i = k
            d = _nota_awd(txt, a.group(1), a.group(2))
            if d and not fora:
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp) or data,
                              "marca_data": marca_data(txt, tp) if _data(txt, tp) else marca,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": d["gm"], "gv": d["gv"], "awd": True, "campo": None,
                              "vencedor": d["vencedor"], "dupla": d.get("dupla", False)})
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
            elif r0.startswith("("):   # 1997/98: os autores entre parênteses, com o minuto e apóstrofo
                aut, obs = "", r0
            else:
                k = i
                while k < len(linhas) and not linhas[k].strip():
                    k += 1
                prox = linhas[k].strip() if k < len(linhas) else ""
                if prox.startswith("[") and not _data(prox, tp) and not SEM_DATA.match(prox):
                    aut = prox
                    while "]" not in aut and k + 1 < len(linhas):
                        k += 1
                        aut += " " + linhas[k].strip()
                    i = k + 1
            if NOTA.match(aut):   # "[Awarded; Ahal left the field at '70]" na linha de baixo: nota, não autores
                obs, aut = (obs + " " + aut).strip(), ""
            awd = bool(re.search(r"(?i)\bawarded\b|^\[?technical result", obs))   # "[Technical result]" (2025)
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
            data, marca = None, {}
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
                            r"postponed|moved|rescheduled|known scores)", s):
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
