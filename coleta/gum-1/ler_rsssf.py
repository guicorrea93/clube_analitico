"""Lê as páginas da RSSSF da liga de Guam (data/coleta/gum-1/rsssf/, pasta tablesg/ da RSSSF).

A 1ª divisão de Guam (Guam Soccer League, Budweiser Guam Men's Soccer League, G-League; a Håya Division desde 2025).
A temporada de cada página vem do rótulo da lista de campeões da RSSSF (guamchamp.html), não do título da página: a
página "Guam 2003/04" (guam03.html) é a liga de 2003 (a Spring de 2003 e a Fall de 2003/04, que acabou em janeiro de
2004); "Guam 2009/10" é a guam2010.html. Ver ARQUIVO. Não há página de 1990 a 1999 (só o campeão).

Cada página traz também a 2ª divisão (Division Two, First Division de 2003 e 2004, Lagu Division), a GFA Cup, a Fall
Classic e o torneio de pré-temporada de 2022/23, todos fora do escopo. O trecho de cada fase da 1ª divisão é dado por
FASES: (nome da fase, tipo, começo, fim), expressões sobre a linha sem os espaços das pontas; o começo é a primeira
linha que casa depois do começo da fase anterior (as linhas de índice com "|" não contam) e o fim a primeira depois
dele. Nas páginas com índice no alto (o nome das seções repetido), o começo do trecho da 1ª divisão é a última linha
que casa antes do fim (ULTIMA).

Formatos:
- tabela " 1.Guam Shipyard   8  6  1  1  50- 6  19  [*9]" (J V E D gols pontos) ou "  .Anderson Bombers  7  3  0  4  9"
  (J V E D pontos, sem gols; sem a posição, o "." da RSSSF) ou só o nome (" 6.Blue Dragons B", 2003) ou números
  incompletos (" 4.Orange Crushers  11   24?"); "-." para o clube fora da tabela ("hors concours", "withdrew");
- datas "[Nov 10]", "[Jan 24, 2005]", na linha da rodada ("Round 2 [Feb 17]", "Week 1 [Mar 16]") ou do mata-mata
  ("Final [May 27, Guam Football Association National Training Center, Dededo]"); "[Jun 7,8]", "[Sep 15-17]",
  "[Mid-Dec]", "[date?]" e "[later]" deixam o jogo sem data;
- jogos "Guam Shipyard   4-2  IT&E Pumas"; sem placar: "bt" (o 1º ganhou), "lt" (o 1º perdeu), "drw" (empate),
  "w/o" e "o/w" (W.O. para o 1º ou para o 2º), "-" (sem resultado), "n/p" (não jogado), "ppd" (adiado), "abd"
  (abandonado), "lt (or drw)"; vão para `sem_placar`. Jogo dado: "awd" (ou "w/o") com "[awarded 0-3, originally 5-2]"
  entra com o placar dado e o de campo em "campo"; o "awd" sem o placar dado vai para `sem_placar`;
- a nota entre colchetes pode continuar nas linhas de baixo, na mesma coluna, ao lado de outros jogos (2003: "[abandoned
  at 0-9 at half-time; / Frank Cable started with only / 7 players]"): o pedaço da direita volta para a nota;
- autores na linha de baixo, recuada, entre colchetes (2017/18 e 2024, só as finais).

Uso como biblioteca: trechos(tp) -> [(fase, linhas)]; pagina(tp, linhas) -> {"tabelas": [[linha, ...], ...],
"jogos": [...], "sem_placar": [...], "sobras": [...]}; para ver: python coleta/gum-1/ler_rsssf.py <temporada>
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from explicacoes import CONSERTA_TEXTO  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "gum-1" / "rsssf"
MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
NOME = r"[A-Za-z0-9'\"][\w'\".&()/?\- ]*?[\w.)'\"]"
SINAL = r"\d+-\d+|awd|bt|lt \(or drw\)|drw \(or lt\)|lt|drw|w/o|o/w|n/p|ppd|abd|-"
JOGO = re.compile(rf"^\s*({NOME})\s+({SINAL})\s+({NOME})(?:\s{{2,}}(.*?)|\s*(\[.*?))?\s*$")
NUM = r"(\d+)\s+(\d+)\s+(\d+)\s+(\d+)"
TABELA = re.compile(rf"^\s*(\d+|-|)\.\s*({NOME})\s+{NUM}\s+(\d+)\s*-\s*(\d+)\s+(\d+)\b\s*(.*)$")
TABELA_SEM_GOLS = re.compile(rf"^\s*(\d+|-|)\.\s*({NOME})\s+{NUM}\s+(\d+)\b\s*(.*)$")
TABELA_NOME = re.compile(rf"^\s*(\d+|-|)\.\s*({NOME})\s*(?:\s{{2,}}(.*))?$")
RODADA = re.compile(r"(?i)^(?:round|roud|week)\s+(\d+)\b")

# temporada (rótulo da lista de campeões) -> arquivo da RSSSF
ARQUIVO: dict[str, str] = {
    "2000": "guam00.html", "2001": "guam01.html", "2002": "guam02.html", "2003": "guam03.html", "2004": "guam04.html",
    "2005": "guam05.html", "2006": "guam06.html", "2007": "guam07.html", "2007/08": "guam08.html",
    "2008/09": "guam09.html", "2009/10": "guam2010.html", "2010/11": "guam2011.html", "2011/12": "guam2012.html",
    "2012/13": "guam2013.html", "2013/14": "guam2014.html", "2014/15": "guam2015.html", "2015/16": "guam2016.html",
    "2016/17": "guam2017.html", "2017/18": "guam2018.html", "2018/19": "guam2019.html", "2019/20": "guam2020.html",
    "2022/23": "guam2023.html", "2024": "guam2024.html", "2025": "guam2025.html", "2026": "guam2026.html",
}

# os nomes das fases (em português; "Spring" e "Fall" são os dois torneios do ano, de 1998 a 2006)
SP, FA = "Spring League", "Fall League"


def _f(fase: str, tipo: str, ini: str, fim: str, **extra) -> dict:
    return dict(fase=fase, tipo=tipo, ini=ini, fim=fim, **extra)


LIGA = "Liga"
# temporada -> as fases da 1ª divisão na página, na ordem; "torneio" junta as fases de cada torneio do ano (a Spring e
# a Fall, a final geral à parte); "outono" marca as fases em que janeiro a junho já são do ano seguinte
FASES: dict[str, list[dict]] = {
    "2000": [
        _f(f"{FA}: fase regular", "liga", r"^Fall League$", r"^Semifinals \[Jan 7\]", torneio=FA, outono=True),
        _f(f"{FA}: semifinais", "mata_mata", r"^Semifinals \[Jan 7\]", r"^Final \[Jan 14\]", torneio=FA, outono=True),
        _f(f"{FA}: final", "mata_mata", r"^Final \[Jan 14\]", r"^Navy Fall Champions", torneio=FA, outono=True),
        _f("Final geral", "mata_mata", r"^Overall Championship 2000", r"^Total Season Record", torneio="Final geral",
           outono=True),
    ],
    "2001": [
        _f(f"{SP}: fase regular", "liga", r"^Spring League$", r"^Playoff Finals", torneio=SP),
        _f(f"{SP}: finais (1º, 3º e 5º lugares)", "mata_mata", r"^Playoff Finals", r"^Fall League 2001$", torneio=SP),
        _f(f"{FA}: fase regular", "liga", r"^Fall League 2001$", r"^Semifinals \[Dec 2\]", torneio=FA),
        _f(f"{FA}: semifinais", "mata_mata", r"^Semifinals \[Dec 2\]", r"^Third Place Match$", torneio=FA),
        _f(f"{FA}: disputa do 3º lugar", "mata_mata", r"^Third Place Match$", r"^Final \[Dec 9\]", torneio=FA),
        _f(f"{FA}: final", "mata_mata", r"^Final \[Dec 9\]", r"^NB: Coors Light", torneio=FA),
    ],
    "2002": [
        _f(f"{SP}: fase regular", "liga", r"^Budweiser Spring League$", r"^Playoffs$", torneio=SP),
        _f(f"{SP}: semifinais do 5º ao 8º lugar", "mata_mata", r"^Semifinals Places 5-8", r"^Semifinals Places 1-4",
           torneio=SP),
        _f(f"{SP}: semifinais", "mata_mata", r"^Semifinals Places 1-4", r"^Seventh Place Match", torneio=SP),
        _f(f"{SP}: disputa do 7º lugar", "mata_mata", r"^Seventh Place Match", r"^Fifth Place Match", torneio=SP),
        _f(f"{SP}: disputa do 5º lugar", "mata_mata", r"^Fifth Place Match", r"^Third Place Match", torneio=SP),
        _f(f"{SP}: disputa do 3º lugar", "mata_mata", r"^Third Place Match", r"^Championship Final", torneio=SP),
        _f(f"{SP}: final", "mata_mata", r"^Championship Final", r"^NB: Coors Light", torneio=SP),
        _f(f"{FA}: fase regular", "liga", r"^Budweiser Fall League 2002", r"^Qualifying Match for Playoff", torneio=FA,
           outono=True),
        _f(f"{FA}: repescagem", "mata_mata", r"^Qualifying Match for Playoff", r"^Quarterfinals", torneio=FA, outono=True),
        _f(f"{FA}: quartas de final", "mata_mata", r"^Quarterfinals", r"^Semifinals \[Dec 1\]", torneio=FA, outono=True),
        _f(f"{FA}: semifinais", "mata_mata", r"^Semifinals \[Dec 1\]", r"^Third Place Playoff", torneio=FA, outono=True),
        _f(f"{FA}: disputa do 3º lugar", "mata_mata", r"^Third Place Playoff", r"^Final \[Jan 26\]", torneio=FA,
           outono=True),
        _f(f"{FA}: final", "mata_mata", r"^Final \[Jan 26\]", r"^2001$", torneio=FA, outono=True),
    ],
    "2003": [
        _f(f"{SP}: fase regular", "liga", r"^Budweiser Spring League 2003", r"^Championship Playoff", torneio=SP),
        _f(f"{SP}: quartas de final", "mata_mata", r"^Quarterfinal \[Jul 13\]", r"^Semifinals", torneio=SP),
        _f(f"{SP}: semifinais", "mata_mata", r"^Semifinals", r"^Third Place Playoff", torneio=SP),
        _f(f"{SP}: disputa do 3º lugar", "mata_mata", r"^Third Place Playoff", r"^Final \[Aug 24\]", torneio=SP),
        _f(f"{SP}: final", "mata_mata", r"^Final \[Aug 24\]", r"^NB: 6th championship", torneio=SP),
        _f(f"{FA}: fase regular", "liga", r"^Premier Division 2003/04", r"^First Division 2003", torneio=FA, outono=True),
    ],
    "2004": [
        _f(f"{SP}: fase regular", "liga", r"^Premier Division$", r"^Playoffs$", torneio=SP),
        _f(f"{SP}: quartas de final", "mata_mata", r"^Quarterfinals \[Jul 4\]", r"^Semifinals \[Jul 11\]", torneio=SP),
        _f(f"{SP}: semifinais", "mata_mata", r"^Semifinals \[Jul 11\]", r"^Third Place Match \[Jul 18\]", torneio=SP),
        _f(f"{SP}: disputa do 3º lugar", "mata_mata", r"^Third Place Match \[Jul 18\]", r"^Final \[Jul 18\]", torneio=SP),
        _f(f"{SP}: final", "mata_mata", r"^Final \[Jul 18\]", r"^NB: Crushers, Carpet Master", torneio=SP),
        _f(f"{FA}: fase regular", "liga", r"^Fall League$", r"^Third Place Match \[Jan 30, 2005\]", torneio=FA,
           outono=True),
        _f(f"{FA}: disputa do 3º lugar", "mata_mata", r"^Third Place Match \[Jan 30, 2005\]", r"^Final \[Jan 30, 2005\]",
           torneio=FA, outono=True),
        _f(f"{FA}: final", "mata_mata", r"^Final \[Jan 30, 2005\]", r"^Second Level", torneio=FA, outono=True),
    ],
    "2005": [
        _f(f"{SP}: fase regular", "liga", r"^Division I$", r"^Fifth Place Match", torneio=SP),
        _f(f"{SP}: disputa do 5º lugar", "mata_mata", r"^Fifth Place Match", r"^Third Place Match \[Jun 19\]", torneio=SP),
        _f(f"{SP}: disputa do 3º lugar", "mata_mata", r"^Third Place Match \[Jun 19\]", r"^Final \[Jun 19\]", torneio=SP),
        _f(f"{SP}: final", "mata_mata", r"^Final \[Jun 19\]", r"^Fall League$", torneio=SP),
        _f(f"{FA}: fase regular", "liga", r"^Fall League$", r"^Playoffs$", torneio=FA),
        _f(f"{FA}: rodada preliminar", "mata_mata", r"^Preliminary Round", r"^Semifinals$", torneio=FA),
        _f(f"{FA}: semifinais", "mata_mata", r"^Semifinals$", r"^Third Place Match \[Dec 7\]", torneio=FA),
        _f(f"{FA}: disputa do 3º lugar", "mata_mata", r"^Third Place Match \[Dec 7\]", r"^Final \[Dec 8\]", torneio=FA),
        _f(f"{FA}: final", "mata_mata", r"^Final \[Dec 8\]", r"^Topscorers", torneio=FA),
    ],
    "2006": [
        _f(f"{SP}: fase regular", "liga", r"^Division 1 \(First Level\)", r"^Semifinals \[Jun 7,8\]", torneio=SP),
        _f(f"{SP}: semifinais", "mata_mata", r"^Semifinals \[Jun 7,8\]", r"^Third Place Match \[Jun 11\]", torneio=SP),
        _f(f"{SP}: disputa do 3º lugar", "mata_mata", r"^Third Place Match \[Jun 11\]", r"^Final \[Jun 11\]", torneio=SP),
        _f(f"{SP}: final", "mata_mata", r"^Final \[Jun 11\]", r"^Topscorers", torneio=SP),
        _f(f"{FA}: fase regular", "liga", r"^Fall League 2006", r"^2005$", torneio=FA),
    ],
    "2007": [_f(LIGA, "liga", r"^Division One$", r"^Division Two$")],
    "2007/08": [_f(LIGA, "liga", r"^Budweiser Guam Men's Soccer League Division One$", r"^GFA Cup 2008$")],
    "2008/09": [_f(LIGA, "liga", r"^Budweiser Guam Men's Soccer League Division One$", r"^Cars Plus GFA Cup 2009$")],
    "2009/10": [_f(LIGA, "liga", r"^Budweiser Guam Men's Soccer League Division One$", r"^FA Cup$")],
    "2010/11": [_f(LIGA, "liga", r"^Budweiser Guam Men's Soccer League Division One$", r"^Fall Classic$")],
    "2011/12": [_f(LIGA, "liga", r"^Budweiser Guam Men's Soccer League Division One$", r"^GFA Cup 2012$")],
    "2012/13": [_f(LIGA, "liga", r"^Budweiser Soccer League Division One$", r"^GFA Cup 2013$")],
    "2013/14": [_f(LIGA, "liga", r"^Budweiser Soccer League Division One$", r"^GFA Cup 2014$")],
    "2014/15": [_f(LIGA, "liga", r"^Budweiser Soccer League Division One$", r"^GFA Cup 2015$")],
    "2015/16": [_f(LIGA, "liga", r"^Budweiser Soccer League Division One$", r"^GFA Cup 2016$")],
    "2016/17": [_f(LIGA, "liga", r"^Budweiser Soccer League Division One$", r"^GFA Cup 2017$")],
    "2017/18": [
        _f("Fase regular", "liga", r"^Regular Stage$", r"^Playoff Stage$"),
        _f("Quartas de final", "mata_mata", r"^Quarterfinals$", r"^Semifinals$"),
        _f("Semifinais", "mata_mata", r"^Semifinals$", r"^Final \["),
        _f("Final", "mata_mata", r"^Final \[", r"^GFA Cup 2018$"),
    ],
    "2018/19": [_f(LIGA, "liga", r"^Budweiser Soccer League$", r"^GFA Cup 2019$")],
    "2019/20": [_f(LIGA, "liga", r"^Budweiser Soccer League$", r"^Amateur Soccer League$")],
    "2022/23": [_f(LIGA, "liga", r"^Regular Season$", r"^Amateur Soccer League$")],
    "2024": [
        _f("Primeira fase de grupos", "grupos", r"^First Group Phase$", r"^Second Group Phase$"),
        _f("Segunda fase de grupos", "grupos", r"^Second Group Phase$", r"^Third Group Phase$"),
        _f("Terceira fase de grupos", "grupos", r"^Third Group Phase$", r"^Playoff Stage$"),
        _f("Classificação do 5º ao 8º lugar: 1ª rodada", "mata_mata", r"^Round 1 \[Aug 18\]", r"^Round 2$"),
        _f("Classificação do 5º ao 8º lugar: 2ª rodada", "mata_mata", r"^Round 2$", r"^Semifinals \[Sep 15\]"),
        _f("Classificação do 5º ao 8º lugar: semifinais", "mata_mata", r"^Semifinals \[Sep 15\]",
           r"^Seventh Place Match"),
        _f("Disputa do 7º lugar", "mata_mata", r"^Seventh Place Match", r"^Fifth Place Match"),
        _f("Disputa do 5º lugar", "mata_mata", r"^Fifth Place Match", r"^NB: the top-8"),
        _f("Semifinais", "mata_mata", r"^Semifinals \[Aug 25\]", r"^Third Place Match"),
        _f("Disputa do 3º lugar", "mata_mata", r"^Third Place Match", r"^Final \[Sep 8"),
        _f("Final", "mata_mata", r"^Final \[Sep 8", r"^2022/23$"),
    ],
    "2025": [
        _f("Fase de grupo", "liga", r"^Group Stage$", r"^Playoff Stage$"),
        _f("Semifinais", "mata_mata", r"^Semifinals \[Oct 5\]", r"^Third Place Match"),
        _f("Disputa do 3º lugar", "mata_mata", r"^Third Place Match", r"^Final \[Oct 12\]"),
        _f("Final", "mata_mata", r"^Final \[Oct 12\]", r"^NB: as champions"),
    ],
    "2026": [_f(LIGA, "liga", r"^Håya Division$", r"^Lagu Division$")],
}
# nas páginas com o índice das seções no alto (o nome da seção repetido), o começo da 1ª fase é a 2ª linha que casa
ULTIMA = {"2012/13", "2013/14", "2014/15", "2015/16", "2016/17", "2018/19", "2019/20"}


def anos(tp: str) -> tuple[int, int]:
    """(ano de início, ano de fim): "2007/08" -> (2007, 2008); "2002" -> (2002, 2003) quando a Fall acaba no ano
    seguinte (ANO_FIM)."""
    ini = int(tp[:4])
    if "/" in tp:
        return ini, ini + 1
    return ini, ANO_FIM.get(tp, ini)


# as edições de um ano só cuja Fall League acabou em janeiro do ano seguinte (os playoffs da Fall de 2000, a final da
# de 2002, adiada pelo tufão Pongsona, a Premier Division de 2003/04 e a Fall de 2004)
ANO_FIM = {"2000": 2001, "2002": 2003, "2003": 2004, "2004": 2005}
# as temporadas de dois anos jogadas num ano só (2022/23: de janeiro a novembro de 2023, com a parada do tufão Mawar)
ANO_UNICO = {"2022/23": 2023}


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


def trechos(tp: str) -> list[tuple[dict, list[str]]]:
    linhas = texto(tp).split("\n")
    ok = lambda k, rx: re.search(rx, linhas[k].strip()) and "|" not in linhas[k]
    saida, de = [], 0
    for n, f in enumerate(FASES[tp]):
        vezes = [k for k in range(de, len(linhas)) if ok(k, f["ini"])]
        i = vezes[1] if n == 0 and tp in ULTIMA else vezes[0]
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        saida.append((f, linhas[i:j]))
        de = i + 1
    return saida


def _mes_dia(s: str) -> tuple[int, int, int | None] | None | str:
    """A data entre colchetes: (mês, dia, ano escrito ou None); "?" quando há colchete de data sem data única ("[Jun 7,8]",
    "[Sep 15-17]", "[Mid-Dec]", "[date?]", "[later]", "[not played]"); None quando não há."""
    m = re.search(r"\[\s*([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2})(?!\d)([^\]]*)\]", s)
    if m and m.group(1).lower() in MESES:
        resto = m.group(3)
        if re.match(r"^\s*(?:[,-]\s*\d{1,2}\b(?!\d))", resto) and not re.match(r"^\s*,\s*\d{4}", resto):
            return "?"
        a = re.search(r"\b(19\d\d|20\d\d)\b", resto)
        return MESES[m.group(1).lower()], int(m.group(2)), int(a.group(1)) if a else None
    if re.search(r"(?i)\[\s*(mid-\w+|dates?\?|later|between [^\]]*|not played|postponed\?)\s*\]", s):
        return "?"
    return None


def _colchete(s: str) -> str:
    """O texto do colchete da data ("Semifinals [Jun 7,8]" -> "Jun 7,8")."""
    m = re.search(r"\[([^\]]*)\]", s)
    return m.group(1).strip() if m else ""


def _data(md, tp: str, outono: bool) -> str | None:
    if not md or md == "?":
        return None
    mes, dia, escrito = md
    ini, fim = anos(tp)
    if escrito:
        ano = escrito
    elif tp in ANO_UNICO:
        ano = ANO_UNICO[tp]
    elif "/" in tp:
        ano = ini if mes >= 7 else fim
    else:
        ano = ini + 1 if (outono and mes <= 6) else ini
    return datetime.date(ano, mes, dia).isoformat()


def _tabela(linha: str) -> dict | None:
    if not re.match(r"^\s*(\d+|-|)\.\S", linha):
        return None
    for rx, tipo in ((TABELA, "gols"), (TABELA_SEM_GOLS, "sem_gols"), (TABELA_NOME, "nome")):
        t = rx.match(linha)
        if not t:
            continue
        g = t.groups()
        pos = None if g[0] in ("-", "") else int(g[0])
        if tipo == "gols":
            num = dict(jogos=int(g[2]), v=int(g[3]), e=int(g[4]), d=int(g[5]), gp=int(g[6]), gc=int(g[7]), pontos=int(g[8]))
            obs = g[9]
        elif tipo == "sem_gols":
            num = dict(jogos=int(g[2]), v=int(g[3]), e=int(g[4]), d=int(g[5]), gp=None, gc=None, pontos=int(g[6]))
            obs = g[7]
        else:
            num = dict(jogos=None, v=None, e=None, d=None, gp=None, gc=None, pontos=None)
            obs = g[2] or ""
            # números incompletos (" 4.Orange Crushers   11    24?", 2003): o nome sem os números
            m = re.match(r"^(.*?[A-Za-z.)])\s+(\d[\d\s?]*)$", g[1])
            if m:
                obs = (m.group(2) + " " + obs).strip()
                return dict(num, pos=pos, nome=m.group(1).strip(), obs=obs, tipo="incompleta", fora=g[0] == "-")
        return dict(num, pos=pos, nome=g[1].strip(), obs=(obs or "").strip(), tipo=tipo, fora=g[0] == "-")
    return None


def pagina(tp: str, linhas: list[str], outono: bool = False) -> dict:
    tabelas, jogos, sem_placar, sobras = [], [], [], []
    titulo_tab, grupo, data, rodada, sem_data, rodada_com_data, nb = "", "", None, None, False, False, False
    data_txt = ""   # o colchete da data de cima ("Jun 7,8", "Nov 23?"): as regras comuns D-228 e D-246 (fontes.py)
    ultima_tab = -9
    aberta: dict | None = None   # o jogo cuja nota entre colchetes continua nas linhas de baixo
    col = 0
    i = 0
    while i < len(linhas):
        linha = linhas[i].rstrip()
        i += 1
        if aberta is not None:   # a nota continua na coluna dela: o pedaço da direita volta para a nota
            if len(linha) > col and (col == 0 or not linha[:col].strip() or linha[col - 1] == " "):
                resto = linha[col:].strip() if linha[:col].strip() else linha.strip()
                if resto:
                    aberta["obs"] = (aberta["obs"] + " " + resto).strip()
                    linha = linha[:col].rstrip() if linha[:col].strip() else ""
                if "]" in resto:
                    aberta = None
            elif not linha.strip():
                pass
            else:
                aberta = None
        s = linha.strip()
        if not s or re.fullmatch(r"[-\s]+", s):
            continue
        # a nota "NB:" e as linhas recuadas logo abaixo dela (2006: "Quality as 2-0 for U15 rather than..." não é jogo)
        if s.startswith("NB:") or (nb and linha[:1].isspace() and not re.match(r"^\s*(\d+|-|)\.\S", linha)):
            nb = True
            sobras.append(s)
            continue
        nb = False
        t = _tabela(linha)
        if t:
            # a mesma tabela continua depois da linha de separação ("-----", "- - -") quando a posição não volta a 1
            entre = [x for x in linhas[ultima_tab + 1:i - 1]] if ultima_tab >= 0 else ["x"]
            mesma = bool(tabelas) and all(re.fullmatch(r"[\s-]*", x) for x in entre) and len(entre) <= 2 and t["pos"] != 1
            if not mesma:
                tabelas.append([])
            ultima_tab = i - 1
            # "record at withdrawal" (2025) na linha de baixo do "-.U16 National Academy": fica na nota
            tabelas[-1].append(dict(t, titulo=titulo_tab, grupo=grupo, _linha=i))
            continue
        if re.match(r"^\s*record at withdrawal", linha) and tabelas:
            tabelas[-1][-1]["obs"] += " " + s
            ultima_tab = i - 1
            continue
        if re.match(rf"^\s*{NOME}\s+bye\s*$", linha) or re.match(r"(?i)^other teams\s+bye", s):
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"(?i)^\s*(round|week|table|final table)\b", linha):
            obs = (j.group(4) or j.group(5) or "").strip()
            sinal = j.group(2)
            aut, k = "", i
            if k < len(linhas) and linhas[k][:1].isspace() and linhas[k].strip().startswith("[") \
                    and _mes_dia(linhas[k]) is None:
                aut, i = linhas[k].strip(), k + 1
                while "]" not in aut and i < len(linhas):
                    aut += " " + linhas[i].strip()
                    i += 1
            x = {"data": data, "rodada": rodada, "grupo": grupo, "mandante": j.group(1).strip(),
                 "visitante": j.group(3).strip(), "obs": obs, "autores": aut, "awd": False, "campo": None,
                 "sem_data": sem_data, "linha": s, "sinal": sinal, "data_txt": data_txt}
            if obs.startswith("[") and "]" not in obs:
                aberta, col = x, linha.find("[", linha.find(j.group(3)) + len(j.group(3)))
            m = re.fullmatch(r"(\d+)-(\d+)", sinal)
            dado = re.search(r"(?i)awarded (\d+)-(\d+)", obs)
            if m:
                x.update(gm=int(m.group(1)), gv=int(m.group(2)))
                if dado:   # o placar de campo na lista e o dado na nota ("1-6 Navy [awarded 3-0, originally 1-6]")
                    x.update(gm=int(dado.group(1)), gv=int(dado.group(2)), awd=True, campo=(int(m.group(1)), int(m.group(2))))
                jogos.append(x)
            elif sinal in ("awd", "w/o") and dado and re.search(r"(?i)against both", obs):
                # 2017/18: "[awarded 0-3 against both, both forfeited]": derrota por 0-3 para os dois, sem placar
                x.update(gm=None, gv=None, awd=True, ambos=True)
                jogos.append(x)
            elif sinal in ("awd", "w/o") and dado:
                campo = re.search(r"(?i)(?:originally|abandoned at) (\d+)-(\d+)", obs)
                x.update(gm=int(dado.group(1)), gv=int(dado.group(2)), awd=True,
                         campo=(int(campo.group(1)), int(campo.group(2))) if campo else None)
                jogos.append(x)
            else:
                x["tipo"] = sinal
                sem_placar.append(x)
            continue
        md = _mes_dia(s)
        if s.startswith("[") and md:
            data, sem_data = _data(md, tp, outono), md == "?"
            data_txt = _colchete(s)
            # a rodada com a data na própria linha ("Week 6? [May 18]") acaba na data seguinte sem rodada (2003: "[May
            # 25]" é outra rodada, sem número); a rodada sem data ("Round 1", "[Sep 27]", "[Sep 29]") continua
            if rodada_com_data:
                rodada = None
            continue
        r = RODADA.match(s)
        if r:
            rodada = int(r.group(1))
            data, sem_data = _data(md, tp, outono) if md else None, md == "?"
            data_txt = _colchete(s) if md else ""
            rodada_com_data = bool(md)
            continue
        if re.match(r"(?i)^group\s+[a-z]$", s):
            grupo = "Grupo " + s.split()[-1].upper()
            continue
        if re.match(r"(?i)^(final table|final tables|table|top of table|presumable final ranking|presumed final table|"
                    r"final ranking|final standings|reported point standings?|regular season|overall table|"
                    r"halfway table|table at abandonment|final ranking)\b", s):
            titulo_tab = s.rstrip(": ")
            if re.match(r"(?i)^(final tables|overall table)", s):
                grupo = ""
            continue
        if not linha[:1].isspace() and (md or re.match(r"(?i)^(semifinals?|quarterfinals?|final|third place|fifth place|"
                                                       r"seventh place|preliminary|playoff|overall championship|"
                                                       r"qualifying|championship final)", s)):
            data, sem_data = (_data(md, tp, outono), md == "?") if md else (None, False)
            data_txt = _colchete(s) if md else ""
            rodada = None
            continue
        sobras.append(s)
    return {"tabelas": tabelas, "jogos": jogos, "sem_placar": sem_placar, "sobras": sobras}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for f, tr in trechos(sys.argv[1]):
        print("=====", f["fase"], len(tr), "linhas")
        p = pagina(sys.argv[1], tr, f.get("outono", False))
        for k, tab in enumerate(p["tabelas"]):
            for x in tab:
                print("T", k, x["titulo"][:24], x["grupo"], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["d"],
                      x["gp"], x["gc"], x["pontos"], "|", x["obs"][:50])
        for x in p["jogos"]:
            print("J", x["rodada"], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["obs"][:60],
                  "|", x["autores"][:60])
        for x in p["sem_placar"]:
            print("S", x["rodada"], x["data"], x["mandante"], x["tipo"], x["visitante"], "|", x["obs"][:60])
        for s in p["sobras"]:
            print("?", s[:110])
