"""Lê as páginas da NSL no ozfootball.net (data/coleta/aus-1/ozfootball/; baixar_ozfootball.py). Fonte aceita pelo
Guilherme na D-124 (AUS1-D1): os jogos que faltam de 1984 a 1993/94 (e de 1994/95 e 1995/96: estendida pelo Guilherme
em 24/12/2026), as datas que o pacote não tem e os artilheiros (D-75), só onde fecha com a RSSSF. O leitor parte do da
revisão (revisao/AUS1/oz.py).

- jogos(tp): a página "<ano>NSLResults.html" (1977 a 1993/94), na ordem dela: [{data, mandante, visitante, gm, gv, pm, pv,
  prorrogacao, secao, rodada, publico, estadio, notas, gols_m, gols_v}]; os nomes como o ozfootball escreve; 1994/95 e
  1995/96 (JOGOS_RODADAS) das páginas RoundNN.html, no mesmo formato, com nota_data ("data entre ...": a rodada de vários
  dias sem o dia do jogo, D-228); o bloco de jogo copiado duas vezes na página (1984, 3 jogos) fica uma vez só;
- rodadas(tp): as páginas RoundNN.html e Playoff.html (1996/97 a 2001/02): [{data, mandante, visitante, gm, gv, pagina,
  rodada, publico}];
- tabela(tp): a página "<ano>NSLTable.html" (ou ALTable.html): [{grupo, pos, nome, j, v, e, d, gp, gc, pts}];
- artilheiros(tp): o 1º da lista de artilheiros (Goalscorers.html ou TopScore.html): [(gols, jogador, clube)].
Uso: python coleta/aus-1/ozfootball.py <temporada>
"""
from __future__ import annotations

import html
import re
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from explicacoes import CONSERTA_OZ  # noqa: E402

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "aus-1" / "ozfootball"
MESES = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September",
                                     "October", "November", "December"], 1)}
SEM_DATA = "SEM DATA"   # marca posta por CONSERTA_OZ no jogo que o ozfootball dá sem a linha da data
# o ano pode vir errado ("Sunday May 14 189", 1989): ano_certo() tira da temporada
DATA = re.compile(r"^(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday),?\s+(\w+)\s+(\d{1,2}),?\s+(\d{2,5})$")


def ano_certo(ano: int, mes: int, tp: str) -> int:
    """O ano escrito, quando cabe na temporada; senão, o da temporada pelo mês (as de dois anos começam em julho ou depois)."""
    ini = int(tp[:4])
    fim = ini + 1 if "/" in tp else ini
    if ano in (ini, fim):
        return ano
    return ini if ini == fim or mes >= 7 else fim
NOTA = re.compile(r"(?i)awarded|amended|won|after extra time|abandoned|moved to|ordered|advance|medal|^points|replay|postponed|"
                  r"eliminated|aggregate|penalties|forfeit|annulled|programme")
PLACAR = re.compile(r"^(\d+)(?:\s*\((\d+)\))?$")
NUM = {w: i for i, w in enumerate("One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen "
                                  "Sixteen Seventeen Eighteen Nineteen Twenty".split(), 1)}


def pasta(tp: str) -> str:
    """"1984" -> "1984"; "1989/90" -> "8990"; "1999/00" -> "19992000"."""
    if "/" not in tp:
        return tp
    a = int(tp[:4])
    return f"{a}{a + 1}" if a >= 1999 else f"{a % 100:02d}{(a + 1) % 100:02d}"


def _arq(tp: str, nome: str) -> Path:
    p = pasta(tp)
    pre = p if "/" not in tp else (f"19{p}" if len(p) == 4 else "")
    return PASTA / f"ark_NSL_{p}_{pre}{nome}.html"


