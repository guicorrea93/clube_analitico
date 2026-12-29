"""2ª divisão de Tonga (tga-2): o 2º nível da TFA Major League, em Tongatapu (a federação só organiza clubes ali), nos anos
com acesso documentado e com o campeão ou com jogos. Grava o pacote em data/coleta/tga-2/pacote/ e o relatório em
docs/coleta/tga-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, escopo A, com as recomendações das decisões menores): 6 edições, uma competição só com o
nome de cada ano:
- 2009: First Division (a RSSSF tem a última rodada e os 3 primeiros; o campeão Longoteme foi ao playoff de acesso com o
  último da Premier, sem resultado);
- 2010/11: Spare-Parts Zone Major League First Division (12 clubes; a 6ª rodada, o 3º lugar e a final); o Veitongo campeão
  é o clube da vila, separado do Lotoha'apai United (como na tga-1), embora a RSSSF ache que é o "Loto Ha'apai";
- 2013/14: Division 1 em dois grupos, sem campeão (D-31), com as tabelas parciais de 26/10 e os jogos da 5ª rodada;
- 2019: Division I (tabela final só com o saldo, quartas, semifinais e final; Nukuhetulu e 'Ahau subiram);
- 2021: Division II da 2ª etapa (Stage II) da TFA Major League (grupo completo e playoff; o Nukuhetulu subiu);
- 2023: Men's Division II, só a final, pelo site da federação (Ha'amoko 4-2 Longoteme; o Ha'amoko subiu).
Ficam fora: 2015 e 2022 (sem campeão e sem jogos), 2006 (não se sabe qual divisão é a 2ª), os anos 1970-2002 (o "B Grade"
e a "Second Division" misturam segundos times e clubes; quase só o campeão), as divisões de baixo (Second Division de
2009, Division III de 2021), a 1ª etapa (Stage I) de 2021 (24 clubes de todas as divisões juntos, para separar as
divisões) e os playoffs de acesso sem resultado.

Clubes: os nomes da tga-1 (coleta/tga-1/clubes_tga.py) e da tga-copa; os segundos times à parte, com "B" (o "(2nd)" da
RSSSF em 2019; em 2010/11, os clubes cujo 1º time jogava a Premier Division na mesma temporada: Kolofo'ou, Manuka,
Longoteme e Ha'amoko); "Navutoka Punjas" = Navutoka (o nome do patrocínio); "Warlord(s)" (2013/14) = Ngele'ia (Ngele'ia
Warlords, como na tga-1); "Houmakelikao Steeler(s)" e "Houmakelikao Zion" (2019), os dois times da vila, separados entre
si e do Houmakelikao; "Hihifo Young Stars" separado do Hihifo Gents (= Fahefa).

Fontes: RSSSF (as páginas da tga-1, data/coleta/tga-1/rsssf/: tonga09, tonga2011, tonga2014, tonga2019, tonga2021),
federação (tongafootball.to, a final de 2023, lida pelo web.archive.org: data/coleta/tga-2/tfa/) e Oceania Football Center
(2019: semifinais e campeão, para conferir). Leitor comum: coleta/comum-oceania/rsssf_oce.py ("bt"/"lt"/"drw"
convertidos antes, como na tuv-1; os apóstrofos dos nomes trocados por um sinal neutro durante a leitura, porque o leitor
comum toma "Fua'amotu" e "Ahau'" por minuto).

Uso: python coleta/tga-2/importar.py
"""
from __future__ import annotations

import csv
import html
import importlib.util
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402

_spec = importlib.util.spec_from_file_location("clubes_tga", AQUI.parent / "tga-1" / "clubes_tga.py")
clubes_tga = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_tga)

SLUG = "tga-2"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = RAIZ / "data" / "coleta" / "tga-1" / "rsssf"   # as páginas já baixadas pela tga-1
TGA1 = RAIZ / "data" / "coleta" / "tga-1" / "pacote"
TFA_2023 = PASTA / "tfa" / "divisao2-final-2023.html"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

UNICA, LIGA, GRUPOS = "Fase única", "Fase regular", "Fase de grupos"
QUARTAS, SEMI, TERCEIRO, FINAL = "Quartas de final", "Semifinal", "Disputa do 3º lugar", "Final"
NIVEL = {QUARTAS: 2, SEMI: 3, TERCEIRO: 3.5, FINAL: 4}
APO = "ʼ"   # apóstrofo neutro durante a leitura (o leitor comum toma "Fua'amotu"/"Ahau'" por minuto)
P3 = (3, 1, 0)

