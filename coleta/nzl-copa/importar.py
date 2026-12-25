"""Junta as fontes da Chatham Cup e grava o pacote em data/coleta/nzl-copa/pacote/ e o relatório em docs/coleta/nzl-copa.md.

Fontes:
- Wikipédia em inglês (wikipedia_cc.py): os jogos de 1923 a 1964, com data, estádio, cidade e autores (dos jornais da
  época, no Papers Past);
- Ultimate NZ Soccer (unzs.py): todas as finais e as finais das ilhas; o campeão e o vice;
- RSSSF (nzcuphist.html): a lista de finais, segunda fonte do campeão e do placar da final.

Classificação: calculada (fase alcançada; depois pontos, 3 por vitória, saldo e gols pró), como nas outras copas; o W.O.
conta como vitória sem gols. Título dividido (1952): dois campeões, sem vice (D-162, 23/12/2026).

Uso: python coleta/nzl-copa/importar.py
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import conferir as conf  # noqa: E402
import unzs  # noqa: E402
from clubes_copa import CLUBES, clube  # noqa: E402
from edicoes import ANO_FIM, ANOS, CO_CAMPEOES, PACOTE, RELATORIO, SEM_CAMPEAO, SEM_EDICAO, SLUG  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from ler import FASES, ler  # noqa: E402

_esp = importlib.util.spec_from_file_location("clubes_nzl", AQUI.parent / "nzl-1" / "clubes_nzl.py")
clubes_nzl = importlib.util.module_from_spec(_esp)   # cidade e região dos clubes que estão na nzl-1
_esp.loader.exec_module(clubes_nzl)

FONTE = {"wikipedia": "Wikipédia", "unzs": "Ultimate NZ Soccer", "rsssf": "RSSSF"}
ORDEM_FONTES = ("unzs", "rsssf", "wikipedia")
NAO_CASARAM: set[tuple[int, str]] = set()   # (ano, nome) das outras fontes que não casaram (relatório)
DIVERGENCIAS_P2: list[str] = []   # "ano, fase: A x B: placar ..." (relatório)
TRADUZ = {   # notas da Wikipédia, em português
    "Huntly protested the result": "o Huntly protestou o resultado",
    "Extra time not played due to fading light": "sem prorrogação, pela falta de luz",
    "Match abandoned": "",
    "First ever floodlit match in New Zealand": "o primeiro jogo com iluminação artificial na Nova Zelândia",
    "Match abandoned after 30 minutes": "aos 30 minutos",
    "Final quarter of match played under floodlights": "o último quarto do jogo com iluminação artificial",
    "Match result void after protest by Swifts": "resultado anulado depois do protesto do Swifts",
    "No extra time played": "sem prorrogação",
    "Taylorville walked off in the 80'": "o Taylorville abandonou o campo aos 80 minutos",
    "Western won match on corners 3–1": "o Western passou nos escanteios (3-1)",
    "Rovers won on corners": "o Rovers passou nos escanteios",
    "aet": "",
    "replayed": "",
}


def vencedor(j) -> str | None:
    if j.especial in ("wo_m", "wo_v", "vit_m", "vit_v"):
        return j.mandante if j.especial[-1] == "m" else j.visitante
    if j.gm is None or j.especial in ("abd", "anulado"):
        return None
    if j.gm != j.gv:
        return j.mandante if j.gm > j.gv else j.visitante
    if j.pen_m is not None and j.pen_v is not None and j.pen_m != j.pen_v:
        return j.mandante if j.pen_m > j.pen_v else j.visitante
    m = re.search(r"o (.+?) passou nos escanteios", traduz(j.nota))
    if m:
        for c in (j.mandante, j.visitante):
            if m.group(1).lower() in c.lower():
                return c
    return None


def traduz(nota: str) -> str:
    m = re.fullmatch(r"Replayed (\d{1,2}) (July|August|June|May|September)", nota)
    if m:   # "Replayed 22 July": a data do jogo repetido
        return f"repetido em {int(m.group(1)):02d}/{dict(May=5, June=6, July=7, August=8, September=9)[m.group(2)]:02d}"
    return TRADUZ.get(nota, nota)


def campeao(ano: int) -> tuple[str | None, str | None, str]:
    """(campeão, vice, texto da fonte) pelo Ultimate NZ Soccer (a última linha da final: o jogo repetido), conferido com a
    RSSSF."""
    if ano in SEM_CAMPEAO:
        return None, None, SEM_CAMPEAO[ano]
    if ano in CO_CAMPEOES:   # título dividido: os dois são campeões, sem vice (D-162)
        return CO_CAMPEOES[ano][0], None, CO_CAMPEOES[ano][2]
    f = unzs.finais()[ano][-1]
    # a província só desfaz o nome genérico ("Thistle (Auckland)"); sem regra, o nome sozinho (automático, sem ela)
    c = clube(f"{f['vencedor']} ({f['prov_v']})", ano) or clube(f["vencedor"], ano, auto=True)
    v = clube(f"{f['vice']} ({f['prov_vice']})", ano) or clube(f["vice"], ano, auto=True)
    rs = conf.finais_rsssf().get(ano, [])
    if rs:
        a, b, ga, gb, _ = rs[-1]
        ra, rb = clube(a, ano, auto=True), clube(b, ano, auto=True)
        rc = ra if ga > gb else rb if gb > ga else None
        txt = f"Ultimate NZ Soccer: {c}; RSSSF: {rc or 'final empatada'}"
        assert rc in (c, None), f"{ano}: campeão {c} x RSSSF {rc}"
    else:
        txt = f"Ultimate NZ Soccer: {c}; RSSSF: sem a informação"
    return c, v, txt


def classificacao(ano: int, jogos, camp: str | None, vice: str | None) -> list[dict]:
    if not camp:
        return []
    nivel = {f: k for k, f in enumerate(FASES)}
    s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": -1})
    for j in jogos:
        for c in (j.mandante, j.visitante):
            s[c]["fase"] = max(s[c]["fase"], nivel[j.fase])
        if j.especial in ("abd", "anulado") or (j.gm is None and j.especial not in ("wo_m", "wo_v", "vit_m", "vit_v", "awd")):
            continue
        venc = vencedor(j) if j.especial in ("wo_m", "wo_v", "vit_m", "vit_v") else None
        for c, a, b in ((j.mandante, j.gm, j.gv), (j.visitante, j.gv, j.gm)):
            r = s[c]
            r["j"] += 1
            if venc:
                r["v" if c == venc else "d"] += 1
                continue
            if a is None:   # "awd" sem placar: derrota para os dois (os dois desclassificados, 2013)
                r["d"] += 1
                continue
            r["v" if a > b else "e" if a == b else "d"] += 1
            r["gp"] += a
            r["gc"] += b
    co = CO_CAMPEOES.get(ano, (None, None))[1]
    ordem = sorted(s, key=lambda c: (c != camp, c != co, c != vice, -s[c]["fase"], -(3 * s[c]["v"] + s[c]["e"]),
                                     -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c))
    out = []
    for k, c in enumerate(ordem, 1):
        r = s[c]
        out.append({"pos": k, "clube": c, **{x: r[x] for x in ("j", "v", "e", "d", "gp", "gc")},
                    "pts": 3 * r["v"] + r["e"], "situacao": "campeao" if c in (camp, co) else "vice" if c == vice else "",
                    "obs": f"alcançou: {FASES[r['fase']].lower()}"})
    return out


def _csv(arquivo: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def _ordem_datas(jogos: list) -> None:
    """A data que veio da RSSSF (sem a da Wikipédia) e põe um clube numa fase antes da fase anterior dele fica vazia, com a
    nota (revisão de 24/12/2026, NZLC-014: a página tem erros, como o "[Jul 1]" da 2ª rodada de 2015, depois da 3ª, de 27/06,
    e o "[May 2]" da 2ª rodada do Sul de 2003). Dos dois jogos do clube, sai a data que também cai fora da data do meio da
    fase do outro jogo; as fases regionais se cruzam entre as regiões, por isso a conta é por clube."""
    from ler import FASES
    meio = {}
    for f in FASES:
        ds = sorted(j.data for j in jogos if j.fase == f and j.data)
        if ds:
            meio[f] = ds[len(ds) // 2]
    da_rsssf = lambda j: j.data and "data da RSSSF" in (j.nota or "")
    por_clube = defaultdict(list)
    for j in jogos:
        if j.data and j.fase in FASES:
            por_clube[j.mandante].append(j)
            por_clube[j.visitante].append(j)
    tirar = set()
    for js in por_clube.values():
        for a in js:
            for b in js:
                if FASES.index(a.fase) < FASES.index(b.fase) and a.data > b.data and (da_rsssf(a) or da_rsssf(b)):
                    if da_rsssf(a) and (a.data > meio[b.fase] or not da_rsssf(b)):
                        tirar.add(id(a))
                    elif da_rsssf(b):
                        tirar.add(id(b))
    for j in jogos:
        if id(j) in tirar:
            j.nota = j.nota.replace("data da RSSSF", f"data desconhecida (a RSSSF dá {j.data[8:10]}/{j.data[5:7]}, que põe o jogo "
                                    "depois de um jogo do clube na fase seguinte, ou antes de um da anterior)")
            j.data = None


def gravar() -> list[dict]:
    PACOTE.mkdir(parents=True, exist_ok=True)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    ed_l, fa_l, pa_l, go_l, cl_l, co_l, resumo = [], [], [], [], [], [], []
    for ano in ANOS:
        jogos, falta = ler(ano)
        _ordem_datas(jogos)
        # até 1964 todo nome tem de ter clube; de 1965 em diante, o nome da RSSSF ou da Wikipédia que não casou com nenhum
        # jogo do Ultimate NZ Soccer (seleção provincial, outro torneio da página, patrocinador) só fica fora da junção
        assert not falta or ano >= 1965, f"{ano}: nomes sem clube {falta}"
        NAO_CASARAM.update((ano, n) for n in falta)
        camp, vice, txt_camp = campeao(ano)
        difs = conf.conferir(ano, jogos)
        n_gols = n_autor = 0
        for n, j in enumerate(jogos, 1):
            pid = f"{ano}-{n:04d}"
            for x in [j] + getattr(j, "outras", []):   # as grafias de todas as fontes do jogo
                nomes_fonte[j.mandante if x.mandante == j.mandante else j.visitante][f"{x.fonte}:{x.nome_m}"].append(ano)
                nomes_fonte[j.visitante if x.visitante == j.visitante else j.mandante][f"{x.fonte}:{x.nome_v}"].append(ano)
            fontes = getattr(j, "fontes", [j.fonte])
            obs, esp, gm, gv = [], "", j.gm, j.gv
            if j.especial in ("wo_m", "wo_v"):
                esp, gm, gv = "wo", None, None
                obs.append(f"W.O. a favor do {vencedor(j)}")
            elif j.especial in ("vit_m", "vit_v"):   # vitória sem placar conhecido (código de 23/12)
                esp, gm, gv = j.especial, None, None
                obs.append(f"vitória do {vencedor(j)} sem placar conhecido")
            elif j.especial == "awd":   # decidido fora de campo: os gols são o placar dado (NZLC-016)
                esp = "awd"
            elif j.especial == "abd":
                esp, gm, gv = "abd", None, None
                obs.append("abandonado" + (f" com {j.gm}-{j.gv}" if j.gm is not None else "") + "; jogado de novo")
            elif j.especial == "anulado":
                esp, gm, gv = "n/p", None, None
                obs.append(f"resultado anulado ({j.gm}-{j.gv}); jogado de novo")
            if j.prorrogacao and esp == "":
                obs.append("depois da prorrogação")
            if traduz(j.nota):
                obs.append(traduz(j.nota))
            if getattr(j, "divergencia", ""):
                obs.append(j.divergencia)
                DIVERGENCIAS_P2.append(f"{ano}, {j.fase.lower()}: {j.mandante} {j.gm}-{j.gv} {j.visitante} ({j.divergencia})")
            for x in [j] + getattr(j, "outras", []):
                if x.correcao:
                    rot = "acrescentado" if x is j and (x.fonte != "wikipedia" and ano < 1965 or getattr(j, "so_nesta", False))                         else "corrigido"
                    obs.append(f"{rot}: {x.correcao}")
            if gm is not None:
                n_gols += gm + gv
            gols_txt = ""
            # autor do lado que não marcou (a Wikipédia erra o lado): passa para o outro se a conta fecha lá; senão, sai
            # (revisão de 24/12/2026, NZLC-015: 1986, "goals1 = Ferris" no 0-1, o gol do Mount Maunganui pela RSSSF; 2007,
            # "Wrathall" no 0-0)
            if not esp and j.gm is not None:
                for de, para, qd, qp, lado in (("gols_m", "gols_v", j.gm, j.gv, "do mandante"), ("gols_v", "gols_m", j.gv, j.gm, "do visitante")):
                    if getattr(j, de) and qd == 0:
                        if not getattr(j, para) and qp == len(getattr(j, de)):
                            setattr(j, para, getattr(j, de))
                            obs.append(f"a Wikipédia põe o autor ({', '.join(x[0] for x in getattr(j, de))}) do lado {lado[3:]}")
                        else:
                            obs.append(f"a Wikipédia dá um autor ({', '.join(x[0] for x in getattr(j, de))}) do lado {lado[3:]}, "
                                       "que não marcou: fica fora")
                        setattr(j, de, [])
            lados = ((j.gols_m, j.mandante, j.gm), (j.gols_v, j.visitante, j.gv))
            if not esp and all(len(g) == (q or 0) for g, _, q in lados):
                for g, c, _ in lados:
                    for jog, mi, tipo in g:
                        go_l.append([pid, c, jog, "" if mi is None else mi, "", tipo, "Wikipédia"])
                n_autor += (j.gm or 0) + (j.gv or 0)
            elif not esp and (j.gols_m or j.gols_v):   # autores incompletos (há "?" na página): ficam no texto
                gols_txt = "; ".join(", ".join(x[0] for x in g) for g, _, _ in lados)
            # as quartas, as semifinais e a final são nacionais: sem o grupo, mesmo quando a RSSSF as lista por região (2002,
            # "Quarter-finals" + "Northern Region:"; revisão de 24/12/2026, NZLC-017)
            grupo = "" if j.fase in ("Quartas de final", "Semifinal", "Final") else j.grupo
            pa_l.append([pid, ano, j.fase, grupo, "", j.data or "", "", j.mandante, j.visitante, "" if gm is None else gm,
                         "" if gv is None else gv, "" if j.pen_m is None else j.pen_m, "" if j.pen_v is None else j.pen_v, esp,
                         j.estadio or "", j.cidade or "", "" if j.publico is None else j.publico, " + ".join(FONTE[f] for f in ORDEM_FONTES if f in fontes),
                         "|".join([j.ref] + [x.ref for x in getattr(j, "outras", [])]), gols_txt,
                         "; ".join(obs)])
        fases = [f for f in FASES if any(j.fase == f for j in jogos)]
        for k, f in enumerate(fases, 1):
            pares = defaultdict(int)
            for j in jogos:
                if j.fase == f:
                    pares[frozenset((j.mandante, j.visitante))] += 1
            fa_l.append([ano, k, f, "mata_mata", "", "jogo_unico", "eliminatória regional de cada federação, em jogo único"
                         if f == "Fase regional" else "jogo único; empate: prorrogação e jogo repetido (ou escanteios)"])
        cls = classificacao(ano, jogos, camp, vice)
        for r in cls:
            cl_l.append([ano, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"], "", r["situacao"],
                         "calculada (fase alcançada, pontos, saldo, gols pró)", r["obs"]])
        clubes_ed = {j.mandante for j in jogos} | {j.visitante for j in jogos}
        obs_ed = [SEM_CAMPEAO[ano]] if ano in SEM_CAMPEAO else [CO_CAMPEOES[ano][2]] if ano in CO_CAMPEOES else []
        obs_ed.append("jogos das fases regionais incompletos (só os que a Wikipédia tem)" if ano < 1965 else
                      "todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem")
        ed_l.append([ano, ano, ANO_FIM.get(ano, ano), f"Chatham Cup {ano}", len(clubes_ed), "", "mata-mata", camp or "", vice or "", CO_CAMPEOES.get(ano, ("", ""))[1],
                     "Wikipédia + Ultimate NZ Soccer + RSSSF", "; ".join(obs_ed), ""])
        ob = [f"campeão {camp or '(sem campeão)'} ({txt_camp})"]
        if difs:
            ob.append(EXPLICACOES.get(ano, "divergência sem explicação: " + " | ".join(difs)))
        co_l.append([ano, len(jogos), len(jogos), 0, len(difs), n_gols, n_autor, "; ".join(ob)])
        resumo.append({"ano": ano, "jogos": len(jogos), "gols": n_gols, "autor": n_autor, "campeao": camp, "vice": vice,
                       "difs": difs, "fases": fases})
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato",
                         "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], [])
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes_fonte):
        cidade, regiao = clubes_nzl.CLUBES.get(c) or CLUBES.get(c) or ("", "")   # clube automático: sem cidade nem região
        nf = []
        for k, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            nf.append(f"{k}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        clubes_l.append([c, regiao, cidade, "NZL", "|".join(nf)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Chatham Cup", "nome_curto": "Chatham Cup", "tipo": "copa", "nivel": None, "pais": "NZL",
            "pais_nome": "Nova Zelândia", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Chatham Cup",
            "menu_painel": "Nova Zelândia · Chatham Cup", "do_painel": "da Chatham Cup", "o_painel": "a Chatham Cup",
            "observacao": "Copa nacional da Nova Zelândia, de 1923 a 2026 (sem 1937, 1941-1944 e 2020; a de 2021 teve a final "
                          "em março de 2022). De 1923 a 1964, os jogos que a Wikipédia traz (eliminatórias regionais "
                          "incompletas; das quartas, ou das finais das ilhas, em diante quase completos); de 1965 a 2026, todas "
                          "as fases (Ultimate NZ Soccer, conferido com a RSSSF e a Wikipédia). 1952 com dois campeões (taça dividida, D-162)."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    return resumo


def relatorio(resumo: list[dict]) -> None:
    out = ["# Coleta: Chatham Cup (`nzl-copa`)", "",
           "Gerado por `python coleta/nzl-copa/importar.py`. Pacote em `data/coleta/nzl-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (1923 a 2026, sem {', '.join(str(a) for a in SEM_EDICAO)}); "
           f"{sum(r['jogos'] for r in resumo)} jogos, {sum(r['gols'] for r in resumo)} gols, "
           f"{sum(r['autor'] for r in resumo)} com autor.",
           *[f"  - parte {k} ({a}-{b}): {len(rs)} edições, {sum(r['jogos'] for r in rs)} jogos, {sum(r['gols'] for r in rs)} gols, "
             f"{sum(r['autor'] for r in rs)} com autor;" for k, a, b in ((1, 1923, 1964), (2, 1965, 1997), (3, 1998, 2026))
             for rs in [[r for r in resumo if a <= r['ano'] <= b]]],
           "- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/nzl-copa/edicoes.py`): de 1923 a 2026, todas as "
           "fases que as fontes têm, em três partes (1923-1964, 1965-1997, 1998-2026); 1952 com dois campeões (D-162); escanteios e "
           "cara ou coroa = empate com quem passou na observação; jogos repetidos separados.",
           "- Clubes: o critério da nzl-1 (troca de nome = um clube; fusão = outro); os que estão na nzl-1 com o nome de lá; "
           "o link da Wikipédia não decide (docstring de `coleta/nzl-copa/clubes_copa.py`).", "",
           "## Fontes", "",
           "- **Wikipédia em inglês** (`data/coleta/nzl-copa/wikipedia/`, `baixar_wikipedia.py`): um artigo por edição; os "
           "jogos em {{football box}} (data, estádio, cidade, autores), tirados dos jornais da época (Papers Past).",
           "- **Ultimate NZ Soccer** (`data/coleta/nzl-copa/unzs/`, `baixar_unzs.py`): todas as finais (com os autores e a "
           "província) e as finais das ilhas Norte e Sul; o campeão e o vice. Tem também todas as fases de 1965 em diante.",
           "- **RSSSF** (`data/coleta/nzl-copa/rsssf/`, `baixar_rsssf.py`): a lista de finais (2ª fonte do campeão) e a final "
           "de cada ano, com escalações, árbitro e público.", "",
           "## Correções e decisões", ""]
    for k, v in CORRIGE.items():
        out.append(f"- `{k}`: " + (f"{v[1]}." if v else "descartado."))
    for a, xs in EXTRAS.items():
        for x in xs:
            out.append(f"- {a}: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']} ({x['fase'].lower()}) acrescentado: {x['motivo']}.")
    out += ["", "## Divergências entre as fontes que ficam", "",
            "Parte 1: na final da ilha (a semifinal), quando a Wikipédia e o Ultimate NZ Soccer divergem e a RSSSF não tem o "
            "jogo, fica o da Wikipédia, que tem data e estádio e cita os jornais da época.", ""]
    for a, v in EXPLICACOES.items():
        out.append(f"- **{a}:** {v}.")
    out += ["", "Partes 2 e 3 (1965-2026): cada jogo do Ultimate NZ Soccer foi casado com o da RSSSF e o da Wikipédia (mesmo par "
            "de clubes; o placar desempata o par que se repete). Placar diferente: vale o que duas fontes dão; sem isso, a "
            "RSSSF; sem a RSSSF, a Wikipédia. Os jogos em que isso aconteceu (a observação diz o placar de cada fonte):", ""]
    out += [f"- {x}" for x in DIVERGENCIAS_P2] or ["- nenhum"]
    out += ["", f"Nomes da RSSSF e da Wikipédia que não casaram com nenhum jogo do Ultimate NZ Soccer ({len(NAO_CASARAM)}; "
            "em geral seleções provinciais e outros torneios da página, patrocinadores e abreviações): esses jogos só ficam "
            "sem a segunda fonte.", ""]
    out += ["", "## Edição a edição", "", "| Ano | Jogos | Gols | Com autor | Fases | Campeão | Vice | Conferência |",
            "|---|---|---|---|---|---|---|---|"]
    for r in resumo:
        out.append(f"| {r['ano']} | {r['jogos']} | {r['gols']} | {r['autor']} | {', '.join(r['fases'])} | "
                   f"{r['campeao'] or '(sem campeão)'} | {r['vice'] or ''} | "
                   f"{'final e semifinais iguais nas fontes' if not r['difs'] else 'divergência explicada'} |")
    out += ["", "## O que não deu para coletar", "",
            "- 1923-1964: as eliminatórias regionais quase todas (só as que a Wikipédia traz; em vários anos, nenhuma, ou só o "
            "caminho de um finalista, como em 1952).",
            "- 1965-2026: a data, o estádio e os autores só nos jogos que a Wikipédia tem (antes de 2009, quase nunca a data; "
            "de 2013 em diante, quase todos os jogos); a cidade e a região dos clubes automáticos (os que não estão na nzl-1 "
            "nem na parte 1).",
            "- Jogos sem placar na Wikipédia (\"? – ?\", adiados) ficam de fora.",
            "- Minuto dos gols (só os autores), cartões e, na maioria dos jogos antes das finais, o público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    resumo = gravar()
    relatorio(resumo)
    for r in resumo:
        print(f"{r['ano']}: {r['jogos']} jogos, {r['autor']}/{r['gols']} com autor, campeão {r['campeao']}, vice {r['vice']}"
              + (f", {len(r['difs'])} divergência(s)" if r["difs"] else ""))


if __name__ == "__main__":
    main()
