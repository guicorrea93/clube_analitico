"""Rebaixados de cada edição das ligas da coleta América do Sul (parecer da revisão de 23/12/2026, item 1: VEN3-003,
CHI2-008, CHI3-006, VEN2-004, PAR2-002, ARG3-002, PER2-013, PER3-004), comum às 2ªs e 3ªs divisões.

Duas fontes, conferidas entre si:
- Wikipédia em espanhol (data/coleta/<slug>/wikipedia/es_<chave>.txt): o campo "descendidos" da ficha da página da
  temporada (o rebaixados_wiki() da par-2 e da par-3, generalizado); com `abaixo` (a divisão de baixo, regex), também as
  tabelas "Descendidos a la <divisão de baixo>" e as listas "Descienden a la <divisão de baixo>:" da página da temporada
  SEGUINTE (quem caiu na anterior; Venezuela) e as frases "* X y Y descienden a la <divisão de baixo>" da própria página.
  Listas já prontas de cada liga (rebaixados_es da arg-2, REBAIXADOS_ES da arg-3) entram como esta fonte (`listas`).
- RSSSF (o trecho da edição nas páginas anuais): as linhas "Relegated: A, B" / "Relegation: A and B" / "RELEGATED:" com os
  nomes nas linhas de baixo; as linhas "-." sem posição com "Relegated" (PER2-013, PER3-004); a regra escrita no texto
  ("Deportivo Zúñiga is relegated to ...", "A, B relegated"); e a nota "Relegated" das tabelas publicadas
  (ordem_final.notas_rebaixamento). "Relegation Playoff", "to Relegation Group" e afins não são queda.

Decisão (nada escolhido calado; cada divergência vai para o log da edição, no relatório da liga):
- marcado: o que uma fonte ou as duas dão e não joga a mesma liga na edição seguinte;
- não marcado (lista `fora`): o que as fontes dão mas joga a edição seguinte da mesma liga (ficou por decisão da federação,
  vaga comprada, liga ampliada, ou a nota era de outra divisão: o clube da 1ª que caiu para esta);
- sem edição seguinte com clubes (a última, ou a seguinte sem jogos): vale o que as fontes dão;
- onde as duas fontes têm a informação e discordam, a edição ganha a linha "rebaixados: RSSSF x Wikipédia ...".
`nao_marcar` ({temporada: {clube: motivo}}) guarda as decisões tomadas à mão (clube desfiliado antes do fim, por exemplo).

Uso: res = calcular(eds, clube, PASTA_DADOS, linhas, fim_padrao, abaixo=r"Tercera"); REBAIXADOS.update(res.marcar);
REBAIXADOS_FORA.update(res.fora). `eds` são os dicionários do montar() de cada liga ("e", "p", "final", "log").
"""
from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import ordem_final

# ------------------------------------------------------------------------------------------------ Wikipédia


def _links(s: str) -> list[tuple[str, str]]:
    """[(texto exibido, artigo)] dos links de um trecho de wikitexto, sem escudos e bandeiras; texto sem link vira um item."""
    s = re.sub(r"\[\[(?:Archivo|File|Imagen):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]", " ", s, flags=re.I)
    s = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->", " ", s, flags=re.S | re.I)
    s = re.sub(r"\{\{\s*(?:bandera|band|flagicon|bandera2)\|[^{}]*\}\}|\{\{(?:increase|decrease|sube|baja)[^{}]*\}\}", " ", s, flags=re.I)
    saida = []
    for m in re.finditer(r"\[\[([^\]|]*)(?:\|([^\]]*))?\]\]", s):
        alvo = m.group(1).strip()
        saida.append(((m.group(2) or alvo).strip(), alvo))
    if not saida:
        txt = re.sub(r"\{\{[^{}]*\}\}|<[^>]+>|'''?", " ", s)
        for parte in re.split(r"\s*(?:,|;|\by\b|\s{2,})\s*", txt):
            parte = re.sub(r"\s+", " ", parte).strip(" .-*")
            if parte and re.search(r"[A-Za-zÀ-ÿ]{3}", parte):
                saida.append((parte, ""))
    return saida


