"""Lê as páginas da RSSSF da liga de Hong Kong (data/coleta/hkg-1/rsssf/, pasta tablesh/ da RSSSF; a temporada de cada
página é o título dela, em rsssf/paginas.json: "Hongkong 1908/09" -> "1908/09", "Hongkong 1999/2000" -> "1999/00").

Cada página traz a liga (a "First Division" até 2013/14, a "Hong Kong Premier League" de 2014/15 em diante) e, depois, as
outras competições do ano (Senior Challenge Shield, Viceroy Cup, FA Cup, League Cup, a 2ª e a 3ª divisões, prêmios), que
vão para `fora`. As páginas de 2009/10 em diante começam por um índice ("First Division", "Cup Tournaments", "Second
Division"), antes da liga; de 2014/15 em diante a "First Division" é a 2ª divisão. A liga vem nestes formatos:
- tabela final (" 1.Seiko               22  19  3  0  60-13  41  Champions"; o empatado na posição sem o número, "   Naval
  Yard ...", 1909/10; os empates decididos nos pênaltis em 1987/88 e 1988/89, "19  5/2  1": 5 ganhos e 2 perdidos, que
  viram 7 empates e ficam em EMPATES_PEN; pontos com meio ponto nas fases finais de 1997/98 a 2000/01, "26,5", "27.5",
  que ficam em `meio` e sem o número);
- tabela de confrontos sem data (1963/64: "Cross-Table:", a linha dos códigos "Kit  Hap Sou ..." e "xxx" na diagonal;
  `_cruzada`) e com a data de cada jogo (1995/96 a 1999/2000: "1-3 (30/10)", colunas separadas por tabulação, a diagonal
  em branco; `_cruzada_datas`; "3-0*" é jogo dado). O ano da data sai da temporada (julho a dezembro no primeiro ano);
- rodadas com os jogos ("Round 1", "[Aug 12]", "Happy Valley  1-1 South China"; de 2000/01 em diante).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...]}; para ver:
python coleta/hkg-1/ler_rsssf.py <temporada>   (ex.: 1997/98)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "hkg-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/ \"-]*?[\w.)'\"]"   # 'HMS "Curlew"' (1921/22)
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
JOGO_2 = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NOME_T = rf"(?:{L}|'|\")(?:{L}|['.,&()/ \"-]|(?<=[\w -])\d)*?(?:{L}|[.)'\"]|(?<=[\w -])\d)"
PTS = r"(-?\d+(?:[.,]5)?)"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+{PTS}(?!\d)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+{PTS}(?!\d)\s*(.*)$")
# os empates decididos nos pênaltis (1987/88 e 1988/89): " 1.Happy Valley   27  19  5/2  1  52-10  69"
EMPATE_PEN = re.compile(r"^(\s*\d+\.\S.*?\s+\d+\s+\d+)\s+(\d+)/(\d+)(\s+\d+\s+\d+\s*-)")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|super ?cup|shield|viceroy|second (division|level)|third (division|level)|"
                          r"fourth (division|level)|\bdivision\s*(2|3|ii|iii|two|three)\b|"
                          r"promotion|relegation playoff against|tournament|friendl|top ?scorers?|awards?|footballer|"
                          r"gala match|charity|interport|asian|playoff against|season play-?off|promotion play-?off")
AUTORES_SOLTOS = re.compile(r"^[A-Z][A-Za-z'. -]+(?:\s*\(o\.?g\.?\))?\s+\d{1,3}\b[\w\s,;.()'+-]*$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|ann|n/p|\?\?\?)(\s|$)")
# a célula da tabela de confrontos com a data: "1-3 (30/10)", "3-0* (4/5)", "1-1(3/3)"
CELULA_DATA = re.compile(r"(\d+)\s*-\s*(\d+)(\*?)\s*\((\d{1,2})/(\d{1,2})\)")
CODIGOS = re.compile(r"^\s*(?:[A-Z0-9][A-Za-z0-9&.]{0,4}\s+){2,}[A-Z0-9][A-Za-z0-9&.]{0,4}\s*$")

# temporada -> arquivo da RSSSF, pelo título da página ("Hongkong 1999/2000" -> "1999/00")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Hongkong (\d{4})/(\d{2,4})", _t.strip())
        if _m:
            ARQUIVO[f"{_m.group(1)}/{_m.group(2)[-2:]}"] = _a
# primeiro mês do primeiro ano, quando não é agosto
JANELA: dict[str, int] = {}
SEM_HIFEN: set = set()
VOLTA_A_LIGA = re.compile(r"(?i)^(hong kong premier league|first division|division 1)$")
# o índice do começo das páginas de 2009/10 em diante ("First Division / Cup Tournaments / Second Division"): o título da
# liga só vale depois dele, quando aparece pela segunda vez
INDICE = re.compile(r"(?i)^(cup tournaments|second division|third division|fourth division|first division|"
                    r"hong kong premier league)$")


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
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    # as tabelas de confrontos com a data usam tabulação entre as colunas: fica a tabulação (a leitura é pelas células);
    # no resto, a tabulação vira espaços
    linhas = []
    for l in t.split("\n"):
        linhas.append(l if CELULA_DATA.search(l) else l.replace("\t", "    "))
    t = "\n".join(linhas)
    t = re.sub(r"(?m)^(\s*\d+\.\S.*?\S)\s+\[\*\d*\](?=\s+\d+\s+\d+\s+\d+)", r"\1", t)
    t = "\n".join(EMPATE_PEN.sub(lambda m: f"{m.group(1)} {int(m.group(2)) + int(m.group(3))}{m.group(4)}", l)
                  for l in t.split("\n"))
    return t


def empates_penaltis(tp: str) -> dict[str, tuple[int, int]]:
    """{nome na tabela: (empates ganhos nos pênaltis, perdidos)} (1987/88 e 1988/89)."""
    arq = PASTA / ARQUIVO.get(tp, "-")
    if not arq.exists():
        return {}
    t = html.unescape(re.sub(r"<[^>]+>", "", arq.read_bytes().decode("utf-8", "replace")))
    saida = {}
    for l in t.split("\n"):
        m = EMPATE_PEN.match(l)
        if m:
            nome = re.match(r"^\s*\d+\.(.*?)\s+\d+\s+\d+$", m.group(1)).group(1).strip()
            saida[nome] = (int(m.group(2)), int(m.group(3)))
    return saida


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= JANELA.get(tp, 7) else fim


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Yau Kin Wai 77og]", "[Nome A 1, Nome B 43; Nome C 41]" -> ([(nome, minuto, tipo)...] do mandante, [...] do
    visitante); None quando não dá para separar os lados. Os lados vêm separados por ";" ou " - "."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\((\s*\d+'[^()]*)\)",
               lambda m: " " + re.sub(r"o\.g\.?", "og", m.group(1).replace("pen.", "pen")).replace("'", "").replace(";", ","), s)
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Ref|Sent|Red)\b|\bAtt\s*:", s)[0]
    s = re.sub(r"\s*\((?:[A-Za-z'][A-Za-z'.]{0,5})\)", "", s)
    s = re.sub(r"([A-Za-z'.])\s*,\s*(\d)", r"\1 \2", s)
    if not s.strip():
        return None
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            lados = re.split(r"\s+[-–]\s+", s)
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols = []
        for parte in re.finditer(r"([A-Za-z'][^\d;,()]*?)\s+((?:\d+(?:\+\d+)?\s*(?:pen|p|og|o\.g\.)?\s*,?\s*)+)", lado):
            nome = parte.group(1).strip(" .'-;")
            if not nome or nome.lower() in ("og", "pen"):
                continue
            for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", parte.group(2)):
                tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                gols.append((nome, int(mi) + int(ac or 0), tipo))
        saida.append(gols)
    return saida[0], saida[1]


def _cruzada(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """A tabela de confrontos sem data cuja linha dos códigos ("Kit  Hap Sou ...") é linhas[i] (1963/64): os jogos e a
    linha onde ela termina. A linha cheia é lida pelos espaços; "xxx" na diagonal."""
    cab = linhas[i].rstrip()
    pos = [m.start() for m in re.finditer(r"\S+", cab)]
    if len(pos) < 4:
        return [], i + 1
    linhas_t = []
    k = i + 1
    while k < len(linhas) and linhas[k].strip():
        l = linhas[k].rstrip()
        nome = l[:pos[0]].strip()
        if not nome or not re.match(r"[A-Za-z']", nome):
            break
        cel = l[pos[0]:].split()
        if "xxx" not in cel:
            break
        linhas_t.append((nome, cel))
        k += 1
    jogos = []
    if len(linhas_t) == len(pos):
        for a, (mand, cel) in enumerate(linhas_t):
            for b, c in enumerate(cel):
                r = re.match(r"^(\d+)\s*([-a*])\s*(\d+)$", c)
                if a == b or not r:
                    continue
                jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": int(r.group(1)), "gv": int(r.group(3)),
                              "awd": r.group(2) == "a", "marca": c, "data": None, "ia": a, "ib": b})
    return jogos, k


def _cruzada_datas(linhas: list[str], i: int, tp: str) -> tuple[list[dict], int]:
    """A tabela de confrontos com a data de cada jogo (1995/96 a 1999/2000), com a linha dos códigos em linhas[i]: as
    linhas seguintes são "Nome<tab>1-3 (30/10)<tab>...", com a casa da diagonal em branco; as células de cada linha vão,
    na ordem, para as colunas que não são a da diagonal (as linhas e as colunas estão na mesma ordem)."""
    n = len(linhas[i].split())
    linhas_t = []
    k = i + 1
    while k < len(linhas) and CELULA_DATA.search(linhas[k]):
        l = linhas[k]
        m0 = CELULA_DATA.search(l)
        nome = l[:m0.start()].strip()
        cel = list(CELULA_DATA.finditer(l))
        linhas_t.append((nome, cel))
        k += 1
    jogos = []
    if len(linhas_t) == n and all(len(c) == n - 1 for _, c in linhas_t):
        for a, (mand, cel) in enumerate(linhas_t):
            cols = [b for b in range(n) if b != a]
            for b, c in zip(cols, cel):
                mes, dia = int(c.group(5)), int(c.group(4))
                data = datetime.date(ano_da_data(mes, tp), mes, dia).isoformat()
                jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": int(c.group(1)), "gv": int(c.group(2)),
                              "awd": c.group(3) == "*", "marca": c.group(0), "data": data, "ia": a, "ib": b})
    else:
        raise SystemExit(f"{tp}: tabela de confrontos com {len(linhas_t)} linhas para {n} códigos: "
                         f"{[(x, len(c)) for x, c in linhas_t]}")
    return jogos, k


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas, jogos e tabelas de confrontos da página. Com trecho (as linhas de uma fase; parte2.py), lê só elas, sem
    o corte das outras competições."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos, cruzadas = [], [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    fora_por = ""
    intervalo = ""
    data2 = None
    # o índice do começo da página (2009/10 em diante): os títulos dele não cortam a leitura
    tem_indice = trecho is None and any(re.match(r"(?i)^cup tournaments$", l.strip()) for l in linhas[:20])
    no_indice = tem_indice
    premier = any(l.strip() == "Hong Kong Premier League" for l in linhas[:20])
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        if no_indice:
            if INDICE.match(s) or s.startswith("Hongkong") or "|" in s:
                # o título da liga pela segunda vez: o índice acabou
                if re.match(r"(?i)^(first division|hong kong premier league)$", s) and \
                        sum(1 for l in linhas[:i] if l.strip() == s) >= 2:
                    no_indice = False
                    secao = bloco = s
                continue
            no_indice = False
        # a tabela de confrontos (com o título "Cross-Table:" ou só a linha dos códigos)
        cab = None
        if re.match(r"(?i)^cross-table", s):
            k = i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            cab = k
        elif CODIGOS.match(linha) and i < len(linhas) and CELULA_DATA.search(linhas[i]):
            cab = i - 1
        if cab is not None and (not fora or trecho is not None):
            if cab + 1 < len(linhas) and CELULA_DATA.search(linhas[cab + 1]):
                jj, fim = _cruzada_datas(linhas, cab, tp)
            else:
                jj, fim = _cruzada(linhas, cab)
            if jj:
                cruzadas.append([dict(j, titulo=secao) for j in jj])
                viu_liga = True
            i = fim
            continue
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1 or trecho is not None and
                            tabelas[-1].get("_linha") == i - 2 and re.fullmatch(r"[\s-]*", linhas[i - 2]))
        tsp = TABELA_SEM_POS.match(linha) if logo else None
        if tsp:
            g = [int(x) for x in tsp.groups()[1:7]]
            pts, meio = _pontos(tsp.group(8))
            tabelas.append({"secao": secao, "bloco": bloco, "pos": tabelas[-1]["pos"], "nome": tsp.group(1).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": pts,
                            "meio": meio, "obs": tsp.group(9).strip(), "fora": fora, "_linha": i, "empatado": True})
            continue
        t = TABELA.match(linha)
        if t:
            pts, meio = _pontos(t.group(9))
            tabelas.append({"secao": secao, "bloco": bloco, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": t.group(2).strip().strip('"'),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                            "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": pts, "meio": meio,
                            "obs": t.group(10).strip(), "fora": fora, "_linha": i})
            viu_liga = viu_liga or not fora
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            k = i
            while "]" not in txt and k < len(linhas) and linhas[k].startswith(" "):   # a nota continua nas linhas de baixo
                txt += " " + linhas[k].strip()
                k += 1
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                orig = re.search(r"originally (\d+)\s*-\s*(\d+)", txt)
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(orig.group(1)), int(orig.group(2))) if orig else None})
                viu_liga = viu_liga or not fora
            continue
        j2 = JOGO_2.match(linha)
        if j2 and not fora:
            base = {"secao": secao, "bloco": bloco, "fora": fora, "obs": j2.group(7).strip(), "linha": s, "awd": False,
                    "campo": None, "autores": ""}
            jogos.append(dict(base, data=data, mandante=j2.group(1).strip(), visitante=j2.group(6).strip(),
                              gm=int(j2.group(2)), gv=int(j2.group(3)), perna=1))
            jogos.append(dict(base, data=data2, mandante=j2.group(6).strip(), visitante=j2.group(1).strip(),
                              gm=int(j2.group(5)), gv=int(j2.group(4)), perna=2))
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by)\b", n)
                     for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            proprio = _data(j.group(5), tp)
            d = proprio or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp) and not SEM_DATA.match(prox) and linhas[k][:1].isspace():
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            obs = j.group(5).strip()
            awd = bool(re.search(r"(?i)\bawarded\b", aut + " " + obs))
            gm, gv = int(j.group(2)), int(j.group(3))
            campo = None
            dado = re.search(r"(?i)awarded (\d+)\s*-\s*(\d+)", aut + " " + obs)
            if dado and (int(dado.group(1)), int(dado.group(2))) != (gm, gv):
                campo, gm, gv = (gm, gv), int(dado.group(1)), int(dado.group(2))
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": "" if awd else aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo, "intervalo": ""})
            viu_liga = viu_liga or not fora
            continue
        d = _data(s, tp)
        if d:
            data = d
            dd = re.search(r"\]\s*and\s+\d+\s*(\[[^\]]*\])", s)
            data2 = _data(dd.group(1), tp) if dd else None
            cab_ = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab_ and not cab_.startswith("["):
                secao = cab_
                if FORA_DA_LIGA.search(cab_) and viu_liga and cab_[:1].isupper() and trecho is None and not linha[:1].isspace():
                    fora, fora_por = True, cab_
            continue
        if SEM_DATA.match(s):
            data, intervalo = None, ""
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff|moved match|"
                        r"championship play-?off)|.*\breplay\b", s):
                data, intervalo = None, ""
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at|moved match)", s):
                bloco = s
            if VOLTA_A_LIGA.match(s) and not (premier and s.lower() == "first division"):
                fora = False
            elif re.match(r"(?i)^first division$", s) and premier and viu_liga and trecho is None:
                fora, fora_por = True, s   # 2014/15 em diante: a "First Division" é a 2ª divisão
            elif FORA_DA_LIGA.search(s) and viu_liga and trecho is None and not re.match(r"(?i)^first division$", s):
                fora, fora_por = True, s
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": cruzadas}


def _pontos(s: str) -> tuple[int | None, str]:
    """"41" -> (41, ""); "26,5" -> (None, "26,5") (o meio ponto das fases finais de 1997/98 a 2000/01)."""
    if re.search(r"[.,]5$", s):
        return None, s.replace(".", ",")
    return int(s), ""


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], x["meio"], "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:50])
    for c in p["cruzadas"]:
        print("C", c[0]["titulo"], len(c), c[0])
