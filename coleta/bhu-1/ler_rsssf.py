"""Lê as páginas da RSSSF da liga do Butão (data/coleta/bhu-1/rsssf/, pasta tablesb/ da RSSSF).

A temporada de cada página sai do título dela (rsssf/paginas.json): "Bhutan 1986" -> "1986"; "Bhutan 2012" é a da
National League 2012/13 (de dezembro de 2012 a fevereiro de 2013) -> "2012/13"; as outras são do ano civil. A
"Premier League 2022/23" (de agosto de 2022 a 5 de janeiro de 2023) é a "2022" da lista de campeões. Não há página de
1997, 1998 e 1999 (só o campeão, na lista).

Cada página traz várias competições do ano. O trecho da 1ª divisão:
- de 2012/13 em diante, pelo índice do topo ("Premier League 2019", "Super League 2019", "Thimphu League"): do título
  da liga, repetido abaixo do índice ("Bank of Bhutan Premier League 2019"), até o título da competição seguinte do
  índice;
- antes, pelas expressões de TRECHO (a A-Division até o título da copa, da 2ª divisão ou da repescagem). Em 2001 o
  trecho é a Super League (os grupos e o mata-mata em Phuentsholing; a fase de Thimphu fica fora, decisão do Guilherme
  de 23/12/2026).

Formatos:
- tabela final (" 1.Paro FC   18  17  0  1  98-14  51  Champions  [Paro]"), tabela sem os gols (2003 e 2005:
  " 1.DrukPol   8  6  2  0    20  Champions"), tabela parcial (2007 e 2008: só os jogos e os pontos de alguns) e a só
  com a ordem (2011, " 1.Yeedzin FC      Champions"); "-." para o clube excluído (2009: o Royal Bhutan Army);
- tabela de confrontos de 1986 ("Crosstable", com a linha dos códigos "Edu Fin HSc ..." e "xxx" na diagonal; turno
  único, um resultado por par);
- datas "[Jul 14]" e rodadas "Round 3 [Jun 3]"; jogos "Thimphu City  1-4 Yeedzin", "Ugyen Academy  awd Bhutan
  Clearing   [awarded 3-0, match not played]"; resultados sem placar ("bt" venceu, "lt" perdeu, "drw" empatou, "-"
  sem resultado, "n/p" não jogado, "abd" abandonado), que vão para `sem_placar`;
- autores na linha de baixo, recuada ("  [Bullet 21, Wangay Dorji 28; Ugyen-Wangchuk 35]", 2001;
  "  [Passang Tshering (17), Kinley Dorji (2) Ngawang Dhendup]", 2007).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [[linha, ...], ...], "jogos": [...], "sem_placar": [...],
"cruzada": [...], "sobras": [...]}; para ver: python coleta/bhu-1/ler_rsssf.py <temporada>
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "bhu-1" / "rsssf"
NOME = r"[A-Za-z'\"][\w'\".&()/ -]*?[\w.)'\"]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(awd|abd|bt|lt|drw|n/p|-)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b\s*(.*)$")
# sem os gols (2003, 2005, 2008): " 1.DrukPol            8  6  2  0    20  Champions"
TABELA_SEM_GOLS = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\b\s*(.*)$")
# parcial (2007: " 1.Transport United FC   13               28  [lead on goal difference]"; só a ordem em 2011)
TABELA_PARCIAL = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})(?=\s{{2,}}|\s*$)(?:\s+(\d+))?(?:\s+(\d+)\s+(\d+)\s+(\d+))?(?:\s+(\d+))?\s*(.*)$")
RODADA = re.compile(r"(?i)^round\s+(\d+)\b")
MESES = "jan feb mar apr may jun jul aug sep oct nov dec".split()

# temporada -> arquivo da RSSSF, pelo título da página
ARQUIVO: dict[str, str] = {}
for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
    _ano = re.fullmatch(r"Bhutan (\d{4})", _t.strip()).group(1)
    ARQUIVO["2012/13" if _ano == "2012" else _ano] = _a
# o trecho da liga nas páginas de antes de 2012/13: (começo, fim), expressões sobre a linha sem os espaços das pontas;
# o começo é a primeira linha que casa (excluída), o fim a primeira depois dela (excluída)
TRECHO: dict[str, tuple[str, str]] = {
    "1986": (r"^Bhutan 1986$", r"^1996$"),
    "2001": (r"^Super League \[Start Aug 12\]", r"^Drukstars FC \(Thimphu\) Champions 2001"),
    "2002": (r"^A Division$", r"^Super League"),
    "2003": (r"^A-Division$", r"^Club Championship 2003"),
    "2004": (r"^A Division$", r"^Knock-Out Championship"),
    "2005": (r"^A Division$", r"^Knock-Out Championship"),
    "2006": (r"^A-Division$", r"^Second Level"),
    "2007": (r"^A-Division$", r"^Promotion/Relegation Playoff"),
    "2008": (r"^A-Division$", r"^Thimpu Football Knock-out"),
    "2009": (r"^A-Division$", r"^Promoted: Ngangpa"),
    "2010": (r"^NB: 10th edition", r"^2009$"),
    "2011": (r"^NB: 11th edition", r"^2010$"),
}


def anos(tp: str) -> tuple[int, int]:
    """(ano de início, ano de fim): "2012/13" -> (2012, 2013); "2022" -> (2022, 2023), a Premier League que acabou em
    5/01/2023; as outras no ano civil."""
    ini = int(tp[:4])
    if "/" in tp or tp == "2022":
        return ini, ini + 1
    return ini, ini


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
    if tp in TRECHO:
        ini, fim = TRECHO[tp]
        a = next(i for i, l in enumerate(linhas) if re.search(ini, l.strip()))
        b = next(i for i in range(a + 1, len(linhas)) if re.search(fim, linhas[i].strip()))
        return linhas[a + 1:b]
    # o índice: as linhas depois do segundo título da página ("Bhutan 2019") até a primeira linha em branco
    tit = [i for i, l in enumerate(linhas) if l.strip() == f"Bhutan {tp[:4]}"]
    i = tit[1] + 1
    while not linhas[i].strip():
        i += 1
    indice = []
    while linhas[i].strip():
        indice.append(linhas[i].strip())
        i += 1
    # o título da liga repetido abaixo do índice ("Bank of Bhutan Premier League 2019" contém "Premier League 2019")
    a = next(k for k in range(i, len(linhas)) if linhas[k].strip().endswith(indice[0]) and not linhas[k][:1].isspace())
    b = next((k for k in range(a + 1, len(linhas)) if len(indice) > 1 and linhas[k].strip().endswith(indice[1])
              and not linhas[k][:1].isspace()), len(linhas))
    return linhas[a + 1:b]


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= 7 else fim


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def _incerta(s: str, tp: str) -> str:
    """D-246 (30/12/2026): o colchete da data com "?" ("[Jul 24?]", "[May 17 (May 22?)]") com os dias em DD/MM
    ("24/07?", "17/05 (22/05?)"), para a nota "data incerta (a página: ...)"; "" sem o "?"."""
    m = re.search(r"\[([^\]]*)\]", s)
    if not m or "?" not in m.group(1) or not re.search(r"\d", m.group(1)):
        return ""

    def dm(x: re.Match) -> str:
        return f"{int(x.group(2)):02d}/{MESES.index(x.group(1).lower()[:3]) + 1:02d}"
    return re.sub(r"(?i)\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\b", dm, m.group(1)).strip()


def autores(txt: str) -> list[tuple[str, int | None, str]]:
    """"[Bullet 21, Wangay Dorji 28; Ugyen-Wangchuk 35]" -> [(nome, minuto, tipo)] na ordem (o ";" separa os lados,
    quem chama divide); "Passang Tshering (17)" vale 17 gols sem o minuto; "own goal" é gol contra sem nome."""
    s = txt.strip().lstrip("[").rsplit("]", 1)[0]
    s = re.sub(r"\)\s+(?=[A-Z])", "), ", s)   # "Kinley Dorji (2) Ngawang Dhendup" (2007): a vírgula que falta
    saida = []
    for lado in s.split(";"):
        gols = []
        for item in (x.strip() for x in lado.split(",") if x.strip()):
            m = re.fullmatch(r"([A-Za-z][A-Za-z' .-]*?)(?:\s+(\d+)(?:\+(\d+))?)?\s*(?:\((\d+)\))?\s*(pen|og)?", item)
            if not m:
                return []
            nome = m.group(1).strip()
            tipo = "contra" if nome.lower() == "own goal" or m.group(5) == "og" else "penalti" if m.group(5) else "normal"
            minuto = int(m.group(2)) + int(m.group(3) or 0) if m.group(2) else None
            gols += [("" if nome.lower() == "own goal" else nome, minuto, tipo)] * int(m.group(4) or 1)
        saida.append(gols)
    return saida


def _cruzada(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """A tabela de confrontos de 1986: a linha dos códigos é linhas[i]; colunas de largura fixa; "-" é o jogo listado
    na casa simétrica (turno único, um resultado por par, na linha de quem a RSSSF pôs primeiro)."""
    pos = [m.start() for m in re.finditer(r"\S+", linhas[i])]
    jogos, nomes, k = [], [], i + 1
    celulas = []
    while k < len(linhas) and linhas[k].strip():
        l = linhas[k].rstrip()
        nomes.append(l[:pos[0]].strip())
        celulas.append([l[a:b].strip() if a < len(l) else "" for a, b in zip(pos, pos[1:] + [pos[-1] + 4])])
        k += 1
    for a, cel in enumerate(celulas):
        for b, c in enumerate(cel):
            r = re.fullmatch(r"(\d+)-(\d+)", c)
            if r and a != b:
                jogos.append({"mandante": nomes[a], "visitante": nomes[b], "gm": int(r.group(1)), "gv": int(r.group(2))})
    return jogos, k


def pagina(tp: str) -> dict:
    linhas = trecho(tp)
    tabelas, jogos, sem_placar, cruzada, sobras = [], [], [], [], []
    secao, titulo_tab, data, rodada = "", "", None, None
    incerta = ""   # o dia do cabeçalho com "?" ("[Jul 24?]" -> "24/07?"; D-246, 30/12/2026)
    abd: dict = {}   # (mandante, visitante) do jogo abandonado ("abd") -> o dia dele (D-259, 30/12/2026)
    ultima_tab = -9
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s or re.fullmatch(r"[-\s]+", s):
            continue
        if re.match(r"(?i)^crosstable", s):
            k = i
            while not linhas[k].strip():
                k += 1
            cruzada, i = _cruzada(linhas, k)
            continue
        t = TABELA.match(linha) or TABELA_SEM_GOLS.match(linha) or TABELA_PARCIAL.match(linha)
        if t and re.match(r"^\s*(\d+|-)\.\S", linha):
            g = t.groups()
            if t.re is TABELA:
                num = dict(jogos=int(g[2]), v=int(g[3]), e=int(g[4]), d=int(g[5]), gp=int(g[6]), gc=int(g[7]), pontos=int(g[8]))
                obs = g[9]
            elif t.re is TABELA_SEM_GOLS:
                num = dict(jogos=int(g[2]), v=int(g[3]), e=int(g[4]), d=int(g[5]), gp=None, gc=None, pontos=int(g[6]))
                obs = g[7]
            else:
                # o número sozinho: os jogos quando vem logo depois do nome e há o dos pontos; senão, os pontos
                jg, v, e, d, pt = (int(x) if x else None for x in g[2:7])
                if jg is not None and pt is None and v is None and t.start(3) > 34:   # longe do nome: são os pontos
                    jg, pt = None, jg
                num = dict(jogos=jg, v=v, e=e, d=d, gp=None, gc=None, pontos=pt)
                obs = g[7]
            if i - 1 - ultima_tab > 2 or not tabelas:
                tabelas.append([])
            ultima_tab = i - 1
            tabelas[-1].append(dict(num, pos=None if g[0] == "-" else int(g[0]), nome=g[1].strip(), obs=obs.strip(),
                                    titulo=titulo_tab, secao=secao))
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"(?i)^\s*(round|table|final table)\b", linha):
            obs = (j.group(5) or j.group(6) or "").strip()
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            if k < len(linhas) and linhas[k][:1].isspace() and linhas[k].strip().startswith("[") \
                    and not _data(linhas[k], tp):
                aut, i = linhas[k].strip(), k + 1
                while "]" not in aut and i < len(linhas):
                    aut += " " + linhas[i].strip()
                    i += 1
            # o resto do jogo abandonado, jogado depois ("[second half]", "[remaining 57']"): o dia do início (D-259)
            resto = re.fullmatch(r"(?i)\[?(second half|remaining \d+')\]?", obs)
            jogos.append({"data": data, "rodada": rodada, "secao": secao, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "gm": int(j.group(2)), "gv": int(j.group(3)), "obs": obs,
                          "autores": aut, "awd": False, "campo": None, "linha": s, "incerta": incerta,
                          "inicio": abd.get((j.group(1).strip(), j.group(4).strip())) if resto else None})
            continue
        sp = SEM_PLACAR.match(linha)
        if sp:
            obs = (sp.group(4) or sp.group(5) or "").strip()
            x = {"data": data, "rodada": rodada, "secao": secao, "mandante": sp.group(1).strip(),
                 "visitante": sp.group(3).strip(), "tipo": sp.group(2), "obs": obs, "linha": s}
            dado = re.search(r"(?i)awarded (\d+)-(\d+)", obs)
            if sp.group(2) == "awd" and dado:   # jogo dado: entra com o placar dado
                campo = re.search(r"(?i)originally (\d+)-(\d+)", obs)
                jogos.append({"data": data, "rodada": rodada, "secao": secao, "mandante": x["mandante"],
                              "visitante": x["visitante"], "gm": int(dado.group(1)), "gv": int(dado.group(2)),
                              "obs": obs, "autores": "", "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None, "linha": s})
            else:
                sem_placar.append(x)
                if sp.group(2) == "abd":
                    abd[(x["mandante"], x["visitante"])] = data
            continue
        d = _data(s, tp)
        if s.startswith("[") and d:
            data = d
            incerta = _incerta(s, tp)
            continue
        if s.startswith("[") and re.match(r"^\[\s*(\w{3})\s*\?\s*\]", s):   # "[Aug ?]", "[Jun ?]": o mês sem o dia
            data, incerta = None, ""
            continue
        if s.endswith(":") and re.search(r"(?i)table", s):
            titulo_tab = s.rstrip(":")
            continue
        if not linha[:1].isspace() and len(s) < 60 and not s.startswith(("NB", "[", "(")):
            secao = re.sub(r"\s*\[[^\]]*\]", "", s).strip()
            if not d:   # a data no fim do colchete ("Final [Changlimithang Stadium, Thimphu, Aug 19]", 2001)
                fim_col = re.search(r"\[[^\]]*,\s*(\w{3})\w*\.?\s+(\d{1,2})\]", s)
                if fim_col and fim_col.group(1).lower() in MESES:
                    d = _data(f"[{fim_col.group(1)} {fim_col.group(2)}]", tp)
            r = RODADA.match(s)
            if r:
                rodada = int(r.group(1))
            elif re.match(r"(?i)^(group|semi|third|final)", s):
                rodada = None
            novo = d if d else (None if re.match(r"(?i)^(round|group|semi|third|final)", s) else data)
            if novo != data:
                incerta = _incerta(s, tp) if d else ""
            data = novo
            continue
        sobras.append(s)
    return {"tabelas": tabelas, "jogos": jogos, "sem_placar": sem_placar, "cruzada": cruzada, "sobras": sobras}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for k, tab in enumerate(p["tabelas"]):
        for x in tab:
            print("T", k, x["titulo"][:22], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"],
                  x["pontos"], "|", x["obs"][:30])
    for x in p["jogos"]:
        print("J", x["secao"][:22], x["rodada"], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|",
              x["obs"][:40], "|", x["autores"][:60])
    for x in p["sem_placar"]:
        print("S", x["secao"][:22], x["data"], x["mandante"], x["tipo"], x["visitante"], "|", x["obs"][:40])
    print("C", len(p["cruzada"]))
    for s in p["sobras"]:
        print("?", s[:100])
