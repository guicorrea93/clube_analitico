"""Leitor da FACT (Fiji FA Cup Tournament) nas páginas de temporada da RSSSF (data/coleta/fij-copa/rsssf/).

Cada página traz a seção da FACT ("Fiji Bitter FACT 2005", "FACT 2019"): jogos dos grupos com data ("[May 5]" ou
"Round 1 [Jun 9]"), as tabelas dos grupos ("Pool 1", "Group A") e o mata-mata ("Semifinals", "Third Place Match",
"Final"). O leitor devolve, por ano, os jogos e as tabelas publicadas; os nomes passam por clube() da fij-1.

Jogos sem placar: "A bt B" / "A lt B" (só o vencedor) viram vitória sem placar ("vit_m"/"vit_v"), com a observação; "A drw B" vira empate sem
placar ("emp"); "A - B" e "A unk B" (resultado desconhecido) e "A bye B" (folga) ficam de fora (os dois primeiros vão para
a lista de sem_resultado, no relatório). 1993 e 1994 não têm seção da FACT que valha (ver edicoes.py): a final vem da lista
de campeões (fijicuphist).
"""
from __future__ import annotations

import importlib.util
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402

AQUI = Path(__file__).resolve().parent
RSSSF = AQUI.parent.parent / "data" / "coleta" / "fij-copa" / "rsssf"
_spec = importlib.util.spec_from_file_location("clubes_fij", AQUI.parent / "fij-1" / "clubes_fij.py")
clubes_fij = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_fij)
CLUBES = clubes_fij.CLUBES

