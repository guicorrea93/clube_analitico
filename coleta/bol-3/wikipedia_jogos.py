"""Jogos da Wikipédia em espanhol (data/coleta/bol-3/wikipedia/es_<chave>.txt): cópia do leitor da ven-2 (2ª divisão chilena: "Local / Resultado / Visita", data sem ano em temporada de dois
anos) com as fases da 2ª divisão venezuelana (torneio no prefixo: "Apertura: Final"; fase pelo título mais fundo, fase_de; séries com a
3ª divisão fora, FORA_ESCOPO) e a matriz de siglas sem link com a diagonal ("X" ou célula pintada).

As páginas não têm modelo único; o leitor aceita os dois formatos que aparecem:
- lista: tabela com colunas "Local / Resultado / Visitante" (às vezes "Equipo Local"), com "Fecha N" no título da tabela
  ou da seção (a data da rodada vem no título da seção: "Fecha 3 — 18 de febrero de 1962");
- matriz: tabela de confrontos, com as siglas dos clubes no cabeçalho ("[[América de Cali|AME]]") e o mandante na linha.
Numa mesma seção com lista e matriz, fica a lista (a matriz repete os jogos).

A fase vem do título de seção de nível 2 ("Torneo Apertura", "Cuadrangulares semifinales", "Hexagonal final"), o grupo do
título "Grupo A". Placar com o do tribunal entre parênteses ("2 - 2 (0-1)") vale o do tribunal (awd), com o de campo na nota.
Devolve rsssf_sul.Jogo com texto "wiki-es_<chave>:<linha>".

Uso: jogos(chave) -> list[Jogo]; python coleta/bol-3/wikipedia_jogos.py <chave> ... (resumo)
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from rsssf_sul import Jogo  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "bol-3" / "wikipedia"
MESES = {m: k for k, m in enumerate(["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
                                     "octubre", "noviembre", "diciembre"], 1)}
_FORA = r"goleador|referencia|enlaces|bibliograf|fuentes|notas|datos de los clubes|equipos participantes|localizaci|" \
        r"clasificaci[oó]n$|tabla|bonificaci|desarrollo|antecedentes|sistema|hitos|clubes inscritos|estad[ií]sticas|" \
        r"campe[oó]n|p[uú]blico|asistencia|reclasificaci"
_SCORE = re.compile(r"(\d{1,2})\s*[-–:]\s*(\d{1,2})")
_SIGLA = re.compile(r"[A-ZÁÉÍÓÚÑ]{2,4}")


# título de seção -> fase do pacote ("" = fase de pontos corridos; None = título que não muda a fase)
PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
FORA_ESCOPO = "__fora__"   # séries com clubes da 3ª divisão (Segunda B): fora do escopo, como os playoffs da arg-2
# bol-2: de 2020 em diante a Copa Simón Bolívar tem três etapas: a departamental ("Primera fase", "Fase regional", "Fase
# Preliminar", com o "Cuadrangular Final" de cada departamento em 2026), a "Segunda fase" (mata-mata em 2020 e 2021; grupos
# depois: "Fase de grupos" em 2022 e 2023, "Fase nacional", "Fase Grupal") e a final ("Tercera fase", "Fase(s) final(es)").
# Até 2019, "Fase de grupos" é a 1ª etapa. ANO: o ano da página em leitura (jogos() e wiki_tabelas.tabelas() o põem)
ANO = 0
FASES = [
    (r"promoci[oó]n y permanencia|^permanencia$", FORA_ESCOPO),
    (r"definici[oó]n del campeonato", "Desempate do título"),   # 2011/12 (antes de "campeonato$")
    (r"ascenso y descenso|ascenso indirecto|^promoci[oó]n$", PROMOCAO),
    (r"fase preliminar\s*•\s*cuadrangular", "Quadrangular departamental"),
    (r"^segunda fase|^fase nacional|fase grupal", "Segunda fase"),
    (r"^tercera fase", "Terceira fase"),
    (r"^tercer (lugar|puesto)", "Disputa do 3º lugar"),   # bol-3
    (r"todos contra todos|^resultados$|primera vuelta|segunda vuelta|fase regular|campeonato$|^torneo$|fase de grupos|"
     r"primera fase|^clasificatorio|fase regional|fase preliminar", ""),
    (r"cuadrangular", "Quadrangulares finais"),
    (r"hexagonal", "Hexagonal final"),
    (r"^fase eliminatoria$|^fases? finale?s?$", "Mata-mata"),
    (r"octavos", "Oitavas de final"), (r"cuartos", "Quartas de final"), (r"^semifinal", "Semifinal"),
    (r"^final(es)?$", "Final"),
]
_TORNEIOS = ("Apertura", "Clausura")


def _fase(titulo: str) -> str | None:
    if ANO >= 2020 and re.search(r"fase de grupos", titulo, re.I):
        return "Segunda fase"
    for rx, nome in FASES:
        if re.search(rx, titulo, re.I):
            return nome
    return None


def fase_de(tit: dict[int, str]) -> str:
    """Fase pelos títulos de nível 2 em diante: o torneio do ano (Apertura, Clausura) vira prefixo ("Apertura: Final"); o
    título conhecido mais fundo vale ("Eliminatoria de ascenso / Semifinales" -> "Semifinal"); "Mata-mata" (o título que
    só abre as eliminatórias) sem fase mais funda vale "Final". FORA_ESCOPO em qualquer nível tira a seção."""
    torneio, fase = "", ""
    for n in sorted(tit):
        if n < 2:
            continue
        f = _fase(tit[n])
        if f == FORA_ESCOPO:
            return FORA_ESCOPO
        if f in _TORNEIOS:
            torneio, fase = f, ""
        elif f is not None and not (f == "" and fase):
            fase = f
    if fase == "Mata-mata":
        fase = "Final"
    return f"{torneio}: {fase}" if torneio and fase else (torneio or fase)


def _departamento(t: str) -> str:
    """"Beni (ABF)" -> "Beni"; título que não é de departamento -> ""."""
    return "" if re.search(r"fase|grupo|resultado|cuadrangular", t, re.I) else re.sub(r"\s*\(.*$", "", t).strip()


def grupo_de(tit: dict[int, str]) -> str:
    """Grupo pelos títulos de nível 3 a 5: "Grupo A" -> "A"; ven-2: "Grupo Occidental", "Grupo Centro–Oriental" -> o nome."""
    grupo = ""
    t3 = tit.get(3, "")
    # 2026: o "Cuadrangular Final" de cada departamento ("Fase Preliminar • Cuadrangular Final — Beni (ABF)") e os grupos
    # da 1ª etapa por departamento ("Beni (ABF)" / "Grupo A" -> "Beni A")
    if m := re.search(r"cuadrangular final\s*—\s*([^(]+)", t3, re.I):
        return m.group(1).strip()
    if re.search(r"fase preliminar", tit.get(2, ""), re.I) and (m := re.match(r"Grupo\s+([A-Z0-9])\b", tit.get(4, ""), re.I)):
        return f"{_departamento(t3)} {m.group(1).upper()}".strip()
    for n in (3, 4, 5):
        # ("Hexagonal A", "Cuadrangular B": o grupo da fase final, 2016 e 2017)
        if m := re.match(r"(?:Grupo|Group|Hexagonal|Cuadrangular)\s+([A-Z0-9])\b", tit.get(n, ""), re.I):
            grupo = m.group(1).upper()
        elif m := re.search(r"(?:Serie|Grupo)\s+\"([A-Z])\"", tit.get(n, "")):   # 2011/12-2013/14: 'Tabla de Posiciones Serie "A"'
            grupo = m.group(1)
        elif m := re.match(r"(?:Grupo|Group)\s+(\w[\w\s–-]*?)\s*$", tit.get(n, ""), re.I):
            grupo = m.group(1).replace("–", "-")
    return grupo


def _conhecida(titulo: str) -> bool:
    return any(re.search(rx, titulo, re.I) for rx, _ in FASES)


def _limpa(c: str) -> str:
    c = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]|<ref[^>]*/>|<ref[^>]*>.*?(?:</ref>|$)", " ", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}|<[^>]+>", " ", c)
    if re.match(r"^\s*(?:[a-z-]+\s*=\s*\"?[^|\"]*\"?\s*)+\|", c, re.I):   # atributos da célula: "bgcolor=#D0E7FF|'''Santa Fe"
        c = c.split("|", 1)[1]
    # COL2-004 (1995): "Deportivo Unicosta|Deportivo Antioquia", "|" sobrando na célula da página: vale o texto depois dele
    c = c.rsplit("|", 1)[-1]
    return re.sub(r"\s+", " ", c.replace("'''", "").replace("''", "")).strip()


def _alvo(c: str) -> str | None:
    """Alvo do link da célula: "[[América de Cali|AME]]" -> "América de Cali"."""
    m = re.search(r"\[\[([^\]|]+)\|[^\]]*\]\]", c)
    return m.group(1).strip() if m else None


def _data(txt: str, ano: int, ano_fim: int | None = None) -> str | None:
    """Data do texto; sem o ano escrito, o da temporada. chi-2: temporada de dois anos ("2015-16"), janeiro a junho no
    segundo ano."""
    d = _data_ano(txt, ano)
    if d and ano_fim and not re.search(r"\d{4}", txt) and int(d[5:7]) <= 6:
        d = f"{ano_fim}{d[4:]}"
    return d


def _data_ano(txt: str, ano: int) -> str | None:
    if m := re.search(r"\{\{fecha\|(\d{1,2})\|(\d{1,2})\|(\d{4})", txt, re.I):   # CO-009: "{{fecha|12|12|2025}}"
        return f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    if m := re.search(r"(\d{1,2}) de (\w+)(?: de (\d{4}))?", txt):
        mes = MESES.get(m.group(2).lower())
        if mes:
            return f"{int(m.group(3) or ano)}-{mes:02d}-{int(m.group(1)):02d}"
    # CO-020: título da rodada com o mês antes do dia ("Fecha 1 septiembre 14", "Fecha 1 (Marzo 5)", "(febrero 16/1975)")
    for m in re.finditer(r"\b([a-záéíóú]{4,10})\.?\s+(\d{1,2})\b(?:\s*/\s*(\d{4})|,?\s*(?:de\s+)?(\d{4}))?", txt, re.I):
        mes = MESES.get(m.group(1).lower())
        if mes and 1 <= int(m.group(2)) <= 31:
            return f"{int(m.group(3) or m.group(4) or ano)}-{mes:02d}-{int(m.group(2)):02d}"
    return None


def _celulas(linha: str) -> list[str]:
    s = linha.strip()
    sep = "!!" if s.startswith("!") else "||"
    return [c for c in s[1:].split(sep)]


# CO-004: anos com a 3ª e a 4ª volta em listas sem cabeçalho (4 células: "América | 1 | 0 | Medellín"; 3 células: "Quindío ||
# 2–1 || América") ou com o cabeçalho "Res." (1963)
ANOS_LISTAS: set[int] = set()   # (col-1: 1955-1963)
ANOS_TEXTO: set[int] = set()    # (col-1: 1989)

# 2026: o mata-mata final ("Fase Final") só está no chaveamento ({{Copa}}: RDn = rodada, RDn-teamK, RDn-scoreK-1/-2 = gols
# na ida e na volta, -3 = soma, com os pênaltis entre parênteses). O chaveamento não diz o mando: a ida fica na casa do
# primeiro do par (presumido) e a volta na do segundo; sem data. Nos outros anos o chaveamento repete jogos que já estão
# nas listas (ou na RSSSF)
CHAVEAMENTO = {"2026"}


def _chaveamento(ls: list[str], chave: str, ano: int) -> list[Jogo]:
    campos: dict[str, tuple[int, str]] = {}
    dentro = False
    for i, l in enumerate(ls):
        s = l.strip()
        if re.match(r"^\|?\s*\{\{Copa\b", s):
            dentro = True
            continue
        if dentro and (m := re.match(r"^\|\s*(RD\d+(?:-\w+?\d+(?:-\d)?)?)\s*=\s*(.*)$", s)):
            campos[m.group(1)] = (i, m.group(2))
        elif dentro and s.startswith("}}"):
            dentro = False
    saida = []
    r = 1
    while f"RD{r}" in campos:
        fase = _fase(_limpa(campos[f"RD{r}"][1])) or ""
        k = 1
        while f"RD{r}-team{k}" in campos and f"RD{r}-team{k + 1}" in campos:
            (i, ta), (_, tb) = campos[f"RD{r}-team{k}"], campos[f"RD{r}-team{k + 1}"]
            a, b = _limpa(ta), _limpa(tb)
            g = lambda t, n: campos.get(f"RD{r}-score{t}-{n}", (0, ""))[1]
            gols = lambda t, n: int(m.group(1)) if (m := re.match(r"\D*(\d{1,2})", _limpa(g(t, n)))) else None
            pa, pb = re.search(r"\((\d{1,2})\)", g(k, 3)), re.search(r"\((\d{1,2})\)", g(k + 1, 3))
            ida = (gols(k, 1), gols(k + 1, 1))
            volta = (gols(k + 1, 2), gols(k, 2))
            texto = f"wiki-es_{chave.replace(' ', '_')}:{i}"
            nota = "chaveamento da Wikipédia: mando presumido"
            if None not in ida:
                saida.append(Jogo(linha=i, mandante=a, visitante=b, gm=ida[0], gv=ida[1], fase=fase, nota=nota, texto=texto))
            if None not in volta:
                saida.append(Jogo(linha=i, mandante=b, visitante=a, gm=volta[0], gv=volta[1], fase=fase, nota=nota, texto=texto,
                                  pen_m=int(pb.group(1)) if pa and pb else None, pen_v=int(pa.group(1)) if pa and pb else None))
            k += 2
        r += 1
    return saida


def jogos(chave: str) -> list[Jogo]:
    arq = PASTA / f"es_{chave.replace(' ', '_')}.txt"
    ls = arq.read_text(encoding="utf-8").splitlines()
    global ANO
    ano = ANO = int(chave[:4])
    ano_fim = ano + 1 if re.fullmatch(r"\d{4}-\d{2}", chave) else None
    listas = ano in ANOS_LISTAS   # CO-004: formatos de lista só destes anos (nos outros, a leitura de antes já fecha)
    saida: list[tuple[str, str, Jogo]] = []   # (seção, tipo, jogo)
    tit: dict[int, str] = {}
    rodada = data = None
    pilha: list[list[tuple[int, str]]] = []
    nivel_tab = 0

    def contexto() -> tuple[str, str, str]:
        """(fase, grupo, chave da seção)."""
        return fase_de(tit), grupo_de(tit), " / ".join(tit[k] for k in sorted(tit))

    def processa_tabela(tab: list[tuple[int, str]]):
        nonlocal rodada, data
        linhas = []   # [(nº da linha, [células cruas])]
        atual: list[tuple[int, str]] = []
        for i, l in tab:
            s = l.strip()
            if s.startswith("|-") or s.startswith("{|") or s.startswith("|}"):
                if atual:
                    linhas.append((atual[0][0], [c for _, c in atual]))
                atual = []
                continue
            if s.startswith(("|", "!")):
                atual += [(i, c) for c in _celulas(s)]
        if atual:
            linhas.append((atual[0][0], [c for _, c in atual]))
        # célula com rowspan=N vale também para as N-1 linhas seguintes, na mesma coluna ("Primera" da rodada, a data)
        carregadas: dict[int, list] = {}
        for k, (i, cel) in enumerate(linhas):
            nova, col = [], 0
            for c in cel + [None]:
                while col in carregadas:
                    resto, valor = carregadas[col]
                    nova.append(valor)
                    if resto <= 1:
                        del carregadas[col]
                    else:
                        carregadas[col] = [resto - 1, valor]
                    col += 1
                if c is None:
                    break
                if (mr := re.search(r"rowspan\s*=\s*\"?(\d+)", c)) and int(mr.group(1)) > 1:
                    carregadas[col] = [int(mr.group(1)) - 1, c]
                nova.append(c)
                col += 1
            linhas[k] = (i, nova)
        fase, grupo, secao = contexto()
        if fase == FORA_ESCOPO:
            return
        if re.search(_FORA, secao.split(" / ")[-1] if secao else "", re.I) and \
                not re.search(r"resultado|fecha|partido|(Serie|Grupo) \"[A-Z]\"", secao, re.I):
            return
        if re.search(r"estad[ií]stica|goleador|r[eé]cord|asistencia", tit.get(2, ""), re.I):
            return
        cab: list[str] | None = None
        siglas: list[str] | None = None
        diag: list[tuple[int, str, list[str]]] | None = None
        n_sig = 0
        for k, (i, cel) in enumerate(linhas):
            txt = [_limpa(c) for c in cel]
            junto = " ".join(txt).lower()
            if m := re.search(r"fecha\s+(\d+)", junto):
                if len([t for t in txt if t]) <= 2:
                    rodada = int(m.group(1))
                    data = _data(junto, ano, ano_fim) or data
                    continue
            if "local" in junto and "visita" in junto:   # chi-2: "Visita" (2025, 2026) além de "Visitante"
                cab = [("local" if "local" in t.lower() else "visitante" if "visita" in t.lower() else
                        "res" if re.search(r"resultado|marcador|score", t, re.I) or (listas and re.fullmatch(r"res\.?", t.strip(), re.I))
                        else t.lower()) for t in txt]
                continue
            if cab:
                d = {cab[n]: (txt[n], cel[n]) for n in range(min(len(cab), len(txt)))}
                loc, vis, res = d.get("local"), d.get("visitante"), d.get("res")
                g_col = d.get("grupo", ("", ""))[0].strip()   # 2026: coluna "Grupo" (a 1ª etapa com o departamento na frente)
                g_jogo = (f"{_departamento(tit.get(3, ''))} {g_col}".strip()
                          if re.search(r"fase preliminar", tit.get(2, ""), re.I) else g_col) if re.fullmatch(r"[A-Z0-9]", g_col) else grupo
                if loc and vis and res and (ms := _SCORE.search(res[0])):
                    gm, gv = int(ms.group(1)), int(ms.group(2))
                    esp, nota, gmo = "", "", None
                    tribunal = re.search(r"demand|dada|otorg|w\.?\s*o\b|walkover|mesa|sanci|perdi[oó] los puntos", res[1], re.I)
                    if tribunal and (mo := re.search(r"\(\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})\s*\)", res[0])):
                        gmo = (int(mo.group(1)), int(mo.group(2)))
                        esp, nota = "awd", f"placar em campo {gm}-{gv}; o tribunal deu {gmo[0]}-{gmo[1]}"
                    j = Jogo(linha=i, mandante=loc[0], visitante=vis[0], gm=gm, gv=gv, rodada=rodada,
                             data=_data(d.get("fecha", ("", ""))[0], ano, ano_fim) or data, fase=fase, grupo=g_jogo, especial=esp,
                             nota=nota, texto=f"wiki-es_{chave.replace(' ', '_')}:{i}")
                    if gmo:
                        j.gm_of, j.gv_of = gmo
                    saida.append((secao, "lista", j))
                continue
            # CO-004: lista sem cabeçalho, uma linha por jogo em 4 células ("América | 1 | 0 | Medellín"), com a rodada e a data
            # no título em negrito antes da tabela ("'''Fecha 23 (agosto 07/1960)'''"): 3ª e 4ª voltas de 1955-1966
            if (listas and not cab and len(txt) == 4 and txt[0] and txt[3] and not txt[0][:1].isdigit()
                    and re.fullmatch(r"\d{1,2}", txt[1]) and re.fullmatch(r"\d{1,2}", txt[2])):
                saida.append((secao, "lista", Jogo(linha=i, mandante=txt[0], visitante=txt[3], gm=int(txt[1]), gv=int(txt[2]),
                                                   rodada=rodada, data=data, fase=fase, grupo=grupo,
                                                   texto=f"wiki-es_{chave.replace(' ', '_')}:{i}")))
                continue
            # CO-004: lista sem cabeçalho em 3 células ("Quindío || 2–1 || América", 1961), rodada e data no título da tabela
            if (listas and not cab and len(txt) == 3 and txt[0] and txt[2] and not txt[0][:1].isdigit() and not txt[2][:1].isdigit()
                    and (ms := re.fullmatch(r"\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})\s*", txt[1]))):
                saida.append((secao, "lista", Jogo(linha=i, mandante=txt[0], visitante=txt[2], gm=int(ms.group(1)),
                                                   gv=int(ms.group(2)), rodada=rodada, data=data, fase=fase, grupo=grupo,
                                                   texto=f"wiki-es_{chave.replace(' ', '_')}:{i}")))
                continue
            # ven-2 (2000/01-2003/04, 2010/11-2014/15): matriz com siglas sem link no cabeçalho ("!SOC") e "X" na diagonal;
            # a coluna n é o clube da linha que tem o "X" na posição n (resolvido no fim da tabela)
            # (só o primeiro cabeçalho: a linha de siglas repetida no pé da tabela não zera as linhas lidas)
            if not diag and not siglas and not cab and sum(1 for t in txt if _SIGLA.fullmatch(t)) >= 3 and \
                    not any(_SCORE.search(t) for t in txt):
                n_sig = sum(1 for t in txt if _SIGLA.fullmatch(t))
                diag = []
                continue
            if diag is not None:
                # a diagonal é o "X" ou, em 2010/11, a célula vazia pintada de #006699
                pos = (txt[1:].index("X") if "X" in txt[1:] else
                       next((n for n, c in enumerate(cel[1:]) if "006699" in c and not _limpa(c)), None))
                if len(txt) == n_sig + 1 and txt[0] and pos is not None:
                    diag.append((i, txt[0], txt[1:], pos))
                continue
            # matriz: cabeçalho com siglas que linkam para os clubes
            alvos = [_alvo(c) for c in cel]
            if sum(1 for a in alvos if a) >= 3 and not any(_SCORE.search(t) for t in txt):
                siglas = [_alvo(c) or "" for c in cel]
                desloc = 1 if not alvos[0] else 0   # 1ª célula vazia ou com o título
                siglas = siglas[desloc:] if desloc else siglas
                continue
            if siglas and len(txt) >= 3:
                # CO-006 (1976): "{{nowrap|[[Atlético Nacional]]}}", link sem "|", também vale como mandante
                mand = _alvo(cel[0]) or txt[0] or ((ml := re.search(r"\[\[([^\]|]+)\]\]", cel[0])) and ml.group(1).strip()) or ""
                for n, t in enumerate(txt[1:]):
                    if n >= len(siglas) or not siglas[n]:
                        continue
                    for ms in _SCORE.finditer(t):   # célula com dois jogos ("2:1 / 0:0") vira dois
                        saida.append((secao, "matriz", Jogo(linha=i, mandante=mand, visitante=siglas[n], gm=int(ms.group(1)),
                                                            gv=int(ms.group(2)), fase=fase, grupo=grupo,
                                                            texto=f"wiki-es_{chave.replace(' ', '_')}:{i}")))
        if diag:   # matriz de siglas: o clube de cada coluna é o da linha com a diagonal nela
            col = {pos: mand for _, mand, _, pos in diag}
            for i, mand, cs, _ in diag:
                for n, t in enumerate(cs):
                    if n in col and col[n] != mand:
                        for ms in _SCORE.finditer(t):
                            saida.append((secao, "matriz", Jogo(linha=i, mandante=mand, visitante=col[n], gm=int(ms.group(1)),
                                                                gv=int(ms.group(2)), fase=fase, grupo=grupo,
                                                                texto=f"wiki-es_{chave.replace(' ', '_')}:{i}")))

    tpl: dict[str, str] | None = None
    for i, l in enumerate(ls):
        s = l.strip()
        if re.match(r"^\{\{Partidos?\b", s, re.I):   # jogo avulso (finais, mata-matas)
            tpl = {"_linha": str(i)}
            continue
        if tpl is not None:
            # col-2: o molde fecha também no fim da última linha de campo ("|resultado penalti = 4:3}}", 2017)
            if not s.startswith("}}") and s.endswith("}}") and s.count("}}") > s.count("{{") and \
                    (mt := re.match(r"^\|\s*([\w ]+?)\s*=\s*(.*)\}\}$", s)):
                tpl[mt.group(1).lower()] = mt.group(2)
                s = "}}"
            if s.startswith("}}"):
                ms = _SCORE.search(_limpa(tpl.get("resultado", "")))
                if ms and tpl.get("local") and (tpl.get("visita") or tpl.get("visitante")) and contexto()[0] != FORA_ESCOPO:
                    fase, grupo, secao = contexto()
                    k = int(tpl["_linha"])
                    pen = re.search(r"(\d{1,2})\s*[-–:]\s*(\d{1,2})", tpl.get("resultado penalti", "") or tpl.get("penales", ""))
                    saida.append((secao, "lista", Jogo(linha=k, mandante=_limpa(tpl["local"]),
                                                       visitante=_limpa(tpl.get("visita") or tpl["visitante"]),
                                                       gm=int(ms.group(1)), gv=int(ms.group(2)), fase=fase, grupo=grupo,
                                                       data=_data(tpl.get("fecha", ""), ano, ano_fim),
                                                       pen_m=int(pen.group(1)) if pen else None, pen_v=int(pen.group(2)) if pen else None,
                                                       local=_limpa(tpl.get("estadio", "")) or None,
                                                       texto=f"wiki-es_{chave.replace(' ', '_')}:{k}")))
                tpl = None
            elif mt := re.match(r"^\|\s*([\w ]+?)\s*=\s*(.*)$", s):
                tpl[mt.group(1).lower()] = mt.group(2)
            continue
        # bol-3 (Copa Bolivia 2012): as rodadas da fase final só em negrito ("'''Semifinales'''", "'''Tercer lugar'''",
        # "'''Final'''"), dentro da seção "Fase final": viram subtítulo dela
        if mb := re.match(r"^'''(Semifinal(?:es)?|Tercer (?:lugar|puesto)|Final)'''\s*$", s):
            n = 9   # um nível abaixo de qualquer título (o próximo título de seção o tira)
            tit = {k: v for k, v in tit.items() if k < n}
            tit[n] = mb.group(1)
            rodada = data = None
            continue
        if m := re.match(r"^(=+)\s*(.*?)\s*=+\s*(<!--.*)?$", s):
            n = len(m.group(1))
            texto = _limpa(m.group(2))
            if n == 3 and re.search(r"cuadrangular final", tit.get(3, ""), re.I) and _departamento(texto):
                texto = f"Fase Preliminar • Cuadrangular Final — {texto}"
            # 2011/12: "=== Resultados ===" no mesmo nível de 'Tabla de Posiciones Serie "A"': a série continua valendo
            fica = n if re.search(r"resultado", texto, re.I) and re.search(r"(Serie|Grupo) \"[A-Z]\"", tit.get(n, "")) else n - 1
            tit = {k: v for k, v in tit.items() if k <= fica}
            if mf := re.match(r"Fecha\s+(\d+)", texto, re.I):
                rodada, data = int(mf.group(1)), _data(texto, ano, ano_fim)
            elif not re.search(r"resultado|vuelta|partidos", texto, re.I) or n == 2:
                tit[n] = texto
                rodada = data = None
            continue
        # CO-006 (1989): jogos em texto solto sob o título "==== Fecha 1 (Marzo 5) ====" ("Quindío 1–5 Nacional")
        if (ano in ANOS_TEXTO and not nivel_tab and rodada is not None
                and (mj := re.match(r"^([^\d|{!=*'\[][^\d]*?)\s+(\d{1,2})\s*[–-]\s*(\d{1,2})\s+(\D.*?)\s*$", s))):
            fase, grupo, secao = contexto()
            saida.append((secao, "lista", Jogo(linha=i, mandante=mj.group(1).strip(), visitante=mj.group(4).strip(),
                                               gm=int(mj.group(2)), gv=int(mj.group(3)), rodada=rodada, data=data, fase=fase,
                                               grupo=grupo, texto=f"wiki-es_{chave.replace(' ', '_')}:{i}")))
            continue
        if listas and not nivel_tab and (mf := re.match(r"^'''\s*Fecha\s+(\d+)(.*)$", s, re.I)):   # CO-004: rodada fora da tabela
            rodada, data = int(mf.group(1)), _data(_limpa(mf.group(2)), ano, ano_fim)
            continue
        # col-2: pilha de tabelas; cada uma é lida ao fechar, sem as linhas das que estão dentro dela (a tabela de layout
        # "{| width=100%" em volta dos grupos dos quadrangulares de 2021-I, 2021-II e 2022 só fecha no fim da página)
        if s.startswith("{|"):
            pilha.append([])
        if pilha:
            pilha[-1].append((i, l))
        if s.startswith("|}") and pilha:
            processa_tabela(pilha.pop())
        nivel_tab = len(pilha)
    if chave in CHAVEAMENTO:
        saida += [("chaveamento", "lista", j) for j in _chaveamento(ls, chave, ano)]
    # seção com lista e matriz: fica a lista
    com_lista = {sec for sec, tp, _ in saida if tp == "lista"}
    # CO-005 (1964): matriz em "Resultados" e lista em "Resultados por fecha" (seções diferentes): quando a página tem pelo
    # menos tantos jogos em lista quanto em matriz, a matriz repete a lista e sai
    if sum(1 for _, tp, _ in saida if tp == "lista") >= sum(1 for _, tp, _ in saida if tp == "matriz") > 0:
        return [j for _, tp, j in saida if tp == "lista"]
    return [j for sec, tp, j in saida if tp == "lista" or sec not in com_lista]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        js = jogos(a)
        print(a, len(js), "jogos", dict(Counter((j.fase, j.grupo) for j in js)))
