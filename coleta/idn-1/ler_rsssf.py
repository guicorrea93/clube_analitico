"""Lê as páginas da RSSSF da liga indonésia (data/coleta/idn-1/rsssf/, pasta tablesi/ da RSSSF; a página de cada
temporada em edicoes.ARQUIVO). Cópia adaptada do coleta/vie-1/ler_rsssf.py.

Cada página traz a liga e, quase sempre, outras competições do ano (a Perserikatan amadora até 1994, a Piala Liga, as
copas, as divisões de baixo). A leitura fica só no trecho da liga (edicoes.TRECHO nas temporadas de tabela única;
parte2.FASES nas em fases). A liga vem nestes formatos:
- tabela final (" 1.Warna Agung (Jakarta)   25  17  4  4  62-24  38"; " 1. Arseto   37 ..." em 1990/92; "4(0)" nos
  empates de 1986/87, com os empates fora, que valiam 2 pontos, entre parênteses); "Halfway Table" no meio;
- jogos sob a data ("[Mar 17]", "[Feb 6, 2008]"), em linhas de data soltas ("11/11/1990", "07/11/99", " 1-11-98") ou na
  própria linha ("12-10-1980: Cahaya Kita 0-3 Pardedetex", 1980/82; "24-9-1996, Persikab-Pupuk Kaltim 3-0", 1995/96);
  1994/95 no formato "Pelita Jaya vs Persib 1-0". Tudo vira o formato comum ("[Mon dd, aaaa]" e "A  1-0 B") em texto();
- tabela de confrontos sem a linha dos códigos ("PSMS  xxx 0-2 3-3 ...", 1998/99): as colunas na ordem das linhas.
O ano da data sem ano sai da janela da temporada (edicoes.JANELA).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...]}; para ver:
python coleta/idn-1/ler_rsssf.py <temporada>   (ex.: 1999/00)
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
from edicoes import ARQUIVO, JANELA, TRECHO, anos  # noqa: E402,F401
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "idn-1" / "rsssf"
MESES = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
L = r"[^\W\d_]"
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
# o visitante com a cidade entre parênteses ("Persiba (Bantul)", 2014) leva a cidade; "(aet)" e "(4-2 pen)" não
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME}(?:\s*\([A-Z][^()\d]*\))?)(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
JOGO_2 = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w '-])\d)*?(?:{L}|[.)']|(?<=[\w '-])\d)"   # "Gelora Dewata '89", "Perkesa 78"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
AUTORES_SOLTOS = re.compile(r"^[A-Z][A-Za-z'. -]+(?:\s*\(o\.?g\.?\))?\s+\d{1,3}\b[\w\s,;.()'+-]*$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|vs|\?\?\?)(\s|$)")


def texto(tp: str) -> str:
    arq = PASTA / ARQUIVO.get(tp, "-")
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    if b[:3] == b"\xef\xbb\xbf":   # indo06.html: UTF-8 com BOM
        t = b[3:].decode("utf-8")
    elif b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        t = b.decode("utf-16")
    else:
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ").replace("\xa0", " ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return _formatos(t)


def _d(dia: str, mes: str, ano: str) -> str:
    a = int(ano)
    a = a + (1900 if a > 50 else 2000) if a < 100 else a
    return f"[{MESES[int(mes) - 1]} {int(dia)}, {a}]"


def _formatos(t: str) -> str:
    """Os formatos de data e de jogo de algumas páginas no formato comum (os espaços com [ \t], que não passam da linha)."""
    # "12-10-1980: Cahaya Kita     0-3 Pardedetex" (1980/82: os jogos do Cahaya Kita)
    t = re.sub(r"(?m)^[ \t]*(\d{1,2})-[ \t]?(\d{1,2})-(\d{4}):[ \t]*(.*)$", lambda m: _d(m[1], m[2], m[3]) + "\n" + m[4], t)
    # "24-9-1996, Persikab-Pupuk Kaltim 3-0", "4-10-1996, Mastrans Bandung Raya-Mitra Surabaya 0-0 (4-2 on pen)"
    t = re.sub(r"(?m)^[ \t]*(\d{1,2})-(\d{1,2})-(\d{4}),[ \t]*(.+?)-(\S.*?)[ \t]+(\d+)-(\d+)[ \t]*(.*)$",
               lambda m: f"{_d(m[1], m[2], m[3])}\n{m[4]:<28} {m[6]}-{m[7]} {m[5]:<28}" +
                         (f" [{re.sub(r'[()]|on ', '', m[8]).strip()}]" if m[8].strip() else ""), t)
    # linha de data solta: "11/11/1990", "07/11/99", " 1-11-98", "31-1-99"
    t = re.sub(r"(?m)^[ \t]*(\d{1,2})[/-](\d{1,2})[/-](\d{2}|\d{4})[ \t]*$", lambda m: _d(m[1], m[2], m[3]), t)
    # "Pelita Jaya       vs Persib            1-0" e "BPD Jateng   vs Arseto   abd [abandoned at 1-0]" (1994/95)
    t = re.sub(rf"(?m)^({NOME})[ \t]+vs[ \t]+({NOME})[ \t]+(\d+)[ \t]*-[ \t]*(\d+)(.*)$",
               lambda m: f"{m[1]:<20} {m[3]}-{m[4]} {m[2]:<20}{m[5]}", t)
    t = re.sub(rf"(?m)^({NOME})[ \t]+vs[ \t]+({NOME})[ \t]+(awd|abd)(.*)$", lambda m: f"{m[1]:<20} {m[3]} {m[2]:<20}{m[4]}", t)
    return t


def _ano(mes: int, tp: str, virou: bool) -> int:
    ini, fim = anos(tp)
    if ini == fim:
        return ini
    mes_ini, mes_fim = JANELA.get(tp, (7, None))
    if mes < mes_ini or (virou and mes_fim is not None and mes <= mes_fim):
        return fim
    return ini


def trecho_liga(tp: str) -> list[str] | None:
    """As linhas da liga (edicoes.TRECHO), sem as linhas de índice com "|"."""
    if tp not in TRECHO:
        return None
    ini, n, fim = TRECHO[tp]
    linhas = texto(tp).split("\n")
    achou = [k for k, l in enumerate(linhas) if l.strip().startswith(ini) and "|" not in l]
    i = achou[n - 1]
    j = next(k for k in range(i + 1, len(linhas)) if linhas[k].strip().startswith(fim) and "|" not in linhas[k])
    return linhas[i:j]


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Bujang Nasril 75]", "[Tukijan 7pen, Faisal 19, 72; Isnar 12, 22]" -> ([(nome, minuto, tipo)...] do mandante,
    [...] do visitante); None quando não dá para separar os lados ou o autor é "Unknown"."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    if re.search(r"(?i)\bunknown\b|\?", s):
        return None
    # "58' Aji Santoso (pen), 60' Jacksen F. Tiago; 84' Budiman" (1996/97): o minuto antes do nome
    s = re.sub(r"(\d+)'\s*([A-Z][^,;]*?)\s*(\(pen\))?(?=\s*[,;]|$)",
               lambda m: f"{m.group(2)} {m.group(1)}{'pen' if m.group(3) else ''}", s)
    s = re.sub(r"\((\s*\d+'[^()]*)\)",
               lambda m: " " + re.sub(r"o\.g\.?", "og", m.group(1).replace("pen.", "pen")).replace("'", "").replace(";", ","), s)
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Ref|Sent|Red)\b|\bAtt\s*:", s)[0]
    s = re.sub(r"\s*\((?:[A-Za-z'][A-Za-z'.]{0,5})\)", "", s)
    s = re.sub(r"([A-Za-z'.])\s*,\s*(\d)", r"\1 \2", s)
    if not s.strip():
        return None
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            lados = re.split(r"\s+[-–]\s+", s)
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


def _cruzada_sem_cab(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """A tabela de confrontos sem a linha dos códigos ("PSMS   xxx 0-2 3-3 3-1 3-0 2-1", 1998/99): as colunas estão na
    ordem das linhas; "awd" é jogo dado (o placar na nota do fim da linha: "awd 3-0")."""
    linhas_t = []
    k = i
    while k < len(linhas):
        m = re.match(r"^(\S.*?)\s{2,}((?:(?:xxx|awd|\d+-\d+|-)\s+)*(?:xxx|awd|\d+-\d+|-))(\s{2,}.*)?$", linhas[k].rstrip())
        if not m or "xxx" not in m.group(2).split():
            break
        linhas_t.append((m.group(1).strip(), m.group(2).split(), (m.group(3) or "").strip()))
        k += 1
    jogos = []
    n = len(linhas_t)
    if n >= 3 and all(len(c) == n and c[a] == "xxx" for a, (_, c, _) in enumerate(linhas_t)):
        for a, (mand, cel, nota) in enumerate(linhas_t):
            for b, c in enumerate(cel):
                if a == b:
                    continue
                r = re.match(r"^(\d+)-(\d+)$", c)
                if c == "awd":
                    r = re.search(r"awd (\d+)-(\d+)", nota)
                if r:
                    jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": int(r.group(1)),
                                  "gv": int(r.group(2)), "awd": c == "awd", "sub19": False, "marca": c})
    return jogos, max(k, i + 1)


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas, jogos e tabelas de confrontos do trecho (sem trecho: o da liga, edicoes.TRECHO)."""
    linhas = trecho if trecho is not None else (trecho_liga(tp) or [])
    tabelas, jogos, cruzadas = [], [], []
    secao, data, bloco = "", None, ""
    estado = {"virou": False}

    def _data(s: str, titulo: bool = False) -> str | None:
        if "[" in s and "]" not in s:   # o colchete que continua na linha de baixo ("Round 2 [Jan 23, 2008 at ...", 2007)
            s = s + "]"
        md = mes_dia(s)
        if not md and titulo:   # a data no meio do colchete do título ("Final [Utama Senayan, Jakarta, Jul 23; ...]")
            m = re.search(r"\[[^\]]*?[ ,](jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? (\d{1,2})(?!\d)([^\]]*)\]",
                          s, flags=re.I)
            if m:
                md = mes_dia(f"[{m.group(1)} {m.group(2)}{m.group(3)}]")
        if not md:
            return None
        mes, dia, ano_escrito = md
        if ano_escrito is None and mes < JANELA.get(tp, (7, None))[0]:
            estado["virou"] = True
        return datetime.date(ano_escrito or _ano(mes, tp, estado["virou"]), mes, dia).isoformat()

    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        if re.match(r"^\S.*?\s{2,}xxx\s", linha) or re.match(r"^\S.*?\s{2,}(\d+-\d+|-|awd)\s+xxx\s", linha):
            jj, fim = _cruzada_sem_cab(linhas, i - 1)
            if jj:
                cruzadas.append([dict(j, titulo=f"{secao} (tabela de confrontos)") for j in jj])
                i = fim
                continue
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1 or
                            tabelas[-1].get("_linha") == i - 2 and re.fullmatch(r"[\s-]*", linhas[i - 2]))
        tsp = TABELA_SEM_POS.match(linha) if logo else None
        if tsp:
            g = [int(x) for x in tsp.groups()[1:8]]
            tabelas.append({"secao": secao, "bloco": bloco, "pos": tabelas[-1]["pos"], "nome": tsp.group(1).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6],
                            "obs": tsp.group(9).strip(), "fora": False, "_linha": i, "empatado": True})
            continue
        linha_t = linha
        if re.match(r"^\s*(\d+|-)\.", linha):   # a nota entre colchetes no nome ("Pupuk Kaltim [PKT] (Bontang)", 2001)
            nums = re.search(r"\s\d+\s+\d+\s+\d+", linha)
            if nums:
                linha_t = re.sub(r"\s*\[[^\]]*\]", "", linha[:nums.start()]) + linha[nums.start():]
        t = TABELA.match(re.sub(r"(\s\d+)\((\d+)\)", r"\1 ", linha_t))   # 1986/87: "4(0)" -> "4"
        if t:
            fora_ = re.search(r"\s\d+\((\d+)\)", linha)
            tabelas.append({"secao": secao, "bloco": bloco, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": t.group(2).strip(),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                            "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": int(t.group(9)),
                            "obs": t.group(10).strip(), "fora": False, "_linha": i,
                            "empates_fora": int(fora_.group(1)) if fora_ else None})
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                jogos.append({"secao": secao, "bloco": bloco, "fora": False, "data": _data(txt) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": None})
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till|team)\b", linha):
            j = None
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by|the|score|att)\b", n)
                     for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(5)) or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not mes_dia(prox) and not SEM_DATA.match(prox) and \
                    not re.match(r"(?i)^\[(ref|att|line|pelita|persebaya|psm|ps[a-z]*:)", prox):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            obs = j.group(5).strip()
            awd = bool(re.search(r"(?i)\bawarded\b", aut + " " + obs))
            gm, gv = int(j.group(2)), int(j.group(3))
            campo = None
            dado = re.search(r"(?i)awarded (\d+)\s*-\s*(\d+)", aut + " " + obs)
            if dado and (int(dado.group(1)), int(dado.group(2))) != (gm, gv):
                campo, gm, gv = (gm, gv), int(dado.group(1)), int(dado.group(2))
            jogos.append({"secao": secao, "bloco": bloco, "fora": False, "data": d, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": "" if awd else aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo})
            continue
        titulo = bool(re.match(r"(?i)^(round|week|semi|final|third|grand|championship|quarter|first leg|second leg)", s))
        d = _data(s, titulo)
        if d and (s.startswith("[") or titulo):
            data = d
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at)", cab):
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
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data = None
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at)", s):
                bloco = s
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": cruzadas}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"], x["pontos"],
              "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["obs"][:30], "|",
              x["autores"][:50])
    for c in p["cruzadas"]:
        print("C", c[0]["titulo"], len(c))
