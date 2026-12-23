"""Lê os jogos de cada edição do campeonato de Serra Leoa: trechos das páginas da RSSSF (data/coleta/sle-1/rsssf/) com o
leitor comum (rsssf_africa) e as tabelas publicadas, que são a conferência.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")} da lista da RSSSF.
Uso direto: python coleta/sle-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

import re
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
import rsssf_africa  # noqa: E402
from edicoes import EDICOES, FIM_PADRAO, PASTA_DADOS, Edicao  # noqa: E402

PASTA = PASTA_DADOS / "rsssf"

# fases reconhecidas pelo título (a primeira é a fase de partida); vale para todas as edições
# (em Serra Leoa: o mata-mata de 1980 a 1982 e de 2005; os grupos de 1992 e de 1999/2000, com a 2ª fase e a fase final;
# turno único ou turno e returno nos outros anos)
FASES = [
    (r"^(Second Round)\s*$", ""),                                   # 1992: os grupos de Makeni e de Bo (a 1ª fase com jogos)
    (r"^(Final Round|Final Phase)\b", "Fase final"),                # 1992 (sem jogos) e 1999/2000
    (r"^Second Phase\b", "Eliminatórias"),                          # 1999/2000: os pares entre os grupos de Freetown
    (r"^(Third Place Match|\w+ Place Match)", "Jogos de classificação"),   # 1981
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Championship Final|Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)",
     "Final"),
]


# cabeçalhos de data com dois dias ou com o dia incerto (as rodadas espalhadas): os jogos de baixo ficam sem data, com o
# texto na nota (o leitor comum pegava o primeiro dia)
_DATA_INCERTA = re.compile(r"^\[(?P<d>[A-Z][a-z]{2} \d{1,2}(?:,\d{1,2}\??| or \d{1,2}|-[A-Z][a-z]{2} \d{1,2}))\]\s*$")
# data no começo da linha do jogo ("16-10-82 Real Republicans   bt  Bo District", 1982): sai da linha e vira a data do
# jogo (ver datas_no_comeco)
_RE_DATA_COMECO = re.compile(r"^(\s*)(\d{1,2})-\s?(\d{1,2})-(\d{2})\s+(?=\S)")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for n, l in enumerate(ls):
        l = l.replace("\t", "    ")
        for (pg, k), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
            if pg == pagina and k == n:
                assert antes in l, f"{pagina}:{n} mudou: {l!r}"
                l = l.replace(antes, depois)
        # a data no começo da linha do jogo sai (vai para o jogo pelo datas_no_comeco)
        l = _RE_DATA_COMECO.sub("", l)
        # nome com apóstrofo ("Allan ThabaM'ban"): o leitor comum recusa a linha em que ele é o mandante (protege de "58'
        # Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # tabela com empatados ("=1.Freetown United   3  1  2  0  2- 1  4", 1992): o "=" impedia a leitura da linha
        l = re.sub(r"^(\s*)=(\d{1,2}\.)", r" \1\2", l)
        # os grupos de 1992 ("Makeni Group", "Bo Group"): viram o título que o leitor comum conhece, com o nome da cidade
        l = re.sub(r"^(Makeni|Bo) Group\s*$", r"Regional group \1", l)
        # "Group 1" e "Group 2" da fase final de 1999/2000: o leitor comum volta à 1ª fase num título de grupo depois
        # da fase final; com o parêntese o título fica na fase em vigor
        if pagina == "sier00" and n > 58 and re.match(r"^Group \d\s*$", l):
            l = f"{l.rstrip()} (Final Phase)"
        # cabeçalho de data com dois dias ou com o dia incerto ("[Apr 20,30?]", "[Nov 21 or 22]", "[May 27-Jun 9]"): vira
        # cabeçalho sem dia, com o texto ("[dates?; Apr/20,30? (dias incertos)]": a barra entre o mês e o dia, senão o
        # leitor comum vê uma data e o cabeçalho não vale; o parêntese no fim, porque o resto_sem_dia corta um "9" final)
        if (m := _DATA_INCERTA.match(l.strip())):
            l = "[dates?; " + re.sub(r"([A-Z][a-z]{2}) (\d)", r"\1/\2", m.group("d")) + " (dias incertos)]"
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[0-3 awarded; ...]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
        saida.append(l)
    return tuple(saida)


@lru_cache(maxsize=None)
def datas_no_comeco(pagina: str) -> dict[int, str]:
    """{linha: "AAAA-MM-DD"} das linhas de jogo que começam pela data ("16-10-82", "3-11-82": dia, mês e ano com dois
    dígitos; 1982)."""
    saida = {}
    for n, l in enumerate(rsssf_africa.texto(PASTA / f"{pagina}.html")):
        m = _RE_DATA_COMECO.match(l.replace("\t", "    "))
        if m:
            try:
                saida[n] = date(1900 + int(m.group(4)), int(m.group(3)), int(m.group(2))).isoformat()
            except ValueError:
                pass
    return saida


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão de 2019 em diante: começa logo depois do título ("Premier League 2019", "Premier League
    2019/20", "Premier League 2021/22"); as páginas repetem o título no índice do topo e o põem de novo antes da liga: vale o
    último dos primeiros 40. O fim é o FIM_PADRAO (a copa ou outra competição depois da primeira tabela ou jogo)."""
    rx = r"^Premier League(?: \d{4}(?:/\d{2})?)?\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades (ou de período de duas metades) jogadas inteiras num ano só: a Premier League de
