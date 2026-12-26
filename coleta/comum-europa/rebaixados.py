"""Quem estava na 1ª divisão numa temporada, para marcar "rebaixado" (= não está na temporada seguinte), e por quê.

Revisão de 03/12/2026 (NOR1-002, SUI1-001, AUT1-001): juntar os clubes de TODAS as tabelas do artigo da temporada
seguinte (2ª divisão, grupo de acesso, play-off com a 2ª divisão) faz quem caiu parecer que ficou. Aqui:
- pelos jogos (ogol): membro da liga é quem joga nos primeiros 45 dias da temporada ou tem pelo menos a metade da mediana
  de jogos; quem só jogou o play-off ou o grupo de acesso (no fim da temporada) fica de fora;
- pelas tabelas da Wikipédia (sem jogos): só as tabelas fora de seções de play-off, acesso, rebaixamento ou outra divisão.
Fusões e retiradas não são queda (D-18): NAO_REBAIXADOS de cada importador. Os excluídos no meio da temporada seguinte
contam como presentes (BEL1-001).

Revisão de 26/12/2026 (UKR1-001, UKR1-002, KAZ1-003, KAZ1-004, KAZ1-006, AZE1-001; D-18, D-243): "ausente na temporada
seguinte" marcava como queda quem saiu por falência, expulsão, falta de licença ou desistência. SÓ A ZONA DE QUEDA (e quem
perdeu o play-off de rebaixamento) é rebaixamento. Peças novas:
- notas_rsssf(texto): a zona (a linha "-----" da tabela da RSSSF), as marcas do fim da linha ("Relegated", "Expelled",
  "Withdrawn") e as notas ("[*1] ... expelled ...", "... was allowed to remain ...") de cada clube da tabela;
- mudancas_wiki(wikitexto): a seção "Изменения" (ru) / "Зміни" ou o parágrafo de "Учасники" (uk) da página da temporada
  SEGUINTE: quem saiu, o lugar e o motivo ("— 13-е место", "— отказ от участия по финансовым причинам");
- situacao_queda(...): a decisão de cada clube (rebaixado, nota, ocorrência) pela D-18.
Os textos de motivo voltam como estão na fonte (inglês, russo, ucraniano): o importador escreve a nota em português.
"""
from __future__ import annotations

import html as _html
import re
import unicodedata as _ud
from collections import Counter
from datetime import date, timedelta

# seções de outra competição no artigo da temporada; "play-off" sozinho não (o grupo final do título também é play-off)
OUTRA_SECAO = re.compile(r"(?i)elegation|promotion|qualif|kvalifik|second|2\. ?liga|2\. ?divis|1\. ?divisjon|"
                         r"first league|nationalliga b|challenge|regional|landesliga|middle|mittler")