def texto(arq: Path) -> list[str]:
    if not arq.exists():
        return []
    s = arq.read_bytes().decode("latin-1")
    s = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", "", s)
    s = re.sub(r"(?i)<br\s*/?>|</tr>|</p>|</td>|</th>|</h\d>|</div>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s)).replace("\xa0", " ")
    return [x.strip() for x in s.split("\n") if x.strip()]


# erros de digitação do ozfootball nos nomes (um jogo cada; a tabela da mesma página tem o nome certo)
GRAFIA = {"Brusnwick Juventus": "Brunswick Juventus", "Brunswich Juventus": "Brunswick Juventus",
          "Brusnwick Pumas": "Brunswick Pumas", "Footcray JUST": "Footscray JUST", "Footscry JUST": "Footscray JUST",
          "Newcastle Rosebud": "Newcastle Rosebud United", "Sunchine George Cross": "Sunshine George Cross",
          "West Adelaie Hellas": "West Adelaide Hellas", "Newcastke Breakers": "Newcastle Breakers",
          "Nwcastle Breakers": "Newcastle Breakers", "Marconi Farifield": "Marconi Fairfield",
          "Brisbne Strikers": "Brisbane Strikers",
          # 1993/94, rodada 8: "Heidelberg United 0-3 West Adelaide Pumas"; a tabela tem o "West Adelaide Sharks"
          "West Adelaide Pumas": "West Adelaide Sharks"}


def limpa(n: str) -> str:
    n = re.sub(r"(/B>|Cautions?:.*|ASDET$)", "", n).strip()
    return GRAFIA.get(n, n)


def _composto(w: str) -> int | None:
    """"TwentyOne", "Twenty-One" e "Twenty One" -> 21 ("Round Twenty Three", 1990/91: antes ficava na rodada 22)."""
    m = re.match(r"^Twenty[- ]?(\w+)$", w)
    return 20 + NUM[m.group(1)] if m and m.group(1) in NUM else NUM.get(w)


def eh_data(y: str) -> bool:
    return bool(DATA.match(y)) or y == SEM_DATA


def _consertado(tp: str, L: list[str]) -> list[str]:
    """As linhas da página com os consertos de explicacoes.CONSERTA_OZ (erros de digitação do ozfootball, com a prova)."""
    t = "\n".join(L)
    for (ano, _), (antes, depois, _motivo) in CONSERTA_OZ.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t.split("\n")


def jogos(tp: str) -> list[dict]:
    if tp in JOGOS_RODADAS:
        return _jogos_9495(tp) if tp == "1994/95" else _jogos_9596(tp)
    L = _consertado(tp, texto(_arq(tp, "NSLResults")))
    out, secao = [], ""
    i = 0
    while i < len(L):
        x = L[i]
        if re.match(r"^(Round \w+([ -]\w+)?|.*Final.*|.*Semi.*|Elimination.*|Qualifying.*|Playoff.*)$", x) and len(x) < 60 \
                and not eh_data(x) and i + 1 < len(L) and eh_data(L[i + 1]):
            secao = x
        m = DATA.match(x)
        if x != SEM_DATA and (not m or m.group(1) not in MESES):
            i += 1
            continue
        d = date(ano_certo(int(m.group(3)), MESES[m.group(1)], tp), MESES[m.group(1)], int(m.group(2))).isoformat() if m \
            else None
        j = i + 1
        cab = {"Venue": L[j] if m and j < len(L) and not re.match(r"^(Referee|Attendance)", L[j]) else ""}
        while m and j < len(L) and (j == i + 1 or re.match(r"^(Referee|Attendance|Venue)", L[j])) and not eh_data(L[j]):
            k = L[j].split(":", 1)
            if len(k) == 2 and k[0] in ("Referee", "Attendance"):
                cab[k[0]] = k[1].strip()
            j += 1
        notas = []
        while j < len(L) and NOTA.search(L[j]):
            notas.append(L[j])
            j += 1
        mand = limpa(L[j]) if j < len(L) else ""
        k = j + 1
        while k + 2 < len(L) and not (PLACAR.match(L[k]) and L[k + 1] == "-" and PLACAR.match(L[k + 2])):
            if eh_data(L[k]):
                break
            k += 1
        if k + 2 >= len(L) or eh_data(L[k]):
            i += 1
            continue
        a, b = PLACAR.match(L[k]), PLACAR.match(L[k + 2])
        kv = k + 3
        while kv < len(L) and NOTA.search(L[kv]):
            notas.append(L[kv])
            kv += 1
        vis = limpa(L[kv]) if kv < len(L) else ""
        fim = kv + 1
        while fim < len(L) and not eh_data(L[fim]) and not re.match(r"^Round \w+([ -]\w+)?$", L[fim]) \
                and not (re.search(r"Final|Semi|Elimination|Qualifying|Playoff", L[fim]) and len(L[fim]) < 60
                         and fim + 1 < len(L) and eh_data(L[fim + 1])):
            fim += 1
        gl = lambda bl: " ".join(y for y in bl if re.match(r"^Goals?:", y))
        pub = re.match(r"([\d,]+)", cab.get("Attendance", "").replace(" ", ""))
        out.append({"data": d, "mandante": mand, "visitante": vis, "gm": int(a.group(1)), "gv": int(b.group(1)),
                    "pm": int(a.group(2)) if a.group(2) else None, "pv": int(b.group(2)) if b.group(2) else None,
                    "prorrogacao": any(re.search(r"(?i)extra time", n) for n in notas), "secao": secao,
                    "rodada": _composto(secao[6:]) if secao.startswith("Round ") else None,
                    "publico": int(pub.group(1).replace(",", "")) if pub and pub.group(1).replace(",", "") else None,
                    "estadio": cab.get("Venue", ""), "arbitro": cab.get("Referee"), "notas": " | ".join(notas),
                    "gols_m": gl(L[j:k]), "gols_v": gl(L[kv:fim])})
        i = k + 3
    # o mesmo bloco de jogo copiado duas vezes na página (mesmo dia, clubes, placar, árbitro, público e autores): fica um
    # (pendências de fonte, 25/12/2026). Só em 1984: Brisbane Lions 1-1 Sydney Olympic (rodada 2) e Preston 1-2 Canberra e
    # St George 1-2 Brisbane City (rodada 8); sem as cópias, 336 jogos (28 por clube) e a tabela fecha com a da RSSSF
    vistos, unicos = set(), []
    for x in out:
        chave = (x["data"], x["mandante"], x["visitante"], x["gm"], x["gv"], x["arbitro"], x["publico"], x["gols_m"], x["gols_v"])
        if chave in vistos and x["secao"].startswith("Round"):
            continue
        vistos.add(chave)
        unicos.append(x)
    return unicos


def gols(txt: str) -> list[tuple[str, int | None, str]] | None:
    """"Goals: Farina 23, 53, Brockbank 28, Jones 75 pen" -> [(Farina, 23, normal), (Farina, 53, normal), ...];
    "Goal: Barnes 90 Own Goal" -> [(Barnes, 90, contra)]. None quando não dá para ler."""
    s = re.sub(r"^Goals?:\s*", "", txt.strip())
    if not s:
        return []
    saida, nome = [], None
    for parte in [p.strip() for p in re.split(r",\s*", s) if p.strip()]:
        m = re.match(r"^(?:([A-Za-z'][A-Za-z' .-]*?)\s+)?(\d+)(?:\s*\+\s*(\d+))?\s*(pen|Own Goal|og)?\.?$", parte, re.I)
        if not m or (not m.group(1) and nome is None):
            return None
        nome = (m.group(1) or nome).strip()
        tipo = "contra" if m.group(4) and m.group(4).lower() in ("own goal", "og") else "penalti" if m.group(4) else "normal"
        saida.append((nome, int(m.group(2)) + int(m.group(3) or 0), tipo))
    return saida


def rodadas(tp: str) -> list[dict]:
    """As rodadas e a fase final de 1996/97 a 2003/04 (2002/03 com o grupo do título, PRoundNN), com os autores (gols_m, gols_v) do mesmo jogo lido como em 1995/96
    (pendências de fonte de 25/12/2026: a página tem a lista de gols de cada lado)."""
    com_gols = {(x["data"], x["mandante"], x["visitante"], x["gm"], x["gv"]): x
                for x in _jogos_9596(tp) + _jogos_9596(tp, "PRound*") + _jogos_9596(tp, "Playoff*")}
    return [dict(x, gols_m=com_gols.get((x["data"], x["mandante"], x["visitante"], x["gm"], x["gv"]), {}).get("gols_m", ""),
                 gols_v=com_gols.get((x["data"], x["mandante"], x["visitante"], x["gm"], x["gv"]), {}).get("gols_v", ""))
            for x in _rodadas(tp)]


def _rodadas(tp: str) -> list[dict]:
    out = []
    for f in sorted(PASTA.glob(f"ark_NSL_{pasta(tp)}_*.html")):
        pag = f.stem[len(f"ark_NSL_{pasta(tp)}_"):]
        if not re.match(r"P?Round\d+|Playoff", pag):   # PRoundNN: o grupo do título de 2002/03
            continue
        L = texto(f)
        i = 0
        while i < len(L):
            m = re.match(r"^Played\s*\((\d{1,2})/(\d{1,2})/(\d{4})\)", L[i])
            if not m:
                i += 1
                continue
            d = date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()
            j = i + 1
            pub = None
            while j < len(L) and re.match(r"^(Referee|Crowd)", L[j]):
                c = re.search(r"Crowd\s*:\s*([\d,]+)", L[j])
                pub = c.group(1) if c else pub
                j += 1
            while j < len(L) and NOTA.search(L[j]):
                j += 1
            mand = limpa(L[j]) if j < len(L) else ""
            k = j + 1
            while k + 2 < len(L) and not (PLACAR.match(L[k]) and L[k + 1] == "-" and PLACAR.match(L[k + 2])):
                if L[k].startswith("Played"):
                    break
                k += 1
            if k + 2 >= len(L) or L[k].startswith("Played"):
                i += 1
                continue
            out.append({"data": d, "mandante": mand, "visitante": limpa(L[k + 3]) if k + 3 < len(L) else "",
                        "gm": int(PLACAR.match(L[k]).group(1)), "gv": int(PLACAR.match(L[k + 2]).group(1)), "pagina": pag,
                        "rodada": int(pag[5:]) if pag.startswith("Round") else None,
                        "publico": int(pub.replace(",", "")) if pub else None})
            i = k + 3
    return out


# 1994/95 e 1995/96 (D-124, estendida pelo Guilherme em 24/12/2026): a fase regular sai das páginas de rodada
# (RoundNN.html), que não têm a página de resultados de 1977 a 1993/94
JOGOS_RODADAS = {"1994/95", "1995/96"}


def _gols_txt(partes: list[str]) -> str:
    """Os autores escritos de vários jeitos ("Kelic 73, 86", "Lowe 62pk", "Tobin 45 pk", "Markovac 25' Zdrilic 51'",
    "Wade 56 68 pen 72", "Della Rocca og 15", "Mark 'who else' Viduka 54", 'Andrew "Messerschmidt" Marth 36') no formato
    que gols() lê ("Goals: Kelic 73, 86, Lowe 62 pen"); vazio quando não tem. O minuto que a página não sabe ("??",
    "a<45") fica como está e o jogo fica sem os autores (gols() não lê)."""
    s = re.sub(r"\s+", " ", ", ".join(p.strip().rstrip(",").strip() for p in partes if p.strip().rstrip(",").strip()))
    s = re.sub(r"(\d)\s*'", r"\1", s)                      # o minuto com apóstrofo ("25'")
    s = re.sub(r"\s'[^',]+'\s", " ", s)                     # o apelido entre aspas ("Mark 'who else' Viduka")
    s = re.sub(r'\s"[^",]+"\s', " ", s)                     # e entre aspas duplas ('Joe "Spitfire" Spiteri')
    s = re.sub(r"(?i)\bo\.?g\.?\s+(\d+)", r"\1 og", s)      # "og 15" -> "15 og"
    s = re.sub(r"(?i)(\d)\s*(?:pk|pen)\b\.?", r"\1 pen", s)
    s = re.sub(r"(?i)(\d)\s*o\.?g\.?(?=\W|$)", r"\1 og", s)
    s = re.sub(r"(\d(?: pen| og)?)\s+(?!Own\b)(?=[A-Z0-9])", r"\1, ", s)   # a vírgula que falta entre dois autores/minutos
    return f"Goals: {s}" if s else ""


def _jogo(d, mand, vis, gm, gv, rodada, pm=None, pv=None, publico=None, notas="", gols_m="", gols_v="", nota_data=""):
    return {"data": d, "mandante": limpa(mand), "visitante": limpa(vis), "gm": gm, "gv": gv, "pm": pm, "pv": pv,
            "prorrogacao": False, "secao": f"Round {rodada}", "rodada": rodada, "publico": publico, "estadio": "",
            "arbitro": None, "notas": notas, "gols_m": gols_m, "gols_v": gols_v, "nota_data": nota_data}


PLACAR_9495 = re.compile(r"^(\S[^\t]*?)\s*\t\s*(\d+)\s*-\s*\t\s*(\S[^\t]*?)\s*\t\s*(\d+)\s*$")
JOGADO_9495 = re.compile(r"(?i)^\(?played\s+(\d{1,2})/(\d{1,2})/(\d{4})\)?$")


def _dias_9495(cab: str, tp: str) -> tuple[str, str] | None:
    """O 1º e o último dia do cabeçalho da rodada: "(games played 28-30/10)", "(games played 30/12-2/1)",
    "(games played 31/3-2/4/1995)", "(games played 09/04/1995)", "22/10/1994 & 23/10/1994"."""
    m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})\s*&\s*(\d{1,2})/(\d{1,2})/(\d{4})", cab)
    if m:
        return (date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat(),
                date(int(m.group(6)), int(m.group(5)), int(m.group(4))).isoformat())
    m = re.search(r"games played\s+(\d{1,2})(?:/(\d{1,2}))?(?:-(\d{1,2}))?/(\d{1,2})(?:/\d{4})?\)", cab)
    if not m:
        return None
    d1, m1, d2, m2 = int(m.group(1)), int(m.group(2) or m.group(4)), int(m.group(3) or m.group(1)), int(m.group(4))
    ini = int(tp[:4])
    return (date(ini if m1 >= 7 else ini + 1, m1, d1).isoformat(), date(ini if m2 >= 7 else ini + 1, m2, d2).isoformat())


