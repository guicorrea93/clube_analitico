"""Passos comuns da classificação final das ligas da CONCACAF (revisão de 03/12/2026, item 6 de "Antes da próxima coleta").

d02(): ordem da classificação final pela decisão D-02 (opção A, 22/11/2026), quando o título sai de mata-mata, liguilla ou
fase final e os clubes chegaram a fases diferentes:
- campeão; vice (o da lista de campeões, se houver; senão o finalista: o clube que foi mais longe depois do campeão);
- depois, por fase alcançada (nivel de cada importar.py);
- dentro da mesma fase: quem não passou da fase de liga fica na ordem da tabela da liga (a publicada, com punições);
  numa fase final em liga (quadrangular, hexagonal), a ordem da tabela dessa fase; eliminados no mata-mata, pelos pontos
  da campanha toda, saldo e gols pró;
- números = soma de todos os jogos da edição (a tabela da fase de liga não tem os jogos do mata-mata); o ajuste de pontos
  publicado (punição, bônus) continua.
Edição em que todos os clubes ficaram na mesma fase (liga sem fase final): nada muda.
"""
from __future__ import annotations

import re

import rsssf_concacaf

# rebaixado de fato ("Relegated", "descends"), não quem só foi à repescagem ("Relegation Playoff") (item 7; HON1-003)
REBAIXADO = re.compile(r"\brelegated\b|\bdescend|rebaix", re.I)


# título da parte da 2ª divisão na página: o rebaixamento da 1ª acaba aí
_SEGUNDA = re.compile(r"^(second|segunda|2nd|tier 2|primera b|liga (nacional )?de ascenso|ascenso|eerste klasse|"
                      r"division 1\b|d2\b|lower level|third|tercera)", re.I)


# frases de rebaixamento das páginas (RC5-055/056/060/061/062, CRC1-012, GUA1-007, SLV1-006, PAN1-005):
# "Relegated: A, B", "Relegated from first level: A", "Relegated in playoffs: A", "A relegated", "A and B relegated",
# "A are relegated.", "NB: A promoted, B relegated", "A lost promotion/relegation playoff to B and were relegated".
# Não contam: "Relegated to third level: ..." e "Relegated from second level: ..." (a 2ª divisão) nem "relegated to
# amateur/futbol aficionado" (clubes que já não estão na 1ª).
_REL_LISTA = re.compile(r"^\s*(?:NB:\s*)?Relegated(?:\s*\([^)]*\))?(?:\s+(?:from\s+(?:the\s+)?first\s+level|to\s+(?:the\s+)?second\s+level|"
                        r"in\s+(?:the\s+)?play-?offs?|after\s+[^:]+))?\s*:\s*(?P<nomes>.+?)\s*\.?\s*$", re.I)
_REL_PERDEU = re.compile(r"^\s*(?:NB:\s*)?(?P<nome>[^,;:]+?)\s+lost\b.*\b(?:were|was|are|is)\s+relegated\b", re.I)
_REL_FRASE = re.compile(r"(?:^\s*|NB:\s*|[,;:]\s*)(?P<nome>[A-ZÁ-ÚÑ][^,;:()\[\]]*?)\s+(?:(?:are|were|is|was|also)\s+)?(?i:relegated)\b"
                        r"(?!\s+(?:to|from)\s+(?:the\s+)?(?:third|3rd|amateur|regional|\"?f[uú]tbol|second\s+level\s+to))")
_TITULO_PLAYOFF_REB = re.compile(r"^(?:Promotion\s*/\s*)?Relegation\s+Play-?offs?\b", re.I)
# frase de rebaixamento negada ou desfeita (reconferência de 15/12): "to be relegated but reprieved" (RC5-108), "were
# readmitted to the first level" (RC5-109), "thereby escaping relegation" (RC5-110), "remained at the top level" (RC5-114),
# "relegation annulled" (D-140)
_REL_NEGADO = re.compile(r"\breprieved\b|\breadmitted\b|\bescap\w*\s+relegation|\bavoid\w*\s+relegation|\bsaved\s+from\s+relegation|"
                         r"\bremain\w*\s+(?:at|in)\s+(?:the\s+)?(?:top|first)\b|\brelegation\s+(?:was\s+)?(?:annul|cancel|revok|overturn)\w*|"
                         r"\bnot\s+(?:be\s+)?relegated\b|\bno\s+(?:team|club)s?\s+(?:was|were|will\s+be)\s+relegated", re.I)
