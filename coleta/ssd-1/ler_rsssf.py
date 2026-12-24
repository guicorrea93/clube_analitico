"""Lê os jogos de cada edição do campeonato do Sudão do Sul: trechos das páginas da RSSSF (data/coleta/ssd-1/rsssf/) com o
leitor comum (rsssf_africa).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/ssd-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (no Sudão do Sul, de 2013 a 2024: grupos ou zonas e uma fase final, em triangular ou numa final; em 2015 mata-mata;
# 2025 e 2025/26 em pontos corridos)
FASES = [
    (r"^(First Stage|Group Stage)\b", ""),
    (r"^(Final Stage|Final Round(?!s)|Championship Round)\b", "Fase final"),
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Championship Final|Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)",
     "Final"),
]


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
        # "22 Brothers FC (Aweil)" (2018; o Aweil United de 2019, "[aka 22 Brothers FC]"): o leitor comum não aceita nome
        # que começa por número (a linha do jogo e a da tabela); vira "Twenty-Two Brothers", que o clube() reconhece
        l = re.sub(r"(?<!\w)22 Brothers\b", "Twenty-Two Brothers", l)
        # 2018: o grupo A partido em "Group A-A" e "Group A-B" (e o "Group A-B Playoff"): o leitor comum só aceita grupo
        # de uma ou duas letras ou números, e lia os dois como "A"; viram "Group A1" e "Group A2"
        l = re.sub(r"\bGroup A-([AB])\b", lambda m: "Group A" + ("1" if m[1] == "A" else "2"), l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido (como no ven-1); a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "A   bye B" / "A   bye" (2014, 2023: a folga da rodada): não é jogo; sai (a linha fica vazia)
            if re.match(r"^\S.*?\s+bye(\s+\S.*)?\s*$", l):
                l = ""
            # jogo sem resultado ("Atlabara    -  Olympic", 2013 a 2019): sai, para não virar jogo sem placar
            if re.match(r"^\S.*?\S\s{2,}-\s+\S.*$", l) and not re.search(r"\d-\s*\d", l):
                l = ""
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


# título da 1ª divisão na página (o topo repete os títulos num índice: vale o último dos 40 primeiros)
_TITULO = (r"^(Championship Tournament \d{4}|Premier League \d{4}|Champions League \d{4}|"
           r"South Sudan (National|Premier) League \d{4}(/\d{2})?)\s*$")


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("Championship Tournament 2013", "Premier League 2014",
    "Champions League 2017", "South Sudan National League 2023", "South Sudan Premier League 2025/26"); as páginas repetem
    o título no índice do topo e o põem de novo antes do campeonato: vale o último dos primeiros 40. O fim é o FIM_SEMPRE
    (a copa ou outra competição)."""
    cab = [i for i, l in enumerate(ls[:40]) if re.match(_TITULO, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só
ANO_UNICO: dict[str, int] = {}
# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {"2025": (12, 1), "2025/26": (9, 1)}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim). INICIO_TEMPORADA: (mês, dia) do começo (2025: dezembro de 2024; 2025/26: setembro)."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo (a copa, a supercopa, o torneio de agosto
# de 2013, as ligas regionais, a National League que virou 2ª divisão em 2026; a navegação do fim da página, "2012.")
FIM_SEMPRE = (r"^(South Sudan Tournament|South Sudan Cup|South Sudan Super Cup|South Sudan National League 2026|"
              r"Regional (Leagues|Cup Tournaments)|Cup Tournaments|Independence Cup|MTN Cup|Inter-state Tournament|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição."""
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


# grupo de cada clube quando a página lista as rodadas das duas zonas juntas, sem tabela (2014: "Zone 1 (Juba)" e "Zone 2
# (Wau)" na lista de participantes): nome de exibição -> grupo; vale para a 1ª fase
GRUPO_DO_CLUBE: dict[str, dict[str, str]] = {
    "2014": {**{c: "1" for c in ("Al-Malakia de Juba", "Yei Central", "Volcano de Torit", "Villa United de Yambio",
                                 "White Bull")},
             **{c: "2" for c in ("Black Eagle de Wau", "Salam de Raja", "Salam de Abyei", "Salam de Aweil",
                                 "Tiger de Kuajok")}},
}


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    from explicacoes import CORRIGE
    jogos, tabelas = [], []
    if e.ogol is not None:
        jogos += ogol_jogos(e)
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            # jogo dado fora de campo cuja decisão foi anulada (explicacoes.CORRIGE com "sem_oficial"): o placar dado que
            # o leitor tirou da nota não vale
            if CORRIGE.get((e.temporada, x.texto), {}).get("sem_oficial"):
                x.gm_of = x.gv_of = None
                x.especial = CORRIGE[(e.temporada, x.texto)].get("esp", "")
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    if e.temporada in GRUPO_DO_CLUBE:
        from clubes_ssd import clube
        g = GRUPO_DO_CLUBE[e.temporada]
        for x in jogos:
            if x.fase == "":
                gm, gv = g.get(clube(x.mandante, e.ano_inicio)), g.get(clube(x.visitante, e.ano_inicio))
                x.grupo = (gm if gm == gv else "Interzonal") if gm and gv else x.grupo
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos([x for x in jogos if not x.texto.startswith("ogol")], e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (nenhuma edição do Sudão do Sul tem: a função fica pela interface do importar)."""
    return []


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """zsoedhonours.html: temporada -> (campeão, vice), um por linha, de "List of Champions" até a contagem ("Number of
    Titles (10)"): "2015    Atlabara FC (Juba)       3-1 Al-Ghazal FC (Wau)" (o placar da final entre os dois) ou "2019
    Atlabara FC (Juba)           Al-Hilal FC (Wau)". "not held" (2016, 2020 a 2022), o torneio "[unofficial]" de 2011/12
    e a 2026/27 em branco ficam de fora (as temporadas que não são edições do pacote)."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("zsoedhonours")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "List of Champions")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not held|\[unofficial\]", m.group(2)):
            continue
        partes = [p for p in re.split(r"\s{2,}", re.sub(r"\s*\[[^\]]*\]\s*$", "", m.group(2))) if p]
        campeao = partes[0].strip()
        vice = re.sub(r"^\d{1,2}-\d{1,2}\s+", "", partes[1]).strip() if len(partes) > 1 else ""
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (campeao, vice)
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
    """Calendário do ogol do ano como jogos (texto "ogol:<id do jogo>"; nenhuma edição usa: o ogol é só a 2ª fonte)."""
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:6]}  fases {fases}")
        if alvo:
            for j in js:
                print(f"   {j.texto:16s} {j.fase!r:14s} g={j.grupo!r:6s} {j.data} {j.mandante} {j.gm}-{j.gv} {j.visitante}"
                      f" esp={j.especial!r} of={j.gm_of}-{j.gv_of} pen={j.pen_m}-{j.pen_v} nota={j.nota!r}")
            for t in ts:
                print(f"   tabela {t.linha} {t.fase!r} g={t.grupo!r}: {[(r['nome'], r['j'], r['pts']) for r in t.linhas]}")
