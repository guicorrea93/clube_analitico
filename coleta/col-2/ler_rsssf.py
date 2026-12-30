"""Lê os jogos de cada edição da col-2: trechos da seção "Second Level" das páginas anuais da RSSSF (data/coleta/col-1/rsssf/,
só leitura) com o leitor comum (rsssf_sul) e a Wikipédia em espanhol (wikipedia_jogos.py): ela é a base das edições sem
trechos e, nas com trechos, só entra nas fases de Edicao.wiki_fases. As tabelas das edições da Wikipédia e das sem jogos
entram pelos trechos "tabelas" da edição.

Os torneios do ano (Copa Concasa I e II, Torneo I e II, Copa Premier I e II) viram prefixo da fase ("Torneo I",
"Torneo I: Quadrangulares semifinais"); a finalíssima, o desempate do vice e a promoção contra a 1ª divisão ficam sem prefixo.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}; vices().
Uso direto: python coleta/col-2/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

import datetime as dt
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
    return PASTA_DADOS / "rsssf" / f"{pagina}.html" if pagina == "col2champ" else PASTA_COL1 / f"{pagina}.html"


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


# coluna "Día" das tabelas de rodada da Wikipédia (2011: "|rowspan=4|sab||rowspan=3|15:30 || Rionegro || 1 - 2 ||..."):
# dia da semana abreviado, com rowspan para os jogos de baixo
_DIA_SEMANA = {"lun": 0, "mar": 1, "mie": 2, "mié": 2, "jue": 3, "vie": 4, "sab": 5, "sáb": 5, "dom": 6}
_DIA_CEL = re.compile(r"^\|\s*(?:rowspan\s*=\s*\"?(\d+)\"?\s*\|)?\s*'*(lun|mar|mi[eé]|jue|vie|s[aá]b|dom|\d{1,2}/\d{1,2})\.?'*\s*\|\|",
                      re.I)
_NOMES_DIA = ("seg", "ter", "qua", "qui", "sex", "sáb", "dom")


def dia_pela_coluna(chave: str, jogos: list[rsssf_sul.Jogo], ano: int) -> int:
    """D-228 com a coluna "Día" (col-2 2011, pedido da revisão de 25/12/2026): a página dá na rodada só o intervalo ("Fecha 1
    - 28 al 30 de enero de 2011") e, em cada jogo, o dia da semana (coluna "Día", com rowspan). Regras:
    - dia da semana: dentro do intervalo da rodada, dá a data quando um dia só do intervalo cai nesse dia da semana
      (intervalo de até 7 dias: sexta a domingo, sábado e domingo); com mais de um dia possível, ou sem o dia na linha (nem
      por rowspan), o jogo fica sem data, com o intervalo (D-228);
    - dia e mês ("16/3"): jogo adiado ou antecipado, com a data escrita na própria linha; vale essa data (no ano da edição),
      também nas rodadas de data única, onde o título da rodada dava a data errada.
    O jogo ganha a data e a nota com a regra; devolve quantos."""
    arq = wikipedia_jogos.PASTA / f"es_{chave}.txt"
    if not arq.exists():
        return 0
    ls = arq.read_text(encoding="utf-8").splitlines()
    n = 0
    for x in jogos:
        if not x.texto.startswith(f"wiki-es_{chave}:"):
            continue
        k = int(x.texto.rsplit(":", 1)[1])
        ini = max((i for i in range(k + 1) if ls[i].lstrip().startswith("{|")), default=None)
        if ini is None:
            continue
        dia, resta = None, 0
        for i in range(ini + 1, k + 1):   # as linhas de jogo da tabela até a do jogo, com o rowspan da coluna "Día"
            s = ls[i].strip()
            if not s.startswith("|") or s.startswith(("|-", "|}")) or "||" not in s:
                continue
            if m := _DIA_CEL.match(s):
                dia, resta = _DIA_SEMANA.get(m.group(2).lower(), m.group(2)), int(m.group(1) or 1) - 1
            elif resta > 0:
                resta -= 1
            else:
                dia = None
        if isinstance(dia, str):   # "16/3": a data do jogo adiado, escrita na linha
            d, mes = (int(v) for v in dia.split("/"))
            antes = (f"o intervalo da rodada, {dt.date.fromisoformat(x.data_entre[0]).strftime('%d/%m')} a "
                     f"{dt.date.fromisoformat(x.data_entre[1]).strftime('%d/%m/%Y')}" if x.data_intervalo and x.data_entre else
                     f"a data da rodada, {dt.date.fromisoformat(x.data).strftime('%d/%m/%Y')}" if x.data else "nenhuma data")
            x.data = dt.date(ano, mes, d).isoformat()
            x.nota = (x.nota + "; " if x.nota else "") + (
                f"data escrita na coluna \"Día\" da página ({d:02d}/{mes:02d}; jogo fora da data da rodada: o título dá {antes})")
            x.data_intervalo, x.data_entre = False, None
            n += 1
            continue
        if dia is not None and x.data and not x.data_intervalo and (d_r := dt.date.fromisoformat(x.data)).weekday() != dia:
            # RC5-415 (29/12/2026): rodada de data única ("Fecha 10 - 21 de septiembre de 2011", quarta) com o jogo noutro dia
            # da semana na coluna "Día" ("jue", Patriotas x Fortaleza): vale o dia da semana, no dia mais perto da data da
            # rodada (até 3 dias antes ou depois: um dia só da semana cabe nessa janela)
            nova = next(d_r + dt.timedelta(days=j) for j in (1, -1, 2, -2, 3, -3) if (d_r + dt.timedelta(days=j)).weekday() == dia)
            x.data = nova.isoformat()
            x.nota = (x.nota + "; " if x.nota else "") + (
                f"data pelo dia da semana da coluna \"Día\" da página ({_NOMES_DIA[dia]}), o mais perto da data da rodada "
                f"({d_r.strftime('%d/%m/%Y')}, {_NOMES_DIA[d_r.weekday()]})")
            n += 1
            continue
        if dia is None or not (x.data_intervalo and x.data_entre):
            continue
        d0, d1 = dt.date.fromisoformat(x.data_entre[0]), dt.date.fromisoformat(x.data_entre[1])
        cands = [d0 + dt.timedelta(days=j) for j in range((d1 - d0).days + 1) if (d0 + dt.timedelta(days=j)).weekday() == dia]
        if len(cands) != 1:
            continue
        x.data = cands[0].isoformat()
        x.nota = (x.nota + "; " if x.nota else "") + (
            f"data pelo dia da semana da coluna \"Día\" da página ({_NOMES_DIA[dia]}) dentro do intervalo da rodada "
            f"({d0.strftime('%d/%m')} a {d1.strftime('%d/%m/%Y')})")
        x.data_intervalo, x.data_entre = False, None
        n += 1
    return n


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
        dia_pela_coluna(e.wiki, wj, e.ano_inicio)   # D-228 com a coluna "Día" (2011)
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
        dele = lambda f: f == e.torneio or f.startswith(e.torneio + ": ") or f in e.fases_do_ano
        jogos = [x for x in jogos if dele(x.fase)]
        tabelas = [t for t in tabelas if dele(t.fase)]
        for x in [*jogos, *tabelas]:
            if x.fase not in e.fases_do_ano:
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
    """col2champ.html: temporada do pacote ("1991", "1995/96", "1997", "2021-I") -> campeão como na lista; o vice vai para
    _VICE. A linha "[2]" de 2021 (a final extra) não é título."""
    saida: dict[str, str] = {}
    for l in linhas("col2champ"):
        m = re.match(r"^(\d{4}(?:/\d{2}|-I{1,2})?)(?:\s*\[\d\])?\s+(\S.*?)\s{2,}(\S.*?)\s*$", l)
        if m:
            saida[m.group(1)] = m.group(2).strip()
            _VICE[m.group(1)] = m.group(3).strip()
    return saida


def vices() -> dict[str, str]:
    campeoes()
    return dict(_VICE)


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
