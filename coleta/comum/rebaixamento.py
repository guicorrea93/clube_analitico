"""Rebaixados de cada edição dos estaduais (revisão de 23/12/2026, item 2).

O pacote marcava como rebaixado só quem tinha a marca "Relegated" na linha da tabela (`rebaixados_rsssf` de cada pacote.py).
Isso perdia:
- a regra escrita no texto da página ("bottom 2 are relegated", "os dois últimos são rebaixados", "a pior equipe será
  rebaixada");
- os nomes escritos no texto ("Picos e Corisabbá rebaixados", "*** São Mateus relegated ***");
- o rebaixamento cancelado ("Relegation was cancelled", na própria página ou na do ano seguinte: "1996 Relegation was
  cancelled", es1997).

Aqui, para cada edição:
1. rebaixamento cancelado: ninguém cai (nem os da marca "Relegated");
2. marcas "Relegated" e nomes escritos no texto: caem, mesmo que joguem o ano seguinte (fica como a página);
3. regra "os N últimos": caem os N últimos da classificação final, mas só os que não jogam a 1ª divisão no ano seguinte
   (sem o ano seguinte, todos os N), e só quando as marcas e os nomes não chegam a N. Regra por grupo ("os dois piores
   de cada grupo"): os N últimos de cada grupo da 1ª fase, pelas tabelas publicadas; sem elas, vai para o log.

Uso no pacote.py de cada estado: `rebaixamento.calcular(edicoes, texto_de, marcas_de, nome, log)` antes do laço das
edições; `rebaixados_rsssf(e)` passa a devolver `e["_rebaixados"]`.
"""
from __future__ import annotations

import difflib
import re
import unicodedata

NUMEROS = {"um": 1, "uma": 1, "one": 1, "dois": 2, "duas": 2, "two": 2, "três": 3, "tres": 3, "three": 3, "quatro": 4,
           "four": 4, "cinco": 5, "five": 5}
_N = r"(\d|um|uma|one|dois|duas|two|três|tres|three|quatro|four|cinco|five)"
REGRAS = [
    re.compile(r"(?i)\bbottom\s+" + _N + r"?\s*(?:clubs?|teams?|sides?)?\s*(?:are|is|will be|were|was)\s+relegated"),
    re.compile(r"(?i)\bthe\s+last\s+" + _N + r"\s*(?:clubs?|teams?|placed)?\s*(?:are|will be|were)\s+relegated"),
    re.compile(r"(?i)\b(?:os|as)\s+" + _N + r"\s+(?:últim[oa]s|piores)\b[^.\n]{0,60}?\brebaixad"),
    re.compile(r"(?i)\b(?:a|o)\s+(?:pior|últim[oa])\s+(?:equipe|time|clube|colocad[oa])\b[^.\n]{0,60}?\brebaixad"),
]
DESISTIU = re.compile(r"(?i)\bquit\b|desisti|withdr[ae]w|abandon")
OUTRO_GRUPO = re.compile(r"(?i)[ \t]+(?:para|to)[ \t]+(?:o[ \t]+|the[ \t]+)?(?:grupo|group)\b")
POR_GRUPO = re.compile(r"(?i)de cada grupo|in each group|por grupo|of each group")
CANCELADO = re.compile(r"(?i)relegations?\s+(?:was|were)\s+cancell?ed|rebaixamentos?\s+(?:foi|foram)\s+cancelad|"
                       r"não\s+houve\s+rebaixamento|there\s+(?:was|were)\s+no\s+relegations?")
# sem quebra de linha no meio ("Amapá 2026\n\nMacapá e Cristal foram rebaixados" é só "Macapá e Cristal")
# e um só jeito de partir os espaços (com "\s+...\s*" a busca ficava lenta nas páginas grandes, como as do Gaúcho)
NOME_REB = r"[A-ZÀ-Ý][\wÀ-ú.'/-]*(?:[ \t](?:(?:de|do|da|dos|das)[ \t])?[A-ZÀ-Ý0-9][\wÀ-ú.'/-]*){0,4}"
NOMES = [
    re.compile(r"(?m)^\W*(" + NOME_REB + r"(?:[ \t]+(?:and|e|&)[ \t]+" + NOME_REB + r")?)[ \t]+(?:(?:are|is|were|was)[ \t]+)?"
               r"relegated\W*$"),
    re.compile(r"(" + NOME_REB + r"(?:[ \t]*,[ \t]*" + NOME_REB + r")*(?:[ \t]+(?:e|and|&)[ \t]+" + NOME_REB + r")?)[ \t]+"
               r"(?:(?:foram|foi)[ \t]+)?rebaixad[oa]s?\b"),
]