# título de outra temporada numa página de várias ("1990/91", "1991-92", "Season 1994/95"): o fim da última edição da
# página (RC5-107: a elsalhist da slv-1)
_TITULO_TEMPORADA = re.compile(r"^(?:Season\s+)?(?:19|20)\d{2}(?:\s*[/-]\s*(?:\d{2}|\d{4}))?(?:\s+(?:Season|Championship|"
                               r"Apertura|Clausura|Ouverture|Cl[ôo]ture))?\s*:?\s*$", re.I)


def _nomes_rebaixados(l: str) -> list[str]:
    """Nomes que a linha diz que caíram (ver as frases acima)."""
    s = l.strip()
    if _REL_NEGADO.search(s):
        return []
    if s.startswith("[") and s.count("[") == 1:   # a linha é toda uma nota ("[Bassa and Liberta relegated; ...]", ATG1-001)
        s = s.strip("[] ")
    s = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", s).strip()
    s = re.sub(r"^(?:\d{1,2}|-)\s*\.\s*", "", s)   # linha de tabela sem números ("11.Toni's Store Jugglers Relegated", VIN1-002)
    if not re.search(r"\brelegated\b", s, re.I) or re.search(r"\b(third|3rd)\s+level|from\s+second\s+level", s, re.I):
        return []
    if m := _REL_LISTA.match(s):
        return [n for n in re.split(r",\s*|\s+and\s+|\s*;\s*", m.group("nomes")) if n.strip() and n.strip().lower() != "none"]
    if m := _REL_PERDEU.match(s):
        return [m.group("nome")]
    saida = []
    for m in _REL_FRASE.finditer(s):
        saida += [n for n in re.split(r"\s+and\s+", m.group("nome")) if n.strip()]
    return saida


def _perdedor_playoff(ls, ini: int, fim: int, clube, ano: int) -> set[str]:
    """Perdedor no agregado de cada playoff de rebaixamento ("Relegation Playoff" e os jogos logo abaixo: 1955 Uruguay x
    UCR, cos55)."""
    import rsssf_concacaf
    saida = set()
    for k in range(ini, min(fim, len(ls))):
        if not _TITULO_PLAYOFF_REB.match(ls[k].strip()):
            continue
        gols: dict[str, int] = {}
        pen: dict[str, int] = {}
        for q in range(k + 1, min(k + 16, len(ls))):
            s = ls[q].strip()
            if not s or re.match(r"^((First|Second|Third)\s+Legs?|Replay|Playoff|Leg\s*\d|\[.*\])\b", s, re.I):
                continue
            j = rsssf_concacaf._jogo(ls[q])
            if not j:
                if re.match(r"^\s{2,}\[|^\s*\[", ls[q]):   # autores, data
                    continue
                break
            a, b = clube(j["a"], ano), clube(j["b"], ano)
            if not a or not b or j["gm"] is None:
                continue
            gols[a] = gols.get(a, 0) + j["gm"]
            gols[b] = gols.get(b, 0) + j["gv"]
            if j.get("pen_m") is not None:
                pen = {a: j["pen_m"], b: j["pen_v"]}
        if len(gols) == 2:
            (a, ga), (b, gb) = gols.items()
            if ga != gb:
                saida.add(b if ga > gb else a)
            elif pen and pen.get(a) != pen.get(b):
                saida.add(b if pen[a] > pen[b] else a)
    return saida


