"""Lê os jogos de cada edição do campeonato de Seicheles: trechos das páginas da RSSSF (data/coleta/sey-1/rsssf/) com o
leitor comum (rsssf_africa), as tabelas das edições sem jogos e o calendário do ogol (2ª fonte, em outras_fontes).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}; co_campeoes() -> {temporada: co-campeão} (o título dividido de 2002).
Uso direto: python coleta/sey-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira que casa vale); "" é a fase de partida
# (em Seicheles: liga única quase sempre; 2009 com o "Championship Playoff" e o "Relegation Playoff" depois de 14
# rodadas; de 2020/21 a 2022/23 os grupos Mahé e Inner-Island, a fase final ("Championship Playoff", "National Champions
# League") e os playoffs de baixo ("Mahé Bottom Playoff", "Inner-Island Bottom Playoff", trocados em linhas() por
# "Group M (Bottom Playoff)" e "Group I (Bottom Playoff)")
FASES = [
    (r"^Group Stage\s*$", ""),
    (r"^Group \w+ \(Bottom Playoff\)", "Grupo do rebaixamento"),
    (r"^(Championship Playoff|National Champions League|Playoff Stage)\s*$", "Fase final"),
    (r"^Relegation Playoff\s*$", "Grupo do rebaixamento"),
]

# grupos (2020/21 a 2022/23): título da página -> título que o leitor comum reconhece ("Group M"); o importar mostra o
# nome por extenso (NOME_GRUPO)
_GRUPOS = [
    (r"^Mah[ée] League Group (\d)\s*$", r"Group M\1"),
    (r"^Mah[ée] League\s*$", "Group M"),
    (r"^Inner-Islands? League\s*$", "Group I"),
    (r"^Mah[ée] Bottom Playoff\s*$", "Group M (Bottom Playoff)"),
    (r"^Inner-Islands? Bottom Playoff\s*$", "Group I (Bottom Playoff)"),
]
NOME_GRUPO = {"M": "Mahé", "M1": "Mahé 1", "M2": "Mahé 2", "I": "Inner-Island"}
# página -> cabeçalho de data que a própria página diz ser fictício (os jogos de baixo ficam sem data)
DATA_FICTICIA = {"sey2020": "[Jun 30]"}


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # 2019/20: os W.O. dos quatro clubes que não voltaram depois da parada da Covid-19 levam "a fictitious date of
        # Jun 30 in this file" (nota da página): ficam sem data (decisão do Guilherme, 24/12)
        if pagina in DATA_FICTICIA and l.strip() == DATA_FICTICIA[pagina]:
            l = "[date?]"
        # índice do topo das páginas recentes ("Group Stage | Playoff Stage", "Mahé League | Inner-Island League"):
        # não é título de fase; a linha fica vazia para não mudar a numeração
        if " | " in l and not re.search(r"\d", l):
            saida.append("")
            continue
        for rx, novo in _GRUPOS:
            if re.match(rx, l.strip()):
                l = re.sub(rx, novo, l.strip())
                break
        # continuação recuada de uma nota que é só o nome de uma fase ("NB: between the three Inner-Island clubs not
        # qualified for the" / "    National Champions League", 2022/23): o leitor comum a tomava por título e mudava a
        # fase dos jogos de baixo; ganha um ponto no fim
        if l[:1].isspace() and any(re.search(rx, l.strip(), re.I) for rx, _ in FASES):
            l = l.rstrip() + "."
        # linha de tabela do clube excluído, sem posição (" -.Victoria City  22  1  0 21  7-81  3  [*1]  Excluded",
        # 2019/20; o Plaisance em 2016, o Anse Royale em 2022/23): ganha a posição seguinte à da linha de cima, para
        # entrar na tabela (a página conta os jogos dele)
        # (a linha de cima pode ser o traço que separa os rebaixados)
        if (mx := re.match(r"^(\s*)-\.(\S.*)$", l)) and \
                (ma := next((m for x in saida[-1:-4:-1] if (m := re.match(r"^\s*(\d{1,2})\.\S", x))), None)):
            l = f"{mx.group(1)}{int(ma.group(1)) + 1}.{mx.group(2)}"
        # nome com apóstrofo ("Côte d'Or", "Anse Boileau's"): o leitor comum recusa a linha em que ele é o mandante
        # (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # tabela com a cidade depois dos números ("3.Clube  26 12 9 5 33-23 45  (Cidade)"): a cidade vai para junto
        # do nome
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?)(\s+\d+(?:\s+\d+){3}\s+\d+-\s*\d+\s+\d+)\s+(\([^)]+\))(.*)$", r"\1 \3\2\4", l)
        # campanha do clube excluído, na linha de baixo do nome, sem o nome ("   record at disqualification: ..."): era
        # lida como uma tabela de um clube só; sai
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 6.Clube  [-3] 19  5  9 ..."): a nota sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            # (com nota: "A  lt  B   [by 1 goal?]" -> "[lt; by 1 goal?]", a marca e a nota juntas)
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "Foresters   n/p St Michel   [awarded 2-0]" (2019/20, os W.O. dos que não voltaram depois da parada da
            # Covid-19): o jogo não foi jogado, mas o resultado foi dado; vira "awd" (o leitor comum deixava "n/p", fora
            # da tabela)
            l = re.sub(r"^(\S.*?)\s+n/p\s+(\S.*?\s+\[awarded\b)", r"\1  awd  \2", l)
            # "Red Star  abd  St.Michel  [abandoned at 1-1 in 55', awarded 2-0]" (1998): abandonado, mas com o resultado
            # dado: vira "awd" (o leitor comum deixava "abd", fora da tabela; o placar do momento fica na nota)
            l = re.sub(r"^(\S.*?)\s+abd\s+(\S.*?\s+\[[^\]]*\bawarded \d)", r"\1  awd  \2", l)
            # "[0-3 awarded; abd at 1-2]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
            # "[awarded 0-0 loss to both]": derrota para os dois; o leitor comum só conhece "against both"
            l = re.sub(r"\bloss(es)? to both\b", r"loss against both", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("First Division", 2007; "Barclays League Division
    One", 2008 a 2018; "Seypearl Premier League", 2019/20 e 2020/21; "Premier League", de 2021/22 em diante); as
    páginas de 2010 em diante repetem o título no índice do topo e o põem de novo antes da liga: vale o último dos
    primeiros 40. Até 2006 a página começa direto na tabela (início 0). O fim é o FIM_SEMPRE / FIM_PADRAO."""
    rx = r"^(First Division|Barclays League Division One|Seypearl Premier League|Premier League)\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só