def ficha(texto: str) -> list[tuple[str, str]] | None:
    """Itens do campo "descendidos" da ficha; None sem o campo ou com ele vazio ("No hubo" = lista vazia)."""
    m = re.search(r"^\|[ \t]*(?:descendidos?|descenso|descienden)[ \t]*=[ \t]*(.*)$", texto, re.I | re.M)
    if not m:
        return None
    valor = m.group(1)
    # o valor pode seguir nas linhas de baixo (até o próximo campo "|x =", o fim da ficha ou a linha em branco); a ficha
    # que fecha na mesma linha ("...]]}}", chi-2 2017 Transición) não segue
    if valor.count("{{") < valor.count("}}"):
        valor = valor[:valor.rfind("}}")]
    else:
        resto = texto[m.end():].split("\n")
        for l in resto[1:6]:
            if not l.strip() or re.match(r"^\s*(\||\}\})", l):
                break
            valor += " " + l
    if re.search(r"no\s+hubo|ninguno|sin descens", valor, re.I):
        return []
    itens = []
    for parte in re.split(r"<br\s*/?>|\n", valor, flags=re.I):
        itens += _links(parte)
    return itens or None


def secoes_seguinte(texto: str, abaixo: str) -> list[tuple[str, str]] | None:
    """Na página da temporada SEGUINTE: as tabelas "[[Archivo:Red Arrow Down...|Descendidos]] a la <abaixo>" e as listas
    "Descienden a la <abaixo>:" (quem caiu na temporada anterior). None quando não há nenhuma."""
    achou = False
    itens: list[tuple[str, str]] = []
    for h in re.finditer(r"^.*(?:Red Arrow Down|Descendidos\]?\]?\s+(?:a|de)\s+la|Descienden a la).*$", texto, re.M | re.I):
        cab = h.group(0)
        if not re.search(abaixo, cab, re.I) or re.search(r"descendidos\]*\s+de\s+la", cab, re.I):
            continue   # "Descendidos de la Primera División" = os que caíram para esta liga
        achou = True
        corpo = texto[h.end():]
        if re.search(r"Descienden a la", cab, re.I) and not cab.lstrip().startswith(("!", "|")):   # lista com marcadores
            for l in corpo.split("\n")[1:25]:
                if l.strip().startswith("*"):
                    itens += _links(l)[:1]
                elif l.strip() and itens:
                    break
                elif l.strip() and not l.strip().startswith("*"):
                    break
        else:   # tabela: as células com link até o "|}"
            fim = corpo.find("|}")
            for l in corpo[:fim if fim >= 0 else 3000].split("\n"):
                if re.match(r"^\s*\|(?!-|\})", l) and "[[" in l:
                    itens += _links(l)[:1]
    return itens if achou else None


def frases(texto: str, abaixo: str) -> list[tuple[str, str]]:
    """"* [[X]] y [[Y]] descienden a la [[Tercera División]]" (ven-2 2014/15): os clubes antes do verbo."""
    itens = []
    for m in re.finditer(r"^\*\s*(.*?)\s+descienden?\s+a\s+la\s+(.*)$", texto, re.M | re.I):
        if re.search(abaixo, m.group(2), re.I):
            itens += _links(m.group(1))
    return itens


# ------------------------------------------------------------------------------------------------ RSSSF

_NAO_QUEDA = r"(?:play[- ]?offs?|pool|group|stage|liguilla|round|table|tournament|series|final|matche?s?|zone|league|promotion|average|system|torneo|cup)"
_REL_LINHA = re.compile(rf"^\s*(?:the\s+)?(?:relegated|relegation|descendidos?|descienden)(?!\s+{_NAO_QUEDA}\b)(?:\s+to\s+[^:]{{1,50}})?\s*:\s*(?P<resto>.*)$", re.I)
_TEXTO = re.compile(r"^\s*(?P<nomes>[A-Z][^:\[\]]{2,160}?)\s+(?:(?:is|are|was|were|also|get|gets|got)\s+)*relegated\b(?!\s+(?:to\s+the\s+)?(?:relegation|play))", re.I)
_SEM_POS = re.compile(r"^\s*-\s*\.\s*(?P<resto>\S.*)$")
_QUEDA = re.compile(r"\brelegated\b", re.I)
_NAO = re.compile(r"relegation\s+(?:play|group|pool|stage|liguilla|tournament|round|zone)|to\s+relegation|relegated\s+to\s+relegation|annul|revoked|reinstated|not\s+relegated|avoided", re.I)


