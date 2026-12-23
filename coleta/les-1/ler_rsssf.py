"""Lê os jogos de cada edição do campeonato do Lesoto: trechos das páginas da RSSSF (data/coleta/les-1/rsssf/) com o
leitor comum (rsssf_africa).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")} da lista da RSSSF.
Uso direto: python coleta/les-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira é a fase de partida); no Lesoto a liga é de turno e returno, com duas
# exceções: 1999 (a liga e o "Championship Playoff" dos 4 primeiros, que decide o título) e 2000 (dois grupos de 6 e a
# final entre os vencedores)
FASES = [
    (r"^(Championship (Group|Round|Stage|Pool|Play-?off))\b", "Fase final"),
    (r"^(Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)", "Final"),
]

# cidades que a RSSSF põe entre parênteses ou colchetes depois do nome ("LMPS (Mafeteng)", "Maseru LMPS")
_CIDADES = (r"Maseru|Mafeteng|Leribe|Teyateyaneng|Quthing|Mohale's Hoek|Mohale s Hoek|Butha[- ]Buthe|Botha[- ]Bothe|"
            r"Roma|Morija|Maputsoe|Qacha's Nek|Qacha s Nek|Mokhotlong|Thaba-Tseka|Berea|Hlotse|Mazenod")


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
        # jogos anulados ("[... annulled]" até a linha em branco): saem da leitura; a linha fica vazia para não mudar a
        # numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo ("Maradona J'rs", "Mohale's Hoek", "Qacha's Nek", "Service's"): o leitor comum recusa a linha
        # em que ele é o mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube()
        # aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # campanha do clube excluído, na linha de baixo do nome, sem o nome ("   record at expulsion: 5 ..."): era lida
        # como uma tabela de um clube só; sai (o clube vai pelo ANULA_CLUBE)
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 6.Bantu  [-3] 30 ...", "[*]"): a linha não era lida e a
        # tabela se partia; a nota sai (fica explicada no relatório)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # cidade entre colchetes numa linha de tabela (" 2.Bantu [Mafeteng]  30 ..."): vira parênteses, que o clube()
        # ignora
        l = re.sub(r"^(\s*\d{1,2}\.\s*[^\[\d]+?)\s*\[([A-Za-zÀ-ÿ' .-]+)\](?=\s+\d)", r"\1 (\2)", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[3-0 awarded; ...]": o leitor comum só pega o placar dado quando vem depois de "awarded"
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
    """(início, fim) da 1ª divisão: começa logo depois do título ("Castle Premier League", 1999 e 2001/02; "Premier
    League", 2000, 2000/01 e 2004/05; "Buddie Premier League", 2003/04 e de 2005/06 a 2008/09; "Lesotho Premier League",
    de 2009/10 em diante); as páginas de 2009/10 em diante repetem o título no índice do topo e o põem de novo antes da
    liga: vale o último dos primeiros 40. O fim é o FIM_PADRAO (a copa ou outra competição depois da primeira tabela ou
    jogo)."""
    rx = r"^((?:Lesotho|Buddie|Castle|Econet|Vodacom) Premier League|Premier League|League \d{4}/\d{2})\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades em que as datas sem ano são todas de um ano só (2021/22: as de 2020 e as de 2022
# vêm com o ano escrito, "[Dec 12, 2020]", "[Jan 15, 2022]"; as sem ano são de 2021)
ANO_UNICO: dict[str, int] = {"2021/22": 2021}

# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. ANO_UNICO: as datas sem ano são todas de um ano só;
    INICIO_TEMPORADA: (mês, dia) do começo, quando a 1ª rodada não diz."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram a liga mesmo antes de uma tabela ou jogo: as copas (Independence Cup, Top 4, Top 8, Soccer
# Spectacular, Four Rivers Trading Trophy), a 2ª divisão (A-Division, Second Level), os play-offs de acesso e
# rebaixamento e as ligas distritais; a navegação do fim da página ("2007/08", "2009/10")
FIM_SEMPRE = (r"^(Cup Tournaments|Cups \d{4}|.*\bCup\b|.*\bTrophy\b|.*Spectacular\b|.*\bTop[- ]?(4|8|Four)\b|"
              r"Second Level|Second Division|A-Division|A Division|B-Division|Buddie A Division|"
              r"Promotion(/Relegation)? Play-?offs?|District Leagues|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição (a copa e a 2ª divisão, em
    qualquer ponto)."""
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
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (o topo da tabela final, só com a posição, ou com os jogos e os pontos): [{pos, nome, j,
    v, e, d, gp, gc, pts, obs}], com None no que a página não traz."""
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
        if (mn := re.search(r"\s\d", nome)):   # "Lesotho Defence Force Football Club 30 ...": o nome acaba no 1º número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        obs = " ".join(re.findall(r"\[[^\]]*\]", resto))
        resto = re.sub(r"\d+-\s*\?", " ", resto)   # "83- ?": os gols pró, sem os contra
        nums = [int(x) for x in re.findall(r"(?<![\d+-])\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))]
        j = nums[0] if len(nums) >= 2 else None
        pts = nums[-1] if len(nums) >= 2 else None
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j, "v": None, "e": None, "d": None,
                      "gp": None, "gc": None, "pts": pts, "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """lesochamp.html: temporada -> (campeão, ""), um por linha ("1970    Maseru United", "2021-22 Matlama FC (Maseru)"),
    de "National Premier League" em diante (o 1969, acima do título, "not considered official", fica de fora) até a
    contagem ("Number of Titles (56)"). A lista usa o ano do fim (ROTULO_LISTA) e não tem vice; o "2027" vazio sai."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("lesochamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "National Premier League")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:-\d{2})?)\s+(\S.*?)\s*$", l)
        if not m:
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:5]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
