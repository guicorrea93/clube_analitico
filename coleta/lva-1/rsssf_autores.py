"""Autores dos gols nas rodadas das páginas de temporada da RSSSF (ajustes da coleta Europa, 25/12/2026).

Feito para o rus-1, arm-1, ltu-1, lva-1 e kaz-1; hoje usado pelo lva-1 e pelo ltu-1 (que importa este arquivo com a
pasta do lva-1 no fim do `sys.path`). Proposta: mudar para coleta/comum-europa/ quando outra liga precisar (o rus-1, o
arm-1 e o kaz-1 têm os mesmos formatos). As páginas dessas ligas trazem, debaixo de cada jogo (ou na mesma linha, entre colchetes), os autores:

    Spartak       5-1 UralMash
      [Muhsin Muhamadiyev 13, 16, 68, Ilya Tsymbalar 36, Valeriy Kechinov 40
       Vladimir Bluzhin 48. Att: 3,000]                                    (rus 1995: o lado muda sem sinal)
    Dinamo St     1-2 CSKA
      [Albert Tsarayev 61 – Valeriy Masalitin 16, 55. Att: 12,500]          (rus 1992: travessão)
    Shirak    13-1 Lernagorts
      [Artiom Bernetsian 3, 47, 68, 81, 87p, ...; Ashot Avetisian 78]        (arm 2000: ponto e vírgula)
    Liepaja     2-1  Riga
      [Kyvon Leidsman 3 pen; Djibril Gueye 90+1 pen - Paulo Eduardo 81]     (lva 2026: ";" entre jogadores, " - " entre lados)
    CSKA Kayrat   2-1 Batyr         [Luchkin 35, 71 - Sisyonov 74]          (kaz 1999: na mesma linha)
    Vostok - Kayrat  2-0  Sveshnikov(15), Duzmambetov(48)                   (kaz 1997, `kaz_antigo`)
    Naryn - Batyr  1-3 [Zobnin'75 - Makayev'53, Barsukov'77, Fadeyev'85]   (kaz 1998, `kaz_antigo`)

Regras do leitor:
- o que vem depois dos autores ("Att: 3,000", "Saved PK: ...", "Missed PK: ...", "Ref: ...") sai;
- os lados: " - ", " – " ou " — " separam o mandante do visitante; sem eles, vale o ";", o fim de linha ou os dois
  espaços depois de um minuto (rus 1995), desde que deixem do lado do mandante exatamente os gols dele;
- "pen", "p", "pk" é pênalti; "og", "o.g." é gol contra, no lado de quem ganhou o gol (o clube do pacote também é o lado
  que ganhou o gol); a marca do clube do jogador no gol contra ("(C)", "(Sp)") sai do nome;
- "13, 16, 68" são três gols do mesmo jogador; "90+2" é o minuto 90 com 2 de acréscimo ("90+" sem o acréscimo);
- autor desconhecido ("?") ou a conta que não fecha com o placar: o jogo fica sem autores (None).

Uso:
  bloco(linhas, i, mesma_linha) -> o texto dos autores do jogo da linha i (os colchetes da própria linha ou as linhas
                                   recuadas logo abaixo, até fechar o colchete), ou None;
  autores(texto, gm, gv)        -> ([(jogador, minuto, acrescimo, tipo)], [...]) do mandante e do visitante, ([], []) no
                                   0-0, ou None;
  kaz_antigo(texto, gm, gv)     -> o mesmo, para os formatos do kaz-1 de 1997 e 1998;
  ligar(jogos, rs, ident, ler)  -> põe `autores_rs` nos jogos do pacote casados com as rodadas da RSSSF e devolve
                                   (número de jogos com autores, avisos).
"""
from __future__ import annotations

import re
from datetime import date

# o que vem depois dos autores: "Att: 3,000", "Saved PK: ...", "Missed PK: ...", "Ref: ...", "HT: ..." (uma ou mais
# palavras seguidas de dois pontos)
_FIM = re.compile(r"(?:^|[.;]\s*)(?=[A-Z][A-Za-z]*(?: [A-Za-z]+){0,2}:)|\.?\s*\bNo att(?:endance|\.)|"
                  r"\.\s*\d{1,3}(?:,\d{3})+\s*$")
_FORTE = re.compile(r"\s[-–—]+(?=\s)|\s[–—](?=\S)|(?<=\S)[–—]\s")
_MINUTO = re.compile(r"^(?P<nome>.*?)\s*(?P<min>\d{1,3})(?:\s*\+\s*(?P<ac>\d{0,2}))?\s*'?\s*"
                     r"(?P<tipo>pen|pk|p|og|o\.g\.|own goal)?\.?$", re.I)
