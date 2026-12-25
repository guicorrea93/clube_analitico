"""Punições de pontos das tabelas publicadas, para a classificação calculada das ligas da coleta América do Sul (parecer da
revisão de 23/12/2026, item 2: CHI2-010, CHI3-007, PER2-007, PER2-008, PERTI-001, PAR3-001; o mesmo do CH-015 e do
BOL2-003). Na classificação calculada pela D-02 (soma dos jogos) a tabela da página não é a classificação, mas a punição
dela continua: o ajuste_pontos.

O que conta como punição (marca explícita, nunca a diferença sozinha):
- na linha da tabela da RSSSF: "[-3]", "[-3?]", "(-6)", "[-2][-1]" (somadas), "[-1][Relegated]";
- a nota de rodapé da marca da linha ("[*]", "(**)") quando diz "had 2 points deducted", "2 points deducted", "deducted 2
  points", "lost 2 points" (arg2-89: "[*] Douglas Haig had 2 points deducted.");
- na tabela da Wikipédia (módulo Football table): o ajustar_puntos negativo (campo "aj_fonte" da linha).
Os números positivos entre colchetes ("[ 4]", "[+2]", "[bônus 2]") são pontos levados de uma fase para a outra ou o bônus
da liguilla: não entram (PER2-008: "o bônus de liguilha fica fora").

Cada marca é conferida com a linha: pontos da tabela = pv*V + E + punição (+ os pontos levados, quando há); a que não
fecha vai para o log e só entra se o sinal de menos dos pontos se perdeu na leitura ("-8" lido como 8, peru2012).
A mesma tabela aparece duas vezes na página (o resumo do topo e a seção): vale a da linha mais alta da página, por fase e
clube; a da RSSSF antes da da Wikipédia. Fases diferentes (Apertura e Clausura, a fase regular e a liguilla, o grupo do
rebaixamento) somam; a tabela do ano inteiro (fase "") que só repete a soma das outras não conta de novo.

Uso: aj, log = punicoes(p, pv, linhas, trechos, fim_padrao) -> ({clube: (ajuste, motivo)}, [linhas para o relatório]).
"""
from __future__ import annotations

import re
from collections import defaultdict

_NEG = re.compile(r"[\[(]\s*-\s*(\d{1,3})\s*\??\s*[\])]")
_POS = re.compile(r"\[\s*\+?\s*(\d{1,3})\s*\??\s*\]|\[\s*b[ôo]nus\s+(\d{1,3})\s*\]", re.I)
_MARCA = re.compile(r"[\[(]\s*(\*{1,4})\s*[\])]")
_NOTA = re.compile(r"^\s*[\[(]\s*(\*{1,4})\s*[\])]\s*(?P<txt>.+)$")
_DEDUZ = re.compile(r"(?:had\s+)?(\d{1,3})\s+points?\s+(?:were\s+)?(?:deducted|subtracted|taken)|deducted\s+(\d{1,3})\s+points?|"
                    r"lost\s+(\d{1,3})\s+points?|(\d{1,3})\s+puntos?\s+(?:de\s+)?(?:descuento|descontados|menos)", re.I)


def _notas(linhas, trechos, fim_padrao) -> dict[str, tuple[int, str]]:
    """{marca: (pontos tirados, texto)} das notas de rodapé dos trechos ("[*] Tigre had 6 points deducted.")."""
    saida: dict[str, tuple[int, str]] = {}
    if linhas is None:
        return saida
    for pg, ini, fim in trechos or []:
        try:
            ls = linhas(pg)
        except Exception:   # noqa: BLE001
            continue
        fim = fim if fim is not None else (fim_padrao(ls, ini) if fim_padrao else len(ls))
        for k in range(ini, min(fim, len(ls))):
            m = _NOTA.match(ls[k])
            if not m:
                continue
            txt = m.group("txt")
            if k + 1 < len(ls) and re.match(r"^\s{3,}\S", ls[k + 1]):   # a nota segue na linha de baixo
                txt += " " + ls[k + 1].strip()
            d = _DEDUZ.search(txt)
            if d:
                n = int(next(g for g in d.groups() if g))
                saida.setdefault(m.group(1), (n, f"{pg}, linha {k}: {txt.strip()[:90]}"))
    return saida


