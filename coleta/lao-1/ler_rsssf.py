"""Lê as páginas da RSSSF da liga de Laos (data/coleta/lao-1/rsssf/, pasta tablesl/ da RSSSF).

A temporada de cada página sai do título dela (rsssf/paginas.json): "Laos 2004" -> "2004"; "Laos 2005/06" -> "2005/06";
"Laos 2024/25" (laos2025.html) -> "2024/25". A página "Laos 2007/08" (laos08.html) é a "League 2008", de janeiro a junho
de 2008, que a lista de campeões chama de "2008" (decisão do Guilherme de 23/12/2026, (5)): temporada "2008". Não há
página de 1990, 1992 a 1995, 1997 e 1999 (só o campeão, na lista). A "Laos 2008/09" (cancelada) e a "Laos 2026/27"
(em andamento) ficam fora do escopo.

Cada página traz várias competições do ano (Prime Minister's Cup, LFF Cup, National Games, a 2ª divisão). O trecho da
1ª divisão:
- de 2010 em diante, pelo índice do topo ("Lao League 2010", "Prime Minister's Cup 2010"): do título da liga, repetido
  abaixo do índice, até o título da competição seguinte do índice;
- antes, pelas expressões de TRECHO (a "L-League" ou "Lao League 1" até a copa, a 2ª divisão ou os promovidos).

Formatos:
- tabela final (" 1.MCTPC   20 18  1  1  94-10   55  Champions"), tabela sem os gols (2006/07: " 7.Ministry of Public
  Security FC   14  3  4  7       13"; 2011, com o saldo só de dois clubes: " 3.Ezra Training Centre FC  18 11  4  3   +55
  37"), tabela parcial (2010: "Final Ranking" só com a ordem e os números do campeão);
- datas "[Feb 6]" e rodadas "Round 3 [Jun 3]"; as datas incertas ("[Oct 23?]", "[Nov 5 or 12?]", "[Jan 5,6]", "[date?]",
  "[Jun 6-14?]", "[tba]") deixam o jogo sem a data, com o texto em "data_texto";
- jogos "Bank   1-0  Public Health Ministry", "National University  awd  Na Video  [awarded 0-3, ...]"; resultados sem
  placar ("bt" venceu, "lt" perdeu, "drw" empatou, "-" sem resultado, "abd" abandonado, "w/o"), que vão para
  `sem_placar`; o adversário desconhecido ("MIC/Ezra", "[unknown]") também vai para `sem_placar`;
- autores na linha de baixo, recuada ("  [Bounlap Khenkittisack 35, Phonesouk Sitthilath 60, ..., Chalana Luang-amath 73,
  74, 90, Lamnao Singto 76; Phutthasith Keosavath 90]", 2003), às vezes em duas linhas.

Uso como biblioteca: pagina(temporada) -> {"tabelas": [[linha, ...], ...], "jogos": [...], "sem_placar": [...],
"sobras": [...]}; para ver: python coleta/lao-1/ler_rsssf.py <temporada>
"""
from __future__ import annotations

import datetime
import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from datas_rsssf import mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "lao-1" / "rsssf"
NOME = r"(?:\[unknown\]|[A-Za-z'\"][\w'\".&()/ -]*?[\w.)'\"])"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(awd|abd|bt|lt|drw|n/p|w/o|-)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b\s*(.*)$")
# sem os gols (2006/07, 2011): " 1.MPWT FC   18 16  2  0         50  Champions"; o saldo opcional (" +55 ", 2011)
TABELA_SEM_GOLS = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(?:([+-]\d+)\s+)?(\d+)\b\s*(.*)$")
RODADA = re.compile(r"(?i)^round\s+(\d+)\b(?!\?)")
INCERTA = re.compile(r"(?i)^\[[^\]]*(\?|\d\s*,\s*\d|\d\s*-\s*\d|\bor\b|tba|unknown|date)[^\]]*\]")

# temporada -> arquivo da RSSSF, pelo título da página
ARQUIVO: dict[str, str] = {}
for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
    _tp = re.fullmatch(r"Laos (\d{4}(?:/\d{2})?)", _t.strip()).group(1)
    ARQUIVO["2008" if _tp == "2007/08" else _tp] = _a
TITULO = {tp: ("Laos 2007/08" if tp == "2008" else f"Laos {tp}") for tp in ARQUIVO}
# o trecho da liga nas páginas de antes de 2010: (começo, fim), expressões sobre a linha sem os espaços das pontas; o
# começo é a primeira linha que casa (excluída), o fim a primeira depois dela (excluída)
TRECHO: dict[str, tuple[str, str]] = {
    "2001": (r"^National Club Championship 2001$", r"^Championship League 2001"),
    "2002": (r"^L League \(First Division\) 2002$", r"^Second Division$"),
    "2003": (r"^L-League$", r"^Prime Minister's Cup 2003$"),
    "2004": (r"^L-League$", r"^Promoted from 2nd Level"),
    "2005": (r"^Lao League 1$", r"^Promoted: Vilakone"),
    "2005/06": (r"^Lao League 1$", r"^National Games 2005"),
    "2006/07": (r"^Lao League 1$", r"^Promoted: Moon the Night"),
    "2008": (r"^League 2008$", r"^Prime Minister's Cup 2007"),
}