_SEM_MINUTO = re.compile(r"^(?P<nome>[^\d]*?[^\W\d][^\d]*?)(?:\s+(?P<tipo>pen|pk|og|o\.g\.|own goal))?\.?$", re.I)
_TIPO = {"pen": "penalti", "pk": "penalti", "p": "penalti", "og": "contra", "o.g.": "contra", "own goal": "contra"}
# quebra de linha ou 2+ espaços logo depois de um minuto ("40", "90+", "75 pen", "63 og", "87p") e antes de um nome
_QUEBRA = re.compile(r"(?:(?<=\d)|(?<=\+)|(?<=\dp)|(?<=pen)|(?<=og))(?:[ \t]*\n\s*|[ \t]{2,})(?=[^\W\d])")
# marcas que não são do autor: a seleção do jogador ("Adama Diallo [GUI] 53") e o ano de nascimento que separa homônimos
# ("Narek Hovhannisyan('06) 32"), arm 2024/25
_MARCAS = re.compile(r"\s*\[[A-Z]{3}\]|\s*\('\d\d\)")
# o pênalti perdido no fim ("; missed pen: Romeo Jenebian (B) 34 (saved)", ", missed penalty 15 (crossbar)", "Marko Markov
# 28 missed pen"): sai
_PERDIDO = re.compile(r"(?i)[,;.]?\s*\b(?:missed|saved)\s+(?:pen|pk|penalty)\b.*$")
# o lugar do jogo depois do último minuto ("Kassim Hadji 13, 90. In Abovyan", "Javi Moreno 18. Abovyan"), arm desde 2022/23
_LUGAR = re.compile(r"(?:(?<=\d)|(?<=pen)|(?<=og))\.\s*[^\d,;\-–—]*$")
# (o mês inteiro ou abreviado, e só ele: "Novikovs", "Marcos" e "Junior" são jogadores; com o "[a-z]*" de antes, o jogo
# deles ficava sem autores)
_MES = re.compile(r"(?i)^(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|"
                  r"oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\.?$")
_NOTA_RUIM = re.compile(r"(?i)award|annul|abandon|technical|forfeit|w\.?o\.|not played|cancel|\?")


def bloco(linhas: list[str], i: int, mesma_linha: bool = True) -> str | None:
    """O texto dos autores do jogo da linha `i`: com `mesma_linha`, os colchetes depois do placar na própria linha (kaz
    1999); senão, ou se não houver, as linhas recuadas logo abaixo que começam com "[", até o colchete fechar (no máximo
    6 linhas). As quebras de linha ficam (o lado pode mudar no fim da linha)."""
    if mesma_linha:
        m = re.search(r"\d\s*[-:]\s*\d+\s+\S.*?(\[.*)$", linhas[i])
        if m:
            txt = m.group(1)
            k = i
            while "]" not in _MARCAS.sub("", txt) and k + 1 < len(linhas) and linhas[k + 1][:1].isspace() and linhas[k + 1].strip() \
                    and k - i < 6:
                k += 1
                txt += "\n" + linhas[k]
            return txt
    if i + 1 >= len(linhas) or not linhas[i + 1][:1].isspace() or not linhas[i + 1].strip().startswith("["):
        return None
    txt, k = linhas[i + 1], i + 1
    while "]" not in _MARCAS.sub("", txt) and k + 1 < len(linhas) and linhas[k + 1][:1].isspace() and linhas[k + 1].strip() and k - i < 6:
        k += 1
        txt += "\n" + linhas[k]
    return txt


def bloco_parenteses(linhas: list[str], i: int) -> str | None:
    """Os autores do formato de 1997 do lva-1, na linha de baixo, entre parênteses, com os minutos de cada jogador também
    entre parênteses e ";" entre os lados: "(Belovs (84); Molotkovs (8, 66), Pucinskis (56), Spakovskis (71, 85))" ->
    "[Belovs 84; Molotkovs 8, 66, Pucinskis 56, Spakovskis 71, 85]" ("76-pen" e "84-og" viram "76 pen" e "84 og"); a
    continuação vai até os parênteses fecharem (no máximo 4 linhas, e nunca a linha de outro jogo)."""
    if i + 1 >= len(linhas) or not linhas[i + 1].strip().startswith("("):
        return None
    txt, k = linhas[i + 1].strip(), i + 1
    while txt.count("(") > txt.count(")") and k + 1 < len(linhas) and linhas[k + 1].strip() and k - i < 4 \
            and not re.search(r"\d\s*-\s*\d+\s+\S", linhas[k + 1]) and not linhas[k + 1].strip().startswith("("):
        k += 1
        txt += " " + linhas[k].strip()
    txt = txt[1:-1] if txt.endswith(")") and txt.count("(") == txt.count(")") else txt[1:]
    txt = re.sub(r"\s*\(([\d\s,+\-a-z]*)\)", lambda m: " " + re.sub(r"-(pen|og|p)\b", r" \1", m.group(1)), txt)
    return "[" + txt + "]"


