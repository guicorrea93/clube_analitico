"""Campeonato Tuvaluano (tuv-1): a 1ª divisão de Tuvalu (o torneio de liga de 1980 a 1990 e a A-Division desde 2001, hoje
"TNPF League Division A"), jogada em Funafuti por clubes que representam as ilhas. Grava o pacote em
data/coleta/tuv-1/pacote/ e o relatório em docs/coleta/tuv-1.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: uma edição por título da lista de campeões da
RSSSF (tablest/tuvaluchamp.html): 1980-1990 e 2001-2023 e 2026 (35 edições); fora 1991-1997 (não houve: obra no aeroporto),
1998-2000 e 2024-2025 (campeão desconhecido; a "liga" de 2024 que a Wikipédia conta foi jogada na Nova Zelândia pela
comunidade tuvaluana); 2017 e 2018 pela RSSSF (Manu Laeva e a seleção de Tuvalu; a Wikipédia põe o Manu Laeva em 2018 e o
título de 2017 pode ser dos Tuvalu Games), com a dúvida na observação. Todas as tabelas e jogos das páginas de temporada;
Wikipédia para conferir o campeão. Clubes: o de cada ilha; os segundos times da 1ª divisão (Nauti A2, Tofaga A2, Lakena
United A2) são clubes à parte, e o "A1" é o próprio clube; "Destroyer" (2026) = Niutao; "Nui" = Vaoloa; em 2005 e 2006 a
RSSSF escreve o atol ("Funafuti" = Nauti, "Nanumea" = Lakena United, "Vaitupu" = Tofaga, "Nukufetau" = Tamanuku,
"Nanumaga" = Ha'apai United, "Nui" = Vaoloa). Fora: as divisões B e C, as copas (Independence, NBT, Christmas, Knock-Out),
os Tuvalu Games e os torneios na Nova Zelândia.

Uso: python coleta/tuv-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402

SLUG = "tuv-1"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
FASE = "Fase única"
# ano -> (página, linha inicial, linha final) do trecho da 1ª divisão
TRECHOS = {2005: ("tuvalu05", 13, 42), 2006: ("tuvalu06", 21, 24), 2011: ("tuvalu2011", 14, 79),
           2012: ("tuvalu2012", 40, 118), 2013: ("tuvalu2013", 24, 72), 2014: ("tuvalu2014", 18, 91),
           2019: ("tuvalu2019", 30, 75), 2020: ("tuvalu2020", 14, 95), 2021: ("tuvalu2021", 14, 70),
           2022: ("tuvalu2022", 14, 21), 2023: ("tuvalu2023", 14, 58), 2026: ("tuvalu2026", 14, 50)}   # linhas de rsssf_oce.texto
TABELA_2026 = [("Nauti", 6, 6, 0, 0, 18, "+36"), ("Lakena United", 6, 4, 0, 2, 12, "+5"), ("Tamanuku", 6, 3, 1, 2, 10, "-4"),
               ("Tofaga", 6, 2, 1, 3, 7, "0"), ("Manu Laeva", 6, 2, 1, 3, 7, "-5"), ("Ha'apai United", 6, 1, 2, 3, 5, "-4"),
               ("Niutao", 6, 0, 1, 5, 1, "-28")]   # a RSSSF só dá o saldo
NOMES_EDICAO = {**{a: f"League Tournament {a}" for a in range(1980, 1991)}, **{a: f"A-Division {a}" for a in range(2001, 2027)},
                2007: "TNPF Soccer League 2007", 2008: "Premier League 2008", 2010: "Funafuti League 2010",
                2026: "TNPF League Division A 2026"}
SELECAO = "Tuvalu (seleção)"
CLUBES = {"Nauti": "Funafuti", "Nauti A2": "Funafuti", "Tofaga": "Vaitupu", "Tofaga A2": "Vaitupu",
          "Lakena United": "Nanumea", "Lakena United A2": "Nanumea", "Tamanuku": "Nukufetau", "Manu Laeva": "Nukulaelae",
          "Niutao": "Niutao", "Ha'apai United": "Nanumaga", "Vaoloa": "Nui", "Amatuku": "Funafuti", SELECAO: "Funafuti"}
OBS = {
    1980: "o primeiro torneio de liga (RSSSF)",
    2005: "a RSSSF dá os times pelo atol (\"Funafuti A\" = Nauti) e só as rodadas 5 e 7",
    2006: "dois grupos (\"Poolo\") e final; a RSSSF tem só a final (Lakena United bt Nukufetau A, isto é, o Tamanuku)",
    2017: "a RSSSF dá o Manu Laeva, mas a página de 2017 só tem os Tuvalu Games (que o Manu Laeva ganhou): o título pode ser "
          "dos Jogos",
    2018: "a RSSSF dá a seleção de Tuvalu (\"Tuvalu National Football Team\") como campeã; a Wikipédia dá o Manu Laeva, que "
          "ganhou a Independence Cup de 2018 (a página da RSSSF só tem essa copa)",
    2019: "a tabela é a da 8ª rodada: a 9ª não tem resultados",
    2021: "a tabela é a de 11/04 (depois da 6ª rodada); da 7ª rodada só se conhece Tofaga 6-0 Vaoloa; muitos jogos sem placar",
    2022: "a RSSSF tem só 3 resultados",
    2026: "a tabela final só com o saldo de gols; das rodadas 5 a 7 só se sabe quem venceu",
}


def clube(nome: str, ano: int) -> str:
    n = re.sub(r"\s+", " ", nome.replace("\x92", "'")).strip()
    n = re.sub(r"\s*\[[^\]]*\]", "", n)
    k = rsssf_oce.chave(n)
    if ano <= 2006:   # 2005-2006: os times pelo atol
        atol = {"funafuti a": "Nauti", "funafuti": "Nauti", "nanumea a": "Lakena United", "nanumea": "Lakena United",
                "vaitupu a": "Tofaga", "vaitupu": "Tofaga", "nukufetau a": "Tamanuku", "nukufetau": "Tamanuku",
                "nanumaga a": "Ha'apai United", "nanumaga": "Ha'apai United", "nui a": "Vaoloa", "nui": "Vaoloa",
                "niutao a": "Niutao", "niutao": "Niutao", "amatuku": "Amatuku", "lakena united a": "Lakena United"}
        if k in atol:
            return atol[k]
    regras = [(r"^nauti( a1| fc)?$", "Nauti"), (r"^nauti a2$", "Nauti A2"), (r"^tofaga( a1| fc)?$", "Tofaga"),
              (r"^tofaga a2$", "Tofaga A2"), (r"^lakena( united)?( a1)?$", "Lakena United"), (r"^lakena united a2$", "Lakena United A2"),
              (r"^tamanuku$", "Tamanuku"), (r"^manu laeva$", "Manu Laeva"), (r"^(niutao|destroyer)$", "Niutao"),
              (r"^(ha apai|haapai)( united)?$|^nanumaga$", "Ha'apai United"), (r"^(vaoloa|nui)( fc)?$", "Vaoloa")]
    for rx, ex in regras:
        if re.match(rx, k):
            return ex
    raise AssertionError((ano, nome))


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    lista = {}
    for l in rsssf_oce.texto(RSSSF / "tuvaluchamp.html"):
        if l.strip().startswith("Number of Titles"):
            break
        if (m := re.match(r"^(\d{4})\s+(\S.*?)\s*$", l)) and "not" not in m[2]:
            lista[int(m[1])] = m[2]
    ed_l, fa_l, pa_l, cl_l, tp_l, co_l, resumo, sem = [], [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano in sorted(lista):
        camp = SELECAO if lista[ano].startswith("Tuvalu National") else clube(lista[ano], ano)
        nomes[camp][f"rsssf:{lista[ano]}"].append(ano)
        jogos, tabelas = [], []
        if ano in TRECHOS:
            pag, ini, fim = TRECHOS[ano]
            ls = rsssf_oce.texto(RSSSF / f"{pag}.html")
            # "A bt B" / "A lt B" (só o vencedor) e "A drw B" (empate sem placar): o leitor comum não lê; como na ang-1
            trecho = [re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*$", lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}",
                             l) for l in ls[ini - 1:fim]]
            trecho = [re.sub(r"^(\S.*?)\s+drw\s+(\S.*?)\s*$", r"\1  0-0  \2  [drw]", l) for l in trecho]
            # 2026: "[before Apr 22]" não é data; "Rounds 5-7" (rodadas juntas) fica sem rodada
            trecho = [re.sub(r"\s*\[before [^\]]*\]", "", l) for l in trecho]
            trecho = ["Round 99" if l.strip().startswith("Rounds 5-7") else l for l in trecho]
            jogos, tabelas = rsssf_oce.ler(trecho, ano)
            for j in jogos:
                j.mandante_ex, j.visitante_ex = clube(j.mandante, ano), clube(j.visitante, ano)
        gols = 0
        n = 0
        for j in jogos:
            if j.gm is None and not j.especial:
                if re.search(r"\b(bt|lt|drw)\b", j.texto):
                    pass
                else:
                    sem.append(f"{ano}: {j.mandante} x {j.visitante}")
                    continue
            n += 1
            nomes[j.mandante_ex][f"rsssf:{j.mandante}"].append(ano)
            nomes[j.visitante_ex][f"rsssf:{j.visitante}"].append(ano)
            esp = {"wo_m": "wo", "wo_v": "wo", "vit_m": "vit_m", "vit_v": "vit_v", "awd": "awd", "abd": "abd", "n/p": "n/p"}.get(j.especial, "")
            obs = []
            if j.especial in rsssf_oce.COM_VENCEDOR:
                venc = j.mandante_ex if j.especial[-1] == "m" else j.visitante_ex
                obs.append(f"vitória do {venc} sem placar conhecido (a RSSSF diz só quem venceu)" if esp != "wo" else f"W.O. a favor do {venc}")
            if (ma := re.search(r"awarded (\d)-(\d)", j.nota)):
                j.gm, j.gv = int(ma[1]), int(ma[2])
                esp = "awd"
                obs = [o for o in obs if not o.startswith("W.O. a favor")]
                quem = re.search(r"([A-Z][^,]*?) (?:forfeited|defaulted)", j.nota)   # 2012: "Nui defaulted" (TUV1-004)
                obs.append(f"W.O.: o {clube(quem[1], ano) if quem else '?'} não compareceu; placar dado {ma[1]}-{ma[2]}")
            if "drw" in j.nota:
                j.gm = j.gv = None
                esp = "emp"
                obs.append("empate sem placar conhecido (a RSSSF diz só que foi empate)")
            if j.especial == "n/p":
                obs.append("não jogado (\"cancelled due to irrelevance\")" if "irrelevance" in j.nota else "não jogado")
            gols += (j.gm or 0) + (j.gv or 0)
            if j.rodada == 99:
                j.rodada = None
                obs.append("das rodadas 5 a 7 (a RSSSF junta as três)")
            pa_l.append([f"{ano}-{n:04d}", ano, "Final" if ano == 2006 else FASE, "", j.rodada or "", j.data or "", "", j.mandante_ex, j.visitante_ex,
                         "" if j.gm is None else j.gm, "" if j.gv is None else j.gv, "", "", esp,
                         "Funafuti Sports Ground" if ano >= 2011 else "", "Funafuti", "", "RSSSF", f"rsssf:{pag}:{ini + j.linha}",
                         j.gols_texto, "; ".join(obs)])
        tab = tabelas[-1].linhas if tabelas else []
        linhas_cl = []
        if ano == 2026:
            for k, (c, jj, v, e, d, p, sal) in enumerate(TABELA_2026, 1):
                linhas_cl.append([ano, k, c, jj, v, e, d, "", "", p, "", "campeao" if k == 1 else "",
                                  "tabela da RSSSF (só o saldo de gols)", f"saldo {sal}"])
                tp_l.append([ano, FASE, "", k, c, c, jj, v, e, d, "", "", p, "RSSSF (tuvalu2026)"])
        elif tab and len(tab) > 1:
            for r in tab:
                c = clube(r["nome"], ano)
                nomes[c][f"rsssf:{r['nome']}"].append(ano)
                linhas_cl.append([ano, r["pos"], c, r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"], "",
                                  "campeao" if c == camp else "", "tabela da RSSSF", ""])
                tp_l.append([ano, FASE, "", r["pos"], r["nome"], c, r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"],
                             f"RSSSF ({TRECHOS[ano][0]})"])
        else:
            linhas_cl.append([ano, 1, camp, "", "", "", "", "", "", "", "", "campeao", "lista de campeões da RSSSF", ""])
        cl_l += linhas_cl
        if linhas_cl[0][2] != camp:
            print("AVISO: 1º da tabela", linhas_cl[0][2], "x campeão", camp, ano)
        vice = linhas_cl[1][2] if len(linhas_cl) > 1 else ""
        n_cl = len(linhas_cl) if len(linhas_cl) > 1 else ""
        if n:
            fa_l.append([ano, 1, FASE, "liga", "", "pontos_corridos", "todos contra todos (turno único); o 1º é o campeão"])
        formato = "só o campeão (sem jogos nem tabela)" if not n and len(linhas_cl) == 1 else \
            ("pontos corridos (turno único); 3 pontos por vitória" + ("" if ano in (2011, 2012, 2013, 2014, 2020, 2023) else
                                                                      " (jogos incompletos)"))
        if ano == 2006:
            formato = "dois grupos e final (jogos incompletos: só a final)"
            if n:
                fa_l[-1] = [ano, 1, "Final", "mata_mata", "", "jogo_unico", "a final entre os vencedores dos dois grupos"]
        ed_l.append([ano, ano, ano, NOMES_EDICAO.get(ano, f"A-Division {ano}"), n_cl, 3 if n_cl else "", "", "", rsssf_oce.formato_incompleto(formato),
                     camp, vice, "", "RSSSF", OBS.get(ano, ""), ""])
        co_l.append([ano, n, "", 1 if tab else 0, 0, gols, 0, f"campeão {camp} (RSSSF: {lista[ano]})"])
        resumo.append((ano, n, gols, camp, vice or "-", formato))
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], [])
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    # artilheiro só com duas fontes que se conferem (D-75): 2019, James Lepaio (Tofaga A1), 15 gols, na RSSSF (tuvalu2019,
    # "Topscorers") e na Wikipédia en ("Top goalscorers by season"); o "2020 Hosea Sente 8" da Wikipédia é o da NBT Cup
    # (revisão de 23/12/2026, TUV1-002)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"],
         [[2019, "James Lepaio", clube("Tofaga A1", 2019), 15, "RSSSF (tuvalu2019) + Wikipédia"]])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes):
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, CLUBES.get(c, ""), "Funafuti", "TUV", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Campeonato Tuvaluano", "nome_curto": "Tuvaluano", "tipo": "liga", "nivel": 1, "pais": "TUV",
            "pais_nome": "Tuvalu", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Tuvaluano",
            "menu_painel": "Tuvalu · 1ª divisão", "do_painel": "do Campeonato Tuvaluano", "o_painel": "o Campeonato Tuvaluano",
            "observacao": "1ª divisão de Tuvalu (não filiado à OFC nem à FIFA): o torneio de liga de 1980 a 1990 e a A-Division "
                          "desde 2001, jogada em Funafuti por clubes que representam as ilhas (Nauti = Funafuti, Tofaga = "
                          "Vaitupu...). Uma edição por título da lista da RSSSF; jogos completos em 2011-2014, 2020 e 2023."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: Campeonato Tuvaluano (`tuv-1`)", "",
           "Gerado por `python coleta/tuv-1/importar.py`. Pacote em `data/coleta/tuv-1/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições, {sum(r[1] for r in resumo)} jogos, {sum(r[2] for r in resumo)} gols, {len(clubes_l)} clubes.",
           "- Escopo aprovado pelo Guilherme em 22/12/2026 (docstring de `coleta/tuv-1/importar.py`).", "",
           "## Fontes", "", "- **RSSSF** (`data/coleta/tuv-1/rsssf/`): tuvaluchamp e as páginas de temporada (tuvalu05 a "
           "tuvalu2026).", "- **Wikipédia** (\"Tuvalu A-Division\"): os campeões batem com a RSSSF, salvo 2018 (Manu Laeva) e 2024 "
           "(Tofaga, a liga da Nova Zelândia).", "",
           "## Edição a edição", "", "| Ano | Jogos | Gols | Campeão | Vice | Formato |", "|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {g} | {c} | {v} | {fm} |" for a, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()], "",
            "## Jogos sem resultado na RSSSF (ficam de fora)", "", *([f"- {x}" for x in sem] or ["- nenhum"]), "",
            "## O que não deu para coletar", "", "- Tabelas e jogos de 1980-1990, 2001-2004, 2007-2010 e 2015-2018 (só o "
            "campeão); parte dos jogos de 2005, 2019, 2021, 2022 e 2026; cartões e público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r)
    print("sem resultado:", len(sem))


if __name__ == "__main__":
    main()
