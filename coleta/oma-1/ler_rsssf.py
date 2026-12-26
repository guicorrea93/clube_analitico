"""Lê as páginas da RSSSF da liga omanita (data/coleta/oma-1/rsssf/, pasta tableso/ da RSSSF; a temporada de cada
página é o título dela, em rsssf/paginas.json: "Oman 1987/88" -> "1987/88", "Oman 1999/2000" -> "1999/00", a grafia da
lista de campeões).

Cada página traz a liga e, depois, outras competições do ano (Sultan Qaboos Cup, Supercopa, Prime Cup, Professional
Cup, Copa da Federação, a 1ª divisão, que é o 2º nível, a repescagem "Promotion/Relegation Playoff"), que vão para
`fora`. Das páginas de 2009/10 em diante, o começo traz o índice das competições ("OFA Oman Mobile League", "Sultan Cup",
"First Division"): a leitura só corta depois de ver a liga. A liga vem nestes formatos:
- tabela final (" 1.Zofar   18 10  4  4  29-21  34  [Salala]  Champions"; a cidade e as marcas "[C]", "[P]", "[-6]"
  entre colchetes; "Halfway Table" no meio da temporada; a mesma tabela repetida no começo e no fim da página; o
  empatado sem número, "   Fanja  26 15 5 6 33-24 50", 2012/13);
- rodadas com os jogos ("Round 1 [Nov 26]", "Nasr    0-1 Oman"; os autores na linha de baixo entre colchetes:
  "[Toufiq Balagha 49pen, Saif Sultan 66]"); jogo dado: "Saham  awd Fanja  [awarded 3-0, originally 3-1; ...]", com o
  motivo às vezes continuado na coluna da direita da linha de baixo ("Bahla  7-0 Mirbat   ineligible player]");
  abandonado: "Dhofar  abd Nahda  [abandoned, ...]" (fica fora; a "[replay]" vem depois);
- o desempate do título ("Championship Playoff": 2011/12 e 2012/13), lido como os jogos.
O ano da data sem ano sai da janela da temporada (datas_rsssf.ano_na_temporada: setembro a dezembro no primeiro ano,
janeiro a junho no segundo, julho e agosto pela virada da página); 2019/20 parou pela covid em março de 2020 e voltou em
outubro de 2020 (PAUSA: as datas depois da nota da pausa ficam no segundo ano).
Rodada de vários dias ("Round 12 [Feb 20,21]", "[Jan 27,28]", "Round 14 [Mar 10-13]"; 1996/97 e 1999/00): a data do jogo é
o 1º dia (só para a ordem dos jogos) e "entre" guarda o 1º e o último dia (D-228, 25/12/2026: no pacote o jogo fica sem
data, com a nota "data entre ..."; importar.d228).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": []}; para ver:
python coleta/oma-1/ler_rsssf.py <temporada>   (ex.: 1998/99)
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
from datas_rsssf import MES_RX, MESES, ano_na_temporada, mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "oma-1" / "rsssf"
NOME = r"[A-Za-z'][\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NOME_T = r"[A-Za-z'](?:[A-Za-z'.,&()/ -]|(?<=[A-Za-z0-9 -])\d)*?(?:[A-Za-z.)']|(?<=[A-Za-z0-9-])\d)"
# "-." para o time que desistiu (sem posição)
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# o empatado na posição vem sem o número ("   Fanja   26  15  5  6  33-24  50", 2012/13): a posição do de cima
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|super ?cup|shield|first division|division one|second division|"
                          r"third division|promotion|relegation playoff|club competitions|awards|friendl|qaboos")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|\?\?\?)(\s|$)")

# temporada -> arquivo da RSSSF, pelo título da página ("Oman 1999/2000" -> "1999/00")
ARQUIVO: dict[str, str] = {re.sub(r"^(\d{4})/\d{2}(\d{2})$", r"\1/\2", t.replace("Oman ", "").strip()): a for a, t in
                           json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items()
                           if a != "omanchamp.html"} if (PASTA / "paginas.json").exists() else {}
# a nota da pausa da covid (2019/20): as datas depois dela são do segundo ano (outubro e novembro de 2020)
PAUSA = {"2019/20": "league suspended until Oct 23"}


def anos(tp: str) -> tuple[int, int]:
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)


def texto(tp: str) -> str:
    arq = PASTA / ARQUIVO.get(tp, "-")
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


class _Datas:
    """O ano das datas sem ano da página: pela janela da temporada e pela virada (a primeira data de janeiro a junho)."""

    def __init__(self, tp: str):
        self.tp, self.virou, self.pausa = tp, False, False

    def __call__(self, s: str) -> str | None:
        md = mes_dia(s)
        if not md:
            return None
        mes, dia, ano_escrito = md
        ini, fim = anos(self.tp)
        if ano_escrito:
            ano = ano_escrito
        elif ini == fim:
            ano = ini
        elif self.pausa:
            ano = fim
        else:
            ano = ano_na_temporada(mes, dia, fim, self.virou)
        if not ano_escrito and mes <= 6:
            self.virou = True
        return datetime.date(ano, mes, dia).isoformat()


# "[Feb 20,21]", "[Mar 10-13]", "[Sep 30, Oct 1]": o 1º e o último dia (o ano de "[Sep 15, 2011]" não casa: 4 dígitos)
INTERVALO = re.compile(rf"\[\s*{MES_RX}\.?\s+(\d{{1,2}})\s*(?:-|,|&|/)\s*(?:{MES_RX}\.?\s+)?(\d{{1,2}})\s*\]", re.I)


def _intervalo(s: str, d1: str | None) -> tuple[str, str] | None:
    """O 1º e o último dia da rodada de vários dias (D-228); d1 é a data já lida do 1º dia (o ano dela)."""
    m = INTERVALO.search(s or "")
    if not m or not d1:
        return None
    mes1 = MESES[m.group(1).lower()[:3]]
    mes2 = MESES[m.group(3).lower()[:3]] if m.group(3) else mes1
    ini = datetime.date.fromisoformat(d1)
    if (ini.month, ini.day) != (mes1, int(m.group(2))):
        return None
    try:
        fim = datetime.date(ini.year + (1 if mes2 < mes1 else 0), mes2, int(m.group(4)))
    except ValueError:
        return None
    return (d1, fim.isoformat()) if fim > ini else None


def entre(d1: str, d2: str) -> str:
    """Texto da nota D-228: "data entre 20 e 21/02 (a página dá só o intervalo)"; "30/09 e 01/10" se o mês muda."""
    dias = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{d1[8:]}/{d1[5:7]} e {d2[8:]}/{d2[5:7]}"
    return f"data entre {dias} (a página dá só o intervalo)"


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Hilal Hamid 44,88; Yasser Saeed 83]" -> ([(nome, minuto, tipo)...] do mandante, [...] do visitante); None quando
    não dá para separar os lados. Os lados vêm separados por ";" (às vezes por " - ")."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\((\s*\d+'[^()]*)\)",
               lambda m: " " + re.sub(r"o\.g\.?", "og", m.group(1).replace("pen.", "pen")).replace("'", "").replace(";", ","), s)
    s = re.sub(r"(\d)'", r"\1", s)   # "Imad Suleyman 54'"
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
        for parte in re.finditer(r"([A-Za-z'?][^\d;,()]*?)\s+((?:\d+(?:\+\d+)?\s*(?:pen|p|og|o\.g\.)?\s*,?\s*)+)", lado):
            nome = parte.group(1).strip(" .'-;")
            if not nome or nome.lower() in ("og", "pen") or "?" in nome:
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
    _data = _Datas(tp)
    tabelas, jogos = [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    entre_ = None   # o 1º e o último dia da rodada de vários dias (D-228)
    # só as páginas de 2009/10 em diante começam pelo índice das competições: nas outras, o primeiro título de outra
    # competição já corta a leitura (1983/84 e 1994/95 não têm jogos da liga, só os da copa)
    if tp < "2009/10":
        viu_liga = True
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        if PAUSA.get(tp) and PAUSA[tp] in s:
            _data.pausa = True
        # o empatado sem número logo abaixo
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
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                orig = re.search(r"originally (\d+)\s*-\s*(\d+)", txt)
                d_txt = _data(txt)
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d_txt or data,
                              "entre": _intervalo(txt, d_txt) if d_txt else entre_,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(orig.group(1)), int(orig.group(2))) if orig else None})
                viu_liga = viu_liga or not fora
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas não é jogo
        if j and any(sum(1 for w in n.split() if w[:1].islower()) >= 2 for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            d_linha = _data(j.group(5))
            d = d_linha or data
            e_ = _intervalo(j.group(5), d_linha) if d_linha else entre_
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox) and not SEM_DATA.match(prox):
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
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d, "entre": e_, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": "" if awd else aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo})
            viu_liga = viu_liga or not fora
            continue
        d = _data(s)
        if d:
            data = d
            entre_ = _intervalo(s, d)
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            # "[Feb 20]          suspended player]": o resto do motivo de um jogo dado, na coluna da direita
            if cab and not cab.startswith("[") and not cab.endswith("]"):
                secao = cab
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper() and trecho is None:
                    fora = True
            continue
        if SEM_DATA.match(s):
            data = entre_ = None
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff|championship)", s):
                data = entre_ = None
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at)", s):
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