def _corpo(txt: str) -> str | None:
    """Tira os colchetes, o que vem depois deles e o que vem depois dos autores (público, pênaltis perdidos, árbitro)."""
    t = txt.strip().replace("\x96", "–").replace("\x97", "—")   # (o travessão em cp1252 nas páginas de 1995)
    t = _MARCAS.sub("", t)
    if t.startswith("["):
        t = t[1:]
    if "]" in t:
        t = t[:t.index("]")]
    m = _FIM.search(t)
    if m:
        t = t[:m.start()]
    m = _PERDIDO.search(t)
    if m:
        t = t[:m.start()]
    t = _LUGAR.sub("", t)
    t = t.rstrip(" .\n\t[")
    return t


def autores(txt: str | None, gm: int, gv: int, sem_minuto: bool = False) -> tuple[list, list] | None:
    """(Ver o começo do arquivo.) None quando não há autores, quando há um desconhecido ou quando a conta não fecha.
    O jogador sem minuto ("Andrei Tikhonov") só entra quando outro gol do jogo tem o minuto, ou com `sem_minuto` (kaz
    1997); o nome precisa de uma maiúscula e não pode ser um mês ("[Jul 20]" é a data, "[replay]" é nota)."""
    if gm is None or gv is None:
        return None
    if txt is None:
        return ([], []) if gm + gv == 0 else None
    corpo = _corpo(txt)
    if corpo is None:
        return None
    if not corpo.strip():
        return ([], []) if gm + gv == 0 else None
    if _NOTA_RUIM.search(corpo):
        return None
    if gm + gv == 0:
        return None   # (texto de autores num 0-0: não é desta leitura)
    # marca do lado forte (" - ", " – ")
    corpo = _FORTE.sub(" \x01 ", corpo)
    # tira a marca do clube do jogador ("(C)", "(Sp)", "(Tor)") e põe o tipo entre parênteses no fim ("(pk)", "(og)")
    corpo = re.sub(r"\s*\((pk|pen|og|o\.g\.)\)\s*(\d[\d+]*)", r" \2 \1", corpo, flags=re.I)
    corpo = re.sub(r"\s*\((pk|pen|og|o\.g\.)\)", r" \1", corpo, flags=re.I)
    corpo = re.sub(r"\s*\([A-ZÀ-Ž][A-Za-zÀ-ž]{0,5}\)", "", corpo)
    # os pedaços: separados por "," (mesmo lado), ";" (lado fraco), "\x01" (lado forte) e espaços/linha depois de um minuto
    pedacos: list[tuple[str, str | None]] = []   # (texto, separador antes)
    sep = None
    forca = {None: 0, "virgula": 1, "fraco": 2, "forte": 3}
    for parte in re.split(r"(\x01|;|,)", corpo):
        if parte in ("\x01", ";", ","):
            novo = "forte" if parte == "\x01" else "fraco" if parte == ";" else "virgula"
            sep = novo if forca[novo] > forca[sep] else sep
            continue
        # dentro do pedaço, a quebra de linha ou os 2+ espaços depois de um minuto (ou de "pen"/"og") separam os lados
        sub = _QUEBRA.split(parte.strip())
        for k, s in enumerate(sub):
            s = re.sub(r"\s+", " ", s).strip()
            if not s:
                continue
            pedacos.append((s, sep if k == 0 else "fraco"))
            sep = None
    gols: list[tuple] = []   # (jogador, minuto, acréscimo, tipo, separador antes)
    nome = None
    for s, sp in pedacos:
        m = _MINUTO.match(s)
        if m and int(m.group("min")) <= 130:
            n_ = m.group("nome").strip(" .-")
            if n_:
                if re.search(r"\d", n_) or not re.search(r"[A-ZÀ-Ž]", n_) or _MES.match(n_):
                    return None
                nome = n_
            elif sp in ("forte", "fraco"):
                return None   # (minuto sem jogador logo depois de mudar de lado)
            if not nome:
                return None
            ac = m.group("ac")
            gols.append((nome, int(m.group("min")), int(ac) if ac else None,
                         _TIPO.get((m.group("tipo") or "").lower(), "normal"), sp))
            continue
        m = _SEM_MINUTO.match(s)
        if m and not re.search(r"\d", s):
            nome = m.group("nome").strip(" .-")
            if len(nome) < 2 or not re.search(r"[A-ZÀ-Ž]", nome):
                return None
            gols.append((nome, None, None, _TIPO.get((m.group("tipo") or "").lower(), "normal"), sp))
            continue
        return None
    if len(gols) != gm + gv:
        return None
    if not sem_minuto and not any(g[1] is not None for g in gols):
        return None
    fortes = [k for k, g in enumerate(gols) if g[4] == "forte"]
    if corpo.strip().startswith("\x01"):
        fortes = [0] + fortes
    if corpo.strip().endswith("\x01"):
        fortes = fortes + [len(gols)]
    if len(fortes) > 1:
        return None
    if fortes:
        corte = fortes[0]
        if corte != gm:
            return None
    elif gm == 0 or gv == 0:
        corte = gm
    else:
        if not any(g[4] == "fraco" for k, g in enumerate(gols) if k == gm):
            return None
        corte = gm
    lm = [g[:4] for g in gols[:corte]]
    lv = [g[:4] for g in gols[corte:]]
    return lm, lv


