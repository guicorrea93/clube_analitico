"""Lê os jogos de cada edição do campeonato de Maurício: trechos das páginas da RSSSF (data/coleta/mri-1/rsssf/) com o
leitor comum (rsssf_africa), as tabelas publicadas e a classificação incompleta dos anos em que a página só traz a ordem
e os pontos.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")} como na lista; CO_CAMPEOES (título dividido).
Uso direto: python coleta/mri-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira é a fase de partida); vale para todas as edições
# (em Maurício: liga de turno e returno; em 1997/98 a 1ª fase e a Super League dos 4 primeiros; em 2004/05 e 2005/06 a
# fase preliminar de 11 rodadas e a Super League dos 8 primeiros)
FASES = [
    (r"^(Preliminary Stage|First Stage)\b", ""),
    (r"^Super League\s*$", "Fase final"),
    # (os play-offs de acesso e rebaixamento ficam fora dos trechos; a nota "    promotion/relegation league" de 2004/05,
    # em minúscula, não é título)
    (r"^(?-i:Relegation (Group|Round|Stage|Pool|Play-?off)|Promotion/Relegation)\b", "Grupo do rebaixamento"),
    (r"^(Title Play-?off|Play-?off for (the )?(title|championship))", "Desempate do título"),
]


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ").replace("﻿", "")
          for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # nome com apóstrofo ("Etoile de l'Ouest", "Olympique de l'Ouest"): o leitor comum recusa a linha em que ele é o
        # mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # campanha do clube que desistiu, na linha de baixo do nome, sem o nome ("   record at withdrawal:  12  0  0 12
        # 2-52  0", o Olympique de Moka em 2007/08): era lida como uma tabela de um clube só; sai (o clube vai pelo
        # ANULA_CLUBE)
        if re.match(r"^\s+record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 4.R.B.B.S. Port Louis  20 10 6 4 35-22 26  [*]" fica;
        # " 2.AS de Vacoas-Phoenix  14 5 8 1 13- 9 23  [*14]" fica): só a nota antes dos números sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # "AS Port-Louis 2000  22 10 8 4 38-16 38": o ano do nome era lido como número da tabela e a linha se perdia
        # (a tabela se partia em duas); vira "Dois Mil" só na linha da tabela, e o ler() devolve o "2000" ao nome
        if re.match(r"^\s*\d{1,2}\.", l) and not rsssf_africa.linha_tabela(l) and \
                rsssf_africa.linha_tabela(t := re.sub(r"(?<=\S) 2000(?=\s)", " Dois Mil", l)):
            l = t
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            # (com nota: "A  lt  B   [forfait]" -> "[lt; forfait]", a marca e a nota juntas)
            l = re.sub(r"^(\S.*?)\s+(bt\.?|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2].startswith('bt') else 'l-w'}  {m[3]}  [{m[2].rstrip('.')}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[0-3 awarded; ...]": o leitor comum só pega o placar dado quando vem depois de "awarded"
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
    """(início, fim) da 1ª divisão: começa logo depois do título ('"Miko" Super League', 1998/99; "WORLD Super League",
    1994/95; "Allsport Premier League 2002"; "Premier League 2003" ... "Premier League 2025/26"; "Barclays League 2010");
    as páginas de 2010 em diante repetem o título no índice do topo e o põem de novo antes da liga: vale o último dos
    primeiros 40. O fim é o FIM_PADRAO (a copa ou outra competição depois da primeira tabela ou jogo)."""
    rx = r'^("Miko" Super League|WORLD Super League|(?:Allsport )?(?:Premier|Barclays) League\b.*)\s*$'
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


# títulos que encerram a 1ª divisão mesmo antes de uma tabela ou jogo (as copas, a 2ª divisão, Rodrigues, as ligas
# regionais; a navegação do fim da página, "1985/86", "2011/12")
FIM_SEMPRE = (r"^(Cup Tournaments|Cups \d{4}|Cup Final|Mauritius Cup|MFA Cup|Republic Cup|State Bank 2nd Division|"
              r"2nd Division|3rd Division|Second Level|Division 1 \(Second Level\)|National Division|Rodrigues|"
              r"Regional Leagues|Allocation of home grounds|Venues:|"
              r"\d{4}(/\d{2,4})?(\s*\(cup\))?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
# ("Rounds 8-14 missing", 1997/98, era lida como jogo pelo "8-14")
IGNORAR: list[str] = [r"^Rounds \d+-\d+ missing"]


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
    """Junta autores que continuam na linha de baixo ("[Tony François (2),\\n   Viviadeo Boodhun]")."""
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
    for t in tabelas:   # o "2000" do nome volta ("AS Port-Louis Dois Mil", ver linhas())
        for r in t.linhas:
            r["nome"] = r["nome"].replace(" Dois Mil", " 2000")
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (só a posição, os jogos e os pontos): [{pos, nome, j, v, e, d, gp, gc, pts, obs}], com
    None no que a página não traz."""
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
        if (mn := re.search(r"\s\d", nome)):   # "Fire Brigade 23": o nome acaba no primeiro número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nums = [int(x) for x in re.findall(r"(?<![\d+-])\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))]
        j = nums[0] if len(nums) >= 2 else None
        pts = nums[-1] if nums else None
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j, "v": None, "e": None, "d": None,
                      "gp": None, "gc": None, "pts": pts, "obs": ""})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

# título dividido: o 1º da lista é o campeão; o outro vai na coluna co_campeao (D-07)
CO_CAMPEOES: dict[str, str] = {"1957": "Faucons"}


def campeoes() -> dict[str, tuple[str, str]]:
    """maurichamp.html: temporada -> (campeão, ""), um por linha ("1938      FC Dodo (Curepipe)"), até a contagem
    ("Number of Titles"). A lista não tem vice. "no competition" (inclusive a 1970, "other source: FC Dodo", fora por
    decisão do Guilherme), "abandoned" (2019/20 e 2020/21, sem campeão), "not held" (2021/22) e a 2026/27 vazia ficam de
    fora; "FC Dodo (Curepipe) and Faucons [shared]" (1957) dá o FC Dodo (o Faucons em CO_CAMPEOES)."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for l in linhas("maurichamp"):
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"no competition|abandoned|not held", m.group(2)):
            continue
        nome = re.split(r"\s+and\s+|\s{2,}|\s*\[", m.group(2))[0].strip()
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, "")
    return saida


# ------------------------------------------------------------------------------------------------ ogol
OGOL_FASES: dict[str, str] = {}


def ogol_jogos(e: Edicao) -> list[rsssf_africa.Jogo]:
    """O ogol não é a base de nenhuma edição de Maurício (só a 2ª fonte, casada em outras_fontes)."""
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:5]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
