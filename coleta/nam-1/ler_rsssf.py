"""Lê os jogos de cada edição do campeonato da Namíbia: trechos das páginas da RSSSF (data/coleta/nam-1/rsssf/) com o
leitor comum (rsssf_africa) e, para conferir, o calendário do ogol.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/nam-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (na Namíbia: liga de turno e returno; em 1994, grupos e o playoff do título em mata-mata; "Final Round [Oct 20]", 1985,
# é a última rodada da liga, não uma fase; "Fall Round" e "Spring Round", 1997/98, são os dois turnos)
FASES = [
    (r"^(Group Stage)\b", ""),
    (r"^(3rd|third)[-/ ]", "Jogos de classificação"),   # "Third Place Match" (1994)
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Championship Final|Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)",
     "Final"),
]

# cidades que a página põe entre colchetes depois dos números (" 1.Black Africa  22 13 7 2 49-27 46  [Windhoek]")
_CIDADES = (r"Windhoek|Walvis Bay|Kuisebmund|Kuisebmond|Tsumeb|Okahandja|Otjiwarongo|Oshakati|Grootfontein|Outjo|Rundu|"
            r"Gobabis|Marienthal|Mariental|Otavi|Keetmanshoop|Swakopmund|Karasburg|Rehoboth|Katima Mulilo|Ondangwa|"
            r"Oshikango|Helao Nafidi|Ongwediva|L[uü]deritz|Khorixas|Omuthiya|Nkurenkuru|Katutura|Khomasdal|Mondesa|"
            r"Okakarara|Eenhana|Opuwo|Usakos|Oranjemund|Aranos|Ondjiva|Okahao|Outapi|Arandis")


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
        # jogos anulados ("[Apr 25 - annulled]" até a linha em branco): saem da leitura; a linha fica vazia para não mudar
        # a numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo: o leitor comum recusa a linha em que ele é o mandante; sem o apóstrofo a linha é lida
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # campanha do clube expulso, na linha de baixo do nome ("   record at expulsion:     8   1  5  2   7- 8   8",
        # 2018/19): era lida como uma tabela de um clube só; sai
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 6.Clube  [-16] 19  5  9 ..."): sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # tabela com a cidade entre colchetes depois dos números (" 1.Black Africa  22 13  7  2  49-27  46  [Windhoek]",
        # 1997/98 em diante): a cidade vai para junto do nome, que o clube() usa
        if (t := rsssf_africa.linha_tabela(l)) and "(" not in t["nome"] and \
                (mc := re.search(rf"\[({_CIDADES})\??\]", l)) and l.find(t["nome"]) >= 0:
            k = l.find(t["nome"]) + len(t["nome"])
            l = l[:k] + f" ({mc.group(1)})" + l[k:mc.start()] + l[mc.end():]
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            # (com nota: "Liverpool  lt  Orlando Pirates   [by 2 goals?]" -> "[lt; by 2 goals?]")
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


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da liga: começa logo depois do título ("NNSL Super league", 1985 a 1988; "Premier League", 1990 a
    1999; "\"Tafel Lager\" Premier League", 2001/02 a 2006/07; "Namibia Premier League" e "MTC Namibia Premier League",
    2007/08 a 2018/19; "Namibia Premiership", 2022/23 em diante); de 2009/10 em diante a página repete o título no índice
    do topo e o põe de novo antes da liga: vale o último dos primeiros 40. O fim é o FIM_PADRAO."""
    rx = r"^(\"?Tafel Lager\"? |MTC )?(Namibia )?(NNSL\b.*|Premier League|Premiership)\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só
ANO_UNICO: dict[str, int] = {}
# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
# (1997/98: a 1ª rodada foi em 19/jul de 1997 e os últimos jogos em 4 e 5/jul de 1998; com o corte de 20 dias antes
# da 1ª rodada, os de julho de 1998 caíam em 1997; o começo em 26/jul põe o corte em 6/jul)
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {"1997/98": (7, 26)}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos), com os jogos da edição inteira."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram a liga mesmo antes de uma tabela ou jogo: a liga paralela, as copas, a 2ª divisão, os play-offs de
# acesso e rebaixamento e a navegação do fim da página
FIM_SEMPRE = (r"^(Central Football League|Western League|Northern First League|Karib\b|Mainstay Cup|Hans and Louis|"
              r"Champion of Champions|JPS Cup|Hansa\b|Stoessel|July Cup|Hasso|Promotion (Playoff|Qualifying)|"
              r"Promotion/Relegation Playoffs?|Relegation Playoff|Qualifying Playoff|NNSL First Division|Second Level|Namibia Second Level|"
              r"Namibia Cups|Cup Tournaments|Cups \d{4}|\"?Tafel Lager\"? NFA Cup|NFA Cup|MTL NFA Cup|Leo NFA Cup|"
              r"FNB\b|Bidvest|Debmarine|Namibian Newspaper Cup|Newspaper Cup|Standard Bank|Harders Cup|"
              r"First Division\s*$|Second Division\s*$|Third Division\s*$|Regional Leagues\s*$|"
              r"\d{4}(/\d{2,4})?( \(Namibia\))?\.?\s*$|list of (cup )?(champions|winners)|older data)")
