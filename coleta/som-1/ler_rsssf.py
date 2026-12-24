"""Lê os jogos de cada edição do campeonato da Somália: trechos das páginas da RSSSF (data/coleta/som-1/rsssf/) com o
leitor comum (rsssf_africa), a classificação incompleta de 2003 e a lista de campeões; e o calendário do ogol (2ª fonte).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")}.
Uso direto: python coleta/som-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira é a fase de partida); na Somália a liga é de turno e returno, com o
# play-off do rebaixamento (2011, 2014/15) e o do título (2021) depois
FASES = [
    (r"^Relegation Play-?off\b", "Desempate do rebaixamento"),
    (r"^Championship Play-?off\b", "Desempate do título"),
]


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    anulado = False
    for l in ls:
        l = l.replace("\t", "    ")
        # jogos anulados em bloco ("[Apr 25 - annulled]" até a linha em branco): saem da leitura; a linha fica vazia para
        # não mudar a numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo: o leitor comum recusa a linha em que ele é o mandante (protege de "58' Kempes"); sem o
        # apóstrofo a linha é lida
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # 2003: tabela com os pontos e, entre colchetes, a campanha sem os gols (" 1.Elman FC   36  Champions  [14 11  3
        # 0 ?]"): vira " 1.Elman FC  14 11 3 0  36  Champions" (a classificação incompleta, ler_rsssf.parcial)
        m = re.match(r"^(\s*\d{1,2}\.\S.*?)\s{2,}(\d+)(\s.*?)?\s*\[(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*\?\]\s*$", l)
        if m:
            l = f"{m.group(1)}  {m.group(4)} {m.group(5)} {m.group(6)} {m.group(7)}  {m.group(2)}  {(m.group(3) or '').strip()}"
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo (com nota:
            # "B/Telecom  bt  SITT  [1-0?]" -> "[bt; 1-0?]")
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "Horseed  awd Mogadishu City  [awarded to Horseed, MCC dns]" (2021): vitória dada sem placar; o leitor lia
            # derrota para os dois. Vira "w-l" / "l-w" pelo nome do vencedor na nota
            m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s+(\[awarded to ([^;,\]]+).*)$", l)
            if m:
                lado = "w-l" if rsssf_africa.chave(m.group(4))[:5] == rsssf_africa.chave(m.group(1))[:5] else "l-w"
                l = f"{m.group(1)}  {lado}  {m.group(2)}  {m.group(3)}"
            # "[0-3 awarded; ...]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("First Division", 2011 e 2012; "First Division
    2013/14", até 2016/17; "Somali Premier League 2018", de 2018 em diante); as páginas repetem o título no índice do topo
    e o põem de novo antes da liga: vale o último dos primeiros 40. O fim é o FIM_SEMPRE / FIM_PADRAO (a copa ou outra
    competição)."""
    rx = r"^(First Division|Somali Premier League)( \d{4}(/\d{2})?)?\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. Em 2004/06 as datas trazem o ano escrito."""
    rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, None)


# títulos que encerram o campeonato mesmo antes de uma tabela ou jogo: as copas (General Da'ud Cup, Super Cup, One Day
# Cup, Independence Cup, Eng Yariisow Cup), a 2ª e a 3ª divisões ("Second Division", "Third Division", "Division One"),
# os torneios entre estados e regiões, as ligas de Puntland e de Jubbaland e a navegação do fim da página ("2010",
# "2004/06", "list of champions")
FIM_SEMPRE = (r"^(General Da.?ud Cup|Super Cup|One Day Cup|Independence Cup|Koob\w*\b|Eng Yarii?sow|Second Division|"
              r"Third Division|Division One|Inter-?state|Regional (Football League|State)|Puntland|Horyaalka|Jubbaland|"
              r"Banaadir Region|Football Tournament|\d{4}(/\d{2,4})?(\s*\(.*\))?\.?\s*$|list of (cup )?(champions|winners)|"
              r"About this document)")
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois do começo do trecho, que abre outra competição (FIM_SEMPRE em qualquer ponto; FIM_PADRAO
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


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    if ini == 0:
        ini, _ = secao(ls)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + list(ls[ini:fim]), ini, fim   # mantém o número da linha da página


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            if x.fase.startswith("Desempate"):   # o play-off vem depois da última rodada: não é dela
                x.rodada = None
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (2003: posição, jogos, vitórias, empates, derrotas e pontos, sem os gols): [{pos, nome, j,
    v, e, d, gp, gc, pts, obs}], com None no que a página não traz."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    for l in linhas(pagina)[ini:fim]:
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*(.*)$", l)
        if not m:
            continue
        j, v, em, d, pts = (int(x) for x in m.groups()[2:7])
        assert v + em + d == j, l
        saida.append({"pos": int(m.group(1)), "nome": m.group(2).strip(), "cidade": None, "j": j, "v": v, "e": em, "d": d,
                      "gp": None, "gc": None, "pts": pts, "obs": m.group(8).strip()})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """somachamp.html: temporada -> (campeão, ""), um por linha ("1967    Somali Police (Mogadishu)   [aka Booliska]"), de
    "since independence" em diante (antes, a era colonial e a tutela da ONU, fora do escopo) até a contagem ("Number of
    Titles"). A lista não tem vice. "not known", "unknown" e "not played (?)" ficam de fora; "2004-06" é a 2004/06
    (edicoes.ROTULO_LISTA)."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("somachamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "since independence")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not known|unknown|not played|not held", m.group(2)):
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        assert t in temporadas, t
        saida[t] = (nome, "")
    return saida


# ------------------------------------------------------------------------------------------------ ogol

def _ogol_por_ano() -> dict[int, list[dict]]:
    """Jogos do ogol por edição (id da edição do ogol)."""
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:5]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