def _nomes_lista(s: str) -> list[str]:
    if re.match(r"(?i)\s*(?:none|no\s+(?:one|teams?|clubs?)|nobody)\b", s):   # "Relegated: None, as league was increased"
        return []
    s = re.sub(r"\[[^\]]*\]|\{[^}]*\}|\([^)]*\)|\([^)]*$", " ", s)   # notas e a cidade ("Colchagua (San Fernando)")
    s = re.sub(r"\s+(?:to|into)\s+(?:the\s+)?(?:Tercera|Segunda|Third|Fourth|Second|Lima|Liga|amateur|regional|division|level|categor).*$", "", s, flags=re.I)
    s = re.sub(r"\(\s*(?:withdrew|retired|excluded|expelled|desafiliad|disaffil)[^)]*\)", " ", s, flags=re.I)
    partes = re.split(r"\s*(?:,|;|\band\b|\by\b|&|/)\s*", s)
    saida = []
    for p in partes:
        p = re.sub(r"^\s*\d{1,2}\s*[.)]\s*", "", p).strip(" .:-*")
        p = re.sub(r"\s+", " ", p)
        if p and re.search(r"[A-Za-zÀ-ÿ]{2}", p) and not re.fullmatch(r"(?i)none|nobody|no one|ninguno|nadie|-", p):
            saida.append(p)
    return saida


_LIGA = {"de", "del", "la", "las", "los", "el", "y", "and", "of", "da", "do", "e", "&"}


def _parece_nomes(s: str) -> bool:
    """O começo de uma frase "A, B and C relegated" é uma lista de clubes: palavras com maiúscula (ou siglas, números de
    nome, conectivos), sem " - " (o fim de outra frase, copaperu08) e começando por maiúscula (o "automatically
    disqualified and relegated" de peru2025 é a 2ª linha de uma nota)."""
    s = re.sub(r"\([^)]*\)", " ", s).strip()
    if not s or not s[0].isupper() or " - " in s:
        return False
    for w in re.split(r"[\s,;/]+", s):
        w = w.strip(".'\"")
        if not w or w.lower() in _LIGA or w[0].isupper() or w[0].isdigit():
            continue
        return False
    return True


def linhas_rsssf(ls, ini: int, fim: int) -> tuple[list[tuple[int, str]], bool]:
    """[(linha, nome como está)] dos rebaixados escritos no trecho [ini, fim) (e nas 8 linhas depois dele, só as linhas
    "Relegated:"); o booleano diz se o trecho fala de rebaixamento ("Relegated: none" conta)."""
    import rsssf_sul
    saida: list[tuple[int, str]] = []
    falou = False
    n = len(ls)
    k = ini
    while k < min(n, fim + 8):
        l = ls[k]
        depois = k >= fim
        m = _REL_LINHA.match(l)
        if m and not re.search(r"\d\s*[-:]\s*\d", m.group("resto") or ""):
            falou = True
            resto = (m.group("resto") or "").strip()
            if resto:
                # a lista segue nas linhas de baixo, recuadas ("Relegated: A (X), B (San" / "     Fernando) and C")
                j = k + 1
                while j < n and j <= k + 4 and ls[j].strip() and (re.match(r"^\s{3,}\S", ls[j]) or resto.rstrip().endswith((",", " and", " y"))) \
                        and not rsssf_sul._jogo(ls[j]) and not rsssf_sul.linha_tabela(ls[j]):
                    resto += " " + ls[j].strip()
                    j += 1
                saida += [(k, x) for x in _nomes_lista(resto)]
            else:   # "RELEGATED:" e os nomes nas linhas de baixo, um por linha, até a linha em branco
                j = k + 1
                while j < n and j <= k + 8 and ls[j].strip() and not rsssf_sul._jogo(ls[j]):
                    saida += [(j, x) for x in _nomes_lista(ls[j])]
                    j += 1
            k += 1
            continue
        if depois:
            k += 1
            continue
        if (ms := _SEM_POS.match(l)) and _QUEDA.search(l) and not _NAO.search(l):
            r = rsssf_sul.linha_tabela(" 99. " + ms.group("resto"))
            nome = r["nome"] if r else re.split(r"\s{2,}|\s\d", ms.group("resto").strip())[0]
            saida.append((k, nome))
            falou = True
        elif (mt := _TEXTO.match(l)) and not _NAO.search(l) and not rsssf_sul.linha_tabela(l) and _parece_nomes(mt.group("nomes")) \
                and (k == 0 or not ls[k - 1].strip() or ls[k - 1].rstrip().endswith((".", ":", ";", "]"))) and \
                not re.search(r"\d{1,2}\s*-\s*\d{1,2}", mt.group("nomes")) and \
                not re.match(r"(?i)\s*(?:the\s+)?(?:bottom|last|top|\d|teams?|clubs?|both|two|three|four|five|winners?|losers?|champions?)\b", mt.group("nomes")):
            saida += [(k, x) for x in _nomes_lista(mt.group("nomes"))]
            falou = True
        k += 1
    return saida, falou