def clubes_pelos_jogos(jogos: list[dict], m: str = "m", v: str = "v", dias: int = 45) -> set:
    """Quem joga nos primeiros 45 dias da temporada (todos os clubes da liga começam juntos; o play-off e o grupo de acesso
    com a 2ª divisão ficam no fim: sui-1 nos anos 1990), mais quem tem pelo menos a metade da mediana de jogos (sem data).
    Com grupo final (tur-1 1962/63), quem só jogou a 1ª fase também começou no início."""
    n = Counter(c for j in jogos for c in (j[m], j[v]))
    if not n:
        return set()
    ks = sorted(n.values())
    mediana = ks[len(ks) // 2]
    res = {c for c, k in n.items() if k * 2 >= mediana}
    datas = sorted(j["data"] for j in jogos if j.get("data"))
    if datas:
        limite = (date.fromisoformat(datas[0]) + timedelta(days=dias)).isoformat()
        res |= {c for j in jogos if j.get("data") and j["data"] <= limite for c in (j[m], j[v])}
    return res


def clubes_pelas_tabelas(tbs: list[dict]) -> set:
    """Clubes das tabelas da 1ª divisão do artigo (o caminho de seções sem play-off, acesso ou outra divisão)."""
    boas = [tb for tb in tbs if not any(OUTRA_SECAO.search(s or "") for s in (tb.get("caminho") or []))]
    return {x["clube"] for tb in (boas or tbs) for x in tb["times"]}


# ===================================================================================================== saídas por motivo
# motivo não esportivo (falência, expulsão, licença, desistência, fusão, dissolução)
NAO_ESPORTIVO = re.compile(
    r"(?i)\b(expell?(?:ed|ing)?|expulsion|withdr[ae]w\w*|withdrawn|excluded|exclusion|disqualif\w*|dissolv\w*|disband\w*|"
    r"folded|bankrupt\w*|liquidat\w*|ceased|defunct|licen[cs]\w*|attestation|merged|merger|financial|insufficient funds|"
    r"did not (?:enter|register|apply|start)|declined|resigned|refused to (?:play|take part|participate)|"
    r"left the (?:league|competition)|not admitted|banned)\b")
# readmitido: estava na zona e ficou (D-18 d)
READMITIDO = re.compile(
    r"(?i)(allowed to (?:remain|stay)|(?:were|was) (?:then )?(?:re)?admitted|reinstated|reprieved|readmitted|spared|"
    r"(?:were|was) not relegated|not relegated after all|kept (?:their|its) place|retained (?:their|its) (?:place|spot)|"
    r"remained in the (?:top|first|premier|1st)|stayed up|replaced by|took (?:the|their|its) place|in place of|instead of)")
# a fonte não sabe se saiu ou caiu (kaz 1996: "either withdrew or were relegated")
AMBIGUO = re.compile(r"(?i)(?:either )?withdrew or (?:were|was) relegated|relegated or withdrew|withdrew or relegated")
# caiu em campo (a marca do fim da linha da tabela)
CAIU = re.compile(r"(?i)\b(relegated|relegation)\b")

RU_NAO_ESPORTIVO = re.compile(
    r"(?i)(снял(?:ся|ась|ись|ось)|снят[аоы]?\b|отказ|финанс|расформир|лиценз|аттестат|исключ|банкрот|ликвид|объедин|"
    r"слиян|прекратил|аннулир|не получил|недостат|отстран|дисквал|не заявил|не допущен|"
    r"знявс|знялас|відмов|фінанс|розформ|ліценз|атестат|виключ|банкрут|ліквід|об.єдн|злилис|припинив|анулюв|"
    r"не отримав|позбавлен|не допущ|не заявив)")
RU_READMITIDO = re.compile(r"(?i)(сохранил[аи]? (?:место|прописку)|оставлен|место .{0,60}?занял|заняла? место|вместо|"
                           r"збереж|залиш(?:ився|илася|илися)|місце .{0,60}?зайня|зайняла? місце|замість)")
RU_LUGAR = re.compile(r"(\d+)\s*-?\s*(?:е|те|ое)\s+(?:место|місце)")

LINHA_TABELA = re.compile(r"^\s*(\d+|-+)\s*\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*[-:]\s*(\d+)\s+(-?\d+)(.*)$")
GENERICOS = {"fc", "fk", "sc", "sk", "pfc", "afc", "ac", "cs", "nk", "fsk", "pfk", "ofk", "club"}


def _normal(s: str) -> str:
    s = _ud.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"['`’.]", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def _mencoes(nomes: list[str]) -> dict[str, list[str]]:
    """Formas com que cada nome da tabela aparece nas notas: o nome todo, o nome sem o último termo (a cidade) e o 1º termo
    (ou o 2º, depois de "FC"), quando a forma curta é só daquele clube."""
    formas = {}
    for n in nomes:
        t = _normal(n).split()
        cand = [" ".join(t)]
        if len(t) > 1:
            cand.append(" ".join(t[:-1]))
        sem_gen = [x for x in t if x not in GENERICOS]
        if sem_gen and len(sem_gen[0]) >= 4:
            cand.append(sem_gen[0])
        formas[n] = [c for c in dict.fromkeys(cand) if c and c not in GENERICOS]
    uso = Counter(f for fs in formas.values() for f in fs)
    return {n: [f for f in fs if uso[f] == 1 or f == _normal(n)] for n, fs in formas.items()}


def _classificar_frase(frase: str, nomes: list[str], formas: dict[str, list[str]]) -> list[tuple[str, str]]:
    """(nome, tipo) de cada clube da tabela citado na frase: o tipo é o da 1ª palavra-chave DEPOIS da citação (a lista de
    clubes vem antes do verbo: "A, B and C withdrew"); sem nenhuma depois, o da mais próxima antes ("the PL expelled A",
    "replaced by A")."""
    nf = " " + _normal(frase) + " "
    chaves = []
    for tipo, rx in (("ambiguo", AMBIGUO), ("readmitido", READMITIDO), ("nao_esportivo", NAO_ESPORTIVO)):
        for m in rx.finditer(frase):
            ini = nf.find(_normal(m.group(0)), max(len(" " + _normal(frase[:m.start()])) - 1, 0))
            if ini >= 0 and not any(a <= ini < b for a, b, _ in chaves):
                chaves.append((ini, ini + len(_normal(m.group(0))), tipo))
    if not chaves:
        return []
    chaves.sort()
    citados = []
    for n in nomes:
        for f in sorted(formas.get(n, []), key=len, reverse=True):
            i = nf.find(" " + f + " ")
            if i >= 0:
                citados.append((i + 1, i + 1 + len(f), n))
                break
    citados.sort()
    # a palavra-chave com objeto ("expelled X", "the expulsion of X", "replaced by X"): o clube logo depois dela fica com o
    # tipo dela, e ela não vale para os outros
    res, objeto = {}, set()
    for k in chaves:
        prox = next((c for c in citados if 0 <= c[0] - k[1] <= 16 and
                     re.fullmatch(r"\s*(?:(?:of|by|the|with)\s+)*", nf[k[1]:c[0]])), None)
        if prox and prox[2] not in res:
            res[prox[2]] = k[2]
            objeto.add(k)
    for a, b, n in citados:
        if n in res:
            continue
        depois = [c for c in chaves if c[0] >= b and c not in objeto]
        antes = [c for c in chaves if c[1] <= a]
        if depois:
            res[n] = depois[0][2]
        elif antes:
            res[n] = antes[-1][2]
    return [(n, res[n]) for _, _, n in citados if n in res]


def notas_rsssf(texto: str) -> dict:
    """A tabela final de UMA divisão na página da RSSSF (passe só o trecho da 1ª divisão, da "Final Table" até a 1ª
    rodada: as páginas trazem também a 2ª divisão e a copa) e as notas dela.

    Devolve {"tabela": [{"pos", "nome", "marca"}], "zona": [nomes abaixo da linha "-----"], "clubes": {nome: [{"tipo",
    "texto", "origem"}]}}, com tipo "nao_esportivo" (Expelled, Withdrawn, bankrupt, licence...), "readmitido" (allowed to
    remain, reinstated, replaced by...), "ambiguo" ("either withdrew or were relegated", kaz 1996) ou "caiu" (a marca
    "Relegated" na linha), e origem "marca" (o fim da linha da tabela), "nota" ("[*1] ...") ou "texto" (parágrafo solto).
    A linha tracejada é a melhor prova da zona de queda (D-18); sem ela, use o regulamento ou a marca "Relegated".
    Uma nota cita às vezes outro clube ("... will be replaced by Metalurh"): cada clube citado recebe o tipo da palavra-chave
    mais perto dele (ver _classificar_frase). Confira sempre o texto: é uma leitura de frases, não uma prova."""
    linhas = texto.replace("\r", "").split("\n")
    tabela, zona, abaixo, fim_tabela = [], [], False, None
    for i, l in enumerate(linhas):
        m = LINHA_TABELA.match(l)
        if m:
            resto = m.group(10)
            tabela.append({"pos": m.group(1), "nome": m.group(2).strip(), "marca": re.sub(r"\[[^\]]*\]", "", resto).strip()})
            if abaixo:
                zona.append(m.group(2).strip())
            fim_tabela = i
        elif tabela and fim_tabela == i - 1 and re.match(r"^\s*-{8,}\s*$", l):
            abaixo = True
            fim_tabela = i
    nomes = [x["nome"] for x in tabela]
    formas = _mencoes(nomes)
    res = {n: [] for n in nomes}
    for x in tabela:
        mk = x["marca"]
        if AMBIGUO.search(mk):
            res[x["nome"]].append({"tipo": "ambiguo", "texto": mk, "origem": "marca"})
        elif NAO_ESPORTIVO.search(mk):
            res[x["nome"]].append({"tipo": "nao_esportivo", "texto": mk, "origem": "marca"})
        elif READMITIDO.search(mk) or re.search(r"(?i)\bremain", mk):
            res[x["nome"]].append({"tipo": "readmitido", "texto": mk, "origem": "marca"})
        elif CAIU.search(mk):
            res[x["nome"]].append({"tipo": "caiu", "texto": mk, "origem": "marca"})
    # os parágrafos depois da tabela, até a 1ª rodada: as notas "[*n] ..." (com as linhas recuadas que continuam) e os
    # parágrafos soltos ("NB: ...", "It would seem that ...")
    paras, atual = [], None
    for l in linhas[(fim_tabela or 0) + 1:] if tabela else []:
        if re.match(r"(?i)^\s*(round|matchday|tour|1st round|first round|week)\b", l) or LINHA_TABELA.match(l):
            break
        if not l.strip():
            if atual:
                paras.append(atual)
            atual = None
            continue
        m = re.match(r"^\s*\[\*(\d+)\]\s*(.*)$", l)
        if m:
            if atual:
                paras.append(atual)
            atual = {"nota": True, "texto": m.group(2)}
        elif atual is not None:
            atual["texto"] += " " + l.strip()
        else:
            atual = {"nota": False, "texto": l.strip()}
    if atual:
        paras.append(atual)
    for p in paras:
        for frase in re.split(r"(?<=[.;])\s+", p["texto"]):
            for nome, tipo in _classificar_frase(frase, nomes, formas):
                res[nome].append({"tipo": tipo, "texto": p["texto"].strip(), "origem": "nota" if p["nota"] else "texto"})
    return {"tabela": tabela, "zona": zona, "clubes": {n: v for n, v in res.items() if v}}


def _limpa_wiki(s: str) -> str:
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{(?:nobr|nowrap|s)\|([^{}]*)\}\}", r"\1", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"'''?|<[^>]+>", "", s)
    return _html.unescape(s).strip()


def _secao(w: str, titulos: str) -> str | None:
    m = re.search(rf"(?m)^(=+)\s*(?:{titulos})\s*\1\s*$", w)
    if not m:
        return None
    fim = re.search(rf"(?m)^={{1,{len(m.group(1))}}}[^=]", w[m.end():])
    return w[m.end(): m.end() + fim.start() if fim else len(w)]


def mudancas_wiki(wikitexto: str) -> list[dict]:
    """A seção de mudanças de participantes da página da Wikipédia ru ("=== Изменения ===", em "Участники") ou uk
    ("Зміни", ou o parágrafo de "Учасники") da temporada SEGUINTE: quem saiu da liga depois da temporada anterior, e por
    quê. Aceita o wikitexto ou o HTML da página (a API "parse" com "text": as tags saem).

    Devolve [{"clube": o nome como na página (rótulo do link, sem «»), "link": título do artigo ou None, "lugar": int ou
    None ("13-е место"), "tipo", "quando": "depois" (по итогам ... покинули) ou "durante" (по ходу / во время), "texto"}],
    com tipo "esportivo" (a linha só dá o lugar: saiu pela classificação; confira com a zona), "nao_esportivo" (снялся,
    отказ, лишён лицензии, расформирован, исключён...), "readmitido" (сохранил место, место ... занял, вместо...) ou
    "indefinido". Para o kaz-1 de 1997 a ru dá só o lugar ("Мунайшы — 4-е место"): "esportivo" fora da zona não é queda
    (D-18, D-243); use situacao_queda()."""
    w = wikitexto or ""
    if "</" in w and "[[" not in w:   # HTML: tira as tags, guarda os itens e os títulos
        w = re.sub(r"(?s)<style.*?</style>", "", w)
        w = re.sub(r"(?i)<li[^>]*>", "\n* ", w)
        w = re.sub(r"(?is)<h(\d)[^>]*>(.*?)</h\1>", lambda m: f"\n{'=' * int(m.group(1))} "
                   f"{re.sub(r'<[^>]+>', '', m.group(2)).strip()} {'=' * int(m.group(1))}\n", w)
        w = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</div>", "\n", w)
        w = _html.unescape(re.sub(r"<[^>]+>", "", w))
    sec = _secao(w, r"Изменения|Зміни|Изменения в составе участников|Зміни у складі учасників")
    if sec is None:
        sec = _secao(w, r"Участники|Учасники")
    if sec is None:
        return []
    res, quando = [], "depois"
    for bloco in sec.split("\n"):
        b = bloco.strip()
        if not b or b.startswith(("{|", "|", "!", "{{")):
            continue
        if not b.startswith("*"):
            if re.search(r"(?i)по ходу|во время|в ходе|під час", b):
                quando = "durante"
            elif re.search(r"(?i)покинул|вибул|залишил|по итогам|за підсумками", b):
                quando = "depois"
            for frase in re.split(r"(?<=[.!?])\s+", b):   # prosa: as frases com motivo e clube citado
                if RU_NAO_ESPORTIVO.search(frase) or RU_READMITIDO.search(frase):
                    for nome, link, tipo in _clubes_frase_ru(frase):
                        res.append({"clube": nome, "link": link, "lugar": _lugar(frase), "tipo": tipo, "quando": quando,
                                    "texto": _limpa_wiki(frase)})
            continue
        it = b.lstrip("*").strip()
        lk = next((m for m in re.finditer(r"\[\[([^|\]]+)(?:\|([^\]]+))?\]\]", it)
                   if not re.match(r"(?i)(файл|file|изображение)", m.group(1))), None)
        limpo = _limpa_wiki(it)
        nome = re.search(r"«([^»]+)»", limpo)
        if not lk and not nome:
            continue
        rotulo = (nome.group(1) if nome else _limpa_wiki(lk.group(2) or lk.group(1))).strip("«» ")
        partes = re.split(r"\s+[—–]\s+|\s+-\s+", limpo, maxsplit=1)
        motivo = partes[1] if len(partes) > 1 else ""
        if RU_READMITIDO.search(motivo):
            tipo = "readmitido"
        elif RU_NAO_ESPORTIVO.search(motivo):
            tipo = "nao_esportivo"
        elif _lugar(motivo) is not None:
            tipo = "esportivo"
        else:
            tipo = "indefinido"
        res.append({"clube": rotulo, "link": lk.group(1).strip() if lk else None, "lugar": _lugar(motivo), "tipo": tipo,
                    "quando": quando, "texto": limpo})
    return res


def _lugar(s: str) -> int | None:
    m = RU_LUGAR.search(s or "")
    return int(m.group(1)) if m else None


def _clubes_frase_ru(frase: str) -> list[tuple[str, str | None, str]]:
    """Clubes citados numa frase de prosa ("«Восток» был исключен из турнира, а его место ... занял «Окжетпес»"): o que
    vem depois de "занял" / "вместо" / "зайняла" é o readmitido; os outros recebem o tipo da frase."""
    res = []
    corte = RU_READMITIDO.search(frase)
    for m in re.finditer(r"\[\[([^|\]]+)(?:\|([^\]]+))?\]\]|«([^»]+)»", frase):
        if m.group(1) and re.match(r"(?i)(файл|file|изображение)", m.group(1)):
            continue
        nome = (_limpa_wiki(m.group(2) or m.group(1)) if m.group(1) else m.group(3)).strip("«» ")
        if not nome or re.search(r"(?i)лиг|чемпионат|чемпіонат|сезон|федерац|кубок|\d{4}", nome):
            continue
        if corte and m.start() > corte.start():
            tipo = "readmitido"
        elif RU_NAO_ESPORTIVO.search(frase):
            tipo = "nao_esportivo"
        else:
            tipo = "readmitido"
        res.append((nome, m.group(1) if m.group(1) else None, tipo))
    # o mesmo clube pelo link e pelas aspas («[[X|Y]]»): uma vez só
    vistos, uni = set(), []
    for x in res:
        if x[0] not in vistos:
            vistos.add(x[0])
            uni.append(x)
    return uni


def situacao_queda(ordem: list[str], zona, presentes_seguinte: set | None = None, *,
                   nao_rebaixados: dict[str, str] | None = None, saidas: dict[str, str] | None = None,
                   readmitidos: dict[str, str] | None = None, perderam_playoff: set | None = None) -> dict[str, dict]:
    """A marca de rebaixado de cada clube pela D-18 (só a zona de queda é rebaixamento).

    ordem: os clubes da classificação final, do 1º ao último; zona: o número de lugares de queda (int: os N últimos) ou o
    conjunto dos clubes da zona (pela linha "-----" da RSSSF, pela marca "R" ou pelo regulamento); presentes_seguinte: os
    clubes da liga na temporada seguinte (None na última temporada: vale só a zona); nao_rebaixados: as saídas que o
    importador já decidiu (NAO_REBAIXADOS: o motivo ganha sempre, mesmo na zona, como o desistente no meio da temporada);
    saidas: o motivo não esportivo das fontes (notas_rsssf, mudancas_wiki), clube -> texto em português; readmitidos:
    clube -> motivo da readmissão; perderam_playoff: quem perdeu o play-off de rebaixamento (conta como zona).

    Devolve {clube: {"rebaixado": bool, "nota": str | None, "ocorrencia": str | None}}:
    - na zona e fora da temporada seguinte: rebaixado (ocorrência se as fontes também dão um motivo não esportivo);
    - na zona e na temporada seguinte: sem a marca, nota "rebaixado em campo, readmitido[: motivo]" (D-18 d);
    - fora da zona e fora da temporada seguinte: sem a marca, "não caiu: <motivo>"; sem motivo nas fontes, "não caiu:
      saiu da liga fora da zona de queda (as fontes não dão o motivo)", com ocorrência para pesquisar;
    - em nao_rebaixados: sem a marca, "não caiu: <motivo>"."""
    nao_rebaixados, saidas, readmitidos = nao_rebaixados or {}, saidas or {}, readmitidos or {}
    na_zona = set(ordem[-zona:]) if isinstance(zona, int) and zona > 0 else set() if isinstance(zona, int) else set(zona or ())
    na_zona |= set(perderam_playoff or ())
    res = {}
    for c in ordem:
        fora = presentes_seguinte is not None and c not in presentes_seguinte
        r = {"rebaixado": False, "nota": None, "ocorrencia": None}
        if c in nao_rebaixados:
            r["nota"] = f"não caiu: {nao_rebaixados[c]}"
        elif c in na_zona:
            if presentes_seguinte is not None and not fora:
                r["nota"] = "rebaixado em campo, readmitido" + (f": {readmitidos[c]}" if readmitidos.get(c) else "")
                if not readmitidos.get(c):
                    r["ocorrencia"] = f"{c}: na zona de queda e na temporada seguinte; ache o motivo da readmissão"
            else:
                r["rebaixado"] = True
                if c in saidas:
                    r["ocorrencia"] = (f"{c}: na zona de queda e com saída não esportiva nas fontes ({saidas[c]}): fica "
                                       f"rebaixado; se saiu antes do fim (desistência), ponha em NAO_REBAIXADOS")
        elif fora:
            if c in saidas:
                r["nota"] = f"não caiu: {saidas[c]}"
            else:
                r["nota"] = "não caiu: saiu da liga fora da zona de queda (as fontes não dão o motivo)"
                r["ocorrencia"] = f"{c}: fora da zona e fora da temporada seguinte, sem motivo nas fontes: pesquise"
        res[c] = r
    return res
