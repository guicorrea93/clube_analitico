"""Supercopa de Chile (chi-supercopa), 2013-2026: 14 edições, 16 jogos. Fase 4 do plano único, letra b; escopo aprovado pelo
Guilherme em 23/12/2026 (uma competição por troféu, como no precedente argentino, coleta/arg-supercopa/supercopas.py).

Competição oficial da ANFP, criada no Conselho de Presidentes de 14/05/2013:
- 2013-2025: jogo único em campo neutro entre o campeão da liga e o da Copa Chile (o "melhor campeão" da tabela acumulada
  quando a temporada teve Apertura e Clausura; em 2021, sem Copa Chile 2020, o campeão da Primera B 2020, Ñublense). Sem
  prorrogação: empate vai direto aos pênaltis (regulamento, na página de cada edição da Wikipédia);
- 2026: quadrangular num estádio só (o Sausalito, em Viña del Mar), com semifinais e final, entre o campeão e o vice da liga e
  o campeão e o vice da Copa Chile.

Fontes:
- RSSSF, "Chile - List of Supercopa Finals" (data/coleta/chi-supercopa/rsssf/chilesupcuphist.html, atualizada em 14/11/2024):
  placar, pênaltis e data de 2013 a 2024. A lista põe o campeão da liga primeiro e rotula pela temporada de classificação
  ("2012/13" ... "2016/17" para 2013-2017; "2017" ... "2023" para 2018-2024): a edição aqui tem o ano do troféu (ANFP e
  Wikipédia), o jogo a data em que foi jogado.
- RSSSF, as seções "Supercopa" das páginas do ano do chi-1 (data/coleta/chi-1/rsssf/chile2021, chile2022, chile2023; só
  leitura): a fonte de 2022, 2023 e 2024 (o mesmo placar e data da lista; em 2024, o mando do Huachipato).
- Wikipédia em espanhol: a página de cada edição (data/coleta/chi-supercopa/wikipedia/es_<ano>.txt): o mando (o local da
  ficha), os autores dos gols e o estádio de todas; a única fonte de 2025 e 2026 (a RSSSF parou em 11/2024). O palmarés
  ("Supercopa de Chile", es_palmares.txt) dá os campeões (CAMPEOES_WIKI) e a sede de cada final.
- campeonatochileno.cl (site da ANFP): a ficha da final de 2025 e a da semifinal Coquimbo Unido x Deportes Limache de 2026
  (data/coleta/chi-supercopa/oficial/), que confirmam data, estádio, placar e (2025) os autores; as outras duas fichas de 2026
  (Huachipato x U. Católica e a final) dão 404 no site.

Os jogos entram pelo caminho `extras` do importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py): a lista da
RSSSF não está no formato de jogo do leitor comum, e as páginas da Wikipédia de 2014 a 2023 usam uma tabela feita à mão
(o leitor está em coleta/chi-supercopa/wiki_partido.py). Os clubes são os do chi-1 (clubes_chi.py); nenhum clube novo.

Uso: python coleta/chi-supercopa/importar.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "chi-1"))
import autores  # noqa: E402  (o do chi-1)
import ler_rsssf  # noqa: E402  (o do chi-1: páginas em data/coleta/chi-1/rsssf)
import rsssf_sul  # noqa: E402
import wiki_partido  # noqa: E402
from clubes_chi import CLUBES, clube  # noqa: E402
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402
from wiki_copas import limpa  # noqa: E402

SLUG = "chi-supercopa"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
DADOS = RAIZ / "data" / "coleta" / SLUG
LISTA = DADOS / "rsssf" / "chilesupcuphist.html"
WIKI = DADOS / "wikipedia"
SEM, FIN = "Semifinal", "Final"
FASES = [(r"^NUNCA$", SEM), (r"^Final:?$", FIN)]
_MES = {m: k for k, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}

# grafias de autor que a página de uma edição escreve diferente das outras (o mesmo jogador): a página de 2019 escreve
# "Benjamin Kuscevic", a de 2017 e o artigo dele, "Benjamín Kuscevic"
GRAFIAS = {"Benjamin Kuscevic": "Benjamín Kuscevic"}

# seções locais da RSSSF (páginas do chi-1): edição -> (página, linha do jogo)
SECOES = {"2022": ("chile2021", 683), "2023": ("chile2022", 545), "2024": ("chile2023", 570)}


def _ano_edicao(rotulo: str) -> str:
    """Rótulo da RSSSF -> ano do troféu: "2012/13" -> "2013"; "2017" (temporada de classificação) -> "2018"."""
    return str(int(rotulo[:4]) + 1)


def lista() -> dict[str, dict]:
    """Linhas da lista de finais da RSSSF: edição -> {linha, m, v, gm, gv, pm, pv, aet, data, texto}. Na lista, o 1º clube
    é o campeão da liga (não o mandante); a data de 2024 é "11 Feb/13 Nov 2024" (aqui a da conclusão; o jogo fica com a do
    início, D-259: _rsssf)."""
    ls = rsssf_sul.texto(LISTA)
    rx = re.compile(r"^(?P<rot>\d{4}(?:/\d\d)?)\s+(?P<m>.+?)\s+(?P<gm>\d+)-(?P<gv>\d+)\s+(?P<v>.+?)"
                    r"(?:\s+\[(?P<nota>[^*\]][^\]]*)\])?(?:\s+\[\*\d\])?\s+(?P<data>\d{1,2} \w{3}(?:/\d{1,2} \w{3})? \d{4})$")
    saida = {}
    for i, l in enumerate(ls):
        if not (m := rx.match(l.strip())):
            continue
        nota = m.group("nota") or ""
        pen = re.search(r"(\d+)-(\d+) pen", nota)
        d = re.search(r"(\d{1,2}) (\w{3}) (\d{4})$", m.group("data"))
        saida[_ano_edicao(m.group("rot"))] = {
            "linha": i, "m": m.group("m").strip(), "v": m.group("v").strip(), "gm": int(m.group("gm")),
            "gv": int(m.group("gv")), "pm": int(pen.group(1)) if pen else None, "pv": int(pen.group(2)) if pen else None,
            "aet": "aet" in nota, "data": f"{d.group(3)}-{_MES[d.group(2)]:02d}-{int(d.group(1)):02d}", "texto": l.strip(),
            "duas_datas": "/" in m.group("data")}
    return saida


def _tc(s: str) -> str:
    """{{tc|link|nome}}, {{tc negro|nome}}, {{nowrap|x}} -> o texto que aparece."""
    for _ in range(3):
        s = re.sub(r"\{\{\s*(?:tc(?: negro)?|nowrap)\s*\|(?:[^{}|]*\|)?([^{}|]*)\}\}", r"\1", s)
    return s


def wiki(ano: str) -> dict:
    """O jogo da página da edição na Wikipédia (2013-2024): local, visita, placar, pênaltis, data e os gols de cada lado."""
    arq = WIKI / f"es_{ano}.txt"
    t = wiki_partido.sem_comentarios(arq.read_text(encoding="utf-8"))
    if "{{Ficha partido de fútbol" in t:   # 2013 e 2024
        campo = lambda c: (re.search(rf"^\|[ \t]*{c}[ \t]*=[ \t]*(.*)$", t, re.M) or [None, ""])[1]
        local, visita = limpa(_tc(campo("NOMBRE LOCAL"))), limpa(_tc(campo("NOMBRE VISITA")))
        gm, gv = int(campo("RESULTADO LOCAL")), int(campo("RESULTADO VISITA"))
        pm = pv = None
        data = wiki_partido.data(campo("FECHA"))
        gl, gvv = wiki_partido.gols_ficha(arq)
    else:   # 2014-2023: o cabeçalho da tabela feita à mão
        cab = [l for l in t.splitlines() if l.startswith("!width=50%|")][:2]
        lados = []
        for c in cab:
            c = _tc(c.split("|", 1)[1])
            partes = [limpa(p) for p in re.split(r"<br\s*/?>", c)]
            partes = [p for p in partes if p]
            mp = re.match(r"^(\d+)(?:\s*\((\d+)\))?$", partes[-1])
            lados.append((partes[-2], int(mp.group(1)), int(mp.group(2)) if mp.group(2) else None))
        (local, gm, pm), (visita, gv, pv) = lados
        linha = next(l for l in t.splitlines() if re.match(r"^\|colspan=[23]", l) and re.search(r"20\d\d", l))
        data = wiki_partido.data(linha)
        gl, gvv = wiki_partido.gols_tabela(arq)
    return {"local": local, "visita": visita, "gm": gm, "gv": gv, "pm": pm, "pv": pv, "data": data, "gl": gl, "gvv": gvv}


def sedes() -> dict[str, str]:
    """Sede de cada final pelo palmarés da Wikipédia ("Historial", 5ª coluna): edição -> "Estádio, Cidade"."""
    t = (WIKI / "es_palmares.txt").read_text(encoding="utf-8")
    t = t[t.index("== Historial =="):t.index("== Palmarés ==")]
    saida = {}
    for bloco in t.split("\n|-")[1:]:
        cel = [l for l in bloco.splitlines() if l.startswith("|")]
        if len(cel) >= 5 and (m := re.search(r"Supercopa de Chile (\d{4})", cel[0])):
            saida[m.group(1)] = limpa(re.sub(r"\{\{refn.*", "", cel[4]))
    return saida


_LISTA, _SEDES = lista(), sedes()
CONFERENCIA: list[str] = []   # o que a lista da RSSSF, a seção local e a Wikipédia dizem diferente (vai para o relatório)


def _rsssf(ano: str) -> list:
    """O jogo de 2013-2024: placar, pênaltis e data da RSSSF (a seção local em 2022-2024, a lista nas outras); o mando, os
    autores dos gols e a sede da Wikipédia. Confere a lista, a seção local e a Wikipédia e anota as diferenças."""
    r, w = _LISTA[ano], wiki(ano)
    texto, m_, v_ = f"chilesupcuphist:{r['linha']}", r["m"], r["v"]
    gm, gv, pm, pv = r["gm"], r["gv"], r["pm"], r["pv"]
    if ano in SECOES:   # a seção local é a fonte: confere com a lista
        pag, k = SECOES[ano]
        x = rsssf_sul._jogo(ler_rsssf.linhas(pag)[k])   # dict: a, b, gm, gv, pen_m, pen_v...
        assert x, (pag, k, ler_rsssf.linhas(pag)[k])
        texto, m_, v_ = f"{pag}:{k}", x["a"], x["b"]
        if clube(m_, int(ano)) != clube(r["m"], int(ano)):   # a lista põe o campeão da liga primeiro
            gm, gv, pm, pv = gv, gm, pv, pm
            CONFERENCIA.append(f"{ano}: a lista da RSSSF escreve {r['m']} {r['gm']}-{r['gv']} {r['v']} (na coluna do campeão "
                               f"da liga, que foi o {x['a']}); a seção da página {pag} e a Wikipédia põem {x['a']} como "
                               "mandante: fica o da seção e da Wikipédia")
        assert (x["gm"], x["gv"]) == (gm, gv) and (x["pen_m"], x["pen_v"]) == (pm, pv), (ano, x, r)
        # a data da seção local ("[Jan 23, 2022]" na linha de cima, ou duas acima no jogo de 2024) confere com a da lista
        datas_sec = " ".join(ler_rsssf.linhas(pag)[k - 3:k])
        dl = r["data"]
        assert f"[{list(_MES)[int(dl[5:7]) - 1]} {int(dl[8:])}, {dl[:4]}]" in datas_sec, (ano, datas_sec, dl)
    m, v = clube(m_, int(ano)), clube(v_, int(ano))
    wl, wv = clube(w["local"], int(ano)), clube(w["visita"], int(ano))
    if (m, v) == (wv, wl):   # o mando é o da Wikipédia (o local da ficha)
        m, v, gm, gv, pm, pv = v, m, gv, gm, pv, pm
    assert (m, v) == (wl, wv), (ano, m, v, w)
    assert (gm, gv, pm, pv) == (w["gm"], w["gv"], w["pm"], w["pv"]), (ano, (gm, gv, pm, pv), w)
    assert w["data"] == r["data"] or r["duas_datas"], (ano, w["data"], r["data"])
    assert len(w["gl"]) == gm and len(w["gvv"]) == gv, (ano, w)
    if r["aet"]:
        CONFERENCIA.append(f"{ano}: a lista da RSSSF anota \"aet\" (prorrogação); a Wikipédia dá o placar no tempo normal e o "
                           "regulamento manda o empate direto aos pênaltis: fica sem prorrogação")
    # CHISC-002 (parte 3a, 25/12/2026): a sede do palmarés vai para as colunas estadio e cidade (antes só na observação,
    # "campo neutro: Estadio Regional Calvo y Bascuñán, Antofagasta"); 2024, com dois estádios, fica só na observação
    nota = "campo neutro"
    estadio, _, cidade = _SEDES[ano].rpartition(", ")
    data = r["data"]
    if r["duas_datas"]:
        estadio = cidade = ""
        # RC5-394 (29/12/2026; D-259, regra comum): o jogo suspenso e completado depois fica com a data do início
        # ("11 Feb/13 Nov 2024" da lista) e a nota "suspenso em ... e completado em ..." (antes, a data da conclusão)
        mi = re.search(r"(\d{1,2}) (\w{3})/\d{1,2} \w{3} (\d{4})$", r["texto"])
        data = f"{mi.group(3)}-{_MES[mi.group(2)]:02d}-{int(mi.group(1)):02d}"
        nota = ("suspenso em 11/02/2024 (aos 78', com 0-2, no Estadio Nacional, em Santiago, por incidentes da torcida do "
                "Colo-Colo) e completado em 13/11/2024 (os 12' restantes, no Estadio El Teniente, em Rancagua, sem público); "
                "placar final 0-2")
    gols = f"{', '.join(w['gl'])}; {', '.join(w['gvv'])}" if gm + gv else ""
    for errado, certo in GRAFIAS.items():
        gols = gols.replace(errado, certo)
    jogo = rsssf_sul.Jogo(r["linha"], m, v, gm, gv, data=data, fase=FIN, pen_m=pm, pen_v=pv, nota=nota,
                          gols_texto=gols, texto=texto)
    jogo.estadio, jogo.cidade = estadio or None, cidade or None   # (o copa_rsssf lê esses atributos do jogo do extras)
    return [jogo]


def _wiki(ano: str) -> list:
    """2025 e 2026: só a Wikipédia (os {{Partido}} da página da edição), com a sede na observação de cada jogo."""
    return wiki_partido.partidos(WIKI / f"es_{ano}.txt", ano, FIN, {r"semifinal": SEM, r"^final": FIN}, neutro=True,
                                 completo=True)


def _ed(ano: str, obs: str, ano_fim: int | None = None, fonte=None) -> EdicaoCopa:
    a = int(ano)
    return EdicaoCopa(ano, a, ano_fim or a, f"Supercopa de Chile {ano}", [], fase_padrao=FIN,
                      extras=(lambda: (fonte or _rsssf)(ano)), obs=obs)


_RS = "RSSSF: temporada \"{}\" na lista de finais"
_SL = "RSSSF: a seção da página {} do chi-1 (\"{}\" na lista de finais)"
EDICOES = [
    _ed("2013", "1ª edição: Unión Española (campeão do Transición 2013) x Universidad de Chile (campeão da Copa Chile 2012-13); "
        "10/07/2013 no Estadio Regional Calvo y Bascuñán (Antofagasta); público 8.000 na ficha da Wikipédia e 5.523 no "
        "quadro da página; " + _RS.format("2012/13")),
    _ed("2014", "O'Higgins (o melhor campeão da tabela acumulada 2013/14, Apertura 2013) x Deportes Iquique (Copa Chile "
        "2013-14); 1-1 e O'Higgins 3-2 nos pênaltis; a RSSSF anota \"aet\" (prorrogação), mas a Wikipédia dá o 1-1 no tempo "
        "normal (gols aos 5' e 38') e o regulamento manda o empate direto aos pênaltis: fica a Wikipédia, sem prorrogação "
        "(divergência registrada); " + _RS.format("2013/14")),
    _ed("2015", "Universidad de Chile (o melhor campeão da tabela acumulada 2014/15, Apertura 2014) x Universidad de "
        "Concepción (Copa Chile 2014-15); 30/09/2015 em Temuco; " + _RS.format("2014/15")),
    _ed("2016", "Universidad Católica (o melhor campeão da tabela acumulada 2015/16, Clausura 2016) x Universidad de Chile "
        "(Copa Chile 2015); 2-1 no tempo normal (gols aos 41', 44' e 45+1', Wikipédia); a RSSSF anota \"aet\", mas não houve "
        "prorrogação (regulamento): fica a Wikipédia (divergência registrada); " + _RS.format("2015/16")),
    _ed("2017", "Universidad Católica (o melhor campeão da tabela acumulada 2016/17, Apertura 2016) x Colo-Colo (Copa Chile "
        "2016); Colo-Colo 4-1; " + _RS.format("2016/17")),
    _ed("2018", "Colo-Colo (Transición 2017) x Santiago Wanderers (Copa Chile 2017); jogada em 26/01/2018; "
        + _RS.format("2017")),
    _ed("2019", "Universidad Católica (Primera División 2018) x Palestino (Copa Chile 2018); jogada em 23/03/2019; "
        + _RS.format("2018")),
    _ed("2020", "Universidad Católica (Primera División 2019) x Colo-Colo (Copa Chile 2019); adiada pela pandemia e jogada "
        "em 21/03/2021, sem público: a edição fica em 2020, o jogo em 2021; " + _RS.format("2019"), ano_fim=2021),
    _ed("2021", "Universidad Católica (Primera División 2020) x Ñublense (campeão da Primera B 2020: não houve Copa Chile "
        "2020); 1-1 e Universidad Católica 7-6 nos pênaltis, sem prorrogação (nota da RSSSF e regulamento); "
        + _RS.format("2020")),
    _ed("2022", "Universidad Católica (Primera División 2021) x Colo-Colo (Copa Chile 2021); Colo-Colo 2-0; "
        + _SL.format("chile2021", "2021")),
    _ed("2023", "Colo-Colo (Primera División 2022) x Magallanes (Copa Chile 2022); 1-1 e Magallanes 4-3 nos pênaltis; "
        + _SL.format("chile2022", "2022")),
    _ed("2024", "Huachipato (Primera División 2023) x Colo-Colo (Copa Chile 2023): suspenso em 11/02/2024 aos 78', com 0-2, "
        "por incidentes da torcida do Colo-Colo no Estadio Nacional, e completado em 13/11/2024 (os 12' restantes) no "
        "Estadio El Teniente, em Rancagua, sem público; um jogo só, com a data do início (D-259, como os jogos suspensos e "
        "completados das ligas; RC5-394); mandante o Huachipato, como a seção da RSSSF e a Wikipédia (a lista de finais põe o "
        "Colo-Colo primeiro); " + _SL.format("chile2023", "2023")),
    _ed("2025", "Colo-Colo (Primera División 2024) x Universidad de Chile (Copa Chile 2024); adiada desde fevereiro (sem "
        "sede neutra) e jogada em 14/09/2025 no Santa Laura, com público restrito; só a Wikipédia em espanhol (a RSSSF ainda "
        "não tem), conferida com a ficha oficial do campeonatochileno.cl (placar, data, estádio e os três gols)",
        fonte=_wiki),
    _ed("2026", "1º quadrangular, todo no Estadio Sausalito (Viña del Mar): semifinais Huachipato 2-4 Universidad Católica "
        "(20/01) e Coquimbo Unido 3-2 Deportes Limache (21/01); final Universidad Católica 0-0 Coquimbo Unido (25/01), "
        "Coquimbo 8-7 nos pênaltis; só a Wikipédia em espanhol (a RSSSF ainda não tem); a ficha oficial do "
        "campeonatochileno.cl confirma a semifinal Coquimbo x Limache (as outras duas dão 404)", fonte=_wiki),
]

COMPETICAO = {
    "slug": SLUG, "nome": "Supercopa de Chile", "nome_curto": "Supercopa de Chile", "tipo": "copa", "nivel": None,
    "pais": "CHI", "pais_nome": "Chile", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Supercopa de Chile",
    "menu_painel": "Chile · Supercopa", "do_painel": "da Supercopa de Chile", "o_painel": "a Supercopa de Chile",
    "observacao": "Supercopa oficial da ANFP desde 2013: jogo único em campo neutro entre o campeão da liga e o campeão da "
                  "Copa Chile (sem prorrogação: empate vai aos pênaltis); em 2021, sem Copa Chile 2020, o campeão da "
                  "Primera B; desde 2026, quadrangular com os campeões e vices da liga e da copa. A edição tem o ano do "
                  "troféu (a RSSSF rotula pela temporada de classificação); a de 2020 foi jogada em 2021 e a de 2024, "
                  "suspensa em fevereiro, completada em novembro. 2025 e 2026 só pela Wikipédia em espanhol."}

# Wikipédia em espanhol, "Supercopa de Chile" (Historial / Palmarés)
CAMPEOES_WIKI = {"2013": "Unión Española", "2014": "O'Higgins", "2015": "Universidad de Chile", "2016": "Universidad Católica",
                 "2017": "Colo-Colo", "2018": "Colo-Colo", "2019": "Universidad Católica", "2020": "Universidad Católica",
                 "2021": "Universidad Católica", "2022": "Colo-Colo", "2023": "Magallanes", "2024": "Colo-Colo",
                 "2025": "Universidad de Chile", "2026": "Coquimbo Unido"}

COPA = Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=ler_rsssf.linhas, clube=clube,
            clubes=CLUBES, autores=autores, campeoes_wiki=CAMPEOES_WIKI,
            fonte_pagina="https://www.rsssf.org/tablesc/{pagina}.html")


def _anexar_conferencia() -> None:
    """Acrescenta ao relatório o que a lista da RSSSF, as seções locais e a Wikipédia dizem diferente."""
    if CONFERENCIA:
        with open(RELATORIO, "a", encoding="utf-8") as f:
            f.write("\n**Conferência RSSSF x Wikipédia (o que fica e o que diverge):**\n\n" +
                    "".join(f"- {c}\n" for c in CONFERENCIA) +
                    "- placar, pênaltis e data de 2013-2024 batem entre a lista da RSSSF, as seções locais (2022-2024) "
                    "e a página de cada edição da Wikipédia; os autores dos gols (todos da Wikipédia) somam o placar\n"
                    "- autores dos gols: todos da página de cada edição na Wikipédia em espanhol (a RSSSF não os traz); "
                    "o gols.csv diz \"RSSSF\" na coluna fonte porque o importador comum escreve sempre essa fonte\n"
                    "- estádio e cidade: nas colunas (a sede do palmarés da Wikipédia em 2013-2023; o {{Partido}} da "
                    "página em 2025 e 2026; CHISC-002); 2024, com dois estádios (Nacional e El Teniente), só na "
                    "observação; o público de 2025 e 2026 na coluna publico (parte 3b, 25/12/2026; antes na "
                    "observação); estádio pelo artigo do link e as comunas da Grande Santiago como \"Santiago\" "
                    "(CHICL-001)\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    importar(COPA, RELATORIO)
    _anexar_conferencia()
