"""Supercopa de Ecuador (ecu-supercopa): a supercopa da FEF entre o campeão da Serie A e o da Copa Ecuador, desde 2020
(fase 4 do plano único, letra b; escopo aprovado pelo Guilherme em 23/12/2026: as 5 edições disputadas, 2020, 2021, 2023,
2025 e 2026; 2022 e 2024 não disputadas, só na observação da competição; a Supercopa Ecuatoriana de 1969 fica fora).

Fonte dos jogos: a Wikipédia em espanhol, ficha {{Partidos}} da página de cada edição ("Supercopa de Ecuador <ano>",
guardada em data/coleta/ecu-supercopa/wikipedia/es_<ano>.txt por coleta/ecu-supercopa/baixar.py). A RSSSF não cobre a
Supercopa moderna (as páginas ecua2020 a ecua2025 não têm a seção; não há página própria). Edições sem trecho da RSSSF e
com os jogos pelo `extras` do importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py), como o Trofeo de
Campeones 2026 (coleta/arg-supercopa/supercopas.py). Campeão conferido com o cuadro de honor da página geral
("Supercopa de Ecuador", es_geral.txt).

Segunda fonte, só para conferir (não entra no pacote): a ESPN (liga ecu.supercopa: 2020, 2021, 2023 e 2025; não tem 2026)
e a Wikipédia em inglês ("<ano> Supercopa Ecuador"). A conferência sai no fim do relatório docs/coleta/ecu-supercopa.md.
A ESPN não é ligada pelo importador comum (Copa.espn) porque dá a cidade errada de dois jogos no Christian Benítez
(Guayaquil, não Quito) e público 0 em todos; hora, estádio, cidade e público vêm da ficha da Wikipédia em espanhol,
gravados no pacote depois do importador comum (que só os traz da ESPN).

Edição 2021: torneio de 6 clubes em mata-mata (fase preliminar, semifinais, final), porque a Copa Ecuador 2020 foi
cancelada na pandemia; Barcelona e LDU direto nas semifinais; portões fechados.

Mando: o da ficha da Wikipédia em espanhol (jogo em campo neutro; o mando é formal). Em 2020 e 2023 a ESPN (e, em 2023,
a Wikipédia em inglês) dá o mando invertido: anotado na observação do jogo.

Clubes: os da Copa Ecuador (coleta/ecu-copa/clubes_copa.py, que inclui os do ecu-1); nenhum clube novo.

Uso: python coleta/ecu-supercopa/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "ecu-copa"))
sys.path.insert(2, str(AQUI.parent / "ecu-1"))
import autores  # noqa: E402  (o do ecu-1)
import rsssf_sul  # noqa: E402
from clubes_copa import CLUBES, clube  # noqa: E402  (os da Copa Ecuador e os do ecu-1)
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402

SLUG = "ecu-supercopa"
DADOS = RAIZ / "data" / "coleta" / SLUG
WIKI = DADOS / "wikipedia"
PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

PRE, SEM, FIN = "Fase preliminar", "Semifinal", "Final"
FASES = [(r"^NUNCA$", PRE), (r"^NUNCA$", SEM), (r"^NUNCA$", FIN)]   # sem trecho da RSSSF: só a ordem das fases conta
_SECAO_FASE = [(r"^===\s*Fase preliminar", PRE), (r"^===\s*Semifinal", SEM), (r"^===\s*Final", FIN)]

# ficha da Wikipédia em espanhol de cada jogo, pelo fonte_id ("wikipedia:es_2021:161"): hora, estádio, cidade, público
FICHAS: dict[str, dict] = {}


def _limpa(s: str) -> str:
    """Texto de exibição: [[Alvo|Texto]] -> Texto; sem negrito, sem imagem, sem predefinição."""
    s = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]", "", s)
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\{\{[^{}]*\}\}", "", s)
    return re.sub(r"\s+", " ", s.replace("'''", "").replace("''", "")).strip()


def _alvo(s: str) -> str:
    """Nome completo do artigo do 1º link ("[[Estadio Christian Benítez Betancourt|Estadio Christian Benítez]]")."""
    m = re.search(r"\[\[(?!Archivo:|File:)([^\]|#]+)", s)
    return m.group(1).strip() if m else _limpa(s)


def _gols(campo: str) -> str:
    """"[[Anthony Landazuri|Landazuri]] {{gol|22||58}}<br />[[Bryan García|García]] {{gol|50}}" -> "Landazuri 22, 58,
    García 50" (o formato do autores.py do ecu-1: pênalti "45+2pen", gol contra "26og"). Os argumentos da predefinição
    {{gol}} são minutos, cada um seguido ou não do tipo ("pen.", "a.g.")."""
    itens = []
    for parte in re.split(r"<br\s*/?>", campo):
        m = re.search(r"\{\{gol\|([^}]*)\}\}", parte)
        if not m:
            continue
        nome = _limpa(parte[:m.start()])
        mins: list[str] = []
        for a in m.group(1).split("|"):
            a = a.strip()
            if re.fullmatch(r"\d{1,3}(\+\d{1,2})?", a):
                mins.append(a)
            elif a and mins:
                mins[-1] += "pen" if a.lower().startswith("pen") else "og" if a.lower().startswith(("a.g", "e.c", "p.p")) else ""
        itens.append(f"{nome} {', '.join(mins)}")
    return ", ".join(itens)


def _campo(bloco: str, nome: str) -> str:
    m = re.search(rf"^\|\s*{nome}\s*=(.*)$", bloco, re.M)
    return m.group(1).strip() if m else ""


def ler_wiki(ano: int) -> list[rsssf_sul.Jogo]:
    """Os jogos das fichas {{Partidos}} de data/coleta/ecu-supercopa/wikipedia/es_<ano>.txt, com a fase pela seção (2021)
    e a linha da ficha no texto ("wiki-es_2021:161")."""
    t = (WIKI / f"es_{ano}.txt").read_text(encoding="utf-8")
    ls = t.split("\n")
    jogos = []
    fase = FIN
    k = 0
    while k < len(ls):
        for rx, f in _SECAO_FASE:
            if re.match(rx, ls[k].strip()):
                fase = f
        if not re.match(r"^\{\{Partidos?\s*$", ls[k].strip()):
            k += 1
            continue
        ini = k
        while not ls[k].strip().startswith("}}"):
            k += 1
        bloco = "\n".join(ls[ini:k])
        gm, gv = map(int, re.search(r"(\d+)\s*:\s*(\d+)", _limpa(_campo(bloco, "resultado"))).groups())
        pen = re.search(r"(\d+)\s*:\s*(\d+)", _campo(bloco, "resultado penalti"))
        fecha = _campo(bloco, "fecha")
        d, me, a = re.search(r"\{\{fecha\|(\d{1,2})\|(\d{1,2})\|(\d{4})?\}\}", fecha).groups()
        data = f"{int(a or ano):04d}-{int(me):02d}-{int(d):02d}"
        hora = re.search(r"(\d{1,2}:\d{2})", _campo(bloco, "hora") or fecha.split("}}", 1)[-1])
        publico = re.sub(r"\{\{esd\}\}|&nbsp;|[.\s]", "", re.sub(r"\{\{refn[^}]*\}\}", "", _campo(bloco, "asistencia")))
        fechado = publico == "0"
        texto = f"wiki-es_{ano}:{ini + 1}"
        gl, gvis = _gols(_campo(bloco, "goleslocal")), _gols(_campo(bloco, "golesvisita"))
        j = rsssf_sul.Jogo(ini + 1, _limpa(_campo(bloco, "local")), _limpa(_campo(bloco, "visita")), gm, gv, data=data,
                           fase=fase, local=_alvo(_campo(bloco, "estadio")),
                           gols_texto=f"{gl}; {gvis}" if gl or gvis else "", texto=texto,
                           pen_m=int(pen.group(1)) if pen else None, pen_v=int(pen.group(2)) if pen else None,
                           nota="portões fechados (pandemia de covid-19)" if fechado else "")
        FICHAS["wikipedia:" + texto.split("-", 1)[1]] = {
            "hora": hora.group(1).zfill(5) if hora else "", "estadio": j.local, "cidade": _limpa(_campo(bloco, "ciudad")),
            "publico": "" if fechado or not publico.isdigit() else publico}
        jogos.append(j)
        k += 1
    return jogos


_NOME = "Supercopa Ecuador"
EDICOES = [
    EdicaoCopa("2020", 2020, 2020, f"{_NOME} 2020", [], fase_padrao=FIN, extras=lambda: ler_wiki(2020),
               obs="1ª edição: Delfín (campeão da Serie A 2019) x LDU de Quito (campeã da Copa Ecuador 2018-19), 1/2/2020, no "
                   "Christian Benítez (Guayaquil), 1-1 e 5-4 nos pênaltis para a LDU; mando da Wikipédia em espanhol "
                   "(a ESPN dá a LDU como mandante; campo neutro)"),
    EdicaoCopa("2021", 2021, 2021, f"{_NOME} 2021", [], fase_padrao=FIN, extras=lambda: ler_wiki(2021),
               obs="torneio de 6 clubes em jogo único (fase preliminar, semifinais e final), porque a Copa Ecuador 2020 foi "
                   "cancelada na pandemia: Barcelona (campeão da Serie A 2020) e LDU de Quito (campeã da Supercopa 2020) "
                   "direto nas semifinais; Delfín (vice da Supercopa 2020), Independiente del Valle e Emelec (2ºs da 1ª e da "
                   "2ª fase da Serie A 2020) e 9 de Octubre (campeão da Serie B 2020) na preliminar. Marcado para fevereiro "
                   "(com 4 clubes), adiado por casos de covid e jogado de 19 a 26/6/2021, com portões fechados; final no "
                   "Estadio Banco Guayaquil (Amaguaña, Quito)"),
    EdicaoCopa("2023", 2023, 2023, f"{_NOME} Ecuabet 2023", [], fase_padrao=FIN, extras=lambda: ler_wiki(2023),
               obs="Aucas (campeão da Serie A 2022) x Independiente del Valle (campeão da Copa Ecuador 2022), 11/2/2023, em "
                   "Latacunga; mando da Wikipédia em espanhol (a ESPN e a Wikipédia em inglês dão o Independiente del Valle "
                   "como mandante; campo neutro)"),
    EdicaoCopa("2025", 2025, 2025, f"{_NOME} Ecuabet DirecTV 2025", [], fase_padrao=FIN, extras=lambda: ler_wiki(2025),
               obs="El Nacional (campeão da Copa Ecuador 2024) x LDU de Quito (campeã da Serie A 2024), 1/2/2025, em Quito, "
                   "0-0 e 5-4 nos pênaltis para a LDU"),
    EdicaoCopa("2026", 2026, 2026, f"{_NOME} Ecuabet DirecTV 2026", [], fase_padrao=FIN, extras=lambda: ler_wiki(2026),
               obs="Universidad Católica de Quito (campeã da Copa Ecuador 2025) x Independiente del Valle (campeão da Serie A "
                   "2025), 13/5/2026, em Quito, fora do padrão de fevereiro; fonte única (a ESPN não tem o jogo; a ficha "
                   "da Wikipédia em espanhol não dá o público)"),
]

COMPETICAO = {
    "slug": SLUG, "nome": "Supercopa de Ecuador", "nome_curto": "Supercopa de Ecuador", "tipo": "copa", "nivel": None,
    "pais": "ECU", "pais_nome": "Equador", "regiao": None, "confederacao": "CONMEBOL",
    "rotulo_painel": "Supercopa de Ecuador", "menu_painel": "Equador · Supercopa", "do_painel": "da Supercopa de Ecuador",
    "o_painel": "a Supercopa de Ecuador",
    "observacao": "Supercopa oficial da FEF, desde 2020: jogo único em campo neutro entre o campeão da Serie A e o da Copa "
                  "Ecuador (se o mesmo clube ganha as duas, entra o vice da Copa Ecuador), empate decidido nos pênaltis. Em "
                  "2021, sem Copa Ecuador 2020 (cancelada na pandemia), torneio de 6 clubes em mata-mata. 2022 e 2024 não "
                  "disputadas (\"Torneo no disputado\" na Wikipédia em espanhol; sem a Copa Ecuador 2021 e a 2023). A "
                  "Supercopa Ecuatoriana de 1969 (Copa de Campeones) não está aqui: a FEF não a conta como edição. Jogos "
                  "pela Wikipédia em espanhol (a RSSSF não tem a Supercopa moderna), conferidos com a ESPN e a Wikipédia "
                  "em inglês."}

# Wikipédia em espanhol, "Supercopa de Ecuador" (cuadro de honor; es_geral.txt)
CAMPEOES_WIKI = {"2020": "Liga de Quito", "2021": "Liga de Quito", "2023": "Independiente del Valle", "2025": "Liga de Quito",
                 "2026": "Independiente del Valle"}

COPA = Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=lambda pagina: (), clube=clube,
            clubes=CLUBES, autores=autores, campeoes_wiki=CAMPEOES_WIKI)


def _regravar(arq: str, troca) -> None:
    p = PACOTE / arq
    with open(p, encoding="utf-8", newline="") as f:
        linhas = list(csv.reader(f))
    cab = linhas[0]
    novas = [cab] + [troca(dict(zip(cab, l))) for l in linhas[1:]]
    with open(p, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([l if isinstance(l, list) else [l[c] for c in cab] for l in novas])


def completar_pacote() -> None:
    """Depois do importador comum: hora, estádio, cidade e público da ficha da Wikipédia em espanhol (o importador só os
    traz da ESPN) e a fonte dos gols e dos artilheiros (o importador escreve "RSSSF")."""
    def partida(r: dict) -> dict:
        ficha = FICHAS[r["fonte_id"]]
        r.update(hora=ficha["hora"], estadio=ficha["estadio"], cidade=ficha["cidade"], publico=ficha["publico"])
        return r

    def gol(r: dict) -> dict:
        r["fonte"] = "Wikipédia (es)"
        return r

    def artilheiro(r: dict) -> dict:
        r["fonte"] = "contagem dos gols com autor (Wikipédia es)"
        return r

    def conferencia(r: dict) -> dict:
        r["observacao"] = r["observacao"].replace("(RSSSF: final;", "(fonte: final;")
        return r

    def clube_(r: dict) -> dict:   # o importador marca todo nome lido como "rsssf:"; aqui todos vêm da Wikipédia em espanhol
        r["nomes_fonte"] = re.sub(r"(^|\|)rsssf:", r"\1wikipedia:", r["nomes_fonte"])
        return r
    _regravar("partidas.csv", partida)
    _regravar("clubes.csv", clube_)
    _regravar("gols.csv", gol)
    _regravar("artilheiros.csv", artilheiro)
    _regravar("conferencia.csv", conferencia)


def _partidas() -> list[dict]:
    with open(PACOTE / "partidas.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def conferir() -> list[str]:
    """Os jogos do pacote contra a ESPN (data local UTC-5, clubes, placar, minutos dos gols) e a Wikipédia em inglês
    (data, clubes, placar, pênaltis). Devolve as linhas da seção do relatório."""
    espn = []
    for p in sorted((DADOS / "espn").glob("ecu.supercopa_*.json")):
        espn += [g for g in json.loads(p.read_text(encoding="utf-8")) if g["situacao"] in
                 ("STATUS_FULL_TIME", "STATUS_FINAL", "STATUS_FINAL_PEN", "STATUS_FINAL_AET")]
    en = []
    for p in sorted(WIKI.glob("en_20*.txt")):
        t = p.read_text(encoding="utf-8")
        for b in re.findall(r"\{\{\s*[Ff]ootball ?box(?: collapsible)?(.*?)\n\}\}", t, re.S):
            def c(n: str, b: str = b) -> str:
                m_ = re.search(rf"^\|\s*{n}\s*=(.*)$", b, re.M)
                return m_.group(1).strip() if m_ else ""
            d = re.search(r"\{\{Start date\|(\d{4})\|(\d{1,2})\|(\d{1,2})", c("date"))
            sc = re.search(r"(\d+)\s*[–-]\s*(\d+)", _limpa(c("score")))
            ps = re.search(r"(\d+)\s*[–-]\s*(\d+)", c("penaltyscore"))
            en.append({"data": f"{d.group(1)}-{int(d.group(2)):02d}-{int(d.group(3)):02d}",
                       "m": clube(_limpa(c("team1")), int(d.group(1))), "v": clube(_limpa(c("team2")), int(d.group(1))),
                       "gm": int(sc.group(1)), "gv": int(sc.group(2)),
                       "pm": int(ps.group(1)) if ps else None, "pv": int(ps.group(2)) if ps else None,
                       "estadio": _limpa(c("stadium"))})
    gols: dict[str, list] = {}
    with open(PACOTE / "gols.csv", encoding="utf-8", newline="") as f:
        for g in csv.DictReader(f):
            gols.setdefault(g["partida_id"], []).append(g)
    out, n_espn, n_en, difs = [], 0, 0, []
    for r in _partidas():
        ano = int(r["data"][:4])
        par = {r["mandante"], r["visitante"]}
        gm, gv = int(r["gols_mandante"]), int(r["gols_visitante"])
        # ESPN
        cs = []
        for g in espn:
            loc = datetime.fromisoformat(g["data_hora"].replace("Z", "+00:00")) - timedelta(hours=5)
            m, v = clube(g["mandante"], ano), clube(g["visitante"], ano)
            if {m, v} == par and abs((loc.date() - datetime.fromisoformat(r["data"]).date()).days) <= 1:
                cs.append((g, loc, m, v))
        if cs:
            g, loc, m, v = cs[0]
            n_espn += 1
            gm_e, gv_e = int(g["gols_mandante"]), int(g["gols_visitante"])
            if m != r["mandante"]:
                gm_e, gv_e = gv_e, gm_e
                difs.append(f"{r['id']} ({r['data']} {r['mandante']} x {r['visitante']}): a ESPN dá o mando invertido "
                            f"({g['mandante']} mandante)")
            if (gm_e, gv_e) != (gm, gv):
                difs.append(f"{r['id']}: placar da ESPN {gm_e}-{gv_e}, do pacote {gm}-{gv}")
            if loc.date().isoformat() != r["data"] or (r["hora"] and loc.strftime("%H:%M") != r["hora"]):
                difs.append(f"{r['id']}: data/hora da ESPN {loc:%Y-%m-%d %H:%M} (UTC-5), do pacote {r['data']} {r['hora']}")
            lado = {"home": m, "away": v}
            me = Counter((lado[l["lado"]], int(re.match(r"\d+", l["minuto"]).group()) +
                          sum(int(x) for x in re.findall(r"\+(\d+)", l["minuto"]))) for l in g["lances"] if l["gol"])
            mp = Counter((x["clube"], int(x["minuto"]) + int(x["acrescimo"] or 0)) for x in gols.get(r["id"], []))
            if me and me != mp:
                difs.append(f"{r['id']}: minutos dos gols (com acréscimo) na ESPN {sorted(me.items())}, no pacote "
                            f"{sorted(mp.items())}")
        else:
            difs.append(f"{r['id']} ({r['data']} {r['mandante']} x {r['visitante']}): não está na ESPN")
        # Wikipédia em inglês
        ce = [e for e in en if e["data"] == r["data"] and {e["m"], e["v"]} == par]
        if ce:
            e = ce[0]
            n_en += 1
            gm_n, gv_n, pm_n, pv_n = e["gm"], e["gv"], e["pm"], e["pv"]
            if e["m"] != r["mandante"]:
                gm_n, gv_n, pm_n, pv_n = gv_n, gm_n, pv_n, pm_n
                difs.append(f"{r['id']} ({r['data']} {r['mandante']} x {r['visitante']}): a Wikipédia em inglês dá o mando "
                            f"invertido")
            pm = int(r["penaltis_mandante"]) if r["penaltis_mandante"] else None
            pv = int(r["penaltis_visitante"]) if r["penaltis_visitante"] else None
            if (gm_n, gv_n, pm_n, pv_n) != (gm, gv, pm, pv):
                difs.append(f"{r['id']}: placar da Wikipédia em inglês {gm_n}-{gv_n} (pên. {pm_n}-{pv_n}), do pacote "
                            f"{gm}-{gv} (pên. {pm}-{pv})")
        else:
            difs.append(f"{r['id']} ({r['data']}): não está na Wikipédia em inglês (mesma data e clubes)")
    total = len(_partidas())
    out += ["", "## Conferência com a 2ª fonte", "",
            f"Gerada por coleta/{SLUG}/importar.py. ESPN (liga ecu.supercopa, data/coleta/{SLUG}/espn/; jogos encerrados): "
            f"{n_espn} de {total} jogos achados (mesmos clubes, data até 1 dia, hora local UTC-5). Wikipédia em inglês "
            f"(\"<ano> Supercopa Ecuador\", data/coleta/{SLUG}/wikipedia/en_<ano>.txt): {n_en} de {total} (mesma data e "
            "clubes). Os placares batem; as diferenças:", ""]
    out += [f"- {d}" for d in difs] or ["- nenhuma"]
    out += ["", "A ESPN também traz os 2 jogos de fevereiro de 2021 adiados (LDU x Independiente del Valle, Emelec x 9 de "
            "Octubre, \"postponed\"): não foram jogados (o torneio foi refeito em junho com 6 clubes) e ficam fora. A ESPN "
            "dá a cidade Quito para os 2 jogos no Christian Benítez (Guayaquil) e público 0 em todos: por isso não é a fonte "
            "do pacote."]
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    importar(COPA, RELATORIO)
    completar_pacote()
    rel = RELATORIO.read_text(encoding="utf-8")
    rel = rel.replace("Sem cartões; público e estádio só nos jogos ligados à ESPN (a RSSSF não traz).",
                      "Sem cartões. Hora, estádio, cidade e público da ficha {{Partidos}} da Wikipédia em espanhol (gravados "
                      f"por coleta/{SLUG}/importar.py depois do importador comum); 2021 sem público (portões fechados) e 2026 "
                      "sem público na fonte.")
    RELATORIO.write_text(rel.rstrip("\n") + "\n" + "\n".join(conferir()) + "\n", encoding="utf-8")