def nota_classificacao(r: dict, situacao: str) -> str:
    """Observação da linha da classificação: a punição/bônus de pontos da tabela publicada, a nota da linha (r["nota"]) e o
    rebaixamento de quem também é campeão ou vice (a coluna situação guarda um valor só; PAN1-005: Río Abajo 2014 e CAI La
    Chorrera 2015, vices do torneio e rebaixados pela tabela agregada). r["motivo_ajuste"] troca o texto da punição/bônus
    quando o ajuste tem outra causa (Honduras 1974: os pontos dos pênaltis nos empates, HON1-005)."""
    aj = (r.get("motivo_ajuste") or "punição/bônus de pontos (tabela publicada)") if r.get("ajuste") else ""
    return "; ".join(x for x in (aj, r.get("nota", ""),
                                 "rebaixado" if situacao in ("campeao", "vice") and REBAIXADO.search(r.get("obs") or "") else "")
                     if x)


def rebaixados_do_ano(linhas: list[dict], tabelas: list[dict], e=None, edicoes=None, clube=None) -> None:
    """Marca "Relegated" na observação de quem caiu (item 7 de "Antes da próxima coleta"; refeito em 11/12 pela
    reconferência, RC5-055/056/060/061/062):
    - a tabela acumulada do ano lida no trecho (Aggregate Table, Tabla Anual: mais jogos que a edição);
    - no trecho (ou na página só de tabelas) e, na última edição da página, no resto dela até o título da 2ª divisão:
      linhas de tabela com "Relegated" e as frases de `_nomes_rebaixados`;
    - o perdedor do playoff de rebaixamento (`_perdedor_playoff`), se a tabela da edição o marca "Relegation Playoff".
    Só marca clube que está na classificação da edição."""
    caidos = {x.get("clube") for tb in tabelas if tb.get("acumulada") for x in tb["linhas"]
              if x.get("clube") and REBAIXADO.search(x.get("obs") or "")}
    na_classif = {r["clube"] for r in linhas}
    fontes = (e.trechos or e.tabelas) if e is not None else []
    if e is not None and edicoes and clube and fontes:
        import ler_rsssf
        import rsssf_concacaf
        nomes: set[str] = set()
        perdedores: set[str] = set()
        for pag, ini, fim in fontes:
            ls = ler_rsssf.linhas(pag)
            ini = ini or 0
            if fim is None:
                fim = ler_rsssf.fim_padrao(ls, ini) if hasattr(ler_rsssf, "fim_padrao") else len(ls)
            # (só os trechos das outras edições: a mesma edição pode ter dois trechos na página, cuw 2014-2016)
            ultima = not any(t[0] == pag and (t[1] or 0) > ini for x in edicoes if x is not e for t in (x.trechos or x.tabelas))
            fim2 = fim
            if ultima:   # o resto da página até o título da 2ª divisão (tabela acumulada, repescagem, notas)
                fim2 = next((q for q in range(fim, len(ls)) if ls[q].strip() and ((not re.search(r"\d", ls[q])
                             and _SEGUNDA.match(ls[q].strip())) or _TITULO_TEMPORADA.match(ls[q].strip()))), len(ls))
            for l in ls[ini:fim2]:
                r = rsssf_concacaf.linha_tabela(l)
                if r and REBAIXADO.search(r["obs"] or ""):
                    nomes.add(r["nome"])
                elif not r:
                    nomes.update(_nomes_rebaixados(l))
            if ultima:   # o rebaixamento sai no fim da temporada (o Sporting perdeu o 1º playoff de 2020/21 e se salvou no 2º)
                perdedores |= _perdedor_playoff(ls, ini, fim2, clube, e.ano_inicio)
        desistiu = set()
        for pag, ini, fim in fontes:
            for l in ler_rsssf.linhas(pag)[ini or 0:]:
                if m := re.match(r"^\s*(?:\d{1,2}|-)?\s*\.?\s*(\S.*?)\s+withdr", l, re.I):
                    if c := clube(m.group(1).strip(" ."), e.ano_inicio):
                        desistiu.add(c)
        for n in nomes:
            c = clube(re.sub(r"\s*\([^)]*\)?\s*$", "", n).strip(" ."), e.ano_inicio)
            if c:
                caidos.add(c)
                # clube que desistiu sem jogar (" -.Zacapa  withdrew", guat2025) e a página diz que caiu: entra no fim, sem números
                if c not in na_classif and c in desistiu:
                    linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                                   "ajuste": None, "obs": "withdrew", "fonte": "RSSSF (desistiu; a página diz que caiu)"})
                    na_classif.add(c)
        no_playoff = {r["clube"] for r in linhas if re.search(r"relegation play-?off", r.get("obs") or "", re.I)}
        caidos |= perdedores & no_playoff
    for r in linhas:
        if r["clube"] in caidos and r["clube"] in na_classif and not REBAIXADO.search(r.get("obs") or ""):
            r["obs"] = ((r.get("obs") or "") + " Relegated (página da RSSSF)").strip()


