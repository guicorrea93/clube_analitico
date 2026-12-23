"""Lê os jogos de cada edição do campeonato nacional de Cabo Verde: o trecho da fase nacional ("Campeonato Nacional",
"National Championship") de cada página da RSSSF (data/coleta/cpv-1/rsssf/), com o leitor comum (rsssf_africa).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/cpv-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira que casa vale); vale para todas as edições
# (em Cabo Verde: até 1993, mata-mata entre os campeões das ilhas; de 1994 a 1999, grupos e final ou triangular final;
# 2001 e 2002, turno único; de 2003 em diante, grupos, semifinais e final)
FASES = [
    (r"^(First stage|Group Stage|Regional Stage)\b", ""),
    (r"^Preliminary round\b", "Eliminatórias"),
    (r"^(Quarter[- ]?finals?|1/4 Finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Final stage|Championship Playoff)\b", "Fase final"),
    (r"^(Final(?!\s*(Table|Stage|tables))\b)", "Final"),
]

# as ilhas (e as zonas de Santiago e de Santo Antão), como a RSSSF as escreve entre colchetes depois do nome do clube
_ILHAS = (r"Boa ?[Vv]ista|Brava|Fogo|Maio|Sal|Santiago|S(?:ão|\.) ?Tiago|Santo Ant[ãa]o|S(?:ão|\.) Ant[ãa]o|"
          r"S(?:ão|\.) Nicolau|S(?:ão|\.) Vicente")
_RE_ILHA = re.compile(rf"\[((?:{_ILHAS})(?: (?:North|South) Zone| Norte| Sul| do Sul| Island)?)[\])]")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # a ilha entre colchetes ("CS Mindelense [São Vicente]", "Académica [Sal]", "[Santo Antão North Zone]") vira
        # parênteses: é parte do nome (há uma Académica em quase toda ilha); o clube() usa a ilha. ("[Sal)": erro de
        # digitação da lista de campeões, 1983/84)
        l = _RE_ILHA.sub(lambda m: f"({m.group(1)})", l)
        # nome com apóstrofo: o leitor comum recusa a linha em que ele é o mandante (protege de "58' Kempes")
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # tabela com a ilha depois dos números ("1.Amarante   6 4 1 1  8- 5 13   (São Vicente)"): a ilha vai para junto
        # do nome
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?)(\s+\d+(?:\s+\d+){3}\s+\d+-\s*\d+\s+\d+)\s+(\([^)]+\))(.*)$", r"\1 \3\2\4", l)
        # "Poule A" (2003): o leitor comum só reconhece "Group A" (e "Grupo A") como título de grupo
        l = re.sub(r"^(?:Poule|Pool) ([A-Z])(\s*\[[^\]]*\])?\s*$", r"Group \1\2", l)
        # "Académico 83", "Académico/83" (Maio): o número no fim do nome quebra a linha da tabela ("4.Associação Académico
        # 83   5  2  0  3  5- 9  6", 2015); com o hífen a linha é lida e a chave do nome é a mesma (só nas linhas de tabela)
        if re.match(r"^\s*\d{1,2}\.", l):
            l = re.sub(r"\b(Académico)[ /](83)\b", r"\1-\2", l)
        # "SC Atlético (São Nicolau)   1t  Académica Mindelo" (1995): o "lt" (perdeu) digitado com o número 1
        l = re.sub(r"(?<=\S)(\s+)1t(\s+)(?=\S)", r"\1lt\2", l)
        if not rsssf_africa.linha_tabela(l) and pagina != "kaapvchamp":
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[3-0, awarded; Académica dns]", "[3-0 awarded; Morabeza dns]": o leitor comum só pega o placar dado quando
            # vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}),? awarded", r"[awarded \1-\2", l)
            # "Vulcânicos   draw  Santa Maria" (1998): empate sem placar ("drw")
            l = re.sub(r"^(\S.*?)\s+draw\s+(\S.*)$", r"\1  drw  \2", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da fase nacional: começa logo depois do título ("Campeonato Nacional", "National Championship",
    "Cape Verde National Championship"); as páginas de 2010 em diante repetem o título no índice do topo e o põem de novo
    antes do campeonato: vale o último dos primeiros 45. As de 1997 e 1998 não têm título: começa depois da frase
    "Championship played out in a tournament between the champions of the nine islands." O fim é o FIM_SEMPRE (os
    campeonatos das ilhas, a Taça ou outro torneio)."""
    rx = r"^(Campeonato Nacional|National Championship|Cape Verde National Championship)\s*$"
    cab = [i for i, l in enumerate(ls[:45]) if re.match(rx, l.strip())]
    if cab:
        return cab[-1] + 1, None
    frase = next((i for i, l in enumerate(ls[:45]) if l.startswith("Championship played out")), None)
    return (frase + 2 if frase is not None else 0), None


