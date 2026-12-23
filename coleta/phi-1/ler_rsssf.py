"""Lê as páginas da RSSSF da Philippines Football League (data/coleta/phi-1/rsssf/, pasta tablesp/ da RSSSF).

Cada página do escopo tem uma temporada da PFL (ARQUIVO: "phil2017.html" é a de 2017, "phil2022.html" a de 2022/23,
"phil2025.html" a de 2024/25 e "phil2026.html" a de 2025/26; o título das páginas é o da temporada da UFL ou da copa
que ela também traz, "Philippines 2016/17", e não serve para achar a temporada). A página começa por um índice das
competições ("Philippines Football League 2017", "United Football League Cup 2016") e traz, além da PFL, a UFL Cup
(2017), a Copa Paulino Alcantara (2018, 2019, 2022/23), a Aboitiz Football Cup (2018), a Philippine Premier League de
2019 (abandonada) e a Final Series de 2024/25 (outra competição): o trecho da PFL vai do segundo título "Philippines
Football League <temporada>" (o primeiro é o do índice) até o título da competição seguinte (FIM), sem as linhas de
índice com "|".

A liga vem assim:
- tabela final (" 1.FC Meralco Manila (Manila)     28  17  7  4  43-33  58       Qualified"), repetida no começo e no
  fim do trecho; "-." para o clube fora da classificação (2022/23: o Azkals Development Team e o United City);
- rodadas com os jogos ("Round 1", "[May 6]" ou "[Sep 28, Rizal Memorial Stadium, Manila City]", "Kaya   1-1
  Ceres-Negros"); jogo dado ("JPV   awd Kaya   [awarded 0-3, JPV forfeited]"; em 2020, "[awarded 0-0; not played
  ...]", um empate dado); jogo não jogado ("Global Cebu   n/p Mendiola   [Global dns; presumably awarded 0-3]",
  2019: entra como dado, com o placar que a RSSSF presume; sem o placar presumido, fica de fora); jogo abandonado
  ("JPV   abd Davao Aguilas   [abandoned at 1-0 due to heavy rain]", 2017: fica de fora, e o "[replay]" entra);
- o mata-mata de 2017 (semifinais em ida e volta, disputa do 3º lugar e final, com os autores da final na linha de
  baixo: "[Bienvenido Maranón 4, Iain Ramsay 20, 27, 61; Daryl Roberts 89]").
O ano da data sem ano: o da temporada nas de ano civil; nas de dois anos (2022/23, 2024/25, 2025/26), julho a dezembro
no ano de início e janeiro a junho no de fim (nenhuma temporada da PFL tem jogo em julho ou agosto do ano de fim).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "abandonados": [...]}; para ver:
python coleta/phi-1/ler_rsssf.py <temporada>   (ex.: 2017)
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-asia"))
from datas_rsssf import mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "phi-1" / "rsssf"
L = r"[^\W\d_]"   # letra (com acento: "Biñan")
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NP = re.compile(rf"^\s*({NOME})\s+n/p\s+({NOME})\s*(\[.*)?$")
ABD = re.compile(rf"^\s*({NOME})\s+abd\s+({NOME})\s*(\[.*)?$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"   # "Mendiola FC 1991"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|\?\?\?)(\s|$)")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown|\w+ \?)\s*\]", flags=re.I)

# temporada -> arquivo da RSSSF (o título da página não serve: "phil2017.html" é "Philippines 2016/17")
ARQUIVO: dict[str, str] = {"2017": "phil2017.html", "2018": "phil2018.html", "2019": "phil2019.html",
                           "2020": "phil2020.html", "2022/23": "phil2022.html", "2024": "phil2024.html",
                           "2024/25": "phil2025.html", "2025/26": "phil2026.html"}
# o título da competição seguinte, que fecha o trecho da PFL (e a navegação do fim da página: "2015/16", "2018")
FIM = re.compile(r"^(Copa Paulino Alcantara|UFL Cup|United Football League Cup|Aboitiz|list of champions|"
                 r"About this document|\d{4}(/\d{2})?\s*$)")
# 2024/25: a Final Series é outra competição (fica fora; "the champions ... are determined in the regular season")
FIM_EXTRA = {"2024/25": re.compile(r"^Final Series\s*$")}


def anos(tp: str) -> tuple[int, int]:
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)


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
        except UnicodeDecodeError:   # as páginas em latin-1 ("Biñan", "Maranón")
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    # o acento solto antes do placar ("Mendiola 1991    ´  0-6", 2024/25) vira espaço
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", " ").replace("\xa0", " ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def trecho(tp: str) -> list[str]:
    """As linhas da PFL na página: do segundo título "Philippines Football League <temporada>" até a competição seguinte."""
    linhas = texto(tp).split("\n")
    titulo = f"Philippines Football League {tp}"
    ach = [k for k, l in enumerate(linhas) if l.strip() == titulo]
    if len(ach) < 2:
        raise SystemExit(f"{tp}: o título {titulo!r} não aparece duas vezes na página")
    i = ach[1]
    fim_extra = FIM_EXTRA.get(tp)
    j = next((k for k in range(i + 1, len(linhas)) if "|" not in linhas[k] and not linhas[k][:1].isspace() and
              (FIM.match(linhas[k].strip()) or fim_extra and fim_extra.match(linhas[k].strip()))), len(linhas))
    return linhas[i:j]


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= 7 else fim


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Bienvenido Maranón 4, Iain Ramsay 20, 27, 61; Daryl Roberts 89]" -> ([(nome, minuto, acréscimo, tipo)...] do
    mandante, [...] do visitante); None quando não dá para separar os lados (separados por ";"). "90+2" é o minuto 90
    com 2 de acréscimo."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)   # o gol contra antes do minuto
    s = re.sub(r"\(og\)", "og", s)
    s = re.sub(r"([^\W\d_.'])\s*,\s*(\d)", r"\1 \2", s)
    if not s.strip() or "?" in s:
        return None
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols = []
        resto = lado
        for parte in re.finditer(r"([^\W\d_'][^\d;,()]*?)\s+((?:\d+(?:\+\d*)?\s*(?:pen|p|og|o\.g\.)?\s*,?\s*)+)", lado):
            nome = parte.group(1).strip(" .'-;")
            resto = resto.replace(parte.group(0), "", 1)
            if not nome or nome.lower() in ("og", "pen"):
                continue
            for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d*))?\s*(pen|p|og|o\.g\.)?", parte.group(2)):
                tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                gols.append((nome, int(mi), int(ac) if ac else None, tipo))
        if re.search(r"[^\W\d_]{3}", resto):   # nome sem minuto: não dá para ligar
            return None
        saida.append(gols)
    return saida[0], saida[1]


def pagina(tp: str, linhas: list[str] | None = None) -> dict:
    """Tabelas e jogos do trecho da PFL (ou das linhas dadas: uma fase, parte2.py)."""
    linhas = trecho(tp) if linhas is None else linhas
    tabelas, jogos, abandonados = [], [], []
    secao, data, bloco, local, nota_data = "", None, "", None, ""
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        t = TABELA.match(linha)
        if t:
            tabelas.append({"secao": secao, "bloco": bloco, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": t.group(2).strip(),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                            "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": int(t.group(9)),
                            "obs": t.group(10).strip(), "_linha": i})
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                jogos.append({"secao": secao, "bloco": bloco, "data": _data(txt, tp) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": None, "presumido": False, "local": local, "nota_data": nota_data})
            continue
        n = NP.match(linha)
        if n:
            txt = n.group(3) or ""
            dado = re.search(r"presumably awarded (\d+)\s*-\s*(\d+)", txt)
            if dado:   # 2019: o Global Cebu não jogou; a RSSSF presume o 0-3, e a tabela dela (e a da Wikipédia) conta
                jogos.append({"secao": secao, "bloco": bloco, "data": data, "mandante": n.group(1).strip(),
                              "visitante": n.group(2).strip(), "obs": txt.strip(" []"), "linha": s, "autores": "",
                              "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True, "campo": None,
                              "presumido": True, "local": local})
            continue
        ab = ABD.match(linha)
        if ab:
            abandonados.append({"data": data, "mandante": ab.group(1).strip(), "visitante": ab.group(2).strip(),
                                "obs": (ab.group(3) or "").strip(" []"), "secao": secao})
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till|first legs?|second legs?)\b", linha):
            j = None
        # frase das notas não é jogo (pelas palavras do inglês)
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by)\b", x)
                     for x in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(5), tp) or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp) and not SEM_DATA.match(prox):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            obs = j.group(5).strip()
            # a nota que continua nas linhas de baixo, recuadas ("[match suspended at 0-0 in 15' due to" / "heavy rain,
            # but finished the same night]", 2024/25)
            while (obs.startswith("[") and "]" not in obs and i < len(linhas) and linhas[i][:1].isspace()
                   and not JOGO.match(linhas[i]) and linhas[i].strip()):
                obs += " " + linhas[i].strip()
                i += 1
            gm, gv = int(j.group(2)), int(j.group(3))
            em = re.match(r"\[at ([^\]]+)\]", obs)   # "[at Rizal Memorial Stadium, Manila]" (o mata-mata de 2017)
            jogos.append({"secao": secao, "bloco": bloco, "data": d, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": aut,
                          "gm": gm, "gv": gv, "awd": False, "campo": None, "presumido": False,
                          "local": em.group(1) if em else local})
            continue
        d = _data(s, tp)
        if d:
            data = d
            # 2022/23: os jogos que faltavam ao ADT, dados no dia da saída ("[May 23 (had been scheduled for Jun 3)]"):
            # a data do jogo é a marcada, e o dia da decisão vai na nota
            nota_data = ""
            mc = re.search(r"\(had been scheduled for ([A-Za-z]{3,9}\.? \d{1,2})", s)
            if mc:
                nota_data = f"dado em {d} (RSSSF: \"{s.strip('[]')}\"); a data é a que estava marcada para o jogo"
                data = _data(f"[{mc.group(1)}]", tp)
            # o estádio depois da data ("[Sep 28, Rizal Memorial Stadium, Manila City]"; "Final [Dec 16, Panaad Park and
            # Stadium, Bacolod City]")
            lc = re.search(r"\[[A-Za-z]{3,9}\.? \d{1,2}, ([^\]]*(?:Stadium|Complex|Field|Pitch|Park|Center)[^\]]*)\]", s)
            local = lc.group(1).strip() if lc else None
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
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
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|third place|playoff)", s):
                data = None
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?)", s):
                bloco = s
    return {"tabelas": tabelas, "jogos": jogos, "abandonados": abandonados}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:30])
    for x in p["jogos"]:
        print("J", x["secao"][:24], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["awd"], "|",
              x["obs"][:40], "|", x["autores"][:50])
    for x in p["abandonados"]:
        print("A", x)