def _jogos_9495(tp: str) -> list[dict]:
    """1994/95: as linhas "Mandante <tab> 2 <tab> - <tab> Visitante <tab> 0"; embaixo, entre parênteses, os autores (à
    esquerda os do mandante, depois das tabulações os do visitante) e "(X win 4-3 on penalties)" (o empate ia para os
    pênaltis). O dia só vem no jogo adiado ("played 22/2/1995"); nos outros, o cabeçalho dá os dias da rodada."""
    out = []
    for f in sorted(PASTA.glob(f"ark_NSL_{pasta(tp)}_Round*.html")):
        rod = int(re.search(r"Round(\d+)", f.stem).group(1))
        s = f.read_bytes().decode("latin-1")
        # só as tags de verdade: os autores têm "<" no minuto ("Luke Casserly a<45")
        s = html.unescape(re.sub(r"</?[A-Za-z][^<>]*>", "", s)).replace("\xa0", " ").replace("\r", "")
        L = [x.rstrip() for x in s.split("\n")]
        dias = next((d for d in (_dias_9495(x, tp) for x in [y for y in L if y.strip()][:6]) if d), None)
        assert dias, f.name
        jogado = None
        i = 0
        while i < len(L):
            mj = JOGADO_9495.match(L[i].strip())
            if mj:
                jogado = date(int(mj.group(3)), int(mj.group(2)), int(mj.group(1))).isoformat()
                i += 1
                continue
            m = PLACAR_9495.match(L[i])
            if not m:
                i += 1
                continue
            gm_, gv_, pen, notas = [], [], None, []
            j = i + 1
            while j < len(L) and (not L[j].strip() or L[j].strip().startswith("(")) and not JOGADO_9495.match(L[j].strip()):
                for g in re.finditer(r"\(([^()]*)\)", L[j]):
                    t = g.group(1).strip()
                    if re.search(r"(?i)penalt", t):
                        pen = t
                        notas.append(t)
                    else:
                        (gm_ if g.start() == 0 else gv_).append(t)
                j += 1
            gm, gv = int(m.group(2)), int(m.group(4))
            pm = pv = None
            if pen:
                mp = re.match(r"(?i)^(.+?)\s+wins?\s+(\d+)\s*-\s*(\d+)\s+on penalties$", pen)
                assert mp and gm == gv, (f.name, pen)
                lado = _lado_pen(mp.group(1), limpa(m.group(1)), limpa(m.group(3)), tp, rod)
                a, b = max(int(mp.group(2)), int(mp.group(3))), min(int(mp.group(2)), int(mp.group(3)))
                pm, pv = (a, b) if lado == "m" else (b, a)
            x = _jogo(jogado or dias[0], m.group(1), m.group(3), gm, gv, rod, pm=pm, pv=pv, notas=" | ".join(notas),
                      gols_m=_gols_txt(gm_), gols_v=_gols_txt(gv_))
            if not jogado and dias[0] != dias[1]:
                x["_dias"] = dias
            out.append(x)
            jogado = None
            i = j
    # sem o dia do jogo: o 1º dia da rodada em que nenhum dos dois clubes tem outro jogo com o dia dado (rodada 10, 23 a
    # 27/12/1994: o Melbourne Knights e o South Melbourne jogaram em 23/12 o jogo adiantado da rodada 13)
    certo = {(c, x["data"]) for x in out if "_dias" not in x for c in (x["mandante"], x["visitante"])}
    for x in out:
        dias = x.pop("_dias", None)
        if not dias:
            continue
        d1, d2 = date.fromisoformat(dias[0]), date.fromisoformat(dias[1])
        livres = [(d1 + timedelta(n)).isoformat() for n in range((d2 - d1).days + 1)]
        livres = [d for d in livres if not ({(x["mandante"], d), (x["visitante"], d)} & certo)] or [dias[0]]
        # D-228 (25/12/2026): o jogo fica sem data no pacote (o importar.py tira a data de quem tem "data entre ..."); o
        # 1º dia livre fica só por dentro, para a ordem e o casamento com a RSSSF
        x["data"] = livres[0]
        x["nota_data"] = (f"data entre {entre(livres[0], dias[1])} (a página dá só o intervalo" +
                          ("" if livres[0] == dias[0] else f" de {entre(dias[0], dias[1]).replace(' e ', ' a ')}; em {dias[0][8:]}/"
                                                           f"{dias[0][5:7]} o clube jogou outro jogo, com o dia dado") + ")")
    return out


