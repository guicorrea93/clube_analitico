"""Lê as páginas da RSSSF da liga do Kuwait (data/coleta/kuw-1/rsssf/, pasta tablesk/ da RSSSF; a temporada de cada
página é o título dela, em rsssf/paginas.json: "Kuwait 1999/2000" -> "1999/00", "Kuwait 2001" -> "2000/01"). De 1961/62
a 1978/79 as temporadas ficam em duas páginas por década (kuw60s.html, "Kuwait 1960-69", e kuw70s.html, "Kuwait
1970-79"), cada uma aberta por uma linha só com a temporada ("1961/62"): texto(tp) corta o trecho dela.

Cada página traz a liga e, depois, as copas do ano (Emir Cup, Crown Prince Cup, Federation Cup, Super Cup, Kharafi Cup),
a repescagem contra a 2ª divisão ("Promotion/Relegation Playoff") e, de 2009/10 em diante, a 2ª divisão ("Division 1",
"Second Level"), que vão para `fora`. As páginas de 2009/10 em diante começam por um índice ("Kuwaiti League", "Cup
Tournaments", "Division 1"), antes da liga. A liga vem nestes formatos:
- tabela final (" 1.Al-Arabi        26 21  4  1 47- 7  67  Champions"; "Halfway Table" no meio da temporada; a cidade e
  as notas entre colchetes depois dos pontos: "[Kaifan]", "[C]", "[2 1 1 0 1-0 4]");
- rodadas com os jogos ("Round 1 [Sep 23]", "Kazma           1-2 Al-Arabi"; os autores na linha de baixo, entre
  colchetes, de 1999/2000 a 2005/06: em 1999/2000 com os minutos entre parênteses, "Bashar Abdullah (48' pen.; 71')");
- em 2003/04 e 2004/05 parte dos placares sem o hífen ("Al-Qadisiya  10 Fehaiheel", SEM_HIFEN).
O ano da data sem ano sai da janela da temporada (datas_rsssf.ano_na_temporada: setembro a dezembro no primeiro ano,
janeiro a junho no segundo, julho e agosto conforme a página já tenha passado por janeiro a junho); 2002/03 foi jogada
toda em 2003 (ANO_FIXO: começou em janeiro, parou em março pela guerra do Iraque e voltou em outubro).

O dia marcado como incerto no cabeçalho ("Round 5 [May 15?]", 1999/00) vai em "incerto" (D-246, 26/12/2026: o dia
fica, com a nota "data incerta (a página: 15/05?)"; o importar.py põe a nota).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...]}; para ver:
python coleta/kuw-1/ler_rsssf.py <temporada>   (ex.: 1999/00)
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
from datas_rsssf import DATA, MES_RX, MESES, ano_na_temporada, mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "kuw-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*:|\s*$)(.*)$")
# ida e volta na mesma linha ("Al-Jahra           1-0 2-1 Al-Arabi", copa de 1994; a volta com o mando invertido)
JOGO_2 = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
# o jogo suspenso ("Kuwait       abd Qadisiya     [abandoned at 1-2 in 80']"): só a data, para o completado depois (D-259)
ABD = re.compile(rf"^\s*({NOME})\s+abd\s+({NOME})\s*(\[.*)?$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"
# "-." para o time que saiu no meio da temporada (1980/81: o Al-Tadamon e o Solaybeekhat): sem posição
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# o empatado na posição vem sem o número ("   Al-Qadisiya              10   9  0  1  34- 7  18  Playoff", 1963/64)
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bc[uú]ps?\b|super ?c[uú]p|\blevel\b|second division|division one|division 1\b|"
                          r"division 2|promotion|relegation playoff|club competitions|awards|friendl|topscorer|top scorers|"
                          r"\bemir\b|crown prince|federation")
AUTORES_SOLTOS = re.compile(r"^[A-Z][A-Za-z'. -]+(?:\s*\(o\.?g\.?\))?\s+\d{1,3}\b[\w\s,;.()'+-]*$")
# D-246: o dia com "?" no colchete ("[May 15?]")
INCERTO = re.compile(rf"\[\s*{MES_RX}(?![a-z])\.?\s+\d{{1,2}}\s*\?", re.I)
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|unk|\?\?\?)(\s|$)")

# temporada -> arquivo da RSSSF, pelo título da página ("Kuwait 1999/2000" -> "1999/00"; "Kuwait 2001" é a de
# 2000/01, a da lista de campeões); as das páginas por década, pelas linhas de temporada da página
ARQUIVO: dict[str, str] = {}
DECADA: set = set()
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Kuwait (\d{4})(?:/(\d{2,4}))?", _t.strip())
        if _m and _m.group(2):
            ARQUIVO[_m.group(1) + f"/{_m.group(2)[-2:]}"] = _a
        elif _m:
            _ini = int(_m.group(1)) - 1
            ARQUIVO[f"{_ini}/{str(_ini + 1)[-2:]}"] = _a
        elif re.fullmatch(r"Kuwait \d{4}-\d{2}", _t.strip()):
            DECADA.add(_a)
            _txt = html.unescape(re.sub(r"<[^>]+>", "", (PASTA / _a).read_bytes().decode("latin-1")))
            for _tp in re.findall(r"(?m)^(\d{4}/\d{2})\s*$", _txt):
                ARQUIVO[_tp] = _a
# a temporada jogada toda num ano só (2002/03: de janeiro a novembro de 2003)
ANO_FIXO = {"2002/03": 2003}
# placares sem o hífen em parte da página ("Al-Qadisiya  10 Fehaiheel", 2003/04 e 2004/05)
SEM_HIFEN = {"2003/04", "2004/05"}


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
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")
    if arq.name in DECADA:   # o trecho da temporada na página da década
        ini = re.search(rf"(?m)^{re.escape(tp)}\s*$", t).end()
        fim = re.search(r"(?m)^(\d{4}/\d{2}|\d{4}-\d{2}|list of champions|About this document)\s*$", t[ini:])
        t = t[ini:ini + fim.start()] if fim else t[ini:]
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    if tp in SEM_HIFEN:   # "Al-Qadisiya  10 Fehaiheel" é 1-0
        t = re.sub(r"(?m)^([^\W\d_][\w'. -]*?\s{2,})(\d)(\d)(\s+[^\W\d_])", r"\1\2-\3\4", t)
    return t


def _data(s: str, tp: str, virou: bool) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    ini, fim = anos(tp)
    ano = ano_escrito or ANO_FIXO.get(tp) or (ini if ini == fim else ano_na_temporada(mes, dia, fim, virou))
    return datetime.date(ano, mes, dia).isoformat()


_OUTRO_DIA = re.compile(r"\s*(?:,|-|&|/)\s*(?:" + MES_RX + r"\.?\s+)?(\d{1,2})(?!\d)", re.I)


def _intervalo(s: str, tp: str, virou: bool) -> tuple[str, str] | None:
    """O 1º e o último dia de "[Jan 30,31]", "[Feb 27-29]" ou "[Feb 29, Mar 1]" (D-228, 25/12/2026: o jogo fica sem data
    no pacote, com a nota "data entre ..."; cópia adaptada do coleta/qat-1/ler_rsssf.py); None quando o colchete tem um
    dia só. A data do 1º dia continua em "data" (só por dentro: a ordem dos jogos e os ids não mudam)."""
    m = DATA.search(s or "")
    if not m:
        return None
    resto, pos, outros = m.group(3), 0, []
    while (o := _OUTRO_DIA.match(resto, pos)) and o.end() > pos:
        outros.append(o)
        pos = o.end()
    if not outros or resto[pos:].strip():
        return None
    mes1, dia1 = MESES[m.group(1).lower()[:3]], int(m.group(2))
    mes2 = next((MESES[o.group(1).lower()[:3]] for o in reversed(outros) if o.group(1)), mes1)
    dia2 = int(outros[-1].group(2))
    ini, fim = anos(tp)

    def ano(mes: int, dia: int, v: bool) -> int:
        return ANO_FIXO.get(tp) or (ini if ini == fim else ano_na_temporada(mes, dia, fim, v))

    try:
        d1 = datetime.date(ano(mes1, dia1, virou), mes1, dia1)
        d2 = datetime.date(ano(mes2, dia2, virou or mes2 <= 6), mes2, dia2)
    except ValueError:
        return None
    return (d1.isoformat(), d2.isoformat()) if d2 > d1 else None


def entre(d1: str, d2: str) -> str:
    """Texto da nota D-228: "data entre 30 e 31/01 (a página dá só o intervalo)"; "29/02 e 01/03" se o mês muda."""
    dias = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{d1[8:]}/{d1[5:7]} e {d2[8:]}/{d2[5:7]}"
    return f"data entre {dias} (a página dá só o intervalo)"


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Faraj Laheeb 40]", "[Boubacar Ali 46, 89; Abdullah Wabran 28, Nasser Al-Souhi 60]" -> ([(nome, minuto, tipo)...]
    do mandante, [...] do visitante); None quando não dá para separar os lados. Os lados vêm separados por ";" ou " - "
    (1999/2000: "[Saleh Al-Briki (30'), Bashar Abdullah (48' pen.; 71'; 75' pen.) - Fahad Klamil (43')]")."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    # 1999/2000: os minutos entre parênteses ("(48' pen.; 71')", "(57' own goal)") -> "48 pen, 71"
    s = re.sub(r"\((\s*\d+'[^()]*)\)",
               lambda m: " " + re.sub(r"own goal|o\.g\.?", "og", m.group(1).replace("pen.", "pen")).replace("'", "")
               .replace(";", ","), s)
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Ref|Sent|Red)\b|\bAtt\s*:", s)[0]
    s = re.sub(r"\s*\((?:[A-Za-z'][A-Za-z'.]{0,5})\)", "", s)   # o clube do gol contra
    s = re.sub(r"([A-Za-z'.])\s*,\s*(\d)", r"\1 \2", s)
    if not s.strip():
        return None
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            lados = re.split(r"\s*[-–]\s+", s)   # 1999/2000: também ")- " ("(13'; 70' pen.)- Mohamed Awda")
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
    tabelas, jogos, abandonados = [], [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    entre_ = None   # o 1º e o último dia quando o cabeçalho da rodada dá um intervalo (D-228)
    incerto_ = None   # o dia do cabeçalho marcado com "?" (D-246)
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
        ab = ABD.match(linha)
        if ab:
            abandonados.append({"mandante": ab.group(1).strip(), "visitante": ab.group(2).strip(), "data": data,
                                "obs": (ab.group(3) or "").strip(" []"), "fora": fora})
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                campo = re.search(r"originally (\d+)-(\d+)", txt)
                d_linha = ler_data(txt)
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d_linha or data,
                              "entre": _intervalo(txt, tp, virou) if d_linha else entre_,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None,
                              "ambos": bool(re.search(r"(?i)loss against both", txt))})
                viu_liga = viu_liga or not fora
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
        if j and re.match(r"(?i)^\s*(rounds?|till|roiund|roudn|rodun)\b", linha):
            j = None
        # frase das notas ("teams 5-8 enter 'Silver 4' playoff", 2003/04) não é jogo: nome em minúscula (só o "al-" de
        # 1999/2000 é minúsculo) ou com palavras do inglês
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by|the|for|enter)\b", n)
                     or (n[:1].islower() and not n.startswith("al")) for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            d_linha = ler_data(j.group(5))
            d = d_linha or data
            e_ = _intervalo(j.group(5), tp, virou) if d_linha else entre_
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp, virou) and not SEM_DATA.match(prox):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                # os autores que continuam na linha de baixo sem colchete (o "]" na outra linha já veio)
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
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo, "entre": e_,
                          "incerto": None if d_linha else incerto_})
            viu_liga = viu_liga or not fora
            continue
        d = ler_data(s)
        if d:
            data = d
            entre_ = _intervalo(s, tp, virou)
            incerto_ = d if INCERTO.search(s) else None
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|third place)", cab):
                    pass
                elif not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway)", cab):
                    bloco = cab
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper() and trecho is None:
                    fora = True
            continue
        if SEM_DATA.match(s):
            data = entre_ = incerto_ = None
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not s.startswith(("NB", "(", "*", "-", "=", "Promoted", "Relegated", "Qualified"))
                and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|roiund|roudn|rodun|week|matchday|semi|quarter|final\b|first leg|second leg|playoff|"
                        r"third place|championship)", s):
                data = entre_ = incerto_ = None
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at|table:)", s):
                bloco = s
            if FORA_DA_LIGA.search(s) and viu_liga and trecho is None:
                fora = True
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": [], "abandonados": abandonados}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:50])
