"""Lê os jogos de cada edição do campeonato da Guiné Equatorial: trechos das páginas da RSSSF (data/coleta/eqg-1/rsssf/)
com o leitor comum (rsssf_africa).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")} da lista eqguineachamp.html.
Uso direto: python coleta/eqg-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (na Guiné Equatorial, de 2000 em diante: a 1ª fase em duas regiões, a Continental e a Insular, e a "Liguilla Nacional"
# entre os primeiros de cada uma; em 2003 e 2004 um "National Playoff"; em 2015/16 um "Top 4" regional e semifinal e
# final nacionais; em 2005 uma final)
FASES = [
    (r"^(First Stage|First stage|Regional Leagues|Primera Divisi[óo]n de Honor)\b", ""),
    (r"^Top 4\b", "Segunda fase"),
    (r"^(Final stage|Final Stage|Liguilla|National Playoff|Liga Nacional - Liguilla)\b", "Fase final"),
    (r"^Final round\b", "Fase final"),   # (2005: "Final round [Oct]", um jogo só, sem dizer se era a final)
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b", "Final"),
]

_MESES = "Janeiro|Fevereiro|Março|Abril|Maio|Junho|Julho|Agosto|Setembro|Outubro|Novembro|Dezembro"
# "15 de Agosto" (o clube de Akonibe): o número no começo quebra a linha do jogo; vira o número por extenso ("Quinze de
# Agosto", como a própria RSSSF escreve às vezes); o nome de exibição é "15 de Agosto"
_RE_DATA_NOME = re.compile(rf"(?<![\w-])(\d{{1,2}})(?:[ºo°]? de|[º°]) ({_MESES})\b")
_EXTENSO = dict(enumerate(
    "Zero Primeiro Dois Três Quatro Cinco Seis Sete Oito Nove Dez Onze Doze Treze Catorze Quinze Dezasseis Dezassete "
    "Dezoito Dezanove Vinte Vinte-e-Um Vinte-e-Dois Vinte-e-Três Vinte-e-Quatro Vinte-e-Cinco Vinte-e-Seis Vinte-e-Sete "
    "Vinte-e-Oito Vinte-e-Nove Trinta Trinta-e-Um".split()))

# título da região ("Región Continental", "Region Insular (Grupo B)", "Región Insular [May 11]", "From Región Insular:"
# é lista de participantes e não casa)
_RE_REGIAO = re.compile(r"^\s*Regi[óo]n (Continental|Insular)\s*(?:\((?:Bata|Malabo|Grupo [AB])\))?\s*(\[[^\]]*\])?\s*:?\s*$")
# títulos da fase nacional: depois deles, "Región Continental" é a lista de participantes (sai)
_RE_FASE_NACIONAL = re.compile(r"^\s*(Final stage|Final Stage|Liguilla|National Playoff)\b")
_RE_PRIMEIRA = re.compile(r"^\s*(First Stage|First stage|Top 4)\s*$")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ").replace("\xad", "-")
          for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    nacional = False
    for l in ls:
        l = l.replace("\t", "    ")
        if _RE_FASE_NACIONAL.match(l):
            nacional = True
        elif _RE_PRIMEIRA.match(l):
            nacional = False
        # regiões: viram grupos ("Regional group Continental", que o leitor comum conhece); na fase nacional, o título da
        # região é a lista dos classificados de cada uma (sai, para não zerar a fase)
        if (mr := _RE_REGIAO.match(l)):
            l = "" if nacional else f"Regional group {mr.group(1)}{' ' + mr.group(2) if mr.group(2) else ''}"
        # nome com apóstrofo ("Panther's"): o leitor comum recusa a linha em que ele é o mandante (protege de "58' Kempes")
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # clube com data no nome ("15 de Agosto"): vira o número por extenso
        l = _RE_DATA_NOME.sub(lambda m: f"{_EXTENSO[int(m.group(1))]} de {m.group(2)}", l)
        # tabela sem os gols, com um traço no lugar (" 1.The Panther FC   9  5  3  1  -  18 [CW]", 2013): o traço era
        # lido como "-18" pontos; sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+\s+\d+\s+\d+\s+\d+)\s+-\s+(\d+\b)", r"\1  \2", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "Vegetarianos  awd Real Equis  [awarded to Equis, San Pablo dns]": vitória dada sem o placar; vira "w-l" /
            # "l-w" pelo nome do vencedor na nota
            m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s+(\[(?:presumably )?awarded to ([^;,\]]+).*)$", l)
            if m:
                quem = rsssf_africa.chave(m.group(4)).split()
                lado = "w-l" if quem and quem[0] in rsssf_africa.chave(m.group(1)).split() else "l-w"
                l = f"{m.group(1)}  {lado}  {m.group(2)}  {m.group(3)}"
            # "[3-0 awarded; Real Castel dns]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
            # "[0-3 awarded both teams; Dragón FC and Dep. Mongomo dns]" (2013): derrota para os dois; o leitor comum só
            # conhece "against both"
            l = re.sub(r"\bawarded (\d{1,2}-\d{1,2} )?both teams\b", r"awarded \1against both teams", l)
            l = re.sub(r"\bawarded (\d{1,2}-\d{1,2} )?to both\b", r"awarded \1against both", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("Campeonato de Liga", 2003 a 2008; "Primera División",
    2010; "Liga Profesional", 2011 a 2013; "Liga Nacional de Fútbol SEGESA", 2014 em diante; "Liga Nacional de Fútbol",
    2023/24 em diante). As páginas de 2010 em diante repetem o título no índice do topo e o põem de novo antes da liga:
    vale o último dos primeiros 40. O fim é o FIM_PADRAO (a copa ou outra competição depois da primeira tabela ou
    jogo)."""
    rx = r"^(Campeonato de Liga|Primera Divisi[óo]n|Liga Profesional|Liga Nacional de F[úu]tbol(?: SEGESA)?)\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só ("officially 2018/19 season but only started in Jan
