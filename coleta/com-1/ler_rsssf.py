"""Lê os jogos de cada edição do campeonato nacional de Comores: o trecho da fase nacional ("Championnat des Comores
2009", "Championship 2007", "Phase Nationale") de cada página da RSSSF (data/coleta/com-1/rsssf/), com o leitor comum
(rsssf_africa).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta (não há); campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/com-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (em Comores: 2006 só a final; 2007 e 2008, semifinais, 3º lugar (2007) e final; de 2009 em diante, turno e returno ou
# turno único entre os três campeões; 2013, ida e volta entre dois clubes (Edicao.fases); 2018, o desempate do título)
FASES = [
    (r"^Semi[- ]?finals?\b", "Semifinal"),
    (r"^Third Place Match\b", "Disputa do 3º lugar"),
    (r"^Championship Playoff\b", "Desempate do título"),
    (r"^(?:Championship )?Final(?!\s*(?:Table|Stage|tables|Ranking))\b", "Final"),
]


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # nome com apóstrofo ("Etoile d'Or", "Etoile d'or"): o leitor comum recusa a linha em que ele é o mandante
        # (protege de "58' Kempes"); vira espaço (a chave do clube aceita "d or")
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        if not rsssf_africa.linha_tabela(l) and pagina != "comochamp":
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[awarded 0-3, Fomboni dns]" (2018) já é lido pelo leitor comum; "[3-0, awarded" não ocorre aqui
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}),? awarded", r"[awarded \1-\2", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da fase nacional: começa logo depois do título ("Championnat des Comores 2009", "Championship 2007",
    "Championship", "Phase Nationale"); as páginas de 2009 em diante repetem o título no índice do topo e o põem de novo
    antes do campeonato: vale o último dos primeiros 45 (a de 2024 põe antes os "Jeux des Comores 2024"). O fim é o
    FIM_SEMPRE (a copa, as ligas das ilhas ou outro torneio)."""
    rx = r"^(Championnat des? Comores(?: \d{4})?|Championship(?: \d{4})?|Phase Nationale)\s*$"
    cab = [i for i, l in enumerate(ls[:45]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# títulos que encerram a fase nacional (a copa, as ligas e as copas das ilhas, os torneios), em qualquer ponto do trecho;
# ("Mwali (Mohéli)", 2008: a liga da ilha; os "Ngazidja Stage", "Mwali Stage" de 2010 são da fase nacional)
FIM_SEMPRE = (r"^(Coupe\b|Super Coupe|Regional (?:Leagues|Cups|Stage)|Jeux des Comores|Tournoi\b|"
              r"(?:Mwali|Ndzuani|Ngazidja)\s*\(|About this document|list of champions)")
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
    """Junta os autores que continuam nas linhas de baixo ("[Ahmad Rajab 15, ... Andhum Ali 44," / "Abdoul-Anziz Ahmed
    54; ..." / "Bakir 75]", 2009): até três linhas, até o "]"."""
    saida = list(ls)
    for k in range(len(saida)):
        s = saida[k].strip()
        if not (s.startswith("[") and "]" not in s):
            continue
        for n in range(k + 1, min(k + 4, len(saida))):
            t = saida[n].strip()
            if not t or "[" in t or rsssf_africa._jogo(saida[n]):
                break
            saida[k] = saida[k].rstrip() + " " + t
            saida[n] = ""
            if t.endswith("]"):
                break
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
    # a fase nacional é jogada no fim da temporada, dentro de um ano (de junho a dezembro): nas edições de duas metades
    # (2019/20 em diante), o ano é o do fim ("[Sep 1]" da 2019/20 é de 2020)
    ano = e.ano_fim
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        tr, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(tr, ano, ano, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            # resultado dado e depois revogado: não vale (não ocorre aqui; fica por segurança)
            if re.search(r"\baward revoked\b", x.nota or "", re.I):
                x.gm_of = x.gv_of = None
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        tr, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(tr, ano, ano, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    rsssf_africa.acerta_anos(jogos, ano, ano)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (só a posição, ou posição, jogos e pontos). (Em Comores não há nenhuma.)"""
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
    """comochamp.html: temporada -> (campeão, vice), um por linha ("1979/80 Coin Nord (Mitsamiouli)", "2005    Coin Nord
    (Mitsamiouli)", "1992/93 US Zilimadjou (Moroni); Faigaffe Club (Ouani) runners-up", "2003/04 Belle Lumière (Djaezi)
    [*2]"), de "Champions Comoros" até a primeira nota ("[*1]"); os campeões das ilhas, depois, ficam de fora. Os anos sem
    campeão ("not known") ficam de fora. O vice só aparece em 1992/93 (e nos anos sem campeão, 1983/84 e 2002/03)."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("comochamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "Champions Comoros")
    for l in ls[ini + 1:]:
        if l.strip().startswith("[*"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not known", m.group(2)):
            continue
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t not in temporadas:
            continue
        resto = re.sub(r"\s*\[\*\d\]\s*$", "", m.group(2))
        camp, _, vice = resto.partition(";")
        vice = re.sub(r"\s*runners-up\s*$", "", vice).strip()
        saida[t] = (camp.strip(), vice)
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