def anos(tp: str) -> tuple[int, int]:
    """(ano de início, ano de fim): "2005/06" -> (2005, 2006); as outras no ano civil."""
    ini = int(tp[:4])
    return (ini, ini + 1) if "/" in tp else (ini, ini)


def texto(tp: str) -> str:
    arq = PASTA / ARQUIVO.get(tp, "-")
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def trecho(tp: str) -> list[str]:
    """As linhas da liga na página da temporada."""
    linhas = texto(tp).split("\n")
    if not linhas or not ARQUIVO.get(tp):
        return []
    if tp in TRECHO:
        ini, fim = TRECHO[tp]
        a = next(i for i, l in enumerate(linhas) if re.search(ini, l.strip()))
        b = next(i for i in range(a + 1, len(linhas)) if re.search(fim, linhas[i].strip()))
        return linhas[a + 1:b]
    if int(tp[:4]) < 2010:
        return []   # 1991, 1996, 1998, 2000: a página só tem o campeão (lido na lista)
    # o índice: as linhas depois do segundo título da página ("Laos 2016") até a primeira linha em branco
    tit = [i for i, l in enumerate(linhas) if l.strip() == TITULO[tp]]
    i = tit[1] + 1
    while not linhas[i].strip():
        i += 1
    indice = []
    while linhas[i].strip():
        indice.append(linhas[i].strip())
        i += 1
    a = next(k for k in range(i, len(linhas)) if linhas[k].strip() == indice[0])
    b = next((k for k in range(a + 1, len(linhas)) if linhas[k].strip() in indice[1:]), len(linhas))
    return linhas[a + 1:b]


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= 7 else fim


def _data(s: str, tp: str) -> str | None:
    if INCERTA.match(s.strip()):
        return None
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def autores(txt: str) -> list[list[tuple[str, int | None, str]]]:
    """"[Bounlap Khenkittisack 35, ..., Chalana Luang-amath 73, 74, 90, Lamnao Singto 76; Phutthasith Keosavath 90]" ->
    [[(nome, minuto, tipo), ...], [...]] (o ";" separa os lados); o minuto solto ("74") é do autor anterior; "90+3" é o
    90 com acréscimo; "pen" e "og" marcam o pênalti e o gol contra. Sem casar, devolve []."""
    s = txt.strip().lstrip("[").rsplit("]", 1)[0]
    saida = []
    for lado in s.split(";"):
        gols, ultimo = [], None
        for item in (x.strip() for x in lado.split(",") if x.strip()):
            m = re.fullmatch(r"([A-Za-z][A-Za-z' .-]*?)?\s*(\d+)(?:\+(\d+))?\s*(pen|og)?", item)
            if not m or (not m.group(1) and not ultimo):
                return []
            nome = (m.group(1) or "").strip() or ultimo
            ultimo = nome
            tipo = "contra" if m.group(4) == "og" else "penalti" if m.group(4) else "normal"
            gols.append((nome, int(m.group(2)), int(m.group(3)) if m.group(3) else None, tipo))
        saida.append(gols)
    return saida