# 2019"; "2019/20 ... only started in Jan 2020")
ANO_UNICO: dict[str, int] = {"2018/19": 2019, "2019/20": 2020}


# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. ANO_UNICO: temporada de duas metades jogada inteira num
    ano só; INICIO_TEMPORADA: (mês, dia) do começo, quando a 1ª rodada não diz."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo (as copas, a supercopa, os troféus, a 2ª
# e a 3ª divisões, a liga de Annobón; a navegação do fim da página, "2003", "2001 (women)")
FIM_SEMPRE = (r"^(Cup Tournaments|Various Cup Tournaments|Copa\b|Supercopa|Trofeo\b|TNO\b|National Cup|Segunda Divisi[óo]n|"
              r"Tercera Divisi[óo]n|Second Level|Annob[óo]n|Known Results|"
              r"\d{4}(/\d{2,4})?\.?( \((men|women)\))?\s*$|list of (cup )?(champions|winners))")
# (as notas das tabelas de 2016/17, "2 more losses than wins as one match was awarded 0-3 against both clubs", eram
# lidas como jogo)
IGNORAR: list[str] = [r"more (losses|wins) than"]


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
    # ano das datas pela janela da temporada, com a edição inteira (a fase final não define o começo)
    _acerta_anos([x for x in jogos if not x.texto.startswith("ogol")], e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta ("Final Ranking" só com posição, ou posição, jogos e pontos): [{pos, nome, j, v, e, d,
    gp, gc, pts, obs}], com None no que a página não traz."""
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
        if (mn := re.search(r"\s\d", nome)):   # o nome acaba no primeiro número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        obs = " ".join(re.findall(r"\[[^\]]*\]|[A-Z][a-z]+(?:,? [A-Za-z' ]+)?$", resto))
        gols = re.search(r"(\d+)-\s*(\d+)", resto)
        if gols:
            resto = resto[:gols.start()] + " " + resto[gols.end():]
        # "15 pts (from 9 matches)": o parêntese não é número da tabela, mas dá os jogos
        jp = re.search(r"\(from (\d+) matches\)", resto)
        nums = re.findall(r"(?<![\d+-])[+-]?\s?\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))
        nums = [int(x.replace(" ", "")) for x in nums]
        if len(nums) == 1:   # "2.Ela Nguema   11": só os pontos
            nums = [int(jp.group(1)) if jp else None, nums[0]]
        j = nums[0] if nums and nums[0] is not None and nums[0] >= 0 else None
        pts = nums[-1] if len(nums) >= 2 else None
        ved = nums[1:4] if len(nums) == 5 and nums[1] + nums[2] + nums[3] == j else [None] * 3   # "6 4 2 0  14"
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j,
                      "v": ved[0], "e": ved[1], "d": ved[2],
                      "gp": int(gols.group(1)) if gols else None, "gc": int(gols.group(2)) if gols else None, "pts": pts,
                      "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """eqguineachamp.html: temporada -> (campeão, ""), um por linha ("1979    Real (Rebola)"), de "Primera División" em
    diante (antes, a "native league" colonial, fora do escopo) até a contagem ("Number of Titles"). A lista não tem
    vice. "not known" (1993 a 1995), "abandoned" (2019/20) e "not held" (2020/21) ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("eqguineachamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "Primera División")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not known|abandoned|not held", m.group(2)):
            continue
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (m.group(2).strip(), "")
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:8]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
