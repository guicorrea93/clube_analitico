"""Lê as páginas da RSSSF da liga do Iêmen (data/coleta/yem-1/rsssf/, pasta tablesy/ da RSSSF; a temporada de cada
página é o título dela, em rsssf/paginas.json: "Yemen 1990/91" -> "1990/91", "Yemen 1999/2000" -> "1999/00", "Yemen
2002" -> "2002"). Exceção: a yemen2022.html tem o título "Yemen 2021/22", mas a liga foi jogada de setembro a novembro
de 2021 e a lista de campeões a chama de "2021" (ARQUIVO_EXTRA). As páginas do Iêmen do Norte e do Sul (yemen81, yemen84,
yemen90), de Áden colonial (yemenadenhist) e da 2025/26 (yemen2026, suspensa) ficam fora.

Cada página traz a liga e, depois, as outras competições do ano (President Cup, Unity Cup, Super Cup, September 26 Cup,
Naseem Cup, Tourism Cup, Ali Mohsen Al-Muraisi Cup, a 2ª divisão "Second Level" / "Yemen League Division Two", as ligas
regionais "Aden Premier League", "Sanaa League", "Queen Belquis League"), que vão para `fora`. As páginas de 2009/10 em
diante começam por um índice ("Yemen League Division One", "President Cup", ...), antes da liga. A liga vem nestes
formatos:
- tabela final (" 1.Al-Ahli (Sanaa)   26  22  2  2  54-11  68  Champions"; de 1999/2000 a 2002/03 com a cidade
  colada ao nome, "Al-Sha'ab Ibb", ou entre colchetes no fim, "[Mukalla]"); o excluído vem sem números (" -.Al-Saqr
  (Taizz)   excluded", em `excluidos`); "Halfway Tables" no meio da temporada; a tabela repetida no fim da página;
- rodadas com os jogos ("Round 1 [Nov 30]", "Sha'ab I   3-0 Wahda A"), com os nomes abreviados e a cidade numa letra
  ("Wahda S", "Wahda A", "al-Sha'ab (I)"); a data do jogo fora da data da rodada no fim da linha. A rodada às vezes só
  tem o intervalo dos dias ("Round 2 [Dec 4,5]", "[Mar 28-Apr 1]"): o jogo fica sem a data e com o intervalo em
  "intervalo". Jogos sem resultado ("-", "ppd", "n/p" anulado, "bt", "drw", "bye") ficam de fora (os dois "bt"/"drw" da
  liga, 1997/98, entram pelo importar.SEM_PLACAR, código comum (a));
- resultados soltos ("Known Result", "Final Round") nas temporadas só com a tabela.
O ano da data sem ano sai da janela da temporada (datas_rsssf.ano_na_temporada: setembro a dezembro no ano de início,
janeiro a junho no de fim, julho e agosto conforme a página já tenha passado por janeiro a junho); nas temporadas que
passam de agosto (2000/01, a 24ª rodada em 2 de setembro de 2001), DEPOIS_DA_VIRADA.

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...], "excluidos": [...]};
para ver: python coleta/yem-1/ler_rsssf.py <temporada>   (ex.: 1999/00)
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
from datas_rsssf import ano_na_temporada, mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "yem-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
# o visitante leva a cidade entre parênteses ("al-Sha'ab (I)"): o nome só para nos dois espaços, no colchete ou no fim
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
# ida e volta na mesma linha ("Al-Wehda Sana'a   2-1 2-1 Al-Shaab Ibb"; só nas copas)
JOGO_2 = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
# o nome da tabela pode começar por número ("22 May (Sanaa)", 2019/20)
NOME_T = rf"(?:{L}|'|\d{{1,2}} (?={L}))(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# o empatado na posição vem sem o número ("   Al-Yarmouk (Sanaa)   3  2  0  1   6- 6   6  Playoff", 2019/20)
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# o excluído no meio da temporada, sem números (" -.Al-Rasheed (Taizz)   excluded", 2010/11, 2021, 2023/24)
EXCLUIDO = re.compile(rf"^\s*-\.\s*({NOME_T})\s{{2,}}((?:excluded|withdrew|disqualified).*)$", re.I)
# a leitura da liga para nas outras competições do ano (títulos na coluna 0); "Yemen League Division One" é a liga
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|super ?cup|second (division|level|group|class)|division (two|2)|promotion|"
                          r"relegation play-?offs?|playoff against|tournament 20|friendl|awards|\bafc\b|"
                          r"premier league|sanaa league|regional leagues|queen belquis|suwayda|^aden\b|^taiz")
# "Haidar Sabah 27 pen": a linha dos autores sem colchetes (não ocorre no Iêmen; fica do modelo)
AUTORES_SOLTOS = re.compile(r"^[A-Z][A-Za-z'. -]+(?:\s*\(o\.?g\.?\))?\s+\d{1,3}\b[\w\s,;.()'+-]*$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
# o jogo sem resultado ("Zohra       -  Wahda A", "Saqr ppd Wahda S") não é título de seção
NAO_TITULO = re.compile(r"\s(-|bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|\?\?\?)(\s|$)")
COLUNA_SEM_LINHA: dict = {}
tp_atual = ""

# temporada -> arquivo da RSSSF, pelo título da página ("Yemen 1999/2000" -> "1999/00"; "Yemen 2002" -> "2002")
ARQUIVO: dict[str, str] = {}
# a página cujo título não é o rótulo da temporada: "Yemen 2021/22" é a liga de 2021 (setembro a novembro de 2021)
ARQUIVO_EXTRA = {"2021": "yemen2022.html"}
FORA_DO_ESCOPO = {"yemen81.html", "yemen84.html", "yemen90.html", "yemenadenhist.html", "yemen2022.html",
                  "yemen2026.html"}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Yemen\s+(\d{4})(?:/(\d{2,4}))?", _t.strip())
        if not _m or _a in FORA_DO_ESCOPO:
            continue
        ARQUIVO[f"{_m.group(1)}/{_m.group(2)[-2:]}" if _m.group(2) else _m.group(1)] = _a
ARQUIVO.update(ARQUIVO_EXTRA)
# temporadas que passam de agosto do ano de fim: temporada -> meses que ficam no ano de fim depois da virada
DEPOIS_DA_VIRADA: dict[str, set] = {"2000/01": {7, 8, 9, 10}}
# páginas cujos jogos da liga são todos do 2º ano (2011/12: só o desempate do título, em 25 de julho de 2012)
VIROU_DESDE_O_INICIO = {"2011/12"}
SEM_HIFEN: set = set()
VOLTA_A_LIGA = re.compile(r"(?!x)x")   # nunca: no Iêmen a liga vem sempre antes das copas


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
        except UnicodeDecodeError:   # as páginas antigas: latin-1, com os acentos em entidades HTML
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").expandtabs(8)
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    # o comentário entre parênteses depois do visitante ("Tilal Aden   9-1 Samoun (biggest win)", 1991/92 e 1993/94)
    t = re.sub(r"\s*\(biggest win\)", "", t)
    return t


def ano_da_data(mes: int, dia: int, tp: str, virou: bool) -> int:
    ini, fim = anos(tp)
    if ini == fim:
        return ini
    if virou and mes in DEPOIS_DA_VIRADA.get(tp, ()):
        return fim
    return ano_na_temporada(mes, dia, fim, virou)


def _data(s: str, tp: str, virou: bool = False) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    try:
        return datetime.date(ano_escrito or ano_da_data(mes, dia, tp, virou), mes, dia).isoformat()
    except ValueError:
        return None


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Sami Juaim 13, Zaid al-Najjar 29; Khalid Bileed 15, 53]" -> ([(nome, minuto, tipo)...] do mandante, [...] do
    visitante); None quando não dá para separar os lados. Os lados vêm separados por ";" (às vezes por ":", 2003/04)."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\s*\((\d{1,3}(?:pen|og)?)\s*$", r" \1", s)
    s = re.sub(r"(\d\+?)\s*:\s*(?=[A-Za-z])", r"\1; ", s)   # "Anis al-Yafai 15: al-Rasheed Ali 43, 45+" (2003/04)
    s = re.sub(r"(\d)\+(?!\d)", r"\1", s)   # "45+" (o acréscimo sem o número): fica o minuto 45
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Ref|Sent|Red)\b|\bAtt\s*:", s)[0]
    s = re.sub(r"\s*\((?:[A-Za-z'][A-Za-z'.]{0,5})\)", "", s)   # o clube do gol contra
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


def pagina(tp: str, trecho: list[str] | None = None, virou_antes: bool = False) -> dict:
    """Tabelas, jogos e excluídos da página. Com trecho (as linhas de uma fase; parte2.py), lê só elas, sem o corte das
    outras competições."""
    global tp_atual
    tp_atual = tp
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos, excluidos = [], [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    rodada_tit = ""   # o título da rodada, que fica valendo debaixo dos títulos de grupo ("Round 1 [Oct 28-30]" / "Group 1")
    fora_por = ""
    intervalo = ""
    data2 = None
    virou = virou_antes or tp in VIROU_DESDE_O_INICIO
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1 or trecho is not None and
                            tabelas[-1].get("_linha") == i - 2 and re.fullmatch(r"[\s-]*", linhas[i - 2]))
        tsp = TABELA_SEM_POS.match(linha) if logo else None
        if tsp:
            g = [int(x) for x in tsp.groups()[1:8]]
            tabelas.append({"secao": secao, "bloco": bloco, "pos": tabelas[-1]["pos"], "nome": tsp.group(1).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6],
                            "obs": tsp.group(9).strip(), "fora": fora, "_linha": i, "empatado": True})
            continue
        ex = EXCLUIDO.match(linha)
        if ex:
            excluidos.append({"nome": ex.group(1).strip(), "obs": ex.group(2).strip(), "fora": fora, "_linha": i,
                              "secao": secao})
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
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp, virou) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": None, "rodada_tit": rodada_tit, "intervalo": "" if data else intervalo})
                viu_liga = viu_liga or not fora
            continue
        j2 = JOGO_2.match(linha)
        if j2 and not fora:
            base = {"secao": secao, "bloco": bloco, "fora": fora, "obs": j2.group(7).strip(), "linha": s, "awd": False,
                    "campo": None, "autores": "", "rodada_tit": rodada_tit}
            jogos.append(dict(base, data=data, mandante=j2.group(1).strip(), visitante=j2.group(6).strip(),
                              gm=int(j2.group(2)), gv=int(j2.group(3)), perna=1))
            jogos.append(dict(base, data=data2, mandante=j2.group(6).strip(), visitante=j2.group(1).strip(),
                              gm=int(j2.group(5)), gv=int(j2.group(4)), perna=2))
            viu_liga = True
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by)\b", n)
                     for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            proprio = _data(j.group(5), tp, virou)
            d = proprio or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp, virou) and not SEM_DATA.match(prox):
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
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo, "intervalo": "" if proprio else intervalo,
                          "rodada_tit": rodada_tit})
            viu_liga = viu_liga or not fora
            continue
        d = _data(s, tp, virou)
        if d:
            data = d
            virou = virou or 1 <= int(d[5:7]) <= 6
            faixa = re.search(r"\[([A-Za-z]{3,9}\.?\s+\d{1,2}\s*(?:,\s*(?:[A-Za-z]{3,9}\.?\s+)?\d{1,2}(?!\d)|-\s*(?:[A-Za-z]{3,9}\.?\s+)?\d{1,2}(?!\d))+)\s*\]", s)
            intervalo = faixa.group(1) if faixa else ""
            if faixa:
                data = None
            dd = re.search(r"\]\s*and\s+\d+\s*(\[[^\]]*\])", s)
            data2 = _data(dd.group(1), tp, virou) if dd else None
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if re.match(r"(?i)^rounds?\b", cab):
                    rodada_tit = cab
                elif not re.match(r"(?i)^group\b", cab):
                    rodada_tit = ""
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper() and trecho is None:
                    fora, fora_por = True, cab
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
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff|third|championship|known)", s):
                data, intervalo = None, ""
            if re.match(r"(?i)^rounds?\b", s):
                rodada_tit = s
            elif not re.match(r"(?i)^(group\b|first legs?|second legs?)", s):
                rodada_tit = ""
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final tables?|tables?|halfway|table at)", s):
                bloco = s
            if VOLTA_A_LIGA.match(s):
                fora = False
            elif FORA_DA_LIGA.search(s) and viu_liga and trecho is None:
                fora, fora_por = True, s
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": [], "excluidos": excluidos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:20])
    for x in p["excluidos"]:
        print("X", x["fora"], x["nome"], x["obs"])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["rodada_tit"][:12], x["data"], x["intervalo"], x["mandante"], x["gm"],
              x["gv"], x["visitante"], "|", x["obs"][:30], "|", x["autores"][:50])
