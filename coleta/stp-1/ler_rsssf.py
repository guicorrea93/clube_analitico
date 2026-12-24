"""Lê os jogos de cada edição do campeonato nacional de São Tomé e Príncipe: o bloco da fase nacional (a final entre o
campeão de São Tomé e o de Príncipe) de cada página da RSSSF (data/coleta/stp-1/rsssf/), com o leitor comum
(rsssf_africa).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/stp-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

import json
import re
import sys
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
import rsssf_africa  # noqa: E402
from edicoes import EDICOES, FIM_PADRAO, PASTA_DADOS, Edicao  # noqa: E402

PASTA = PASTA_DADOS / "rsssf"

# fases reconhecidas pelo título (a primeira que casa vale); vale para todas as edições. Em São Tomé e Príncipe a fase
# nacional é sempre a final: em jogo único até 2012 ("Final [...]", "National Title Playoff (one leg)") e em ida e volta
# desde 2013 ("First Leg", "Second Leg"; em 2000, 2001 e 2016 debaixo de um "Final")
FASES = [
    (r"^(Final(?!\s*(Table|Stage|tables))|First Leg|Second Leg|National Title Playoff)\b", "Final"),
]

# as ilhas, como a RSSSF as escreve entre colchetes depois do nome do clube ("Inter Bom-Bom [São Tomé]", 2000; e na lista
# de campeões, "Vitória Futebol Club de Riboque   [São Tomé]")
_ILHAS = r"S(?:ão|\.) Tomé|Príncipe"
_RE_ILHA = re.compile(rf"\[((?:{_ILHAS}))\]")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # a ilha entre colchetes vira parênteses: o leitor comum tomava "[São Tomé]" por nota do jogo; o clube() tira os
        # parênteses do fim quando a regra não os usa
        l = _RE_ILHA.sub(lambda m: f"({m.group(1)})", l)
        # nome com apóstrofo: o leitor comum recusa a linha em que ele é o mandante (protege de "58' Kempes")
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        if not rsssf_africa.linha_tabela(l) and pagina != "saotomechamp":
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


# começo da fase nacional: o título ("Campeonato Nacional" sozinho na linha; "21st National Championship", 2001); as
# páginas de 2009/10 em diante têm antes um índice ("Campeonato Nacional | Taça Nacional | ...", "Campeonato Nacional |")
# que não conta. As páginas de 2002/03, 2004 e 2006/07 não têm título: a final vem no topo ("Final [Jun 8, ...]")
_INICIO = r"^(?:Campeonato Nacional|\d+(?:st|nd|rd|th) National Championship)\s*$"
# fim da fase nacional: a liga de uma ilha, a 2ª divisão, a Taça, a Supertaça ou outro torneio
FIM_SEMPRE = (r"^(S(?:ão|\.) Tomé Championship|Campeonato d[eo] (?:S(?:ão|\.) Tomé|Príncipe)|Pr[ií]ncipe Championship|"
              r"Second (?:level|Division)|Ta[çc]a\b|Super ?Ta[çc]a|Supertaça|Super Cup|Cup Tournaments?|National Cup|"
              r"Torneio\b|About this document|list of champions)")
IGNORAR: list[str] = []


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da fase nacional: começa logo depois do título (o primeiro "Campeonato Nacional" sozinho na linha, ou
    "21st National Championship"); sem título, na "Final [...]" das primeiras 30 linhas. O fim é o FIM_SEMPRE."""
    cab = next((i for i, l in enumerate(ls) if re.match(_INICIO, l.strip())), None)
    if cab is not None:
        return cab + 1, None
    fin = next((i for i, l in enumerate(ls[:30]) if re.match(r"^Final \[", l.strip())), None)
    return (fin if fin is not None else 0), None


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois do início do trecho, que abre outra competição (FIM_SEMPRE, em qualquer ponto; FIM_PADRAO,
    depois da primeira tabela ou jogo)."""
    viu = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if re.match(FIM_SEMPRE, s):
            return i
        if ls[i][:1].isspace():   # linha recuada é continuação de nota, não título
            continue
        if not viu:
            viu = bool(rsssf_africa._jogo(ls[i]) or rsssf_africa.linha_tabela(ls[i]))
            continue
        if re.match(FIM_PADRAO, s, re.I):
            return i
    return len(ls)


# escalação depois dos autores dos gols ("1º de Maio:    Safu, Tó, ...", "6 de Setembro: Mão Branco, ...", 2026; e as
# continuações recuadas) e os árbitros: saem do trecho (o leitor comum juntava a escalação aos autores)
_ESCALACAO = re.compile(r"^(?:\S[^:\[\]]{0,30}:\s{2,}\S|\s{8,}\S[^\[\]]*\.\s*Coach:|Referees?:|Yellow cards:)")


def _limpa(ls: list[str]) -> list[str]:
    """Junta autores que continuam na linha de baixo; tira as escalações e os árbitros."""
    # autores dos gols entre parênteses na linha de baixo ("  (Vermelho, 8, Gimboa, 20, 62, 71; Pepe Emi, 89)", 2000): o
    # leitor comum só pega os que vêm entre colchetes
    saida = [re.sub(r"^(\s+)\(([^()]*[A-Za-zÀ-ÿ][^()]*)\)\s*$", r"\1[\2]", l) for l in ls]
    for k in range(1, len(saida)):
        s = saida[k].strip()
        if s and "[" not in s and s.endswith("]"):
            ant = next((i for i in range(k - 1, max(k - 4, -1), -1) if saida[i].strip()), None)
            if ant is not None and saida[ant].strip().startswith("[") and "]" not in saida[ant]:
                saida[ant] = saida[ant].rstrip() + " " + s
                saida[k] = ""
    esc = False
    for k, l in enumerate(saida):
        if _ESCALACAO.match(l) or re.match(r"^[A-ZÀ-Ý0-9][^:\[\]]{0,30}: [A-ZÀ-Ý][^,]+,", l):
            saida[k], esc = "", True
        elif esc and re.match(r"^\s{8,}\S", l):   # a escalação continua na linha de baixo, recuada
            saida[k] = ""
        else:
            esc = False
    return saida


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    if ini == 0:
        ini, _ = secao(ls)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + _limpa(list(ls[ini:fim])), ini, fim   # mantém o número da linha da página


def trecho(e: Edicao) -> list[tuple[str, int, int]]:
    """(página, início, fim) de cada trecho lido da edição (para conferir o recorte)."""
    saida = []
    for pagina, ini, fim in e.trechos:
        _, a, b = _trecho(pagina, ini, fim)
        saida.append((pagina, a, b))
    return saida


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        tr, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(tr, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            # vírgula entre o nome e o minuto ("Lulu, 57, 87; Chinho, 55", 1988/89; "Jordão, 2, Bana, 19", 1999; 2000):
            # o autores.separar lê "Lulu 57, 87; Chinho 55"
            if x.gols_texto:
                x.gols_texto = re.sub(r"(?<=[A-Za-zÀ-ÿ])\s*,\s+(?=\d)", " ", x.gols_texto)
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        tr, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(tr, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    # a fase nacional é jogada no fim da temporada: nas edições de duas metades, o ano das datas sem ano é o do fim (1981/82:
    # a liga de São Tomé foi de maio a setembro de 1982 e a final em 22/12; 2002/03: final em 8/6; 2021/22: em julho de
    # 2022); o ano escrito na página fica (2004: final em 16/04/2005)
    rsssf_africa.acerta_anos(jogos, e.ano_fim, e.ano_fim)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (só a posição, ou posição, jogos e pontos): [{pos, nome, j, v, e, d, gp, gc, pts,
    obs}], com None no que a página não traz. (Em São Tomé e Príncipe não há nenhuma: fica para o importar.)"""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    for l in linhas(pagina)[ini:fim]:
        cheia = rsssf_africa.linha_tabela(l)
        if cheia:
            saida.append({**cheia, "obs": cheia.get("obs", "")})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

