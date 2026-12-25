"""Lê os jogos de cada edição do campeonato da Etiópia: trechos das páginas da RSSSF (data/coleta/eth-1/rsssf/) com o
leitor comum (rsssf_africa), a tabela de confrontos de 1997/98 (matriz) e a classificação incompleta das páginas que só
trazem a ordem ou o saldo (1972, 1994, 2005/06, 2007/08).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/eth-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (na Etiópia, de 1944 a 1997: finais, semifinais e mini-ligas entre os campeões regionais; liga de pontos corridos de
# 1997/98 em diante)
FASES = [
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Third place match|3rd place)\b", "Jogos de classificação"),
    (r"^(Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)", "Final"),
]

_MESES_EN = "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec"


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # 1964: a data no começo da linha do jogo (" 26-Apr-64 Omedla   3-1 Tele"): vai para o fim, como nota de data
        # ("[Apr 26, 1964]"), que o leitor comum usa como a data do jogo
        m = re.match(rf"^\s*(\d{{1,2}})-({_MESES_EN})-(\d{{2}})\s+(\S.*\S)\s*$", l)
        if m:
            l = f"{m.group(4)}  [{m.group(2)} {int(m.group(1))}, 19{m.group(3)}]"
        # data com o ano de dois dígitos nos colchetes ("[17-Nov-96]", "[1-Dec-94]"): o leitor comum não a lê
        l = re.sub(rf"\[(\d{{1,2}})-({_MESES_EN})-(\d{{2}})\]", lambda x: f"[{x.group(2)} {int(x.group(1))}, 19{x.group(3)}]", l)
        # 2025/26: "Inter-Group Stage" (as rodadas 10 em diante) não é um grupo da liga: o leitor comum marcava os jogos
        # de baixo como "Interzonal"; o título sai (a liga é uma só, de 20 clubes)
        if re.match(r"^\s*Inter-Group Stage\s*$", l):
            l = ""
        # nome com apóstrofo ("Ke'ay Bahir"): o leitor comum recusa a linha em que ele é o mandante; sem o apóstrofo a
        # linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("National League", 1997/98 e 1998/99; "Premier League",
    de 1999/00 a 2006/07; "Midroc Millennium Ethiopia Premier League", 2007/08; "Ethiopia Premier League", de 2008/09 em
    diante). As páginas de 2009/10 em diante repetem o título no índice do topo e o põem de novo antes da liga: vale o
    último dos primeiros 40. O fim é o FIM_SEMPRE / FIM_PADRAO (a copa ou outra competição)."""
    rx = r"^(National League|Premier League(?: \d{4}/\d{2})?|(?:Midroc Millennium )?Ethiopia Premier League)\s*$"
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


# títulos que encerram a liga mesmo antes de uma tabela ou jogo: as copas (a Copa da Etiópia, a Supercopa, a Copa da
# Cidade de Addis Abeba, a Sidama Gofere Cup, a EFF Cup e a League Cup), a 2ª divisão (First Division, Second Level,
# National League, Higher League) e as divisões de baixo, as ligas regionais, a "Run-Away League" de 2007/08 (a Union
# Trophy dos 11 que romperam), o play-off de acesso e rebaixamento de 2020/21 e a navegação do fim da página
FIM_SEMPRE = (r"^(Cup\b|Cups? \d{4}|Cup Final|EFF Cup|League Cup|Super ?Cup|National (Knockout )?Cup|Ethiopian Cup|"
              r"Coronation Cup|Addis Ab[ae]ba City Cup|Sidama Gofere Cup|Champions League|Ethiopia Higher League|"
              r"Ethiopian National League|(Ethiopia )?National League\s*$|Ethiopian League 1|Regional Leagues|"
              r"First Division|Second Level|Third Level|Run-Away League|Union Trophy|Promotion/Relegation Playoff|"
              r"Shoa \d{4}|Region 14 League|Eritrean championship|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup |super cup )?(champions|winners)|About this document)")
