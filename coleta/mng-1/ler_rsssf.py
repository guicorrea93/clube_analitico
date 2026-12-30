"""Lê as páginas da RSSSF da liga da Mongólia (data/coleta/mng-1/rsssf/, pasta tablesm/ da RSSSF). A temporada de cada
página é o título dela, em rsssf/paginas.json ("Mongolia 2015" -> "2015", "Mongolia 2021/22" -> "2021/22"). O nome do
arquivo engana: mong2022.html é a 2021/22 e mong2026.html a 2025/26; a mong2026a.html ("Mongolia 2026") é a temporada de
transição de 2026, fora do escopo.

Cada página traz a liga e, depois, as outras competições do ano (MFF Tsom / Federation Cup, Super Cup, a 2ª divisão
"Khurkhree 1st League" / "National First League", a 3ª, a repescagem "Promotion/Relegation Playoff", a Tiger League
amadora, a National Cup das províncias...), que vão para `fora`. As páginas de 2009 em diante começam por um índice
("National Football League", "Tiger Football League"), antes da liga. A liga vem nestes formatos:
- tabela final (" 1.Erchim   18  12  5  1  52-17  41  [C]  Champions"; "Halfway Table" no meio da temporada; notas
  entre colchetes depois dos pontos: "[C]", "[P]", "[*]", "[2 1 1 0 3-1 4]");
- rodadas com os jogos ("Round 1 [Jun 25]", "FC Ulaanbaatar   1-3 Erchim"; os autores na linha de baixo entre
  colchetes, em 2003 e em alguns jogos de 2008 e das finais);
- 2007 e outras páginas em latin-1: o separador do placar é o travessão do Windows (byte 0x96, "41"), que vira hífen
  (sem ele o placar parece sem o hífen, "41");
- 2010: a 1ª rodada só com o intervalo dos dias ("Round 1 [Jul 30-Aug 1]"): os jogos ficam sem a data, com o intervalo
  em "intervalo";
- 1997: duas tabelas de confrontos com os dois lados do placar ("Erchim  -  2:2  4:1 ...", a linha é o clube e as colunas
  são os clubes na mesma ordem; parte2.cruzada_1997).
O ano da data sem ano: nas temporadas de um ano, o próprio ano; nas de dois (2021/22 a 2025/26, de agosto a julho), a
janela da temporada (datas_rsssf.ano_na_temporada: setembro a dezembro no primeiro ano, janeiro a junho no segundo,
julho e agosto conforme a página já tenha passado por janeiro a junho).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": []}; para ver:
python coleta/mng-1/ler_rsssf.py <temporada>   (ex.: 2019)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "mng-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/\" -]*?[\w.)'\"]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*:|\s*$)(.*)$")
# ida e volta na mesma linha ("Erchim    1-2 2-0 HET", 1997; a volta com o mando invertido)
JOGO_2 = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
# resultado sem placar: "Ulaanbaatar DS   lt  Erchim" (2010: derrota do mandante, sem os gols)
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(lt|bt)\s+({NOME})\s*(\[.*)?$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/\" -]|(?<=[\w -])\d)*?(?:{L}|[.)'\"]|(?<=[\w -])\d)"
# "-." para o time que saiu no meio da temporada: sem posição
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bc[uú]ps?\b|super ?c[uú]p|\btsom\b|\blevel\b|1st league|first league|second league|"
                          r"negd[üu]geer|promotion|relegation/|club competitions|awards|friendl|topscorer|top scorers|"
                          r"tiger|amateur|mandalgovi|borgio")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown|tba)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|unk|\?\?\?)(\s|$)")

# temporada -> arquivo da RSSSF, pelo título da página ("Mongolia 2021/22" -> "2021/22", "Mongolia 2015" -> "2015")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Mongolia (\d{4})(?:/(\d{2,4}))?", _t.strip())
        if _m and _a != "mong2026a.html":   # a transição de 2026 fica fora
            ARQUIVO[_m.group(1) + (f"/{_m.group(2)[-2:]}" if _m.group(2) else "")] = _a
# placares sem o hífen em parte da página (nenhuma: o "01" de 2007 era o travessão 0x96)
SEM_HIFEN: set = set()
# o intervalo dos dias da rodada no lugar da data ("[Jul 30-Aug 1]", 2010)
FAIXA = re.compile(r"\[([A-Za-z]{3,9}\.?\s+\d{1,2}\s*(?:,\s*\d{1,2}|-\s*(?:[A-Za-z]{3,9}\.?\s+)?\d{1,2})+)\]")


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
        except UnicodeDecodeError:   # as páginas em cp1252 (o byte 0x9e é o "ž" de "Batžargal", 2003; 0x96 é o travessão)
            try:
                t = b.decode("cp1252")
            except UnicodeDecodeError:
                t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    if tp in SEM_HIFEN:   # "Khoromkhon           01 Cowboys" seria 0-1
        t = re.sub(r"(?m)^([^\W\d_][\w'. -]*?\s{2,})(\d)(\d)(\s+[^\W\d_])", r"\1\2-\3\4", t)
    return t


def _data(s: str, tp: str, virou: bool) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    ini, fim = anos(tp)
    ano = ano_escrito or (ini if ini == fim else ano_na_temporada(mes, dia, fim, virou))
    return datetime.date(ano, mes, dia).isoformat()


_MESES = "jan feb mar apr may jun jul aug sep oct nov dec".split()


def entre(intervalo: str, tp: str) -> str:
    """D-228 (25/12/2026): a nota do jogo sem data sob o intervalo da rodada ("Jul 30-Aug 1" -> "data entre 30/07 e 01/08
    (a página dá só o intervalo)"; "Jul 16,17" -> "data entre 16 e 17/07 (...)")."""
    ds = [(_MESES.index(m.group(1).lower()[:3]) + 1 if m.group(1) else None, int(m.group(2)))
          for m in re.finditer(r"(?:([A-Za-z]{3})[a-z]*\.?\s+)?(\d{1,2})", intervalo)]
    (m1, d1), (m2, d2) = ds[0], ds[-1]
    m2 = m2 or m1
    dias = f"{d1} e {d2}/{m2:02d}" if m1 == m2 else f"{d1:02d}/{m1:02d} e {d2:02d}/{m2:02d}"
    return f"data entre {dias} (a página dá só o intervalo)"


def incerta(s: str) -> str:
    """D-246 (30/12/2026): o dia com "?" no colchete ("Third Place Match [Aug 18?]" -> "18/08?"); "" sem o "?"."""
    m = re.search(r"\[\s*([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2})\s*\?", s)
    return f"{int(m.group(2)):02d}/{_MESES.index(m.group(1).lower()) + 1:02d}?" if m and m.group(1).lower() in _MESES else ""


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Enchargal 16]", "[Batbold 26, 79, Batargal 56og; Enchbadrach 52]" -> ([(nome, minuto, tipo)...] do mandante,
    [...] do visitante); None quando não dá para separar os lados. Os lados vêm separados por ";". O gol contra sem nome
    ("own goal 63", 2003) fica com o nome "own goal" e o tipo "contra"."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\bown goal\s+(\d+)", r"own goal \1og", s)
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)
    s = re.sub(r"(\d)\.\s+(\d)", r"\1, \2", s)   # "Tegsbajar 11, 26. 36, 90" (2003): o ponto no lugar da vírgula
    s = re.sub(r"\((\d)", r"\1", s)   # "Jardel (76" (2003): o parêntese sobrando
    s = re.sub(r"~(\d)", r"\1", s)    # "~90" (2008): minuto aproximado
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Ref|Sent|Red)\b|\bAtt\s*:", s)[0]
    s = re.sub(r"\s*\((?:[A-Za-z'][A-Za-z'.]{0,5})\)", "", s)   # o clube do gol contra
    s = re.sub(r"([A-Za-z'.])\s*,\s*(\d)", r"\1 \2", s)
    if not s.strip():
        return None
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            lados = re.split(r"\s*[-–]\s+", s)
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


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas e jogos da página. Com trecho (as linhas de uma fase; parte2.py), lê só elas, sem o corte das outras
    competições."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos = [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    intervalo = ""   # o intervalo dos dias da rodada, sem a data do jogo (2010)
    inc = ""   # o dia do cabeçalho com "?" ("[Aug 18?]" -> "18/08?"; D-246)
    virou = False   # a página já passou por uma data de janeiro a junho
    i = 0

    def ler_data(s: str) -> str | None:
        nonlocal virou
        d = _data(s, tp, virou)
        if d and 1 <= int(d[5:7]) <= 6:
            virou = True
        return d

    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        # o empatado sem número logo abaixo (também depois da linha de separação "- - -")
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1 or
                            tabelas[-1].get("_linha") == i - 2 and re.fullmatch(r"[\s-]*", linhas[i - 2]))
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
            txt = a.group(3)
            k = i   # o motivo continua na linha de baixo, na coluna da direita ("[awarded 0-4; match abandoned ...")
            while "]" not in txt and k < len(linhas) and len(linhas[k]) > 50 and not linhas[k][:40].strip():
                txt += " " + linhas[k].strip()
                k += 1
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado and not re.search(r"(?i)annulled", txt):
                campo = re.search(r"originally (\d+)-(\d+)", txt)
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": ler_data(txt) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None})
                viu_liga = viu_liga or not fora
            continue
        sp = SEM_PLACAR.match(linha)
        if sp and not fora:
            perdeu = sp.group(2) == "lt"
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": data, "mandante": sp.group(1).strip(),
                          "visitante": sp.group(3).strip(), "obs": (sp.group(4) or "").strip(), "linha": s,
                          "autores": "", "gm": None, "gv": None, "awd": False, "campo": None,
                          "sem_placar": "visitante" if perdeu else "mandante"})
            continue
        j2 = JOGO_2.match(linha)
        if j2 and not fora:
            base = {"secao": secao, "bloco": bloco, "fora": fora, "obs": j2.group(7).strip(), "linha": s, "awd": False,
                    "campo": None, "autores": ""}
            jogos.append(dict(base, data=data, mandante=j2.group(1).strip(), visitante=j2.group(6).strip(),
                              gm=int(j2.group(2)), gv=int(j2.group(3)), perna=1))
            jogos.append(dict(base, data=None, mandante=j2.group(6).strip(), visitante=j2.group(1).strip(),
                              gm=int(j2.group(5)), gv=int(j2.group(4)), perna=2))
            viu_liga = True
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas não é jogo: nome em minúscula ou com palavras do inglês
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by|the|for|enter)\b", n)
                     or n[:1].islower() for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            proprio = ler_data(j.group(5))
            d = proprio or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp, virou) and not SEM_DATA.match(prox) \
                    and not re.match(r"(?i)^\[(red cards|yellow|annulled|awarded)", prox):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
                # as escalações depois dos autores (a final de 2009: "[Ulaanbaatar DS: C.Ganbayar, ...]") ficam de fora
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
                          "incerta": "" if proprio else inc})
            viu_liga = viu_liga or not fora
            continue
        d = ler_data(s)
        if d:
            data = d
            inc = incerta(s)
            faixa = FAIXA.search(s)
            intervalo = faixa.group(1) if faixa else ""
            if faixa:
                data = None
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|semi|quarter|"
                                r"final\b|third place|fifth place|fourth place)", cab):
                    bloco = cab
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper() and trecho is None:
                    fora = True
            continue
        if SEM_DATA.match(s):
            data, intervalo, inc = None, "", ""
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s) and "|" not in s
                and not s.startswith(("NB", "(", "*", "-", "=", "Promoted", "Relegated", "Qualified", "Champions:"))
                and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff|"
                        r"third place|fourth place|fifth place|championship)", s):
                data, intervalo, inc = None, "", ""
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at|table:)", s):
                bloco = s
            if FORA_DA_LIGA.search(s) and viu_liga and trecho is None:
                fora = True
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": []}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:50])