_TITULO_TABELA = re.compile(r"^(Final |Top Final |Reported |Aggregate )?Table\b.*:?\s*$", re.I)
# nome: palavras separadas por um espaço só (as colunas vêm separadas por vários)
_LINHA_PONTOS = re.compile(r"^\s*(?P<pos>\d{1,2}|-)\s*\.\s*(?P<nome>[A-Za-zÀ-ÿ'’&.()\-?]+(?: [A-Za-zÀ-ÿ'’&.()\-?]+)*)"
                           r"(?:\s+(?P<j>\d{1,3}))?(?:\s+(?P<pts>\d{1,3}))?(?:\s+(?P<obs>[^\d\s].*))?\s*$")


_LINHA_VED = re.compile(r"^\s*(?P<pos>\d{1,2}|-)\s*\.\s*(?P<nome>[A-Za-zÀ-ÿ'’&.()\-?]+(?: [A-Za-zÀ-ÿ'’&.()\-?]+)*)\s+(?P<j>\d{1,3})"
                        r"\s+(?P<v>\d{1,3})\s+(?P<e>\d{1,3})\s+(?P<d>\d{1,3})\s+(?P<pts>-?\d{1,3})(?:\s+(?P<obs>[^\d\s].*))?\s*$")


def _linha_ved(s: str) -> dict | None:
    """Linha de tabela com J V E D e pontos, sem os gols (" 1.Transvaal  18  14  3  1   31  Champions")."""
    m = _LINHA_VED.match(s)
    if not m:
        return None
    g = m.groupdict()
    return {"pos": int(g["pos"]) if g["pos"] != "-" else None, "nome": g["nome"], "j": int(g["j"]), "v": int(g["v"]),
            "e": int(g["e"]), "d": int(g["d"]), "pts": int(g["pts"]), "obs": g["obs"] or ""}


def tabela_so_pontos(ls, ini: int, fim: int, clube, ano: int, fonte: str, titulo: re.Pattern = _TITULO_TABELA,
                     misturada: bool = False) -> list[dict]:
    """Tabela final só com pontos (e às vezes os jogos), ou só com a ordem, logo abaixo de um título "Final Table" /
    "Table [only points totals of top-4 confirmed]": "1.Defence Force  28   64", "1.Arnett Gardens (Kingston)  54",
    " 5.Defence Force" (TRI1-003, TRI1-007, JAM1-003, CUW1-005). Devolve as linhas no formato da classificação (V, E, D e
    gols vazios), a maior das tabelas do trecho (4 linhas ou mais), ou [] se não há. `titulo`: o título que abre a tabela
    (a Costa Rica 1992/93 abre por "First Stage.", CRC1-010). `misturada`: aceita também, na mesma tabela, a linha completa e
    a linha com V, E e D sem os gols (Suriname 1956, 1973/74: " 1.Transvaal  18  14  3  1   31  Champions"; SUR1-003,
    RC5-066)."""
    melhor: list[dict] = []
    for i in range(ini, min(fim, len(ls))):
        if not titulo.match(ls[i].strip()):
            continue
        rows, k = [], i + 1
        while k < min(fim, len(ls)) and not ls[k].strip():
            k += 1
        while k < min(fim, len(ls)):
            s = ls[k].rstrip()
            if re.match(r"^\s*[-=_ ]+$", s) and s.strip():
                k += 1
                continue
            m = _LINHA_PONTOS.match(s)
            if (not m or not s.strip()) and misturada and s.strip():
                if (t := rsssf_concacaf.linha_tabela(s)) or (t := _linha_ved(s)):
                    c = clube(re.sub(r"\s*\([^)]*\)?\s*$", "", t["nome"]).strip(), ano)
                    rows.append({"clube": c, "pos": t.get("pos"), "nome": t["nome"], "j": t["j"], "v": t["v"], "e": t["e"],
                                 "d": t["d"], "gp": t.get("gp"), "gc": t.get("gc"), "pts": t["pts"],
                                 "obs": (t.get("obs") or "").strip(), "fonte_linha": k})
                    k += 1
                    continue
            if not m or not s.strip():
                break
            j, pts = m.group("j"), m.group("pts")
            if j and not pts:   # um número só: são os pontos
                j, pts = None, j
            c = clube(re.sub(r"\s*\([^)]*\)?\s*$", "", m.group("nome")).strip(), ano)
            rows.append({"clube": c, "pos": int(m.group("pos")) if m.group("pos") != "-" else None, "nome": m.group("nome"),
                         "j": int(j) if j else None, "v": None, "e": None, "d": None, "gp": None, "gc": None,
                         "pts": int(pts) if pts else None, "obs": (m.group("obs") or "").strip(), "fonte_linha": k})
            k += 1
        if len(rows) >= 4 and all(r["clube"] for r in rows) and len(rows) > len(melhor):
            melhor = rows
    for r in melhor:
        r["fonte"] = fonte
    return melhor