def _k(n: str) -> str:
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    n = re.sub(r"[^a-z0-9]+", " ", n).strip()
    n = re.sub(r"^(?:o|a|os|as|the)\s+", "", n)   # "O Picos foi rebaixado"
    return re.sub(r"^(?:ec|sc|ac|fc|ad|aa|se|ge|cr|ca|sport|clube|club)\s+", "", n)


def _numero(x: str | None) -> int:
    if not x:
        return 1
    return int(x) if x.isdigit() else NUMEROS.get(x.lower(), 1)


def _casar(txt: str, nomes_clube: dict[str, set[str]]) -> str | None:
    """Nome escrito no texto -> id do clube da edição (pelos nomes da página e de exibição)."""
    k = _k(txt)
    if not k:
        return None
    melhor, nota = None, 0.0
    for cid, nomes in nomes_clube.items():
        for n in nomes:
            kn = _k(n)
            if not kn:
                continue
            r = 1.0 if kn == k else 0.9 if (kn.startswith(k) or k.startswith(kn)) and min(len(k), len(kn)) >= 4 else \
                difflib.SequenceMatcher(None, k, kn).ratio()
            if r > nota:
                melhor, nota = cid, r
    return melhor if nota >= 0.85 else None


def _clubes(e: dict) -> set[str]:
    return {x for p in e["partidas"] for x in (p.mandante, p.visitante)} | {f["clube"] for f in e.get("final", [])}


def _grupos_1a_fase(e: dict) -> dict[str, list[str]]:
    """Grupo -> clubes na ordem da tabela publicada, só os grupos da 1ª fase (a fase da 1ª tabela com grupo). Sem tabela
    publicada com grupo: os grupos da 1ª fase pelos jogos, na ordem da classificação final (quem cai na 1ª fase fica
    nela pelos pontos dessa fase)."""
    tabs = [(tb, nome_id) for tb, _l, nome_id in e.get("tabs", []) if tb.grupo]
    if not tabs:
        jogos = sorted((p for p in e["partidas"] if p.grupo), key=lambda p: p.data or "9999")
        if not jogos:
            return {}
        fase, saida = jogos[0].fase, {}
        for p in jogos:
            if p.fase == fase:
                for c in (p.mandante, p.visitante):
                    saida.setdefault(p.grupo, set()).add(c)
        ordem = {f["clube"]: i for i, f in enumerate(e.get("final", []))}
        if any(c not in ordem for g in saida.values() for c in g):
            return {}
        return {g: sorted(cs, key=ordem.get) for g, cs in saida.items()}
    fase = tabs[0][0].fase
    saida: dict[str, list[str]] = {}
    for tb, nome_id in tabs:
        if tb.fase != fase or tb.grupo in saida:   # a mesma tabela pode vir duas vezes na página
            continue
        ids = [nome_id.get(r["nome"]) for r in tb.linhas]
        if None in ids:
            return {}
        saida[tb.grupo] = ids
    return saida