# temporada -> dados da edição; blocos = (página, linha inicial, linha final, fase, grupo, ano das datas), linhas de
# rsssf_oce.texto (numeração a partir de 1, inclusive)
EDICOES: list[dict] = [
    {"temporada": "2009", "ini": 2009, "fim": 2009, "nome": "First Division 2009", "pontos": None, "num_clubes": None,
     "blocos": [("tonga09", 62, 67, UNICA, "", 2009)],
     "obs": "First Division, o 2º nível; a RSSSF tem só a última rodada (20/06: 2 jogos; o jogo adiado Vaolongolongo x "
            "Ha'amoko United ficou sem resultado) e os 3 primeiros, sem os números; o campeão Longoteme foi ao playoff de "
            "acesso e descenso com o último da Premier Division ('Ahau), sem resultado na RSSSF",
     "incompleta": "a RSSSF só tem parte dos jogos (2, da última rodada) e os 3 primeiros"},
    {"temporada": "2010/11", "ini": 2010, "fim": 2011, "nome": "Spare-Parts Zone Major League First Division 2010/11",
     "pontos": None, "num_clubes": 12,
     "blocos": [("tonga2011", 134, 140, LIGA, "", 2010), ("tonga2011", 144, 145, TERCEIRO, "", 2011),
                ("tonga2011", 147, 148, FINAL, "", 2011)],
     "obs": "12 clubes; fase regular e mata-mata, com a final e o 3º lugar em 09/04/2011; os times de Kolofo'ou, Manuka, "
            "Longoteme e Ha'amoko são os segundos times (os primeiros jogavam a Premier Division na mesma temporada); a RSSSF "
            "acha que o Veitongo campeão é o Lotoha'apai (\"presumably identical to Loto Ha'apai\"), mas o Lotoha'apai jogava "
            "a Premier ao mesmo tempo: fica o Veitongo, o clube da vila (decisão da tga-1)",
     "incompleta": "a RSSSF só tem parte dos jogos (a 6ª rodada, o 3º lugar e a final; faltam as semifinais)"},
    {"temporada": "2013/14", "ini": 2013, "fim": 2014, "nome": "TFA Major League Division 1 2013/14", "pontos": P3,
     "num_clubes": 15,
     "blocos": [("tonga2014", 49, 70, GRUPOS, "A", 2013), ("tonga2014", 71, 92, GRUPOS, "B", 2013)],
     "obs": "Division 1 em dois grupos (Pool A com 8 clubes, Pool B com 7); sem campeão conhecido (D-31): a RSSSF tem só a "
            "5ª rodada (26 ou 27/10/2013), um empate sem placar e as tabelas de 26/10; \"Warlord(s)\" = Ngele'ia (Ngele'ia "
            "Warlords)",
     "incompleta": "a RSSSF só tem parte dos jogos (a 5ª rodada e um empate sem placar) e as tabelas de 26/10"},
    {"temporada": "2019", "ini": 2019, "fim": 2019, "nome": "Division I 2019", "pontos": P3, "num_clubes": 10,
     "blocos": [("tonga2019", 139, 151, LIGA, "", 2019), ("tonga2019", 155, 159, QUARTAS, "", 2019),
                ("tonga2019", 161, 163, SEMI, "", 2019), ("tonga2019", 165, 166, FINAL, "", 2019)],
     "obs": "Division I (\"the second tier\", Oceania Football Center): 10 clubes, turno e returno, e playoff dos 8 "
            "primeiros; o Nukuhetulu e o 'Ahau subiram; a tabela final só com o saldo de gols, e ela não fecha (uma derrota "
            "a mais que vitórias, número ímpar de empates, saldo total -6); o playoff sem datas (as semifinais antes de "
            "23/11, pelo Oceania Football Center)",
     "incompleta": "a RSSSF só tem a tabela final da fase regular (só com o saldo) e o playoff, sem os jogos da fase regular"},
    {"temporada": "2021", "ini": 2021, "fim": 2021, "nome": "TFA Major League 2021 (Division II)", "pontos": P3,
     "num_clubes": 8,
     "blocos": [("tonga2021", 284, 345, LIGA, "", 2021), ("tonga2021", 349, 353, QUARTAS, "", 2021),
                ("tonga2021", 355, 357, SEMI, "", 2021), ("tonga2021", 362, 363, FINAL, "", 2021)],
     "obs": "a Division II da 2ª etapa (Stage II): 8 clubes (os perdedores das oitavas da 1ª etapa, com o Hihifo Young "
            "Stars no lugar do Fasi & Afi), turno único e playoff de todos; o Nukuhetulu subiu (\"[P]\" na RSSSF de 2022); "
            "fora a 1ª etapa (24 clubes de todas as divisões, que serviu para separar as divisões)",
     "incompleta": "as semifinais e a final só com o vencedor na RSSSF; a disputa do 3º lugar sem resultado (a RSSSF "
                   "escreve \"Marist - Marist\")"},
    {"temporada": "2023", "ini": 2023, "fim": 2023, "nome": "TFA Major League Men's Division II 2023", "pontos": None,
     "num_clubes": None, "blocos": [],
     "obs": "só a final, pelo site da federação (tongafootball.to, \"Rising star scores hat-trick to win Ha'amoko the Men's "
            "Division II Competition 2023\", lido pelo web.archive.org): Ha'amoko 4-2 Longoteme em 21/10/2023 no Loto-Tonga "
            "Football Centre; o Ha'amoko subiu para a Premier Division de 2024; a RSSSF não tem a 2ª divisão de 2023",
     "incompleta": ""},
]

