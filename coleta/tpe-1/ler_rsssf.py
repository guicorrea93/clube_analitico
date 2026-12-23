"""Lê as páginas da RSSSF da liga de Taipé Chinesa (Taiwan) (data/coleta/tpe-1/rsssf/, pasta tablest/ da RSSSF).

A temporada de cada página sai do título dela (rsssf/paginas.json):
- "Taiwan 2005" -> "2005"; "Taiwan 2000/01" -> "2000/01"; "Taiwan 2015/16" -> "2015/16"; "Taiwan 2025/26" -> "2025/26";
- "Taiwan 2016/17" -> "2017" (decisão do Guilherme de 23/12/2026: a 1ª temporada da TFPL se chama 2017; o
  classificatório de julho e agosto de 2016 fica fora);
- as páginas de vários anos ("Taiwan 1986-1993", "Taiwan 1995-1996") valem para cada ano, cortadas pela linha do ano
  ("1986", sozinho na linha);
- "Taiwan 1997" é a taiwan98.html; "Taiwan 1967/68" (fora do escopo) e "Taiwan 2026/27" (em andamento) ficam de fora.

Cada página traz a liga e, depois, outras competições (a copa, a repescagem, a 2ª divisão "Division B" / "Taiwan B
League", o classificatório e, em 2007 e 2008, a Intercity Football League, que corria ao lado da Enterprise e fica fora).
O trecho da liga de cada temporada está em TRECHO (a linha do começo e a do fim). Formatos:
- "Top Final Table" (só os quatro primeiros, sem números) e "Other participants (4):" (os outros, sem a ordem; o
  rebaixado com "[relegated]"), de 1983 a 1996 (menos 1985 e 1994): `participantes(tp)`;
- tabela final (" 1.Flying Camel            14 12  2  0  35- 6  26  Champions");
- rodadas com os jogos ("Round 1 [Mar 19]", "Round 1 [Jun 9, Kaohsiung County Stadium, Fongshan]", a data sozinha na
  linha "[Jan 5, Chungshan Soccer Stadium, Taipei]"; "Taipower    4-2 Fubon"); jogo dado ("NSTC  awd Tatung
  [awarded 0-3; originally 1-1, ...]"); jogo abandonado ("Tatung  abd AC Taipei  [abandoned at 0-0]", fica fora; o
  jogo de novo vem depois).
O ano da data sem ano: o da temporada nas de um ano; nas de dois anos (2015/16, 2025/26), julho a dezembro no 1º ano.

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": []}; para ver:
python coleta/tpe-1/ler_rsssf.py <temporada>   (ex.: 2009)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "tpe-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown|moved forward|postponed[^\]]*)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|\?\?\?)(\s|$)")

# o trecho da liga em cada página: temporada -> (a linha do começo, a do fim), regex sobre a linha sem os espaços das
# pontas; o começo None é o começo da página. O resto (a copa, a repescagem, a 2ª divisão, a Intercity de 2007 e 2008) fica
# fora. As temporadas em fases (2010, 2014, 2015/16, 2017) têm o trecho de cada fase no parte2.py.
TRECHO: dict[str, tuple[str | None, str]] = {
    "1985": (None, r"^FA Cup$"),
    "1994": (None, r"^NB: it would seem"),
    "1997": (None, r"^\[NB: 2 goals"),
    "2000/01": (None, r"^FA Cup Final"),
    "2007": (r"^Fubon Enterprise Football League 2007$", r"^Intercity Football League 2007$"),
    "2008": (r"^Fubon Enterprise Football League$", r"^Intercity Football League 2008$"),
    "2009": (r"^Division A$", r"^Promotion/Relegation Playoff$"),
    "2018": (None, r"^Qualification Playoff$"),
    "2019": (None, r"^Qualification Playoff$"),
    "2020": (None, r"^Promotion/Relegation Playoff$"),
    "2021": (None, r"^Promotion/Relegation Playoff$"),
    "2022": (None, r"^Promoted: Taipei Flight Skywalkers"),
    "2023": (None, r"^Promotion/Relegation Playoff$"),
    "2024": (None, r"^Promotion/Relegation Playoff$"),
    "2025/26": (None, r"^Promotion/Relegation Playoff$"),
}

# temporada -> arquivo da RSSSF, pelo título da página
ARQUIVO: dict[str, str] = {}
# as temporadas das páginas de vários anos (cortadas pela linha do ano)
VARIOS_ANOS: set[str] = set()
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Taiwan (\d{4})(?:([/-])(\d{2,4}))?", _t.strip())
        if not _m:
            continue
        _ini = int(_m.group(1))
        if _m.group(2) == "-":   # "1986-1993": um ano por temporada
            for _ano in range(_ini, int(_m.group(3)) + 1):
                ARQUIVO[str(_ano)] = _a
                VARIOS_ANOS.add(str(_ano))
        elif _m.group(2) == "/":
            _tp = f"{_ini}/{_m.group(3)[-2:]}"
            if _tp == "2016/17":
                _tp = "2017"
            if _tp not in ("1967/68", "2026/27"):
                ARQUIVO[_tp] = _a
        else:
            ARQUIVO[str(_ini)] = _a


def anos(tp: str) -> tuple[int, int]:
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)


def _bruto(tp: str) -> str:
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
    return t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'")


def texto(tp: str) -> str:
    """O texto da página com as correções (explicacoes.CONSERTA_TEXTO), cortado no trecho da temporada (sem o rodapé
    "About this document")."""
    t = _bruto(tp)
    if not t:
        return ""
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    linhas = t.split("\n")
    fim_doc = next((k for k, l in enumerate(linhas) if l.strip() == "About this document"), len(linhas))
    linhas = linhas[:fim_doc]
    if tp in VARIOS_ANOS:
        i = next(k for k, l in enumerate(linhas) if l.strip() == tp)
        j = next((k for k in range(i + 1, len(linhas)) if re.fullmatch(r"\d{4}", linhas[k].strip())), len(linhas))
        linhas = linhas[i + 1:j]
    elif tp in TRECHO:
        ini, fim = TRECHO[tp]
        i = 0 if ini is None else next(k for k, l in enumerate(linhas) if re.search(ini, l.strip()))
        j = next(k for k in range(i + 1, len(linhas)) if re.search(fim, linhas[k].strip()))
        linhas = linhas[i:j]
    t = "\n".join(linhas)
    # a nota "[*2]" entre o nome e os números da tabela não existe aqui (vem depois dos pontos); nada a tirar
    return t


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= 7 else fim


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def participantes(tp: str) -> list[tuple[int | None, str, str]]:
    """Os quatro primeiros ("Top Final Table", com a posição) e os outros participantes ("Other participants", sem a
    posição), na ordem da página: [(posição ou None, nome sem as notas, nota entre colchetes)]."""
    saida, lendo = [], ""
    for linha in texto(tp).split("\n"):
        s = linha.strip()
        if re.match(r"(?i)^top final table", s):
            lendo = "top"
            continue
        if re.match(r"(?i)^other participants", s):
            lendo = "outros"
            continue
        if not s or re.match(r"(?i)^(promoted|nb:)", s):
            if s:
                lendo = ""
            continue
        if lendo == "top":
            m = re.match(r"^(\d+)\.(.+)$", s)
            if m:
                saida.append((int(m.group(1)), *_limpa(m.group(2))))
        elif lendo == "outros" and linha[:1].isspace():
            saida.append((None, *_limpa(s)))
    return saida


def _limpa(s: str) -> tuple[str, str]:
    """"Lei Niao [aka Thunderbird] Soccer Club (Kaohsiung)" -> ("Lei Niao Soccer Club", "aka Thunderbird");
    "Lu Kuang (Army)" -> ("Lu Kuang", "")."""
    notas = "; ".join(re.findall(r"\[([^\]]*)\]", s))
    s = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", s)
    return re.sub(r"\s+", " ", s).strip(), notas


def _local(s: str) -> tuple[str | None, str | None] | None:
    """"[Jun 9, Kaohsiung County Stadium, Fongshan]" -> ("Kaohsiung County Stadium", "Fongshan"); "[Nov 18, Kaohsiung]"
    -> (None, "Kaohsiung")."""
    m = re.search(r"\[\s*[A-Za-z]{3,9}\.?\s+\d{1,2}\s*,\s*([^\]]+)\]", s)
    if not m:
        return None
    partes = [x.strip() for x in m.group(1).split(",") if x.strip()]
    if len(partes) >= 2:
        return partes[0], partes[-1]
    if re.search(r"(?i)stadium|park|field|school|university", partes[0]):
        return partes[0], None
    return None, partes[0]


def _local_fase(s: str) -> tuple[str | None, str | None] | None:
    m = re.search(r"\(at ([^,)]+),\s*([^)]+)\)", s)
    return (m.group(1).strip(), m.group(2).strip()) if m else None


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas e jogos do trecho da liga (com trecho, as linhas de uma fase; parte2.py)."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos = [], []
    secao, data, bloco = "", None, ""
    local, local_fase = (None, None), (None, None)   # (estádio, cidade): o da data e o do título da fase
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1)
        tsp = TABELA_SEM_POS.match(linha) if logo else None
        if tsp:
            g = [int(x) for x in tsp.groups()[1:8]]
            tabelas.append({"secao": secao, "bloco": bloco, "pos": tabelas[-1]["pos"], "nome": tsp.group(1).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6],
                            "obs": tsp.group(9).strip(), "fora": False, "_linha": i, "empatado": True})
            continue
        t = TABELA.match(linha)
        if t:
            tabelas.append({"secao": secao, "bloco": bloco, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": t.group(2).strip(),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                            "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": int(t.group(9)),
                            "obs": t.group(10).strip(), "fora": False, "_linha": i})
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            # a data entre colchetes só vale quando é o começo do colchete ("[awarded 3-0 on May 27, ...]" é o dia da
            # decisão, não o do jogo)
            propria = _data(txt, tp) if re.match(r"^\[\s*[A-Za-z]{3,9}\.?\s+\d", txt) else None
            if dado:
                campo = re.search(r"originally (\d+)\s*-\s*(\d+)", txt)
                jogos.append({"secao": secao, "bloco": bloco, "fora": False, "data": propria or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "estadio": local[0], "cidade": local[1],
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None})
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas não é jogo (pelas palavras do inglês; "of" fica de fora: "Taiwan College of P.E.")
        if j and any(re.search(r"(?i)\b(were|was|from|to|matches|awarded|after|with|by)\b", n)
                     for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            proprio = _data(j.group(5), tp) if j.group(5).strip().startswith("[") else None
            obs = j.group(5).strip()
            jogos.append({"secao": secao, "bloco": bloco, "fora": False, "data": proprio or data,
                          "mandante": j.group(1).strip(), "visitante": j.group(4).strip(), "obs": obs, "linha": s,
                          "autores": "", "gm": int(j.group(2)), "gv": int(j.group(3)), "awd": False, "campo": None,
                          "estadio": local[0], "cidade": local[1]})
            continue
        d = _data(s, tp)
        if d and s.startswith("[") or d and re.match(r"(?i)^(round|semifinals?|final|first leg|second leg|"
                                                     r"third place|fifth place|intermediate round)\b", s):
            data = d
            local = _local(s) or local_fase
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab:
                secao = cab
                if not re.match(r"(?i)^(round|week|first legs?|second legs?)", cab):
                    bloco = cab
            continue
        if SEM_DATA.match(s):
            data = None
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = re.sub(r"\[[^\]]*\]", "", s).strip() or s
            local = local_fase
            if _local_fase(s):   # "First Phase (at Kaohsiung County Stadium, Fongshan)" (2007)
                local = local_fase = _local_fase(s)
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff|"
                        r"intermediate round)", s):
                data = None
                d2 = _data(s, tp)
                data = d2
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at)", s):
                bloco = secao
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": []}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    tp = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "-p":
        for x in participantes(tp):
            print(x)
        raise SystemExit
    p = pagina(tp)
    for x in p["tabelas"]:
        print("T", x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:30])
    for x in p["jogos"]:
        print("J", x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["obs"][:50],
              "AWD" if x["awd"] else "")
    print(len(p["jogos"]), "jogos")