def kaz_antigo(txt: str | None, gm: int, gv: int) -> tuple[list, list] | None:
    """Os formatos do kaz-1 de 1997 e 1998, levados ao formato comum:
    "Sveshnikov(15), Duzmambetov(48)", "Kushebin-2(85,86)", "Danilishin(43,own goal)", "(Turmagambetov, Loginov)" (sem
    minuto), "Mazbayev-2" (dois gols, sem minuto), "Yevteyev[own]", "Kurgansky[pen]" (1997);
    "[Zobnin'75 - Makayev'53]", "Antonov'1pen/'61", "Kotov'86/89", "Mukhametkaliyev'45og", "Bidul'ka'80" (1998)."""
    if txt is None:
        return ([], []) if gm + gv == 0 else None
    t = re.sub(r"\s+", " ", txt).strip()
    if t.startswith("(") and t.endswith(")"):
        t = "[" + t[1:-1] + "]"
    if not t.startswith("["):
        t = "[" + t + "]"
    t = t.replace("[own]", " og").replace("[pen]", " pen")
    # "Kushebin-2(85,86)" -> "Kushebin 85, Kushebin 86"; "Danilishin(43,own goal)" -> "Danilishin 43 og"
    def _par(m):
        nome, n_, dentro = m.group(1), m.group(2), m.group(3)
        itens = [x.strip() for x in dentro.split(",") if x.strip()]
        tipo = ""
        if itens and re.match(r"(?i)^(own goal|og|own)$", itens[-1]):
            tipo, itens = " og", itens[:-1]
        elif itens and re.match(r"(?i)^(pen|penalty|p)$", itens[-1]):
            tipo, itens = " pen", itens[:-1]
        if not itens or not all(re.match(r"^\d{1,3}(\+\d*)?$", x) for x in itens):
            return m.group(0)
        if n_ and int(n_) != len(itens):
            return "\x02"
        return ", ".join(f"{nome} {x}{tipo}" for x in itens)
    t = re.sub(r"([^\W\d][^,()\[\]\-]*?(?:-[^\W\d][^,()\[\]\-]*?)?)(?:-(\d))?\(([^()]*)\)", _par, t)
    if "\x02" in t:
        return None
    # "Mazbayev-2" (sem minutos): dois gols
    t = re.sub(r"([^\W\d][^,\[\]]*?)-(\d)(?=\s*(?:,|\]|\s-\s|$))", lambda m: ", ".join([m.group(1)] * int(m.group(2))), t)
    # 1997 e 1998: "'1pen/'61", "'86/89", "'45og", "'11own"
    def _apos(m):
        nome, resto = m.group(1), m.group(2)
        mins = [x for x in re.split(r"/'?", resto) if x]
        return ", ".join(f"{nome} {re.sub(r'(?i)(pen|og|own)$', lambda k: ' og' if k.group(1).lower() == 'own' else ' ' + k.group(1), x)}"
                         for x in mins)
    t = re.sub(r"([^\W\d][^,\[\]']*(?:'[^\W\d][^,\[\]']*)*?)'(\d{1,3}(?:pen|og|own)?(?:/'?\d{1,3}(?:pen|og|own)?)*)", _apos, t)
    t = t.replace(")", "]") if t.endswith(")") else t   # ("[Bobrov'42, Urdabayev'71)": o colchete fechado com parêntese)
    return autores(t, gm, gv, sem_minuto=True)


