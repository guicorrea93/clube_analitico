"""Lê os jogos de cada edição da par-3: trechos da seção do 3º nível das páginas anuais da RSSSF (data/coleta/par-1/rsssf/,
só leitura) com o leitor comum (rsssf_sul) e a Wikipédia em espanhol (wikipedia_jogos.py): ela é a base das edições sem
trechos e, nas com trechos, entra com as tabelas (conferência) e só nas fases de Edicao.wiki_fases. Cópia do leitor da par-2
(linhas de ida e volta, W.O., vitórias dadas, desempates com rodadas).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}; vices().
Uso direto: python coleta/par-3/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
from edicoes import EDICOES, FIM_PADRAO, PASTA_DADOS, PASTA_URU1, Edicao  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

PROMOCAO = wikipedia_jogos.PROMOCAO

# fases reconhecidas pelo título (a primeira que casa vale); vale para todas as edições
FASES = [
    (r"(?i)^All Results", ""),
    (r"(?i)^Liguilla de no descenso", "Grupo do rebaixamento"),   # a lista de resultados vem depois das tabelas de todas as fases: começa na fase regular
    (r"(?i)^(Promotion/Relegation Playoff|Promoci[oó]n)", PROMOCAO),
    (r"(?i)^(Relegation Playoff|Relegation Match)", "Desempate do rebaixamento"),
    (r"(?i)^(Promotion Play[- ]?offs?|Playoff for promotion|Second Promotion Playoff|Repechaje|Third Promotion)", "Desempate do acesso"),
    (r"(?i)^(Championship Playoff|Playoff for the title|Final Playoff|Desempate|Tie-?break)", "Desempate do título"),
    (r"(?i)^(Torneo )?Apertura( \d{4})?\s*$", "Apertura"), (r"(?i)^(Torneo )?Clausura( \d{4})?\s*$", "Clausura"),
    (r"(?i)^(Torneo )?Intermedio( \d{4})?\s*$", "Intermedio"), (r"(?i)^(Torneo )?Competencia( \d{4})?\s*$", "Competencia"),
    (r"(?i)^(First Stage|First Phase|Regular (Season|Stage)|Group Stage|Primera fase)\b", ""),
    (r"(?i)^(Second Stage|Second Phase|Segunda fase)\b", "Segunda fase"),
    (r"(?i)^(Fourth Place Playoff|Playoff First Place Serie [A-Z]|First Phase Playoff|Playoff)\s*:?\s*$", "Desempate da vaga"),
    (r"(?i)^Second Place Playoff", "Desempate do 2º lugar"),
    (r"(?i)^(Liguilla|Championship Group|Final Group|Final Round|Final Stage|Octogonal|Hexagonal|Pentagonal|Cuadrangular)",
     "Fase final"),
    (r"(?i)^(Relegation Group|Relegation Round)", "Grupo do rebaixamento"),
    (r"(?i)^(Quarter[- ]?finals?|Cuartos de final)\b", "Quartas de final"),
    (r"(?i)^(Semi[- ]?finals?|Semifinales)\b", "Semifinal"),
    (r"(?i)^(Final(?!\s*(Table|Tournament|Group|Standing|phase|stage|Ranking|Round))|Final \[|Finals?\s*$)", "Final"),
    (r"(?i)^Championship Final", "Final"),   # par-2 (2005)
]

# torneio dentro da temporada com prefixo na fase ("Competencia", "Competencia: Final", 2022 em diante); o título da fase
# regular ou do playoff de acesso fecha o torneio
TORNEIOS = [(r"^(Torneo Apertura|First Stage \(Torneo Apertura\))$", "Apertura"),
            (r"^(Torneo Clausura|Second Stage \(Torneo Clausura\))$", "Clausura"),
            (r"^Second Stage \(Torneo Finalizaci[oó]n\)$", "Finalización"),
            (r"^Primera Etapa( \(First Stage\))?$", "Primera etapa"), (r"^Segunda Etapa( \(Second Stage\))?$", "Segunda etapa")]
FECHA = r"^(Aggregate Table|Relegation Table|Topscorers \((Apertura|First)|Liguilla)"


def _torneios(ls: tuple[str, ...], ini: int, fim: int) -> dict[int, str]:
    torneio, por_linha = "", {}
    for i in range(ini, fim):
        s = ls[i].strip()
        if re.match(FECHA, s, re.I):
            torneio = ""
        else:
            for rx, nome in TORNEIOS:
                if re.match(rx, s):
                    torneio = nome
        por_linha[i] = torneio
    return por_linha


def _vitoria_dada(x: rsssf_sul.Jogo) -> None:
    """(Da col-1.) "[awarded 1-1 win to Rocha]", "[win awarded to Atenas; goal records unchanged]": pontos para um lado, os
    gols do campo contam na tabela. Vira W.O. (wo_m/wo_v) com o placar de campo, como a tabela conta."""
    if x.gm_of is None and x.especial == "awd" and (m := re.match(r"^\s*(\d{1,2})\s*-\s*(\d{1,2}) to \w", x.nota)):
        x.gm_of, x.gv_of = int(m.group(1)), int(m.group(2))
        return
    if re.search(r"award(ed)? of (a )?win to .{2,40}? annulled", x.nota, re.I):
        x.especial = "" if x.gm is not None else x.especial
        return
    # par-3 (2006): "[points awarded to Resistencia]"
    m = re.search(r"(?:awarded (?:(\d{1,2})\s*-\s*(\d{1,2}) )?(?:a )?win to|win awarded to|points awarded to)\s+(.+?)"
                  r"(?:\s+(?:as|because|since|for|after|due|with)\b|\s*\(|[;,.\]]|$)", x.nota, re.I)
    if not m:
        return
    quem = rsssf_sul.chave(m.group(3)).split()
    casa = bool(quem) and quem[0] in rsssf_sul.chave(x.mandante).split()
    fora = bool(quem) and quem[0] in rsssf_sul.chave(x.visitante).split()
    if casa == fora:
        return
    if m.group(1):
        x.gm, x.gv = int(m.group(1)), int(m.group(2))
    elif x.gm is None and (mo := re.search(r"originally (\d{1,2})\s*-\s*(\d{1,2})", x.nota, re.I)):
        x.gm, x.gv = int(mo.group(1)), int(mo.group(2))
    x.gm_of = x.gv_of = None
    x.especial = "wo_m" if casa else "wo_v"


def _desempates(ls: tuple[str, ...], ini: int, fim: int, fases: list[tuple[str, str]]) -> dict[int, str]:
    """Por linha: a fase de desempate em vigor pelo último título de fase do trecho ("Promotion Playoff", "Relegation Playoff"),
    sem voltar à regular nas rodadas ("Round 1") nem nas tabelas; "" quando o último título não é de desempate."""
    atual, saida = "", {}
    for i in range(ini, fim):
        s = ls[i].strip()
        if s and not rsssf_sul._jogo(ls[i]) and not rsssf_sul.linha_tabela(ls[i]) and \
                not re.match(r"(?i)^(round|fecha|final table|table|\[|first leg|second leg|third leg|nb:)", s):
            nova = next((f for rx, f in fases if re.match(rx, s)), None)
            if nova is not None:
                atual = nova if nova.startswith("Desempate") else ""
        saida[i] = atual
    return saida


def _fase(base: str, torneio: str) -> str:
    if not torneio or base == torneio:
        return base
    # ecu-2: "Second Stage (Torneo Finalización)" é o próprio torneio, não uma 2ª fase dentro dele
    return torneio if base in ("", "Segunda fase") else f"{torneio}: {base}"


_TOK = r"(\d{1,2}-\d{1,2}|w/o|o/w|n/p)"
_DUPLO = re.compile(r"^\s*(\S.*?\S)\s+-\s+(\S.*?\S)\s{2,}" + _TOK + r"(?:\s+" + _TOK + r")?(?:\s+\[[^\]]*\]?)?\s*$", re.I)
_RODADAS = re.compile(r"(?i)^\s*Round\s+(\d+)\s*,\s*(\d+)\b")
# (página, linha) -> (mandante, visitante, gm, gv, especial, rodada): a volta das linhas de ida e volta e a ida que é W.O.
VOLTAS: dict[tuple[str, int], tuple] = {}
IDAS: dict[tuple[str, int], tuple] = {}


def _arquivo(pagina: str) -> Path:
    return PASTA_DADOS / "rsssf" / f"{pagina}.html" if pagina == "para3champ" else PASTA_URU1 / f"{pagina}.html"


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo), o
    travessão trocado por hífen e as linhas de ida e volta reduzidas ao jogo de ida (a volta vai para VOLTAS)."""
    ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_sul.texto(_arquivo(pagina))]
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in ls[n], f"{pagina}:{n} mudou: {ls[n]!r}"
            ls[n] = ls[n].replace(antes, depois)
    ida = volta = None
    for k, l in enumerate(ls):
        if m := _RODADAS.match(l):
            ida, volta = int(m.group(1)), int(m.group(2))
            ls[k] = f"Round {m.group(1)}"
            continue
        if m := re.match(r"(?i)^\s*Round\s+(\d+)\s*$", l):
            ida, volta = int(m.group(1)), None
        if (m := _DUPLO.match(l)) and not rsssf_sul.linha_tabela(l):
            a, b = m.group(1).strip(), m.group(2).strip()
            t1, t2 = m.group(3), m.group(4)
            if re.fullmatch(r"\d{1,2}-\d{1,2}", t1):
                ls[k] = f"{a}   {t1}   {b}"
            else:   # W.O. (ou não jogado) na ida: o jogo entra à parte
                ls[k] = ""
                if (g := _placar(t1, False)) is not None:
                    IDAS[(pagina, k)] = (a, b, *g, ida)
            if t2 and (g := _placar(t2, True)) is not None:
                VOLTAS[(pagina, k)] = (b, a, *g, volta)
    return tuple(ls)