_FASES_FORA_DA_LIGA = ("Desempate", "Repescagem", "Final", "Grande final", "Semifinal", "Quartas de final", "Oitavas de final", "Disputa do")


def completar(linhas: list[dict], clubes: list[str], calc: dict, tabelas: list[dict], jogos: list[dict], pontos,
              parcial: bool) -> None:
    """Clube que jogou a fase de liga e ficou fora da classificação (a tabela escolhida tem só os de cima: "Top Final
    Table" do Suriname, SUR1-003) entra depois dos que estão nela: com todos os jogos na edição, pela soma deles (pontos,
    saldo, gols pró); com parte dos jogos, só pela maior tabela da página que o tenha, na ordem dela (a soma de poucos jogos
    conhecidos não é campanha). Quem só jogou repescagem ou mata-mata (clube da 2ª divisão) não entra."""
    if not linhas:
        return
    na_liga = {c for j in jogos if not str(j.get("fase") or "").startswith(_FASES_FORA_DA_LIGA) for c in (j.get("m"), j.get("v")) if c}
    dentro = {r["clube"] for r in linhas}
    faltam = [c for c in clubes if c not in dentro and c in na_liga]
    if not faltam:
        return
    novas = []
    if parcial and len(dentro) >= 3:   # só o campeão (e o vice) da lista: uma tabela do meio do ano não completa nada
        # só a tabela que tem também todos os que já estão na classificação (a versão completa da mesma tabela; uma tabela
        # de outra fase ou de outra divisão não serve)
        cheias = [tb for tb in tabelas if not tb.get("acumulada") and dentro <= {x.get("clube") for x in tb["linhas"]}]
        # (no empate, a de mais jogos: a tabela final da fase, não a do meio dela; sur 1975/76, SUR1-003)
        for tb in sorted(cheias, key=lambda tb: (-len(tb["linhas"]), -sum(x.get("j") or 0 for x in tb["linhas"])))[:1]:
            for x in tb["linhas"]:
                if x.get("clube") in faltam:
                    novas.append({"clube": x["clube"], "pos_pagina": None, "j": x.get("j"), "v": x.get("v"), "e": x.get("e"),
                                  "d": x.get("d"), "gp": x.get("gp"), "gc": x.get("gc"), "pts": x.get("pts"), "ajuste": None,
                                  "obs": x.get("obs") or "", "fonte": f"RSSSF ({tb.get('fonte', '')}, tabela de outro momento)"})
                    faltam.remove(x["clube"])
    resto = []
    for c in ([] if parcial else faltam):   # com parte dos jogos, a soma deles não é campanha: só entra quem está numa tabela
        x = calc.get(c, [0] * 6)
        if not x[0]:   # sem jogo que conte (anulado, não disputado)
            continue
        resto.append({"clube": c, "pos_pagina": None, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5],
                      "pts": pontos(x[1], x[2], x[3]), "ajuste": 0, "obs": "",
                      "fonte": "calculada (soma dos jogos: o clube não está na tabela publicada)"})
    resto.sort(key=lambda r: (-r["pts"], -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
    linhas.extend(novas + resto)


def posicao_da_pagina(linhas: list[dict]) -> None:
    """Edição só com a tabela da página (ou com parte dos jogos): a posição é a publicada, com os buracos dela ("1.Transvaal
    Champions / . / 6.Robinhood": o Robinhood é 6º, não vice; SUR1-001). Vale quando toda linha tem a posição da página
    (o campeão da lista, sem linha na tabela, fica em 1º) e ela só cresce; senão fica a numeração seguida."""
    pos = [r.get("pos_pagina") for r in linhas]
    if not linhas or not any(pos):
        return
    if pos[0] is None:
        pos[0] = 1
    if None in pos or any(b <= a for a, b in zip(pos, pos[1:])) or pos == list(range(1, len(pos) + 1)):
        return
    for r, p in zip(linhas, pos):
        r["pos"] = p


def _vencedor(j: dict) -> str | None:
    """Vencedor de um jogo de pacote ({"m", "v", "gm", "gv", "j": Jogo com pen_m/pen_v})."""
    gm, gv = j.get("gm"), j.get("gv")
    if gm is None or gv is None:
        return None
    if gm == gv and j.get("j") is not None and j["j"].pen_m is not None and j["j"].pen_v is not None:
        gm, gv = j["j"].pen_m, j["j"].pen_v
    return j["m"] if gm > gv else j["v"] if gv > gm else None


def _sem_desempates(calc: dict, jogos: list[dict]) -> dict:
    """calc menos os jogos das fases que começam por "Desempate" (a mesma conta do conferir.soma de cada liga). Jogo de
    mata-mata que a página chama de "Playoff" (o Arcahaie 1-2 Don Bosco que deu o título do Clôture 2018 do Haiti, RC5-113)
    não é desempate: a liga dá a ele a fase do mata-mata (Final, Semifinal). Grupo do rebaixamento também não (RC5-111)."""
    out = {c: list(x) for c, x in calc.items()}
    for j in jogos:
        if not str(j.get("fase") or "").startswith("Desempate") or j.get("esp") in ("anulado", "n/p", "abd"):
            continue
        gm, gv = j.get("gm"), j.get("gv")
        if j.get("esp") in ("wo_m", "wo_v"):
            res = 1 if j["esp"] == "wo_m" else -1
            gm, gv = (0, 0) if gm is None else (gm, gv)
        elif gm is None or gv is None:
            continue
        else:
            res = (gm > gv) - (gm < gv)
        for a, ga, gb, r_ in ((j.get("m"), gm, gv, res), (j.get("v"), gv, gm, -res)):
            x = out.get(a)
            if not x or x[0] <= 0:
                continue
            x[0] -= 1
            x[1 + (0 if r_ > 0 else 1 if r_ == 0 else 2)] -= 1
            x[4] -= ga
            x[5] -= gb
    return out


def d02(linhas: list[dict], nivel: dict, calc: dict, campeao: str | None, vice: str | None, tabelas: list[dict],
        pontos, jogos: list[dict] | None = None) -> list[dict]:
    """linhas: a classificação montada pela liga (ordem da tabela publicada ou calculada); nivel: fase alcançada por clube;
    calc: clube -> [J, V, E, D, GP, GC] de todos os jogos; tabelas: p["tabelas"] da liga ({"t": Tabela, "linhas": [...]});
    jogos: p["jogos"], para a disputa do 3º lugar (o vencedor fica em 3º, JAM1-002)."""
    terceiro = {_vencedor(j) for j in (jogos or []) if j.get("fase") == "Disputa do 3º lugar"} - {None}
    if not linhas or not campeao:
        return linhas
    niv = {r["clube"]: nivel.get(r["clube"], 0) for r in linhas}
    # ninguém foi mais longe que o campeão (jogo de rebaixamento rotulado como desempate do título não sobe o clube)
    teto = niv.get(campeao, max(niv.values()))
    niv = {c: min(n, teto) for c, n in niv.items()}
    # tabela publicada de uma parte da edição (um torneio de 22 jogos numa temporada de 44, CRC1-001): a maioria dos clubes
    # jogou mais do que ela mostra; aí a ordem da fase de liga sai da soma de todos os jogos, não da tabela
    parcial = sum(1 for r in linhas if r.get("j") is not None and (calc.get(r["clube"]) or [0])[0] > r["j"]) * 2 > len(linhas)
    if len(set(niv.values())) <= 1 and not parcial:
        return linhas
    base = min(niv.values())
    ordem0 = {r["clube"]: k for k, r in enumerate(linhas)}
    # números de todos os jogos para quem jogou mais do que a tabela mostra (os jogos do mata-mata), menos os das fases que
    # não contam ("Desempate - final de turno", "Desempate do rebaixamento"...: RC5-063)
    calc = _sem_desempates(calc, jogos or [])
    for r in linhas:
        x = calc.get(r["clube"])
        if x and r.get("j") is not None and x[0] > r["j"]:
            aj = r.get("ajuste") or 0
            # pontos: os da tabela + os dos jogos a mais; assim fica a pontuação da página onde ela não sai de V-E-D
            # (MLS 1996 e 1999: vitória nos pênaltis vale 1 e a derrota 0, USA1-008); nos outros casos dá o mesmo
            if None not in (r.get("pts"), r.get("v"), r.get("e"), r.get("d")):
                pts = r["pts"] + pontos(x[1] - r["v"], x[2] - r["e"], x[3] - r["d"])
            else:
                pts = pontos(x[1], x[2], x[3]) + aj
            r.update(j=x[0], v=x[1], e=x[2], d=x[3], gp=x[4], gc=x[5], pts=pts)
            if "jogos da fase final" not in r["fonte"]:
                r["fonte"] = r["fonte"].rstrip(")") + " + jogos da fase final)" if r["fonte"].endswith(")") else r["fonte"] + " + jogos da fase final"
    # ordem dentro de uma fase final em liga: a tabela dessa fase que tem todos os clubes do grupo
    por_nivel: dict[int, set] = {}
    for c, n in niv.items():
        por_nivel.setdefault(n, set()).add(c)
    ordem_fase: dict[str, int] = {}
    for n, grupo in por_nivel.items():
        if n == base or len(grupo) < 2:
            continue
        cands = [tb for tb in tabelas if getattr(tb.get("t"), "fase", "") and
                 grupo <= {x.get("clube") for x in tb["linhas"]} and len(tb["linhas"]) <= len(grupo) + 2]
        if cands:
            tb = max(cands, key=lambda tb: sum(x.get("j") or 0 for x in tb["linhas"]))
            for k, x in enumerate(tb["linhas"]):
                if x.get("clube") in grupo:
                    ordem_fase[x["clube"]] = k

    def chave(r):
        c = r["clube"]
        n = niv[c]
        if n == base and not parcial:
            dentro = (ordem0[c],)
        elif c in ordem_fase:
            dentro = (ordem_fase[c],)
        else:
            dentro = (-(r.get("pts") or 0), -((r.get("gp") or 0) - (r.get("gc") or 0)), -(r.get("gp") or 0), ordem0[c])
        return (-n, c not in terceiro) + dentro

    novas = sorted(linhas, key=chave)
    topo = [r for r in novas if r["clube"] == campeao]
    if not vice or not any(r["clube"] == vice for r in novas) or vice == campeao:
        vice = next((r["clube"] for r in novas if r["clube"] != campeao), None)
    topo += [r for r in novas if r["clube"] == vice]
    return topo + [r for r in novas if r["clube"] not in (campeao, vice)]