ANO_UNICO: dict[str, int] = {}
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


# títulos que encerram o campeonato mesmo antes de uma tabela ou jogo: o play-off de acesso (penúltimo da 1ª divisão x
# vice da 2ª), as copas (Seychelles Cup, Homemakers Cup, Land Marine Cup, Airtel Cup, President's Cup, Intelvision Cup,
# Champions Cup, PillayR Group Cup, GranKaz Cup, SFF Cup), o "Premier League Tournament" de 2025/26, a 2ª e a 3ª
# divisão e as ligas regionais; a navegação do fim da página ("1997", "1999")
FIM_SEMPRE = (r"^(Promotion/Relegation Play-?off|Cup Tournaments?|Cups \d{4}|Cup Final|Seychelles Cup|Homemakers?'? Cup|"
              r"Land Marine Cup|Airtel (Magic )?Cup|Presidents?'?s? Cup|President Cup|Super Cup|Intelvision Cup|"
              r"Champions Cup|PillayR|GranKaz|SFF Cup|Premier League Tournament|Division Two|Division Three|"
              r"Division 2|Division 3|Second Division|Third Division|Second Level|Third Level|SMB Third Division|"
              r"Barclays League Division (Two|Three)|Seypearl Championship|Championship\s*$|Other lower|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição (a copa, o play-off de
    acesso e as divisões de baixo, em qualquer ponto)."""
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
    """Junta autores que continuam na linha de baixo ("[A 1-0, B 2-0;" / " C 3-1]")."""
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
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (tabela final sem vitórias, empates e derrotas, 1988; com um time sem nome, 1990; com uma
    linha que não fecha, 1995 e 1997):
    [{pos, nome, j, v, e, d, gp, gc, pts, obs}], com None no que a página não traz. A linha "[unknown]" (1990) fica de
    fora. O trecho é o da primeira "Final Table:" ("Reported Final Table:") da página."""
    if not e.parcial:
        return []
    pagina = e.parcial[0]
    ls = linhas(pagina)
    ini = next(i for i, l in enumerate(ls) if re.match(r"^(Reported )?Final Table", l.strip()))
    saida = []
    for l in ls[ini + 1:]:
        if not l.strip():
            if saida:
                break
            continue
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)\s{2,}(.*)$", l)
        if not m or m.group(2).startswith("["):
            continue
        cheia = rsssf_africa.linha_tabela(l)
        if cheia:
            saida.append({**cheia, "obs": cheia.get("obs", "")})
            continue
        nome, resto = m.group(2).strip(), m.group(3)
        gols = re.search(r"(\d+)-\s*(\d+)", resto)
        resto2 = resto[:gols.start()] + " " + resto[gols.end():] if gols else resto
        nums = [int(x) for x in re.findall(r"(?<![\d+-])\d+", resto2)]
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": nums[0] if len(nums) >= 2 else None,
                      "v": None, "e": None, "d": None, "gp": int(gols.group(1)) if gols else None,
                      "gc": int(gols.group(2)) if gols else None, "pts": nums[-1] if nums else None, "obs": ""})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def _lista() -> list[tuple[str, str]]:
    """seychamp.html, seção "Known Champions" até a contagem ("Number of Titles"): [(rótulo, texto do campeão)]."""
    ls = linhas("seychamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "Known Champions")
    saida = []
    for l in ls[ini + 1:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if m:
            saida.append((m.group(1), m.group(2)))
    return saida


def campeoes() -> dict[str, tuple[str, str]]:
    """seychamp.html: temporada -> (campeão, ""), um por linha ("1979    Saint Louis (Victoria)"), só as temporadas do
    pacote (o 1976 e os anos sem campeão ficam de fora: "not known", "no competition", "transitional season",
    "abandoned"). A lista não tem vice. No título dividido ("2002  La Passe FC (La Passe) and Saint Michel United
    (Anse-aux-Pins) [shared]") vale o primeiro (o 1º da tabela); o outro é o co-campeão (co_campeoes)."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for rot, txt in _lista():
        if re.search(r"not known|no competition|transitional|abandoned", txt):
            continue
        nome = re.split(r"\s+and\s+|\s*\[", txt)[0].strip()
        t = ROTULO_LISTA.get(rot, rot)
        if t in temporadas:
            saida[t] = (nome, "")
    return saida


def co_campeoes() -> dict[str, str]:
    """Título dividido da lista ("... and Saint Michel United (Anse-aux-Pins) [shared]"): temporada -> o segundo."""
    saida = {}
    for rot, txt in _lista():
        if "[shared]" in txt and " and " in txt:
            saida[rot] = re.split(r"\s+and\s+", txt.replace("[shared]", ""))[1].strip()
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
            fases[(j.fase, j.grupo)] = fases.get((j.fase, j.grupo), 0) + 1
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:6]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
