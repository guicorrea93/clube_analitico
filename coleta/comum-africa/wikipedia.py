"""Wikitexto de páginas da Wikipédia (API), com espera e tratamento do 429 (copiado de serie_b/wikipedia.py).

Uso como biblioteca: wikitexto("pt", "Título") -> str | None
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request

UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}


def wikitexto(lingua: str, titulo: str, espera: float = 3.0) -> str | None:
    q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                                "titles": titulo, "redirects": 1, "format": "json", "formatversion": 2})
    for tentativa in range(6):   # a Wikipédia limita o ritmo (429): espera e tenta de novo
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://{lingua}.wikipedia.org/w/api.php?{q}", headers=UA), timeout=40) as r:
                pag = json.loads(r.read())["query"]["pages"][0]
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 5:
                raise
            time.sleep(max(int(e.headers.get("Retry-After") or 0), 30 * (tentativa + 1)))
    time.sleep(espera)
    if pag.get("missing"):
        return None
    return pag["revisions"][0]["slots"]["main"]["content"]


# ------------------------------------------------------------------------------------------ lista de campeões (2ª fonte)

def _limpa_celula(c: str) -> str:
    """Texto de uma célula de tabela: sem referências, predefinições, atributos, links ("[[A|B]]" -> "B"), negrito e a
    contagem de títulos ("(3)", "<sup>4</sup>")."""
    import re
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"<sup>.*?</sup>|<br\s*/?>", " ", c, flags=re.S)
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*\"[^\"]*\"\s*)+\|", "", c)          # rowspan="3" | ...
    for _ in range(3):
        c = re.sub(r"\{\{(?:flagicon|flag|nowrap|sort|sortname)[^{}]*\}\}", "", c, flags=re.I)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"'{2,}", "", c)
    c = re.sub(r"<[^>]+>", "", c)
    c = re.sub(r"\s*\(\d+\)\s*$", "", c.strip())
    return re.sub(r"\s+", " ", c).strip(" *†‡")


def lista_campeoes(texto: str, secao: str | None = None) -> list[tuple[str, str, str]]:
    """[(rótulo da temporada, campeão, vice)] das tabelas do artigo que têm coluna de temporada e de campeão (o vice,
    quando há coluna); secao: regex do título da seção da lista. Trata o rowspan (o mesmo campeão em várias linhas) e
    cabeçalho com "!" ou "|". Rótulo como na Wikipédia ("1965", "2012–13"); campeão "" quando a célula diz que não
    houve ("Not held", "Abandoned")."""
    import re
    if secao:   # só a seção da lista ("== Champions =="), até o próximo título do mesmo nível ou acima
        m = re.search(r"\n(=+)\s*" + secao + r"[^\n]*?\1[ \t]*\n", texto, re.I)
        if not m:
            return []
        fim = re.search(r"\n={1,%d}[^=\n][^\n]*\n" % len(m.group(1)), texto[m.end():])
        texto = texto[m.end(): m.end() + fim.start()] if fim else texto[m.end():]
    saida: list[tuple[str, str, str]] = []
    for tab in re.findall(r"\{\|.*?\n\|\}", texto, flags=re.S):
        linhas = re.split(r"\n\|-[^\n]*", tab)
        cab, corpo = None, []
        for ln in linhas:
            celulas = []
            for x in ln.split("\n"):
                x = x.strip()
                if x.startswith(("{|", "|+")) or not x.startswith(("|", "!")):
                    continue
                sep = "!!" if x.startswith("!") else "||"
                celulas += [(x[0], y) for y in x[1:].split(sep)]
            if not celulas:
                continue
            # cabeçalho com "!" ou, na fr, com "|" e o texto em negrito ("| '''Année''' || '''Champion'''": eth-1, cta-1)
            negrito = all(re.fullmatch(r"\s*(?:[^|']*\|)?\s*'''[^']+'''\s*", y) for _, y in celulas)
            if cab is None and (all(t == "!" for t, _ in celulas) or negrito):
                cab = [_limpa_celula(y).lower() for _, y in celulas]
                continue
            corpo.append([y for _, y in celulas])
        if not cab:
            continue
        def col(rx):
            return next((k for k, h in enumerate(cab) if re.search(rx, h)), None)
        ct = col(r"season|year|saison|temporada|ano|ann[ée]e|édition|years")
        cc = col(r"champion|winner|vainqueur|campe|champ")
        if cc is None:
            cc = col(r"^(club|team|équipe|clube)$")
        cv = col(r"runner|second|vice|finaliste|deuxième|2nd")
        if ct is None or cc is None:
            continue
        span: dict[int, list] = {}
        for cels in corpo:
            # células que vêm do rowspan da linha de cima entram na posição delas
            cheia, k = [], 0
            for pos in range(len(cab)):
                if pos in span and span[pos][1] > 0:
                    cheia.append(span[pos][0])
                    span[pos][1] -= 1
                elif k < len(cels):
                    bruto = cels[k]
                    k += 1
                    m = re.search(r'rowspan\s*=\s*"?(\d+)', bruto.split("|")[0] if "|" in bruto else "")
                    if m:
                        span[pos] = [bruto, int(m.group(1)) - 1]
                    cheia.append(bruto)
                else:
                    cheia.append("")
            rot = _limpa_celula(cheia[ct])
            if not re.fullmatch(r"\d{4}(\s*[–\-/]\s*\d{2,4})?", rot):
                continue
            camp = _limpa_celula(cheia[cc]).lstrip("| ")
            if re.match(r"^(\d+|align)", camp):   # tabela de títulos por clube: a coluna é a contagem
                continue
            if re.match(r"(not |no |non |pas |—|-$)", camp, re.I) or \
                    re.search(r"abandon|cancel|annul|\bvoid\b|unfinished|suspend|interromp|not (held|finished|played)", camp, re.I):
                camp = ""
            vice = _limpa_celula(cheia[cv]) if cv is not None and cv < len(cheia) else ""
            saida.append((rot, camp, vice))
    return saida


def rotulo_padrao(rot: str) -> str:
    """Rótulo da Wikipédia no formato do pacote: "2012–13" -> "2012/13", "1999–2000" -> "1999/00", "1965" -> "1965"."""
    import re
    m = re.match(r"^(\d{4})\s*[–\-/]\s*(\d{2,4})", rot)
    if m:
        return f"{m.group(1)}/{m.group(2)[-2:]}"
    return rot[:4]


def casar_temporadas(lista: list[tuple[str, str, str]], temporadas: list[str],
                     fixo: dict[str, str] | None = None) -> dict[str, tuple[str, str]]:
    """Temporada do pacote -> (campeão, vice) da lista da Wikipédia. O rótulo da Wikipédia vai para a primeira temporada
    livre entre: a fixada em `fixo`; o mesmo rótulo ("2012–13" = "2012/13"); para um ano só ("1970"), a temporada que
    termina nele ("1969/70") e a que começa nele ("1970/71"); para duas metades ("2001–02"), o ano do fim ("2002") e o do
    começo. Rótulo sem temporada livre fica de fora (edição fora do escopo)."""
    import re
    ts = set(temporadas)
    saida: dict[str, tuple[str, str]] = {}
    for rot, camp, vice in lista:
        cands = [fixo[rot]] if fixo and rot in fixo else []
        p = rotulo_padrao(rot)
        cands.append(p)
        if re.fullmatch(r"\d{4}", p):
            y = int(p)
            cands += [f"{y - 1}/{y % 100:02d}", f"{y}/{(y + 1) % 100:02d}"]
        else:
            a = int(p[:4])
            cands += [str(a + 1), str(a)]
        alvo = next((c for c in cands if c in ts and c not in saida), None)
        if alvo:
            saida[alvo] = (camp, vice)
    return saida
