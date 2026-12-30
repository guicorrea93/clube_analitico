"""Lê as páginas da RSSSF da liga da Cisjordânia (data/coleta/ple-1/rsssf/, pasta tablesp/ da RSSSF). A temporada de cada
página é o título dela, em rsssf/paginas.json ("Palestine 1976/77" -> "1976/77", "Palestina 2018/19" -> "2018/19"). O
nome do arquivo engana: pales2019.html é a 2018/19, pales06.html a 2005/06 e pales08.html a 2008/09.

Cada página traz todo o futebol do ano: a liga da Cisjordânia, a de Gaza, as copas (West Bank Cup, Yassir Arafat Cup,
Super Cup, Palestine Cup, FA Cup), a 2ª divisão ("West Bank First Division", "Division B") e as de baixo. Desde 2009/10
a página começa por um índice com os nomes das seções. A liga é só o trecho que começa na linha do título dela (INICIO:
"West Bank League", "Division A" em 2009/10, "West Bank Premier League 2005/06" e "2008/09"; a última linha com o título,
porque a primeira é a do índice) e acaba no título da seção seguinte (FIM). As páginas de 1976/77 a 1997 só têm o
campeão ou os primeiros colocados, sem números (o importar.py os lê à mão, em PARCIAL).

A liga vem nestes formatos:
- tabela final (" 1.Hilal Al-Quds   22  13  6  3  49-19  45  [C]  Champions"; a "Halfway Table" no meio; a "Table at
  abandonment" de 2023/24; notas entre colchetes depois dos pontos: "[C]", "[P]", "[*]", "[East Jerusalem]", o
  confronto direto "[4 2 1 1 8-6 7]"); a tabela final se repete no fim das rodadas;
- rodadas ("Round 1", com a data na linha "[Aug 30]" ou no título: "Round 21 [Apr 25]"), os jogos
  ("Al-Thahriyeh   0-2 Wadi Al-Neiss"), os jogos dados ("Markaz Balata   awd Thagafi Tulkarm   [awarded 0-3; ...]"),
  os abandonados ("... abd ... [abandoned at 1-0 in second half]"; o resto do jogo, quando houve, vem depois:
  "[remaining time]", "[second half]"), os anulados ("[annulled]"), os sem placar (" -  ", "n/p");
- nenhuma página tem os autores dos gols.
O ano da data sem ano: a janela da temporada (datas_rsssf.ano_na_temporada: setembro a dezembro no primeiro ano,
janeiro a junho no segundo, julho e agosto conforme a página já tenha passado por janeiro a junho). Todas as temporadas
com jogos são de dois anos (de agosto ou setembro a maio ou junho).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": []}; para ver:
python coleta/ple-1/ler_rsssf.py <temporada>   (ex.: 2018/19)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "ple-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/\" -]*?[\w.)'\"]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*:|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
# o jogo abandonado ("Ahli Al-Khalil   abd Markaz Balata   [abandoned at 1-0 in second half]"): o dia fica guardado para
# o resto do jogo, jogado depois ("[remaining time]", "[second half]"; D-259, 30/12/2026)
ABD = re.compile(rf"^\s*({NOME})\s+abd\s+({NOME})\s*(\[.*)?$")
# o dia marcado como incerto no cabeçalho ("[Oct 30?]"; D-246, 30/12/2026)
INCERTA = re.compile(r"\[\s*[A-Za-z]{3}[a-z]*\.?\s+\d{1,2}\s*\?")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/\" -]|(?<=[\w -])\d)*?(?:{L}|[.)'\"]|(?<=[\w -])\d)"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown|tba)\s*\]", flags=re.I)
# o jogo sem placar ("Al-Arabi   -  Markaz Tulkarem", "n/p", "abd") não é título de seção
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|unk|-|\?\?\?)(\s|$)")
# o título da liga na página (a última ocorrência é a seção; a primeira, nas páginas com índice, é a linha do índice)
INICIO = re.compile(r"^(West Bank League|Division A|West Bank Premier League \d{4}/\d{2})\s*$")
# o título da seção seguinte (as copas, a 2ª divisão, Gaza) ou o rodapé ("2011/12", "list of champions")
FIM = re.compile(r"^(West Bank Cup|Yassir Arafat|Super Cup|West Bank Super|Division B|West Bank First Division|"
                 r"First Division \(West Bank\)|FA Cup|Gaza Strip|Palestine Cup|West Bank Second|West Bank Club|"
                 r"\d{4}/\d{2}\s*$|list of)")

# temporada -> arquivo da RSSSF, pelo título da página ("Palestina 2018/19" -> "2018/19", "Palestine 1984" -> "1984")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Palestin[ae] (\d{4})(?:/(\d{2,4}))?", _t.strip())
        if _m:
            ARQUIVO[_m.group(1) + (f"/{_m.group(2)[-2:]}" if _m.group(2) else "")] = _a


def anos(tp: str) -> tuple[int, int]:
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)


def texto(tp: str) -> str:
    """A página inteira, sem as marcas do HTML, com as correções de explicacoes.CONSERTA_TEXTO."""
    arq = PASTA / ARQUIVO.get(tp, "-")
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        t = b.decode("utf-16")
    else:
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:   # pales07.html (2006/07) em cp1252
            t = b.decode("cp1252", errors="replace")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def trecho(tp: str) -> list[str]:
    """As linhas da liga da Cisjordânia na página (do título da liga ao título da seção seguinte)."""
    ls = texto(tp).split("\n")
    ini = [i for i, l in enumerate(ls) if INICIO.match(l)]
    if not ini:
        return []
    # com índice, o título aparece no índice e na seção; sem índice, uma vez só
    i0 = ini[1] if len(ini) >= 2 else ini[0]
    for k in range(i0 + 1, len(ls)):
        if FIM.match(ls[k]):
            return ls[i0:k]
    return ls[i0:]


def _data(s: str, tp: str, virou: bool) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    ini, fim = anos(tp)
    ano = ano_escrito or (ini if ini == fim else ano_na_temporada(mes, dia, fim, virou))
    return datetime.date(ano, mes, dia).isoformat()


def pagina(tp: str) -> dict:
    """Tabelas e jogos do trecho da liga."""
    linhas = trecho(tp)
    tabelas, jogos = [], []
    secao, data, bloco = "", None, ""
    virou = False   # a página já passou por uma data de janeiro a junho
    incerta = ""   # "30/10?": o dia do cabeçalho com "?" (D-246)
    abd: dict = {}   # (mandante, visitante) do jogo abandonado -> o dia dele (D-259)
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
        if re.match(r"(?i)^round 1(\s|\[|$)", s):
            # a 1ª rodada é do 1º ano: em 2008/09 o desempate do 10º lugar ("Playoff for Tenth Place [Jan 16]") vem antes
            # das rodadas na página e levava as rodadas de agosto de 2008 para 2009 (conferência de 30/12/2026)
            virou = False
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1 or
                            tabelas[-1].get("_linha") == i - 2 and re.fullmatch(r"[\s-]*", linhas[i - 2]))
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
            if dado and not re.search(r"(?i)annulled", txt):
                campo = re.search(r"(?:originally|abandoned at) (\d+)-(\d+)", txt)
                jogos.append({"secao": secao, "bloco": bloco, "fora": False, "data": data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None})
            continue
        b = ABD.match(linha)
        if b:
            abd[(b.group(1).strip(), b.group(2).strip())] = data
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas não é jogo: nome em minúscula ou com palavras do inglês
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by|the|for|enter)\b", n)
                     or n[:1].islower() for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            proprio = ler_data(j.group(5))
            obs = j.group(5).strip()
            jogos.append({"secao": secao, "bloco": bloco, "fora": False, "data": proprio or data,
                          "mandante": j.group(1).strip(), "visitante": j.group(4).strip(), "obs": obs, "linha": s,
                          "autores": "", "gm": int(j.group(2)), "gv": int(j.group(3)), "awd": False, "campo": None,
                          "incerta": "" if proprio else incerta,
                          "inicio": abd.get((j.group(1).strip(), j.group(4).strip())) if
                          re.search(r"(?i)^\[?(remaining time|second half)\]?$", obs) else None})
            continue
        d = ler_data(s)
        if d:
            data = d
            incerta = f"{d[8:]}/{d[5:7]}?" if INCERTA.search(s) else ""
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if not re.match(r"(?i)^(round|week|final table|tables?|halfway)", cab):
                    bloco = cab
            continue
        if SEM_DATA.match(s):
            data, incerta = None, ""
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s) and "|" not in s
                and not s.startswith(("NB", "(", "*", "-", "=", "Promoted", "Relegated", "Qualified", "Champions:"))
                and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|playoff|championship)", s):
                data, incerta = None, ""
            if not re.match(r"(?i)^(round|week|final table|tables?|halfway|table at|table:)", s):
                bloco = s
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": []}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:30])
    for x in p["jogos"]:
        print("J", x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["obs"][:50])
