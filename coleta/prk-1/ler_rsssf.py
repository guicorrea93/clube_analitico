"""Leitura das páginas da RSSSF da liga da Coreia do Norte (data/coleta/prk-1/rsssf/, pasta tablesn/ da RSSSF).

As páginas são pequenas e cada uma traz, além da liga, as copas do ano (Mangyongdae Prize, Pochonbo Torch Prize,
Hwaebul Cup, Republic Championship...). Só o trecho da liga é lido (TRECHO: começo e fim por expressão regular).

- texto(arquivo): a página sem as marcas HTML (latin-1; as páginas em UTF-16 também são aceitas);
- ARQUIVO: temporada -> arquivo, pelo título da página (rsssf/paginas.json: "North Korea 2017/18" -> "2017/18");
- trecho(tp): o texto da liga na página da temporada;
- jogos(tp): os jogos com placar, na ordem da página: {"rodada", "data" (ISO ou None), "obs_data" (o que a página diz
  quando não há um dia só: "2 ou 3/12/2017", "11 a 15/03/2019", "20/03/2019 (com dúvida)", "sem data"), "mandante",
  "visitante" (nomes como na página), "gm", "gv", "nota" (o colchete do fim da linha), "linha"}. Ficam de fora os
  jogos sem placar ("-": não jogado, adiado ou sem resultado conhecido; "bt": só o vencedor) e os "bye", que vão para
  sem_placar(tp);
- tabelas(tp): [(título, [linhas])] na ordem da página; cada linha {"pos", "nome", "jogos", "v", "e", "d", "gp", "gc",
  "pontos", "obs"} (o que a página não dá fica None);
- anos(tp): (ano de início, ano de fim) da temporada ("2017/18" -> (2017, 2018); "2013" -> (2013, 2013)).

As datas: "[Dec 2]" é um dia; "[Dec 2,3]", "[Jun 30, Jul 1]" e "[Jun 26,30]" são dois dias e "[Mar 11-15]", "[Sep 1-16]"
e "[Sep 18-Oct 7]" são intervalos (D-228: o jogo fica sem a data, com "data entre ... (a página dá só o intervalo)");
"[Mar 20?]" e "[May 26?]" são datas duvidosas (D-246: o dia fica, com "data incerta (a página: 20/03?)"); "[tba]",
"[date?]", "[dates?]", "[Oct ?]" e "[not played]", sem data. O ano: de 2017/18 em diante a temporada vai de dezembro a outubro (dezembro no
ano de início, o resto no de fim).

Uso: python coleta/prk-1/ler_rsssf.py <temporada>
"""
from __future__ import annotations

import html
import json
import re
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from explicacoes import CONSERTA_TEXTO  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "prk-1" / "rsssf"
MESES = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
# o trecho da liga em cada página: temporada -> (começo, fim) por expressão regular (fim None = até o fim da página)
TRECHO: dict[str, tuple[str, str | None]] = {
    "1995": (r"Final Table:", None),
    "1996": (r"Top Final Table:", None),
    "2011": (r"Premier Soccer League", None),
    "2013": (r"\nPremier League\n", None),
    "2014": (r"\nChampionship\n", None),
    "2017/18": (r"DPRK Premier League", None),
    "2018/19": (r"DPRK Premier League", r"Mangyongdae Prize Sports Games 2019"),
    "2019/20": (r"DPRK Premier League", None),
    "2021/22": (r"DPRK Premier League", r"Mangyondae Sports Prize"),
    "2022/23": (r"DPRK Premier League", r"Hwaebul Cup 2023"),
    "2023/24": (r"DPRK Premier League 2023/24", r"DPRK Championships 2024"),
    "2024/25": (r"DPRK Premier League 2024/25", None),
}


def texto(arquivo: str) -> str:
    b = (PASTA / arquivo).read_bytes()
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")
    return t[:t.find("About this document")] if "About this document" in t else t


def _arquivos() -> dict[str, str]:
    idx = json.loads((PASTA / "paginas.json").read_text(encoding="utf-8"))
    saida = {}
    for arq, tit in idx.items():
        m = re.fullmatch(r"North Korea (\d{4}(?:/\d{2})?)", tit.strip())
        if m:
            saida[m.group(1)] = arq
    return saida


ARQUIVO = _arquivos()


