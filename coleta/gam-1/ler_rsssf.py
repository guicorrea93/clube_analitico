"""Lê os jogos de cada edição do campeonato da Gâmbia: trechos das páginas da RSSSF (data/coleta/gam-1/rsssf/) com o
leitor comum (rsssf_africa), as classificações incompletas das páginas antigas e a lista de campeões.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")}.
Uso direto: python coleta/gam-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira é a fase de partida); na Gâmbia a liga é sempre de turno e returno, sem
# fases; os títulos ficam para o caso de uma página trazer desempate
FASES = [
    (r"^(Title Play-?off|Play-?off for (the )?(title|championship))", "Desempate do título"),
]

# cidades que as páginas põem entre colchetes depois dos números da tabela ("Champions [Banjul]", 2003/04 a 2006)
_CIDADES = (r"Banjul|Bakau|Serrekunda|Serekunda|Serrekunda West|Serrekunda East|Kanifing|Kanifing Municipality|Brikama|"
            r"Lamin|Sukuta|Farato|Basse|Fajara|Jeshwang|Jeshwang They|Latrikunda|Tallinding|Gunjur|Banjul Division")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # nome com apóstrofo: o leitor comum recusa a linha em que ele é o mandante (protege de "58' Kempes"); sem o
        # apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # "Team Rhino" (2021/22 em diante): o leitor comum recusa linha de tabela cujo nome começa por "Team" (o
        # cabeçalho "Team  P  W ..."), e a tabela se partia; vira "TeamRhino" (o clube() aceita as duas)
        l = re.sub(r"\bTeam Rhino\b", "TeamRhino", l)
        # tabela sem os gols, com um traço no lugar ("1.Wallidan (Banjul)  18 11  5  2   -    38  Champions", 2000/01 e
        # 1999/00): o traço era lido como "-38" pontos; sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+\s+\d+\s+\d+\s+\d+)\s+-\s+(\d+\b)", r"\1  \2", l)
        # saldo real entre colchetes entre os gols e os pontos (" 1. Wallidan FC  18  6 11  1 19-11 [+8]  29 Champions",
        # 2005): a linha não era lida; o saldo sai da linha e vai para o fim, como nota
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\d+-\s*\d+)\s+(\[[+-]?\s*\d+\])\s+(\d+)(.*)$", r"\1  \3\4  \2", l)
        # nota de jogos sem gols depois dos pontos (" 1. Real  18 10  5  3 15- 6 35  [*3]  Champions", 2007): fica; a
        # cidade entre colchetes depois dos números (" 1. Wallidan FC  18 11  5  2  27-11  38  Champions [Banjul]") vai
        # para junto do nome, que o clube() usa
        if (t := rsssf_africa.linha_tabela(l)) and "(" not in t["nome"] and \
                (mc := re.search(rf"\[({_CIDADES})\]", l)) and l.find(t["nome"]) >= 0:
            k = l.find(t["nome"]) + len(t["nome"])
            l = l[:k] + f" ({mc.group(1)})" + l[k:mc.start()] + l[mc.end():]
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            # (com nota: "Mass Sosseh  lt  Starlight  [by 1 goal]" -> "[lt; by 1 goal]", a marca e a nota juntas)
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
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


# título da 1ª divisão numa página de temporada: "Gambia FA League" e "Division One" (1995, 1997/98), "Piccadilly League
# 1998/99", "LTI League 1999/2000", "First Level" (2002), "GFA League Division I" (2002/03, 2003/04), "GFA League First
# Division" (2005 a 2009) e "GFA League First Division 2014" (2010 em diante, o índice do topo repete o título: vale o
# último dos 60 primeiros)
_TITULO = (r"^(Gambia FA League|Division One|First Division|First Level|Piccadilly League\b.*|LTI League\b.*|"
           r"GFA League (?:Division I|First Division)\b.*)\s*$")


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do último título dos 60 primeiros (_TITULO); o fim é o
    FIM_PADRAO (a copa ou outra competição depois da primeira tabela ou jogo)."""
    cab = [i for i, l in enumerate(ls[:60]) if re.match(_TITULO, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só (2000/01 e 2001/02: jogos de janeiro a junho; 1999/00:
# as datas da página vão de 28/02 a 01/08/2000, e o "[Aug 1]" ia para 1999)
ANO_UNICO: dict[str, int] = {"1999/00": 2000, "2000/01": 2001, "2001/02": 2002}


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


# títulos que encerram a 1ª divisão mesmo antes de uma tabela ou jogo: as copas (GFA Cup, GFF Cup, FA National Cup), a
# supercopa, a 2ª e a 3ª divisões, as ligas e torneios regionais, o play-off de acesso e rebaixamento (decisão do
# Guilherme, 23/12/2026: fica de fora) e a navegação do fim da página ("1996", "1999/2000")
FIM_SEMPRE = (r"^(Cup Tournaments|Cups \d{4}|Cup \d{4}|Gambia Cup|GFA Cup|GFF Cup|National FA Cup|FA National Cup|"
              r"Super Cup|Second Level|Second Division|Division Two|GFA League Second Division|2\. Division|Third Level|"
              r"Third Division|Regional|GFA League Regional|Promotion/Relegation Playoff|Promotion Playoff|"
              r"Promotion Tournaments|GFA President|President.s|GFA League Cup|District|Muhammed Yahya|Kanifing|"
              r"Serrekunda East Knock|\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
# ("Table (based on known results w/o some goals):" era lida como jogo, pelo "w/o")
IGNORAR: list[str] = [r"^Table \(based on known results"]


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
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos([x for x in jogos if not x.texto.startswith("ogol")], e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta das páginas antigas: [{pos, nome, cidade, j, v, e, d, gp, gc, pts, obs, pagina, linha,
    bloco, participante}], com None no que a página não traz. Edicao.parcial é um trecho ou uma lista deles (bloco: o
    índice do trecho). Formatos: a tabela sem os gols (" 1.Wallidan (Banjul)  18 11  5  2   -    38  Champions"), só os
    pontos (" 1.Wallidan (Banjul)   23 pts", " 7.Wallidan (Banjul)   15 [2 matches in hand]"), só os jogos ("
    8.Flamenins     18": o número igual aos jogos da primeira linha do trecho), só o nome (" 2.Real", " 8.Flamenins") e a
    lista de participantes sem posição ("Hawks (champions)", "Flamenins (relegated)", "Real (Banjul)")."""
    if not e.parcial:
        return []
    saida = []
    for bloco, (pagina, ini, fim) in enumerate([e.parcial] if isinstance(e.parcial, tuple) else e.parcial):
        saida += [{**r, "pagina": pagina, "bloco": bloco} for r in _parcial(pagina, ini, fim)]
    return saida


def _parcial(pagina: str, ini: int, fim: int) -> list[dict]:
    saida = []
    jogos_1 = None   # jogos da primeira linha com números (para "8.Flamenins  18", só os jogos)
    for k, l in enumerate(linhas(pagina)[ini:fim], ini):
        s = l.strip()
        if not s or re.fullmatch(r"[-=.\s]+", s) or s.endswith(":"):
            continue
        cheia = rsssf_africa.linha_tabela(l)
        if cheia:
            saida.append({**cheia, "obs": cheia.get("obs", ""), "linha": k, "participante": False})
            jogos_1 = jogos_1 if jogos_1 is not None else cheia["j"]
            continue
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        participante = False
        if not m:   # participante sem posição: "Hawks (champions)", "Real (Banjul)", "Flamenins FC (Banjul) [newly ...]"
            m = re.match(r"^()([A-Z][^\d\[]*?)\s*((?:\[[^\]]*\]\s*)*)$", s)
            if not m:
                continue
            participante = True
        nome, resto = m.group(2).strip(), (m.group(3) or "")
        obs = []
        if (mp := re.search(r"\((champions|relegated|promoted)\)", nome)):
            obs.append(mp.group(1))
            nome = (nome[:mp.start()] + nome[mp.end():]).strip()
        if (mn := re.search(r"\s(\d.*)$", nome)):   # "Flamenins     18": um espaço só antes do número
            nome, resto = nome[:mn.start()].strip(), f"{mn.group(1)}  {resto}"
        cid = re.search(r"\(([^)]+)\)\s*$", nome)
        notas = re.findall(r"\[([^\]]*)\]", resto)
        resto = re.sub(r"\[[^\]]*\]", " ", resto)
        obs += notas + re.findall(r"[A-Za-z][A-Za-z ]*[A-Za-z]", resto.replace("pts", ""))
        nums = [int(x) for x in re.findall(r"\b\d+\b", resto)]
        j = v = emp = d = pts = None
        if len(nums) == 5 and nums[1] + nums[2] + nums[3] == nums[0]:   # "18 11  5  2  38" (sem os gols)
            j, v, emp, d, pts = nums
        elif len(nums) == 4 and nums[1] + nums[2] + nums[3] == nums[0]:   # "18 9 4 5" (sem os pontos; 2001/02: "18 11 4 3 37")
            j, v, emp, d = nums
        elif len(nums) == 2:
            j, pts = nums
        elif len(nums) == 1:
            if jogos_1 is not None and nums[0] == jogos_1:
                j = nums[0]
            else:
                pts = nums[0]
        if j is not None:
            jogos_1 = jogos_1 if jogos_1 is not None else j
        saida.append({"pos": int(m.group(1)) if m.group(1) else None, "nome": nome,
                      "cidade": cid.group(1) if cid else None, "j": j, "v": v, "e": emp, "d": d, "gp": None, "gc": None,
                      "pts": pts, "obs": " ".join(obs), "linha": k, "participante": participante})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """gambchamp.html: temporada -> (campeão, ""), um por linha ("1965/66 Augustinians (Bathurst)"), de "since
    independence" em diante (antes, a era colonial, fora do escopo) até a contagem ("Championships (57; since
    independence only)"). A lista não tem vice. "not finished" (1988/89), "not held" (1989/90) e "not completed"
    (1990/91, 2019/20) ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("gambchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "since independence")
    for l in ls[ini:]:
        if l.strip().startswith("Championships ("):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not finished|not held|not completed", m.group(2)):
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
    """Calendário do ogol do ano como jogos (texto "ogol:<id do jogo>"). A fase "R12" é a 12ª rodada. (Nenhuma edição da
    Gâmbia usa o ogol como base: ele é só a 2ª fonte.)"""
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[(t.linha, len(t.linhas)) for t in ts][:5]}  "
              f"parcial {len(parcial(e))}  esp {dict((k, sum(1 for j in js if j.especial == k)) for k in {j.especial for j in js} if k)}")
