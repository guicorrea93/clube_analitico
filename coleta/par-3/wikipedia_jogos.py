"""Jogos da Wikipédia em espanhol (data/coleta/par-3/wikipedia/es_<chave>.txt): cópia do leitor da par-2 (que veio da ecu-2 e da col-1),
com o que as páginas da División Intermedia pedem: rodada em "Jornada N" (além de "Fecha N"), data na coluna "Día", placar
dentro de link externo ("[https://... 2 - 2]", 2022-2025) e matriz com as siglas sem link no cabeçalho («12O», 2011: a
sigla de cada coluna é o clube da linha na mesma posição).

As páginas não têm modelo único; o leitor aceita os dois formatos que aparecem:
- lista: tabela com colunas "Local / Resultado / Visitante" (às vezes "Equipo Local"), com "Fecha N" no título da tabela
  ou da seção (a data da rodada vem no título da seção: "Fecha 3 — 18 de febrero de 1962");
- matriz: tabela de confrontos, com as siglas dos clubes no cabeçalho ("[[América de Cali|AME]]") e o mandante na linha.
Numa mesma seção com lista e matriz, fica a lista (a matriz repete os jogos).

A fase vem do título de seção de nível 2 ("Torneo Apertura", "Cuadrangulares semifinales", "Hexagonal final"), o grupo do
título "Grupo A". Placar com o do tribunal entre parênteses ("2 - 2 (0-1)") vale o do tribunal (awd), com o de campo na nota.
Devolve rsssf_sul.Jogo com texto "wiki-es_<chave>:<linha>".

Uso: jogos(chave) -> list[Jogo]; python coleta/col-1/wikipedia_jogos.py <chave> ... (resumo)
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from rsssf_sul import Jogo  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "par-3" / "wikipedia"
MESES = {m: k for k, m in enumerate(["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
                                     "octubre", "noviembre", "diciembre"], 1)}
_FORA = r"goleador|referencia|enlaces|bibliograf|fuentes|notas|datos de los clubes|equipos participantes|localizaci|" \
        r"clasificaci[oó]n$|tabla|bonificaci|desarrollo|antecedentes|sistema|hitos|clubes inscritos|estad[ií]sticas|" \
        r"campe[oó]n|p[uú]blico|asistencia|reclasificaci"
_SCORE = re.compile(r"(\d{1,2})\s*[-–:]\s*(\d{1,2})")


# título de seção -> fase do pacote ("" = fase de pontos corridos)
PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
FASES = [
    (r"repechaje por el subcampeonato", "Desempate do acesso"),   # par-2 (2018): antes de "campeonato$" (fase regular)
    (r"todos contra todos|^resultados|primera vuelta|segunda vuelta|^rueda \d|fase regular|campeonato$|^torneo$|^posiciones|^fixture|"
     r"nonagonales|fase de grupos|primera fase", ""),
    (r"^primera etapa", "Primera etapa"), (r"^segunda etapa", "Segunda etapa"), (r"^[uú]nica etapa", ""),
    (r"^torneo apertura|^apertura", "Apertura"), (r"^torneo finalizaci[oó]n|^finalizaci[oó]n", "Finalización"),
    (r"serie de promoci[oó]n|promoci[oó]n", PROMOCAO),
    (r"permanencia", "Desempate do rebaixamento"),   # par-2 (2016): "Repechaje por la permanencia"
    (r"repechaje", "Desempate do acesso"),   # par-2 (2018): "Repechaje por el subcampeonato" (o 2º lugar sobe)
    (r"segundo lugar|subcampe", "Desempate do 2º lugar"), (r"gran final 2021", "Desempate do título (final extra)"),
    (r"^fase final", "Fase final"),   # 2011: mata-mata de cada torneio (quartas e semifinais juntas)
    (r"octavos", "Oitavas de final"), (r"cuartos", "Quartas de final"), (r"^semifinal", "Semifinal"),
    (r"cuadrangulares semifinales|cuadrangulares$", "Quadrangulares semifinais"), (r"cuadrangular final", "Quadrangular final"),
    (r"hexagonal", "Hexagonal final"), (r"octogonal", "Octogonal final"), (r"pentagonal", "Pentagonais"),
    (r"triangular", "Triangulares"), (r"desempate", "Desempate do título"), (r"^final|gran final", "Final"),
]
_TORNEIOS = ("Apertura", "Finalización", "Primera etapa", "Segunda etapa")


def _fase(titulo: str) -> str:
    for rx, nome in FASES:
        if re.search(rx, titulo, re.I):
            return nome
    return titulo


def _conhecida(titulo: str) -> bool:
    return any(re.search(rx, titulo, re.I) for rx, _ in FASES)


def _limpa(c: str) -> str:
    c = re.sub(r"\{\{\s*AUF\s*\|([^}|]+)[^}]*\}\}", r"\1", c)   # uru-2: clube no molde "{{AUF|Albion}}"
    c = re.sub(r"\{\{\s*(?:abreviaci[oó]n|abreviatura)\s*\|([^}|]+)[^}]*\}\}", r"\1", c, flags=re.I)   # "{{abreviación|Pts.|Puntos}}"
    c = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]|<ref[^>]*/>|<ref[^>]*>.*?(?:</ref>|$)", " ", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"\[https?://\S+\s+([^\]]*)\]", r"\1", c)   # par-2: placar dentro de link externo ("[https://... 2 - 2]")
    c = re.sub(r"\{\{[^{}]*\}\}|<[^>]+>", " ", c)
    if re.match(r"^\s*(?:[a-z-]+\s*=\s*\"?[^|\"]*\"?\s*)+\|", c, re.I):   # atributos da célula: "bgcolor=#D0E7FF|'''Santa Fe"
        c = c.split("|", 1)[1]
    return re.sub(r"\s+", " ", c.replace("'''", "").replace("''", "")).strip()


def _alvo(c: str) -> str | None:
    """Alvo do link da célula: "[[América de Cali|AME]]" -> "América de Cali"."""
    m = re.search(r"\[\[([^\]|]+)\|[^\]]*\]\]", c)
    return m.group(1).strip() if m else None


def _data(txt: str, ano: int) -> str | None:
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

def jogos(chave: str) -> list[Jogo]:
    arq = PASTA / f"es_{chave.replace(' ', '_')}.txt"
    ls = arq.read_text(encoding="utf-8").splitlines()
    ano = int(chave[:4])
    listas = ano in ANOS_LISTAS   # CO-004: formatos de lista só destes anos (nos outros, a leitura de antes já fecha)
    saida: list[tuple[str, str, Jogo]] = []   # (seção, tipo, jogo)
    tit: dict[int, str] = {}
    rodada = data = None
    pilha: list[list[tuple[int, str]]] = []
    nivel_tab = 0

    def contexto() -> tuple[str, str, str]:
        """(fase, grupo, chave da seção)."""
        fase = _fase(tit.get(2, ""))
        if fase in _TORNEIOS:   # col-2: fase dentro do Apertura ou do Finalización ("Apertura: Final")
            if tit.get(3) and _conhecida(tit[3]) and _fase(tit[3]) not in ("", *_TORNEIOS):
                fase = f"{fase}: {_fase(tit[3])}"
        elif tit.get(3) and (fase == "" and _conhecida(tit.get(2, "")) and _conhecida(tit[3]) and _fase(tit[3]) not in ("", *_TORNEIOS)
                             or _fase(tit[3]) in ("Oitavas de final", "Quartas de final", "Semifinal", "Final", "Desempate do título")
                             or _fase(tit[3]).startswith("Desempate")):   # par-2: desempates sob "Clasificación" (2016, 2018)
            fase = _fase(tit[3])   # col-2: também os quadrangulares sob "Todos contra todos" (2021-I, 2021-II)
        grupo = ""
        for n in (3, 4):
            if m := re.match(r"(?:Grupo|Group)\s+([A-Z0-9])\b", tit.get(n, ""), re.I):
                grupo = m.group(1).upper()
        return fase, grupo, " / ".join(tit[k] for k in sorted(tit))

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
        if re.search(_FORA, secao.split(" / ")[-1] if secao else "", re.I) and not re.search(r"resultado|fecha|partido", secao, re.I):
            return
        if re.search(r"estad[ií]stica|goleador|r[eé]cord|asistencia", tit.get(2, ""), re.I):
            return
        cab: list[str] | None = None
        siglas: list[str] | None = None
        ordem: list[str] | None = None   # par-2 (2011): mandantes na ordem das linhas, para as siglas sem link
        ini_saida = len(saida)
        for k, (i, cel) in enumerate(linhas):
            txt = [_limpa(c) for c in cel]
            junto = " ".join(txt).lower()
            if m := re.search(r"(?:fecha|jornada)\s+(\d+)", junto):
                if len([t for t in txt if t]) <= 2:
                    rodada = int(m.group(1))
                    data = _data(junto, ano) or data
                    continue
            if "local" in junto and "visitante" in junto:
                cab = [("local" if "local" in t.lower() else "visitante" if "visitante" in t.lower() else
                        "res" if re.search(r"resultado|marcador|score", t, re.I) or (listas and re.fullmatch(r"res\.?", t.strip(), re.I))
                        else t.lower()) for t in txt]
                continue
            if cab:
                d = {cab[n]: (txt[n], cel[n]) for n in range(min(len(cab), len(txt)))}
                loc, vis, res = d.get("local"), d.get("visitante"), d.get("res")
                if loc and vis and res and (ms := _SCORE.search(res[0])):
                    gm, gv = int(ms.group(1)), int(ms.group(2))
                    esp, nota, gmo = "", "", None
                    tribunal = re.search(r"demand|dada|otorg|w\.?\s*o\b|walkover|mesa|sanci|perdi[oó] los puntos", res[1], re.I)
                    if tribunal and (mo := re.search(r"\(\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})\s*\)", res[0])):
                        gmo = (int(mo.group(1)), int(mo.group(2)))
                        esp, nota = "awd", f"placar em campo {gm}-{gv}; o tribunal deu {gmo[0]}-{gmo[1]}"
                    j = Jogo(linha=i, mandante=loc[0], visitante=vis[0], gm=gm, gv=gv, rodada=rodada,
                             data=_data((d.get("fecha") or d.get("día") or d.get("dia") or ("", ""))[0], ano) or data,
                             fase=fase, grupo=grupo, especial=esp,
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
            # matriz: cabeçalho com siglas que linkam para os clubes
            alvos = [_alvo(c) for c in cel]
            if sum(1 for a in alvos if a) >= 3 and not any(_SCORE.search(t) for t in txt):
                siglas = [_alvo(c) or "" for c in cel]
                desloc = 1 if not alvos[0] else 0   # 1ª célula vazia ou com o título
                siglas = siglas[desloc:] if desloc else siglas
                continue
            # par-2 (2011): cabeçalho com as siglas sem link ("|'''12O'''"); a sigla da coluna n é o mandante da linha n
            if (len(txt) >= 4 and not any(alvos) and not any(_SCORE.search(t) for t in txt)
                    and sum(1 for t in txt[1:] if re.fullmatch(r"[A-Z0-9ÑÁÉÍÓÚ]{2,4}", t)) >= 3):
                siglas, ordem = [f"@col{n}" for n in range(len(txt) - 1)], []
                continue
            if siglas and len(txt) >= 3:
                # CO-006 (1976): "{{nowrap|[[Atlético Nacional]]}}", link sem "|", também vale como mandante
                mand = _alvo(cel[0]) or txt[0] or ((ml := re.search(r"\[\[([^\]|]+)\]\]", cel[0])) and ml.group(1).strip()) or ""
                if ordem is not None:
                    ordem.append(mand)
                for n, t in enumerate(txt[1:]):
                    if n >= len(siglas) or not siglas[n]:
                        continue
                    for ms in _SCORE.finditer(t):   # célula com dois jogos ("2:1 / 0:0") vira dois
                        saida.append((secao, "matriz", Jogo(linha=i, mandante=mand, visitante=siglas[n], gm=int(ms.group(1)),
                                                            gv=int(ms.group(2)), fase=fase, grupo=grupo,
                                                            texto=f"wiki-es_{chave.replace(' ', '_')}:{i}")))

        if ordem is not None:
            for _sec, _tp, j in saida[ini_saida:]:
                if j.visitante.startswith("@col"):
                    n = int(j.visitante[4:])
                    j.visitante = ordem[n] if len(ordem) == len(siglas or []) else ""

    def partidos_na_linha(i: int, s: str) -> None:
        """1998-2008: modelos {{Partido|...}} colados numa linha só, com os campos separados por "|"."""
        k = 0
        while (mk := re.compile(r"\{\{partidos?\|", re.I).search(s, k)):
            k = mk.start()
            nivel, campos, atual, n = 0, [], "", k + 2
            while n < len(s):
                dois = s[n:n + 2]
                if dois in ("{{", "[[") :
                    nivel += 1
                    atual += dois
                    n += 2
                    continue
                if dois in ("}}", "]]"):
                    if nivel == 0:
                        break
                    nivel -= 1
                    atual += dois
                    n += 2
                    continue
                if s[n] == "|" and nivel == 0:
                    campos.append(atual)
                    atual = ""
                else:
                    atual += s[n]
                n += 1
            campos.append(atual)
            k = n + 2
            t = {c.split("=", 1)[0].strip().lower(): c.split("=", 1)[1] for c in campos if "=" in c}
            ms = _SCORE.search(_limpa(t.get("resultado", "")))
            if not (ms and t.get("local") and (t.get("visita") or t.get("visitante"))):
                continue
            fase, grupo, secao = contexto()
            pen = re.search(r"(\d{1,2})\s*[-–:]\s*(\d{1,2})", t.get("resultado penalti", "") or t.get("penales", ""))
            saida.append((secao, "lista", Jogo(linha=i, mandante=_limpa(t["local"]), visitante=_limpa(t.get("visita") or t["visitante"]),
                                               gm=int(ms.group(1)), gv=int(ms.group(2)), fase=fase, grupo=grupo,
                                               data=_data(t.get("fecha", ""), ano),
                                               pen_m=int(pen.group(1)) if pen else None, pen_v=int(pen.group(2)) if pen else None,
                                               local=_limpa(t.get("estadio", "")) or None,
                                               texto=f"wiki-es_{chave.replace(' ', '_')}:{i}")))

    tpl: dict[str, str] | None = None
    for i, l in enumerate(ls):
        s = l.strip()
        if tpl is None and re.search(r"\{\{partidos?\|.*\}\}", s, re.I):
            partidos_na_linha(i, s)   # par-2: modelos inteiros na linha
            continue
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
                if ms and tpl.get("local") and (tpl.get("visita") or tpl.get("visitante")):
                    fase, grupo, secao = contexto()
                    k = int(tpl["_linha"])
                    pen = re.search(r"(\d{1,2})\s*[-–:]\s*(\d{1,2})", tpl.get("resultado penalti", "") or tpl.get("penales", ""))
                    saida.append((secao, "lista", Jogo(linha=k, mandante=_limpa(tpl["local"]),
                                                       visitante=_limpa(tpl.get("visita") or tpl["visitante"]),
                                                       gm=int(ms.group(1)), gv=int(ms.group(2)), fase=fase, grupo=grupo,
                                                       data=_data(tpl.get("fecha", ""), ano),
                                                       pen_m=int(pen.group(1)) if pen else None, pen_v=int(pen.group(2)) if pen else None,
                                                       local=_limpa(tpl.get("estadio", "")) or None,
                                                       texto=f"wiki-es_{chave.replace(' ', '_')}:{k}")))
                tpl = {"_linha": str(i)} if re.search(r"\{\{partidos?\|?\s*$", s, re.I) else None   # par-2: "}}{{partidos|"
            elif mt := re.match(r"^\|\s*([\w ]+?)\s*=\s*(.*)$", s):
                tpl[mt.group(1).lower()] = mt.group(2)
            elif mt := re.match(r"^([\w ]+?)\s*=\s*(.*?)\|?\s*$", s):   # par-2 (2011): "local = [[X]]|"
                tpl[mt.group(1).lower()] = mt.group(2)
            continue
        if m := re.match(r"^(=+)\s*(.*?)\s*=+\s*(<!--.*)?$", s):
            n = len(m.group(1))
            texto = _limpa(m.group(2))
            tit = {k: v for k, v in tit.items() if k < n}
            if mf := re.match(r"(?:Fecha|Jornada)\s+(\d+)", texto, re.I):
                rodada, data = int(mf.group(1)), _data(texto, ano)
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
            rodada, data = int(mf.group(1)), _data(_limpa(mf.group(2)), ano)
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
