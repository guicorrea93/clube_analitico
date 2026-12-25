"""Lê os jogos de cada edição do campeonato do Malawi: trechos das páginas da RSSSF (data/coleta/mwi-1/rsssf/) com o
leitor comum (rsssf_africa) e a tabela de confrontos do 2º turno de 1998/99 (matriz da malaw99).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")} da lista malawchamp.html.
Uso direto: python coleta/mwi-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira é a fase de partida); no Malawi a liga é de pontos corridos; só a 2015 tem
# o play-off do rebaixamento depois da liga (os três últimos por uma vaga a mais na Super League de 16 clubes)
FASES = [
    (r"^Relegation Play-?off\s*$", "Grupo do rebaixamento"),
]

# cidades que a página põe entre colchetes ("Bata Bullets [Blantyre]") ou entre parênteses
_CIDADES = (r"Blantyre|Lilongwe|Zomba|Mzuzu|Chikwawa|Nkhota ?Kota|Nkhotakota|Salima|Karonga|Mangochi|Dedza|Dowa|"
            r"Kasungu|Chitipa|Nchalo|Nachalo|Mulanje|Thyolo|Balaka|Liwonde|Bangwe|Chilomoni|Dwangwa|Ntcheu|Rumphi|Mponela|"
            r"Limbe|Gola|Monkey Bay|Chileka|L'ngwe|Lilongwe\?|Blantyre\?")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # "Week 7" (2002/03 a 2007): o leitor comum só conhece "Round 7"
        l = re.sub(r"^(\s*)Week (\d{1,2})\b", r"\1Round \2", l)
        # nome com apóstrofo ("Sammy's United", "Chang'o-mbe"): o leitor comum recusa a linha em que ele é o mandante
        # (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # nota entre o nome e os números numa linha de tabela (" 8.Kamuzu Barracks (Lilongwe)  [*2]  28 ...", "[!]",
        # "[+]"): a linha não era lida e a tabela se partia; a nota vai para o fim da linha
        m = re.match(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+(\[(?:[-*+!]\d*|\*\d+)\])(\s+\d+\s+\d+\s+\d+\s+\d+.*)$", l)
        if m:
            l = f"{m.group(1)}{m.group(3)}  {m.group(2)}"
        # cidade entre colchetes numa linha de tabela (" 1.Bata Bullets [Blantyre]  29 ..."): a linha não era lida e a
        # tabela se partia (1992, 1997/98); vira parênteses, que o clube() ignora
        l = re.sub(r"^(\s*\d{1,2}\.\s*[^\[\d]+?)\s*\[([A-Za-zÀ-ÿ' .?]+)\](?=\s+\d)", r"\1 (\2)", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            # (com nota: "ACT Stars  bt  ADMARC Tigers  [4-1?]" -> "[bt; 4-1?]", a marca e a nota juntas)
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[0-3 awarded; ...]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


# título da Super League: "TNM Super League 1986", "Limbe Leaf Super League", "Bakili Muluzi Super League", "Super
# League", "Telekom Super League 2006", "Super League 2007", "tnm Super League 2008"
_RX_TITULO = r"^(?:TNM |tnm |Telekom |Bakili Muluzi |Limbe Leaf )?Super League(?: \d{4}(?:/\d{2})?)?\s*$"


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da Super League: começa logo depois do título; as páginas de 2009/10 em diante repetem o título no
    índice do topo e o põem de novo antes da liga: vale o último dos primeiros 40. Sem título (1998/99 a 2002/03), do
    começo. O fim é o FIM_PADRAO (a copa ou outra competição depois da primeira tabela ou jogo)."""
    cab = [i for i, l in enumerate(ls[:40]) if re.match(_RX_TITULO, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só (a "2005/06" é a temporada de fevereiro a dezembro
# de 2005)
ANO_UNICO: dict[str, int] = {"2005/06": 2005}


# (mês, dia) do começo da temporada: a data da 1ª rodada da página (com o comum, as primeiras rodadas saíam no ano de
# fim: em 2009/10 o "[Jun 27]" da 1ª rodada saía 2010-06-27; ver _janela)
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {"2000/01": (8, 19), "2008": (4, 26), "2009/10": (6, 27),
                                                "2010/11": (6, 12), "2012/13": (5, 26), "2013/14": (4, 27),
                                                "2015": (4, 18)}
# temporada de ano civil que acabou no ano seguinte: a 2008 foi de 26/04/2008 a 04/01/2009 (os jogos de "[Jan 3]" e
# "[Jan 4]" do fim da página são de 2009); o play-off do rebaixamento da 2015 foi em março de 2016 (a SULOM o criou em
# 14/11/2015; "their appeal at the FAM was rejected on Apr 5")
ANO_FIM: dict[str, int] = {"2008": 2009, "2015": 2016}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. ANO_UNICO: temporada de duas metades jogada inteira num
    ano só; INICIO_TEMPORADA: (mês, dia) do começo; ANO_FIM: temporada de ano civil que acabou no ano seguinte."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    elif e.temporada in INICIO_TEMPORADA:
        _janela(jogos, e.ano_inicio, ANO_FIM.get(e.temporada, e.ano_fim), INICIO_TEMPORADA[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim)


def _janela(jogos: list, a0: int, a1: int, ini: tuple[int, int], folga: int = 20) -> None:
    """Do começo da temporada (menos `folga` dias) até 31/12, o ano de início; antes, o de fim. O comum
    (rsssf_africa.acerta_anos) põe no ano de fim tudo o que é de janeiro a junho quando a temporada começa nesse semestre
    (a regra do Egito, em que o grosso da temporada é do ano de fim); no Malawi as temporadas de duas metades começam de
    abril a junho e acabam em fevereiro, e a 1ª rodada saía no ano de fim."""
    corte = max(1, rsssf_africa._dia_do_ano(*ini) - folga)
    for x in jogos:
        if not x.data or x.ano_fixo:
            continue
        d = rsssf_africa._dia_do_ano(int(x.data[5:7]), int(x.data[8:10]))
        x.data = f"{(a0 if d >= corte else a1):04d}{x.data[4:]}"
    rsssf_africa._sem_data_impossivel([x for x in jogos if x.data])


# títulos que encerram a Super League mesmo antes de uma tabela ou jogo: as copas (Carlsberg Cup, Chibuku Cup, Press Cup,
# Kamuzu Cup, FAM Cup, Standard Bank Knockout Cup, Bingu Presidential Cup, Airtel Top 8 Cup, FDH Bank Cup, Castle
# Challenge Cup, FISD Challenge Cup, BP Top 8), a Charity Shield, as divisões de baixo ("Second Level", "Lower Levels",
# "National Division League") e a navegação do fim da página ("2007", "2009/10")
FIM_SEMPRE = (r"^(?!NB\b)(Cup Tournaments|Cups \d{4}|Other Cup Tournaments|[A-Za-z' ]*\bCup\b.*|[A-Za-z' ]*Shield\b.*|"
              r"[A-Za-z' ]*Trophy\b.*|BP Top 8.*|Second Level.*|Second and Lower Levels.*|Lower Levels|Third Level.*|"
              r"National Division League.*|\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|older data|"
              r"About this document)")
# (2004: o título "Table (based on known results; at least 14 scores Feb 14-22 missing):" era lido como jogo, pelo
# "14-22")
IGNORAR: list[str] = [r"^Table \(based on known results"]


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois do início do trecho, que abre outra competição (a copa, a Charity Shield, as divisões de
    baixo, em qualquer ponto)."""
    viu = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if ls[i][:1].isspace():   # linha recuada é continuação de nota ("    Cup, together with ..."), não título
            continue
        if re.match(FIM_SEMPRE, s):
            return i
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
    return (" xxx" in l or len(re.findall(r"\b\d{1,2}-\d{1,2}\b", l)) >= 5) and not rsssf_africa.linha_tabela(l)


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
    if e.matriz:
        jogos += matriz(e.matriz)
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ tabela de confrontos

def matriz(pagina: str) -> list[rsssf_africa.Jogo]:
    """Tabela de confrontos do 2º turno (1998/99: "Results from second half of the season"): cabeçalho "Team  ACT ADM Bul
    ..." com as siglas e uma linha por clube com o nome escrito e "xxx" na diagonal, mandante na linha e visitante na
    coluna, na ordem do cabeçalho. Célula com "-" ou em branco: jogo sem resultado na página (fica de fora). Os jogos vêm
    sem data e sem rodada (texto "pagina:linha:coluna")."""
    ls = [l.replace("\t", "    ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    h = next(i for i, l in enumerate(ls) if re.match(r"^Team\s+(?:[A-Z][A-Za-z]{2}\s+){5,}", l))
    cols = [(m.start() + m.end() - 1) / 2 for m in re.finditer(r"\S+", ls[h])][1:]
    n = len(cols)
    linhas_m = [k for k in range(h + 1, h + 1 + n) if " xxx" in ls[k]]
    assert len(linhas_m) == n, (pagina, len(linhas_m), n)
    # o nome vai até a primeira célula ("Telecom Wanderers 1-0 3-1 ...", "Act Stars         xxx 1-2 ...")
    nomes = [re.match(r"^(\S.*?)\s+(?:\d{1,2}-\d{1,2}|-|xxx)(?=\s|$)", ls[k]).group(1) for k in linhas_m]
    jogos = []
    for r, k in enumerate(linhas_m):
        ini_cel = len(nomes[r])
        for m in re.finditer(r"\d{1,2}-\d{1,2}|xxx", ls[k][ini_cel:]):
            c = ini_cel + (m.start() + m.end() - 1) / 2
            col = min(range(n), key=lambda x: abs(cols[x] - c))
            if col == r or m.group() == "xxx":
                continue
            gm, gv = (int(x) for x in m.group().split("-"))
            jogos.append(rsssf_africa.Jogo(linha=k * 100 + col, mandante=nomes[r], visitante=nomes[col], gm=gm, gv=gv,
                                           texto=f"{pagina}:{k}:{col}"))
    return jogos


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta ("Top Final Table" só com a posição, tabela só com jogos e pontos, tabela incompleta):
    [{pos, nome, j, v, e, d, gp, gc, pts, obs}], com None no que a página não traz."""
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
        if (mn := re.search(r"\s\d", nome)):   # "Bata Bullets (Blantyre) 11 17 pts.": o nome acaba no primeiro número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        obs = " ".join(re.findall(r"\[[^\]]*\]|[A-Z][a-z]+(?:,? [A-Za-z' ]+)?$", resto))
        nums = [int(x) for x in re.findall(r"(?<![\d+-])\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))]
        if len(nums) == 1:   # "1.Bullets  25 ... 58": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums else None
        pts = nums[-1] if len(nums) >= 2 else None
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j, "v": None, "e": None, "d": None,
                      "gp": None, "gc": None, "pts": pts, "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """malawchamp.html: temporada -> (campeão, ""), um por linha ("1983    Berec Power Pack (Blantyre)"), dos "National
    Playoff Winners" (1983) até a contagem ("Number of Titles (since 1983) (42)"). A lista não tem vice nessa parte; a
    linha de 2026 vem em branco (temporada em andamento) e fica de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("malawchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "National Playoff Winners")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m:
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, "")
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
            fases[j.fase] = fases.get(j.fase, 0) + 1
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:5]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