# (página, linha) -> campos trocados depois da leitura, com o motivo
CORRIGE: dict[tuple[str, int], tuple[dict, str]] = {
    ("tonga2014", 58): ({"rodada": None}, "\"Other known result\": um resultado sem rodada nem data na RSSSF"),
}
# 2013/14: "Round 5 [Oct 26/27]", o intervalo (D-228; o texto da D-228 desde a revisão de 29/12/2026, RC5-385)
DATA_2013 = "data entre 26 e 27/10 (a página dá só o intervalo)"
# clubes que só a 2ª divisão tem (nome de exibição -> vila); os outros vêm da tga-1 e da tga-copa
NOVOS: dict[str, str] = {
    "Nukuleka": "Nukuleka", "Hakautapu": "", "Tokomololo": "", "Maamaloa Boys": "", "Matalangifualu": "", "Ahonohou": "",
    "Houmakelikao Steelers": "Houmakelikao", "Houmakelikao Zion": "Houmakelikao", "Havelu": "", "Hihifo Young Stars": "",
    "Manuka B": "", "Longoteme B": "Longoteme", "Lavengatonga B": "Lavengatonga",
}
# tga-copa; Longolongo e Fua'amotu pela tabela de participantes da RSSSF tonga2019 (revisão de 23/12/2026, TGA2-002)
DA_COPA: dict[str, str] = {"Lapaha": "", "Longolongo": "Nuku'alofa", "Halatahi": "", "Fua'amotu": "Fua'amotu", "Ha'amoko United B": ""}
NOME_CHAVE = {
    "navutoka punjas": "Navutoka", "warlord": "Ngele'ia", "warlords": "Ngele'ia",
    "houmakelikao steeler": "Houmakelikao Steelers", "houmakelikao steelers": "Houmakelikao Steelers",
    "houmakelikao zion": "Houmakelikao Zion", "nukuleka": "Nukuleka", "hakautapu": "Hakautapu", "tokomololo": "Tokomololo",
    "maamaloa boys": "Maamaloa Boys", "matalangifualu": "Matalangifualu", "ahonohou": "Ahonohou", "havelu": "Havelu",
    "hihifo young stars": "Hihifo Young Stars", "lapaha": "Lapaha", "lapaha fc": "Lapaha", "longolongo": "Longolongo",
    "halatahi": "Halatahi", "fuaamotu": "Fua'amotu", "manuka": "Manuka",
}


def _tga1_por_temporada() -> dict[str, set[str]]:
    """Clubes da tga-1 em cada temporada (jogos, classificação e tabelas): um clube com o 1º time na 1ª divisão na mesma
    temporada só pode estar na 2ª com o 2º time (vira "B")."""
    out: dict[str, set[str]] = defaultdict(set)
    for arq, cols in (("partidas.csv", ("mandante", "visitante")), ("classificacao_final.csv", ("clube",)),
                      ("tabelas_publicadas.csv", ("clube",))):
        with open(TGA1 / arq, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                out[r["temporada"]].update(r[c] for c in cols if r[c])
    return out


TGA1_TEMP = _tga1_por_temporada()
SEGUNDOS: dict[str, set[str]] = defaultdict(set)   # temporada -> clubes que viraram "B" por estarem na tga-1 (relatório)


def clube(nome: str, temporada: str, ano: int) -> str:
    n = re.sub(r"\s+", " ", nome.replace(APO, "'").replace("’", "'").replace("‘", "'")).strip(" .")
    b = bool(re.search(r"\((2nd|II)\)$", n))
    n = re.sub(r"\s*\((2nd|II)\)$", "", n)
    k = rsssf_oce.chave(n)
    base = NOME_CHAVE.get(k) or clubes_tga.clube(n, ano)
    assert base, (temporada, nome)
    if not b and base in TGA1_TEMP.get(temporada, set()):
        b = True
        SEGUNDOS[temporada].add(base)
    return f"{base} B" if b else base


def prep(l: str) -> str:
    """Linha da página pronta para o leitor comum."""
    l = l.replace("’", "'").replace("‘", "'").replace("–", "-")
    l = re.sub(r"'", APO, l)
    s = l.strip()
    # títulos do mata-mata e da rodada solta: fica só a data (a fase vem do bloco)
    if re.match(r"^(Final Round|Rescheduled Match|Third Place Match|Final|Semifinals?|Quarterfinals|Other known result|"
                r"Pool [A-Z]|Knockout Stage|Regular Stage|Playoff)\b(?!\s+(Table|Ranking))", s):
        md = re.search(r"\[[^\]]*\]", s)
        return md.group(0) if md else ""
    # "A bt B" / "A lt B" (só o vencedor) e "A drw B" (empate sem placar): o leitor comum não lê (como na tuv-1)
    l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*$", lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}", l)
    l = re.sub(r"^(\S.*?)\s+drw\s+(\S.*?)\s*$", r"\1  0-0  \2  [drw]", l)
    return l


