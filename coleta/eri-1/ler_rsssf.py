"""Lê os jogos de cada edição do campeonato da Eritreia: trechos das páginas da RSSSF (data/coleta/eri-1/rsssf/) com o
leitor comum (rsssf_africa). O ogol não tem a liga: a RSSSF é a fonte única dos jogos.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")} da lista eritchamp.html.
Uso direto: python coleta/eri-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
from edicoes import ANO_DAS_DATAS, EDICOES, FIM_PADRAO, PASTA_DADOS, ROTULO_LISTA, Edicao  # noqa: E402

PASTA = PASTA_DADOS / "rsssf"

# fases reconhecidas pelo título (a primeira é a fase de partida); vale para todas as edições
# (na Eritreia: a liga da Zona Central em turno e returno até 2018/19; o Eritrean Club Championship de 2024 a 2025/26,
# com grupos ou liga e depois semifinais, 3º lugar e final)
FASES = [
    (r"^(Group Stage|First Stage|Regular (Season|Stage))\b", ""),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Third Place (Match|Play-?off)|3rd Place)\b", "Jogos de classificação"),
    (r"^(Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)", "Final"),
]

# títulos que encerram o campeonato mesmo antes de uma tabela ou jogo: as copas, a 2ª divisão, a Maekel League (a liga
# da Zona Central de 2025/26, fora do escopo) e a navegação do fim da página ("2004/05.", "list of champions.")
FIM_SEMPRE = (r"^(Cup\b|Cup Final|Eritrea Cup|Independence Cup|Asmara City Cup|City Cup|Martyrs Cup|"
              r"Various Cup Tournaments|Second Division|Division B|Maekel League|Anseba Region|"
              r"\d{4}(/\d{2,4})?\.?\s*(\(.*\))?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
# linhas que não são jogo ("Red Sea lost in rounds 1 and 2 [...]", 2000/01; as rodadas com "bye")
IGNORAR: list[str] = [r"\bbye\b", r"^(Red Sea lost|Asmara Brewery won|Tesfa lost)\b"]


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum (uma linha de saída por linha da página: a numeração não muda)."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo (com nota:
            # "Dankalia   lt  Agordat   [1-4?]" -> "[lt; 1-4?]", a marca e a nota juntas)
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição (a copa, a 2ª divisão)."""
    viu = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if re.match(FIM_SEMPRE, s):
            return i
        if ls[i][:1].isspace():
            continue
        if not viu:
            viu = bool(rsssf_africa._jogo(ls[i]) or rsssf_africa.linha_tabela(ls[i]))
            continue
        if re.match(FIM_PADRAO, s, re.I):
            return i
    return len(ls)


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + list(ls[ini:fim]), ini, fim   # mantém o número da linha da página


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. ANO_DAS_DATAS: temporada de duas metades cujos jogos da
    página são todos de um ano só."""
    if e.temporada in ANO_DAS_DATAS:
        rsssf_africa.acerta_anos(jogos, ANO_DAS_DATAS[e.temporada], ANO_DAS_DATAS[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim)


# edições em que os jogos dos grupos vêm todos depois das tabelas dos dois grupos, sem dizer o grupo (o título "Group 2"
# da última tabela contaminava os jogos): o grupo sai das tabelas (conferir.preparar, cada clube está num grupo só)
GRUPO_PELA_TABELA: set[str] = {"2025/26"}
# páginas em que os grupos vêm numa lista de participantes antes dos jogos ("Group 1 (in Asmara)" e os nomes recuados
# embaixo), e os jogos da 1ª rodada vêm juntos, depois das duas listas: o grupo sai da lista (2024)
GRUPOS_POR_LISTA: set[str] = {"erit2024"}


def _grupos_da_lista(pagina: str) -> dict[str, str]:
    """{nome como a lista escreve: grupo} das listas de participantes ("Group 1 (in Asmara)" e os nomes recuados
    embaixo)."""
    saida, grupo = {}, ""
    for l in linhas(pagina):
        m = re.match(r"^Group (\w+)\b", l.strip())
        if m and not l[:1].isspace():
            grupo = m.group(1)
            continue
        if grupo and re.match(r"^\s{2,}\S", l) and not re.search(r"\d", l):
            saida[l.strip()] = grupo
        elif grupo and l.strip():
            grupo = ""
    return saida


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            if e.temporada in GRUPO_PELA_TABELA and x.fase == "":
                x.grupo = ""   # a conferência tira o grupo das tabelas
        if pagina in GRUPOS_POR_LISTA:
            # (pelo nome de exibição: a lista diz "Adikieh" e o jogo "Adi Kieh")
            from clubes_eri import clube
            gs = {clube(k, e.ano_inicio): g for k, g in _grupos_da_lista(pagina).items()}
            for x in j:
                if x.fase == "":
                    a, b = gs.get(clube(x.mandante, e.ano_inicio)), gs.get(clube(x.visitante, e.ano_inicio))
                    x.grupo = a if a and a == b else ""
        for x in j:
            # o mata-mata (semifinais, 3º lugar, final) não é rodada: a "Round 9" da liga de 2025 e a "Round 1" dos
            # grupos de 2024 não valem para ele
            if x.fase:
                x.rodada = None
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta ("Final table" só com jogos, saldo e pontos; "Table (Oct 11)" com jogos e pontos; "Final
    Ranking" só com a posição): [{pos, nome, j, v, e, d, gp, gc, pts, obs}], com None no que a página não traz."""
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
        # linha completa que não soma ("6.Al-Tahrir  22   9  4  8  32-23   31", 2008: 9+4+8 = 21): fica como a página
        # traz, com a nota (o leitor comum recusa a linha, e a tabela se partia em duas)
        mc = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*(.*)$", l)
        if mc:
            j_, v_, e_, d_, gp_, gc_, pts_ = (int(x) for x in mc.groups()[2:9])
            saida.append({"pos": int(mc.group(1)), "nome": mc.group(2).strip(), "cidade": None, "j": j_, "v": v_, "e": e_,
                          "d": d_, "gp": gp_, "gc": gc_, "pts": pts_,
                          "obs": (mc.group(10).strip() + f" [a linha da página não soma: {v_}+{e_}+{d_} = "
                                  f"{v_ + e_ + d_} vitórias, empates e derrotas em {j_} jogos]").strip()})
            continue
        nome, resto = m.group(2).strip(), (m.group(3) or "")
        if (mn := re.search(r"\s\d", nome)):   # "Red Sea 20 +22 43": o nome acaba no primeiro número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        obs = " ".join(re.findall(r"\[[^\]]*\]|[A-Z][a-z]+(?:,? [A-Za-z' ]+)?$", resto))
        # (as notas entre colchetes e parênteses não são números da tabela; "pts" também não)
        nums = re.findall(r"(?<![\d+-])[+-]?\s?\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))
        nums = [int(x.replace(" ", "")) for x in nums]
        if len(nums) == 1:   # "1.Red Sea   28": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums and nums[0] is not None and nums[0] >= 0 else None
        pts = nums[-1] if len(nums) >= 2 else None
        saldo = nums[1] if len(nums) == 3 else None   # "20  +22  43" (jogos, saldo, pontos)
        if saldo is not None:
            obs = (obs + f" saldo {saldo:+d}").strip()
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j, "v": None, "e": None, "d": None,
                      "gp": None, "gc": None, "pts": pts, "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """eritchamp.html: temporada -> (campeão, ""), um por linha ("1995    Red Sea FC (Asmara)"), de "since
    independence" em diante (antes, a era colonial e os títulos "as part of Ethiopia", fora do escopo) até a nota do fim
    ("NB: in some seasons, ..."). A lista não tem vice. "not known" (1994, 2017-18, 2020, 2021-22) e "not played"
    (2015-16) ficam de fora. O rótulo da lista (o ano final) vira o da edição pelo ROTULO_LISTA."""
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("eritchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "since independence")
    for l in ls[ini + 1:]:
        if l.strip().startswith(("NB:", "Number of Titles")):
            break
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not known|not played", m.group(2)):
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
