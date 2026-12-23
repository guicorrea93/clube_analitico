"""Lê as páginas da RSSSF da liga das Ilhas Marianas do Norte (data/coleta/nmi-1/rsssf/, pasta tablesn/ da RSSSF).

A liga tem um ou dois torneios por ano (Spring e Fall), e cada torneio é uma edição do pacote (decisão do Guilherme de
23/12/2026, como o Apertura e o Clausura do Belize). A página de cada ano traz todo o futebol masculino do ano: os dois
torneios, a divisão B (Division B, Division 2, MSL 2), as copas (Marcos Alonso Cup, President's Cup, Saipan Cup, Han Nam
Market Cup, Yearend Tournament, Plate Championship) e o Marianas Club Championship. O trecho de cada edição sai de
TRECHO: (arquivo, começo, n-ésima linha que casa, fim). O começo e o fim são expressões sobre a linha sem os espaços das
pontas; o fim é a primeira linha depois do começo que casa. O começo e o fim ficam de fora do trecho. As linhas de
índice do topo ("Spring League 2017 | Fall League 2017") não casam com as expressões, que pedem a linha inteira.

Dentro do trecho:
- tabelas: " 1.L&S/Kyung-Seung   6   5  0  1  18- 9  15  [Sadag Tasi]  Champions"; sem os gols ("9  7  1  1    -    22"
  ou "5  5  0  0         15"); só jogos e pontos ("10              -    19", 2013 Spring); só os pontos ("Sun Palace
  ...  8", 2016 Fall); só o nome ("2.Tan Holdings FC", "6.Paire"; a ordem do 2008 Fall); gols contra desconhecidos
  ("62-?", "79- ?"). O título é a última linha com "Table", "Standings" ou "Ranking" antes da tabela;
- datas "[Mar 11]", "[Jan 5, 2014]", "[Apr 17?]" (incerta), "[May 21 (possibly postponed)]" (incerta), "[date?]",
  "[dates?]", "[Oct ?]", "[tba]", "[dates unknown; results inferred]" (sem data); rodadas "Round 3 [Mar 25]", "Week 1
  [Sep 29]", "Round 9 [cancelled]"; as fases do playoff ("Quarterfinals [Dec 3, Hopwood Middle School Field]",
  "Semifinals [Dec 14]", "Third Place Match", "Final [Dec 21, Oleai Sports Complex Field]") com a data e o estádio; o
  estádio de todos os jogos ("NB: all matches at Oleai Sports Complex Field");
- jogos "Fiesta Inter Saipan     3-1 Korean One"; resultado sem placar: "bt" (o da esquerda venceu), "lt" (perdeu),
  "drw" (empate), "-" e "n/p" (não jogado ou sem resultado), "bye" (folga); W.O. "w/o" (o da esquerda venceu) e "o/w" (o
  da direita), "awd" (decidido fora de campo) com a nota "[awarded 3-0]", "[awarded to Kanoa, Hana forfeited]" ou
  "[MP United forfeited; awarded to Tan Holdings]"; a nota entre colchetes depois do jogo, às vezes continuada na
  coluna da direita da linha de baixo ("[apparently later awarded" + "as a win to Paire]"), que é juntada aqui;
- autores na linha de baixo, recuada e entre colchetes, às vezes em duas linhas ("  [Steve McKagan 3, 32, Daniel Agulto
  24, Trey Dunn 55," + "   Juanito Tiamzon 62; Brian Lee 8]"): o ";" separa os lados; ver autores().

Uso como biblioteca: pagina(temporada) -> {"tabelas": [[linha, ...], ...], "jogos": [...], "sobras": [...]};
para ver: python coleta/nmi-1/ler_rsssf.py <temporada>   (ex.: "2012 Fall")
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from datas_rsssf import mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "nmi-1" / "rsssf"
NOME = r"[A-Za-z'\"][\w'\".&()/ -]*?[\w.)'\"]"
RES = r"\d+\s*-\s*\d+|bt|lt|drw|awd|w/o|o/w|n/p|-"
JOGO = re.compile(rf"^({NOME})\s+({RES})\s+({NOME})(?:(\s{{2,}})(\[.*)|(\s*)(\[.*))?\s*$")
FOLGA = re.compile(rf"^({NOME})\s+bye(?:\s+({NOME}))?\s*$")
TABELA = re.compile(r"^\s*(\d+)\.(\S.*?)(?=\s{2,}|\s*$)(.*)$")
RODADA = re.compile(r"(?i)^(?:round|week)\s+(\d+)\??(?=\s|$)")
# as fases do playoff (o resto do trecho é a fase "Liga"); "Final Table", "Final Standings", "Final Ranking", "Final
# Four", "Final Round" (a última rodada de 2010) e "Final Tables" não são a final
FASES = [
    (re.compile(r"^Quarterfinals\b"), "Quartas de final"),
    (re.compile(r"^Playoff Round$"), "Quartas de final"),   # 2019 Spring: os 3 vencedores e o 1º na "Final Four"
    (re.compile(r"^Preliminary Round\b"), "Rodada preliminar"),   # 2025 Spring: o 4º x o 5º, pela vaga na semifinal
    (re.compile(r"^Semifinals\b"), "Semifinal"),
    (re.compile(r"^Third Place (?:Match|Playoff)\b"), "Disputa do 3º lugar"),
    (re.compile(r"^Fifth Place Match\b"), "Disputa do 5º lugar"),
    (re.compile(r"^Final(?! (?:Table|Standings|Ranking|Four|Round|Matches))\b"), "Final"),
    (re.compile(r"^Final Matches$"), "Jogos finais"),   # 2022 Fall: 3 jogos depois da fase regular
]
# os títulos que abrem o playoff ("Round 1 [Dec 1]" depois deles é a 1ª rodada do mata-mata: 2021 Fall)
PLAYOFF = re.compile(r"^(Playoff Stage|M-League Cup|Final Four)$")

# temporada -> (arquivo, começo, n, fim)
TRECHO: dict[str, tuple[str, str, int, str]] = {
    "2006/07": ("nmarianas07.html", r"^Northern Marianas 2006/07$", 2, r"^Marcos Alonso Cup"),
    "2007": ("nmarianas07b.html", r"^Northern Marianas 2007$", 2, r"^2007 Korean Amateur"),
    "2008 Spring": ("nmarianas08.html", r"^Winter \(Spring\) League$", 1, r"^President's Cup 2008$"),
    "2008 Fall": ("nmarianas08.html", r"^Fall League$", 1, r"^2007$"),
    "2009": ("nmarianas09.html", r"^Men's League 2009$", 1, r"^Han Nam Market Cup 2009$"),
    "2010": ("nmarianas2010.html", r"^NMIFA Men's Invitational Football League$", 2, r"^2009$"),
    "2011": ("nmarianas2011.html", r"^Division A$", 2, r"^Division B$"),
    "2012 Spring": ("nmarianas2012.html", r"^A Division$", 1, r"^B Division$"),
    "2012 Fall": ("nmarianas2012.html", r"^A Division$", 2, r"^B Division$"),
    "2013 Spring": ("nmarianas2013.html", r"^M-League Division 1$", 1, r"^M-League Division 2$"),
    "2013/14": ("nmarianas2013.html", r"^M-League Division 1$", 2, r"^M-League Division 2$"),
    "2014 Fall": ("nmi2014.html", r"^Division 1$", 1, r"^Division 2$"),
    "2015 Spring": ("nmi2015.html", r"^Division 1$", 1, r"^Division 2$"),
    "2016 Spring": ("nmi2016.html", r"^Division 1$", 1, r"^Division 2$"),
    "2016 Fall": ("nmi2016.html", r"^Division A$", 1, r"^Division B$"),
    "2017 Spring": ("nmi2017.html", r"^Division A$", 1, r"^Division B$"),
    "2017 Fall": ("nmi2017.html", r"^Division A$", 2, r"^Division B$"),
    "2018 Spring": ("nmi2018.html", r"^Division A$", 1, r"^Division B$"),
    "2018 Fall": ("nmi2018.html", r"^Division A$", 2, r"^Division B$"),
    "2019 Spring": ("nmi2019.html", r"^Division A$", 1, r"^Division B$"),
    "2019 Fall": ("nmi2019.html", r"^Division A$", 2, r"^Division B$"),
    "2020 Spring": ("nmi2020.html", r"^Division A$", 1, r"^Division B$"),
    "2021 Spring": ("nmi2021.html", r"^Division A$", 1, r"^Fall League 2021$"),
    "2021 Fall": ("nmi2021.html", r"^Division A$", 2, r"^2020$"),
    "2022 Spring": ("nmi2022.html", r"^Division A$", 1, r"^Division B$"),
    "2022 Fall": ("nmi2022.html", r"^Division A$", 2, r"^Division B$"),
    "2023 Spring": ("nmi2023.html", r"^Marianas Soccer League 1$", 1, r"^Marianas Soccer League 2$"),
    "2023 Fall": ("nmi2023.html", r"^Marianas Soccer League 1$", 2, r"^Marianas Club Championship 2023$"),
    "2024 Spring": ("nmi2024.html", r"^Marianas Soccer League 1$", 1, r"^Marianas Soccer League 2$"),
    "2024 Fall": ("nmi2024.html", r"^Marianas Soccer League 1$", 2, r"^Marianas Soccer League 2$"),
    "2025 Spring": ("nmi2025.html", r"^Marianas Soccer League 1$", 1, r"^Fall League 2025$"),
    "2025 Fall": ("nmi2025.html", r"^Marianas Soccer League 1$", 2, r"^Marianas Soccer League 2$"),
    "2026": ("nmi2026.html", r"^Marianas Soccer League 1$", 2, r"^2025$"),
}


def anos(tp: str) -> tuple[int, int]:
    """(ano de início, ano de fim): "2006/07" -> (2006, 2007); "2012 Spring" -> (2012, 2012); "2026" -> (2026, 2026)."""
    ini = int(tp[:4])
    return (ini, ini + 1) if "/" in tp else (ini, ini)


def texto_arquivo(arquivo: str) -> str:
    b = (PASTA / arquivo).read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        t = b.decode("utf-16")
    else:
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").expandtabs(8)
    return t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")


def trecho(tp: str) -> list[str]:
    """As linhas da edição na página do ano (com as correções de explicacoes.CONSERTA_TEXTO)."""
    arquivo, ini, n, fim = TRECHO[tp]
    linhas = texto_arquivo(arquivo).split("\n")
    a = [i for i, l in enumerate(linhas) if re.search(ini, l.strip())][n - 1]
    b = next((i for i in range(a + 1, len(linhas)) if re.search(fim, linhas[i].strip())), len(linhas))
    t = "\n".join(linhas[a + 1:b])
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t.split("\n")


def ano_da_data(mes: int, tp: str) -> int:
    """O ano das datas sem ano: o da edição; nas que cruzam o ano (2006/07: dezembro a janeiro; 2013/14: setembro a
    junho), de julho a dezembro no ano de início."""
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= 7 else fim


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def _colchete(s: str) -> str:
    m = re.search(r"\[[^\]]*\]?", s)
    return m.group(0) if m else ""


def _incerta(col: str) -> bool:
    """A data entre colchetes é incerta ("[Apr 17?]", "[Mar 7?]", "[May 21 (possibly postponed)]")."""
    return bool(re.search(r"\?|possibly|or\b|inferred", col))


def _estadio(col: str) -> tuple[str, str]:
    """(estádio, cidade) do título da fase: "[Dec 21, Oleai Sports Complex Field]" -> ("Oleai Sports Complex Field",
    "Saipan"); "[Jun 11, NMI Soccer Training Center, Koblerville]" -> ("NMI Soccer Training Center", "Koblerville")."""
    m = re.match(r"^\[[^,\]]*\d\s*,\s*([^\]]+)\]", col)
    if not m or re.match(r"\s*\d{4}", m.group(1)):
        return "", ""
    partes = [p.strip() for p in m.group(1).split(",")]
    return partes[0], partes[1] if len(partes) > 1 else "Saipan"


def tabela(linha: str) -> dict | None:
    """A linha de tabela -> {pos, nome, jogos, v, e, d, gp, gc, pontos, obs} (os números que faltam ficam None)."""
    m = TABELA.match(linha)
    if not m:
        return None
    nome, resto = m.group(2).strip(), m.group(3)
    k = re.search(r"\[|[A-Za-z]", resto)
    nums, obs = (resto[:k.start()], resto[k.start():]) if k else (resto, "")
    toks = re.findall(r"\d+-\s*(?:\d+|\?)|(?<![\d-])-(?![\d-])|\d+", nums)
    x = dict(pos=int(m.group(1)), nome=nome, jogos=None, v=None, e=None, d=None, gp=None, gc=None, pontos=None,
             obs=obs.strip())
    gi = next((i for i, t in enumerate(toks) if "-" in t), None)
    ints = [int(t) for t in toks if "-" not in t]
    if gi is not None:
        antes, depois = [int(t) for t in toks[:gi]], [int(t) for t in toks[gi + 1:]]
        g = re.match(r"(\d+)-\s*(\d+|\?)", toks[gi])
        if g:
            x["gp"], x["gc"] = int(g.group(1)), None if g.group(2) == "?" else int(g.group(2))
        if len(antes) == 4:
            x["jogos"], x["v"], x["e"], x["d"] = antes
        elif len(antes) == 1:
            x["jogos"] = antes[0]
        x["pontos"] = depois[0] if depois else None
    elif len(ints) == 5:
        x["jogos"], x["v"], x["e"], x["d"], x["pontos"] = ints
    elif len(ints) == 1:
        x["pontos"] = ints[0]
    elif ints:
        return None
    return x


def autores(txt: str) -> list[list[tuple[str, int | None, int | None, str]]] | None:
    """"[Tyler Wilsey 59; Peter Loken 78, 82]" -> [[(nome, minuto, acréscimo, tipo)], [...]] (o ";" separa os lados).

    "Byung In Lee 75, 81" são dois gols do mesmo jogador; "(2)" são 2 gols sem o minuto; "0-1" no lugar do minuto é o
    placar do momento (minuto desconhecido); "~65" é o minuto aproximado (fica sem o minuto); "81pen" pênalti; "og" gol
    contra; "90+3" o acréscimo; o nome sem minuto ("Li Guang Lin") é um gol sem o minuto. O "half-time 0-1" sai.
    Item que não se entende devolve None (o texto fica em gols_texto)."""
    s = txt.strip().lstrip("[").rsplit("]", 1)[0]
    s = re.sub(r";?\s*half-time:?\s*\d+-\d+\s*", "", s)
    saida = []
    for lado in s.split(";"):
        gols, ultimo = [], None
        for item in (x.strip() for x in lado.split(",") if x.strip()):
            m = re.fullmatch(r"([A-Za-z][A-Za-z' .-]*?)?\s*(?:(\d+)(?:\+(\d+))?|(\d+-\d+)|~(\d+))?\s*(pen|og)?\s*"
                             r"(?:\((\d+)\))?", item)
            if not m or not (m.group(1) or ultimo):
                return None
            nome = (m.group(1) or "").strip() or ultimo
            ultimo = nome
            tipo = {"pen": "penalti", "og": "contra"}.get(m.group(6), "normal")
            minuto = int(m.group(2)) if m.group(2) else None
            acrescimo = int(m.group(3)) if m.group(3) else None
            gols += [(nome, minuto, acrescimo, tipo)] * int(m.group(7) or 1)
        saida.append(gols)
    return saida


def _junta_nota(linhas: list[str], i: int, col: int, nota: str) -> str:
    """A nota que não fecha continua na coluna `col` das linhas de baixo (recuada, sozinha na linha, ou à direita de
    outro jogo): junta e tira da linha de baixo."""
    while nota.count("[") > nota.count("]") and i < len(linhas):
        l = linhas[i]
        if len(l) > col and l[:col].strip() and l[col - 1] == " " and l[col:].strip():
            nota += " " + l[col:].strip()
            linhas[i] = l[:col].rstrip()
        elif l[:1].isspace() and l.strip() and not l.strip().startswith("["):
            nota += " " + l.strip()
            linhas[i] = ""
        else:
            break
        i += 1
    return nota


def pagina(tp: str) -> dict:
    linhas = trecho(tp)
    tabelas, jogos, sobras = [], [], []
    fase, titulo_tab, data, nota_data, rodada = "Liga", "", None, "", None
    estadio_todos, estadio, cidade, playoff, artilheiros = ("", ""), "", "", False, False
    ultima_tab = -9
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s or re.fullmatch(r"[-\s]+", s):
            continue
        m = re.search(r"(?i)all matches at (.+?)\s*$", s)
        if m:
            estadio_todos = (m.group(1), "Saipan")
            estadio, cidade = estadio_todos
            continue
        if PLAYOFF.match(s):
            playoff = True
            continue
        if re.match(r"^(Regular (Season|Stage)|Group Stage)$", s):
            fase, playoff = "Liga", False
            continue
        nova = next((nome for rx, nome in FASES if rx.match(s)), None)
        if nova or (playoff and RODADA.match(s)):
            fase = nova or "Quartas de final"
            col = _colchete(s)
            data = _data(col, tp) if col else None
            nota_data = col if col and (not data or _incerta(col)) else ""
            e = _estadio(col)
            estadio, cidade = e if e[0] else estadio_todos
            rodada = None
            continue
        if re.match(r"^\s*\d+\.\S", linha):
            t = tabela(linha)
            if t:
                if i - 1 - ultima_tab > 2 or not tabelas or (tabelas[-1] and t["pos"] <= tabelas[-1][-1]["pos"]):
                    tabelas.append([])
                ultima_tab = i - 1
                tabelas[-1].append(dict(t, titulo=titulo_tab))
                rodada = None   # os jogos depois da tabela vêm só por data (2013/14)
                continue
        if re.search(r"(?i)(table|standings|ranking)\b.*:?$", s) and not JOGO.match(s) and not s.startswith("["):
            titulo_tab = s.rstrip(":")
            continue
        if re.match(r"^(Inter-Division Matches|Moved Matches)\b", s):   # 2013/14: jogos com a divisão 2
            col = _colchete(s)
            data, nota_data, rodada = (_data(col, tp) if col else data), "", None
            continue
        j = JOGO.match(s)
        if j and not RODADA.match(s):
            esp = j.group(4) if j.group(4) is not None else j.group(6)
            nota = (j.group(5) or j.group(7) or "").strip()
            col = len(linha) - len(linha.lstrip()) + s.find(nota) if nota else 0
            if nota:
                nota = _junta_nota(linhas, i, col, nota)
            aut = ""
            k = i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            if k < len(linhas) and linhas[k][:1].isspace() and linhas[k].strip().startswith("[") \
                    and not re.match(r"^\s*\d+\.", linhas[k]):
                aut, i = linhas[k].strip(), k + 1
                while aut.count("[") > aut.count("]") and i < len(linhas) and linhas[i][:1].isspace():
                    aut += " " + linhas[i].strip()
                    i += 1
            res = re.sub(r"\s", "", j.group(2))
            x = {"data": data, "nota_data": nota_data, "rodada": rodada, "fase": fase, "mandante": j.group(1).strip(),
                 "visitante": j.group(3).strip(), "res": res, "gm": None, "gv": None, "nota": nota, "autores": aut,
                 "estadio": estadio, "cidade": cidade, "linha": s}
            p = re.fullmatch(r"(\d+)-(\d+)", res)
            if p:
                x["gm"], x["gv"] = int(p.group(1)), int(p.group(2))
            jogos.append(x)
            continue
        if FOLGA.match(s) or re.search(r"did not win|\[\?\]", s):
            if not FOLGA.match(s):
                sobras.append(s)
            continue
        if re.match(r"^\[\*", s):
            continue   # as notas da tabela ("[*1] Korean FA were renamed FC Arirang after round 1")
        if re.match(r"(?i)^topscorers?\b", s):
            artilheiros = True
            continue
        if artilheiros and re.match(r"^\d+\s+\D", s):
            continue   # a lista de artilheiros (explicacoes.ARTILHEIRO)
        artilheiros = False
        if re.match(r"^Final Round\b", s):   # 2010: a última rodada da liga
            col = _colchete(s)
            data, nota_data, rodada = _data(col, tp), "", None
            continue
        r = RODADA.match(s)
        if r:
            rodada = int(r.group(1))
            col = _colchete(s)
            d = _data(col, tp) if col else None
            data = d
            nota_data = col if col and (not d or _incerta(col)) else ""
            if re.search(r"(?i)\[cancelled\]", s):
                nota_data = "rodada cancelada"
            continue
        if s.startswith("[") and not linha[:1].isspace():   # a data dos jogos de baixo
            col = _colchete(s)
            data = _data(col, tp)
            nota_data = col if not data or _incerta(col) else ""
            if not re.search(rf"^\[[^\]]*\]\s*$", s):
                sobras.append(s)
            continue
        if re.match(r"^(\[\*|NB:|\*)", s) or linha[:1].isspace():
            continue   # notas da tabela e do NB (o importar.py lê as que precisa)
        sobras.append(s)
    return {"tabelas": tabelas, "jogos": jogos, "sobras": sobras}


def notas(tp: str) -> list[str]:
    """As notas "NB: ..." do trecho, com as linhas de continuação (para a observação da edição)."""
    saida, atual = [], None
    for l in trecho(tp):
        s = l.strip()
        if s.startswith("NB:"):
            atual = s[3:].strip()
            saida.append(atual)
        elif atual is not None and l[:1].isspace() and s and not re.match(r"^\d+\.", s) and not s.startswith("["):
            saida[-1] += " " + s
        else:
            atual = None
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for k, tab in enumerate(p["tabelas"]):
        for x in tab:
            print("T", k, x["titulo"][:22], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"],
                  x["pontos"], "|", x["obs"][:40])
    for x in p["jogos"]:
        print("J", x["fase"][:12], x["rodada"], x["data"], x["nota_data"], x["mandante"], x["res"], x["visitante"], "|",
              x["nota"][:60], "|", x["autores"][:70], "|", x["estadio"][:20])
    for s in p["sobras"]:
        print("?", s[:110])
    for n in notas(sys.argv[1]):
        print("NB", n[:120])