def _placar(tok: str, volta: bool) -> tuple[int | None, int | None, str] | None:
    """Placar de uma linha de ida e volta, escrito do lado do clube da esquerda (A-B), para o jogo (mandante, visitante):
    na ida o mandante é A; na volta, B. "w/o": vitória de A por W.O.; "o/w": de B. Não jogado ("n/p", "-"): None."""
    if m := re.fullmatch(r"(\d{1,2})-(\d{1,2})", tok):
        x, y = int(m.group(1)), int(m.group(2))
        return (y, x, "") if volta else (x, y, "")
    if tok.lower() in ("w/o", "o/w"):
        ganha_a = tok.lower() == "w/o"
        return None, None, ("wo_v" if ganha_a else "wo_m") if volta else ("wo_m" if ganha_a else "wo_v")
    return None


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


def ler(e: Edicao) -> tuple[list[rsssf_sul.Jogo], list[rsssf_sul.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
        # a linha final da edição é o teto: o trecho para antes, no primeiro título de outra divisão (3ª, amadora, OFI)
        fim = min(fim, fim_padrao(ls, ini)) if fim is not None else fim_padrao(ls, ini)
        trecho = [""] * ini + list(ls[ini:fim])   # mantém o número da linha da página
        j, t = rsssf_sul.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES)
        tor = _torneios(ls, ini, fim)
        desemp = _desempates(ls, ini, fim, e.fases + FASES)
        for x in [*j, *t]:
            if x.fase == "" and desemp.get(x.linha):   # o leitor comum volta à fase regular no "Round 1" do desempate
                x.fase = desemp[x.linha]
            x.fase = _fase(x.fase, tor.get(x.linha, ""))
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            _vitoria_dada(x)
        # jogos das linhas de ida e volta que o leitor comum não vê (a volta; a ida que é W.O.): fase e grupo do jogo lido mais
        # perto antes da linha (o da própria linha, quando a ida tem placar)
        lidos = sorted(j, key=lambda x: x.linha)
        extras = []
        for dic, suf in ((IDAS, ""), (VOLTAS, "v")):
            for (pg, k), (m_, v_, gm, gv, esp, rod) in dic.items():
                if pg != pagina or not ini <= k < fim:
                    continue
                base = next((x for x in reversed(lidos) if x.linha <= k), lidos[0] if lidos else None)
                extras.append(rsssf_sul.Jogo(linha=k, mandante=m_, visitante=v_, gm=gm, gv=gv, especial=esp, rodada=rod,
                                             fase=base.fase if base else "", grupo=base.grupo if base else "",
                                             texto=f"{pagina}:{k}{suf}"))
        jogos += j + extras
        tabelas += t
    if e.wiki is not None:   # com trechos, as fases de wiki_fases vêm só da Wikipédia (as da página saem)
        wj = wikipedia_jogos.jogos(e.wiki)
        if e.wiki_jogos:   # par-2 (2011): fase regular do anexo; da página da temporada, só as outras fases (a final)
            ja = wikipedia_jogos.jogos(e.wiki_jogos)
            # o anexo traz cada jogo duas vezes: o resumo da "Rueda" (sem rodada; a data às vezes um dia fora, pelo rowspan)
            # e o detalhe de cada rodada (data do jogo): fica o detalhe
            wj = [x for x in ja if x.rodada is not None] + [x for x in wj if x.fase]
        if e.trechos:
            wf = e.wiki_fases or set()
            jogos = [x for x in jogos if x.fase not in wf] + [x for x in wj if x.fase in wf]
        else:
            jogos += wj
        # tabelas de classificação da página da Wikipédia (mais de 30 linhas não é classificação)
        tabelas += [t for t in wiki_tabelas.tabelas(e.wiki) if len(t.linhas) <= 30]
    for pagina, ini, fim in e.tabelas:   # página que só tem as tabelas
        ls = linhas(pagina)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        tabelas += rsssf_sul.ler([""] * ini + list(ls[ini:fim]), e.ano_inicio, e.ano_fim, fases=e.fases + FASES)[1]
    jogos = [x for x in jogos if not x.fase.startswith("Clasificación a la Copa")]
    for x in jogos:
        x.fase = e.renomeia.get(x.fase, x.fase)
    _data_repetida(jogos)
    if e.so_tabelas and e.wiki and e.wiki.endswith("-seg"):   # Segunda de 1983-1988: só as tabelas da fase final (as das
        tabelas = [t for t in tabelas if not t.fase.startswith("Zona")]   # zonas provinciais têm clubes amadores)
    if e.etapa:   # edição de uma etapa: só os jogos e as tabelas dela ("Apertura", "Apertura: Fase final")
        dela = lambda f: f == e.etapa or f.startswith(e.etapa + ": ")
        jogos = [x for x in jogos if dela(x.fase)]
        tabelas = [t for t in tabelas if dela(t.fase)]
    return jogos, tabelas


def _data_repetida(jogos: list[rsssf_sul.Jogo]) -> None:
    """Wikipédia (2012, 2015): a página dá a uma rodada a data de uma rodada anterior (2012: a 28ª com a data da 26ª) e um clube
    fica com dois jogos no mesmo dia. A data dos jogos da rodada de depois que caem nesse dia sai (sem outra fonte, não dá para
    saber a certa)."""
    por = {}
    for x in jogos:
        if x.texto.startswith("wiki") and x.rodada is not None and x.data:
            por.setdefault(x.rodada, []).append(x)
    for r in sorted(por):
        dias = {(c, y.data) for q in por if q < r for y in por[q] for c in (y.mandante, y.visitante)}
        ruins = {x.data for x in por[r] if (x.mandante, x.data) in dias or (x.visitante, x.data) in dias}
        for x in por[r]:
            if x.data in ruins:
                x.nota = "; ".join(n for n in (x.nota, f"sem data: a Wikipédia dá {x.data}, dia de outra rodada em que um dos clubes já joga") if n)
                x.data = None


def ranking(e: Edicao) -> list[tuple[int, str, str]]:
    """par-3 (2004): a "Final Standing" da RSSSF, só com os jogos e os pontos (" 1 Silvio Pettirossi   28  58 Champion,
    Promoted"): [(posição, nome, nota)], na ordem da página (a numeração dela repete o 12; vale a ordem das linhas). A nota
    fica "Promoted" ou "Relegated"."""
    if not e.ranking:
        return []
    pagina, ini, fim = e.ranking
    saida = []
    for l in linhas(pagina)[ini:fim]:
        m = re.match(r"^\s*(\d+)\s+(\S.*?)\s+\d+\s+\d+\b\s*(.*)$", l)
        if m:
            nota = "Relegated" if "Relegated" in m.group(3) else "Promoted" if "Promoted" in m.group(3) else ""
            saida.append((len(saida) + 1, m.group(2).strip(), nota))
    return saida


def ranking_numeros(e: Edicao) -> dict[str, tuple[int, int, int]]:
    """PAR3-001 (parecer de 23/12/2026, item 2): {nome: (jogos, pontos, ajuste)} da "Final Standing" (2004: " 2 General Díaz
    28  53 (-1)"); o "(-n)" é a punição (General Díaz -1, Atlético Colegiales -6)."""
    if not e.ranking:
        return {}
    pagina, ini, fim = e.ranking
    saida = {}
    for l in linhas(pagina)[ini:fim]:
        m = re.match(r"^\s*(\d+)\s+(\S.*?)\s+(\d+)\s+(\d+)\b\s*(.*)$", l)
        if m:
            aj = re.search(r"\(\s*-\s*(\d{1,3})\s*\)", m.group(5))
            saida[m.group(2).strip()] = (int(m.group(3)), int(m.group(4)), -int(aj.group(1)) if aj else 0)
    return saida


_VICE: dict[str, str] = {}


def campeoes() -> dict[str, str]:
    """para3champ.html (1939-2025): temporada -> campeão como na lista, só a da região de Assunção (as listas do interior,
    "Interior Champions" e "Primera División Nacional B", ficam de fora); "not held", "not finished" e "cancelled" ficam de
    fora. A lista não tem vice: ele vem da Wikipédia (campeoes_wiki), em vices()."""
    saida: dict[str, str] = {e.temporada: e.campeao_rsssf for e in EDICOES if e.campeao_rsssf}
    for l in linhas("para3champ"):
        if re.match(r"(?i)^\s*Interior Champions", l):
            break
        m = re.match(r"^(\d{4})\s{2,}(\S.*?)\s*$", l)
        if not m or re.search(r"(?i)not (held|finished|played)|cancelled", m.group(2)):
            continue
        saida.setdefault(m.group(1), re.sub(r"\s*\[.*$", "", m.group(2)).strip())
    _VICE.update({e.temporada: e.vice for e in EDICOES if e.vice})
    return saida


# vices da lista da Wikipédia que não entram (o motivo vai para o relatório pelas EXPLICACOES)
VICE_FORA: set[str] = set()


def vices() -> dict[str, str]:
    """Vice de cada edição: o da edição (Edicao.vice) ou o da Wikipédia em espanhol (ficha da temporada; antes de 2005, a
    lista do artigo geral), menos os de VICE_FORA."""
    campeoes()
    from campeoes_wiki import vices as vw
    saida = dict(_VICE)
    for t, v in vw().items():
        if t not in VICE_FORA and v:
            saida.setdefault(t, v)
    return saida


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
        print(f"{e.temporada:16s} {len(js):4d} jogos  {len(ts):2d} tabelas  fases {fases}")
