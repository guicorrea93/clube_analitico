"""Lê as páginas da RSSSF da liga de Singapura (data/coleta/sgp-1/rsssf/, pasta tabless/ da RSSSF; a temporada de cada
página é o título dela, em rsssf/paginas.json: "Singapore 2003" -> "2003", "Singapore 2024/25" -> "2024/25").

Cada página traz a liga e, depois, outras competições do ano (a Singapore Cup, a League Cup, a President Cup e a FA Cup,
a Charity/Community Shield, a NFL/SFL, a Prime League, a Island Wide League), que vão para `fora`. As páginas de 2010
em diante começam por um índice ("S-League", "Singapore Cup", "League Cup", "Charity Shield (2011)"), antes da liga. A
liga vem nestes formatos:
- tabela final (" 1.Tampines Rovers          27 20  3  4 76-29 63  Champions"); 2003 com os empates divididos entre
  os ganhos e os perdidos nos pênaltis ("26  2/3  2": a soma fica em "empates");
- rodadas com os jogos ("Round 1 [Apr 11]", "Balestier Central      3-1 Marine Club"; o público no fim da linha,
  "2,332", de 2006 a 2009; os autores entre colchetes na linha de baixo, às vezes em duas linhas, com os lados separados
  por " - ", de 2002 a 2009; "[3-2 on penalties]" nos empates de 2003; "awd" com "[awarded 0-3, originally 1-2]").
O ano da data sem ano: o da temporada nas de ano civil; nas de 2024/25 (de maio de 2024 a maio de 2025) e 2025/26 (de
agosto de 2025 a maio de 2026), setembro a dezembro no ano de início, os meses antes do começo (JANELA) no ano de fim e
os do começo até agosto no de início até a página passar por uma data antes do começo (`virou`).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...]}; para ver:
python coleta/sgp-1/ler_rsssf.py <temporada>   (ex.: 2003)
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
from datas_rsssf import mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "sgp-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
# (sem o "(" como fim do nome, que no modelo era a cidade: aqui ele é parte do nome, "Albirex Niigata (S)")
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
# ida e volta na mesma linha (não aparece em Singapura; fica do modelo)
JOGO_2 = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"   # "Young Lions U-23"
# "-." para o time excluído no meio da temporada: sem posição; os empates divididos de 2003 ("2/3")
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)(?:/(\d+))?\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bcup\b|shield|\bnfl\b|\bsfl\b|prime league|island wide|division (1|2|one|two)|"
                          r"second level|third level|club competitions|awards|friendl|women|youth")
# "Haidar Sabah 27 pen": a linha dos autores sem colchetes (só nos trechos da parte 2; fica do modelo)
AUTORES_SOLTOS = re.compile(r"^[A-Z][A-Za-z'. -]+(?:\s*\(o\.?g\.?\))?\s+\d{1,3}\b[\w\s,;.()'+-]*$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown|not played)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|\?\?\?)(\s|$)")
CELULA = re.compile(r"^(xxx|---|n/p|\?-\?|-|\d+-\d+\*?|\d+-\d+\(?\w*\)?)$")
# o público no fim da linha do jogo ("2,332", "12,000"; às vezes com uma nota "[*]" depois)
PUBLICO = re.compile(r"(?:^|\s)(\d{1,3}(?:,\d{3})+|\d{3,5})\s*(?:\[\*\])?\s*$")

# temporada -> arquivo da RSSSF, pelo título da página ("Singapore 2024/25" -> "2024/25")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Singapore (\d{4})(?:/(\d{2,4}))?", _t.strip())
        if _m:
            ARQUIVO[_m.group(1) + (f"/{_m.group(2)[-2:]}" if _m.group(2) else "")] = _a
# primeiro mês das temporadas de dois anos (a 2024/25 começou em 10/05/2024; a 2025/26, em 23/08/2025)
JANELA: dict[str, int] = {"2024/25": 5, "2025/26": 7}
# placares sem o hífen em parte da página (não há em Singapura; fica do modelo)
SEM_HIFEN: set = set()
# o título da liga depois de outra competição do começo da página: a leitura volta a valer
VOLTA_A_LIGA = re.compile(r"(?i)^(s-league|s\.league|singapore premier league)\s*$")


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
        except UnicodeDecodeError:   # as páginas antigas: latin-1
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def ano_da_data(mes: int, tp: str, virou: bool = False) -> int:
    """O ano de uma data sem ano: setembro a dezembro no ano de início; antes do mês de começo (JANELA), no de fim; do
    mês de começo a agosto, no de início até a página passar por uma data antes do começo (virou)."""
    ini, fim = anos(tp)
    if ini == fim or mes >= 9:
        return ini
    if mes < JANELA.get(tp, 7):
        return fim
    return fim if virou else ini


def _data(s: str, tp: str, virou: bool = False) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp, virou), mes, dia).isoformat()


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Noh Alam Shah 18, 29 - Sutee Suksomkit 8, 45]" -> ([(nome, minuto, tipo)...] do mandante, [...] do
    visitante); None quando não dá para separar os lados. Os lados vêm separados por " - " (ou ";")."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)   # o gol contra antes do minuto ("Faizal Abdul Hamid og 20")
    s = re.sub(r"(\d+)\s*\(\s*(pen|og|o\.g\.)\s*\)", r"\1\2", s)   # "45 (pen)"
    s = re.sub(r"(\d+)\s*PK\b", r"\1pen", s)   # "Stuart Young 41 PK" (1999)
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Ref|Sent|Red|HT)\b|\bAtt\s*:", s)[0]
    s = re.sub(r"\s*\((?:[A-Za-z'][A-Za-z'.]{0,5})\)", "", s)   # o clube do gol contra
    s = re.sub(r"([A-Za-z'.])\s*,\s*(\d)", r"\1 \2", s)
    if not s.strip():
        return None
    if gm and gv:
        lados = re.split(r"\s+[-–]\s+", s)
        if len(lados) != 2:
            lados = s.split(";")
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols = []
        for parte in re.finditer(r"([A-Za-z'][^\d;,()]*?)\s+((?:\d+(?:\+\d+)?\s*(?:pen|p|og|o\.g\.)?\s*,?\s*)+)", lado):
            nome = parte.group(1).strip(" .'-;")
            if not nome or nome.lower() in ("og", "pen"):
                continue
            for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", parte.group(2)):
                tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                gols.append((nome, int(mi) + int(ac or 0), tipo))
        saida.append(gols)
    return saida[0], saida[1]


def _cruzada(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """A tabela de confrontos cuja linha dos códigos é linhas[i] (não aparece em Singapura; fica do modelo)."""
    cab = re.split(r"\s{2,}(?=[a-z])", linhas[i].rstrip())[0]
    pos = [m.start() for m in re.finditer(r"\S+", cab)]
    if len(pos) < 4:
        return [], i + 1
    linhas_t = []
    k = i + 1
    while k < len(linhas) and linhas[k].strip():
        l = linhas[k].rstrip()
        nome = l[:pos[0]].strip()
        if not nome or not re.match(r"[A-Za-z']", nome):
            break
        cel = [l[a:b].strip() if a < len(l) else "" for a, b in zip(pos, pos[1:] + [pos[-1] + 4])]
        soltas = l[pos[0]:].split()
        if len(soltas) == len(pos) and soltas != cel:
            cel = soltas
        if not any(c == "xxx" for c in cel):
            break
        linhas_t.append((nome, cel))
        k += 1
    jogos = []
    if len(linhas_t) == len(pos):
        for a, (mand, cel) in enumerate(linhas_t):
            for b, c in enumerate(cel):
                r = re.match(r"^(\d+)\s*([-a*])\s*(\d+)$", c)
                if a == b or not r:
                    continue
                jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": int(r.group(1)), "gv": int(r.group(3)),
                              "awd": r.group(2) == "a", "sub19": r.group(2) == "*", "marca": c})
    return jogos, k


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas, jogos e tabelas de confrontos da página. Com trecho (as linhas de uma fase; parte2.py), lê só elas, sem
    o corte das outras competições."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos, cruzadas = [], [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    virou = False   # a página já passou por uma data antes do mês de começo (temporadas de dois anos)
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        if re.match(r"(?i)^cross-table", s) and not fora:
            k = i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            jj, fim = _cruzada(linhas, k)
            if jj:
                cruzadas.append([dict(j, titulo=s) for j in jj])
                viu_liga = True
            i = fim
            continue
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1 or trecho is not None and
                            tabelas[-1].get("_linha") == i - 2 and re.fullmatch(r"[\s-]*", linhas[i - 2]))
        tsp = TABELA_SEM_POS.match(linha) if logo else None
        if tsp:
            g = [int(x) for x in tsp.groups()[1:8]]
            tabelas.append({"secao": secao, "bloco": bloco, "pos": tabelas[-1]["pos"], "nome": tsp.group(1).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6],
                            "obs": tsp.group(9).strip(), "fora": fora, "_linha": i, "empatado": True})
            continue
        t = TABELA.match(linha)
        if t:
            # 2003: "2/3" = empates ganhos / perdidos nos pênaltis (a soma é o número de empates)
            e_ganhos = int(t.group(5)) if t.group(6) is not None else None
            empates = int(t.group(5)) + int(t.group(6) or 0)
            tabelas.append({"secao": secao, "bloco": bloco, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": t.group(2).strip(),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": empates, "d": int(t.group(7)),
                            "gp": int(t.group(8)), "gc": int(t.group(9)), "pontos": int(t.group(10)),
                            "e_ganhos": e_ganhos, "obs": t.group(11).strip(), "fora": fora, "_linha": i})
            viu_liga = viu_liga or not fora
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                orig = re.search(r"originally (\d+)\s*-\s*(\d+)", txt)
                if not orig and i < len(linhas):   # "(originally 1-2)" na nota da linha de baixo (2006)
                    resto = " ".join(x.strip() for x in linhas[i:i + 3])
                    orig = re.search(r"\[awarded \d+-\d+ \(originally (\d+)-(\d+)", resto)
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp, virou) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(orig.group(1)), int(orig.group(2))) if orig else None})
                viu_liga = viu_liga or not fora
            continue
        j2 = JOGO_2.match(linha)
        if j2 and not fora:
            base = {"secao": secao, "bloco": bloco, "fora": fora, "obs": j2.group(7).strip(), "linha": s, "awd": False,
                    "campo": None}
            jogos.append(dict(base, data=data, mandante=j2.group(1).strip(), visitante=j2.group(6).strip(),
                              gm=int(j2.group(2)), gv=int(j2.group(3)), autores="", perna=1))
            jogos.append(dict(base, data=None, mandante=j2.group(6).strip(), visitante=j2.group(1).strip(),
                              gm=int(j2.group(5)), gv=int(j2.group(4)), autores="", perna=2))
            viu_liga = True
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas não é jogo (pelas palavras do inglês)
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by|the)\b", n)
                     for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(5), tp, virou) or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp) and not SEM_DATA.match(prox):
                aut = prox
                # a continuação na linha de baixo; para na data ou no jogo seguinte (colchete sem fechar)
                while "]" not in aut and k + 1 < len(linhas) and not linhas[k + 1].strip().startswith("[") \
                        and not JOGO.match(linhas[k + 1]) and linhas[k + 1].strip():
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            obs = j.group(5).strip()
            publico = None
            pm = PUBLICO.search(obs)
            if pm:
                publico = int(pm.group(1).replace(",", ""))
                obs = obs[:pm.start()].strip()
            awd = bool(re.search(r"(?i)\bawarded\b", aut + " " + obs))
            gm, gv = int(j.group(2)), int(j.group(3))
            campo = None
            dado = re.search(r"(?i)awarded (\d+)\s*-\s*(\d+)", aut + " " + obs)
            if dado and (int(dado.group(1)), int(dado.group(2))) != (gm, gv):
                campo, gm, gv = (gm, gv), int(dado.group(1)), int(dado.group(2))
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": "" if awd else aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo, "publico": publico})
            viu_liga = viu_liga or not fora
            continue
        md = mes_dia(s)
        d = _data(s, tp, virou)
        if d:
            data = d
            if md and "/" in tp and md[0] < JANELA.get(tp, 7):
                virou = True
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper() and trecho is None:
                    fora = True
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
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data = None
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at)", s):
                bloco = s
            if VOLTA_A_LIGA.match(s):
                fora = False
            elif FORA_DA_LIGA.search(s) and viu_liga and trecho is None:
                fora = True
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": cruzadas}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["e"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|",
              x.get("publico"), "|", x["obs"][:30], "|", x["autores"][:50])
    for c in p["cruzadas"]:
        print("C", c[0]["titulo"], len(c))