def entre(d1: str, d2: str) -> str:
    """Dois dias ISO -> o texto da nota "data entre ..." (D-228): "22 e 23/10"; "30/12 e 02/01" se o mês muda."""
    if d1[5:7] == d2[5:7]:
        return f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}"
    return f"{d1[8:]}/{d1[5:7]} e {d2[8:]}/{d2[5:7]}"


def _lado_pen(quem: str, mand: str, vis: str, tp: str, rod: int) -> str:
    """"m" ou "v": quem venceu nos pênaltis ("Knights" -> Melbourne Knights); o nome tem de servir a um lado só."""
    q = quem.lower().replace("-", " ")
    lados = [l for l, n in (("m", mand), ("v", vis)) if q in n.lower().replace("-", " ")]
    assert len(lados) == 1, (tp, rod, quem, mand, vis)
    return lados[0]


def _jogos_9596(tp: str, paginas: str = "Round*") -> list[dict]:
    """1995/96: como as rodadas de 1996/97 em diante ("Played (8/03/1996), estádio", árbitro e público, o mandante, a
    escalação e "Goals : ...", o placar em três linhas, o visitante, a escalação e "Goals : ..."), com os autores. Com
    paginas="Playoff*", a fase final (rodada 0)."""
    out = []
    for f in sorted(PASTA.glob(f"ark_NSL_{pasta(tp)}_{paginas}.html")):
        mr = re.search(r"Round(\d+)", f.stem)
        rod = int(mr.group(1)) if mr else 0
        L = texto(f)
        ini = [i for i, x in enumerate(L) if re.match(r"(?i)^played\s*\(\d{1,2}/\d{1,2}/\d{4}\)", x)]
        for n, i in enumerate(ini):
            B = L[i:ini[n + 1] if n + 1 < len(ini) else len(L)]
            m = re.match(r"(?i)^played\s*\((\d{1,2})/(\d{1,2})/(\d{4})\)", B[0])
            d = date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()
            k = next((k for k in range(1, len(B) - 2) if PLACAR.match(B[k]) and B[k + 1] == "-" and PLACAR.match(B[k + 2])), None)
            if k is None:
                continue
            cab = [h for h in range(1, min(k, 6)) if re.search(r"(?i)crowd|referee", B[h])]
            h = next((h for h in cab if re.search(r"(?i)crowd", B[h])), cab[-1] if cab else 0)
            pub = re.search(r"(?i)crowd\s*:\s*([\d,]+)", " ".join(B[1:h + 1]))
            mand, vis = B[h + 1], B[k + 3]
            g = next((x for x in range(h + 2, k) if re.match(r"(?i)^goals?\s*:", B[x])), None)
            gols_m = _gols_txt([re.sub(r"(?i)^goals?\s*:", "", y) for y in B[g:k]]) if g is not None else ""
            gols_v = ""
            g = next((x for x in range(k + 4, len(B)) if re.match(r"(?i)^goals?\s*:", B[x])), None)
            if g is not None:
                partes = [re.sub(r"(?i)^goals?\s*:", "", B[g])]
                while partes[-1].rstrip().endswith(",") and g + 1 < len(B):
                    g += 1
                    partes.append(B[g])
                gols_v = _gols_txt(partes)
            out.append(_jogo(d, mand, vis, int(PLACAR.match(B[k]).group(1)), int(PLACAR.match(B[k + 2]).group(1)), rod,
                             publico=int(pub.group(1).replace(",", "")) if pub else None, gols_m=gols_m, gols_v=gols_v))
    return out


