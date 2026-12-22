"""Lê os jogos de cada edição da col-2: trechos da seção "Second Level" das páginas anuais da RSSSF (data/coleta/col-1/rsssf/,
só leitura) com o leitor comum (rsssf_sul) e a Wikipédia em espanhol (wikipedia_jogos.py): ela é a base das edições sem
trechos e, nas com trechos, só entra nas fases de Edicao.wiki_fases. As tabelas das edições da Wikipédia e das sem jogos
entram pelos trechos "tabelas" da edição.

Os torneios do ano (Copa Concasa I e II, Torneo I e II, Copa Premier I e II) viram prefixo da fase ("Torneo I",
"Torneo I: Quadrangulares semifinais"); a finalíssima, o desempate do vice e a promoção contra a 1ª divisão ficam sem prefixo.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}; vices().
Uso direto: python coleta/col-3/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(AQUI))
import rsssf_sul  # noqa: E402
import wikipedia_jogos  # noqa: E402
import wiki_tabelas  # noqa: E402
from edicoes import EDICOES, FIM_PADRAO, PASTA_COL1, PASTA_DADOS, Edicao  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

PROMOCAO = wikipedia_jogos.PROMOCAO

# fases reconhecidas pelo título (a primeira que casa vale); vale para todas as edições
FASES = [
    (r"(?i)^(Promoci[oó]n|Promotion/Relegation Playoff|Playoff Promotion)", PROMOCAO),
    (r"(?i)^Runners-?Up Playoff", "Desempate do 2º lugar"),
    (r"(?i)^(Final[ií]sima|Championship Final|Final Second Level|Championship Playoffs)", "Final"),
    (r"(?i)^(Cuadrangulares( Finales| Semifinales)?|SEMIFINALS \(Third Stage\)|Semifinal Stage|Third Stage)", "Quadrangulares semifinais"),
    (r"(?i)^(Cuadrangular Final|Fourth Stage|Final Stage)", "Quadrangular final"),
    (r"(?i)^(First Stage|First Phase|Regular (Season|Stage)|Group Stage)", ""),
    (r"(?i)^Second Stage", "Segunda fase"),
    (r"(?i)^(Quarter[- ]?finals?|Cuartos de final)\b", "Quartas de final"),
    (r"(?i)^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"(?i)^(Final(?!\s*(Table|Tournament|Group|Standing|phase|stage|Ranking|Reserves))|Final \[)", "Final"),
    (r"(?i)^Hexagonal", "Hexagonal final"), (r"(?i)^Octogonal", "Octogonal final"),
    (r"(?i)^Playoff Stage", "Quadrangulares semifinais"),
]

# torneios do ano (título que abre -> nome); FECHA volta ao campeonato (finalíssima, desempates, promoção)
TORNEIOS = [
    (r"^Copa Concasa I \(First Stage\)|^Copa Concasa I$", "Copa Concasa I"),
    (r"^Copa Concasa II( \(Second Stage\))?$", "Copa Concasa II"),
    (r"^Torneo I\b(?!I)", "Torneo I"), (r"^Torneo II\b", "Torneo II"),
    (r"^(Primera B - )?Copa Premier I$", "Copa Premier I"), (r"^Copa Premier II$", "Copa Premier II"),
    (r"^Torneo Apertura( \d{4})?$", "Apertura"), (r"^Torneo Finalizaci[oó]n( \d{4})?$", "Finalización"),   # 2011
]
FECHA = (r"^(Reclasificaci|RELEGATION AVERAGE|SEMIFINALS \(Third|CUADRANGULAR FINAL \(Fourth|Playoff Stage|Championship Playoffs|"
         r"Final[ií]sima|Championship Final|Runners-?Up Playoff|Promoci[oó]n|Promotion/Relegation)")


def _arquivo(pagina: str) -> Path:
    return PASTA_DADOS / "rsssf" / f"{pagina}.html" if pagina == "col3champ" else PASTA_COL1 / f"{pagina}.html"


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo)."""
    ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_sul.texto(_arquivo(pagina))]
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in ls[n], f"{pagina}:{n} mudou: {ls[n]!r}"
            ls[n] = ls[n].replace(antes, depois)
    for k, l in enumerate(ls):
        # 1995/96: títulos de grupo com aspas ('GROUP  "A"', '"INTERGROUP GAME"'): o leitor comum só pega "Group A"
        if m := re.match(r'^\s*GROUP\s+"([A-Z])"\s*$', l):
            ls[k] = f"Group {m.group(1)}"
            continue
        if re.match(r'^\s*"INTERGROUP GAME"\s*$', l):
            ls[k] = "Inter-group game"
            continue
        # Copa Concasa II de 1995/96: "CUCUTA DEPORTIVO        -       CARTAGO F.C.            2-0" (placar no fim)
        if m := re.match(r"^(\S.*?\S)\s+-\s+(\S.*?\S)\s{2,}(\d{1,2}-\d{1,2})\s*$", l):
            ls[k] = f"{m.group(1)}   {m.group(3)}   {m.group(2)}"
    return tuple(ls)


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois do primeiro jogo ou tabela do trecho, que abre outra coisa."""
    viu = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if not viu:
            viu = bool(rsssf_sul._jogo(ls[i]) or rsssf_sul.linha_tabela(ls[i]))
            continue
        if re.match(FIM_PADRAO, s, re.I):
            return i
    return len(ls)


def _torneios(ls: tuple[str, ...], ini: int, fim: int) -> dict[int, str]:
    """Por linha: o torneio do ano em vigor ("" = campeonato)."""
    torneio = ""
    por_linha = {}
    for i in range(ini, fim):
        s = ls[i].strip()
        if re.match(FECHA, s, re.I):
            torneio = ""
        else:
            for rx, nome in TORNEIOS:
                if re.match(rx, s):
                    torneio = nome
                    break
        por_linha[i] = torneio
    return por_linha


def _fase(base: str, torneio: str) -> str:
    if not torneio:
        return base
    return torneio if base == "" else f"{torneio}: {base}"


def ler(e: Edicao) -> tuple[list[rsssf_sul.Jogo], list[rsssf_sul.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        trecho = [""] * ini + list(ls[ini:fim])   # mantém o número da linha da página
        j, t = rsssf_sul.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES)
        tor = _torneios(ls, ini, fim)
        for x in [*j, *t]:
            x.fase = _fase(x.fase, tor.get(x.linha, ""))
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
        jogos += j
        tabelas += t
    if e.wiki is not None:   # com trechos, as fases de wiki_fases vêm só da Wikipédia (as da página saem)
        wj = wikipedia_jogos.jogos(e.wiki)
        if e.trechos:
            wf = e.wiki_fases or set()
            jogos = [x for x in jogos if x.fase not in wf] + [x for x in wj if x.fase in wf]
        else:
            jogos += wj
        # tabelas de classificação da página da Wikipédia: conferência dos anos dela (mais de 30 linhas não é classificação)
        tabelas += [t for t in wiki_tabelas.tabelas(e.wiki) if len(t.linhas) <= 30]
    for pagina, ini, fim in e.tabelas:   # página que só tem as tabelas (os jogos vêm da Wikipédia)
        ls = linhas(pagina)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        t = rsssf_sul.ler([""] * ini + list(ls[ini:fim]), e.ano_inicio, e.ano_fim, fases=e.fases + FASES)[1]
        tor = _torneios(ls, ini, fim)
        for x in t:
            x.fase = _fase(x.fase, tor.get(x.linha, ""))
        tabelas += t
    if e.torneio:   # torneio do ano como edição à parte (2025-I e 2025-II): só as fases dele, sem o prefixo
        dele = lambda f: f == e.torneio or f.startswith(e.torneio + ": ")
        jogos = [x for x in jogos if dele(x.fase)]
        tabelas = [t for t in tabelas if dele(t.fase)]
        for x in [*jogos, *tabelas]:
            x.fase = x.fase[len(e.torneio) + 2:] if x.fase != e.torneio else ""
    return jogos, tabelas


def ranking(e: Edicao) -> list[tuple[int, str, str]]:
    """"Final Ranking" da RSSSF (1991-1998): [(posição, nome, nota)], nota "[Promoted]", "[Relegated]" ou "" (as chamadas
    "(1)" saem)."""
    if not e.ranking:
        return []
    pagina, ini, fim = e.ranking
    saida = []
    for l in linhas(pagina)[ini:fim]:
        if m := re.match(r"^\s*(\d{1,2})\.\s+(.+?)\s*(\[[^\]]*\])?\s*(\(\d\))?\s*$", l):
            saida.append((int(m.group(1)), m.group(2).strip(), (m.group(3) or "").strip("[]")))
    return saida


_VICE: dict[str, str] = {}


def campeoes() -> dict[str, str]:
    """col3champ.html: temporada do pacote ("1991", "1995/96", "1997", "2021-I") -> campeão como na lista; o vice vai para
    _VICE. A linha "[2]" de 2021 (a final extra) não é título."""
    saida: dict[str, str] = {}
    for l in linhas("col3champ"):
        m = re.match(r"^(\d{4}(?:/\d{2}|-I{1,2})?)(?:\s*\[\d\])?\s+(\S.*?)\s{2,}(\S.*?)\s*$", l)
        if m:
            saida[m.group(1)] = m.group(2).strip()
            _VICE[m.group(1)] = m.group(3).strip()
    return saida


def vices() -> dict[str, str]:
    campeoes()
    return {**dict(_VICE), **{e.temporada: e.vice for e in EDICOES if e.vice}}   # 2021-2026: o vice da edição


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    for e in EDICOES:
        if alvo and e.temporada not in alvo:
            continue
        js, ts = ler(e)
        fases: dict[str, int] = {}
        for j in js:
            fases[j.fase] = fases.get(j.fase, 0) + 1
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas  fases {fases}")