def calcular(edicoes: dict, texto_de, marcas_de, nome, log: list[str], mesmo_jogando: frozenset = frozenset()) -> None:
    """mesmo_jogando: temporadas em que a regra "os N últimos" vale também para quem joga a edição seguinte (a revisão
    pediu, pela página: Acreano 2018 e 2019, BRAC1-004)."""
    temporadas = list(edicoes)
    textos: dict = {}

    def _texto(t) -> str:   # cada página lida uma vez só
        if t not in textos:
            try:
                textos[t] = texto_de(t) or ""
            except Exception:
                textos[t] = ""
        return textos[t]

    for i, t in enumerate(temporadas):
        e = edicoes[t]
        marcas = set(marcas_de(e))
        txt = _texto(t)
        seguinte = edicoes[temporadas[i + 1]] if i + 1 < len(temporadas) else None
        txt_seg = _texto(temporadas[i + 1]) if seguinte is not None else ""
        ano = str(t)[:4]
        # o cancelamento de um clube que desistiu ("Moto Clube quit the League and was relegated; the relegation was
        # cancelled", ro2013) não cancela o rebaixamento da edição
        cancelado = [m for m in CANCELADO.finditer(txt)
                     if not DESISTIU.search(txt[txt.rfind("\n", 0, m.start()) + 1:m.end()])]
        if cancelado or re.search(rf"(?i)\b{ano}\s+relegations?\s+(?:was|were)\s+cancell?ed", txt_seg):
            if marcas:
                log.append(f"{t}: rebaixamento cancelado (página da RSSSF): ninguém cai (as marcas \"Relegated\" de "
                           f"{', '.join(sorted(nome(c) for c in marcas))} saem)")
            e["_rebaixados"] = set()
            e["_rebaixamento_cancelado"] = True
            continue
        nomes_clube: dict[str, set[str]] = {}
        for n, cid in e.get("mapa", {}).items():
            nomes_clube.setdefault(cid, set()).add(n[0] if isinstance(n, tuple) else n)
        for cid in _clubes(e):
            nomes_clube.setdefault(cid, set()).add(nome(cid))
        explicitos = set()
        for pad in NOMES:
            for m in pad.finditer(txt):
                if OUTRO_GRUPO.match(txt, m.end()):   # "rebaixados para o Grupo B de 1995": a 1ª divisão em dois grupos
                    log.append(f"{t}: \"{m[0][:60]}\" na página é troca de grupo da 1ª divisão: não marcado")
                    continue
                for parte in re.split(r"\s*(?:,|\band\b|\be\b|&)\s*", m[1]):
                    cid = _casar(parte, nomes_clube)
                    if cid:
                        explicitos.add(cid)
        regra, regra_grupo = set(), set()
        final = [f for f in e.get("final", []) if f["clube"] != e.get("campeao")]
        for pad in REGRAS:
            for m in pad.finditer(txt):
                # a frase da regra, do ponto (ou parêntese, ou linha) de antes até o de depois
                ini = max(txt.rfind(x, 0, m.start()) for x in (".", "\n", "(", ";")) + 1
                fim = min([j for j in (txt.find(x, m.end()) for x in (".", "\n", ")", ";")) if j >= 0] or [len(txt)])
                n_cai = _numero(m.group(1) if m.groups() else None)
                if POR_GRUPO.search(txt[ini:fim]):
                    # os N últimos de cada grupo da 1ª fase, pelas tabelas publicadas dos grupos
                    grupos = _grupos_1a_fase(e)
                    if not grupos or any(n_cai >= len(g) for g in grupos.values()):
                        log.append(f"{t}: regra de rebaixamento por grupo na página (\"{m[0][:60]}\"), sem as tabelas "
                                   f"dos grupos: não aplicada")
                        continue
                    if len(marcas | explicitos) >= n_cai * len(grupos):
                        continue
                    candidatos = [c for g in grupos.values() for c in g[-n_cai:]]
                    destino = regra_grupo
                else:
                    if not final or n_cai >= len(final):
                        continue
                    if len(marcas | explicitos) >= n_cai:   # a página já diz quem caiu
                        continue
                    candidatos = [f["clube"] for f in final[-n_cai:]]
                    if re.search(r"(?i)\bno geral\b|\boverall\b|classifica[çc][ãa]o geral|somando", txt[ini:fim]):
                        # "Os 2 últimos no geral são rebaixados" (SC 2016, RC5-281): os de menos pontos na soma, não os
                        # últimos da classificação final, que vai pela fase alcançada e punha o Avaí em último
                        ordem_pts = sorted(final, key=lambda f: (f.get("pts") or 0, (f.get("gp") or 0) - (f.get("gc") or 0)))
                        candidatos = [f["clube"] for f in ordem_pts[:n_cai]]
                    destino = regra
                prox = _clubes(seguinte) if seguinte is not None else None
                for c in candidatos:
                    if prox is not None and c in prox and str(t) not in mesmo_jogando:
                        log.append(f"{t}: \"{m[0][:50]}\" na página, mas {nome(c)} joga a edição seguinte: não marcado")
                    else:
                        destino.add(c)
        if explicitos - marcas:
            log.append(f"{t}: rebaixados pelo nome escrito no texto da página: "
                       f"{', '.join(sorted(nome(c) for c in explicitos - marcas))}")
        if regra - marcas - explicitos:
            log.append(f"{t}: rebaixados pela regra escrita na página (os últimos da classificação final): "
                       f"{', '.join(sorted(nome(c) for c in regra - marcas - explicitos))}")
        if regra_grupo - marcas - explicitos - regra:
            log.append(f"{t}: rebaixados pela regra por grupo escrita na página (os últimos de cada grupo da 1ª fase): "
                       f"{', '.join(sorted(nome(c) for c in regra_grupo - marcas - explicitos - regra))}")
        e["_rebaixados"] = marcas | explicitos | regra | regra_grupo