# tabela só com o saldo de gols ("1.Houmakelikao Steeler  18  14  2  2   +83   44", "9.Ahonohou  18 3 1 14  -111  10"; 2019)
_SALDO = re.compile(r"^\s*(\d{1,2})\.\s*(\S.*?)\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+([+-])\s*(\d{1,3})\s+(\d{1,3})\s*(.*)$")
_SEM_RES = re.compile(r"^(\S.*?)\s+(-|ppd)\s+(\S.*?)\s*$")


def ler_bloco(pagina: str, ini: int, fim: int, ano: int) -> tuple[list, list, list[str]]:
    ls = rsssf_oce.texto(RSSSF / f"{pagina}.html")
    trecho = [prep(l) for l in ls[ini - 1:fim]]
    jogos, tabelas = rsssf_oce.ler(trecho, ano)
    for j in jogos:
        j.linha = ini + j.linha
    for t in tabelas:
        t.linha = ini + t.linha
    # tabela só com o saldo (2019): o leitor comum não a acha
    saldo = [(k, m) for k, l in enumerate(trecho) if (m := _SALDO.match(l))]
    if saldo:
        t = rsssf_oce.Tabela(ini + saldo[0][0], "", "")
        for _, m in saldo:
            t.linhas.append({"pos": int(m[1]), "nome": m[2].strip(), "j": int(m[3]), "v": int(m[4]), "e": int(m[5]),
                             "d": int(m[6]), "gp": None, "gc": None, "pts": int(m[9]), "saldo": f"{m[7]}{m[8]}",
                             "obs": m[10].strip()})
        tabelas.append(t)
    sem = [f"{m[1].replace(APO, chr(39)).strip()} x {m[3].replace(APO, chr(39)).strip()}"
           for l in ls[ini - 1:fim] if (m := _SEM_RES.match(l.replace("’", "'").replace("‘", "'")))
           and not rsssf_oce.linha_tabela(l) and not l.lstrip().startswith(("NB", "["))]
    return jogos, tabelas, sem


def final_2023() -> dict:
    """A final da Division II de 2023, pelo texto do site da federação (conferido aqui: placar, data e autores)."""
    t = TFA_2023.read_text(encoding="utf-8", errors="ignore")
    txt = " ".join(html.unescape(re.sub(r"<[^>]+>", "", p)) for p in re.findall(r"<p[^>]*>(.*?)</p>", t, re.S))
    txt = re.sub(r"\s+", " ", txt.replace("’", "'").replace("‘", "'").replace("\xa0", " "))
    for frase in ("beating Longoteme", "Saturday 21st October", "finishing the game 4-2", "Viliami Taula in the 12th",
                  "Nikolasi Vakatapu", "It only took Ha'amoko 3 minutes", "Toni Kendler", "in the 20th",
                  "penalty kick in the last minutes of the first half by number 11 'Atu Fili", "two more goals"):
        assert frase in txt, frase
    return {"m": "Ha'amoko FC", "v": "Longoteme", "gm": 4, "gv": 2, "data": "2023-10-21", "estadio": "Loto-Tonga Football Centre",
            "gols": [("m", "Nikolasi Vakatapu", 15, "normal"), ("m", "Toni Kendler", 20, "normal"),
                     ("m", "Toni Kendler", None, "normal"), ("m", "Toni Kendler", None, "normal"),
                     ("v", "Viliami Taula", 12, "normal"), ("v", "'Atu Fili", None, "penalti")],
            "gols_texto": "Nikolasi Vakatapu 15, Toni Kendler 20, Toni Kendler, Toni Kendler; Viliami Taula 12, 'Atu Fili pen",
            "obs": "pelo site da federação (tongafootball.to); 2-2 no intervalo; o gol do Vakatapu \"3 minutos\" depois do 1º "
                   "do Longoteme (12'); o pênalti do Fili no fim do 1º tempo e os dois gols do Kendler no 2º tempo, sem o minuto"}


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def vencedor(j: dict) -> str | None:
    if j["venc"]:
        return j["venc"]
    if j["gm"] is not None and j["gm"] != j["gv"]:
        return j["m"] if j["gm"] > j["gv"] else j["v"]
    return None


