"""Lê os jogos de cada edição do campeonato nacional de Madagascar: o trecho da fase nacional (Ligue des Champions, THB
Champions League, Pro League, Pureplay Football League) de cada página da RSSSF (data/coleta/mad-1/rsssf/), com o leitor
comum (rsssf_africa), e o calendário do ogol (2ª fonte, em outras_fontes).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/mad-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (em Madagascar: até 2019, a fase nacional entre os campeões regionais, em duas a quatro fases de grupos em sedes
# diferentes e uma fase final ("Final Stage", "Groupe des As", "Carré des As", "Poule des As") ou semifinais e final;
# de 2021 em diante, conferências Norte e Sul e o "Championship Playoff" em mata-mata)
FASES = [
    (r"^(First (Round|Stage|Group Stage|Phase)|Phase 1|Regular Stage|Group Stage|Pro League)\b", ""),
    (r"^(Second (Round|Stage|Group Stage|Phase)|Phase 2)\b", "Segunda fase"),
    (r"^(Third (Round|Stage|Phase)(?! \(Carr))\b", "Terceira fase"),
    (r"^(Final Stage|Final Tournament|Poules? des As|Carr[ée] d(?:es |.)As|Third Phase \(Carr|Division 1\s*$)", "Fase final"),
    (r"^Relegation Playoff\b", "Grupo do rebaixamento"),
    # (o "Championship Playoff" de 2021 é um quadrangular; de 2021/22 em diante, mata-mata: as "Quarterfinals" de baixo
    # mudam a fase)
    (r"^Championship Playoff\b", "Fase final"),
    # desempate de um grupo ("Poule H Playoff", "First Place Playoff", "Playoff [Sep 8]", o "Playoff" de três clubes da
    # Vondrona F de 2010)
    (r"^(Poule|Group) \w+ Playoff\b|^(\w+ Place )?Playoff\b(?!\s*Stage)", "Desempate"),
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Final Replay)\b", "Final"),
    (r"^(Championship Final|Final(?!\s*(Table|Stage|tables|Tournament|Ranking))\b)", "Final"),
]


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo;
    explicacoes.TROCA_FAIXA, as grafias que mudam de clube num trecho da página) e os formatos da página levados ao do
    leitor comum."""
    from explicacoes import CONSERTA_TEXTO, TROCA_FAIXA
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for n, l in enumerate(ls):
        l = l.replace("\t", "    ")
        # nome com apóstrofo ("Akon'Ambatomena", "Japan Actuel's", "Lazan’Antalaha", "Zanak'Ala"): o leitor comum recusa
        # a linha em que ele é o mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o
        # clube() aceita os dois)
        # ("Herin' i Sambava", "Ajesaia Analamanga": com o espaço depois, o apóstrofo só sai)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        l = re.sub(r"(?<=[A-Za-z])['’](?= [a-z])", "", l)
        # título de fase com as datas ("Second Stage (Oct 16-24 at Toamasina)"): o "16-24" era lido como placar
        l = re.sub(r"^((?:First|Second|Third|Final) (?:Stage|Round|Phase)\b[^\[]*?\d)-(\d)", r"\1 to \2", l)
        # campanha do clube que desistiu, na linha de baixo do nome ("   record at withdrawal:  ..."): sai
        if re.match(r"^\s+record at \w+:", l):
            saida.append("")
            continue
        # grupos: "Vondrona A" (malgaxe, 2010 a 2019), "Poule A", "Groupe A", "GRoup C", "Pool A": o leitor comum só
        # reconhece "Group A" como título de grupo (o local entre parênteses fica: "Group B (at Fianarantsoa)")
        l = re.sub(r"^(?:Vondrona|Poule|Poules|Pool|Groupe|GRoup)\s+([A-Z]\d?|\d{1,2})\b(?!\s+Playoff)", r"Group \1", l)
        # conferências (2021 em diante): "Conference Nord", "Conférence Sud", "Conference Centre" viram os grupos N, S e
        # C (com a data, quando vem: "Conférence Nord [Feb 4]"); a linha de índice "Conference Nord | Conference Sud |
        # ..." não
        if "|" not in l:
            l = re.sub(r"^Conf[ée]rence\s+(Nord|Sud|Centre)\b",
                       lambda m: f"Group {dict(Nord='N', Sud='S', Centre='C')[m.group(1)]}", l)
        # tabela com a cidade depois dos números ("3.Clube  26 12 9 5 33-23 45  (Cidade)"): a cidade vai para junto
        # do nome
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?)(\s+\d+(?:\s+\d+){3}\s+\d+-\s*\d+\s+\d+)\s+(\([^)]+\))(.*)$", r"\1 \3\2\4", l)
        # empates com pênaltis (2010 a 2012: "5  4  0/1  0 10- 3 13", vitórias, empates com vitória / com derrota nos
        # pênaltis, derrotas): viram os empates juntos, com a divisão na nota (a tabela dá 2 pontos ao empate ganho nos
        # pênaltis e 1 ao perdido; no desempate de 2010, 3 e 0)
        m = re.match(r"^(\s*\d{1,2}\.\s*\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)/(\d+)\s+(\d+)\s+(\d+-\s*\d+)\s+(\d+)(.*)$", l)
        if m:
            e = int(m.group(4)) + int(m.group(5))
            l = (f"{m.group(1)}  {m.group(2)} {m.group(3)} {e} {m.group(6)} {m.group(7)} {m.group(8)}"
                 f"  [{m.group(4)} empates com vitória nos pênaltis, {m.group(5)} com derrota]{m.group(9)}")
        # linha de tabela empatada com a de cima, sem o número da posição ("   FC Ilakaka (Ihorombe)   2  1  1  0  1- 0
        # 4", 2010): o leitor comum a lia como outra tabela; leva a posição da de cima
        # (o traço entre os classificados e os outros fica no meio: "- - - -")
        acima = next((x for x in reversed(saida[-3:]) if not re.match(r"^[-\s]*$", x) or not x.strip()), "")
        if (m := re.match(r"^\s{2,}([A-Za-z0-9]\S.*?\s+\d+\s+\d+\s+\d+(?:/\d+)?\s+\d+\s+\d+-\s*\d+\s+\d+.*)$", l)) and \
                (ma := re.match(r"^\s*(\d{1,2})\.", acima)):
            l = f"{int(ma.group(1)):2d}.{m.group(1)}"
            m2 = re.match(r"^(\s*\d{1,2}\.\s*\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)/(\d+)\s+(\d+)\s+(\d+-\s*\d+)\s+(\d+)(.*)$", l)
            if m2:
                e = int(m2.group(4)) + int(m2.group(5))
                l = (f"{m2.group(1)}  {m2.group(2)} {m2.group(3)} {e} {m2.group(6)} {m2.group(7)} {m2.group(8)}"
                     f"  [{m2.group(4)} empates com vitória nos pênaltis, {m2.group(5)} com derrota]{m2.group(9)}")
        # nome que começa com número numa linha de tabela (" 2.3FB Toliara  2  1  1  0  5- 2  4", "3FA Antalaha"): o
        # leitor comum não aceita; ganha um "#" na frente, que o ler() tira do nome lido
        l = re.sub(r"^(\s*\d{1,2}\.\s*)(?=\d[A-Za-z])", r"\1#", l)
        # nota entre o nome e os números numa linha de tabela (" 6.Clube  [-3] 19  5 ..."): sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # região entre colchetes ("Top Foot [Analamanga]"): vira parênteses (o clube() ignora; o leitor tomava por nota)
        l = re.sub(r"(?<=\w)\s+\[(Analamanga|Alaotra Mangoro|Amoron.i Mania|Analanjirofo|Androy|Anosy|Atsimo Andrefana|"
                   r"Atsimo Atsinanana|Atsinanana|Betsiboka|Boeny|Bongolava|Diana|Ihorombe|Itasy|Haute Matsiatra|"
                   r"Ht\. Matsiatra|Matsiatra Ambony|Melaky|Menabe|Sava|Sofia|Vakinankaratra|Vatovavy[ -]Fitovinany)\]",
                   r" (\1)", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido (a nota "[bt]" fica no jogo)
            # (com a linha recuada também: " FC2A Amboasary Atsimo   bt  EFFI PMU Itasy", 2005)
            l = re.sub(r"^(\s*[^\s\[].*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "A  o/w  B" (o mandante não compareceu; vitória do visitante) e "A  w/o  B" sem placar dado na nota (vitória
            # do mandante): o leitor comum só conhece "w/o" e dá a vitória pelo placar da nota
            if not re.search(r"award", l, re.I):
                l = re.sub(r"^(\s*[^\s\[].*?)\s+o/w\s+(\S.*?)(\s*\[.*)?$", lambda m: f"{m[1]}  l-w  {m[2]}  [w/o"
                           + (f"; {m[3].strip()[1:]}" if m[3] else "]"), l)
                l = re.sub(r"^(\s*[^\s\[].*?)\s+[wW]/o\s+(\S.*?)(\s*\[.*)?$", lambda m: f"{m[1]}  w-l  {m[2]}  [w/o"
                           + (f"; {m[3].strip()[1:]}" if m[3] else "]"), l)
            # "[3-0 awarded; ...]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}),? awarded", r"[awarded \1-\2", l)
            # "SOE   drw AS Jirama": empate sem placar
            l = re.sub(r"^(\s*[^\s\[].*?)\s+draw\s+(\S.*)$", r"\1  drw  \2", l)
        # "COSRM 21" (2006, 2007): o número no fim do nome quebra a linha da tabela; com o hífen ela é lida (a chave do
        # nome é a mesma)
        l = re.sub(r"\bCOSRM 21\b", "COSRM-21", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    for (pg, ini, fim), trocas in TROCA_FAIXA.items():
        if pg == pagina:
            for k in range(ini, fim):
                for rx, novo in trocas:
                    saida[k] = re.sub(rx, novo, saida[k])
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da fase nacional: começa logo depois do título ("National Championship", "Ligue des champions
    2005", "THB Champions League 2010", "THB Champion's League 2009", "Pro League 2021", "Pureplay Football League
    2024"); de 2009 em diante o topo repete os títulos num índice e põe a liga de novo: vale o último dos 40 primeiros.
    O fim é o FIM_SEMPRE (a copa, as ligas regionais ou outra competição)."""
    rx = (r"^(National Championship|Ligue des champions \d{4}.*|THB Champion.?s League\b.*|Pro League \d{4}(/\d{2})?|"
          r"Pureplay Football League \d{4}(/\d{2})?)\s*$")
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip(), re.I)]
    return (cab[-1] + 1 if cab else 0), None


# títulos que encerram a fase nacional mesmo antes de uma tabela ou jogo: a copa, as ligas regionais, a 2ª divisão de
# 2019 e a navegação do fim da página ("2004", "list of champions")
FIM_SEMPRE = (r"^(Telma Coupe|Yas Coupe|Coupe\b|Cups? \d{4}|Madagascar Cups?\b|Super Coupe|Regional (Championship|Leagues?)\b|"
              r"Provincial Championship|ALFA\b|Analamanga League|NB: there are \(theoretically\)|Division 2\s*$|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
# linhas que não são jogo
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição (a copa e as ligas
    regionais, em qualquer ponto)."""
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
        if re.match(FIM_PADRAO, s, re.I) and not rsssf_africa._jogo(ls[i]):   # (jogo com "Analamanga" no nome não)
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


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    if ini == 0:
        ini, _ = secao(ls)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + _limpa(list(ls[ini:fim])), ini, fim   # mantém o número da linha da página


# temporadas com rótulo de duas metades jogadas inteiras num ano só
ANO_UNICO: dict[str, int] = {}
# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos), com os jogos da edição inteira."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    for t in tabelas:   # (o "#" posto na frente do nome que começa com número: "#3FB Toliara")
        for r in t.linhas:
            r["nome"] = r["nome"].lstrip("#")
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos([x for x in jogos if not x.texto.startswith("ogol")], e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (só posição, ou posição, jogos e pontos): [{pos, nome, j, v, e, d, gp, gc, pts, obs}],
    com None no que a página não traz."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    for l in linhas(pagina)[ini:fim]:
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        if not m:
            continue
        cheia = rsssf_africa.linha_tabela(l)
        if cheia:
            saida.append({**cheia, "obs": cheia.get("obs", "")})
            continue
        nome, resto = m.group(2).strip(), (m.group(3) or "")
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": None, "v": None, "e": None, "d": None,
                      "gp": None, "gc": None, "pts": None, "obs": resto.strip()})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """madagchamp.html: temporada -> (campeão, ""), um por linha ("1960    Racing Club (Antananarivo)"), de "National
    Championship" em diante (antes, o regional de Antananarivo, fora do escopo) até a contagem ("Number of Titles"). A
    lista não tem vice. "not known", "no competition" e "abandoned" ficam de fora (as temporadas sem campeão)."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("madagchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "National Championship")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not known|no competition|abandoned", m.group(2)):
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, "")
    return saida


# ------------------------------------------------------------------------------------------------ ogol

def ogol_jogos(e: Edicao) -> list[rsssf_africa.Jogo]:
    """(o ogol não é a base de nenhuma edição: só a 2ª fonte, em outras_fontes)"""
    return []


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
        tr = ", ".join(f"{p}:{a}-{b}" for p, a, b in [(p, *(_trecho(p, a, b)[1:])) for p, a, b in e.trechos])
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:8]}  "
              f"fases {fases}  [{tr}]")
