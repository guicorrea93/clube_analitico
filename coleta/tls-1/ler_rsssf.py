"""Lê as páginas da RSSSF da Primeira Divisão de Timor-Leste (data/coleta/tls-1/rsssf/, pasta tableso/ da RSSSF).

Cada página do escopo tem uma temporada (ARQUIVO: "oosttim2016.html" é a de 2016, que a RSSSF chama de "2015/16";
a de 2021 é a "oosttim2022.html", com o título "East Timor 2021"; a "oosttim2021.html" não existe). A página traz a
liga (a Faze Apuramentu de 2015/16, a Primeira e a Segunda Divisaun) e as copas (Taça 12 de Novembro, Supertaça, Taça
da Liga): o trecho da Primeira vai do último título "Primeira Divisaun" (o primeiro, quando há dois iguais, é o do
índice do começo da página: "Liga Futebol Amadora Timor Leste - Primeira Divisaun") até o título da competição
seguinte (FIM), sem as linhas de índice com "|".

A liga vem assim:
- tabela final (" 1.Karketu Dili FC   14   8  4  2  43-15  28       Champions"), no começo e no fim do trecho, e a do
  meio do campeonato ("Halfway Table:", 2016 a 2019); "-.Boavista FC Timor-Leste   withdrew" (2021) e "-.Lalenok
  United FC (Dili)   withdrew" (2023) são os clubes que desistiram antes de jogar (sem números: ficam de fora);
- rodadas com os jogos ("Round 1", "[Feb 25]", "Académica   3-1 Aitana"); os autores na linha de baixo ("[Gaudencio
  Monteiro 79]"; 2021 quase todos); jogo dado ("Benfica Laulara   awd Karketu   [awarded 0-5, ...]", 2023); jogo
  abandonado ("Boavista Timor   abd Lalenok   [abandoned at 1-1 in 68']", 2019; "Aitana   abd Porto Taibesse
  [abandoned at 0-0 at half-time due to heavy rain]", 2026: fica de fora, e o resto do jogo, "[remaining 22']" ou
  "[second half]", entra com o placar final); "bye" é a folga (2021 e 2023, turno único com número ímpar).
O ano da data sem ano: o da temporada (todas as temporadas são de um ano só; a de 2016 começou em fevereiro de 2016).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "abandonados": [...]}; para ver:
python coleta/tls-1/ler_rsssf.py <temporada>   (ex.: 2016)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "tls-1" / "rsssf"
L = r"[^\W\d_]"   # letra (com acento: "Académica", "Coração")
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
ABD = re.compile(rf"^\s*({NOME})\s+abd\s+({NOME})\s*(\[.*)?$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|\?\?\?)(\s|$)")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown|\w+ \?)\s*\]", flags=re.I)

# temporada -> arquivo da RSSSF (a de 2021 está na "oosttim2022.html")
ARQUIVO: dict[str, str] = {"2016": "oosttim2016.html", "2017": "oosttim2017.html", "2018": "oosttim2018.html",
                           "2019": "oosttim2019.html", "2021": "oosttim2022.html", "2023": "oosttim2023.html",
                           "2025": "oosttim2025.html", "2026": "oosttim2026.html"}
# o título da Primeira ("Primeira Divisaun" em 2016; "Liga Futebol Amadora Timor Leste - Primeira Divisaun" de 2017 a
# 2023; "Liga Futebol de Timor Leste - Primeira Divisaun" em 2025 e 2026)
TITULO = re.compile(r"^(Liga Futebol .*- )?Primeira Divisaun\s*$")
# o título da competição seguinte, que fecha o trecho (e a navegação do fim da página: "2015", "2017")
FIM = re.compile(r"^(Segunda Divisaun|Ta[çc]a |Superta[çc]a|3a Divisaun|list of champions|About this document|"
                 r"\d{4}(/\d{2})?\s*$)")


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
        except UnicodeDecodeError:   # as páginas em latin-1 ("Café", "União")
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", " ").replace("\xa0", " ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def trecho(tp: str) -> list[str]:
    """As linhas da Primeira Divisaun na página: do último título dela até a competição seguinte."""
    linhas = texto(tp).split("\n")
    ach = [k for k, l in enumerate(linhas) if "|" not in l and TITULO.match(l.strip())]
    if not ach:
        raise SystemExit(f"{tp}: o título da Primeira Divisaun não aparece na página")
    i = ach[-1]
    j = next((k for k in range(i + 1, len(linhas)) if "|" not in linhas[k] and not linhas[k][:1].isspace() and
              FIM.match(linhas[k].strip())), len(linhas))
    return linhas[i:j]


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or int(tp[:4]), mes, dia).isoformat()


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Santiago da Costa 3, Daniel Adade 38, 78, Danilson Araujo 50; Bonarudin Amin 13, Hasan Costa 40]" ->
    ([(nome, minuto, acréscimo, tipo)...] do mandante, [...] do visitante); None quando não dá para separar os lados
    (separados por ";"). "45+1" é o minuto 45 com 1 de acréscimo; "1og" é gol contra (vale para o lado em que está)."""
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
    """Tabelas e jogos do trecho da Primeira Divisaun (ou das linhas dadas)."""
    linhas = trecho(tp) if linhas is None else linhas
    tabelas, jogos, abandonados = [], [], []
    secao, data, bloco = "", None, ""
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
                jogos.append({"secao": secao, "bloco": bloco, "data": data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": None})
            continue
        ab = ABD.match(linha)
        if ab:
            abandonados.append({"data": data, "mandante": ab.group(1).strip(), "visitante": ab.group(2).strip(),
                                "obs": (ab.group(3) or "").strip(" []"), "secao": secao})
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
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
            jogos.append({"secao": secao, "bloco": bloco, "data": d, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": aut,
                          "gm": int(j.group(2)), "gv": int(j.group(3)), "awd": False, "campo": None})
            continue
        d = _data(s, tp)
        if d:
            data = d
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if not re.match(r"(?i)^(round|week)", cab):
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
            if re.match(r"(?i)^(round|week|matchday)", s):
                data = None
            if not re.match(r"(?i)^(round|week|final table|halfway table|tables?)", s):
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