# ------------------------------------------------------------------------------------------------ decisão


@dataclass
class Resultado:
    marcar: dict[str, set[str]] = field(default_factory=dict)
    fora: dict[str, set[str]] = field(default_factory=dict)
    divergencias: list[str] = field(default_factory=list)


def _chave_wiki(e) -> list[str]:
    cands = [getattr(e, "chave_wiki", "") or "", getattr(e, "wiki", None) or "", e.temporada.replace("/", "-"),
             e.temporada.replace("/", "-").replace(" ", "-"), e.temporada.replace(" ", "_")]
    return [c for c in cands if isinstance(c, str) and c]


def arquivo_wiki(pasta: Path, e) -> Path | None:
    for c in _chave_wiki(e):
        arq = pasta / "wikipedia" / f"es_{c}.txt"
        if arq.exists():
            return arq
    return None


def _resolve(clube, nome: str, alvo: str, ano: int, da_edicao: set[str]) -> str | None:
    tentativas = [nome, alvo, re.sub(r"\s*\([^)]*\)\s*$", "", alvo or ""), re.sub(r"\s*\([^)]*\)\s*$", "", nome)]
    achados = []
    for t in tentativas:
        if not t:
            continue
        try:
            c = clube(t, ano)
        except Exception:   # noqa: BLE001 (regra de clube que não aceita o texto)
            c = None
        if c:
            if c in da_edicao:
                return c
            achados.append(c)
    return achados[0] if achados else None


def _fases_regulares(jogos: list[dict], mata=None) -> set[str]:
    """Fases da fase regular de uma edição (RC5-417, revisão de 29/12/2026): as que não são desempate (ordem_final.
    eh_desempate) nem mata-mata. Com `mata` (o da liga: a arg-2 passa o seu MATA), é mata-mata o que ele diz; sem ele, pela
    estrutura dos jogos: a fase sem nome ("", a liga do ano) ou de pontos corridos (ordem_final.de_pontos_corridos: grupos
    de 3 ou mais, quase todos os confrontos jogados). Reducido, repescagem e promoção (confrontos soltos) ficam de fora."""
    por_fase: dict[str, list[dict]] = {}
    for g in jogos:
        por_fase.setdefault(g["fase"], []).append(g)
    regs = set()
    for f, js in por_fase.items():
        if ordem_final.eh_desempate(f):
            continue
        if (not mata(f)) if mata is not None else (f == "" or ordem_final.de_pontos_corridos(js)):
            regs.add(f)
    return regs