def montar(e: dict) -> dict:
    temp = e["temporada"]
    jogos, tabelas, sem = [], [], []
    for pagina, ini, fim, fase, grupo, ano in e["blocos"]:
        js, ts, sm = ler_bloco(pagina, ini, fim, ano)
        sem += [f"{temp}: {x} ({fase.lower()})" for x in sm]
        for t in ts:
            tabelas.append({"pagina": pagina, "linha": t.linha, "fase": fase, "grupo": grupo,
                            "linhas": [dict(r, nome=r["nome"].replace(APO, "'"),
                                            clube=clube(r["nome"], temp, e["ini"])) for r in t.linhas]})
        for j in js:
            nm, nv = j.mandante.replace(APO, "'"), j.visitante.replace(APO, "'")
            d = {"pagina": pagina, "linha": j.linha, "fase": fase, "grupo": grupo, "rodada": j.rodada if fase in (LIGA, GRUPOS, UNICA) else None,
                 "data": j.data, "nome_m": nm, "nome_v": nv, "m": clube(nm, temp, e["ini"]), "v": clube(nv, temp, e["ini"]),
                 "gm": j.gm, "gv": j.gv, "pm": j.pen_m, "pv": j.pen_v, "esp": "", "venc": None, "obs": [], "gols": [],
                 "gols_texto": j.gols_texto.replace(APO, "'"), "estadio": "", "fonte": "RSSSF", "fonte_id": f"rsssf:{pagina}:{j.linha}"}
            nota = j.nota.replace(APO, "'")
            if j.especial in rsssf_oce.COM_VENCEDOR:
                d["venc"] = d["m"] if j.especial[-1] == "m" else d["v"]
                d["esp"] = j.especial if j.especial in rsssf_oce.VITORIA else "wo"
                d["obs"].append(f"vitória do {d['venc']} sem placar conhecido (a RSSSF diz só quem venceu)" if d["esp"] != "wo"
                                else f"W.O. a favor do {d['venc']}")
            if (ma := re.search(r"awarded (\d)-(\d)", nota)):
                d["gm"], d["gv"], d["esp"] = int(ma[1]), int(ma[2]), "awd"
                d["obs"] = [o for o in d["obs"] if not o.startswith("W.O. a favor")]   # "w/o ... [awarded 3-0]": vale o placar dado
                quem = re.search(r"([A-Z][^,\]]*?) forfeited", nota)
                d["obs"].append(f"W.O.: o {clube(quem[1], temp, e['ini']) if quem else '?'} não compareceu; placar dado "
                                f"{ma[1]}-{ma[2]}")
            if "drw" in nota:
                d["gm"] = d["gv"] = None
                d["esp"] = "emp"
                d["obs"].append("empate sem placar conhecido (a RSSSF diz só que foi empate)")
            if j.prorrogacao:
                d["obs"].append("na prorrogação")
            if (c := CORRIGE.get((pagina, j.linha))):
                for k, v in c[0].items():
                    d[k] = v
            if temp == "2013/14":
                d["data"] = None
                d["obs"].append(DATA_2013 if d["rodada"] else "sem rodada nem data na RSSSF (\"Other known result\")")
            if j.gm is None and not j.especial and "drw" not in nota:
                continue
            jogos.append(d)
    if temp == "2023":
        f = final_2023()
        m, v = clube(f["m"], temp, e["ini"]), clube(f["v"], temp, e["ini"])
        jogos.append({"pagina": "tfa", "linha": 0, "fase": FINAL, "grupo": "", "rodada": None, "data": f["data"], "nome_m": f["m"],
                      "nome_v": f["v"], "m": m, "v": v, "gm": f["gm"], "gv": f["gv"], "pm": None, "pv": None, "esp": "", "venc": None,
                      "obs": [f["obs"]], "gols": [(m if lado == "m" else v, jog, mi, tipo) for lado, jog, mi, tipo in f["gols"]],
                      "gols_texto": f["gols_texto"], "estadio": f["estadio"], "fonte": "federação (tongafootball.to)",
                      "fonte_id": "tongafootball.to:rising-star-scores-hat-trick-to-win-haamoko-the-mens-division-ii-competition-2023"})
    ordem = [f for f in (UNICA, LIGA, GRUPOS, QUARTAS, SEMI, TERCEIRO, FINAL)
             if any(j["fase"] == f for j in jogos) or any(t["fase"] == f for t in tabelas)]
    d = {"e": e, "jogos": jogos, "tabelas": tabelas, "sem": sem, "fases": ordem, "campeao": None, "vice": None, "cls": []}
    fin = [j for j in jogos if j["fase"] == FINAL]
    if temp == "2009":   # os 3 primeiros da "Top Final Ranking" (sem os números)
        d["campeao"], d["vice"] = clube("Longoteme FC", temp, 2009), clube("Ha'amoko United", temp, 2009)
        for k, c in enumerate([d["campeao"], d["vice"], clube("Vaolongolongo", temp, 2009)], 1):
            d["cls"].append([k, c, None, "RSSSF (tonga09, linha 69: \"Top Final Ranking\", sem os números)", ""])
    elif fin:
        d["campeao"] = vencedor(fin[-1])
        d["vice"] = fin[-1]["v"] if d["campeao"] == fin[-1]["m"] else fin[-1]["m"]
        d["cls"] = classificacao(d)
    return d