# linhas que não são jogo
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois do início do trecho, que abre outra competição (FIM_SEMPRE em qualquer ponto; FIM_PADRAO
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


def _limpa(ls: list[str]) -> list[str]:
    """Tira as linhas da tabela de confrontos (lida à parte) e junta autores que continuam na linha de baixo."""
    saida = ["" if _linha_matriz(l) else l for l in ls]
    for k in range(1, len(saida)):
        s = saida[k].strip()
        if s and "[" not in s and s.endswith("]"):
            ant = next((i for i in range(k - 1, max(k - 4, -1), -1) if saida[i].strip()), None)
            # (linha em duas colunas, autores à esquerda e o resto da nota à direita: o leitor comum separa; RC5-122)
            if ant is not None and saida[ant].strip().startswith("[") and "]" not in saida[ant] and \
                    not re.search(r"\S\s{6,}\S", s) and not re.search(r"\S\s{6,}\S", saida[ant].strip()):
                saida[ant] = saida[ant].rstrip() + " " + s
                saida[k] = ""
    return saida


def _linha_matriz(l: str) -> bool:
    return len(re.findall(r"\b\d{1,2}-\d{1,2}\b", l)) >= 5 and not rsssf_africa.linha_tabela(l)


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    if ini == 0:
        ini, _ = secao(ls)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + _limpa(list(ls[ini:fim])), ini, fim   # mantém o número da linha da página


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    if e.ogol is not None:
        jogos += ogol_jogos(e)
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
    if e.matriz:
        jogos += matriz_nomes(e.matriz)
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos([x for x in jogos if not x.texto.startswith("ogol")], e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ tabela de confrontos

def matriz_nomes(pagina: str) -> list[rsssf_africa.Jogo]:
    """Tabela de confrontos de 1997/98 (ethi98): cabeçalho de siglas ("Awa Bun DDC ...") e uma linha por clube com o nome
    escrito ("Awassa     xxx 1-1 0-0 ..."), mandante na linha e visitante na coluna, na mesma ordem das linhas (a
    diagonal "xxx"). As colunas saem das posições dos placares, agrupadas; o nome da linha é o do mandante. Os jogos vêm
    sem data e sem rodada (texto "pagina:linha:coluna")."""
    ls = linhas(pagina)
    blocos, atual = [], []
    for i, l in enumerate(ls):
        if len(re.findall(r"\b\d{1,2}-\d{1,2}\b", l)) >= 5 and not rsssf_africa.linha_tabela(l):
            atual.append(i)
        elif atual:
            blocos.append(atual)
            atual = []
    if atual:
        blocos.append(atual)
    if not blocos:
        return []
    bloco = max(blocos, key=len)
    n = len(bloco)
    centros: list[float] = []
    for i in bloco:
        for m in re.finditer(r"\d{1,2}-\d{1,2}", ls[i]):
            centros.append((m.start() + m.end()) / 2)
    grupos: list[list[float]] = []
    for c in sorted(centros):
        if grupos and c - grupos[-1][-1] <= 2:
            grupos[-1].append(c)
        else:
            grupos.append([c])
    cols = [sum(g) / len(g) for g in grupos]
    if len(cols) != n:
        return []
    nomes = []
    for i in bloco:
        m = re.search(r"\d{1,2}-\d{1,2}", ls[i])
        nomes.append(re.sub(r"\s+xxx\s*$", "", ls[i][:m.start()].strip()))   # (a diagonal "xxx" antes do 1º placar)
    jogos = []
    for k, i in enumerate(bloco):
        for m in re.finditer(r"(\d{1,2})-(\d{1,2})", ls[i]):
            col = min(range(n), key=lambda x: abs(cols[x] - (m.start() + m.end()) / 2))
            if col != k:
                jogos.append(rsssf_africa.Jogo(linha=i * 100 + col, mandante=nomes[k], visitante=nomes[col], gm=int(m.group(1)),
                                               gv=int(m.group(2)), texto=f"{pagina}:{i}:{col}"))
    return jogos


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (só a ordem e os pontos, ou o saldo no lugar dos gols): [{pos, nome, j, v, e, d, gp, gc,
    pts, obs}], com None no que a página não traz. Linha sem número de posição e sem números (" .EELPA", 1994): a posição
    seguinte à de cima."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    for l in linhas(pagina)[ini:fim]:
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        if not m and saida:   # "  .EELPA": sem o número da posição (e sem números)
            m = re.match(r"^\s+\.()([A-Z]\S.*?)()\s*$", l)
        if not m:
            continue
        cheia = rsssf_africa.linha_tabela(l)
        if cheia:
            saida.append({**cheia, "obs": cheia.get("obs", "")})
            continue
        nome, resto = m.group(2).strip(), (m.group(3) or "")
        if (mn := re.search(r"\s\d", nome)):   # "St George 33 pts": o nome acaba no primeiro número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        obs = " ".join(re.findall(r"\[[^\]]*\]|[A-Z][a-z]+(?:,? [A-Za-z' ]+)?$", resto))
        gols = re.search(r"(\d+)-\s*(\d+)", resto)
        if gols:
            resto = resto[:gols.start()] + " " + resto[gols.end():]
        # (a observação entre colchetes, "[aka Kedus Giorgis]", não é número da tabela)
        nums = re.findall(r"(?<![\d+-])[+-]?\s?\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))
        nums = [int(x.replace(" ", "")) for x in nums]
        if len(nums) == 1:   # "1.St George   33 pts", "1.St. George SA   56  Champions": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums and nums[0] is not None and nums[0] >= 0 else None
        pts = nums[-1] if len(nums) >= 2 else None
        ved = [None] * 3
        if len(nums) == 6 and nums[1] + nums[2] + nums[3] == j:   # "24 19  5  0   +51  62" (com o saldo)
            ved = nums[1:4]
        if len(nums) == 5 and gols:   # "26  7  6 10  30-43 27" (2000/01: a linha que não soma; ficam os números da página)
            ved = nums[1:4]
        saldo = nums[4] if len(nums) == 6 and ved[0] is not None else None
        pos = int(m.group(1)) if m.group(1) else saida[-1]["pos"] + 1
        saida.append({"pos": pos, "nome": nome, "cidade": None, "j": j, "v": ved[0], "e": ved[1], "d": ved[2],
                      "gp": int(gols.group(1)) if gols else None, "gc": int(gols.group(2)) if gols else None, "pts": pts,
                      "obs": (obs + (f" [saldo {saldo:+d}]" if saldo is not None else "")).strip()})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """ethichamp.html: temporada -> (campeão, ""), um por linha ("1944    British Military Mission-BMME (Addis Abeba)"),
    de "National Championship" até a contagem ("Number of Titles"). De 1998 em diante a lista usa o ano do fim da
    temporada ("1998    Mebrat Hail" é a 1997/98: edicoes.ROTULO_LISTA). A lista não tem vice. "[no competition]"
    (1945-47), "abandoned (no champions)" (2020, a 2019/20) e a 2027 (em andamento, vazia) ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("ethichamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "National Championship")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4})\s+(\S.*?)\s*$", l)
        if not m or re.search(r"no competition|abandoned|no champions", m.group(2)):
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, "")
    return saida


# ------------------------------------------------------------------------------------------------ ogol

def _ogol_por_ano() -> dict[int, list[dict]]:
    """Jogos do ogol por edição (id da edição: a edição.ogol é o id)."""
    pasta = PASTA_DADOS / "ogol"
    saida: dict[int, list[dict]] = {}
    for ed in json.loads((pasta / "edicoes.json").read_text(encoding="utf-8")):
        f = pasta / f"{ed['id']}.json"
        if f.exists():
            saida.setdefault(ed["id"], []).extend(json.loads(f.read_text(encoding="utf-8")))
    return saida


_OG: dict[int, list[dict]] | None = None
OGOL_FASES = {"POff": "Desempate do título", "POut": "Desempate do rebaixamento", "F": "Final", "RF": "Fase final"}


def ogol_jogos(e: Edicao) -> list[rsssf_africa.Jogo]:
    """Calendário do ogol do ano como jogos (texto "ogol:<id do jogo>"). A fase "R12" é a 12ª rodada. (Nenhuma edição
    da Etiópia tem o ogol como base: ele só confere, em outras_fontes.)"""
    global _OG
    if _OG is None:
        _OG = _ogol_por_ano()
    saida = []
    for k, g in enumerate(sorted(_OG.get(e.ogol, []), key=lambda g: (g["data"], g["id"]))):
        if g["gols_mandante"] is None:
            continue
        f = g.get("fase") or ""
        rod = re.fullmatch(r"R(\d+)", f)
        fase, grupo = e.ogol_fases.get(f) or ("" if rod or not f else OGOL_FASES.get(f, f), "")
        pen = re.search(r"\((\d+)-(\d+) Pen", g.get("resultado") or "")   # "1-1 (4-3 Pen.)"
        saida.append(rsssf_africa.Jogo(linha=k, mandante=g["mandante"], visitante=g["visitante"], gm=g["gols_mandante"],
                                       gv=g["gols_visitante"], rodada=int(rod.group(1)) if rod else g.get("rodada"),
                                       data=g["data"] if g["data"][:4] != "0000" else None, fase=fase, grupo=grupo,
                                       pen_m=int(pen.group(1)) if pen else None, pen_v=int(pen.group(2)) if pen else None,
                                       texto=f"ogol:{g['id']}"))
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