def tabela(tp: str) -> list[dict]:
    L = texto(_arq(tp, "NSLTable"))
    out, grupo = [], ""
    i = 0
    while i < len(L):
        if re.search(r"(?i)table|conference|division", L[i]) and len(L[i]) < 60 and not L[i].startswith("Results"):
            grupo = L[i]
        if re.fullmatch(r"\d+", L[i]) and i + 9 < len(L) and not re.fullmatch(r"-?\d+", L[i + 1]) \
                and all(re.fullmatch(r"-?\d+", L[i + k]) for k in range(2, 10)):
            n = [int(L[i + k]) for k in range(2, 10)]
            out.append({"grupo": grupo, "pos": int(L[i]), "nome": GRAFIA.get(L[i + 1], L[i + 1]), "j": n[0], "v": n[1], "e": n[2], "d": n[3],
                        "gp": n[4], "gc": n[5], "pts": n[7]})
            i += 10
            continue
        i += 1
    return out


def notas_tabela(tp: str) -> list[str]:
    """As notas embaixo da tabela ("X were relegated ...", "... Premiers")."""
    return [x for x in texto(_arq(tp, "NSLTable")) if len(x) > 30 and re.search(r"(?i)relegat|premier|awarded|deducted|bonus", x)]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    js = jogos(sys.argv[1]) or rodadas(sys.argv[1])
    for j in js:
        print(j)
    print(len(js), "jogos")