def classificacao(d: dict) -> list[list]:
    """Campeão e vice (final); depois os eliminados de cada fase do mata-mata, da mais alta para a mais baixa (entre eles,
    o melhor da fase regular); depois o resto da tabela da fase regular. Os números são os da tabela da fase regular."""
    tab = [t for t in d["tabelas"] if t["fase"] == LIGA]
    linha_de = {r["clube"]: (r, f"RSSSF ({tab[-1]['pagina']}, linha {tab[-1]['linha']})") for r in tab[-1]["linhas"]} if tab else {}
    out, vistos = [], set()

    def add(c, obs):
        if c in vistos:
            return
        vistos.add(c)
        r, fonte = linha_de.get(c, (None, "RSSSF (mata-mata)" if d["e"]["temporada"] != "2023" else "federação (final)"))
        ob = [x for x in ("campanha na fase regular" if r else "", f"saldo {r['saldo']} na página" if r and r.get("saldo") else "",
                          obs) if x]
        out.append([len(out) + 1, c, r, fonte, "; ".join(ob)])

    add(d["campeao"], "")
    add(d["vice"], "")
    for f in sorted({j["fase"] for j in d["jogos"] if j["fase"] in NIVEL}, key=lambda f: -NIVEL[f]):
        js = [j for j in d["jogos"] if j["fase"] == f]
        if f == TERCEIRO:
            for j in js:
                w = vencedor(j)
                add(w, "venceu a disputa do 3º lugar")
                add(j["v"] if w == j["m"] else j["m"], "perdeu a disputa do 3º lugar")
            continue
        perdedores = [j["v"] if vencedor(j) == j["m"] else j["m"] for j in js]
        for c in sorted(perdedores, key=lambda c: linha_de[c][0]["pos"] if c in linha_de else 99):
            add(c, f"eliminado: {f.lower()}")
    for r in (tab[-1]["linhas"] if tab else []):
        add(r["clube"], "")
    return out


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    eds = [montar(e) for e in EDICOES]
    ed_l, fa_l, pa_l, go_l, cl_l, tp_l, co_l, resumo, sem_todos, conf_txt = [], [], [], [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e = d["e"]
        temp, tid = e["temporada"], e["temporada"].replace("/", "-")
        sem_todos += d["sem"]
        n_gols = n_autor = 0
        for n, j in enumerate(d["jogos"], 1):
            pid = f"{tid}-{n:04d}"
            pre = "tfa" if j["pagina"] == "tfa" else "rsssf"
            nomes[j["m"]][f"{pre}:{j['nome_m']}"].append(e["ini"])
            nomes[j["v"]][f"{pre}:{j['nome_v']}"].append(e["ini"])
            n_gols += (j["gm"] or 0) + (j["gv"] or 0)
            for c, jog, mi, tipo in j["gols"]:
                go_l.append([pid, c, jog, "" if mi is None else mi, "", tipo, "federação (tongafootball.to)"])
                n_autor += 1
            pa_l.append([pid, temp, j["fase"], j["grupo"], j["rodada"] or "", j["data"] or "", "", j["m"], j["v"],
                         "" if j["gm"] is None else j["gm"], "" if j["gv"] is None else j["gv"], "" if j["pm"] is None else j["pm"],
                         "" if j["pv"] is None else j["pv"], j["esp"], j["estadio"], "", "", j["fonte"], j["fonte_id"],
                         j["gols_texto"], "; ".join(j["obs"])])
        d["n_gols"], d["n_autor"] = n_gols, n_autor
        for k, f in enumerate(d["fases"], 1):
            if f == GRUPOS:
                fa_l.append([temp, k, f, "grupos", len({t["grupo"] for t in d["tabelas"] if t["fase"] == f}), "pontos_corridos",
                             "dois grupos, todos contra todos"])
            elif f in (UNICA, LIGA):
                fa_l.append([temp, k, f, "liga", "", "pontos_corridos",
                             "todos contra todos; o 1º é o campeão" if f == UNICA else "todos contra todos; os primeiros vão ao playoff"])
            else:
                fa_l.append([temp, k, f, "mata_mata", "", "jogo_unico", "jogo único"])
        for t in d["tabelas"]:
            for r in t["linhas"]:
                nomes[r["clube"]][f"rsssf:{r['nome']}"].append(e["ini"])
                tp_l.append([temp, t["fase"], t["grupo"], r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"],
                             "" if r["gp"] is None else r["gp"], "" if r["gc"] is None else r["gc"], r["pts"],
                             f"RSSSF ({t['pagina']}, linha {t['linha']})"])
        pts = e["pontos"]
        for pos, c, r, fonte, obs in d["cls"]:
            aj = ""
            if r and pts:
                aj = (r["pts"] - (pts[0] * r["v"] + pts[1] * r["e"] + pts[2] * r["d"])) or ""
            sit = "campeao" if c == d["campeao"] else "vice" if c == d["vice"] else ""
            cl_l.append([temp, pos, c, *(["" if r[k] is None else r[k] for k in ("j", "v", "e", "d", "gp", "gc", "pts")] if r else [""] * 7),
                         aj, sit, fonte, obs])
        if temp == "2009":
            nomes[clube("Vaolongolongo", temp, 2009)]["rsssf:Vaolongolongo"].append(2009)
            nomes[d["campeao"]]["rsssf:Longoteme FC"].append(2009)
        # conferência: soma dos jogos x tabela (só onde a fase tem todos os jogos)
        conferidas = divergentes = 0
        for t in d["tabelas"]:
            js = [j for j in d["jogos"] if j["fase"] == t["fase"] and j["grupo"] == t["grupo"]]
            soma: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
            for j in js:
                for c, a, b in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
                    x = soma[c]
                    x[0] += 1
                    if j["esp"] == "emp" or (a is not None and a == b):
                        x[2] += 1
                    elif (a is not None and a > b) or (a is None and j["venc"] == c):
                        x[1] += 1
                    else:
                        x[3] += 1
                    x[4] += a or 0
                    x[5] += b or 0
            completa = all(soma[r["clube"]][0] == r["j"] for r in t["linhas"])
            if not completa:
                conf_txt.append(f"{temp} {t['fase']}{' ' + t['grupo'] if t['grupo'] else ''}: tabela parcial ou sem os jogos "
                                f"({len(js)} jogos para {sum(r['j'] for r in t['linhas']) // 2} da tabela): sem conferência")
                continue
            conferidas += 1
            difs = [f"{r['clube']} tabela {r['j']}-{r['v']}-{r['e']}-{r['d']} {r['gp']}-{r['gc']}, jogos "
                    f"{'-'.join(map(str, soma[r['clube']][:4]))} {soma[r['clube']][4]}-{soma[r['clube']][5]}"
                    for r in t["linhas"] if [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"]] != soma[r["clube"]]]
            if difs:
                divergentes += 1
            conf_txt.append(f"{temp} {t['fase']}: {len(js)} jogos x tabela de {len(t['linhas'])} clubes: "
                            + ("fecha" if not difs else "diverge: " + "; ".join(difs)))
        camp, vice = d["campeao"] or "", d["vice"] or ""
        partes = []
        nomes_f = {UNICA: "pontos corridos", LIGA: "fase regular", GRUPOS: "fase de grupos (2 grupos)", QUARTAS: "quartas de final",
                   SEMI: "semifinais", TERCEIRO: "3º lugar", FINAL: "final"}
        for f in d["fases"]:
            partes.append(nomes_f[f])
        formato = " + ".join(partes) if d["fases"] else "só o campeão"
        if pts:
            formato += f"; {pts[0]} pontos por vitória, {pts[1]} por empate e {pts[2]} por derrota"
        if temp == "2023":
            formato = "jogos incompletos: só a final"
        elif e["incompleta"]:
            formato = f"jogos incompletos: {formato}"
        n_cl = e["num_clubes"] or ""
        ed_l.append([temp, e["ini"], e["fim"], e["nome"], n_cl, pts[0] if pts else "", pts[1] if pts else "", pts[2] if pts else "",
                     formato, camp, vice, "", "federação (tongafootball.to)" if temp == "2023" else "RSSSF",
                     "; ".join(x for x in (e["obs"], e["incompleta"]) if x), ""])
        esperados = {"2019": 97, "2021": 36}.get(temp, "")
        co_l.append([temp, len(d["jogos"]), esperados, conferidas, divergentes, n_gols, n_autor,
                     "; ".join(x for x in ((f"campeão {camp}" if camp else "sem campeão (D-31)"), e["incompleta"],
                                           f"sem resultado: {len(d['sem'])}" if d["sem"] else "") if x)])
        resumo.append((temp, e["nome"], len(d["jogos"]), n_gols, camp or "(sem campeão)", vice or "-", formato))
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
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l, novos = [], []
    cidades = {**{c: v for c, (v, _) in clubes_tga.CLUBES.items()}, **DA_COPA, **NOVOS}
    for c in sorted(nomes):
        if c not in cidades:
            cidades[c] = cidades.get(c[:-2], "") if c.endswith(" B") else ""
        if c not in clubes_tga.CLUBES and c not in DA_COPA:
            novos.append(c)
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, "Tongatapu", cidades[c], "TGA", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Segunda Divisão Tonganesa", "nome_curto": "Tonganês 2ª div.", "tipo": "liga", "nivel": 2,
            "pais": "TGA", "pais_nome": "Tonga", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Tonganês 2ª divisão",
            "menu_painel": "Tonga · 2ª divisão", "do_painel": "da Segunda Divisão Tonganesa", "o_painel": "a Segunda Divisão Tonganesa",
            "observacao": "2º nível da TFA Major League (clubes de Tongatapu), com o nome de cada ano: First Division (2009, "
                          "2010/11), Division 1 (2013/14), Division I (2019) e Division II (2021, 2023). Só os anos com acesso "
                          "documentado e com o campeão ou com jogos: 6 edições, quase todas com parte dos jogos (2013/14 sem "
                          "campeão). Os segundos times dos clubes da 1ª divisão são clubes à parte (\"Longoteme B\")."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: Segunda Divisão Tonganesa (`tga-2`)", "",
           "Gerado por `python coleta/tga-2/importar.py`. Pacote em `data/coleta/tga-2/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições, {sum(r[2] for r in resumo)} jogos, {sum(r[3] for r in resumo)} gols "
           f"({len(go_l)} com autor), {len(clubes_l)} clubes ({len(novos)} só da 2ª divisão: {', '.join(novos)}).",
           "- Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, escopo A; docstring de "
           "`coleta/tga-2/importar.py`): 2009, 2010/11, 2013/14 (sem campeão, D-31), 2019, 2021 e 2023, uma competição só com "
           "o nome de cada ano; fora 2015 e 2022 (sem campeão e sem jogos), 2006 (não se sabe qual é a 2ª divisão) e os anos "
           "1970-2002 (segundos times misturados com clubes, quase só o campeão).",
           "- Pontuação: 3 por vitória, 1 por empate (2013/14, 2019 e 2021, pela conta das tabelas).", "",
           "## Fontes", "",
           "- **RSSSF** (as páginas da tga-1, `data/coleta/tga-1/rsssf/`): tonga09, tonga2011, tonga2014, tonga2019 e tonga2021.",
           "- **Federação** (tongafootball.to, lido pelo web.archive.org; cópia em `data/coleta/tga-2/tfa/`): a final de 2023.",
           "- **Oceania Football Center** (04/12/2019 e 23/11/2019): o campeão e as semifinais de 2019, iguais aos da RSSSF.", "",
           "## Edição a edição", "", "| Temporada | Torneio | Jogos | Gols | Campeão | Vice | Formato |",
           "|---|---|---|---|---|---|---|"]
    out += [f"| {t} | {nm} | {n} | {g} | {c} | {v} | {fm} |" for t, nm, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "", *[f"- {e['temporada']}: {e['obs']}." for e in EDICOES],
            "- Segundos times: " + "; ".join(f"{t}: {', '.join(sorted(c))} (o 1º time jogava a tga-1 na mesma temporada)"
                                            for t, c in SEGUNDOS.items()) + "; 2019: o \"(2nd)\" da RSSSF (Longoteme B, "
            "Lavengatonga B).",
            "- \"Houmakelikao Steeler\" (RSSSF; \"Steelers\" no Oceania Football Center) e \"Houmakelikao Zion\" (2019): dois "
            "clubes novos, separados entre si e do Houmakelikao da tga-1 e da 2010/11.",
            "- \"Navutoka Punjas\" (2010/11) = Navutoka; \"Warlord\"/\"Warlords\" (2013/14) = Ngele'ia; \"Ahau'\" (2019) = 'Ahau; "
            "\"Hihifo Young Stars\" (2021) separado do Hihifo Gents (= Fahefa).",
            "- Classificação: campeão e vice pela final; os eliminados de cada fase do mata-mata, da mais alta para a mais "
            "baixa (entre eles, o melhor da fase regular); depois o resto da tabela; os números são os da tabela da fase "
            "regular. 2009: os 3 primeiros, sem os números; 2010/11: os 4 do mata-mata conhecido; 2013/14: sem classificação "
            "(D-31); 2023: campeão e vice.", "",
            "## Conferência das tabelas", "", *[f"- {x}" for x in conf_txt], "",
            "## Jogos sem resultado na RSSSF (ficam de fora)", "", *([f"- {x}" for x in sem_todos] or ["- nenhum"]),
            "- 2021: a disputa do 3º lugar (\"Marist - Marist\" na RSSSF).", "",
            "## O que não deu para coletar", "",
            "- 2009: os jogos antes da última rodada e o playoff de acesso com o 'Ahau; 2010/11: as rodadas 1 a 5 e 7 em diante, "
            "e as semifinais; 2013/14: as rodadas 1 a 4 e o resto da temporada (o campeão); 2019: os 90 jogos da fase regular e "
            "as datas do playoff; 2021: os placares das semifinais e da final e o 3º lugar; 2023: o resto da temporada.",
            "- Cartões, público e quase todos os autores dos gols (só os da final de 2023).", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r)
    print("gols com autor:", len(go_l), "| clubes:", len(clubes_l), "| só da 2ª:", novos)
    print("segundos times pela tga-1:", dict(SEGUNDOS))
    for x in conf_txt:
        print("conferência:", x)
    print("sem resultado:", sem_todos)


if __name__ == "__main__":
    main()