# títulos que encerram a fase nacional (os campeonatos das ilhas, a copa e os torneios), em qualquer ponto do trecho
FIM_SEMPRE = (r"^(Islands? Championships?|Islands? Competitions:?|Ta[çc]a\b|Super ?Ta[çc]a|Supertaça|Torneio\b|"
              r"Cup Tournament|About this document|list of champions)")
IGNORAR: list[str] = []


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


def _limpa(ls: list[str]) -> list[str]:
    """Junta autores que continuam na linha de baixo."""
    saida = list(ls)
    for k in range(1, len(saida)):
        s = saida[k].strip()
        if s and "[" not in s and s.endswith("]"):
            ant = next((i for i in range(k - 1, max(k - 4, -1), -1) if saida[i].strip()), None)
            if ant is not None and saida[ant].strip().startswith("[") and "]" not in saida[ant]:
                saida[ant] = saida[ant].rstrip() + " " + s
                saida[k] = ""
    return saida


# ida e volta na mesma linha: "Boavista (Praia) (Santiago)   0-0 1-1 Académica (São Filipe) (Fogo)" (1988, 1997;
# "bt" no lugar de um placar: só o vencedor; "---": sem resultado)
_RE_DOIS = re.compile(r"^(\S.*?)(?:\s{2,}|(?<=\))\s)(\d{1,2}-\d{1,2}|bt|lt|---)\s+(\d{1,2}-\d{1,2}|bt|lt|---)\s+(\S.*?)\s*(\[.*)?$")


def _ida_e_volta(ls: list[str]) -> tuple[list[str], list[tuple[int, str, str, int, int]]]:
    """Separa a linha de ida e volta: a linha fica com a ida (o leitor comum a lê) e a volta sai à parte, com o mando
    trocado: [(linha, mandante, visitante, gols do mandante, gols do visitante)]. Jogo sem resultado ("---") fica de fora."""
    saida, voltas = [], []
    for i, l in enumerate(ls):
        m = _RE_DOIS.match(l)
        if m and not rsssf_africa.linha_tabela(l):
            a, ida, volta, b, resto = m.groups()
            l = f"{a}  {ida}  {b}  {resto or ''}".rstrip() if re.fullmatch(r"\d+-\d+", ida) else ""
            if re.fullmatch(r"\d+-\d+", volta):
                gb, ga = (int(x) for x in volta.split("-"))   # a volta vem do ponto de vista do clube da esquerda
                voltas.append((i, b.strip(), a.strip(), ga, gb))
        saida.append(l)
    return saida, voltas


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