# placares da final na lista, depois do campeão ("5-1", "4-1 1-2", "3-1 aet", "2-1 2-2 aet", "2-2 5-4p", "1-1 1-1 6-5p",
# "bt": só que venceu)
_PLACARES = re.compile(r"^\s*(?:(?:\d{1,2}-\d{1,2}p?|bt|aet)\s*)*")


def campeoes() -> dict[str, tuple[str, str]]:
    """saotomechamp.html: temporada -> (campeão, vice), um por linha ("1979/80 Clube Desportivo de Guadalupe [São Tomé]
    5-1 Futebol Clube Sundy [Príncipe]": o campeão com a ilha, os placares da final, do ponto de vista do campeão, e o
    vice com a ilha), de "since independence" em diante (antes, a era colonial, fora do escopo) até a contagem ("Number
    of Titles"). Os anos sem campeão ("no competition", "not awarded") ficam de fora. O vice falta nos anos sem final
    conhecida."""
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("saotomechamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "since independence")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(rf"^(\d{{4}}(?:/\d{{2}})?)\s+(\S.*?)\s*\((?:{_ILHAS})\)\s*(.*?)\s*$", l)
        if not m or m.group(1) not in temporadas:
            continue
        camp, resto = m.group(2).strip(), m.group(3)
        resto = re.sub(r"^\(experimental competition\)", "", resto).strip()
        resto = resto[_PLACARES.match(resto).end():]
        mv = re.match(rf"^(\S.*?)\s*\((?:{_ILHAS})\)", resto)
        saida[m.group(1)] = (camp, mv.group(1).strip() if mv else "")
    return saida


# ------------------------------------------------------------------------------------------------ ogol

def _ogol_por_ano() -> dict[int, list[dict]]:
    """Jogos do ogol por edição (id da edição)."""
    pasta = PASTA_DADOS / "ogol"
    saida: dict[int, list[dict]] = {}
    for ed in json.loads((pasta / "edicoes.json").read_text(encoding="utf-8")):
        f = pasta / f"{ed['id']}.json"
        if f.exists():
            saida.setdefault(ed["id"], []).extend(json.loads(f.read_text(encoding="utf-8")))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    for e in EDICOES:
        if alvo and e.temporada not in alvo:
            continue
        js, ts = ler(e)
        fases = {}
        for j in js:
            fases[j.fase] = fases.get(j.fase, 0) + 1
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:6]}  trecho "
              f"{trecho(e)}  fases {fases}")
        for j in js:
            print(f"      {j.texto:16s} {j.data} {j.mandante!r} {j.gm}-{j.gv} {j.visitante!r} esp={j.especial!r} "
                  f"of={j.gm_of}-{j.gv_of} pen={j.pen_m}-{j.pen_v} nota={j.nota!r} gols={j.gols_texto!r} local={j.local!r}")