# 2000/01 (março a agosto de 2001; os grupos de qualificação de 2000 ficam de fora)
ANO_UNICO: dict[str, int] = {"2001": 2001}


# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {}
# temporadas de mais de 12 meses, com o começo e o fim no mesmo mês de anos diferentes: a 2007/08 (17 de março de 2007 a
# 13 de abril de 2008) e a 2021/22 (23 de abril de 2021, parada pela Covid-19 em junho, retomada em setembro, até 29 de
# maio de 2022). A janela do acerta_anos punha o começo no ano de fim (começo entre janeiro e junho) e as datas de março e
# abril dos dois anos no mesmo ano; aqui o ano anda com a página, que lista os jogos em ordem: começa no ano de início e
# passa ao seguinte na virada (de outubro, novembro ou dezembro para janeiro, fevereiro ou março)
ANO_SEQUENCIAL: set[str] = {"2008", "2021/22"}


def _anos_em_sequencia(jogos: list, ano: int) -> None:
    ult = None
    for x in sorted(jogos, key=lambda x: x.linha):
        if not x.data or x.ano_fixo:
            continue
        mes = int(x.data[5:7])
        if ult is not None and ult >= 10 and mes <= 3:
            ano += 1
        ult = mes
        x.data = f"{ano:04d}{x.data[4:]}"


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. ANO_UNICO: temporada de duas metades jogada inteira num
    ano só; INICIO_TEMPORADA: (mês, dia) do começo, quando a 1ª rodada não diz; ANO_SEQUENCIAL: o ano anda com a
    página."""
    if e.temporada in ANO_SEQUENCIAL:
        _anos_em_sequencia(jogos, e.ano_inicio)
    elif e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo: as copas (FA Cup, Super Cup, Community
# Shield, Challenge Cup), a 2ª divisão e as ligas regionais (Division One, WAFA, COFA, District Leagues), os torneios
# (Ernest Bai Koroma Trophy, Gala) e a navegação do fim da página ("2019", "2021/22")
FIM_SEMPRE = (r"^(National FA Cup|FA Cup|Super Cup|Challenge Cup|Community Shield|Charity Cup|Cup Tournaments|"
              r"(SLFA |WAFA |National |Western Area )?(First )?Division One|National First Division|Second Division|"
              r"WAFA|Western Area|Central One|COFA|Northern Region|District Leagues|Regional Leagues|Ernest Bai Koroma|"
              r"Interregional|Other Tournaments|Promotion Tournament|Topscorer|Top scorers|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners))")
# linhas que não são jogo: o adversário desconhecido ("Central Parade   lt  [?]", 2009/10) e o "Held 27-29 November
# 1992 at Freetown" da fase final de 1992 (lido como jogo pelo "27-29") e as notas de 2000/01 ("Lions have 4 wins and 1
# draw and did not yet concede a goal.", "Blackpool have 2 wins and 1 draw in three matches.")
IGNORAR: list[str] = [r"^\S.*?\s+(?:w-l|l-w)\s+\[\?\]", r"^Held \d", r"^\w+ have \d+ wins?\b"]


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
    """Junta autores que continuam na linha de baixo ("[Sidike Mansaray (pen) 1-3; Salifu Samura (pen) 0-1, ? 0-2," e
    "   Teteh Bangura 0-3]")."""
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


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        datas = datas_no_comeco(pagina)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            if x.linha in datas:   # a data do começo da linha (com o ano escrito)
                x.data, x.ano_fixo = datas[x.linha], True
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    # ano das datas pela janela da temporada, com a edição inteira (a fase final não define o começo)
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta ("1.Old Edwardians   35  Champions", "1.Ports Authority  26  56", "1.Real Republicans -
    qualified for ..."): [{pos, nome, j, v, e, d, gp, gc, pts, obs}], com None no que a página não traz."""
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
        if (mn := re.search(r"\s\d", nome)):   # "Kallon FC 18 14 3 1 45": o nome acaba no primeiro número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        obs = " ".join(re.findall(r"\[[^\]]*\]|\b(?:Champions|Relegated)\b", resto))
        # (a observação entre colchetes, "[Bombali]", "[?!]", e o "- qualified for ..." não são números da tabela)
        nums = re.findall(r"(?<![\d+-])\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))
        nums = [int(x) for x in nums]
        if len(nums) == 1:   # "1.Old Edwardians   35  Champions", "1.East End Lions  30 pts": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums and nums[0] is not None else None
        pts = nums[-1] if len(nums) >= 2 else None
        ved = nums[1:4] if len(nums) == 5 and nums[1] + nums[2] + nums[3] == j else [None] * 3   # "18 14 3 1 45"
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j, "v": ved[0], "e": ved[1],
                      "d": ved[2], "gp": None, "gc": None, "pts": pts, "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """sierchamp.html: temporada -> (campeão, ""), um por linha ("1980    East End Lions (Freetown)"), da seção "National
    League" (a liga desde 1980; antes, os nacionais não oficiais, fora do escopo) até a contagem ("Championships (37;
    since 1980)"). A lista não tem vice. "not played" e "abandoned" sem campeão (2020) ficam de fora; o campeão com a
    nota ("Mighty Blackpool (Freetown) [league abandoned, Blackpool awarded title]", 1991) fica."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("sierchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "National League")
    for l in ls[ini:]:
        if l.strip().startswith("Championships ("):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.match(r"(not played|abandoned)\b", m.group(2)):
            continue
        nome = re.split(r"\s*\[", m.group(2))[0].strip()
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