# notas que o leitor pegava como jogo: "Table (missing rounds 12-15):" e "Rounds 12-15 missing" (2001/02), "In rounds
# 11 and 12 Blue Waters won twice with a total goal record of 12-2" (2004/05) e "Liverpool lost  0-3  at home (to
# Ramblers?)" (2002/03: o adversário não é certo; fica de fora)
IGNORAR: list[str] = [r"^Table \(missing", r"^Rounds \d+-\d+ missing", r"^In rounds? \d", r"^Liverpool lost\b"]


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição."""
    viu = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if re.match(FIM_SEMPRE, s) and viu:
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
        # (edição só com a tabela: a linha cujas vitórias, empates e derrotas não somam os jogos também entra, como a
        # página publica, com a marca; o leitor comum a recusava e a tabela se partia em duas: 1988 e 1991)
        orig = rsssf_africa.linha_tabela
        rsssf_africa.linha_tabela = _linha_tabela_frouxa
        try:
            tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
        finally:
            rsssf_africa.linha_tabela = orig
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos([x for x in jogos if not x.texto.startswith("ogol")], e)
    return jogos, tabelas


_LINHA_TAB_ORIG = rsssf_africa.linha_tabela
MARCA_SOMA = "[a página: vitórias, empates e derrotas não somam os jogos]"


def _linha_tabela_frouxa(l: str, frouxa: bool = False) -> dict | None:   # (o 2º argumento é o do comum; não muda nada)
    """rsssf_africa.linha_tabela, aceitando também a linha de 7 números em que V+E+D não é J (" 7.Orlando Pirates  30
    10 12  7  56-43  32", 1991): a observação leva MARCA_SOMA."""
    r = _LINHA_TAB_ORIG(l)
    if r:
        return r
    m = rsssf_africa._LINHA_TAB.match(l)
    if not m:
        return None
    n = [int(x) for x in re.findall(r"\d+", m.group("nums"))]
    nome = re.sub(r"\s+", " ", m.group("nome")).strip(" .")
    if len(n) != 7 or not re.search(r"[A-Za-zÀ-ÿ]{2}", nome):
        return None
    j, v, em, d, gp, gc, pts = n
    resto = (m.group("resto") or "").strip()
    return {"pos": int(m.group("pos")) if m.group("pos") else None, "nome": nome,
            "cidade": mc.group(1) if (mc := re.search(r"\(([^)]+)\)", resto)) else None, "j": j, "v": v, "e": em,
            "d": d, "gp": gp, "gc": gc, "pts": pts, "obs": f"{resto} {MARCA_SOMA}".strip()}


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta da página: [{pos, nome, j, v, e, d, gp, gc, pts, obs, participante, sem_pos}], com None
    no que a página não traz. Formatos:
    - " 1.Tigers   14   19  Champions" (jogos e pontos), " 1.Liverpool   57  Champions" (só os pontos), " 3.African
      Stars  26   51-35" (jogos e gols), " 1.Black Africa  26 14 7 5 70-39 35" (a linha inteira), " 4.Ramblers" (sem
      números), "  .Black Africa  30  9 11 10  -  38" (vitórias, empates e derrotas, sem os gols);
    - "  .Orlando Pirates" logo abaixo de um clube com posição: empatado com o de cima (a mesma posição); depois de uma
      linha em branco: posição desconhecida (fica a seguinte, com a marca sem_pos);
    - "Black Africa   (champions)", "Civics  (3rd)", "Namib Woestyn  (relegated)", "Blue Waters" (1995 e 1996): a lista dos
      participantes, na ordem da página; só o campeão e o "(3rd)" / "(4th)" têm posição.
    A cidade entre colchetes ("[Windhoek]") sai."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida: list[dict] = []
    branco = False
    for l in rsssf_africa.texto(PASTA / f"{pagina}.html")[ini:fim]:
        s = l.strip()
        if not s:
            branco = True
            continue
        if re.fullmatch(r"[-\s]+|\.", s) or s.endswith(":") or re.match(r"^(NB|\[)", s):
            continue
        cid = re.search(rf"\[({_CIDADES})[^\]]*\]", s)
        s = re.sub(r"\s*\[[^\]]*\]", "", s).strip()
        sem_pos = participante = False
        pos_lista = None
        m = re.match(r"^(\d{1,2})?\.\s*(\S.*?)(?:\s{2,}(.*))?$", s)
        if m:
            nome, resto = m.group(2).strip(), (m.group(3) or "")
            if m.group(1):
                pos = int(m.group(1))
            elif saida and not branco:
                pos = saida[-1]["pos"]   # empatado com o de cima
            else:
                pos, sem_pos = (saida[-1]["pos"] + 1 if saida else 1), True
        else:   # lista de participantes ("Black Africa   (champions)")
            mm = re.match(r"^(\S.*?)(?:\s+\(([^)]*)\))?$", s)
            nome, resto = mm.group(1).strip(), (mm.group(2) or "")
            pos = len(saida) + 1
            if (mo := re.fullmatch(r"(\d+)(?:st|nd|rd|th)", resto)):
                pos_lista = int(mo.group(1))
            participante = resto.lower() != "champions" and pos_lista is None
        branco = False
        obs = " ".join(re.findall(r"\b(Champions|champions|Relegated|relegated)\b", resto))
        resto = re.sub(r"\b(Champions|champions|Relegated|relegated|\d+(?:st|nd|rd|th))\b", "", resto)
        gols = re.search(r"(\d+)-\s*(\d+)", resto)
        if gols:
            resto = resto[:gols.start()] + " " + resto[gols.end():]
        nums = [int(x) for x in re.findall(r"\b\d+\b", resto)]
        j = v = em = d = pts = None
        if len(nums) == 6 and nums[1] + nums[2] + nums[3] == nums[0]:   # "26 14 7 5 70-39 35" sem o traço
            j, v, em, d, pts = nums[0], nums[1], nums[2], nums[3], nums[-1]
        elif len(nums) == 5 and nums[1] + nums[2] + nums[3] == nums[0]:   # "30 9 11 10 - 38"
            j, v, em, d, pts = nums
        elif len(nums) == 2:
            j, pts = nums
        elif len(nums) == 1:
            if gols:
                j = nums[0]   # "26   51-35": jogos e gols, sem os pontos
            else:
                pts = nums[0]
        saida.append({"pos": pos_lista or pos, "nome": nome, "cidade": cid.group(1) if cid else None, "j": j, "v": v,
                      "e": em, "d": d, "gp": int(gols.group(1)) if gols else None,
                      "gc": int(gols.group(2)) if gols else None, "pts": pts, "obs": obs,
                      "participante": participante, "sem_pos": sem_pos})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """namichamp.html: temporada -> (campeão, ""), um por linha ("1985    Tigers (Windhoek)"), da NNSL ("Namibia National
    Soccer League") em diante (antes, as ligas regionais e o SWA Championship, fora do escopo) até a contagem "since
    1991"; a contagem da NNSL ("Number of Titles (NNSL, 6)") no meio fica de fora. A lista não tem vice. "not held"
    (1997, 2016/17, 2019/20, 2020/21, 2021/22) fica de fora; "1998" é a 1997/98 (ROTULO_LISTA)."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("namichamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "Namibia National Soccer League")
    contagem = False
    for l in ls[ini:]:
        s = l.strip()
        if s.startswith("Number of Titles (since"):
            break
        if s.startswith("Number of Titles"):
            contagem = True
            continue
        if s == "Since independence":
            contagem = False
            continue
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", s)
        if contagem or not m or re.search(r"not held", m.group(2)):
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
    if not (pasta / "edicoes.json").exists():
        return saida
    for ed in json.loads((pasta / "edicoes.json").read_text(encoding="utf-8")):
        f = pasta / f"{ed['id']}.json"
        if f.exists():
            saida.setdefault(ed["id"], []).extend(json.loads(f.read_text(encoding="utf-8")))
    return saida


_OG: dict[int, list[dict]] | None = None
OGOL_FASES = {"POff": "Desempate do título", "POut": "Desempate do rebaixamento", "F": "Final", "RF": "Fase final"}


def ogol_jogos(e: Edicao) -> list[rsssf_africa.Jogo]:
    """Calendário do ogol do ano como jogos (texto "ogol:<id do jogo>"). A fase "R12" é a 12ª rodada. (O ogol não é a
    base de nenhuma edição da Namíbia; fica para o caso de precisar.)"""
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
        saida.append(rsssf_africa.Jogo(linha=k, mandante=g["mandante"], visitante=g["visitante"], gm=g["gols_mandante"],
                                       gv=g["gols_visitante"], rodada=int(rod.group(1)) if rod else g.get("rodada"),
                                       data=g["data"] if g["data"][:4] != "0000" else None, fase=fase, grupo=grupo,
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
