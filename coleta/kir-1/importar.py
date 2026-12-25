"""Campeonato Kiribatiano (kir-1): o Te Runga, campeonato nacional de Kiribati (desde 1984), torneio entre as seleções das
ilhas e dos conselhos de Tarawa (Betio Town Council, Tarawa/Teinainano Urban Council, North Tarawa/Eutan Tarawa Council),
com grupos e mata-mata, parte dos Jogos Nacionais. Grava o pacote em data/coleta/kir-1/pacote/ e o relatório em
docs/coleta/kir-1.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: uma edição por título da lista de campeões da
RSSSF (tablesk/kirichamp.html): 17 edições, de 1984 a 2025; fora 2014 (campeão desconhecido na RSSSF; a Wikipédia dá o
Christmas, sem fonte) e os anos sem torneio; 2025 com os clubes como a página escreve (campeão DJ Joren Trading; a RSSSF o
conta como TUC); os vices e placares da Wikipédia de 1987 a 2009 (sem fonte) só na observação; todas as tabelas e jogos das
páginas de temporada. Times pelo nome da ilha ou do conselho (as siglas BTC, TUC e ETC por extenso; "Christmas" =
Kiritimati); os segundos times ("Tarawa Urban Council 2", "Arorae 2") à parte. Fora: a KIFF Pro League (2026, sem campeão
ainda), as copas de clubes de Tarawa (Tarawa Cup, BKL Cup, Tarawa Champions League) e os torneios de empresas.

Uso: python coleta/kir-1/importar.py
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

SLUG = "kir-1"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
GR, R16, QF, SF, T3, FI = "Fase de grupos", "Oitavas de final", "Quartas de final", "Semifinal", "Disputa do 3º lugar", "Final"
DES = "Desempate (jogo repetido)"   # 2006: os "Rematches", fora da tabela do grupo (revisão de 23/12, KIR1-003)
ORDEM = [GR, DES, R16, QF, SF, T3, FI]
# "^(Grand )?Final" só no título da fase: "Final Table:" é a tabela do grupo (revisão de 23/12, KIR1-010)
FASES = [(r"^(1/8 Final|Qualifying Knock-Outs)", R16), (r"^Quarterfinals", QF), (r"^Semifinals", SF),
         (r"^Third Place", T3), (r"^(Grand )?Final\s*(\[|$)", FI), (r'^"Rematches"', DES)]
# data que a página não dá: o título da fase sem data herda a do bloco de cima (KIR1-008): (ano, fase) -> observação
SEM_DATA = {(2013, T3): "data desconhecida (entre 03 e 05/10/2013: depois das semifinais e até a final)"}
# notas da RSSSF que viram observação (KIR1-010)
NOTA_PT = [(r"^(\S.*?) on pen$", r"o \1 passou nos pênaltis"), (r"^by default$", "decidido por W.O. (\"by default\")"),
           (r"^result inferred from footage\b.*$", "placar tirado do vídeo do jogo (\"result inferred from footage\")"),
           (r"^as reported on match sheet; included as (\d+-\d+) in reported standings$",
            r"placar da súmula; a tabela publicada conta \1")]
# ano -> (página, linha inicial, linha final), linhas de rsssf_oce.texto
TRECHOS = {1984: ("kiri84", 13, 20), 2004: ("kiri04", 21, 176), 2006: ("kiri06", 308, 470), 2010: ("kiri2010", 13, 88),
           2013: ("kiri2013", 13, 190), 2017: ("kiri2017", 13, 195), 2019: ("kiri2019", 13, 161), 2023: ("kiri2023", 13, 190),
           2025: ("kiri2025", 13, 226)}
OBS_WIKI = {1987: "Abemama 1-0", 1995: "Marakei 2-1", 1996: "Banaba 5-1", 1997: "Christmas 4-3", 1999: "Kuria 3-0",
            2000: "North Tarawa 1-0", 2002: "Nikunau 3-2", 2009: "\"Temana Team\" 2-1"}
OBS = {
    1984: "o primeiro torneio nacional (\"Inter-Island Tournament\"); a RSSSF tem só a final",
    2004: "o primeiro desde 2002; 4 grupos, oitavas, quartas, semifinais, 3º lugar e final",
    2006: "22 conselhos das ilhas; o Tarawa Urban Council mandou dois times (1 = Toyota, 2 = Flying Tigers)",
    2025: "jogado por clubes com nome de patrocinador; a RSSSF conta o DJ Joren Trading como Tarawa Urban Council (TUC) e o SB "
          "Rainbow como Betio Town Council (BTC), mas no mesmo torneio há um \"Teinainano Urban Council FC\" à parte: aqui "
          "ficam os clubes como a página escreve",
}


def time(nome: str, ano: int) -> str:
    n = re.sub(r"\s+", " ", nome.replace("\x92", "'")).strip(" *")
    n = re.sub(r"\s*\[[^\]]*\]|\s*\(!\)", "", n).strip()
    n = re.sub(r"\s*\((\d)\)$", r" \1", n)   # "Arorae (2)" da tabela = "Arorae 2" dos jogos
    k = rsssf_oce.chave(n)
    tab = [(r"^(btc|betio( town council)?)$", "Betio Town Council"), (r"^tarawa urban counc$", "Tarawa Urban Council"),
           (r"^(tuc|tarawa urb(an)?\.? council|tarawa urb c|teinainano urban council)( 1)?$", "Tarawa Urban Council"),
           (r"^(tuc 2|tarawa urb(an)?\.? (council|c) 2)$", "Tarawa Urban Council 2"),
           (r"^(etc|eutan tarawa( council)?|north tarawa)$", "North Tarawa"),
           (r"^(christmas|kiritimati)( island)?$", "Kiritimati"), (r"^buratitari$", "Butaritari"),
           (r"^tab(iteuea)? (south|s)$", "Tabiteuea South"), (r"^tab(iteuea)? (north|n)$", "Tabiteuea North"),
           (r"^(arorae)( 1)?$", "Arorae"), (r"^nikinau$", "Nikunau")]
    if ano >= 2025:   # 2025: clubes; a tabela dá o nome longo, os jogos o curto
        n = re.sub(r"\s*\(.*$", "", n).strip()
        n = re.sub(r"\s+FC(?= |$)", "", n).strip()
        # D-175 (23/12/2026, pela recomendação): os times de clubes de 2025 ficam à parte das seleções das ilhas e dos
        # conselhos: "Teinainano Urban Council FC" (o "TUC" dos jogos, patrocinado pela Goodlife II), "Marakei FC" e
        # "Nonouti FC" (antes juntados ao Tarawa Urban Council, ao Marakei e ao Nonouti das outras edições)
        return {"Ierutarem T.": "Ierutarem Teaoraereke", "Ierutarem T": "Ierutarem Teaoraereke", "DBK": "Development of Kiribati",
                "DJ Joren": "DJ Joren Trading", "TUC": "Teinainano Urban Council FC",
                "Teinainano Urban Council": "Teinainano Urban Council FC", "Tarawa Urban Counc": "Teinainano Urban Council FC",
                "Tarawa Urban Council": "Teinainano Urban Council FC", "Marakei": "Marakei FC", "Nonouti": "Nonouti FC",
                "Tarawa Ieta": "Tarawaitea"}.get(n, n)
    for rx, ex in tab:
        if re.match(rx, k):
            return ex
    return n


def grupos_lista(ano: int) -> list[dict]:
    """Os times dos grupos que a página dá sem os jogos (revisão de 23/12, KIR1-004): 2010, a tabela final de cada "Pool" (V, E,
    D e pontos; os gols só em algumas linhas); 2019, só a lista dos times de cada "Pool"."""
    pag, ini, fim = TRECHOS[ano]
    ls = rsssf_oce.texto(RSSSF / f"{pag}.html")[ini - 1:fim]
    out, grupo = [], ""
    for l in ls:
        if (m := re.match(r"^\s*Pool ([A-E])\b", l)):
            grupo = m[1]
            continue
        if re.match(r"^\s*(Knockout|1/8|Quarter)", l):
            break
        if ano == 2010 and (m := re.match(r"^\s*(\d+)\.(\S.*?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(?:(\d+)-\s*(\d+)\s+|-?\d*\s+)?(\d+)\b", l)):
            out.append({"grupo": grupo, "pos": int(m[1]), "nome": m[2].strip(), "j": int(m[3]), "v": int(m[4]), "e": int(m[5]),
                        "d": int(m[6]), "gp": int(m[7]) if m[7] else "", "gc": int(m[8]) if m[8] else "", "pts": int(m[9])})
        elif ano == 2019 and grupo and (m := re.match(r"^\s{3}(\S.*?)\s*(\[qualified\])?\s*$", l)) and " - " not in l:
            out.append({"grupo": grupo, "pos": None, "nome": re.sub(r"\s*\(.*\)$", "", m[1]).strip()})
    return out


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    lista = {}
    for l in rsssf_oce.texto(RSSSF / "kirichamp.html"):
        if l.strip().startswith("NB: the 1984"):
            break
        m = re.match(r"^(\d{4})\s+(\S.*?)\s*$", l)
        if m and not re.search(r"\bnot (known|held)\b", m[2]):
            mf = re.match(r"^(.*?\S)\s+(\d+-\d+)\s+(\S.*?)(?:\s+\[.*\])?$", m[2])
            lista[int(m[1])] = (mf[1], mf[3]) if mf else (m[2], "")
    ed_l, fa_l, pa_l, cl_l, tp_l, co_l, resumo, sem = [], [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano in sorted(lista):
        camp_l, vice_l = lista[ano]
        jogos, tabelas = [], []
        if ano in TRECHOS:
            pag, ini, fim = TRECHOS[ano]
            ls = rsssf_oce.texto(RSSSF / f"{pag}.html")
            trecho = [re.sub(r"^(\s*)Pool ([A-E])\b.*$", r"\1Group \2", l) for l in ls[ini - 1:fim]]
            trecho = [re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*$", lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}",
                             l) for l in trecho]
            trecho = [re.sub(r"^(\S.*?)\s+drw\s+(\S.*?)\s*$", r"\1  0-0  \2  [drw]", l) for l in trecho]
            # "19-2 (!)": o leitor comum perdia o jogo (revisão de 23/12, KIR1-002)
            trecho = [re.sub(r"(\d+-\d+)\s*\(!\)", r"\1", l) for l in trecho]
            # tabela: "1.Tarawa Urban Council 1  5 5 0 0 42- 5 15" -> "Tarawa Urban Council (1)" (o número do time não é coluna)
            trecho = [re.sub(r"^(\s*\d+\.\S(?:[^ ]| (?=\S))*?) ([12])(?=\s{2,}\d)", r"\1 (\2)", l) for l in trecho]
            jogos, tabelas = rsssf_oce.ler(trecho, ano, fases=FASES)
        n = 0
        gols = 0
        lista_jogos = []
        for j in jogos:
            fase = j.fase or GR
            if j.gm is None and not j.especial:
                sem.append(f"{ano}: {j.mandante} x {j.visitante}")
                continue
            m, v = time(j.mandante, ano), time(j.visitante, ano)
            esp = {"wo_m": "wo", "wo_v": "wo", "vit_m": "vit_m", "vit_v": "vit_v", "awd": "awd", "abd": "abd", "n/p": "n/p",
                   "anulado": "n/p"}.get(j.especial, "")
            obs = []
            venc = None
            if j.especial in rsssf_oce.COM_VENCEDOR:
                venc = m if j.especial[-1] == "m" else v
                obs.append(f"vitória do {venc} sem placar conhecido (a RSSSF diz só quem venceu)" if j.especial in rsssf_oce.VITORIA
                           else f"W.O. a favor do {venc}" + (f" (RSSSF: \"{j.nota}\")" if j.nota else ""))
            elif j.especial == "awd" and j.gm is None and j.gm_of is not None:
                # "Maiana awd Kiritimati [awarded 3-0, Kiritimati forfeited]": o placar dado (revisão de 23/12, KIR1-001)
                j.gm, j.gv = j.gm_of, j.gv_of
                venc = m if j.gm > j.gv else v if j.gv > j.gm else None
                obs.append(f"decidido fora de campo: placar dado {j.gm}-{j.gv} (RSSSF: \"{j.nota}\")")
            if "drw" in j.nota:
                j.gm = j.gv = None
                esp = "emp"
                obs.append("empate sem placar conhecido (a RSSSF diz só que foi empate)")
            if re.search(r"declared void|void", j.nota, re.I):
                esp, j.gm, j.gv, j.pen_m, j.pen_v = "n/p", None, None, None, None
                obs.append("resultado anulado depois de protesto; jogado de novo")
            if j.prorrogacao:
                obs.insert(0, "depois da prorrogação")
            for rx, pt in NOTA_PT:
                if re.match(rx, j.nota.strip(), re.I):
                    obs.append(re.sub(rx, pt, j.nota.strip(), flags=re.I))
            if fase == DES:
                obs.append("jogo repetido depois do W.O. de 31/08 (\"Rematches\" na RSSSF): fica fora da tabela do grupo")
            if (ano, fase) in SEM_DATA:
                j.data = None
                obs.append(SEM_DATA[(ano, fase)])
            if (mp := re.match(r"^(\S.*?) on pen$", j.nota.strip(), re.I)) and j.gm is not None and j.gm == j.gv:
                venc = time(mp[1], ano)
            if venc is None and j.gm is not None and esp != "n/p":
                venc = m if j.gm > j.gv else v if j.gv > j.gm else (m if (j.pen_m or 0) > (j.pen_v or 0) else v if j.pen_m is not None else None)
            gols += (j.gm or 0) + (j.gv or 0)
            lista_jogos.append((fase, j, m, v, esp, venc, obs))
        lista_jogos.sort(key=lambda x: (ORDEM.index(x[0]), x[1].linha))
        for k, (fase, j, m, v, esp, venc, obs) in enumerate(lista_jogos, 1):
            n += 1
            nomes[m][f"rsssf:{j.mandante}"].append(ano)
            nomes[v][f"rsssf:{j.visitante}"].append(ano)
            pa_l.append([f"{ano}-{k:04d}", ano, fase, j.grupo if fase == GR else "", j.rodada or "", j.data or "", "", m, v,
                         "" if j.gm is None else j.gm, "" if j.gv is None else j.gv, "" if j.pen_m is None else j.pen_m,
                         "" if j.pen_v is None else j.pen_v, esp, "", "Tarawa" if ano >= 2004 else "", "", "RSSSF",
                         f"rsssf:{TRECHOS[ano][0]}:{TRECHOS[ano][1] + j.linha}", j.gols_texto, "; ".join(obs)])
        camp = time(camp_l, ano) if ano < 2025 else "DJ Joren Trading"
        nomes[camp][f"rsssf:{camp_l}"].append(ano)
        fin = [x for x in lista_jogos if x[0] == FI]
        vice = time(vice_l, ano) if vice_l and ano < 2025 else ""
        if fin:
            f0 = fin[-1]
            if f0[5] != camp and ano < 2025:
                print("AVISO", ano, "vencedor da final", f0[5], "campeão", camp)
            vice = f0[3] if f0[2] == f0[5] else f0[2]
        fases = list(dict.fromkeys(x[0] for x in lista_jogos))
        for k, fz in enumerate(fases, 1):
            ng = len({x[1].grupo for x in lista_jogos if x[0] == GR})
            fa_l.append([ano, k, fz, "grupos" if fz == GR else "mata_mata", ng if fz == GR else "",
                         "pontos_corridos" if fz == GR else "jogo_unico",
                         "turno único; 3 pontos por vitória" if fz == GR else "jogo único; empate: prorrogação e pênaltis"])
        for tb in tabelas:
            for r in tb.linhas:
                c = time(r["nome"], ano)
                tp_l.append([ano, GR, tb.grupo, r["pos"], r["nome"], c, r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"],
                             f"RSSSF ({TRECHOS[ano][0]})"])
                nomes[c][f"rsssf:{r['nome']}"].append(ano)
        # classificação: fase alcançada, pontos, saldo, gols pró
        s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": 0})
        for fase, j, m, v, esp, venc, obs in lista_jogos:
            if esp in ("n/p", "abd") or fase == DES:
                continue
            for c, a, b in ((m, j.gm, j.gv), (v, j.gv, j.gm)):
                x = s[c]
                x["fase"] = max(x["fase"], ORDEM.index(fase) if fase != T3 else ORDEM.index(SF))
                x["j"] += 1
                if esp == "emp" or (a is not None and a == b):
                    x["e"] += 1
                elif c == venc:
                    x["v"] += 1
                else:
                    x["d"] += 1
                x["gp"] += a or 0
                x["gc"] += b or 0
        # o vencedor da disputa do 3º (também por W.O.) fica em 3º, antes dos pontos (D-02; revisão de 24/12/2026, KIR1-001)
        t3 = [x[5] for x in lista_jogos if x[0] == T3 and x[5] and x[4] not in ("n/p", "abd")]
        if len(fases) > 1:
            ordem = sorted(s, key=lambda c: (c != camp, c != vice, -s[c]["fase"], c not in t3, -(3 * s[c]["v"] + s[c]["e"]),
                                             -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c))
            for k, c in enumerate(ordem, 1):
                x = s[c]
                cl_l.append([ano, k, c, x["j"], x["v"], x["e"], x["d"], x["gp"], x["gc"], 3 * x["v"] + x["e"], "",
                             "campeao" if c == camp else "vice" if c == vice else "",
                             "calculada (fase alcançada, pontos, saldo, gols pró)", f"alcançou: {ORDEM[x['fase']].lower()}"])
            if ano in (2010, 2019):
                lst = grupos_lista(ano)
                fora = [g for g in lst if time(g["nome"], ano) not in s]
                fora.sort(key=lambda g: (-g.get("pts", 0), g["pos"] or 0, g["grupo"]) if ano == 2010 else (g["grupo"],))
                for k, g in enumerate(fora, len(ordem) + 1):
                    c = time(g["nome"], ano)
                    nomes[c][f"rsssf:{g['nome']}"].append(ano)
                    campanha = (f"; {g['pos']}º do grupo: {g['j']} jogos, {g['v']} V, {g['e']} E, {g['d']} D, {g['pts']} pontos"
                                if ano == 2010 else "; a RSSSF só lista os times do grupo, sem os placares")
                    cl_l.append([ano, k, c, "", "", "", "", "", "", "", "", "", f"RSSSF ({TRECHOS[ano][0]})",
                                 f"alcançou: fase de grupos (Pool {g['grupo']}){campanha}"])
                if ano == 2010:   # a tabela publicada: as 22 linhas (o leitor comum não lê as linhas sem os gols)
                    tp_l[:] = [r for r in tp_l if r[0] != 2010]
                    for g in lst:
                        tp_l.append([ano, GR, g["grupo"], g["pos"], g["nome"], time(g["nome"], ano), g["j"], g["v"], g["e"], g["d"],
                                     g["gp"], g["gc"], g["pts"], f"RSSSF ({TRECHOS[ano][0]})"])
        else:
            cl_l.append([ano, 1, camp, "", "", "", "", "", "", "", "", "campeao", "lista de campeões da RSSSF", ""])
            if vice:
                cl_l.append([ano, 2, vice, "", "", "", "", "", "", "", "", "vice", "lista de campeões da RSSSF", ""])
        if not lista_jogos:
            formato = "só o campeão (sem jogos nem tabela)"
        elif fases == [FI]:
            formato = "só a final"
        else:
            formato = "grupos e mata-mata" + (" (jogos incompletos)" if sem and sem[-1].startswith(str(ano)) or ano in (2010, 2019) else "")
        obs_ed = [o for o in (OBS.get(ano),) if o]
        if ano in OBS_WIKI:
            obs_ed.append(f"a Wikipédia dá a final contra {OBS_WIKI[ano]} (sem fonte)")
        ed_l.append([ano, ano, ano, f"Te Runga {ano}" if ano != 1984 else "Inter-Island Tournament 1984",
                     max(len(s), len({r[2] for r in cl_l if r[0] == ano and r[12] != "lista de campeões da RSSSF"})) or "",
                     3 if GR in fases or tabelas or ano in (2010, 2019) else "", "", "", rsssf_oce.formato_incompleto(formato), camp, vice, "", "RSSSF", "; ".join(obs_ed), ""])
        co_l.append([ano, n, "", len(tabelas), 0, gols, 0, f"campeão {camp} (RSSSF: {camp_l})"])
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
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes):
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, "Tarawa" if re.search(r"Tarawa|Betio|DJ Joren|SB |FC$", c) else "", "", "KIR", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Campeonato Kiribatiano", "nome_curto": "Kiribatiano", "tipo": "liga", "nivel": 1, "pais": "KIR",
            "pais_nome": "Kiribati", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Kiribatiano (Te Runga)",
            "menu_painel": "Kiribati · Te Runga", "do_painel": "do Te Runga", "o_painel": "o Te Runga",
            "observacao": "O campeonato nacional de Kiribati (Te Runga, desde 1984): torneio entre as seleções das ilhas e dos "
                          "conselhos de Tarawa, com grupos e mata-mata, parte dos Jogos Nacionais. Uma edição por título da "
                          "lista da RSSSF (17). Em 2025 jogado por clubes."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: Campeonato Kiribatiano, o Te Runga (`kir-1`)", "",
           "Gerado por `python coleta/kir-1/importar.py`. Pacote em `data/coleta/kir-1/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições, {sum(r[1] for r in resumo)} jogos, {sum(r[2] for r in resumo)} gols, {len(clubes_l)} times.",
           "- Escopo aprovado pelo Guilherme em 22/12/2026 (docstring de `coleta/kir-1/importar.py`).", "",
           "## Fontes", "", "- **RSSSF** (`data/coleta/kir-1/rsssf/`): kirichamp e as páginas de temporada (kiri84 a kiri2025).",
           "- **Wikipédia** (\"Kiribati National Championship\"): copia a RSSSF e acrescenta vices sem fonte (1987-2009), o "
           "Christmas em 2014 e o TUC como vice de 2023 (a RSSSF dá o Nonouti).", "",
           "## Edição a edição", "", "| Ano | Jogos | Gols | Campeão | Vice | Formato |", "|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {g} | {c} | {v} | {fm} |" for a, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()],
            *[f"- {a}: a Wikipédia dá a final contra {t} (sem fonte; não entra)." for a, t in OBS_WIKI.items()], "",
            "## Jogos sem resultado na RSSSF (ficam de fora)", "", f"- {len(sem)} jogos (quase todos dos grupos de 2019).", "",
            "## O que não deu para coletar", "", "- 1987-2002 e 2009 só o campeão; 2014 (campeão desconhecido) fora; os grupos de "
            "2019 sem placar; parte dos gols de 2010; cartões, estádio e público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r)


if __name__ == "__main__":
    main()
