"""Lê as páginas da RSSSF da liga do Brunei (data/coleta/bru-1/rsssf/, pasta tablesb/ da RSSSF).

A temporada de cada página sai do título dela (rsssf/paginas.json): "Brunei 2005/06" -> "2005/06"; "Brunei 2011/12" é
a seletiva (fora do escopo); a "brunei2022.html" não tem liga (2022 não houve).

Cada página traz todo o futebol do ano (copas, 2ª divisão, repescagem). O trecho da 1ª divisão sai de TRECHO: a
expressão do começo (a n-ésima linha que casa; nas páginas de 2009/10 em diante a primeira é a do índice do topo) e a do
fim (a primeira linha depois do começo que casa). A 2002 e a 2003 têm fases (1ª fase em 2 grupos e 2ª fase); o leitor
marca em cada jogo e em cada tabela a fase ("First Stage", "B-League 2003", "Second Stage") e o grupo ("Group A").

Formatos:
- tabela final (" 1.QAF FC        16  13  2  1  69-26  41  [0-6,1-2]  Champions"), com a nota dos jogos anulados entre
  colchetes; "-." para o clube que desistiu, com a campanha na linha de baixo (fica fora);
- datas "[Jul 14]" (sem o ano: o ano sai de JANELA), às vezes incertas ("[Jul 30?]", "[Jun 21,22?]", "[Jan 19 or
  20]"; a data fica, com a nota) ou desconhecidas ("[date unknown]", "[date?]", "[later]", "[tba ...]": sem data);
  rodadas "Round 3 [Jun 3]" ou "Round 1? [Sep 6?]";
- jogos "Wijaya          1-3     DPMM" (com tabulações em 2005/06), "DPMM  6-0  QAF  [annulled]" (anulado: o jogo de
  quem desistiu), "IKLS  awd  Kasuka  [awarded 0-3]"; resultados sem placar ("bt" venceu, "lt" perdeu, "drw", "-"
  não jogado ou sem resultado, "n/p" não jogado, "abd" abandonado, "ppd" adiado), que vão para `sem_placar`;
- autores na linha de baixo, recuada, às vezes em várias linhas ("  [Md Alif Hj Musa 10, Radiman Abd Rahman 13, 37;
  Md Abu Bakar Mahari 89]"): o ";" separa os lados; "(2)" é o número de gols sem o minuto; "1-0" no lugar do minuto
  é o placar do momento (minuto desconhecido).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [[linha, ...], ...], "jogos": [...], "sem_placar": [...],
"sobras": [...]}; para ver: python coleta/bru-1/ler_rsssf.py <temporada>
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "bru-1" / "rsssf"
NOME = r"[A-Za-z'\"][\w'\".&()/ -]*?[\w.)'\"]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(awd|abd|bt|lt|drw|n/p|ppd|-)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b\s*(.*)$")
# só o nome (a linha do clube que desistiu: "-.Kasuka FC (Tutong)   withdrew; all results annulled;")
TABELA_SO_NOME = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})(?=\s{{2,}}|\s*$)\s*(.*)$")
RODADA = re.compile(r"(?i)^round\s+(\d+)\b")
# as fases das temporadas de 2002 e 2003 (as outras são uma tabela só)
FASE = re.compile(r"^(First Stage|Second Stage|B-League 2003)$")

# temporada -> arquivo da RSSSF, pelo título da página
ARQUIVO: dict[str, str] = {}
for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
    _m = re.fullmatch(r"Brunei (\d{4}(?:/\d{2})?)", _t.strip())
    if _m:
        ARQUIVO[_m.group(1)] = _a
# o trecho da liga: (começo, n-ésima linha que casa, fim); expressões sobre a linha sem os espaços das pontas; o começo
# e o fim ficam de fora do trecho
TRECHO: dict[str, tuple[str, int, str]] = {
    "2002": (r"^Proton B-League \(first ever", 1, r"^Penghulu Mukim Kilanas Cup"),
    "2003": (r"^B-League 2003$", 1, r"^FA Cup 2003$"),
    "2004": (r"^Shell Helix B-League 2004 Premier One$", 1, r"^Promotion/Relegation Playoff"),
    "2005/06": (r"^Shell Helix B-League 2005 Premier One$", 1, r"^Topscorer:"),
    "2007/08": (r"^Premiere 1$", 1, r"^Topscorers \(joint\)"),
    "2009/10": (r"^DST Group Brunei Premier League - Premier 1$", 2, r"^Promotion/Relegation Playoff"),
    "2011": (r"^Premier 1$", 1, r"^DST Group Brunei League Cup 2011$"),
    "2012/13": (r"^Brunei Super League 2012/13$", 2, r"^2011/12$"),
    "2014": (r"^Brunei Super League 2014$", 2, r"^DST FA Cup 2014/15$"),
    "2015": (r"^Brunei Super League 2015$", 2, r"^DST FA Cup 2015$"),
    "2016": (r"^Brunei Super League 2016$", 2, r"^Topscorer:"),
    "2017/18": (r"^Brunei Super League 2017/18$", 2, r"^FA Cup 2017/18$"),
    "2018/19": (r"^Brunei Super League 2018/19$", 2, r"^FA Cup 2019$"),
    "2020": (r"^Brunei Super League 2020$", 2, r"^(2019|2018/19|list of champions)$"),
    "2021": (r"^Brunei Super League 2021$", 2, r"^(2020|list of champions)$"),
    "2023": (r"^Liga Super Brunei 2023$", 2, r"^(2022|2021|list of champions)$"),
    "2024/25": (r"^Liga Super Brunei 2024/25$", 2, r"^FA Cup 2025$"),
    "2025/26": (r"^Liga Super Brunei 2025/26$", 2, r"^(2024/25|list of champions)$"),
}
# o mês em que a temporada começa (as datas de antes dele são do ano de fim): 2005/06 de maio de 2005 a fevereiro de
# 2006; 2007/08 de novembro de 2007 a agosto de 2008; 2009/10 de maio de 2009 a fevereiro de 2010; 2012/13 de dezembro
# de 2012 a março de 2013; 2017/18 de abril de 2017 a fevereiro de 2018; 2018/19 de outubro de 2018 a abril de 2019;
# 2024/25 de agosto de 2024 a fevereiro de 2025; 2025/26 de setembro de 2025 a abril de 2026
JANELA = {"2005/06": 5, "2007/08": 11, "2009/10": 5, "2012/13": 12, "2017/18": 4, "2018/19": 10, "2024/25": 8,
          "2025/26": 9}


def anos(tp: str) -> tuple[int, int]:
    """(ano de início, ano de fim): "2005/06" -> (2005, 2006); "1985/86" -> (1985, 1986); "2014" -> (2014, 2014)."""
    ini = int(tp[:4])
    return (ini, ini + 1) if "/" in tp else (ini, ini)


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
        except UnicodeDecodeError:
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").expandtabs(8)
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def trecho(tp: str) -> list[str]:
    """As linhas da liga na página da temporada."""
    linhas = texto(tp).split("\n")
    ini, n, fim = TRECHO[tp]
    a = [i for i, l in enumerate(linhas) if re.search(ini, l.strip())][n - 1]
    b = next((i for i in range(a + 1, len(linhas)) if re.search(fim, linhas[i].strip())), len(linhas))
    return linhas[a + 1:b]


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    if ini == fim:
        return ini
    return ini if mes >= JANELA[tp] else fim


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def _incerta(s: str) -> bool:
    """A data entre colchetes é incerta ("[Jul 30?]", "[Jun 21,22?]", "[Jan 19 or 20]", "[Jul 6,7?; inferred...]")."""
    col = re.match(r"^\[([^\]]*)\]", s.strip())
    return bool(col) and bool(re.search(r"\?|,\s*\d|\bor\b|inferred", col.group(1)))


def autores(txt: str) -> list[list[tuple[str, int | None, int | None, str]]]:
    """"[Md Alif Hj Musa 10, Radiman Abd Rahman 13, 37; Md Abu Bakar Mahari 89]" -> [[(nome, minuto, acréscimo, tipo)],
    [...]]
    (o ";" separa os lados). "Jasni Nasri 17, 55" são dois gols do mesmo jogador; "(2)" são 2 gols sem o minuto; "1-0"
    no lugar do minuto é o placar do momento (minuto desconhecido), e "~55" é o minuto aproximado (fica sem o minuto);
    "pen"/"(pen)" pênalti; "og"/"(og)" gol contra. Item que não se entende devolve [] (o texto fica em gols_texto)."""
    s = txt.strip().lstrip("[").rsplit("]", 1)[0]
    saida = []
    for lado in s.split(";"):
        gols, ultimo = [], None
        for item in (x.strip() for x in lado.split(",") if x.strip()):
            m = re.fullmatch(r"([A-Za-z][A-Za-z' .-]*?)?\s*(?:\((pen|og)\)\s*)?(?:(\d+)(?:\+(\d*))?|(\d+-\d+|~\d+))?\s*"
                             r"(?:\((\d+)\))?\s*(pen|og)?", item)
            if not m or not (m.group(1) or ultimo):
                return []
            nome = (m.group(1) or "").strip()
            if not nome:
                nome = ultimo   # "Jasni Nasri 17, 55": o 55 é do mesmo jogador
            elif not (m.group(3) or m.group(5) or m.group(6)) and re.search(r"\s\d", item):
                return []
            ultimo = nome
            tipo = "contra" if "og" in (m.group(7), m.group(2)) else "penalti" if "pen" in (m.group(7), m.group(2)) else "normal"
            minuto = int(m.group(3)) if m.group(3) else None
            acrescimo = int(m.group(4)) if m.group(4) else None   # "45+2"; "45+" fica sem o acréscimo
            gols += [(nome, minuto, acrescimo, tipo)] * int(m.group(6) or 1)
        saida.append(gols)
    return saida


def _continua(obs: str, linhas: list[str], i: int) -> tuple[str, int]:
    """A nota entre colchetes que continua nas linhas de baixo: recuada ("   match not completed nor refixtured]") ou
    na coluna da direita da linha da data seguinte ("[Jul 8]          with insufficient number of players]"; a linha
    fica só com a data, para a leitura seguir). Devolve a nota inteira e o índice da próxima linha a ler."""
    while obs.count("[") > obs.count("]") and i < len(linhas):
        l = linhas[i]
        m = re.match(r"^(\[[^\]]*\])\s{10,}(\S.*)$", l)
        if m:
            obs += " " + m.group(2).strip()
            linhas[i] = m.group(1)
            break
        if l[:1].isspace() and l.strip() and not l.strip().startswith("["):
            obs += " " + l.strip()
            i += 1
            continue
        break
    return obs, i


def pagina(tp: str) -> dict:
    linhas = trecho(tp)
    tabelas, jogos, sem_placar, sobras = [], [], [], []
    fase, grupo, titulo_tab, data, nota_data, rodada = "", "", "", None, "", None
    ultima_tab = -9
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s or re.fullmatch(r"[-\s]+", s):
            continue
        if FASE.match(s):
            fase, grupo, rodada, data = s, "", None, None
            continue
        t = TABELA.match(linha) or TABELA_SO_NOME.match(linha)
        if t and re.match(r"^\s*(\d+|-)\.\S", linha):
            g = t.groups()
            if t.re is TABELA:
                num = dict(jogos=int(g[2]), v=int(g[3]), e=int(g[4]), d=int(g[5]), gp=int(g[6]), gc=int(g[7]), pontos=int(g[8]))
                obs = g[9]
            else:
                num = dict(jogos=None, v=None, e=None, d=None, gp=None, gc=None, pontos=None)
                obs = g[2]
            if i - 1 - ultima_tab > 2 or not tabelas:
                tabelas.append([])
            ultima_tab = i - 1
            tabelas[-1].append(dict(num, pos=None if g[0] == "-" else int(g[0]), nome=g[1].strip(), obs=obs.strip(),
                                    titulo=titulo_tab, fase=fase, grupo=grupo))
            continue
        j = JOGO.match(linha)
        if j and not RODADA.match(s):
            obs, i = _continua((j.group(5) or j.group(6) or "").strip(), linhas, i)
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            if k < len(linhas) and linhas[k][:1].isspace() and linhas[k].strip().startswith("[") \
                    and not _data(linhas[k], tp):
                aut, i = linhas[k].strip(), k + 1
                # o colchete que não fecha não engole a linha da data seguinte ("[May 6]", 2007/08)
                while "]" not in aut and i < len(linhas) and not re.match(r"^\[", linhas[i]):
                    aut += " " + linhas[i].strip()
                    i += 1
            jogos.append({"data": data, "nota_data": nota_data, "rodada": rodada, "fase": fase, "grupo": grupo,
                          "mandante": j.group(1).strip(), "visitante": j.group(4).strip(), "gm": int(j.group(2)),
                          "gv": int(j.group(3)), "obs": obs, "autores": aut, "awd": False, "campo": None, "linha": s})
            continue
        sp = SEM_PLACAR.match(linha)
        if sp:
            obs, i = _continua((sp.group(4) or sp.group(5) or "").strip(), linhas, i)
            x = {"data": data, "nota_data": nota_data, "rodada": rodada, "fase": fase, "grupo": grupo,
                 "mandante": sp.group(1).strip(), "visitante": sp.group(3).strip(), "tipo": sp.group(2), "obs": obs,
                 "linha": s}
            dado = re.search(r"(?i)awarded (\d+)-(\d+)", obs)
            if sp.group(2) == "awd" and dado:   # jogo dado: entra com o placar dado
                campo = re.search(r"(?i)originally (\d+)-(\d+)", obs)
                jogos.append(dict(x, gm=int(dado.group(1)), gv=int(dado.group(2)), autores="", awd=True,
                                  campo=(int(campo.group(1)), int(campo.group(2))) if campo else None))
            else:
                sem_placar.append(x)
            continue
        if s.endswith(":") and re.search(r"(?i)table", s):
            titulo_tab = re.sub(r"^NB:\s*", "", s.rstrip(":"))
            continue
        if s.startswith("[") and not linha[:1].isspace():   # a data da rodada ou do jogo
            d = _data(s, tp)
            data = d
            # a data depois de uma linha em branco, sem o título da rodada, abre um bloco de rodada desconhecida (2003:
            # depois da "Round 6", os jogos vêm só por data)
            if i >= 2 and not linhas[i - 2].strip():
                rodada = None
            nota_data = s.split("]")[0] + "]" if (d and _incerta(s)) or not d else ""
            if not d and not re.search(r"(?i)date|later|tba|\?", s):
                sobras.append(s)
            continue
        gm = re.match(r"^(Group [A-D])\b", s)
        r = RODADA.match(s)
        if gm or r or re.match(r"(?i)^moved matches\b", s):
            if gm:
                grupo = gm.group(1)
            if r:
                rodada = int(r.group(1))
            d = _data(s, tp)
            if d or not gm:   # o título do grupo sem data ("Round 1 [Jul 7]" e depois "Group A", 2002) fica com a da rodada
                data = d
                nota_data = re.search(r"\[[^\]]*\]", s).group(0) if (d and _incerta(s[s.find("["):])) else ""
            if re.search(r"(?i)\[(cancelled|not played)\]", s):
                nota_data = "rodada cancelada"
            continue
        sobras.append(s)
    return {"tabelas": tabelas, "jogos": jogos, "sem_placar": sem_placar, "sobras": sobras}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for k, tab in enumerate(p["tabelas"]):
        for x in tab:
            print("T", k, x["fase"][:12], x["grupo"], x["titulo"][:22], x["pos"], x["nome"], x["jogos"], x["v"], x["e"],
                  x["d"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:40])
    for x in p["jogos"]:
        print("J", x["fase"][:12], x["grupo"], x["rodada"], x["data"], x["nota_data"], x["mandante"], x["gm"], x["gv"],
              x["visitante"], "|", x["obs"][:40], "|", x["autores"][:70])
    for x in p["sem_placar"]:
        print("S", x["fase"][:12], x["grupo"], x["data"], x["mandante"], x["tipo"], x["visitante"], "|", x["obs"][:50])
    for s in p["sobras"]:
        print("?", s[:110])