# placar do momento do abandono, na nota: "[2-2 abd]" (1993), "[0-0, abd aet due poor light]" (1983)
_RE_ABD = re.compile(r"^\s*(\d{1,2})-(\d{1,2}),?\s+abd\b|\babd(?:andoned)? at (\d{1,2})-(\d{1,2})", re.I)


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        tr, ini, fim = _trecho(pagina, ini, fim)
        tr, voltas = _ida_e_volta(tr)
        j, t = rsssf_africa.ler(tr, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            # jogo abandonado com o placar do momento na nota: o placar fica no jogo (a observação o mostra; não vale)
            if x.especial == "abd" and x.gm is None and (ma := _RE_ABD.search(x.nota or "")):
                g = [int(y) for y in ma.groups() if y is not None]
                x.gm, x.gv = g[0], g[1]
            # resultado dado e depois revogado ("[awarded 0-3; not played ...; award revoked on appeal]", 2017): não vale
            if re.search(r"\baward revoked\b", x.nota or "", re.I):
                x.gm_of = x.gv_of = None
            # escalação na linha de baixo dos autores ("[Ró 112, Mike 119]" e "[Académica da Praia: Cachito, ...", nas
            # finais de 2018, 2023 e 2026): o leitor junta as duas; a escalação sai (do nome do time com dois pontos em
            # diante)
            if x.gols_texto and (mz := re.search(r"(?:^|\s)[A-ZÀ-Ý][^\s\d:;,]*(?: [^\s\d:;,]+){0,3}:\s", x.gols_texto)):
                x.gols_texto = x.gols_texto[:mz.start()].strip()
        for i, m, v, gm, gv in voltas:   # o jogo de volta, com a fase e o grupo do de ida
            ida = next((x for x in j if x.linha == i), None)
            j.append(rsssf_africa.Jogo(linha=i, mandante=m, visitante=v, gm=gm, gv=gv, fase=ida.fase if ida else "",
                                       grupo=ida.grupo if ida else "", secao=ida.secao if ida else "",
                                       texto=f"{pagina}:{i}:volta"))
        jogos += j
        tabelas += t
    for t in tabelas:   # o nome volta ao da página ("Académico-83" só servia para a linha ser lida; ver linhas())
        for r in t.linhas:
            r["nome"] = r["nome"].replace("Académico-83", "Académico 83")
    for pagina, ini, fim in e.tabelas:
        tr, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(tr, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    # todas as edições são de ano civil: o ano das datas é o da edição
    rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (só a posição, ou posição, jogos e pontos): [{pos, nome, j, v, e, d, gp, gc, pts,
    obs}], com None no que a página não traz. (Em Cabo Verde não há nenhuma: fica para o importar.)"""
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

def campeoes() -> dict[str, tuple[str, str]]:
    """kaapvchamp.html: temporada -> (campeão, vice), um por linha ("1975/76 CS Mindelense [São Vicente]   0-0 3-0
    Botafogo (São Filipe) [Fogo]   Alcides Lima (Tchida)": o campeão, os placares da final, o vice e o técnico), de
    "after independence" em diante (antes, a era colonial, fora do escopo) até a contagem ("Number of Wins"). Os anos sem
    campeão ("no competition", "not awarded", "cancelled") e a 2026/27 (vazia) ficam de fora. O vice é o finalista (falta
    nos anos decididos em grupo: 1995, 1996, 1998, 2001 e 2002)."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("kaapvchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "after independence")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Wins"):
            break
        m = re.match(r"^(\d{4}/\d{2})\s+(\S.*?)\s*$", l)
        if not m or re.search(r"no competition|not awarded|cancelled", m.group(2)):
            continue
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t not in temporadas:
            continue
        resto = m.group(2)
        # campeão: até o fim do parêntese da ilha (a ilha já virou parênteses em linhas())
        mc = re.match(r"^(.*?\))(?=\s*(?:\d{1,2}-\d{1,2}|bt\b)|\s{2,}|\s*$)", resto) or re.match(r"^(\S.*?)(?=\s{2,}|$)", resto)
        camp = mc.group(1).strip()
        resto = resto[mc.end():]
        # placares da final ("0-0 3-0", "2-1 aet", "1-0 2-2abd", "0-0 1-1 [*]", "bt")
        resto = re.sub(r"^\s*(?:(?:\d{1,2}-\d{1,2}(?:abd)?|bt|aet|\[\*\])\s*)*", "", resto)
        # vice: o nome com a ilha entre parênteses (o técnico, depois, não tem ilha nos anos sem vice)
        mv = re.match(r"^(\S[^\[]*?\((?:" + _ILHAS + r")[^)]*\))", resto)
        vice = mv.group(1).strip() if mv else ""
        saida[t] = (camp, vice)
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