def pagina(tp: str) -> dict:
    linhas = trecho(tp)
    tabelas, jogos, sem_placar, sobras = [], [], [], []
    secao, titulo_tab, data, data_txt, rodada = "", "", None, "", None
    ultima_tab = -9
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s or re.fullmatch(r"[-\s]+", s):
            continue
        t = TABELA.match(linha) or TABELA_SEM_GOLS.match(linha)
        if t and re.match(r"^\s*(\d+|-)\.\S", linha):
            g = t.groups()
            if t.re is TABELA:
                num = dict(jogos=int(g[2]), v=int(g[3]), e=int(g[4]), d=int(g[5]), gp=int(g[6]), gc=int(g[7]),
                           pontos=int(g[8]), saldo=None)
                obs = g[9]
            else:
                num = dict(jogos=int(g[2]), v=int(g[3]), e=int(g[4]), d=int(g[5]), gp=None, gc=None, pontos=int(g[7]),
                           saldo=int(g[6]) if g[6] else None)
                obs = g[8]
            if i - 1 - ultima_tab > 2 or not tabelas:
                tabelas.append([])
            ultima_tab = i - 1
            tabelas[-1].append(dict(num, pos=None if g[0] == "-" else int(g[0]), nome=g[1].strip(), obs=obs.strip(),
                                    titulo=titulo_tab, secao=secao))
            continue
        if re.match(r"^\s*(\d+)?\s*\.\s*\S", linha):   # linha numerada sem números (participantes, "Final Ranking")
            m = re.match(r"^\s*(\d+)?\s*\.\s*(.+?)\s*$", linha)
            if i - 1 - ultima_tab > 2 or not tabelas:
                tabelas.append([])
            ultima_tab = i - 1
            tabelas[-1].append(dict(jogos=None, v=None, e=None, d=None, gp=None, gc=None, pontos=None, saldo=None,
                                    pos=int(m.group(1)) if m.group(1) else None, nome=m.group(2), obs="",
                                    titulo=titulo_tab, secao=secao, so_nome=True))
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"(?i)^\s*(round|table|final table)\b", linha):
            obs = (j.group(5) or j.group(6) or "").strip()
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            if k < len(linhas) and linhas[k][:1].isspace() and linhas[k].strip().startswith("[") \
                    and not mes_dia(linhas[k]):
                aut, i = linhas[k].strip(), k + 1
                while "]" not in aut and i < len(linhas):
                    aut += " " + linhas[i].strip()
                    i += 1
            x = {"data": data, "data_texto": data_txt, "rodada": rodada, "secao": secao, "mandante": j.group(1).strip(),
                 "visitante": j.group(4).strip(), "gm": int(j.group(2)), "gv": int(j.group(3)), "obs": obs,
                 "autores": aut, "awd": False, "campo": None, "linha": s}
            if "/" in x["mandante"] + x["visitante"] or "[" in x["mandante"] + x["visitante"]:
                sem_placar.append(dict(x, tipo=f"{x['gm']}-{x['gv']}"))   # o adversário não é conhecido ("MIC/Ezra")
            else:
                jogos.append(x)
            continue
        sp = SEM_PLACAR.match(linha)
        if sp:
            obs = (sp.group(4) or sp.group(5) or "").strip()
            x = {"data": data, "data_texto": data_txt, "rodada": rodada, "secao": secao,
                 "mandante": sp.group(1).strip(), "visitante": sp.group(3).strip(), "tipo": sp.group(2), "obs": obs,
                 "linha": s}
            dado = re.search(r"(?i)awarded (\d+)-(\d+)", obs)
            if sp.group(2) == "awd" and dado:   # jogo dado: entra com o placar dado
                campo = re.search(r"(?i)originally (\d+)-(\d+)", obs)
                jogos.append({"data": data, "data_texto": data_txt, "rodada": rodada, "secao": secao,
                              "mandante": x["mandante"], "visitante": x["visitante"], "gm": int(dado.group(1)),
                              "gv": int(dado.group(2)), "obs": obs, "autores": "", "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None, "linha": s})
            else:
                sem_placar.append(x)
            continue
        if s.startswith("["):
            if INCERTA.match(s) or mes_dia(s):
                data = _data(s, tp)
                data_txt = "" if data else re.match(r"\[[^\]]*\]", s).group(0)
                continue
        if s.endswith(":") and re.search(r"(?i)table|ranking|participants", s):
            titulo_tab = s.rstrip(":")
            continue
        if not linha[:1].isspace() and len(s) < 60 and not s.startswith(("NB", "[", "(")):
            secao = re.sub(r"\s*\[[^\]]*\]", "", s).strip()
            col = re.search(r"\[[^\]]*\]", s)
            d = _data(col.group(0), tp) if col else None
            r = RODADA.match(s)
            if r:
                rodada = int(r.group(1))
            elif re.match(r"(?i)^(round|inferred|final round)", s):
                rodada = None
            if col:
                data, data_txt = d, ("" if d else col.group(0))
            elif re.match(r"(?i)^(round|inferred)", s):
                data, data_txt = None, ""
            continue
        sobras.append(s)
    return {"tabelas": tabelas, "jogos": jogos, "sem_placar": sem_placar, "sobras": sobras}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for k, tab in enumerate(p["tabelas"]):
        for x in tab:
            print("T", k, x["titulo"][:22], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"],
                  x["pontos"], "|", x["obs"][:30])
    for x in p["jogos"]:
        print("J", x["secao"][:22], x["rodada"], x["data"] or x["data_texto"], x["mandante"], x["gm"], x["gv"],
              x["visitante"], "|", x["obs"][:40], "|", x["autores"][:60])
    for x in p["sem_placar"]:
        print("S", x["secao"][:22], x["data"] or x["data_texto"], x["mandante"], x["tipo"], x["visitante"], "|",
              x["obs"][:40])
    for s in p["sobras"]:
        print("?", s[:100])
    print(len(p["jogos"]), "jogos")