GR, SF, T3, FI = "Fase de grupos", "Semifinal", "Disputa do 3º lugar", "Final"
FASES = [GR, SF, T3, FI]
MESES = {m: k for k, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
ERROS = {"Nvua": "Navua", "Suwa": "Suva", "Drekati": "Dreketi", "Rew": "Rewa", "Nadi?": "Nadi"}   # grafias erradas da RSSSF

TITULO = re.compile(r"^(\d{4} )?(Fiji Bitter )?(Fiji )?FACT\b")
FIM = re.compile(r"(Battle of|Battle Of|BATTLE|Inter.?[Dd]istrict|IDC|National Club|Champions vs|Champion versus|"
                 r"Champions versus|Fiji Games|Pacific|Club Franchise|Premier|Fiji Cup|Senior League|Senior Division|Vodafone|"
                 r"Digicel|About this document|^\d{4}$|list of champions|Women|Futsal|Island Zone|Vanua|Viti)")
FASE_INICIAL = {1996: FI}   # 1996: a seção só tem a final, sem título


def pagina(ano: int) -> str:
    return f"fiji{ano % 100:02d}" if ano < 2010 else f"fiji{ano}"


def texto(arq: Path) -> list[str]:
    t = arq.read_bytes().decode("latin-1")
    t = re.sub(r"<[^>]+>", "", t)
    for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&nbsp;", " "), ("&ouml;", "ö"), ("&quot;", '"')):
        t = t.replace(a, b)
    return [l.expandtabs(8).rstrip() for l in t.replace("\r", "").split("\n")]


def secao(ano: int) -> list[tuple[int, str]]:
    """(número da linha, linha) das partes da página que são da FACT."""
    out, dentro = [], False
    for i, l in enumerate(texto(RSSSF / f"{pagina(ano)}.html")):
        s = l.strip()
        if not dentro and TITULO.search(s):
            dentro = True
        elif dentro and s and FIM.search(s) and not TITULO.search(s):
            dentro = False
        if dentro:
            out.append((i + 1, l))
    return out


def clube(nome: str, ano: int) -> str:
    n = ERROS.get(nome, nome)
    c = clubes_fij.clube(n, ano)
    assert c, (ano, nome)
    return c


@dataclass
class Jogo:
    ano: int
    linha: int
    fase: str
    data: str | None
    rodada: int | None
    nome_m: str
    nome_v: str
    res: str                    # "2-1", "bt", "lt", "drw", "awd", "abd"
    nota: str = ""
    gols_texto: str = ""
    data_aprox: bool = False
    mandante: str = ""
    visitante: str = ""
    grupo: str = ""
    gm: int | None = None
    gv: int | None = None
    pen_m: int | None = None
    pen_v: int | None = None
    aet: bool = False
    especial: str = ""          # "" / wo / emp / awd
    vencedor: str | None = None  # quem passa / ganha os pontos
    obs: list[str] = field(default_factory=list)


@dataclass
class Tabela:
    ano: int
    grupo: str
    linhas: list[dict]


_DATA = re.compile(r"\[(?:[A-Z][a-z]{2},? )?(" + "|".join(MESES) + r")[a-z]*\.? (\d{1,2})(\?)?(?:, (\d{4}))?(?=[\],;])")
_JOGO = re.compile(r"^(?P<a>[A-Z][A-Za-z' ]*?[A-Za-z?])\s+(?P<r>\d{1,2}\s*-\s*\d{1,2}|bt|lt|drw|awd|abd|unk|bye|-)\s+"
                   r"(?P<b>[A-Z][A-Za-z' ]*?[A-Za-z?])(?:\s{2,}(?P<n>\S.*?)|\s*(?P<n2>[\[(].*?))?\s*$")
_TAB = re.compile(r"^\s*(\d{1,2})\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)(.*)$")
_GRUPO = re.compile(r"^(?:Pool|Group)\s+([A-Z0-9])\b")


def ler(ano: int) -> tuple[list[Jogo], list[Tabela], list[str]]:
    """Jogos, tabelas e jogos sem resultado ("A - B", "A unk B") da FACT do ano."""
    jogos: list[Jogo] = []
    tabelas: list[Tabela] = []
    sem_res: list[str] = []
    fase, data, aprox, rodada, grupo = FASE_INICIAL.get(ano, GR), None, False, None, ""
    nota_data = ""   # a nota do intervalo de datas (D-228; RC5-226)
    tab: Tabela | None = None
    ult: Jogo | None = None
    linhas = secao(ano)
    k = 0
    while k < len(linhas):
        n, l = linhas[k]
        k += 1
        s = l.strip()
        if not s:
            tab = None
            continue
        if (mt := _TAB.match(l)):
            if tab is None:
                tab = Tabela(ano, grupo, [])
                tabelas.append(tab)
            tab.linhas.append({"pos": int(mt[1]), "nome": mt[2].strip(), "j": int(mt[3]), "v": int(mt[4]), "e": int(mt[5]),
                               "d": int(mt[6]), "gp": int(mt[7]), "gc": int(mt[8]), "pts": int(mt[9]), "obs": mt[10].strip()})
            continue
        if re.match(r"^[-\s]+$", s):
            continue
        tab = None
        if (mg := _GRUPO.match(s)):
            grupo, fase = mg[1], GR
            continue
        if re.match(r"^(Group Stage|Round \d|Tables|Final Tables|Table:)", s):
            fase = GR
            mr = re.match(r"^Round (\d+)", s)
            rodada = int(mr[1]) if mr else rodada
        elif re.match(r"^(Semifinals?|Playoffs)\b", s):
            fase, rodada = SF, None
        elif re.match(r"^Third [Pp]lace", s):
            fase, rodada = T3, None
        elif re.match(r"^Final\b(?! Tables)", s):
            fase, rodada = FI, None
        # intervalo ("[May 24-28]", 2001): sem data, com a nota (D-228; revisão de 26/12/2026, RC5-226)
        if not _JOGO.match(s) and (iv := rsssf_oce.intervalo_colchete(s)):
            data, aprox, nota_data = None, False, iv[1]
            continue
        if (md := _DATA.search(s)) and not _JOGO.match(s):
            data = f"{int(md[4]) if md[4] else ano:04d}-{MESES[md[1]]:02d}-{int(md[2]):02d}"
            aprox, nota_data = bool(md[3]), ""
            continue
        if s.startswith("[") and ult is not None:
            if re.match(r"^\[[A-Z][a-z]+:", s):   # escalação ("[Labasa: Shamal Kumar, ...") até fechar o colchete
                while "]" not in s and k < len(linhas):
                    s = linhas[k][1].strip()
                    k += 1
            elif re.search(r"awarded|walked|abandon", s, re.I):
                ult.nota = (ult.nota + " " + s.strip("[] ")).strip()
            else:
                ult.gols_texto = (ult.gols_texto + " " + s.strip("[] ")).strip()
            continue
        mj = _JOGO.match(s)
        if not mj:
            continue
        nota = (mj["n"] or mj["n2"] or "").strip()
        if ult is not None and ult.nota.count("[") > ult.nota.count("]") and nota.endswith("]") and "[" not in nota:
            ult.nota = ult.nota + " " + nota   # fim da nota do jogo de cima, na linha deste ("... abandoned at 1-0" + "after brawl ...]")
            nota = ""
        while nota.count("[") > nota.count("]") and k < len(linhas) and not _JOGO.match(linhas[k][1].strip()) \
                and linhas[k][1].strip():
            nota = nota + " " + linhas[k][1].strip()
            k += 1
        r = re.sub(r"\s", "", mj["r"])
        if r == "bye":
            continue
        if r in ("-", "unk"):
            sem_res.append(f"{ano}: {mj['a']} x {mj['b']} ({fase.lower()}{', ' + data if data else ''})")
            continue
        ult = Jogo(ano, n, fase, data, rodada if fase == GR else None, mj["a"], mj["b"], r, nota, data_aprox=aprox)
        if data is None and nota_data:
            ult.obs.append(nota_data)
        jogos.append(ult)
    return jogos, tabelas, sem_res


def lista_campeoes() -> dict[int, dict]:
    """fijicuphist, seção FACT: ano -> {m, v, gm, gv, aet, pen_m, pen_v, nota} (a final como a lista escreve)."""
    out, dentro = {}, False
    for l in texto(RSSSF / "fijicuphist.html"):
        s = l.strip()
        if s.startswith("FACT (FA Cup"):
            dentro = True
            continue
        if dentro and s.startswith("Number of Wins"):
            break
        m = re.match(r"^(\d{4})\s+(\S.*?)\s+(\d+)-(\d+)\s+(\S.*?)(?:\s+\[(.*)\])?\s*$", s) if dentro else None
        if m:
            pen = re.search(r"(\d+)-(\d+) pen", m[6] or "")
            out[int(m[1])] = {"m": m[2], "v": m[5], "gm": int(m[3]), "gv": int(m[4]), "aet": "aet" in (m[6] or ""),
                              "pen_m": int(pen[1]) if pen else None, "pen_v": int(pen[2]) if pen else None, "nota": m[6] or ""}
    return out


def wikipedia_finais() -> dict[int, dict]:
    """Primeira tabela do artigo "Fiji FA Cup Tournament" (as finais): ano -> {sede, campeao, vice, placar}."""
    arq = AQUI.parent.parent / "data" / "coleta" / "fij-copa" / "wikipedia" / "fact.wiki"
    out = {}
    for l in arq.read_text(encoding="utf-8").splitlines():
        if l.startswith("|}") and out:
            break   # só a primeira tabela (as de baixo são de outras divisões)
        m = re.match(r"^\|\s*(?:\[\[[^|\]]*\|)?(\d{4})(?:\]\])?\s*\|\|(.*)$", l)
        if not m:
            continue
        cel = [re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c).strip() for c in m[2].split("||")]
        cel = [re.sub(r"\s+F\.?C\.?$", "", c) for c in cel]
        if len(cel) >= 4 and cel[1] != "-":
            out[int(m[1])] = {"sede": cel[0], "campeao": cel[1], "vice": cel[2], "placar": cel[3]}
    return out