def anos(tp: str) -> tuple[int, int]:
    a = int(tp[:4])
    return (a, a + 1) if "/" in tp else (a, a)


def trecho(tp: str) -> str:
    if tp not in ARQUIVO:
        return ""
    t = texto(ARQUIVO[tp])
    for (t_, _n), (velho, novo, _m) in CONSERTA_TEXTO.items():
        if t_ == tp:
            if velho not in t:
                raise SystemExit(f"CONSERTA_TEXTO não achou o texto em {tp}: {velho!r}")
            t = t.replace(velho, novo)
    ini, fim = TRECHO.get(tp, (None, None))
    if ini:
        m = re.search(ini, t)
        t = t[m.start():] if m else ""
    if fim:
        m = re.search(fim, t)
        t = t[:m.start()] if m else t
    return t


def _dia(tp: str, mes: int, dia: int) -> date:
    ini, fim = anos(tp)
    return date(ini if (ini == fim or mes >= 11) else fim, mes, dia)


def _br(d: date) -> str:
    return f"{d.day}/{d.month:02d}/{d.year}"


def _entre(a: date, b: date) -> str:
    """A nota da D-228 (25/12/2026), no formato comum: "data entre 2 e 3/12 (a página dá só o intervalo)"; "30/06 e
    01/07" quando o mês muda."""
    dias = f"{a.day} e {b.day}/{b.month:02d}" if a.month == b.month else f"{a.day:02d}/{a.month:02d} e {b.day:02d}/{b.month:02d}"
    return f"data entre {dias} (a página dá só o intervalo)"


def _cabecalho(tp: str, s: str) -> tuple[str | None, str]:
    """A data do colchete: (data ISO, observação). D-246 (30/12/2026): o dia com "?" ("[Mar 20?]") fica, com "data
    incerta (a página: 20/03?)" (fontes.rsssf_jogos tira a data se ela põe um clube com 2 jogos no mesmo dia). D-228
    (25/12/2026): os dois dias da rodada ("[Dec 2,3]", "[Jun 26,30]") e o intervalo ("[Sep 1-16]", "[Mar 16-18?]") ficam
    sem a data, com "data entre ... (a página dá só o intervalo)"."""
    s = s.strip().strip("[]").strip()
    sl = s.lower()
    m = re.fullmatch(r"([a-z]{3})\s+(\d{1,2})", sl)
    if m and m.group(1) in MESES:
        return _dia(tp, MESES[m.group(1)], int(m.group(2))).isoformat(), ""
    m = re.fullmatch(r"([a-z]{3})\s+(\d{1,2})\?", sl)
    if m and m.group(1) in MESES:
        d = _dia(tp, MESES[m.group(1)], int(m.group(2)))
        return d.isoformat(), f"data incerta (a página: {d.day:02d}/{d.month:02d}?)"
    m = re.fullmatch(r"([a-z]{3})\s+(\d{1,2})\s*,\s*(?:([a-z]{3})\s+)?(\d{1,2})", sl)
    if m and m.group(1) in MESES:
        a = _dia(tp, MESES[m.group(1)], int(m.group(2)))
        b = _dia(tp, MESES[m.group(3) or m.group(1)], int(m.group(4)))
        return None, _entre(a, b)
    m = re.fullmatch(r"([a-z]{3})\s+(\d{1,2})\s*-\s*(?:([a-z]{3})\s+)?(\d{1,2})(\??)", sl)
    if m and m.group(1) in MESES:
        a = _dia(tp, MESES[m.group(1)], int(m.group(2)))
        b = _dia(tp, MESES[m.group(3) or m.group(1)], int(m.group(4)))
        return None, _entre(a, b) + (f"; data incerta (a página: \"[{s}]\")" if m.group(5) else "")
    return None, f"sem data (RSSSF: \"[{s}]\")"


JOGO = re.compile(r"^(\S.*?\S)\s+(\d+)-(\d+)\s+(\S.*?)\s*(\[.*)?$")
SEM_PLACAR = re.compile(r"^(\S.*?\S)\s+(-|bt|awd)\s+(\S.*?)\s*(\[.*)?$")
TABELA = re.compile(r"^\s*(\d+)\.\s*(.+?)(?:\s{2,}(.*))?$")


