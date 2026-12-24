"""Segunda Divisão Samoana (sam-2): o 2º nível de Upolu, a ilha da capital, logo abaixo da liga nacional (sam-1), com acesso
e rebaixamento ("Division Two" em 1984; "Division One"/"First Division" de 2001 a 2013; "Upolu First Division" de 2014/15 a
2023). Grava o pacote em data/coleta/sam-2/pacote/ e o relatório em docs/coleta/sam-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Ilhas Cook e Samoa", inclusive as decisões menores):
- uma edição por temporada com campeão ou tabela: 1984, 2001, 2004, 2010/11, 2012/13, 2014/15, 2016, 2017, 2018, 2020,
  2021, 2022 e 2023 (13 edições); jogos completos só em 2004, 2010/11 e 2018 (os decididos na mesa como W.O. ou "awd");
- 1984, 2001 e 2012/13 só com o campeão; 2017 (os 3 primeiros) e 2020 (os 4 primeiros, pelo Samoa Observer de 11/12/2020)
  só com a ordem do topo;
- campeão pelo 1º da tabela onde não houve final: 2014/15 Vaiusu; 2016 Togafuafua (pelo saldo, empatado em pontos com o
  Lepea); 2022 Moata'a;
- 2021 pela tabela revisada (depois de anulados os resultados do USP B, do Alamagoto e do Sogi B: Lepea 1º); a original
  (Moaula 1º) na observação;
- 2023 (1ª e 2ª divisões fundidas num 2º nível só, Pool A e Pool B, sem final): sem campeão, sem vice e sem classificação
  (D-31), com as tabelas dos dois grupos;
- 2020: campeão o "Lupe o le Soaga" do Samoa Observer, que é o time B (o principal ganhou a Premier no mesmo ano);
- times B e C dos clubes da Premier são clubes à parte ("Kiwi B", "Lupe ole Soaga B"); os outros com o nome da sam-1
  (coleta/sam-1/clubes_sam.py);
- fora: o 3º nível (Division Three de 1984; Second Division de 2004, 2021 e 2022), a liga de Savai'i, os anos só com
  fragmentos (2000, 2002, 2003, 2005, 2007, 2008) e os playoffs de acesso e rebaixamento com a Premier (só na observação);
- pontuação 3-1-0 (1984 só com o campeão: sem pontuação).

Fontes: RSSSF (as páginas de temporada da sam-1, copiadas para data/coleta/sam-2/rsssf/) e o Samoa Observer (premiações de
2020, sport/75329, e de 2018, sport/16667, em data/coleta/sam-2/samoaobserver/).

Uso: python coleta/sam-2/importar.py
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402

_spec = importlib.util.spec_from_file_location("clubes_sam", AQUI.parent / "sam-1" / "clubes_sam.py")
clubes_sam = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_sam)

SLUG = "sam-2"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
LIGA = RAIZ / "data" / "coleta" / "sam-1" / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
FASE, GRUPOS = "Fase única", "Fase de grupos"
OBSERVER_2020 = "Samoa Observer, 11/12/2020 (samoaobserver.ws/category/sport/75329)"


# temporada -> dados da edição; linhas de rsssf_oce.texto (numeradas a partir de 1)
#   campeao_linha: (página, linha) do campeão só por nome; jogos: (página, ini, fim); tabela: [(página, ini, fim, grupo)];
#   topo: [nomes] na ordem (sem números)
EDICOES: dict[str, dict] = {
    "1984": {"anos": (1984, 1984), "nome": "Division Two 1984", "campeao": "Togafuafua", "fonte_campeao": ("samoa84", 30),
             "obs": "só o campeão da Division Two (\"Division Two Champions: Togafuafua\"); o Togafuafua subiu com o Marist pelo "
                    "playoff de acesso e rebaixamento com o FOPA e o YFC, os dois últimos da 1ª divisão (tabela sem gols: "
                    "Marist 6 pontos, Togafuafua 4, FOPA 2, YFC 0); a Division Three (3º nível, do Instant Printing) fica de fora"},
    "2001": {"anos": (2001, 2001), "nome": "Division One 2001", "campeao": "Togafuafua", "fonte_campeao": ("samoa01", 73),
             "obs": "só o campeão; os 4 primeiros (Togafuafua, Adidas, Sinamoga e Hosanna, sem a ordem dos outros três) foram ao "
                    "playoff de acesso com os 4 últimos da Premier League"},
    "2004": {"anos": (2004, 2004), "nome": "First Division 2004", "jogos": ("samoa04", 497, 559),
             "tabela": [("samoa04", 484, 493, "")], "turno": "turno único",
             "obs": "turno único de 10 clubes (9 rodadas); os W.O. não dão gols (\"no goals are awarded for forfeited matches\"); "
                    "os 4 primeiros foram ao playoff de acesso e rebaixamento com os 4 últimos da 1ª divisão, e só o Faatoia "
                    "subiu (o Maagao, o Apia Youth e o Vaipuna ficaram)"},
    "2010/11": {"anos": (2010, 2011), "nome": "First Division 2010/11", "jogos": ("samoa2011", 269, 535),
                "tabela": [("samoa2011", 254, 265, "")], "turno": "turno e returno",
                "obs": "turno e returno de 12 clubes; 9 jogos não foram disputados (\"remaining matches probably never played "
                       "due to irrelevance\"); o Lupe ole Soaga é o time principal (não estava na 1ª divisão de 2010/11)"},
    "2012/13": {"anos": (2012, 2013), "nome": "First Division 2012/13", "campeao": "Vaitele Uta", "fonte_campeao": ("samoa2013", 61),
                "obs": "só o campeão (\"Champions: Vaitele Uta Sports Club\"); subiram o Vaitele-Uta e o Vaipuna"},
    "2014/15": {"anos": (2014, 2015), "nome": "Upolu First Division 2014/15", "tabela": [("samoa2015", 189, 201, "")],
                "obs": "só a tabela divulgada (\"Reported Table\", 12 clubes com 10 jogos cada: não fecha um turno); campeão o 1º "
                       "(Vaiusu), que subiu pelo torneio de acesso com o Vaipuna, 11º da Premier (o Faatoia United, 2º, ficou); "
                       "o \"YVAM\" da página é o YWAM"},
    "2016": {"anos": (2016, 2016), "nome": "Upolu First Division 2016", "tabela": [("samoa2016", 241, 254, "")],
             "obs": "só a tabela divulgada (\"Reported Final Table\", 13 clubes); campeão o Togafuafua pelo saldo (empatado com o "
                    "Lepea em 30 pontos); a RSSSF diz que o saldo do Vaitele-Uta B (17-5) é absurdo e que falta uma derrota "
                    "dos dois lados (provável W.O. duplo); o Togafuafua e o Lepea subiram pelo playoff com o One Way Wind e o "
                    "Central United, os dois últimos da Premier"},
    "2017": {"anos": (2017, 2017), "nome": "Upolu First Division 2017",
             "topo": [("Lupe ole Soaga B (Magiagi)", "campeao"), ("Sogi SC", "vice"), ("Moata'a FC", "acesso")],
             "fonte_topo": ("samoa2017", 175),
             "obs": "só os 3 primeiros (\"Top Final Table\", sem números): o time B do Lupe ole Soaga em 1º; o Sogi e o Moata'a "
                    "foram ao playoff de acesso com o Adidas e o Vaitoloa, e o Moata'a (refundado em 2017) subiu"},
    "2018": {"anos": (2018, 2018), "nome": "Upolu First Division 2018", "jogos": ("samoa2018", 359, 562),
             "tabela": [("samoa2018", 337, 353, "")], "turno": "turno único",
             "obs": "turno único de 16 clubes; o Togafuafua B, o Marist Saint Joseph e o Adidas B foram excluídos depois de três "
                    "W.O., e os jogos que faltavam foram dados 0-3 contra eles; o Faatoia United (campeão, confirmado pelo Samoa "
                    "Observer de 16/12/2018) e o Sogi subiram pelo playoff com o Adidas (sem placares conhecidos)"},
    "2020": {"anos": (2020, 2020), "nome": "Upolu First Division 2020",
             "topo": [("Lupe ole Soaga B", "campeao"), ("USP", "vice"), ("Lion of Judah", ""), ("Faleasi'u", "")],
             "fonte_topo": None,
             "obs": "só os 4 primeiros, pela premiação da federação no Samoa Observer de 11/12/2020 (\"First Division Men's\": "
                    "1 Lupe o le Soaga, 2 USP, 3 Lion of Judah, 4 Faleasi'u SC; artilheiro Fredly Nipiko, do USP, sem o número de "
                    "gols); o \"Lupe o le Soaga\" é o time B, porque o principal ganhou a Premier no mesmo ano; a RSSSF não tem "
                    "o 2º nível de 2020; o USP jogou a Premier de 2021 (a RSSSF o marca como promovido) e o Lion of Judah também "
                    "(a RSSSF o chama de clube novo)"},
    "2021": {"anos": (2021, 2021), "nome": "Upolu First Division 2021", "tabela": [("samoa2021", 363, 375, "")],
             "obs": "a tabela revisada, depois de anulados todos os resultados do USP B, do Alamagoto e do Sogi B (9 clubes, 8 "
                    "jogos cada); a tabela original tinha 12 clubes com 11 jogos: 1 Moaula 28 pontos, 2 Lepea 27, 3 Lotopa 26, 4 "
                    "USP B 22, 5 Lupe ole Soaga B 22, 6 Vaitele-Uta B 18, 7 Vaivase-Tai B 13, 8 Vaipuna B 10, 9 Alamagoto 9, "
                    "10 Lion of Judah B 7, 11 Kiwi B 7, 12 Sogi B 3; o Lepea e o Moaula subiram nas duas; a Second Division (3º "
                    "nível, grupos e semifinais) fica de fora"},
    "2022": {"anos": (2022, 2022), "nome": "Upolu First Division 2022", "tabela": [("samoa2023", 194, 205, "")],
             "obs": "só a tabela final (12 clubes, turno único; a página é a samoa2023); subiram o Moata'a, o Alamagoto (4º), o "
                    "Lotopa (5º) e o Togafuafua (10º; a RSSSF não sabe por que ele e não o Saleimoa); a Second Division (3º "
                    "nível) fica de fora"},
    "2023": {"anos": (2023, 2023), "nome": "Upolu First Division 2023",
             "tabela": [("samoa2024", 339, 347, "A"), ("samoa2024", 350, 357, "B")],
             "obs": "a 1ª e a 2ª divisões foram fundidas num 2º nível só, com dois grupos (Pool A com 9 clubes, Pool B com 8) e "
                    "sem final: sem campeão (D-31), com as tabelas dos dois grupos (a página é a samoa2024); subiram o "
                    "Faleasi'u e o Brothers United (1º e 2º do A) e o Fa'atoia United (1º do B)"},
}
# erros da página corrigidos antes de ler: (página, linha) -> texto
TROCA = {
    ("samoa04", 556): "Vaitoloa       2-3        Maagao                 [abandoned at 2-3 due to serious injury; result stood]",
    ("samoa04", 557): "Vikings        o/w        Apia Youth",
    ("samoa04", 558): "Togafuafua     o/w        Vaipuna",
}
# grafias da página que não são o nome do clube
GRAFIA = {"togafufua": "Togafuafua", "lotopoa": "Lotopa", "one way win": "One Way Wind", "yvam": "YWAM"}
# clubes que não estão na sam-1: nome -> (vila, ilha)
EXTRA = {"Matautu Youth": ("", "Upolu"), "Vikings": ("", "Upolu"), "YWAM": ("", "Upolu"), "Unity": ("", "Upolu"),
         "Marist Saint Joseph": ("", "Upolu"), "Saleimoa": ("Saleimoa", "Upolu"), "Vailele": ("Vailele", "Upolu"),
         "Vaigaga": ("Vaigaga", "Upolu")}
_EXTRA_CHAVE = {rsssf_oce.chave(n): n for n in EXTRA}
_EXCLUIDO = re.compile(r"^\s*-\.\s*(\S.*?)\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,3})\s*-\s*(\d{1,3})\s+(\d{1,3})\s*(.*)$")


def clube(nome: str, ano: int) -> str:
    """Nome da página -> nome de exibição; o time B ou C de um clube é outro clube ("Kiwi B")."""
    n = re.sub(r"\s*\[[^\]]*\]", "", nome.replace("\x92", "'")).strip()
    n = re.sub(r"\s*\((?:Magiagi|Malifa|Alamagoto)\)\s*$", "", n)
    n = re.sub(r"\s+(?:SC|FC)$", "", n)
    m = re.match(r"^(.*?)\s+([BC])$", n)
    base, sufixo = (m[1], f" {m[2]}") if m else (n, "")
    base = re.sub(r"\s+(?:SC|FC)$", "", base)
    k = rsssf_oce.chave(base)
    if k in GRAFIA:
        base, k = GRAFIA[k], rsssf_oce.chave(GRAFIA[k])
    c = clubes_sam.clube(base, ano) or _EXTRA_CHAVE.get(k)
    if c is None:
        raise AssertionError((ano, nome))
    return c + sufixo


def _local(c: str) -> tuple[str, str]:
    base = re.sub(r" [BC]$", "", c)
    return {**clubes_sam.CLUBES, **EXTRA}.get(base, ("", "Upolu"))


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def pagina(p: str) -> list[str]:
    if not (RSSSF / f"{p}.html").exists():
        RSSSF.mkdir(parents=True, exist_ok=True)
        shutil.copy2(LIGA / f"{p}.html", RSSSF / f"{p}.html")
    return rsssf_oce.texto(RSSSF / f"{p}.html")


def ler_tabela(p: str, ini: int, fim: int) -> list[dict]:
    ls = pagina(p)
    out = []
    for n in range(ini, fim + 1):
        l = ls[n - 1]
        if not l.strip() or re.match(r"^[\s\-=_]*$", l):
            continue
        r = rsssf_oce.linha_tabela(l)
        if r:
            r["linha"] = n
            out.append(r)
            continue
        m = _EXCLUIDO.match(l)
        assert m, (p, n, l)
        out.append({"pos": None, "nome": m[1].strip(), "j": int(m[2]), "v": int(m[3]), "e": int(m[4]), "d": int(m[5]),
                    "gp": int(m[6]), "gc": int(m[7]), "pts": int(m[8]), "obs": m[9].strip(), "linha": n})
    return out


def ler_jogos(temp: str, ed: dict) -> tuple[list[dict], list[str]]:
    p, ini, fim = ed["jogos"]
    a0, a1 = ed["anos"]
    ls = pagina(p)
    trecho = [TROCA.get((p, n), ls[n - 1]) for n in range(ini, fim + 1)]
    # W.O.: "A  w/o  B" = vitória do primeiro; "A  o/w  B" = do segundo (sem gols, como a tabela de 2004 conta)
    trecho = [re.sub(r"^(\S.*?\S)\s+w/o\s+(?=\S)", r"\1  wp-lp  ", l) for l in trecho]
    trecho = [re.sub(r"^(\S.*?\S)\s+o/w\s+(?=\S)", r"\1  lp-wp  ", l) for l in trecho]
    lidos, _ = rsssf_oce.ler(trecho, a0, a1)
    jogos, sem = [], []
    for k, l in enumerate(trecho):   # jogos sem resultado ("Vaipuna   -  Vaitele Uta", 2010/11): ficam de fora
        if (m := re.match(r"^(\S.*?\S)\s+-\s+(\S.*?)\s*$", l)) and not rsssf_oce._jogo(l):
            sem.append(f"{temp}: {clube(m[1], a0)} x {clube(m[2], a0)} (sem resultado: não disputado)")
    for j in lidos:
        x = {"linha": ini + j.linha, "pagina": p, "rodada": j.rodada, "m": clube(j.mandante, a0), "v": clube(j.visitante, a0),
             "nome_m": j.mandante, "nome_v": j.visitante, "gm": j.gm, "gv": j.gv, "esp": "", "venc": None, "obs": [],
             "gols_texto": j.gols_texto or ""}
        x["data"] = None
        if j.data:   # temporada que cruza o ano: julho a dezembro no 1º ano
            mes = int(j.data[5:7])
            x["data"] = f"{a0 if mes >= 7 or a0 == a1 else a1}{j.data[4:]}"
        if j.especial in ("wo_m", "wo_v") and j.gm_of is None:
            x["esp"] = "wo"
            x["venc"] = x["m"] if j.especial == "wo_m" else x["v"]
            perdeu = x["v"] if j.especial == "wo_m" else x["m"]
            x["obs"].append(f"W.O.: pontos para o {x['venc']} (o {perdeu} não compareceu); sem gols, como a tabela conta")
        elif j.especial == "n/p" and "neither showed" in j.nota:
            x["esp"] = "awd"
            x["obs"].append("derrota para os dois clubes (nenhum compareceu: \"neither showed\"), como a tabela conta")
        elif j.especial in ("awd", "wo_m", "wo_v") and j.gm_of is not None:
            x["gm"], x["gv"], x["esp"] = j.gm_of, j.gv_of, "awd"
            perdeu = x["m"] if j.gm_of < j.gv_of else x["v"]
            x["obs"].append(f"jogo não disputado: placar dado {j.gm_of}-{j.gv_of} pela federação (o {perdeu} já estava excluído "
                            "ou não compareceu)")
        elif j.especial:
            raise AssertionError((temp, j.linha, j.especial, j.nota))
        if "abandoned at" in j.nota:
            x["obs"].append("abandonado com 2-3 por uma contusão grave; o resultado ficou (\"result stood\")")
        jogos.append(x)
    # clube em dois jogos no mesmo dia: a data é a da página, rodada a rodada; fica com a nota (revisão de 23/12/2026, SAM2-005)
    no_dia: dict[tuple, int] = defaultdict(int)
    for x in jogos:
        if x["data"]:
            no_dia[(x["m"], x["data"])] += 1
            no_dia[(x["v"], x["data"])] += 1
    for x in jogos:
        dois = [c for c in (x["m"], x["v"]) if x["data"] and no_dia[(c, x["data"])] > 1]
        if dois:
            x["obs"].append(f"a RSSSF põe o {' e o '.join(dois)} em dois jogos neste dia: data duvidosa")
    return jogos, sem


def somar(jogos: list[dict]) -> dict[str, dict]:
    s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "pts": 0})
    for j in jogos:
        for c, a, b in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            x = s[c]
            x["j"] += 1
            if j["esp"] == "wo":
                r = "v" if j["venc"] == c else "d"
            elif j["esp"] == "awd" and a is None:
                r = "d"   # derrota para os dois
            else:
                r = "v" if a > b else "e" if a == b else "d"
                x["gp"] += a
                x["gc"] += b
            x[r] += 1
            x["pts"] += {"v": 3, "e": 1, "d": 0}[r]
    return s


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    ed_l, fa_l, pa_l, cl_l, tp_l, co_l, resumo, sem_todos, diverg = [], [], [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for temp, ed in EDICOES.items():
        a0, a1 = ed["anos"]
        jogos, sem = ler_jogos(temp, ed) if "jogos" in ed else ([], [])
        sem_todos += sem
        tabelas = [(g, p, ler_tabela(p, i, f)) for p, i, f, g in ed.get("tabela", [])]
        camp = vice = ""
        linhas_cl = []
        if "campeao" in ed:
            p, n = ed["fonte_campeao"]
            assert ed["campeao"] in pagina(p)[n - 1], (temp, pagina(p)[n - 1])   # a página mudou?
            camp = clube(ed["campeao"], a0)
            nomes[camp][f"rsssf:{ed['campeao']}"].append(a1)
            linhas_cl.append([temp, 1, camp, "", "", "", "", "", "", "", "", "campeao",
                              f"RSSSF ({ed['fonte_campeao'][0]}, linha {ed['fonte_campeao'][1]}: só o campeão)", ""])
        elif "topo" in ed:
            for k, (nm, sit) in enumerate(ed["topo"], 1):
                if ed["fonte_topo"]:
                    p, n = ed["fonte_topo"]
                    assert nm in pagina(p)[n + k - 2], (temp, pagina(p)[n + k - 2])   # a página mudou?
                c = clube(nm, a0)
                fonte = "samoaobserver" if ed["fonte_topo"] is None else "rsssf"
                nomes[c][f"{fonte}:{'Lupe o le Soaga' if fonte == 'samoaobserver' and k == 1 else nm}"].append(a1)
                linhas_cl.append([temp, k, c, "", "", "", "", "", "", "", "", sit,
                                  OBSERVER_2020 + ": a ordem do topo, sem números" if ed["fonte_topo"] is None else
                                  f"RSSSF ({ed['fonte_topo'][0]}, linha {ed['fonte_topo'][1] + k - 1}: o topo da tabela, sem números)",
                                  ""])
            camp, vice = linhas_cl[0][2], linhas_cl[1][2]
        n_cl = ""
        for g, p, tab in tabelas:
            for r in tab:
                c = clube(r["nome"], a0)
                r["clube"] = c
                nomes[c][f"rsssf:{r['nome']}"].append(a1)
                tp_l.append([temp, GRUPOS if g else FASE, g, r["pos"] or "", r["nome"], c, r["j"], r["v"], r["e"], r["d"], r["gp"],
                             r["gc"], r["pts"], f"RSSSF ({p}, linha {r['linha']})"])
            n_cl = (n_cl or 0) + len(tab)
        if tabelas and temp != "2023":   # 2023: dois grupos sem final, sem campeão nem classificação (D-31)
            tab = tabelas[0][2]
            camp, vice = tab[0]["clube"], tab[1]["clube"]
            for r in tab:
                if r["pos"] is None and temp == "2021":
                    continue   # resultados anulados: fora da classificação (ficam na tabela publicada)
                sit = "campeao" if r["clube"] == camp else "vice" if r["clube"] == vice else \
                    "acesso" if re.search(r"Promoted", r["obs"]) else ""
                obs = []
                if r["pos"] is None:
                    obs.append("excluído depois de três W.O.; os jogos que faltavam foram dados 0-3 contra ele")
                if "[?]" in r["obs"]:
                    obs.append("saldo da página absurdo (17-5), como a RSSSF avisa")
                if "aka Marist Brothers" in r["obs"]:
                    obs.append("também chamado Marist Brothers")
                pos = r["pos"] or max(x[1] for x in linhas_cl) + 1
                linhas_cl.append([temp, pos, r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"], "", sit,
                                  f"tabela da RSSSF ({tabelas[0][1]})", "; ".join(obs)])
        cl_l += linhas_cl
        # conferência: jogos x tabela publicada
        conferidas = divergentes = 0
        if jogos and tabelas:
            s = somar(jogos)
            conferidas = 1
            for r in tabelas[0][2]:
                x = s[r["clube"]]
                pub = {k: r[k] for k in ("j", "v", "e", "d", "gp", "gc", "pts")}
                if x != pub:
                    divergentes += 1
                    diverg.append(f"{temp}: {r['clube']}: jogos {x} x tabela {pub}")
        gols = 0
        ordem = sorted(jogos, key=lambda x: (x["rodada"] or 0, x["linha"]))
        for n, j in enumerate(ordem, 1):
            nomes[j["m"]][f"rsssf:{j['nome_m']}"].append(a1)
            nomes[j["v"]][f"rsssf:{j['nome_v']}"].append(a1)
            gols += (j["gm"] or 0) + (j["gv"] or 0)
            pa_l.append([f"{temp.replace('/', '-')}-{n:04d}", temp, FASE, "", j["rodada"] or "", j["data"] or "", "", j["m"], j["v"],
                         "" if j["gm"] is None else j["gm"], "" if j["gv"] is None else j["gv"], "", "", j["esp"], "", "", "",
                         "RSSSF", f"rsssf:{j['pagina']}:{j['linha']}", j["gols_texto"], "; ".join(j["obs"])])
        if tabelas:
            if temp == "2023":
                fa_l.append([temp, 1, GRUPOS, "grupos", 2, "pontos_corridos",
                             "dois grupos (Pool A com 9 clubes, Pool B com 8), sem final; os primeiros sobem"])
            else:
                fa_l.append([temp, 1, FASE, "liga", "", "pontos_corridos",
                             f"todos contra todos ({ed.get('turno', 'turno único ou turno e returno')}); o 1º é o campeão"])
        if jogos:
            formato = f"pontos corridos ({ed['turno']}); 3 pontos por vitória"
        elif temp == "2023":
            formato = "dois grupos, sem final: só as tabelas (sem jogos); 3 pontos por vitória"
        elif tabelas:
            formato = "só a tabela final (sem jogos); 3 pontos por vitória"
        elif "topo" in ed:
            formato = f"só os {len(ed['topo'])} primeiros (sem jogos nem tabela)"
        else:
            formato = "só o campeão (sem jogos nem tabela)"
        pts = 3 if tabelas or jogos else ""
        if "topo" in ed:
            n_cl = ""
        ed_l.append([temp, a0, a1, ed["nome"], n_cl, pts, "" if not pts else 1, "" if not pts else 0, formato, camp, vice, "",
                     "Samoa Observer" if temp == "2020" else "RSSSF + Samoa Observer" if temp == "2018" else "RSSSF",
                     ed["obs"], ""])
        esperados = sum(r["j"] for r in tabelas[0][2]) // 2 if jogos and tabelas else ""
        co_l.append([temp, len(jogos), esperados, conferidas, divergentes, gols, 0,
                     (f"campeão {camp}" if camp else "sem campeão (D-31)") + (f"; sem resultado: {len(sem)}" if sem else "")])
        resumo.append((temp, len(jogos), gols, camp or "-", vice or "-", formato))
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
    da_sam1 = {r["clube"] for r in csv.DictReader(open(RAIZ / "data" / "coleta" / "sam-1" / "pacote" / "clubes.csv", encoding="utf-8"))}
    clubes_l, novos = [], []
    for c in sorted(nomes):
        cidade, regiao = _local(c)
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "SAM", nf])
        if c not in da_sam1:
            novos.append(c)
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Segunda Divisão Samoana", "nome_curto": "Samoano 2ª div.", "tipo": "liga", "nivel": 2,
            "pais": "SAM", "pais_nome": "Samoa", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Samoano 2ª divisão",
            "menu_painel": "Samoa · 2ª divisão", "do_painel": "da 2ª divisão samoana", "o_painel": "a 2ª divisão samoana",
            "observacao": "2º nível de Samoa: a divisão logo abaixo da liga nacional em Upolu, a ilha da capital (Division Two em "
                          "1984, First Division de 2001 a 2013, Upolu First Division de 2014/15 a 2023), com acesso e "
                          "rebaixamento. Uma edição por temporada com campeão ou tabela conhecidos (13, de 1984 a 2023); jogos "
                          "completos em 2004, 2010/11 e 2018; times B dos clubes da 1ª divisão como clubes à parte; 2023 em dois "
                          "grupos, sem campeão."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: Segunda Divisão Samoana (`sam-2`)", "",
           "Gerado por `python coleta/sam-2/importar.py`. Pacote em `data/coleta/sam-2/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições, {sum(r[1] for r in resumo)} jogos, {sum(r[2] for r in resumo)} gols, {len(clubes_l)} clubes "
           f"({len(novos)} que não estão na sam-1).",
           "- Escopo aprovado pelo Guilherme em 23/12/2026 (docstring de `coleta/sam-2/importar.py`; pesquisa em "
           "`coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`).", "",
           "## Fontes", "",
           "- **RSSSF** (`data/coleta/sam-2/rsssf/`, cópias das páginas da sam-1): samoa84, samoa01, samoa04, samoa2011 (2010/11), "
           "samoa2013 (2012/13), samoa2015 (2014/15), samoa2016, samoa2017, samoa2018, samoa2021, samoa2023 (2022) e samoa2024 "
           "(2023).",
           "- **Samoa Observer** (`data/coleta/sam-2/samoaobserver/`): a premiação de 2020 (75329: os 4 primeiros) e a de 2018 "
           "(16667: confirma o Faatoia United campeão da \"Men's 1st Division\").",
           "- Não há segunda fonte para os outros campeões (a Wikipédia e o ogol não têm o 2º nível de Samoa).", "",
           "## Edição a edição", "", "| Temporada | Jogos | Gols | Campeão | Vice | Formato |", "|---|---|---|---|---|---|"]
    out += [f"| {t} | {n} | {g} | {c} | {v} | {fm} |" for t, n, g, c, v, fm in resumo]
    out += ["", "## Decisões", "", *[f"- {t}: {e['obs']}." for t, e in EDICOES.items()],
            "- Clubes: os nomes da sam-1 (`coleta/sam-1/clubes_sam.py`); os times B dos clubes da 1ª divisão à parte (\"Kiwi B\", "
            "\"Vaitele-Uta B\"); \"One Way Win\" (2010/11) = One Way Wind; \"Moamoa Roosters\" (2018) = One Way Wind, pela regra "
            "da sam-1; \"YVAM\" (2014/15) = YWAM; \"Togafufua\" e \"Lotopoa\" (2004) são erros de digitação.",
            f"- Clubes novos (não estão na sam-1): {', '.join(novos)}.", "",
            "## Conferência das tabelas com os jogos", "",
            *([f"- {x}" for x in diverg] or ["- 2004, 2010/11 e 2018: a soma dos jogos fecha com a tabela publicada, clube a clube."]),
            "", "## Jogos sem resultado na RSSSF (ficam de fora)", "", *([f"- {x}" for x in sem_todos] or ["- nenhum"]), "",
            "## O que não deu para coletar", "",
            "- Os jogos de 2014/15, 2016, 2021, 2022 e 2023 (só as tabelas); a tabela de 1984, 2001, 2012/13, 2017 e 2020; as "
            "temporadas de 1985-1999, 2006, 2009/10, 2011/12, 2013/14, 2019 e 2024-2026 (nada na RSSSF) e as de 2000, 2002, "
            "2003, 2005, 2007 e 2008 (só fragmentos, fora pelo escopo); os playoffs de acesso; autores dos gols, cartões, "
            "estádio e público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r)
    print("clubes:", len(clubes_l), "novos:", novos)
    print("divergências:", diverg or "nenhuma")
    print("sem resultado:", len(sem_todos))


if __name__ == "__main__":
    main()