def calcular(eds: list[dict], clube, pasta_dados: Path, linhas=None, fim_padrao=None, abaixo=None,
             listas: dict[str, set[str]] | None = None, nao_marcar: dict[str, dict[str, str]] | None = None,
             usar_wiki: bool = True, mata=None) -> Resultado:
    """mata: o mata-mata da liga (opcional), para o filtro da edição seguinte (_fases_regulares)."""
    res = Resultado()
    listas = listas or {}
    nao_marcar = nao_marcar or {}
    clubes_ed = [{r["clube"] for r in d["final"] if r.get("clube")} for d in eds]
    for i, d in enumerate(eds):
        e = d["e"]
        t = e.temporada
        cl = clubes_ed[i]
        if not cl:
            continue
        # edição seguinte da mesma liga: a primeira de ano seguinte, se tem clubes e é do ano logo depois (chi-2 1992 sem
        # jogos: o Ñublense caiu em 1991, subiu em 1992 e joga a de 1993; aí não dá para conferir)
        j = next((j for j in range(i + 1, len(eds)) if eds[j]["e"].ano_inicio > e.ano_inicio), None)
        prox = clubes_ed[j] if j is not None and clubes_ed[j] and \
            eds[j]["e"].ano_inicio <= max(e.ano_inicio, getattr(e, "ano_fim", e.ano_inicio) or e.ano_inicio) + 1 else None
        j_prox = j   # (o j de baixo, da Wikipédia, é outro)
        ab = abaixo(e) if callable(abaixo) else abaixo   # a divisão de baixo pode mudar com a época (ven-3)
        # --- Wikipédia
        wiki: dict[str, str] = {}   # clube -> origem
        wiki_info = False
        nao_rec: list[str] = []
        if t in listas:
            wiki_info = True
            for c in listas[t]:
                wiki[c] = "lista da Wikipédia (es)"
        if usar_wiki:
            arq = arquivo_wiki(pasta_dados, e)
            itens: list[tuple[str, str, str]] = []
            if arq:
                tx = arq.read_text(encoding="utf-8")
                f = ficha(tx)
                if f is not None:
                    wiki_info = True
                    itens += [(a, b, f"ficha da Wikipédia (es_{arq.stem[3:]})") for a, b in f]
                if ab:
                    itens += [(a, b, f"Wikipédia (es_{arq.stem[3:]}, \"descienden\")") for a, b in frases(tx, ab)]
            if ab:
                for j in range(i + 1, min(i + 4, len(eds))):
                    if eds[j]["e"].ano_inicio > e.ano_inicio:
                        arq2 = arquivo_wiki(pasta_dados, eds[j]["e"])
                        if arq2:
                            s = secoes_seguinte(arq2.read_text(encoding="utf-8"), ab)
                            if s is not None:
                                wiki_info = True
                                itens += [(a, b, f"Wikipédia da temporada seguinte (es_{arq2.stem[3:]}, descendidos)") for a, b in s]
                        break
            if itens:
                wiki_info = True
            for a, b, origem in itens:
                c = _resolve(clube, a, b, e.ano_inicio, cl)
                if c in cl:
                    wiki.setdefault(c, origem)
                else:
                    nao_rec.append(f"{a}" + (f" ({c}, fora da edição)" if c else ""))
        # --- RSSSF
        rsssf: dict[str, str] = {}
        rsssf_info = False
        if linhas is not None:
            for pg, ini, fim in getattr(e, "trechos", []) or []:
                try:
                    ls = linhas(pg)
                except Exception:   # noqa: BLE001
                    continue
                fim = fim if fim is not None else (fim_padrao(ls, ini) if fim_padrao else len(ls))
                achados, falou = linhas_rsssf(ls, ini, fim)
                rsssf_info = rsssf_info or falou
                for k, nome in achados:
                    c = _resolve(clube, nome, "", e.ano_inicio, cl)
                    if c in cl:
                        rsssf.setdefault(c, f"RSSSF ({pg}, linha {k})")
                    else:
                        nao_rec.append(f"{nome} (RSSSF {pg}:{k}" + (f"; {c}, fora da edição)" if c else ")"))
        for c, nota in ordem_final.notas_rebaixamento(d["p"]).items():
            if c in cl and not re.search(r"relegation\s+(?:play|group|pool|stage|liguilla)|to\s+relegation|annul", nota, re.I):
                rsssf.setdefault(c, "nota da tabela publicada (\"Relegated\")")
                rsssf_info = True
        # --- decisão
        marcar, fora = set(), set()
        # RC5-417 (revisão de 29/12/2026): "joga a edição seguinte" conta só a fase regular dela; quem lá só joga um
        # mata-mata (Reducido, repescagem, promoção) ou um desempate continua com a marca explícita das fontes (arg-2
        # 1994/95, Deportivo Italiano: "[Relegated; worst average]", e em 1995/96 só as quartas do Reducido). O clube que está
        # na classificação seguinte sem jogos nela (edição só com a tabela) conta como antes
        jogos_prox = eds[j_prox]["p"]["jogos"] if prox is not None else []
        regs_prox = _fases_regulares(jogos_prox, mata) if prox is not None else set()
        for c in sorted(set(wiki) | set(rsssf)):
            origem = "; ".join(x for x in (wiki.get(c), rsssf.get(c)) if x)
            if c in nao_marcar.get(t, {}):
                fora.add(c)
                d["log"].append(f"rebaixado nas fontes ({origem}), não marcado: {c} ({nao_marcar[t][c]})")
                continue
            # o campeão da edição subiu (ven-3 2017: o Madeira Club Lara, campeão, vendeu a vaga da Segunda e saiu; a página
            # da Wikipédia de 2018 o põe entre os "Descendidos a los Torneos Estadales")
            if c == d.get("campeao"):
                fora.add(c)
                msg = f"rebaixado nas fontes ({origem}), mas é o campeão desta edição (subiu de divisão): {c}, não marcado"
                d["log"].append(msg)
                res.divergencias.append(f"{t}: {msg}")
                continue
            if prox is not None and c in prox:
                fs = [g["fase"] for g in jogos_prox if c in (g["m"], g["v"])]
                # (fase regular também é a fase em que o clube jogou 3 jogos ou mais, fora os desempates: o Apertura e o
                # Clausura da ven-3 2006/07, com os jogos incompletos na fonte; o mata-mata dá no máximo 2 por fase)
                n_fs = Counter(f for f in fs if not ordem_final.eh_desempate(f))
                if not fs or any(f in regs_prox for f in fs) or any(n >= 3 for n in n_fs.values()):
                    fora.add(c)
                    msg = f"rebaixado nas fontes ({origem}), mas joga a edição seguinte desta liga: {c}, não marcado"
                    d["log"].append(msg)
                    res.divergencias.append(f"{t}: {msg}")
                    continue
                msg = (f"rebaixado nas fontes ({origem}); na edição seguinte ({eds[j_prox]['e'].temporada}) só joga o mata-mata "
                       f"({', '.join(sorted(set(fs)))}, {len(fs)} jogo(s)), não a fase regular: {c}, marcado (a marca da "
                       f"fonte vale; RC5-417)")
                d["log"].append(msg)
                res.divergencias.append(f"{t}: {msg}")
            marcar.add(c)
            if wiki_info and rsssf_info and (c in wiki) != (c in rsssf):
                so = "Wikipédia" if c in wiki else "RSSSF"
                msg = f"rebaixados: RSSSF x Wikipédia: {c} só na {so} ({origem}); marcado (não joga a edição seguinte" + \
                      (")" if prox is not None else "; sem edição seguinte para conferir)")
                d["log"].append(msg)
                res.divergencias.append(f"{t}: {msg}")
        if nao_rec:
            msg = "rebaixados das fontes não reconhecidos como clube desta edição: " + "; ".join(sorted(set(nao_rec)))
            d["log"].append(msg)
            res.divergencias.append(f"{t}: {msg}")
        if marcar:
            res.marcar[t] = marcar
            fontes = sorted({("Wikipédia" if c in wiki else "") + (" e " if c in wiki and c in rsssf else "") +
                             ("RSSSF" if c in rsssf else "") for c in marcar})
            d["log"].append("rebaixados: " + ", ".join(sorted(marcar)) + f" (fontes: {'; '.join(fontes)})")
        if fora:
            res.fora[t] = fora
    return res
