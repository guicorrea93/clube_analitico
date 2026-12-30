"""Lê os jogos e as tabelas de cada edição nas páginas da RSSSF (data/coleta/tga-1/rsssf/), trecho a trecho (edicoes.py),
com o leitor comum (rsssf_oce.ler).

- ida e volta numa linha só vira dois jogos;
- jogos sem placar ("bt", "lt", "drw", "-", "ppd", "n/p") ficam de fora (salvo os de explicacoes.CORRIGE);
- a mesma tabela repetida no topo e no fim do trecho entra uma vez; a do meio da temporada e as de
  explicacoes.TABELAS_FORA não servem de conferência.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada da lista: (campeão, vice, None)}.
Uso direto: python coleta/tga-1/ler.py [temporada ...]
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
sys.path.insert(0, str(AQUI))
import rsssf_oce  # noqa: E402
from edicoes import EDICOES, PASTA_DADOS, Edicao  # noqa: E402

PASTA = PASTA_DADOS / "rsssf"


@dataclass
class J:
    pagina: str
    linha: int
    fase: str
    grupo: str
    mandante: str
    visitante: str
    gm: int | None
    gv: int | None
    rodada: int | None = None
    data: str | None = None
    especial: str = ""
    nota: str = ""
    local: str | None = None
    gols_texto: str = ""
    pen_m: int | None = None
    pen_v: int | None = None
    prorrogacao: bool = False
    gm_of: int | None = None
    gv_of: int | None = None
    origem: str = "rodadas"
    correcao: str = ""
    nome_m: str = ""
    nome_v: str = ""


@dataclass
class T:
    pagina: str
    linha: int
    fase: str
    grupo: str
    linhas: list[dict] = field(default_factory=list)
    titulo: str = ""


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo)."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_oce.texto(PASTA / f"{pagina}.html")]
    # data do jornal da época ("Results Saturday 17-11-1970", 1970/71): vira "[Nov 17]", que o leitor comum reconhece
    meses = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    ls = [re.sub(r"^Results Saturday\s+(\d{1,2})-\s*(\d{1,2})-(\d{4}).*$",
                 lambda m: f"[{meses[int(m.group(2)) - 1]} {int(m.group(1))}]", l) for l in ls]
    # data com estádio e cidade ("[May 6, Laiwaden Oval, Madang]", "Semifinals [Mar 14, Lloyd Robson Oval, Port Moresby]"):
    # fica só a data, que o leitor comum reconhece (sem isso a linha vira "autores" do jogo de cima)
    # o intervalo fica inteiro ("[Nov 18,19]", "[Sep 30, Oct 1]"; antes virava "[Nov 18]", com o 1º dia: revisão de
    # 26/12/2026, RC5-210), para o leitor comum deixar o jogo sem data, com a nota (D-228)
    _m = "(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
    ls = [re.sub(r"\[(" + _m + r" \d{1,2}(?:\s*[,/&-]\s*(?:" + _m + r" )?\d{1,2}\b)*\??)(?:,[^\]]*)?\]", r"[\1]", l) for l in ls]
    # apóstrofo no meio do nome ("Moata'a", "Fa'atoia", "Faleasi'u") é lido como minuto quando o clube é o mandante: sai
    # (o nome de exibição, em clubes_tga.py, continua com ele)
    ls = [re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", "", l) for l in ls]
    # W.O.: "Hosanna  w/o  Sogi [Sogi showed late]" = vitória do primeiro; "Hosanna  o/w  Moa Moa [Hosanna forfeited]" = do
    # segundo; vira "wp-lp"/"lp-wp", que o leitor comum entende (sem gols, como as tabelas de 2003 e 2004 contam)
    ls = [re.sub(r"^(\S.*?\S)\s+w/o\s+(?=\S)", r"\1  wp-lp  ", l) if not l.lstrip().startswith("[") else l for l in ls]
    ls = [re.sub(r"^(\S.*?\S)\s+o/w\s+(?=\S)", r"\1  lp-wp  ", l) if not l.lstrip().startswith("[") else l for l in ls]
    # "Pool A", "Pool B" (campeonato nacional): o leitor comum reconhece o grupo como "Group A"
    # "Group A [Oct 15-22, Teuma Football Academy, Port Vila]", "Group A (Northern Group; ...)", "Pool A [at ...]": fica só
    # "Group A" (o leitor comum não reconhece o título com colchete ou parêntese depois)
    ls = [re.sub(r"^(?:Group|Pool) ([A-Z\d])\b(?!\s+(?:vs|Second|Third|Winner))\s*(?:[\[(].*)?$", r"Group \1", l) for l in ls]
    # cabeçalho do mata-mata com a data ("Semifinals [Mar 14]", "Third Place Match [Mar 28]"): fica só a data (a fase vem do
    # trecho em edicoes.py), para o leitor comum datar os jogos de baixo
    ls = [re.sub(r"^(?:Semi-?finals?|Third Place Match|3rd Place Match|(?:Grand )?Final|Quarter-?finals?)\s*(?=\[[A-Z][a-z]+ \d{1,2}\]\s*$)",
                 "", l) for l in ls]
    out = []
    for l in ls:   # ida e volta numa linha: "AS Poum         0-1 3-1 Wé-Luecilla"
        m = re.match(r"^(\S.*?)\s+(\d{1,2})-(\d{1,2})\s+(\d{1,2})-(\d{1,2})\s+([^\d\s\[].*?)\s*$", l)
        if m:
            out += [f"{m.group(1)}  {m.group(2)}-{m.group(3)}  {m.group(6)}", f"{m.group(6)}  {m.group(5)}-{m.group(4)}  {m.group(1)}"]
        else:
            out.append(l)
    ls = out
    # nota que continua na linha de baixo, à direita da data ou do "Round N" ("[Nov 23]        to fading light]"): o pedaço
    # volta para a linha de cima, e a data (ou a rodada) fica sozinha, para o leitor comum
    for k in range(1, len(ls)):
        m = re.match(r"^((?:Round \d+\s*)?\[[A-Z][a-z]{2} \d{1,2}\]|Round \d+)\s{5,}(\S.*\])\s*$", ls[k])
        if m and "[" in ls[k - 1] and not ls[k - 1].rstrip().endswith("]"):
            ls[k - 1] = ls[k - 1].rstrip() + " " + m.group(2)
            ls[k] = m.group(1)
    # clube excluído no meio da liga, com os jogos valendo, vem no fim da tabela sem posição ("  -.Central United FC 11 2 0
    # 9 20-44 6"): ganha a posição seguinte e a marca "[excluído]" (antes o leitor comum pulava a linha e o clube sumia da
    # classificação; revisão de 03/12, SAM1-001)
    ult_pos = None
    for k, l in enumerate(ls):
        if not l.strip():
            ult_pos = None
        elif (m := re.match(r"^\s*(\d{1,2})\.(?=\S)", l)) and rsssf_oce.linha_tabela(l):
            ult_pos = int(m.group(1))
        elif (m := re.match(r"^(\s*)-\.(?=\S)", l)) and ult_pos is not None and \
                rsssf_oce.linha_tabela(f"{m.group(1)}{ult_pos + 1}." + l[m.end():]):
            ult_pos += 1
            ls[k] = f"{m.group(1)}{ult_pos}." + l[m.end():].rstrip() + "  [excluído]"
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in ls[n], f"{pagina}:{n} mudou: {ls[n]!r}"
            ls[n] = ls[n].replace(antes, depois)
    # autores que continuam na linha de baixo: numa linha só
    for k, l in enumerate(ls):
        s = l.strip()
        if s.startswith("[") and "]" not in s and re.search(r"\d'?\s*(,|-)?\s*$|\s-\s*$|,\s*$", s):
            n = k + 1
            while n < len(ls) and n <= k + 4 and ls[n].strip() and not rsssf_oce._jogo(ls[n]):
                ls[k] = ls[k].rstrip() + " " + ls[n].strip()
                fecha = "]" in ls[n]
                ls[n] = ""
                n += 1
                if fecha:
                    break
    return tuple(ls)


# nome guloso: o número no nome ("13.Sparkles 85  13  2  2  9  6", 1985) não vira o número de jogos
_SEM_GOLS = re.compile(r"^\s*(\d{1,2}|-)\.\s*(\S.*)\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(?:-\s+)?(\d{1,3})(\D.*)?$")
# tabela só com o saldo de gols ("1.Veitongo  21  21  0  0   +83   63", "5.Navutoka  21  8  2 11   - 3   26"; 2019)
_SALDO = re.compile(r"^\s*(\d{1,2})\.\s*(\S.*?)\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+([+-])\s*(\d{1,3})\s+(\d{1,3})(.*)$")


def _sem_gols(s: str) -> dict | None:
    """Linha de tabela sem os gols pró e contra (só o saldo, ou nem ele), com V + E + D = J."""
    if (m := _SALDO.match(s)) and int(m.group(4)) + int(m.group(5)) + int(m.group(6)) == int(m.group(3)):
        obs = m.group(10).strip()
        return {"pos": int(m.group(1)), "nome": m.group(2).strip(), "cidade": None, "j": int(m.group(3)), "v": int(m.group(4)),
                "e": int(m.group(5)), "d": int(m.group(6)), "gp": None, "gc": None, "pts": int(m.group(9)),
                "obs": (obs + " " if obs else "") + f"(só o saldo de gols na página: {m.group(7)}{m.group(8)})"}
    if (m := _SEM_GOLS.match(s)) and int(m.group(4)) + int(m.group(5)) + int(m.group(6)) == int(m.group(3)):
        pos = None if m.group(1) == "-" else int(m.group(1))
        obs = (m.group(8) or "").strip()
        return {"pos": pos, "nome": m.group(2).strip(), "cidade": None, "j": int(m.group(3)), "v": int(m.group(4)),
                "e": int(m.group(5)), "d": int(m.group(6)), "gp": None, "gc": None, "pts": int(m.group(7)),
                "obs": (obs + " " if obs else "") + ("[excluído] " if pos is None else "") + "(sem os gols na página)"}
    return None
_LINHA_SOLTA = re.compile(r"^\s*(\d{1,2})\.\s*(\S.*?)\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,3})\s*-\s*(\d{1,3})\s+(\d{1,3})(.*)$")


def _tabelas_inteiras(trecho: list[str], tabs: list) -> list:
    """Linha de tabela com erro de digitação (vitórias + empates + derrotas diferente de jogos: "7.Navua  16 4 4 10 ...") é
    descartada pelo leitor comum e corta a tabela em duas. Aqui a tabela é relida do começo ao fim, aceitando essas linhas
    (com a nota na observação); o pedaço que sobrava depois dela sai."""
    out, usadas = [], set()
    for tb in tabs:
        if tb.linha in usadas:
            continue
        k, linhas_tb = tb.linha, []
        while k < len(trecho):
            s = trecho[k]
            r = rsssf_oce.linha_tabela(s)
            m = None if r else _LINHA_SOLTA.match(s)
            sg = None if (r or m) else _sem_gols(s)
            if sg:   # tabela sem os gols (1984, 1985) ou só com o saldo (2019); "-." = excluído no fim da tabela
                linhas_tb.append(sg)
            elif r:
                linhas_tb.append(r)
            elif m:
                j_, v, e_, d_ = (int(m.group(n)) for n in (3, 4, 5, 6))
                linhas_tb.append({"pos": int(m.group(1)), "nome": m.group(2).strip(), "cidade": None, "j": j_, "v": v, "e": e_,
                                  "d": d_, "gp": int(m.group(7)), "gc": int(m.group(8)), "pts": int(m.group(9)),
                                  "obs": (m.group(10).strip() + " " if m.group(10).strip() else "") +
                                         "(vitórias + empates + derrotas não fecham com os jogos na página)"})
            elif not re.match(r"^[\s\-=_]*$", s) or not s.strip() and (k + 1 >= len(trecho) or not (
                    rsssf_oce.linha_tabela(trecho[k + 1]) or _LINHA_SOLTA.match(trecho[k + 1]) or _sem_gols(trecho[k + 1]))):
                break
            usadas.add(k)
            k += 1
        tb.linhas = linhas_tb or tb.linhas
        out.append(tb)
    # tabela só sem os gols (1984, 1985) ou só com o saldo (2019), que o leitor comum não acha: lida aqui, com o título de cima
    k = 0
    while k < len(trecho):
        if k in usadas or not _sem_gols(trecho[k]) or rsssf_oce.linha_tabela(trecho[k]):
            k += 1
            continue
        ini, linhas_tb = k, []
        while k < len(trecho) and (sg := _sem_gols(trecho[k])):
            linhas_tb.append(sg)
            k += 1
        if len(linhas_tb) > 1:
            titulo = next((trecho[x].strip() for x in range(ini - 1, -1, -1) if trecho[x].strip()), "")
            out.append(rsssf_oce.Tabela(ini, titulo, "", linhas_tb))
        k += 1
    return out


CORTE: dict[str, int] = {}   # 1997, 2000 e 2005 cruzam o ano (julho-dezembro no 1º ano); o resto no ano civil
# temporada -> (arquivo em data/coleta/tga-1/plataforma/, fase): os jogos da plataforma de resultados da federação (TFA,
# Comet, no site da federação de Fiji), conferidos com a tabela da RSSSF (revisão de 23/12/2026)
PLATAFORMA = {"2023": ("2023.html", "Fase regular")}
OGOL_JOGOS: set[str] = set()   # temporadas em que os jogos vêm do ogol (nenhuma em Tonga: o ogol só tem o campeão)
_TAB_PARCIAL = re.compile(r"halfway|top of table|half-way|after round|\(\w{3} \d", re.I)


def ler(e: Edicao) -> tuple[list[J], list[T]]:
    from explicacoes import CORRIGE, TABELAS_FORA
    jogos: list[J] = []
    tabelas: list[T] = []
    for pg, ini, fim, fase, grupo in e.trechos:
        ls = linhas(pg)
        trecho = list(ls[ini:fim])
        lidos, tabs = rsssf_oce.ler(trecho, e.ano_inicio, e.ano_fim)
        tabs = _tabelas_inteiras(trecho, tabs)
        # data aproximada no título da rodada ("Round 8 [Oct 11?]"): o leitor comum fica com a data e perde o "?"; os jogos
        # dessa rodada sem data própria ganham a nota (2014, 2023)
        aprox, rod = set(), None
        for k, l in enumerate(trecho):
            if (mr := re.match(r"^\s*Round (\d+)\b(.*)$", l)):
                rod = int(mr.group(1))
                if re.search(r"\[[A-Z][a-z]{2} \d{1,2}\?\]", mr.group(2)):
                    aprox.add(rod)
        for j in lidos:
            if j.rodada in aprox and "data incerta" not in j.nota:   # D-246
                j.nota = "; ".join(x for x in (j.nota, rsssf_oce.nota_incerta(j.data)) if x)
        vistos = set()
        for tb in tabs:
            chave_tb = tuple((r["nome"], r["j"], r["gp"], r["gc"]) for r in tb.linhas)
            if chave_tb in vistos or (pg, ini + tb.linha) in TABELAS_FORA or _TAB_PARCIAL.search(tb.secao or ""):
                continue
            vistos.add(chave_tb)
            tabelas.append(T(pg, ini + tb.linha, fase, grupo or tb.grupo, tb.linhas, tb.secao))
        for j in lidos:
            if j.gm is None and j.especial not in ("wo_m", "wo_v", "awd") and (pg, ini + j.linha) not in CORRIGE:
                continue   # sem placar ("bt", "lt", "drw", "-", "ppd", "n/p"), salvo os de explicacoes.CORRIGE
            data = j.data
            mo = re.search(r"originally (\d{1,2})-(\d{1,2})", j.nota)
            if j.gm is None and mo and j.gm_of is not None:   # "awarded 0-3; originally 2-1": o placar de campo vem da nota
                j.gm, j.gv = int(mo.group(1)), int(mo.group(2))
            ma = re.search(r"\b(\d{1,2})-(\d{1,2}) awarded", j.nota)
            if j.gm_of is None and j.especial == "awd" and ma:   # "[3-0 awarded]" (o placar antes da palavra)
                j.gm_of, j.gv_of = int(ma.group(1)), int(ma.group(2))
            gt, nota = j.gols_texto, j.nota
            # "[Cup Match; Utulei Youth retain Cup]", "[Shield Match]": o troféu de desafio disputado dentro da liga (fica de
            # fora, como as outras copas)
            nota = "; ".join(x.strip() for x in nota.split(";") if x.strip() and not re.fullmatch(
                r"\s*(?:(?:Cup|Shield) Match|.*\b(?:retains?|wins?) (?:the )?(?:Cup|Shield))\s*", x, flags=re.I))
            if re.fullmatch(r"\s*\[?\s*(date|[A-Z][a-z]{2} \d{1,2})\?\s*\]?\s*|\s*\[?penalties:?\s*|\s*\[?tba\]?\s*", gt or ""):
                gt = ""   # "[date?]", "[Nov 26?]" embaixo do jogo: data incerta, não autores
            elif re.search(r"'keeper|during the match", gt or ""):
                gt, nota = "", (nota + "; " + gt.strip("[] ")).strip("; ")   # nota, não autores
            jogos.append(J(pg, ini + j.linha, fase, grupo or j.grupo, j.mandante, j.visitante, j.gm, j.gv, j.rodada, data, j.especial,
                           nota, j.local, gt, j.pen_m, j.pen_v, j.prorrogacao, j.gm_of, j.gv_of))
    if e.temporada in OGOL_JOGOS:   # a RSSSF só tem a tabela: os jogos vêm do ogol (todos da fase única)
        import json
        for x in json.loads((PASTA_DADOS / "ogol" / f"{e.temporada}.json").read_text(encoding="utf-8")):
            if x["gols_mandante"] is not None:
                jogos.append(J("ogol", int(x["id"]), "Fase única", "", x["mandante"], x["visitante"], x["gols_mandante"],
                               x["gols_visitante"], data=x["data"], origem="ogol"))
    if e.temporada in PLATAFORMA:   # só os jogos com placar
        import plataforma_comet
        arq, fase_p = PLATAFORMA[e.temporada]
        for x in plataforma_comet.jogos(PASTA_DADOS / "plataforma" / arq):
            if x["gm"] is not None and not re.search(r"\bWBD\b", x["nota"]):   # "WBD" (W.O.): o Fasi mo e Afi, que desistiu (2023)
                jogos.append(J("plataforma", int(x["id"]), fase_p, "", x["mandante"], x["visitante"], x["gm"], x["gv"], x["rodada"],
                               data=x["data"], local=x["estadio"], origem="plataforma"))
    if any(f == "Fase de grupos" for _, _, _, f, _ in e.trechos):   # rodadas com os dois grupos juntos (2025): grupo pelos clubes
        from clubes_tga import clube
        grupo_de = {clube(r["nome"], e.ano_inicio): t.grupo for t in tabelas if t.fase == "Fase de grupos" for r in t.linhas}
        for j in jogos:
            if j.fase == "Fase de grupos":
                j.grupo = grupo_de.get(clube(j.mandante, e.ano_inicio), j.grupo)
    if not e.trechos:
        jogos += final_lista(e)
    saida = []
    for j in jogos:
        c = CORRIGE.get((j.pagina, j.linha, j.mandante, j.visitante), CORRIGE.get((j.pagina, j.linha), ...))
        if c is None:
            continue
        if c is not ...:
            for campo, valor in c[0].items():
                setattr(j, campo, valor)
            j.correcao = c[1]
        if c is not ... and c and "data" in c[0]:
            pass   # data dada pela correção, com o ano certo (decisão jogada no ano seguinte ao da edição)
        elif j.data and e.ano_fim > e.ano_inicio:   # temporada que cruza o ano: julho-dezembro no 1º ano (salvo CORTE)
            j.data = f"{e.ano_inicio if int(j.data[5:7]) >= CORTE.get(e.temporada, 7) else e.ano_fim}{j.data[4:]}"
        elif j.data:
            j.data = f"{e.ano_inicio}{j.data[4:]}"
        saida.append(j)
    return saida, tabelas


CO_CAMPEOES: dict[str, list[str]] = {}   # título dividido: os outros campeões (nomes da fonte), preenchido por campeoes() (D-168)
DIVIDIDOS: dict[str, list[str]] = {}   # preenchido por campeoes(): temporada -> os clubes do título dividido
ROTULO = {"1978": "1977/78"}   # ano da lista de campeões -> temporada da edição (o título da página da RSSSF)


def campeoes() -> dict[str, tuple[str | None, str | None, str | None]]:
    """Lista de campeões da RSSSF (tongachamp.html), até a nota de baixo: temporada -> (campeão, vice, terceiro).
    "not known", "not played" ficam de fora; 1971/72 é dividido ("Kolofo'ou, Veitongo A and Ngele'ia (shared)"): campeão
    None, e os três em DIVIDIDOS. O vice e o 3º vêm de explicacoes.VICES e TERCEIROS."""
    from explicacoes import TERCEIROS, VICES
    out = {}
    for l in rsssf_oce.texto(PASTA / "tongachamp.html"):
        if l.strip().startswith("NB:"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not (known|played|held)", m.group(2)):
            continue
        t, nome = ROTULO.get(m.group(1), m.group(1)), m.group(2)
        if re.search(r"\(shared\)", nome):
            DIVIDIDOS[t] = [x.strip() for x in re.split(r"\s*,\s*|\s+and\s+", re.sub(r"\s*\(shared\)", "", nome))]
            out[t] = (DIVIDIDOS[t][0], None, None)   # o 1º da lista é o campeão; os outros, co-campeões, sem vice (D-168 = D-07)
            CO_CAMPEOES[t] = DIVIDIDOS[t][1:]
        else:
            out[t] = (nome, VICES[t][0] if t in VICES else None, TERCEIROS[t][0] if t in TERCEIROS else None)
    return out


def final_lista(e: Edicao) -> list[J]:
    return []


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    pedidas = set(sys.argv[1:])
    for e in EDICOES:
        if (pedidas and e.temporada not in pedidas) or not e.trechos:
            continue
        jogos, tabelas = ler(e)
        por_fase: dict[str, int] = {}
        for j in jogos:
            por_fase[j.fase] = por_fase.get(j.fase, 0) + 1
        print(e.temporada, len(jogos), por_fase, "tabelas:", [(t.fase, len(t.linhas), t.linha) for t in tabelas])


if __name__ == "__main__":
    main()