def _modulos_wiki(arq) -> list[tuple[int, str, str, int, int, int]]:
    """Os ajustar_puntos negativos dos módulos "Football table" da página, em qualquer formato de ordem (orden_equipo ou
    equipo1=, que o wiki_tabelas da liga não lê: chi-3 2020): [(linha, nome, artigo, V, E, ajuste)]."""
    saida = []
    if arq is None or not arq.exists():
        return saida
    texto = arq.read_text(encoding="utf-8")
    for m in re.finditer(r"\{\{#invoke:\s*Football table", texto, re.I):
        ini = m.start()
        prof, k = 0, ini
        while k < len(texto):
            if texto.startswith("{{", k):
                prof += 1
                k += 2
            elif texto.startswith("}}", k):
                prof -= 1
                k += 2
                if prof == 0:
                    break
            else:
                k += 1
        corpo = re.sub(r"<!--.*?-->", "", texto[ini:k], flags=re.S)
        linha = texto.count("\n", 0, ini)
        for sg, n in re.findall(r"\|\s*ajustar_puntos_(\w+)\s*=\s*([-−–]\s*\d+)", corpo):
            aj = -int(re.sub(r"\D", "", n))
            nm = re.search(rf"\|\s*nombre_{sg}\s*=\s*((?:\[\[[^\]]*\]\]|[^|\n])*)", corpo)
            lk = re.search(r"\[\[([^\]|]*)(?:\|([^\]]*))?\]\]", nm.group(1)) if nm else None
            nome = (lk.group(2) or lk.group(1)) if lk else (nm.group(1).strip() if nm else sg)
            alvo = lk.group(1) if lk else ""
            vv = re.search(rf"\|\s*ganados_{sg}\s*=\s*(\d+)", corpo)
            ee = re.search(rf"\|\s*empates_{sg}\s*=\s*(\d+)", corpo)
            saida.append((linha, nome.strip(), alvo.strip(), int(vv.group(1)) if vv else 0, int(ee.group(1)) if ee else 0, aj))
    return saida


