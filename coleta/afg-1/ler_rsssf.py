"""Lê as páginas da RSSSF da liga do Afeganistão (data/coleta/afg-1/rsssf/, pasta tablesa/ da RSSSF).

A temporada de cada página sai do título dela (rsssf/paginas.json): "Afghanistan 2012" -> "2012"; "Afghanistan 2024/25"
(afgh2025.html) -> "2024/25"; "Afghanistan 2025" (afgh2026.html) -> "2025"; "Afghanistan 2026" (afgh2026b.html) -> "2026".
Da liga de Cabul (1946 a 2011) só 5 páginas têm alguma coisa da liga: 1984 (os 3 primeiros, lidos à mão em
importar.PODIO), 2006 (um jogo e o topo dos grupos), 2007 (a tabela final da Kabul Premier League), 2009 (o topo da
tabela no meio do campeonato) e 2010 (2 jogos do Kabul "A" League). As de 2002, 2005, 2008 e 2011 não têm nada da liga
(torneios de seleção, a National Unity Cup em Herat, o Inter-zone Trophy), e a afgh-maiwand.html só tem a história do
Maiwand CSC (o título de 1997/98).

Cada página traz várias competições do ano. O trecho da 1ª divisão (`trecho`):
- de 2012 em diante, do título da liga repetido abaixo do índice do topo ("Roshan Afghan Premier League", "Afghanistan
  Champions League 2022") até o título da competição seguinte ("Inter-zone Soccer Trophy 2012", "Provincial Leagues",
  "Promotion Playoff", "Herat Premier League") ou até os links do fim da página ("2013", "2024/25");
- antes, pelas expressões de TRECHO.

Formatos:
- tabela (" 1.Attack Energy FC (Herat)    11  10  1  0  36- 6  31  [P]  Champions"; " 1.Toofan Harirod FC   3   3  0
  0  12- 1   9  [Western region]"), com as notas à direita (região, "[C]" campeão do ano anterior, "[P]" promovido, "[N]"
  novo, "[3-1]" o confronto direto, "[2 1 0 1 3-3 3]" a mini-tabela do desempate); "-." para o clube excluído (2024/25:
  o MGM Khadim);
- títulos de seção sem recuo ("Group 1", "Group A", "Semifinals", "First Legs", "Second Legs", "Third Place Match
  [Oct 18]", "Final [Oct 19]", "Round 3"); a data em linha própria ("[Sep 18]", "[Mar 25?]", "[Oct ?]" sem o dia);
- jogos "Toofan            2-1 Simorgh", "Maiwand            2-10 Aino Mina", "Oqaban  1-3 Simorgh   [aet]",
  "Maiwand  1-1 Oqaban   [aet, 7-8 pen]", "Khadim  1-3 Abu Muslim  [annulled]"; os sem placar ("Istiqlal  -  Jabal
  Siraj", 2021) vão para `sem_placar`; "Attack Energy  bye" é ignorado;
- autores na linha de baixo, recuada ("  [Rahmatullah Khairkhwah 102]", final de 2018; "  [Fardin Hakimi 19]", 2020).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [[linha, ...], ...], "jogos": [...], "sem_placar": [...],
"sobras": [...]}; para ver: python coleta/afg-1/ler_rsssf.py <temporada>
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "afg-1" / "rsssf"
NOME = r"[A-Za-z'\"][\w'\".&()/ -]*?[\w.)'\"]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(awd|abd|bt|lt|drw|unk|-)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b\s*(.*)$")
RODADA = re.compile(r"(?i)^round\s+(\d+)\b")
# o trecho da liga: temporada -> (começo, nº da ocorrência do começo, fim); expressões sobre a linha sem os espaços das
# pontas; o começo e o fim ficam de fora
FIM_PADRAO = r"^(Inter-zone Soccer Trophy.*|Provincial Leagues|Promotion Playoff|Herat Premier League|Regional Leagues|" \
             r"Other Tournaments.*|\d{4}(?:/\d{2})?|list of champions)$"
TRECHO: dict[str, tuple[str, int, str]] = {
    "2006": (r"^Kabul League$", 1, r"^Champions:"),
    "2007": (r"^Kabul Premier League$", 1, r"^NB: 2 more losses"),
    "2009": (r"^Kabul League$", 1, r"^Champions:"),
    "2010": (r"^Kabul \"A\" League$", 2, r"^Kabul \"B\" League$"),
    "2012": (r"^Roshan Afghan Premier League$", 2, FIM_PADRAO),
    "2013": (r"^Roshan Afghan Premier League$", 2, FIM_PADRAO),
    "2021": (r"^Afghanistan Champions League 2021$", 2, FIM_PADRAO),
}

# temporada -> arquivo da RSSSF, pelo título da página
ARQUIVO: dict[str, str] = {}
for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
    _m = re.fullmatch(r"Afghanistan (\d{4}(?:/\d{2})?)", _t.strip())
    if _m:
        ARQUIVO[_m.group(1)] = _a


def anos(tp: str) -> tuple[int, int]:
    """(ano de início, ano de fim): "1997/98" -> (1997, 1998); "2024/25" -> (2024, 2025); as outras no ano civil."""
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
    if not linhas or not linhas[0] and len(linhas) == 1:
        return []
    if tp in TRECHO:
        ini, n, fim = TRECHO[tp]
    else:
        # o título da liga é a primeira linha do índice (a terceira linha com texto da página, depois dos dois títulos)
        cheias = [l.strip() for l in linhas if l.strip()]
        ini, n, fim = "^" + re.escape(cheias[2]) + "$", 2, FIM_PADRAO
    achados = [i for i, l in enumerate(linhas) if re.search(ini, l.strip())]
    a = achados[n - 1] if len(achados) >= n else achados[-1]
    b = next(i for i in range(a + 1, len(linhas)) if re.search(fim, linhas[i].strip()))
    return linhas[a + 1:b]


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= 7 else fim


def _data(s: str, tp: str) -> tuple[str | None, bool]:
    """(data ISO, duvidosa) da primeira data entre colchetes de s ("[Mar 25?]" é duvidosa)."""
    md = mes_dia(s)
    if not md:
        return None, False
    mes, dia, ano_escrito = md
    duvida = bool(re.search(r"\[\s*\w+\.?\s+\d{1,2}\s*\?", s))
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat(), duvida


def autores(txt: str) -> list[list[tuple[str, int | None, str]]]:
    """"[Rahmatullah Khairkhwah 102]" -> [[(nome, minuto, tipo)]] (o ";" separa os lados; quem chama divide)."""
    s = txt.strip().lstrip("[").rsplit("]", 1)[0]
    saida = []
    for lado in s.split(";"):
        gols = []
        for item in (x.strip() for x in lado.split(",") if x.strip()):
            m = re.fullmatch(r"([A-Za-z][A-Za-z' .-]*?)(?:\s+(\d+)(?:\+(\d+))?)?\s*(?:\((pen|og)\))?\s*(pen|og)?", item)
            if not m:
                return []
            nome = m.group(1).strip()
            marca = m.group(4) or m.group(5)
            tipo = "contra" if marca == "og" else "penalti" if marca == "pen" else "normal"
            minuto = int(m.group(2)) + int(m.group(3) or 0) if m.group(2) else None
            gols.append((nome, minuto, tipo))
        saida.append(gols)
    return saida


def pagina(tp: str) -> dict:
    linhas = trecho(tp)
    tabelas, jogos, sem_placar, sobras = [], [], [], []
    secao, grupo, perna, titulo_tab, data, duvida, rodada = "", "", "", "", None, False, None
    ultima_tab = -9
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s or re.fullmatch(r"[-\s]+", s) or "|" in s:
            continue
        t = TABELA.match(linha)
        if t and re.match(r"^\s*(\d+|-)\.\S", linha):
            g = t.groups()
            if i - 1 - ultima_tab > 2 or not tabelas:
                tabelas.append([])
            ultima_tab = i - 1
            tabelas[-1].append(dict(jogos=int(g[2]), v=int(g[3]), e=int(g[4]), d=int(g[5]), gp=int(g[6]), gc=int(g[7]),
                                    pontos=int(g[8]), obs=g[9].strip(), pos=None if g[0] == "-" else int(g[0]),
                                    nome=re.sub(r"\s*\([^)]*\)$", "", g[1].strip()), titulo=titulo_tab, secao=secao,
                                    grupo=grupo))
            continue
        if re.match(r"^\s*-\.\s*\S", linha):   # o excluído ("-.MGM Khadim (Sar-e Pol)   excluded after round 9; ...")
            ultima_tab = i - 1
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"(?i)^\s*(round|table|final table)\b", linha):
            obs = (j.group(5) or j.group(6) or "").strip()
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            if k < len(linhas) and linhas[k][:1].isspace() and linhas[k].strip().startswith("[") \
                    and not _data(linhas[k], tp)[0]:
                aut, i = linhas[k].strip(), k + 1
            jogos.append({"data": data, "data_duvida": duvida, "rodada": rodada, "secao": secao, "grupo": grupo,
                          "perna": perna, "mandante": j.group(1).strip(), "visitante": j.group(4).strip(),
                          "gm": int(j.group(2)), "gv": int(j.group(3)), "obs": obs, "autores": aut, "linha": s})
            continue
        sp = SEM_PLACAR.match(linha)
        if sp:
            sem_placar.append({"data": data, "rodada": rodada, "secao": secao, "mandante": sp.group(1).strip(),
                               "visitante": sp.group(3).strip(), "tipo": sp.group(2),
                               "obs": (sp.group(4) or sp.group(5) or "").strip(), "linha": s})
            continue
        if re.fullmatch(rf"{NOME}\s+bye", s):
            continue
        d, dv = _data(s, tp)
        if s.startswith("[") and d:
            data, duvida = d, dv
            continue
        if s.startswith("[") and re.match(r"^\[\s*(\w{3})\s*\?\s*\]", s):   # "[Oct ?]": o mês sem o dia
            data, duvida = None, False
            continue
        if s.endswith(":") and re.search(r"(?i)table", s):
            titulo_tab = s.rstrip(":")
            continue
        if not linha[:1].isspace() and len(s) < 60 and not s.startswith(("NB", "[", "(")):
            nome = re.sub(r"\s*\[[^\]]*\]", "", s).strip()
            r = RODADA.match(s)
            if r:
                rodada = int(r.group(1))
            elif re.match(r"(?i)^(group stage|playoff stage)$", nome):
                secao, grupo = nome, ""
            elif re.match(r"(?i)^group (\w+)$", nome):
                grupo, secao, rodada, perna = nome, "Group Stage", None, ""
            elif re.match(r"(?i)^(first|second) legs?$", nome):
                perna = nome.split()[0].lower()
            elif re.match(r"(?i)^(semifinals?|third place match|final)$", nome):
                secao, grupo, rodada, perna = nome, "", None, ""
            else:
                sobras.append(s)
            data, duvida = (d, dv) if d else (None, False)
            continue
        sobras.append(s)
    return {"tabelas": tabelas, "jogos": jogos, "sem_placar": sem_placar, "sobras": sobras}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for k, tab in enumerate(p["tabelas"]):
        for x in tab:
            print("T", k, x["titulo"][:14], x["grupo"], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["d"], x["gp"],
                  x["gc"], x["pontos"], "|", x["obs"][:40])
    for x in p["jogos"]:
        print("J", x["secao"][:12], x["grupo"], x["perna"], x["rodada"], x["data"], "?" if x["data_duvida"] else "",
              x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["obs"][:40], "|", x["autores"][:60])
    for x in p["sem_placar"]:
        print("S", x["secao"][:22], x["data"], x["mandante"], x["tipo"], x["visitante"], "|", x["obs"][:40])
    for s in p["sobras"]:
        print("?", s[:100])
