"""Lê as temporadas de 1951 a 1993 da liga chinesa na RSSSF (parte 2 do escopo de 16/12/2026): de 1951 a 1989 a página
das tabelas antigas (data/coleta/chn-1/rsssf/chinahist.html, uma seção "China 1951", "China 1953"... por ano) e de 1990
a 1993 as páginas de temporada (china90.html ... china93.html).

Cada seção traz o campeonato (a 1ª divisão) e, depois, outras competições do ano (2ª e 3ª divisão, Jia B, copa,
campeonatos das cidades, dos operários e do exército, Jogos Nacionais), que ficam de fora: a leitura para no primeiro
título de OUTRAS. Os torneios de 1951 a 1977 são em fases (grupos em cidades-sede, grupo final, grupos de colocação), com
o título de cada grupo antes da tabela; de 1978 em diante, liga.

Formatos de tabela (linha_tabela):
- " 1.Tianjin    29 16  9  4  34-14  41" (jogos, vitórias, empates, derrotas, gols, pontos);
- sem empates, de 1981 a 1985 (o empate era decidido na prorrogação ou nos pênaltis): " 1.Beijing  30 22  8  37-18  44";
- sem gols (1981): " 1.August 1st  30 25  5  50"; com o saldo no lugar dos gols (1985): " 1.Liaoning 15 14 1 +19 31";
- vitórias nos pênaltis à parte (1993: "4  1/0  1", empates com vitória/derrota nos pênaltis);
- pontos com meio ponto de bônus (1988: "46.5"); "-." para o time que não concorria à colocação (a seleção).

Uso como biblioteca: secao(tp) -> {"tabelas": [...], "jogos": [...], "texto": str}; para ver:
python coleta/chn-1/ler_hist.py <ano>
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-asia"))
from datas_rsssf import mes_dia  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "chn-1" / "rsssf"
# o nome pode começar com um ordinal ("1st Min. Machine Building", 1956; revisão de 26/12/2026): sem isso o jogo some
NOME = r"(?:\d+(?:st|nd|rd|th) |[A-Za-z'])[\w'.,&()/ -]*?[\w.)']"
NUMERAL = re.compile(r"^\d+(?:st|nd|rd|th) ")
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
# o nome pode ter número com letra ("August 1st", "1st Ministry Machine Building"): para no primeiro número seguido de espaço
LINHA_TABELA = re.compile(r"^\s*(\d+|-)\.\s*([A-Za-z0-9'][A-Za-z0-9'.&() /-]*?)\s+((?:\d+(?:\.\d+)?\s|\+|-\s*\d|did not).*)$")
# a leitura para nas outras competições do ano
OUTRAS = re.compile(r"(?i)^(division 1b|division 2|division 3|jia b|yijidui|second level|third level|city championship|"
                    r".*workers championship|.*industrial championship|cup( tournament)?\b|.*national games|.*army "
                    r"(games|championship|sports)|five ball|women|youth championship)")


def _pagina(nome: str) -> str:
    b = (PASTA / nome).read_bytes()
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ").replace("\x96", "-")
    t = t.replace("\x92", "'")
    return t.replace("August 1st 999", "August 1st (999)")   # 1993: o "999" (patrocínio) não é coluna da tabela


def texto(tp: str) -> str:
    """O texto do campeonato do ano (da linha depois do título do ano até a primeira das OUTRAS)."""
    a = int(tp)
    if a >= 1990:
        t = _pagina(f"china{a % 100:02d}.html")
        linhas = t.split("\n")
        ini = next(i for i, l in enumerate(linhas) if re.match(r"^(Jia A|First Round|Experimental)", l.strip()))
    else:
        t = _pagina("chinahist.html")
        linhas = t.split("\n")
        ini = [i for i, l in enumerate(linhas) if re.match(rf"^China {a}\s*$", l)][-1] + 1
    saida = []
    for i, l in enumerate(linhas[ini:], ini):
        s = l.strip()
        if re.match(r"^China (19|20)\d\d", s) or s.startswith("About this document"):
            break
        # um título ("Division 2"), não a frase ("Held April 4-28 because of National Games.")
        if s and not l[:1].isspace() and OUTRAS.match(s) and not s.endswith(".") and saida:
            break
        saida.append(l)
    return "\n".join(saida)


def _num(x: str) -> float | int:
    return float(x) if "." in x else int(x)


def linha_tabela(l: str) -> dict | None:
    m = LINHA_TABELA.match(l)
    if not m:
        o = re.match(r"^\s*(\d+)\.\s*([A-Za-z0-9'][A-Za-z0-9'.&() /-]*?)\s*(withdrew)?\s*$", l)
        if o:   # só a colocação ("Final Placings", 1956 e 1988) ou "withdrew" (1961)
            return {"pos": int(o.group(1)), "nome": o.group(2).strip(), "so_ordem": True, "desistiu": bool(o.group(3)),
                    "jogos": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "saldo": None, "pontos": None,
                    "sem_empates": False, "obs": "withdrew" if o.group(3) else "", "nao_jogou": bool(o.group(3))}
        return None
    pos, nome, resto = m.group(1), m.group(2).strip(), m.group(3)
    obs = " ".join(re.findall(r"\[([^\]]*)\]", resto))
    resto = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", resto)
    if re.match(r"\s*did not", resto):
        return {"pos": None, "nome": nome, "nao_jogou": True, "obs": resto.strip()}
    gols = re.search(r"(\d+)\s?-\s*(\d+)", resto)   # "34-14", " 8-30"; não o "7    - 9" (derrotas e saldo, 1985)
    saldo = re.search(r"([+-])\s*(\d+)\b", resto) if not gols else None
    corte = gols or saldo
    antes = resto[:corte.start()] if corte else resto
    depois = resto[corte.end():] if corte else ""
    pen = re.search(r"(\d+)\s*/\s*(\d+)", antes)   # 1993: "1/0" (empates com vitória/derrota nos pênaltis)
    if pen:
        antes = antes[:pen.start()] + f" {int(pen.group(1)) + int(pen.group(2))} " + antes[pen.end():]
    ints = [int(x) for x in re.findall(r"\d+", antes)]
    if not corte:   # sem gols: o último número é o dos pontos (1981)
        pts_txt = re.findall(r"\d+(?:\.\d+)?", antes)
        if len(ints) < 2:
            return None
        pontos = _num(pts_txt[-1])
        ints = ints[:-1]
    else:
        pts = re.findall(r"\d+(?:\.\d+)?", depois)
        pontos = _num(pts[0]) if pts else None
    if len(ints) == 4 and ints[1] + ints[2] + ints[3] == ints[0]:
        j, v, e, d = ints
    elif len(ints) == 3 and ints[1] + ints[2] == ints[0]:
        j, v, e, d = ints[0], ints[1], 0, ints[2]
    elif len(ints) == 4:   # a linha não fecha na própria RSSSF (1993, Shanghai Agfa: 1, 2/0 e 2 em 6 jogos): fica como está
        j, v, e, d = ints
        obs = (obs + "; " if obs else "") + f"a linha da RSSSF não fecha ({v}+{e}+{d} resultados em {j} jogos)"
    else:
        return None
    return {"pos": None if pos == "-" else int(pos), "nome": nome, "jogos": j, "v": v, "e": e, "d": d,
            "gp": int(gols.group(1)) if gols else None, "gc": int(gols.group(2)) if gols else None,
            "saldo": (int(saldo.group(2)) * (1 if saldo.group(1) == "+" else -1)) if saldo else None,
            "pontos": pontos, "sem_empates": len(ints) == 3, "obs": obs, "nao_jogou": False}


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano = md
    if not ano:   # 1993: de dezembro de 1992 a março de 1993
        ano = int(tp) - 1 if tp == "1993" and mes == 12 else int(tp)
    return datetime.date(ano, mes, dia).isoformat()


# linha de nota com cara de título (revisão de 26/12/2026, RC5-307): "Shenyang Sports Institute play for second place,
# Jilin for fourth" (1956), "Liaoning Youth and Tianjin Youth qualified as winners and runners-up" (1974), "All matches
# decided after extra time or penalties" e "Goals for and against only for 90 minutes" (1982)
NOTA = re.compile(r"(?i)\b(qualified|play for|considered|did not|decided|only for)\b")
# jogo dado (1993: "Guangdong Hongyuan awd Dalian Hualu [awarded 2-0, Dalian forfeited]"; revisão de 26/12/2026, RC5-304)
AWD = re.compile(rf"^\s*({NOME})\s+awd\s+({NOME})\s*\[awarded (\d+)-(\d+)[^\]]*\]")


def _grupo(titulo: str) -> str:
    return re.sub(r"\s*\(.*$", "", titulo).strip(" :")


def secao(tp: str) -> dict:
    """As tabelas e os jogos do campeonato do ano. Em cada um, "titulo" é o último título (o da leitura de sempre, que liga
    os quadros do zuqiuziliao às tabelas) e "grupo" o nome do grupo para o pacote: o último título que não é uma linha de
    nota, sem o que vem entre parênteses e, quando o mesmo nome se repete em torneios de cidades diferentes do ano ("Group
    1" e "Group 2" de 1961 e 1977), com a cidade ("Group 2 (Changchun)"; revisão de 26/12/2026, RC5-307)."""
    tabelas, jogos = [], []
    titulo, etapa, data, limpo, cidade = "", "", None, "", ""
    ls = texto(tp).split("\n")
    for i, l in enumerate(ls):
        s = l.strip()
        if not s:
            continue
        t = linha_tabela(l)
        if t:
            tabelas.append(dict(t, titulo=titulo, etapa=etapa, grupo=_grupo(limpo), cidade=cidade))
            continue
        w = AWD.match(l)
        if w:
            jogos.append({"titulo": titulo, "etapa": etapa, "data": data, "mandante": w.group(1).strip(),
                          "visitante": w.group(2).strip(), "gm": int(w.group(3)), "gv": int(w.group(4)),
                          "obs": l[w.end(2):].strip(" []"), "linha": s, "awd": True, "grupo": _grupo(limpo),
                          "cidade": cidade})
            continue
        j = JOGO.match(l)
        # frase com datas ("Held April 4-28 because of National Games.", "Played in Zhengzhou. Includes ...") não é jogo
        if j and (re.match(r"(?i)^\s*(held|played)\b", l) or j.group(4).endswith(".")):
            j = None
        if j and not re.match(r"^\s*\d+\.", l):
            jogos.append({"titulo": titulo, "etapa": etapa, "data": _data(j.group(5), tp) or data,
                          "mandante": j.group(1).strip(), "visitante": j.group(4).strip(), "gm": int(j.group(2)),
                          "gv": int(j.group(3)), "obs": j.group(5).strip(), "linha": s, "grupo": _grupo(limpo),
                          "cidade": cidade,
                          # o jogo que a leitura antiga perdia (nome com ordinal no começo): entra no fim (ids)
                          "numeral": bool(NUMERAL.match(j.group(1)) or NUMERAL.match(j.group(4)))})
            continue
        d = _data(s, tp) if s.startswith("[") else None
        if d:
            data = d
            continue
        c = re.match(r"^Played in ([A-Z][a-z']+)", s)
        if c:
            cidade = c.group(1)
        if not l[:1].isspace() and len(s) < 70 and not s.startswith(("[", "NB", "(", "*", "-")) and \
                not re.search(r"[a-z]{3}[.;:]$", s) and s[:1].isupper():
            titulo = s
            if re.match(r"(?i)^(first round|second round|final round|final competition|final tournament|"
                        r"preliminary round|championship group|semifinals|playoff|positions?|final group|"
                        r"final stage|minor positions|championship playoff)", s):
                etapa = s
            data = None
            # a frase do texto (termina com ponto ou vírgula, continua na linha seguinte ou vem de uma linha que
            # termina com vírgula) não é o nome do grupo
            seguinte = next((x.strip() for x in ls[i + 1:] if x.strip()), "")
            anterior = ls[i - 1].strip() if i else ""
            if not s.endswith((".", ",")) and not anterior.endswith(",") and not NOTA.search(s) and \
                    not seguinte[:1].islower():
                limpo = s
                c = re.match(r"^([A-Z][a-z']+) Tournament$", s) or re.search(r"\((?:in )?([A-Z][a-z']+)", s)
                if c:
                    cidade = c.group(1)
    # o mesmo nome de grupo em torneios de cidades diferentes: com a cidade
    cidades: dict[str, set] = {}
    for x in tabelas + jogos:
        cidades.setdefault(x["grupo"], set()).add(x["cidade"])
    for x in tabelas + jogos:
        if len(cidades[x["grupo"]]) > 1 and x["cidade"]:
            x["grupo"] = f"{x['grupo']} ({x['cidade']})"
    return {"tabelas": tabelas, "jogos": jogos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = secao(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["grupo"][:30], "|", x["pos"], x["nome"], x.get("jogos"), x.get("v"), x.get("e"), x.get("d"), x.get("gp"),
              x.get("gc"), x.get("pontos"), "|", x["obs"][:30])
    for x in p["jogos"]:
        print("J", x["grupo"][:30], "|", x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["obs"][:30])