def punicoes(p: dict, pv: int, linhas=None, trechos=None, fim_padrao=None, wiki_arq=None, clube=None,
             ano: int | None = None, clubes: set[str] | None = None) -> tuple[dict[str, tuple[int, str]], list[str]]:
    notas = _notas(linhas, trechos, fim_padrao)
    log: list[str] = []
    cand: dict[tuple[str, str], tuple[tuple, int, str]] = {}
    # módulos da Wikipédia que o leitor de tabelas da liga não leu: a punição entra como fase "" (a tabela do ano), atrás
    # das tabelas lidas (a do mesmo clube com a mesma punição não conta de novo)
    # só nas edições sem tabela da RSSSF: o ajustar_puntos da Wikipédia mistura a punição com os pontos levados de uma fase
    # para a outra (per-2 2024: Deportivo Municipal -4 no Grupo A, onde a RSSSF dá "[-2][-1]")
    so_wiki = not any(not (tb.get("fonte") or "").startswith("wiki") for tb in p.get("tabelas", []))
    if clube is not None and so_wiki:
        for lin, nome, alvo, v, e_, aj in _modulos_wiki(wiki_arq):
            c = None
            for t_ in (nome, alvo, re.sub(r"\s*\([^)]*\)$", "", alvo)):
                if t_ and (c := clube(t_, ano)) and (clubes is None or c in clubes):
                    break
                c = None
            if c:
                cand[("", c)] = ((-1, lin), aj, f"Wikipédia (es) {wiki_arq.stem}, linha {lin}: «ajustar_puntos {aj}»",
                                 (v + e_, v, e_, pv * v + e_ + aj))
    for tb in p.get("tabelas", []):
        if tb.get("acumulada") or "t" not in tb:
            continue
        t = tb["t"]
        fonte = tb.get("fonte", "")
        wiki = fonte.startswith("wiki")
        for r in tb["linhas"]:
            c = r.get("clube")
            if not c or r.get("v") is None or r.get("e") is None:
                continue
            obs = r.get("obs") or ""
            neg = -sum(int(x) for x in _NEG.findall(obs))
            pos = sum(int(a or b) for a, b in _POS.findall(obs))
            txt = " ".join(m.group(0) for m in _NEG.finditer(obs))
            if not neg and (mk := _MARCA.search(obs)) and mk.group(1) in notas:
                neg = -notas[mk.group(1)][0]
                txt = f"{mk.group(0)}: {notas[mk.group(1)][1]}"
            if not neg and wiki and (r.get("aj_fonte") or 0) < 0:
                neg = r["aj_fonte"]
                txt = f"ajustar_puntos {neg}"
            if not neg:
                continue
            base = pv * r["v"] + r["e"]
            pts = r.get("pts")
            fecha = pts is not None and (pts - base in (neg, neg + pos))
            sinal = pts is not None and not fecha and pts == -(base + neg)   # "-8" lido como 8
            onde = f"{'Wikipédia (es) ' + fonte[5:] if wiki else 'RSSSF ' + fonte}, linha {t.linha}"
            if not fecha and not sinal:
                log.append(f"punição sem conferir com a linha: {c} {neg} ({onde}: {r.get('v')}V {r.get('e')}E {pts} pts, "
                           f"marca «{txt}»): fora do ajuste")
                continue
            if sinal:
                log.append(f"punição: {c} {neg} ({onde}): os pontos da página são {-pts} (o sinal de menos se perdeu na leitura)")
            ordem = (0 if wiki else 1, t.linha)
            k = (t.fase or "", c)
            if k not in cand or ordem > cand[k][0]:
                cand[k] = (ordem, neg, f"{onde}: «{txt}»", (r.get("j") or 0, r["v"], r["e"], pts))
    por_clube: dict[str, dict[str, tuple[int, str]]] = defaultdict(dict)
    vistos: dict[str, set] = defaultdict(set)
    nums_fase: dict[tuple[str, str], tuple] = {}
    for (fase, c), (_, n, mot, nums) in sorted(cand.items(), key=lambda x: (x[0][0] == "", x[0][0])):
        if (nums, n) in vistos[c]:   # a mesma linha (mesmos números e a mesma marca) com outro nome de fase (chi-2 2009)
            continue
        vistos[c].add((nums, n))
        por_clube[c][fase] = (n, mot)
        nums_fase[(c, fase)] = nums
    # a tabela que contém os jogos de outra (a "Final" da arg-2 1995/96 soma o Apertura e o Clausura; a da 2ª fase da chi-2
    # 2009 leva a 1ª) e repete a punição dela não conta de novo
    for c, fs in por_clube.items():
        for f in sorted(fs, key=lambda f: -nums_fase[(c, f)][0]):
            j, v, e_, _ = nums_fase[(c, f)]
            dentro = [g for g in fs if g != f and nums_fase[(c, g)][0] < j and nums_fase[(c, g)][1] <= v and nums_fase[(c, g)][2] <= e_]
            if dentro and fs[f][0] == sum(fs[g][0] for g in dentro) or any(fs[f][0] == fs[g][0] for g in dentro):
                del fs[f]
    saida: dict[str, tuple[int, str]] = {}
    for c, fs in por_clube.items():
        if "" in fs and len(fs) > 1:
            outras = sum(n for f, (n, _) in fs.items() if f)
            if fs[""][0] == outras or any(fs[""][0] == n for f, (n, _) in fs.items() if f):
                fs = {f: x for f, x in fs.items() if f}   # a tabela do ano repete a punição de uma fase
        total = sum(n for n, _ in fs.values())
        mot = " + ".join(f"{(f + ': ') if f else ''}{m}" for f, (n, m) in sorted(fs.items()))
        saida[c] = (total, f"pontos tirados ({total}): {mot}")
    return saida, log


def da_edicao(e, p: dict, clube, clubes: set[str], pasta_dados, linhas=None, fim_padrao=None) -> dict[str, tuple[int, str]]:
    """punicoes() da edição de uma liga (a página da Wikipédia pela chave da edição, como no rebaixados_sul); o log vai para
    p["log_punicoes"], que o montar() junta ao log da edição."""
    from rebaixados_sul import arquivo_wiki
    aj, log = punicoes(p, e.pontos_vitoria, linhas, getattr(e, "trechos", None), fim_padrao, arquivo_wiki(pasta_dados, e),
                       clube, e.ano_inicio, clubes)
    p.setdefault("log_punicoes", []).extend(log)
    return {c: x for c, x in aj.items() if c in clubes}
