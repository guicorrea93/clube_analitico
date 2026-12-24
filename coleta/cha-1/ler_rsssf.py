"""Lê os jogos de cada edição do campeonato do Chade: trechos das páginas da RSSSF (data/coleta/cha-1/rsssf/) com o leitor
comum (rsssf_africa).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na página}.
Uso direto: python coleta/cha-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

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

# fases reconhecidas pelo título (a primeira é a fase de partida); vale para todas as edições
# (no Chade: a 1ª fase em zonas ou grupos e, depois, a fase final em liga (2017) ou o mata-mata (2018 a 2023); a 2025/26
# em pontos corridos)
FASES = [
    (r"^(First Stage|Group Stage)\b", ""),
    (r"^Final Stage\b", "Fase final"),   # (2017: a fase final de 11 clubes, em liga)
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Third Place Match|3rd Place Match)", "Disputa do 3º lugar"),   # (2018)
    (r"^Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b", "Final"),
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
        # índice de navegação no topo das fases ("Group Stage | Knockout Stage", "Group A | Group B", "Poule A | Poule B",
        # "Zône 1 | Zône 2 | ..."): o "Group A" do índice virava título de grupo; a linha fica vazia (não muda a numeração)
        if " | " in l and not re.search(r"\d-\d", l):
            saida.append("")
            continue
        # jogos anulados ("[Apr 25 - annulled]" até a linha em branco): saem da leitura; a linha fica vazia
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo ("N'Djaména", "Boule d'Or", "Eléphant de Zakouma d'Am-Timan", "AS Santé d'Abéché"): o leitor
        # comum recusa a linha em que ele é o mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é
        # lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-zÀ-ÿ])['’](?=[A-Za-zÀ-ÿ])", " ", l)
        # tabela sem os gols, com um traço no lugar ("1.Renaissance FC (N'Djaména)  12  10  1  1    -    31", 2014/15):
        # o traço era lido como "-31" pontos; sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+\s+\d+\s+\d+\s+\d+)\s+-\s+(\d+\b)", r"\1  \2", l)
        # "Poule A" (2022, 2023): o leitor comum só reconhece "Group A" como título de grupo
        l = re.sub(r"^(?:Poule|Pool) ([A-Z])(\s*\[[^\]]*\])?\s*$", r"Group \1\2", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            # (com nota: "A  lt  B   [by 1 goal?]" -> "[lt; by 1 goal?]", a marca e a nota juntas)
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[0-3 awarded; originally 2-2]", "[3-0 awarded; Tourbillon FC dns]" (2016, 2017): o leitor comum só pega o
            # placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
            # "Groupe A" (francês): o leitor comum só conhece "Group"
            l = re.sub(r"^(\s*)Groupe\b", r"\1Group", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da fase nacional: começa logo depois do título ("National Championship", 2009/10; "Championnat
    National", 2013; "Championnat National Intégral 2018" a 2023; "Championnat National 2025/26"); o topo da página repete
    os títulos num índice e os põe de novo antes de cada competição: vale o último dos primeiros 40. O fim é o FIM_SEMPRE
    (a copa, a supercopa, as ligas regionais ou a navegação do fim da página)."""
    rx = r"^(National Championship|Championnat National\b.*)\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só (a LINAFOOT 2015, rótulo 2014/15 da lista)
ANO_UNICO: dict[str, int] = {"2014/15": 2015}


# (mês, dia) do começo da temporada, quando a 1ª rodada não diz (a 2025/26 começou em 13/12/2025 com um jogo da 3ª
# rodada, adiantado; a 1ª rodada é de 20/12)
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {"2025/26": (12, 13)}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. ANO_UNICO: temporada de duas metades jogada inteira num
    ano só; INICIO_TEMPORADA: (mês, dia) do começo, quando a 1ª rodada não diz."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram a fase nacional mesmo antes de uma tabela ou jogo: as copas ("Coupe du Tchad", "Coupe
# Nationale"), a supercopa, as ligas regionais ("Regional Leagues", "Première Division (Ligue de N'Djamena)"), a 2ª
# divisão, o "Tournoi de la Paix" e a navegação do fim da página ("2017", "2024/25")
FIM_SEMPRE = (r"^(Cup Tournaments|Coupe\b|Super ?[Cc]oupe|Supercoupe|Super Cup|Regional Leagues|Tournoi\b|"
              r"Premi[èe]re Division\b|Deuxi[èe]me Division\b|Ligue de N|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
# linhas que não são jogo nem data dos jogos de baixo: "Start: Feb 7" (2014/15: os "Known results" de baixo não têm
# data) e "Played Nov 17-24 in N'Djaména" (2013)
IGNORAR: list[str] = [r"^Start:", r"^Played\b"]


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


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    if ini == 0:
        ini, _ = secao(ls)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + _limpa(list(ls[ini:fim])), ini, fim   # mantém o número da linha da página


# (página, linha inicial, linha final) dos trechos sem rodadas: as Zonas 2 e 3 de 2017 (só datas), que herdavam a
# "Round 8" da Zona 1
SEM_RODADA: list[tuple[str, int, int]] = [("tsja2017", 133, 170)]


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            # a final e as semifinais não têm rodada: o leitor comum deixava a da última "Round N" de cima (2009/10:
            # a final de 03/01/2010 saía como rodada 1)
            if x.fase in ("Final", "Semifinal", "Disputa do 3º lugar", "Quartas de final"):
                x.rodada = None
            # trechos sem rodadas, logo depois de rodadas numeradas: o leitor comum deixava a última de cima
            if any(p == pagina and a <= x.linha < b for p, a, b in SEM_RODADA):
                x.rodada = None
            # "moved match [Oct 15]" (2017, fase final): jogo adiado de rodada não dita, entre as rodadas; ficava com a
            # rodada de cima
            # (vale o título "Round N" ou "moved match" mais próximo acima do jogo)
            topo = next((trecho[k].strip().lower() for k in range(x.linha - 1, ini - 1, -1)
                         if re.match(r"^\s*(round\b|moved match\b)", trecho[k], re.I)), "")
            if topo.startswith("moved match"):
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
    """Classificação incompleta ("Final Ranking" só com a posição e os pontos, 2014/15): [{pos, nome, j, v, e, d, gp, gc,
    pts, obs}], com None no que a página não traz."""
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
        obs = " ".join(re.findall(r"\[[^\]]*\]|[A-Z][a-z]+(?:,? [A-Za-z' ]+)?$", resto))
        nums = [int(x) for x in re.findall(r"(?<![\d+-])\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))]
        if len(nums) == 1:   # "1.Gazelle FC (N'Djaména)   54  Champions": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums and nums[0] is not None else None
        pts = nums[-1] if len(nums) >= 2 else None
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j, "v": None, "e": None, "d": None,
                      "gp": None, "gc": None, "pts": pts, "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """tsjachamp.html: temporada -> (campeão, ""), um por linha ("1961/62 Renaissance FC (N'Djaména)", "2005
    Renaissance FC (N'Djaména)"), do começo da lista até a nota "NB:" (depois vêm a contagem e a lista do Chari-Baguirmi,
    que fica de fora). A lista não tem vice (só o "runners-up" de 2001/02, ano sem campeão). "unknown", "not played", "not
    held" (com o campeão do Chari-Baguirmi entre parênteses) e "abandoned" ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("tsjachamp")
    ini = next(i for i, l in enumerate(ls) if re.match(r"^1961/62\s", l))
    for l in ls[ini:]:
        if l.strip().startswith("NB:"):
            break
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"^(unknown|not played|not held|abandoned)\b", m.group(2)):
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, "")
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