# a partir desta linha de data a página não diz mais a rodada (2017/18: depois do "Round 25 [Jul 15 - apparently
# reported erroneously]", que tem um jogo só, vêm os blocos "[Sep 1-16]", "[Sep 18-Oct 7]"... com jogos de várias rodadas)
SEM_RODADA_DEPOIS = {"2017/18": "[Sep 1-16]"}


def _linhas_jogo(tp: str):
    rodada, data, obs = None, None, ""
    for linha in trecho(tp).split("\n"):
        l = linha.rstrip()
        if not l.strip():
            continue
        if l.strip() == SEM_RODADA_DEPOIS.get(tp):
            rodada = None
        m = re.match(r"^\s*Round\s+(\d+)\s*(\[.*\])?\s*$", l)
        if m:
            rodada = int(m.group(1))
            data, obs = _cabecalho(tp, m.group(2)) if m.group(2) else (None, "sem data")
            continue
        if re.match(r"^\s*\[[^\]]*\]\s*$", l):
            data, obs = _cabecalho(tp, l)
            continue
        if re.match(r"^\s*\d+\.\S", l) or re.search(r"\bbye\s*$", l):
            continue
        yield rodada, data, obs, l


def jogos(tp: str) -> list[dict]:
    saida = []
    for rodada, data, obs, l in _linhas_jogo(tp):
        m = JOGO.match(l)
        if m and not SEM_PLACAR.match(l):
            saida.append({"rodada": rodada, "data": data, "obs_data": obs, "mandante": m.group(1).strip(),
                          "visitante": m.group(4).strip(), "gm": int(m.group(2)), "gv": int(m.group(3)),
                          "nota": (m.group(5) or "").strip(), "linha": l})
    return saida


def sem_placar(tp: str) -> list[dict]:
    """Os jogos da página sem placar ("-", "bt", "awd" sem o placar dado)."""
    saida = []
    for rodada, data, obs, l in _linhas_jogo(tp):
        m = SEM_PLACAR.match(l)
        if m:
            saida.append({"rodada": rodada, "data": data, "obs_data": obs, "mandante": m.group(1).strip(),
                          "visitante": m.group(3).strip(), "marca": m.group(2), "nota": (m.group(4) or "").strip(),
                          "linha": l})
    return saida


def _numeros(resto: str) -> dict:
    """ "24  19  3  2  57-19  60  Champions", "22  41", "9   5  3  1    -    18  Champions", "11   7  3  1       24",
    "22  18  1  3  61- ?  55  [C]", "22                   49  [C]"."""
    r = {"jogos": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pontos": None, "obs": ""}
    s = (resto or "").strip()
    m = re.match(r"^(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(?:(\d+)\s*-\s*(\d+|\?)|-)?\s*(\d+)(.*)$", s)
    if m:
        r.update(jogos=int(m.group(1)), v=int(m.group(2)), e=int(m.group(3)), d=int(m.group(4)),
                 gp=int(m.group(5)) if m.group(5) else None,
                 gc=int(m.group(6)) if m.group(6) and m.group(6) != "?" else None,
                 pontos=int(m.group(7)), obs=m.group(8).strip())
        return r
    m = re.match(r"^(\d+)\s+(\d+)(.*)$", s)
    if m:
        r.update(jogos=int(m.group(1)), pontos=int(m.group(2)), obs=m.group(3).strip())
        return r
    r["obs"] = s
    return r


def tabelas(tp: str) -> list[tuple[str, list[dict]]]:
    saida, titulo, atual = [], "", None
    for linha in trecho(tp).split("\n"):
        l = linha.rstrip()
        m = TABELA.match(l)
        if m and re.match(r"^\s*\d+\.\S", l):   # " 1.April 25 ...": o número colado no nome (jogo nunca começa assim)
            if atual is None:
                atual = []
                saida.append((titulo, atual))
            atual.append(dict(_numeros(m.group(3)), pos=int(m.group(1)), nome=m.group(2).strip()))
            continue
        if l.strip():
            atual = None
            if l.strip().endswith(":"):
                titulo = l.strip().rstrip(":")
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    tp = sys.argv[1]
    for t, ls in tabelas(tp):
        print("==", t)
        for x in ls:
            print("  ", x)
    js = jogos(tp)
    for j in js:
        print(j["rodada"], j["data"], j["obs_data"][:40], "|", j["mandante"], j["gm"], "-", j["gv"], j["visitante"], j["nota"])
    print(len(js), "jogos;", len(sem_placar(tp)), "sem placar")
