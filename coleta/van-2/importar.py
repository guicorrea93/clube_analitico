"""Liga de Port Vila (van-2), o 2º nível de Vanuatu: a 1ª divisão da liga de Port Vila (PVFA Lik - Premia Divisen; Super
League desde 2024/25), de 2009/10 a 2025/26. Grava o pacote em data/coleta/van-2/pacote/ e o relatório em
docs/coleta/van-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Vanuatu", opção A; detalhe na docstring de edicoes.py): uma edição por título da
lista da RSSSF (17); campeão o da temporada regular; o Top-4 de 2016 a 2019/20 como fase à parte, fora da tabela; as
repescagens com a 2ª divisão de Port Vila fora. Fontes: só as páginas da RSSSF já baixadas para a van-1 (data/coleta/
van-1/rsssf/: vanuatuchamp e as páginas de temporada). Clubes como na van-1 (clubes_van2.py).

Módulos: edicoes.py (edições e trechos), ler.py (leitura e conferência com as tabelas), clubes_van2.py (identidade),
explicacoes.py (correções, cada uma com o motivo).

Uso: python coleta/van-2/importar.py
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
sys.path.insert(0, str(AQUI))
import explicacoes as ex  # noqa: E402
import rsssf_oce  # noqa: E402
from clubes_van2 import CLUBES, clube  # noqa: E402
from edicoes import EDICOES, PACOTE, PASTA_RSSSF, RELATORIO, SLUG, TOP4, UNICA, Edicao  # noqa: E402
from ler import conferir  # noqa: E402

_spec = importlib.util.spec_from_file_location("autores_van1", AQUI.parent / "van-1" / "autores.py")
autores = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(autores)


def tid(t: str) -> str:
    return t.replace("/", "-")


def campeoes() -> tuple[dict[str, str], dict[str, str]]:
    """Lista da RSSSF (vanuatuchamp.html): campeões da "Port Vila Football League" (temporada -> nome da lista) e o
    vencedor do "Top-4 Competition" (temporada da lista -> vencedor)."""
    camp, top4 = {}, {}
    secao = ""
    for l in rsssf_oce.texto(PASTA_RSSSF / "vanuatuchamp.html"):
        s = l.strip()
        if s.startswith("Port Vila Football League"):
            secao = "top4" if "Top-4" in s else "liga" if s == "Port Vila Football League" else ""
            continue
        if s.startswith(("National Soccer League", "NB:")):
            secao = "" if s.startswith("National") else secao
            continue
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)(?:\s{2,}\d+-\d+\s+.*)?$", s)
        if m and secao and "not known" not in s:
            (camp if secao == "liga" else top4)[m.group(1)] = m.group(2).strip()
    return camp, top4


TOP4_LISTA = {"2016": "2015/16", "2017": "2016/17", "2017/18": "2017/18", "2018/19": "2018/19", "2019/20": "2019/20"}


def vencedor(j) -> str:
    if j.especial in rsssf_oce.COM_VENCEDOR:
        return j.mandante if j.especial[-1] == "m" else j.visitante
    gm, gv = (j.gm_of, j.gv_of) if j.gm_of is not None else (j.gm, j.gv)
    return j.mandante if (gm or 0, j.pen_m or 0) > (gv or 0, j.pen_v or 0) else j.visitante


def placar_oficial(j) -> tuple:
    obs = []
    gm, gv, esp = j.gm, j.gv, ""
    if j.especial in rsssf_oce.COM_VENCEDOR and j.sem_placar:
        venc = j.mandante if j.especial[-1] == "m" else j.visitante
        obs.append(f"vitória do {venc} sem placar conhecido (a RSSSF diz só quem venceu; a tabela conta o jogo sem os gols)")
        gm = gv = None
        esp = "vit_" + j.especial[-1]   # jogo disputado, não W.O. (revisão de 23/12, VAN2-004)
    elif j.sem_placar == "drw":
        obs.append("empate sem placar conhecido (a RSSSF diz só que foi empate)")
        gm = gv = None
        esp = "emp"
    elif j.especial == "anulado":
        obs.append(f"jogo anulado ({j.gm}-{j.gv}) e jogado de novo" if j.gm is not None else "jogo anulado e jogado de novo")
        gm = gv = None
        esp = "n/p"
    elif j.gm_of is not None:
        obs.append(f"placar em campo {j.gm}-{j.gv}" if j.gm is not None else "jogo não disputado: placar dado pela federação")
        gm, gv, esp = j.gm_of, j.gv_of, "awd"
    elif j.especial == "abd":
        obs.append(f"abandonado{f' com {j.gm}-{j.gv}' if j.gm is not None else ''}; não vale na tabela")
        gm = gv = None
        esp = "abd"
    elif j.especial == "awd":
        esp = "awd"
    return gm, gv, esp, obs


def montar(e: Edicao, camp: dict, top4: dict) -> dict:
    jogos, tabelas, usadas, difs, falta = conferir(e)
    assert not falta, f"{e.temporada}: nomes sem clube {falta}"
    d = {"e": e, "jogos": jogos, "tabelas": tabelas, "usadas": usadas, "difs": difs,
         "campeao": clube(camp[e.temporada], e.ano_inicio), "rsssf_campeao": camp[e.temporada]}
    finais = [t for t in tabelas if t.fase == UNICA]
    assert finais, e.temporada
    d["tabela"] = finais[-1]
    linhas_t = d["tabela"].linhas
    assert linhas_t[0]["clube"] == d["campeao"], (e.temporada, linhas_t[0]["clube"], d["campeao"])
    d["vice"] = linhas_t[1]["clube"]
    d["top4"] = None
    if any(f == TOP4 for _, _, _, f, _ in e.trechos):
        js = [j for j in jogos if j.fase == TOP4]
        tt = [t for t in tabelas if t.fase == TOP4]
        d["top4"] = tt[-1].linhas[0]["clube"] if tt else vencedor([j for j in js if j.etapa.endswith("final")][-1])
        lista = clube(top4[TOP4_LISTA[e.temporada]], e.ano_inicio)
        assert d["top4"] == lista, (e.temporada, d["top4"], lista)
    return d


def esperados(d: dict) -> int:
    n = 0
    for f in (UNICA, TOP4):
        js = [j for j in d["jogos"] if j.fase == f]
        tab = [t for t in d["tabelas"] if t.fase == f]
        if tab and d["jogos"] and (d["e"].incompleta or tab[-1].usada):   # pela tabela (2009/10: os que faltam)
            n += sum(r["j"] for r in tab[-1].linhas) // 2 + sum(1 for j in js if j.especial in ("anulado", "abd"))
        else:
            n += len(js)
    return n


def formato(d: dict) -> str:
    e = d["e"]
    n = len(d["tabela"].linhas)
    txt = f"pontos corridos ({e.turnos}, {n} clubes)"
    if d["top4"]:
        vaga = "no campeonato nacional" if e.temporada == "2019/20" else "na Liga dos Campeões da OFC"
        txt += f" + Top-4 (vaga {vaga}; fora da tabela, não muda o campeão)"
    txt += "; 3 pontos por vitória, 1 por empate e 0 por derrota"
    if not d["jogos"]:
        return f"só a tabela final (sem jogos): {txt}"
    return f"jogos incompletos: {txt}" if e.incompleta else txt


def situacao(r: dict, d: dict) -> tuple[str, str]:
    if r["clube"] == d["campeao"]:
        return "campeao", ""
    if r["clube"] == d["vice"]:
        return "vice", ""
    extra = ex.REBAIXADOS.get(d["e"].temporada, {})
    if r["clube"] in extra:
        return "rebaixado", extra[r["clube"]]
    if re.search(r"\bRelegated\b", r.get("obs") or ""):
        return "rebaixado", ""
    return "", ""


def _csv(arquivo: str, cab: list[str], linhas_: list[list]) -> None:
    with open(PACOTE / arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas_)


def gravar(eds: list[dict]) -> list[list]:
    PACOTE.mkdir(parents=True, exist_ok=True)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    ed_l, fa_l, pa_l, go_l, cl_l, tp_l, co_l = [], [], [], [], [], [], []
    for d in eds:
        e = d["e"]
        nomes_fonte[d["campeao"]][f"rsssf:{d['rsssf_campeao']}"].append(e.ano_inicio)
        for j in d["jogos"]:
            nomes_fonte[j.mandante][f"rsssf:{j.nome_m}"].append(e.ano_inicio)
            nomes_fonte[j.visitante][f"rsssf:{j.nome_v}"].append(e.ano_inicio)
        for t in d["tabelas"]:
            for r in t.linhas:
                nomes_fonte[r["clube"]][f"rsssf:{r['nome']}"].append(e.ano_inicio)
        n_gols = n_autor = 0
        for n, j in enumerate(d["jogos"], 1):
            pid = f"{tid(e.temporada)}-{n:04d}"
            gm, gv, esp, obs = placar_oficial(j)
            if j.etapa:
                obs.insert(0, j.etapa)
            if j.prorrogacao:
                obs.append("depois da prorrogação" + (f"; pênaltis {j.pen_m}-{j.pen_v}" if j.pen_m is not None else ""))
            elif j.pen_m is not None:
                obs.append(f"pênaltis {j.pen_m}-{j.pen_v}")
            nota = re.sub(r"^\s*(aet,?\s*)?(\d+-\d+ pen)?\s*;?\s*", "", j.nota or "").strip()
            for rx, pt in ex.TRADUZ:
                nota = re.sub(rx, pt, nota)
            if nota and j.especial in ("awd", "abd", "anulado") and esp:
                obs.append(f"RSSSF: \"{nota}\"")
            elif nota:
                obs.append(nota)
            if (j.pagina, j.linha) in ex.NOTAS:
                obs.append(ex.NOTAS[(j.pagina, j.linha)])
            if j.correcao:
                obs.append(f"corrigido: {j.correcao}")
            sep = autores.gols(j.gols_texto, j.gm, j.gv, j.pagina) if j.gols_texto and not esp else None
            if gm is not None:
                n_gols += gm + gv
            if sep:
                for lado, clube_gol in ((sep[0], j.mandante), (sep[1], j.visitante)):
                    for jog, mi, ac, tipo in lado:
                        go_l.append([pid, clube_gol, jog, mi if mi is not None else "", ac or "", tipo, "RSSSF"])
                n_autor += gm + gv
            pa_l.append([pid, e.temporada, j.fase, j.grupo, j.rodada or "", j.data or "", "", j.mandante, j.visitante,
                         "" if gm is None else gm, "" if gv is None else gv, "" if j.pen_m is None else j.pen_m,
                         "" if j.pen_v is None else j.pen_v, esp, "", "Port Vila", "", "ogol" if j.pagina == "ogol" else "RSSSF",
                         f"ogol:{j.linha}" if j.pagina == "ogol" else f"rsssf:{j.pagina}:{j.linha}",
                         j.gols_texto if j.gols_texto and not sep else "", "; ".join(obs)])
        d["n_gols"], d["n_autor"] = n_gols, n_autor
        fases = [UNICA] + ([TOP4] if d["top4"] else [])
        for k, f in enumerate(fases, 1):
            if f == UNICA:
                fa_l.append([e.temporada, k, f, "liga", "", "pontos_corridos",
                             f"todos contra todos ({e.turnos}); o 1º é o campeão"])
            elif any(t.fase == TOP4 for t in d["tabelas"]):
                fa_l.append([e.temporada, k, f, "liga", "", "pontos_corridos",
                             "os 4 primeiros da fase única, em turno único; o 1º fica com a vaga na Liga dos Campeões da OFC; "
                             "fora da tabela, não muda o campeão"])
            else:
                fa_l.append([e.temporada, k, f, "mata_mata", "", "jogo_unico",
                             "mata-mata entre os 4 primeiros da fase única (qualificatórias, semifinal e final); o vencedor fica "
                             "com a vaga na Liga dos Campeões da OFC (2019/20: no campeonato nacional); fora da tabela, não "
                             "muda o campeão"])
        cls = []
        for r in d["tabela"].linhas:
            sit, obs_s = situacao(r, d)
            aj = r["pts"] - (3 * r["v"] + r["e"])
            obs_r = [obs_s] if obs_s else []
            if aj:
                obs_r.append(f"{aj} ponto{'s' if abs(aj) > 1 else ''} de ajuste na tabela publicada")
            cls.append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"], aj or "",
                        sit, f"RSSSF ({d['tabela'].pagina}, linha {d['tabela'].linha})", "; ".join(obs_r)])
        if e.temporada in ex.REORDENA:   # a ordem pelos pontos onde a página erra a ordem (VAN2-003)
            certos, motivo = ex.REORDENA[e.temporada]
            pos = sorted(c[1] for c in cls if c[2] in certos)
            por_clube = {c[2]: c for c in cls}
            for k, nome in zip(pos, certos):
                por_clube[nome][1] = k
                por_clube[nome][13] = "; ".join(x for x in (por_clube[nome][13], motivo) if x)
            cls.sort(key=lambda c: c[1])
        assert [c[1] for c in cls] == list(range(1, len(cls) + 1)), e.temporada
        cl_l += cls
        d["n_clubes"] = len(cls)
        for t in d["tabelas"]:
            for k, r in enumerate(t.linhas, 1):
                tp_l.append([e.temporada, t.fase, t.grupo, r["pos"] or k, r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"],
                             r["gp"], r["gc"], r["pts"], f"RSSSF ({t.pagina}, linha {t.linha})"])
        obs = [x for x in (e.obs, e.incompleta) if x]
        ed_l.append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(cls), 3, "", "", formato(d), d["campeao"],
                     d["vice"], "", "RSSSF", "; ".join(obs), ""])
        ndif = len({id(t) for t, *_ in d["difs"]})
        ob = [f"campeão {d['campeao']} (lista da RSSSF: {d['rsssf_campeao']}; 1º da tabela final da página)"]
        if d["top4"]:
            ob.append(f"Top-4: {d['top4']} (igual à lista da RSSSF)")
        if ndif:
            ob.append(ex.EXPLICACOES.get(e.temporada, "divergência sem explicação"))
        if e.incompleta:
            ob.append(e.incompleta)
        co_l.append([e.temporada, len(d["jogos"]), esperados(d), len(d["usadas"]), ndif, n_gols, n_autor, "; ".join(ob)])
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes_fonte):
        cidade, provincia = CLUBES[c]
        nf = []
        for k, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            nf.append(f"{k}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        clubes_l.append([c, provincia, cidade, "VAN", "|".join(nf)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Liga de Port Vila", "nome_curto": "Vanuatuense 2ª div.", "tipo": "liga", "nivel": 2,
            "pais": "VAN", "pais_nome": "Vanuatu", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Vanuatuense 2ª divisão", "menu_painel": "Vanuatu · 2ª divisão",
            "do_painel": "da Liga de Port Vila", "o_painel": "a Liga de Port Vila",
            "observacao": "2º nível de Vanuatu, que nunca teve 2ª divisão nacional: a 1ª divisão da liga de Port Vila (PVFA "
                          "Lik - Premia Divisen; Super League desde 2024/25), que classifica para o campeonato nacional "
                          "(National Soccer League, VFF Champions League: a van-1), de 2009/10 a 2025/26, uma edição por "
                          "título da lista de campeões da RSSSF. Campeão o da temporada regular; o Top-4 de 2016 a 2019/20, "
                          "que dava a vaga na Liga dos Campeões da OFC, é uma fase à parte, fora da tabela. As outras ligas "
                          "das associações (Luganville e províncias) não têm fonte e ficam de fora; as edições de 1975 a "
                          "2009, quando a liga de Port Vila era a 1ª divisão de fato, ficam para depois."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    return clubes_l


def relatorio(eds: list[dict], clubes_l: list[list]) -> None:
    tot_j = sum(len(d["jogos"]) for d in eds)
    novos = [c[0] for c in clubes_l if c[0] not in __import__("clubes_van2").van1.CLUBES]
    out = [f"# Coleta: Liga de Port Vila (`{SLUG}`)", "",
           "Gerado por `python coleta/van-2/importar.py`. Pacote em `data/coleta/van-2/pacote/`.", "", "## Resumo", "",
           f"- {len(eds)} edições (2009/10 a 2025/26), {sum(1 for d in eds if d['jogos'])} com jogos; {tot_j} jogos, "
           f"{sum(d['n_gols'] for d in eds)} gols, {sum(d['n_autor'] for d in eds)} com autor; {len(clubes_l)} clubes "
           f"({len(novos)} novos: {', '.join(novos)}).",
           "- Escopo aprovado pelo Guilherme em 23/12/2026: a recomendação da pesquisa de 22/12 (`coleta/comum-oceania/"
           "pesquisa-fase3-2026-12-22.md`, seção \"Vanuatu\", opção A), inclusive as decisões menores (docstring de "
           "`coleta/van-2/edicoes.py`):",
           "  - Vanuatu nunca teve 2ª divisão nacional; o 2º nível é a 1ª divisão da liga de Port Vila (Premia Divisen; Super "
           "League desde 2024/25), que classifica para o campeonato nacional (`van-1`), de 2009/10 a 2025/26;",
           "  - campeão pela lista da RSSSF (temporada regular); o Top-4 de 2016 a 2019/20 como fase \"Desempate da vaga "
           "(Top-4)\", fora da tabela, sem mudar o campeão; repescagens com a 2ª divisão de Port Vila fora;",
           "  - a Super League (2024/25 em diante) é a mesma competição; Port Vila de 1975 a 2009 fica para a fase 4; a 2ª "
           "divisão de Port Vila, Luganville e as províncias ficam de fora.",
           "- Pontuação: 3 por vitória, 1 por empate.",
           "- Conferência: a soma dos jogos fecha com a tabela final publicada em todas as edições com jogos completos "
           "(e com a tabela do Top-4 de 2016).", "",
           "## Fontes", "",
           "- **RSSSF**, só as páginas já baixadas para a van-1 (`data/coleta/van-1/rsssf/`): a lista de campeões "
           "(`vanuatuchamp`, \"Port Vila Football League\" e \"Top-4 Competition\") e as páginas de temporada (`vanuatu09`, "
           "`vanuatu2011` a `vanuatu2026`; a página tem o nome do ano em que a temporada termina).",
           "- O campeão de cada edição é o 1º da tabela final da página e o da lista (os dois da RSSSF); a Wikipédia "
           "(\"Port Vila Football League\") tem a lista com títulos trocados e não foi usada.", "",
           "## Correções e decisões", ""]
    for k, (a, b, m) in ex.CONSERTA_TEXTO.items():
        out.append(f"- `{k[0]}`, linha {k[1]}: \"{a}\" -> \"{b}\": {m}.")
    for k, v in ex.CORRIGE.items():
        out.append(f"- `{k[0]}`, linha {k[1]}: " + (f"{v[1]}." if v else "descartado."))
    for t, cs in ex.REBAIXADOS.items():
        for c, m in cs.items():
            out.append(f"- {t}: {c} rebaixado: {m}.")
    out += ["- Jogos \"A bt B\" / \"A lt B\" (só o vencedor): vitória sem placar (`vit_m`/`vit_v`), com a nota; a tabela conta o jogo sem os gols "
            "(\"[*] missing goals\").",
            "- Jogo abandonado e jogado de novo: o primeiro como `abd`; jogo anulado (\"annulled\") e jogado de novo: `n/p`; os "
            "dois com o placar de campo na observação e o replay como jogo normal.",
            "- Repescagens com a 2ª divisão (\"Promotion/Relegation Playoff\", \"Challengers Battle\") fora; fica `rebaixado` quem a "
            "tabela marca \"Relegated\" e quem a nota da página dá como rebaixado (inclusive na repescagem), acima.", ""]
    out += ["## Divergências que ficam", ""]
    out += [f"- **{t}:** {v}." for t, v in ex.EXPLICACOES.items()] or ["- nenhuma"]
    out += ["", "## Edição a edição", "",
            "| Edição | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Top-4 | Observação |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for d in eds:
        e = d["e"]
        obs = [x for x in (e.obs, e.incompleta) if x]
        out.append(f"| {e.temporada} | {formato(d)} | {len(d['jogos'])} | {esperados(d)} | {d['n_gols']} | {d['n_autor']} | "
                   f"{d['campeao']} | {d['vice']} | {d['top4'] or ''} | {'; '.join(obs)} |")
    out += ["", "## O que não deu para coletar", "",
            "- 2009/10: só 27 dos 55 jogos (a RSSSF tem a 1ª rodada, 4 jogos de rodada desconhecida e as rodadas 10 a 14); "
            "2011/12: só a tabela final.",
            "- Autores dos gols (só em parte de 2009/10 e 2010/11, e na final do Top-4 de 2017/18), artilheiros, cartões, "
            "estádio e público.",
            "- Segunda fonte independente do campeão: o ogol (\"Liga Vanuatu\", 1748) não foi baixado (o escopo manda usar só a "
            "RSSSF); os escudos ficam sem a grafia do ogol.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp, top4 = campeoes()
    assert set(camp) >= {e.temporada for e in EDICOES}, sorted(set(e.temporada for e in EDICOES) - set(camp))
    eds = [montar(e, camp, top4) for e in EDICOES]
    clubes_l = gravar(eds)
    relatorio(eds, clubes_l)
    for d in eds:
        print(f"{d['e'].temporada}: {len(d['jogos'])} jogos ({esperados(d)} esperados), {d['n_autor']}/{d['n_gols']} com autor, "
              f"campeão {d['campeao']}, vice {d['vice']}, Top-4 {d['top4']}")
    print(f"total: {sum(len(d['jogos']) for d in eds)} jogos, {sum(d['n_gols'] for d in eds)} gols, {len(clubes_l)} clubes")


if __name__ == "__main__":
    main()
