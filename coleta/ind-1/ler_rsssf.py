"""Lê as páginas da RSSSF da Índia (data/coleta/ind-1/rsssf/, pasta tablesi/ da RSSSF; uma página por temporada,
"india97.html" a "india09.html" e "india2010.html" a "india2026.html"; a temporada sai do título, em rsssf/paginas.json).

Cada página traz a liga nacional (NFL/I-League, âncora "nfl1"; em 2020/21 e 2021/22 também "nflreg", "nflch",
"nflrel", "champ" e "releg"), a ISL (âncora "circus", com "circreg" para a fase de liga e "circpo" para o playoff, de
india2015, a ISL de 2014, em diante), as ligas regionais e as copas. A leitura é sempre por âncora (secao()), e cada
âncora vai até a próxima: as copas e as ligas regionais ficam de fora.

Formatos que o leitor entende (tudo vira uma lista de "itens" na ordem da página, com o cabeçalho de cada um):
- tabela: " 1.JCT Mills   5  3  2  0  9- 3 11  (Phagwara)", com as notas ("[C]", "[N]", "[*]", "[-12]", o confronto
  direto "[2 1 0 1 2-2 3]") e a situação ("Champions", "Relegated", "Qualified") no resto da linha;
- jogo: "East Bengal   2-1 Mohammedan Sp", com a data na mesma linha ("[Dec 19]"), na linha de cima ("[Jan 5]",
  "Jan 25", "Round 12 [Mar 5]", "Final [Dec 20]") ou no começo ("12-Dec-01: Punjab Police 1-3 East Bengal Club", de
  2001/02 a 2008/09, com o local entre parênteses no fim de 2006/07 em diante);
- a data de vários dias ("Group A [Dec 17,18,19]"): o jogo fica sem a data, com os dias na observação;
- jogo dado ("East Bengal awd Churchill  [Jan 2; awarded 3-0 to East Bengal; ...]") e abandonado ("Salgaocar  Abd Air
  India  [abandoned at 1-0 ...]");
- prorrogação e pênaltis no colchete do fim ("[aet]", "[aet, 2-4 pen]");
- autores na linha de baixo, entre colchetes, às vezes em várias linhas ("[J: 43 Hardip Sangha, 87 Hardip Saini; M:34
  Kausif Jamal]"): ver autores().
O ano da data sem ano: julho a dezembro no ano de início, janeiro a junho no de fim (as temporadas indianas vão de
setembro a maio; as de ano só, como a ISL de 2014, ficam no ano).

Uso como biblioteca: itens(arquivo, ancora, tp) -> [dict]; para ver: python coleta/ind-1/ler_rsssf.py india99.html nfl1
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "ind-1" / "rsssf"
MESES = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
L = r"[^\W\d_]"
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
NOME_T = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*(?=\[)|\s*$)(.*)$")
ESPECIAL = re.compile(rf"^\s*({NOME})\s+(awd|abd|Abd|n/p|ppd)\s+({NOME})(?:\s{{2,}}|\s*(?=\[)|\s*$)(.*)$")
TABELA = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b\s*(.*)$")
DATA_LINHA = re.compile(r"(?i)^\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\s*$")
# "12-Dec-01: A 1-3 B" (2001/02 a 2008/09)
DATA_JOGO = re.compile(r"^\s*(\d{1,2})-(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)-(\d{2}):\s*(.*)$", re.I)
MULTI = re.compile(r"\[((?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? \d{1,2}(?:\s*[,-]\s*(?:(?:jan|feb|mar|apr|"
                   r"may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? )?\d{1,2})+)\]", re.I)


def anos(tp: str) -> tuple[int, int]:
    a = int(tp[:4])
    return (a, a + 1) if tp[4:5] == "/" else (a, a)


def secao(arquivo: str, ancora: str) -> list[str]:
    """As linhas da âncora (até a próxima âncora), sem o HTML."""
    bruto = (PASTA / arquivo).read_bytes()
    try:   # umas páginas em UTF-8 ("Atlético"), outras em latin-1
        b = bruto.decode("utf-8")
    except UnicodeDecodeError:
        b = bruto.decode("cp1252", "replace")
    partes = re.split(r'<a name="([^"]+)"[^>]*>', b, flags=re.I)
    s = {partes[i]: partes[i + 1] for i in range(1, len(partes), 2)}
    t = html.unescape(re.sub(r"<[^>]+>", "", s.get(ancora, ""))).replace("\r", "").replace("\t", "    ")
    t = t.replace("\xa0", " ").replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("`", "'")
    for (arq, anc, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if (arq, anc) == (arquivo, ancora):
            assert antes in t, (arquivo, ancora, antes)
            t = t.replace(antes, depois)
    return t.split("\n")


def _iso(mes: int, dia: int, tp: str, ano: int | None = None) -> str:
    ini, fim = anos(tp)
    if ano is None:
        ano = ini if ini == fim or mes >= 7 else fim
    return datetime.date(ano, mes, dia).isoformat()


def _notas(resto: str) -> tuple[str | None, str, str]:
    """Do resto da linha do jogo: (data, nota entre colchetes, local entre parênteses)."""
    data = None
    nota = " ".join(re.findall(r"\[([^\]]*)\]?", resto)).strip()
    local = ""
    m = re.search(r"\(([^()]*)\)\s*$", re.sub(r"\[[^\]]*\]?", "", resto).strip())
    if m:
        local = m.group(1).strip()
    return data, nota, local


def itens(arquivo: str, ancora: str, tp: str) -> list[dict]:
    """Os itens da âncora na ordem da página: {"tipo": "cab"|"tabela"|"jogo", "linha": nº da linha, ...}.
    Tabela: {"linhas": [{"pos", "nome", "jogos", "v", "e", "d", "gp", "gc", "pontos", "resto"}]}. Jogo: {"mandante",
    "visitante", "gm", "gv", "data", "dias", "nota", "local", "autores", "rodada", "especial"}."""
    linhas = secao(arquivo, ancora)
    saida: list[dict] = []
    data, dias, rodada = None, "", None
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s or re.fullmatch(r"[-= ]+", s):   # a linha de traços no meio da tabela (zona de rebaixamento)
            continue
        dj = DATA_JOGO.match(linha)
        if dj:
            mes = MESES.index(dj.group(2).title()) + 1
            data, dias = datetime.date(2000 + int(dj.group(3)), mes, int(dj.group(1))).isoformat(), ""
            linha = " " + dj.group(4)
            s = linha.strip()
        t = TABELA.match(linha)
        if t:
            lin = {"pos": int(t.group(1)), "nome": t.group(2).strip(), "jogos": int(t.group(3)), "v": int(t.group(4)),
                   "e": int(t.group(5)), "d": int(t.group(6)), "gp": int(t.group(7)), "gc": int(t.group(8)),
                   "pontos": int(t.group(9)), "resto": t.group(10).strip()}
            if saida and saida[-1]["tipo"] == "tabela" and saida[-1]["fim"] >= i - 3:
                saida[-1]["linhas"].append(lin)
                saida[-1]["fim"] = i
            else:
                saida.append({"tipo": "tabela", "linha": i, "fim": i, "linhas": [lin]})
            continue
        e = ESPECIAL.match(linha)
        j = JOGO.match(linha)
        if j and (re.match(r"(?i)^(rounds?|group|table|final table)\b", s) or any(
                re.search(r"(?i)\b(were|was|from|after|with|by|points?|deducted|awarded|played|admitted)\b", n)
                for n in (j.group(1), j.group(4)))):
            j = None
        if j or e:
            if j:
                m, v, gm, gv, resto, esp = j.group(1), j.group(4), int(j.group(2)), int(j.group(3)), j.group(5), ""
            else:
                m, v, gm, gv, resto, esp = e.group(1), e.group(3), None, None, e.group(4), e.group(2).lower()
            # (a nota que continua na linha de baixo fica só com o pedaço desta: "[Jan 2; awarded 3-0 to East Bengal;
            # Churchill refused")
            _, nota, local = _notas(resto)
            # o local colado no nome do visitante ("Hindustan Aeronautics Limited SC (Mumbai)", 2006/07)
            pv_ = re.match(r"^(.*?\S)\s*\(([^()]*)\)$", v.strip())
            if pv_:
                v, local = pv_.group(1), local or pv_.group(2)
            md = mes_dia("[" + nota.split(";")[0].split(",")[0] + "]") if nota else None
            d = data
            if md:
                d = _iso(md[0], md[1], tp, md[2])
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not mes_dia(prox[:12]) and not MULTI.match(prox) and not re.match(
                    r"(?i)^\[(abandon|awarded|annul|note|nb)", prox):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):   # ("[[E: 71 ..." com o colchete dobrado, 1998/99)
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            saida.append({"tipo": "jogo", "linha": i, "mandante": m.strip(), "visitante": v.strip(), "gm": gm, "gv": gv,
                          "data": d, "dias": "" if md else dias, "nota": nota, "local": local,
                          "autores": aut, "rodada": rodada, "especial": esp})
            continue
        # data solta: "[Jan 5]", "Jan 25", "[Dec 17,18,19]"; no cabeçalho: "Round 12 [Mar 5]", "Final [Dec 20]"
        mm = MULTI.search(s)
        md = mes_dia(s) if s.startswith("[") or re.match(r"(?i)^(round|final|semi|group|first|second|third)", s) else None
        dl = DATA_LINHA.match(s)
        cab = re.sub(r"\[[^\]]*\]", "", s).strip()
        if cab and not s.startswith("["):
            r = re.match(r"(?i)^round\s+(\d+)\b", cab)
            if r:
                rodada = int(r.group(1))
            if not dl:
                saida.append({"tipo": "cab", "linha": i, "texto": cab})
                if not (mm or md):
                    if re.match(r"(?i)^(round|semi|final|first leg|second leg|group|third|quarter|play)", cab):
                        data, dias = None, ""
        if mm and "," in mm.group(1) or mm and re.search(r"\d\s*-\s*\d", mm.group(1)):
            data, dias = None, mm.group(1)
        elif md:
            data, dias = _iso(md[0], md[1], tp, md[2]), ""
        elif dl:
            data, dias = _iso(MESES.index(dl.group(1).title()) + 1, int(dl.group(2)), tp), ""
    return saida


def _marca(lado: str) -> tuple[str, str]:
    """"J: 43 Hardip Sangha" -> ("J", "43 Hardip Sangha"); sem a marca do clube, ("", lado)."""
    m = re.match(r"^\s*([A-Z][A-Za-z]{0,3})\s*[:.]\s*(?=\S)", lado)
    if m and not re.match(r"^\s*[A-Z]\.\s*[A-Z][a-z]", lado[:6]) or m and ":" in m.group(0):
        return m.group(1), lado[m.end():]
    return "", lado


def _iniciais(nome: str) -> str:
    return "".join(w[0] for w in re.findall(r"[A-Za-z]+", nome)).upper()


def _gols_lado(s: str) -> list[tuple[str, int | None, int | None, str]] | None:
    """Os gols de um lado: [(nome, minuto, acréscimo, tipo)]. Formatos: minuto antes ("85,87 Roshan Pereira", "90+1 X"),
    minuto depois ("Bhupinder Singh 85,88", "Satyajit Chatterjee 13min", "DeSouza 72pen") ou só os nomes."""
    s = re.sub(r"[\[\]]", "", s).strip(" ,;.")
    if not s:
        return []
    if re.search(r"\b\d+x\s", s):   # "2x Md Najeeb" (1998/99): dois gols sem o minuto, fica no texto
        return None
    s = re.sub(r"(\d)p\b", r"\1 (pen)", s)   # "54p,70p Chidi Edeh" (2008/09)
    s = re.sub(r"(?i)\bown\s*goal\s*\(([^)]*)\)", r"\1 (og)", s)
    s = re.sub(r"(?i)\((?:own goal|o\.?g\.?)\)", "(og)", s)
    s = re.sub(r"(?i)\(\s*pen(?:alty)?\.?\s*\)", "(pen)", s)
    s = re.sub(r"(?i)(\d)\s*(?:penalty|pen)\b", r"\1 (pen)", s)
    s = re.sub(r"(?i)(\d)\s*min\b\.?", r"\1", s)
    saida = []

    def tipo(txt: str) -> str:
        return "contra" if "(og)" in txt else "penalti" if "(pen)" in txt else "normal"

    def limpa(n: str) -> str:
        return re.sub(r"\s+", " ", re.sub(r"\((og|pen)\)", "", n)).strip(" ,.;'-")

    def minuto(x: str) -> tuple[int | None, int | None]:
        m = re.match(r"(\d+)(?:\+(\d*))?", x)
        if not m:
            return None, None
        mi = int(m.group(1))
        ac = int(m.group(2)) if m.group(2) else (None if "+" not in x else None)
        if mi > 90 and ac is None and mi < 130:
            return mi, None
        return mi, ac

    # palavras, minutos ("85", "90+", "90+2"), marcas "(pen)"/"(og)" e vírgulas
    toks = re.findall(r"\((?:pen|og)\)|\d+(?:\+\d*)?|[^\s,\d()]+|,|[()]", s)
    toks = [t for t in toks if t not in ("(", ")")]
    antes = bool(toks) and toks[0][0].isdigit()   # o minuto antes do nome ("85,87 Roshan Pereira")
    nome: list[str] = []
    mins: list[list] = []
    marca = {"og": False}

    def fecha() -> None:
        if not nome:
            if mins:
                raise ValueError("minuto sem nome")
            return
        n = limpa(" ".join(nome))
        if not n:
            raise ValueError("nome vazio")
        for mi, ac, pen in (mins or [[None, None, False]]):
            saida.append((n, mi, ac, "contra" if marca["og"] else "penalti" if pen else "normal"))
        nome.clear()
        mins.clear()
        marca["og"] = False

    try:
        for t in toks:
            if t == ",":
                if nome and (not mins or antes):
                    fecha()
                continue
            if t[0].isdigit():
                if antes and nome:
                    fecha()
                mi, ac = minuto(t)
                mins.append([mi, ac, False])
                continue
            if t == "(pen)":
                if mins:
                    mins[-1][2] = True
                continue
            if t == "(og)":
                marca["og"] = True
                continue
            if mins and not antes:
                fecha()
            nome.append(t)
        fecha()
    except ValueError:
        return None
    return saida


def autores(texto: str, gm: int, gv: int, mandante: str, visitante: str) -> tuple[list, list] | None:
    """"[J: 43 Hardip Sangha, 87 Hardip Saini; M:34 Kausif Jamal]" -> ([gols do mandante], [gols do visitante]), cada
    gol (nome, minuto, acréscimo, tipo); None quando não dá para separar os lados ou a conta não bate com o placar.
    O gol contra vem do lado de quem ganhou o gol (como a RSSSF escreve)."""
    s = texto.strip()
    s = re.sub(r"^\[+\]?", "", s)   # "[[E: 71 ..." e "[]Jacinto da Silva 45penalty" (1997/98 e 1998/99)
    s = s.rsplit("]", 1)[0] if "]" in s else s
    s = re.sub(r"\s+", " ", s).strip()
    if not s or re.search(r"(?i)\bunknown\b|\?", s):
        return None
    if gm and gv:
        partes = [p for p in s.split(";")]
        if len(partes) != 2:
            # a marca do segundo clube no meio ("MB: Dipendu Biswa 16, Chima Okiere 61 CB:Rashit Jamal 44")
            ms = list(re.finditer(r"(?:^|[\s,])([A-Z][A-Za-z]{0,3})\s*:\s*", s))
            if len(ms) != 2:
                return None
            corte = ms[1].start(1)
            partes = [s[:corte], s[corte:]]
        lados = []
        marcas = []
        for p in partes:
            mc, resto = _marca(p)
            marcas.append(mc)
            lados.append(resto)
        # as marcas dizem o lado: troca se a primeira é do visitante
        if marcas[0] and marcas[1]:
            im, iv = _iniciais(mandante), _iniciais(visitante)
            def bate(mc, ini, nome):
                return ini.startswith(mc.upper()) or nome.upper().startswith(mc.upper())
            if bate(marcas[0], iv, visitante) and bate(marcas[1], im, mandante) and not (
                    bate(marcas[0], im, mandante) and bate(marcas[1], iv, visitante)):
                lados = lados[::-1]
    else:
        _, resto = _marca(s)
        lados = [resto, ""] if gm else ["", resto]
    gols = [_gols_lado(x) for x in lados]
    if any(g is None for g in gols):
        return None
    if len(gols[0]) != (gm or 0) or len(gols[1]) != (gv or 0):
        return None
    return gols[0], gols[1]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    import json
    tp = json.loads((PASTA / "paginas.json").read_text(encoding="utf-8"))[sys.argv[1]].split()[-1]
    if len(sys.argv) > 3:
        tp = sys.argv[3]
    for x in itens(sys.argv[1], sys.argv[2], tp):
        if x["tipo"] == "cab":
            print("C", x["linha"], x["texto"][:70])
        elif x["tipo"] == "tabela":
            print("T", x["linha"], len(x["linhas"]), [(y["pos"], y["nome"], y["jogos"], y["pontos"]) for y in x["linhas"]][:3])
        else:
            a = autores(x["autores"], x["gm"], x["gv"], x["mandante"], x["visitante"]) if x["autores"] and x["gm"] is not None else None
            print("J", x["linha"], x["rodada"], x["data"], x["dias"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|",
                  x["especial"], x["nota"][:40], "|", x["local"], "|", x["autores"][:50], "->", "ok" if a else "-")