def parece_autores(txt: str) -> bool:
    """O texto tem cara de autores: um nome com maiúscula seguido de um minuto, e não só uma data ("[Jul 20]",
    "[May-15]") ou uma nota sem minuto ("[in Preiļi]", "[replay]")."""
    c = _corpo(txt) or ""
    if re.match(r"(?i)^\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?[\s-]*\d{1,2}\b", c):
        return False
    return bool(re.search(r"[A-ZÀ-Ž][^\W\d]+[^\d\[\]]{0,40}?\d", c))


def ligar(jogos: list[dict], rs: list[dict], ident, ler=autores, ja_tem=None,
          parece=parece_autores) -> tuple[int, list[str], list[str]]:
    """Os autores da RSSSF nos jogos do pacote. `rs`: os jogos das rodadas da RSSSF, com "a", "b" (os nomes da página),
    "gm", "gv", "rodada", "data" e "autores_txt"; `ident(nome)` -> conjunto de clubes da temporada com aquele nome.
    O jogo da RSSSF casa com o jogo do pacote do mesmo par (mandante e visitante); quando o par se repete, pela rodada e,
    sem ela, pela data (a mais perto, até 3 dias). Só entram os autores do jogo com o mesmo placar e cuja conta fecha
    (`ler`); o jogo dado fora de campo (`especial`), o anulado e o que já tem autores de outra fonte ficam de fora
    (`ja_tem(j)` -> True; o de outra fonte vira conferência). Devolve (jogos com autores, avisos, conferência)."""
    usados: set[int] = set()
    n, avisos, confere, sem_clube = 0, [], [], []
    por_par: dict[tuple, list[dict]] = {}
    sem_placar: set[tuple] = set()   # (os pares com jogo sem placar no pacote: o anulado, n/p)
    for j in jogos:
        if j.get("gm") is None:
            sem_placar.add((j["m"], j["v"]))
            continue
        por_par.setdefault((j["m"], j["v"]), []).append(j)
    anulados = []
    for r in rs:
        txt = r.get("autores_txt")
        if txt is None or r["gm"] is None or r["gv"] is None or r["gm"] + r["gv"] == 0 or not parece(txt):
            continue
        a_, b_ = ident(r["a"]), ident(r["b"])
        if len(a_) != 1 or len(b_) != 1:
            sem_clube.append(f"{r['a']} x {r['b']}, rodada {r['rodada']}")
            continue
        cand = [j for j in por_par.get((next(iter(a_)), next(iter(b_))), []) if id(j) not in usados]
        if not cand and (next(iter(a_)), next(iter(b_))) in sem_placar:
            anulados.append(f"{r['a']} x {r['b']}, rodada {r['rodada']}")
            continue
        # (primeiro os do mesmo placar: a página pode trazer a copa ou outra divisão com o mesmo par, e o jogo do pacote
        # com outro placar não pode ficar preso a ela)
        mesmo = [j for j in cand if (j["gm"], j["gv"]) == (r["gm"], r["gv"])]
        inv = [j for j in por_par.get((next(iter(b_)), next(iter(a_))), []) if id(j) not in usados
               and (j["gv"], j["gm"]) == (r["gm"], r["gv"]) and r.get("rodada") and j.get("rodada") == r["rodada"]]
        if mesmo:
            cand = mesmo
        elif len(inv) == 1:
            avisos.append(f"{inv[0]['m']} {inv[0]['gm']}-{inv[0]['gv']} {inv[0]['v']} (rodada {r['rodada']}): a RSSSF dá o "
                          f"mando ao contrário ({r['a']} {r['gm']}-{r['gv']} {r['b']}); sem autores")
            continue
        elif not cand:
            sem_clube.append(f"{r['a']} x {r['b']}, rodada {r['rodada']}")
            continue
        elif len(cand) == 1:
            avisos.append(f"{cand[0]['m']} x {cand[0]['v']} (rodada {r['rodada']}): placar {cand[0]['gm']}-{cand[0]['gv']} "
                          f"no pacote e {r['gm']}-{r['gv']} na RSSSF; sem autores")
            continue
        else:
            avisos.append(f"{cand[0]['m']} x {cand[0]['v']} (rodada {r['rodada']}): a RSSSF dá {r['gm']}-{r['gv']}, e os jogos "
                          f"do par no pacote estão " + " e ".join(f"{j['gm']}-{j['gv']}" for j in cand) + "; sem autores")
            continue
        if len(cand) > 1 and r.get("rodada"):
            c2 = [j for j in cand if j.get("rodada") == r["rodada"]]
            cand = c2 or cand
        if len(cand) > 1 and r.get("data"):
            c2 = [j for j in cand if j.get("data")
                  and abs((date.fromisoformat(j["data"]) - date.fromisoformat(r["data"])).days) <= 3]
            if len(c2) > 1:
                c2 = [min(c2, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(r["data"])).days))]
            cand = c2 or cand
        if len(cand) > 1:
            c2 = [j for j in cand if (j["gm"], j["gv"]) == (r["gm"], r["gv"])]
            if len(c2) == 1:
                cand = c2
        if not cand:
            sem_clube.append(f"{r['a']} x {r['b']}, rodada {r['rodada']}")
            continue
        if len(cand) != 1:
            avisos.append(f"{r['a']} x {r['b']} (rodada {r['rodada']}): {len(cand)} jogos do par no pacote, sem a rodada ou a "
                          f"data para escolher; sem autores")
            continue
        j = cand[0]
        usados.add(id(j))
        if (j["gm"], j["gv"]) != (r["gm"], r["gv"]):
            avisos.append(f"{j['m']} x {j['v']} (rodada {r['rodada']}): placar {j['gm']}-{j['gv']} no pacote e "
                          f"{r['gm']}-{r['gv']} na RSSSF; sem autores")
            continue
        if j.get("especial"):
            continue
        res = ler(txt, r["gm"], r["gv"])
        if res is None:
            avisos.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']} (rodada {r['rodada']}): os autores da RSSSF não fecham com o "
                          f"placar (\"{re.sub(r'\s+', ' ', txt.strip())[:120]}\"); sem autores")
            continue
        if ja_tem and ja_tem(j):
            outro = j.get("autores_rs")
            if outro:
                iguais = sorted((x[1] for x in outro[0])) == sorted((x[1] for x in res[0])) and \
                    sorted((x[1] for x in outro[1])) == sorted((x[1] for x in res[1]))
                confere.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: " + ("os minutos da RSSSF batem com os da outra fonte"
                               if iguais else "os minutos da RSSSF diferem dos da outra fonte (fica a outra)"))
            continue
        j["autores_rs"] = res
        j["autores_fonte"] = "RSSSF"
        n += 1
    if anulados:
        avisos.append(f"{len(anulados)} jogos da RSSSF com autores que estão sem placar no pacote (resultado anulado; ex.: "
                      f"{anulados[0]}); sem autores")
    if sem_clube:   # (as outras divisões que vêm na mesma página, ou um nome curto que não diz um clube só)
        avisos.append(f"{len(sem_clube)} jogos da RSSSF com autores e sem par no pacote (outra divisão na mesma página ou um "
                      f"nome curto que não é de um clube só da temporada; ex.: {sem_clube[0]}); sem autores")
    return n, avisos, confere


def resumo(jogos: list[dict], n: int, avisos: list[str], confere: list[str], ate: int = 12) -> list[str]:
    """As linhas do relatório: quantos jogos e gols ganharam os autores da RSSSF, os avisos (até `ate`, depois só o
    número) e a conferência com a outra fonte."""
    gols = sum(len(j["autores_rs"][0]) + len(j["autores_rs"][1]) for j in jogos
               if j.get("autores_fonte") == "RSSSF" and j.get("autores_rs"))
    res = []
    if n:
        res.append(f"autores dos gols pela RSSSF (rodadas da página da temporada): {n} jogos, {gols} gols")
    if avisos:
        res.extend(f"autores da RSSSF fora: {a}" for a in avisos[:ate])
        if len(avisos) > ate:
            res.append(f"autores da RSSSF fora: mais {len(avisos) - ate} jogos pelos mesmos motivos")
    if confere:
        iguais = sum(1 for c in confere if "batem" in c)
        res.append(f"autores da RSSSF conferidos com a outra fonte em {len(confere)} jogos: {iguais} com os mesmos minutos"
                   + ("; " + "; ".join(c for c in confere if "batem" not in c) if iguais < len(confere) else ""))
    return res
