"""Passos comuns da classificação final das ligas da CONCACAF (revisão de 03/12/2026, item 6 de "Antes da próxima coleta").

d02(): ordem da classificação final pela decisão D-02 (opção A, 22/11/2026), quando o título sai de mata-mata, liguilla ou
fase final e os clubes chegaram a fases diferentes:
- campeão; vice (o da lista de campeões, se houver; senão o finalista: o clube que foi mais longe depois do campeão);
- depois, por fase alcançada (nivel de cada importar.py);
- dentro da mesma fase: quem não passou da fase de liga fica na ordem da tabela da liga (a publicada, com punições);
  numa fase final em liga (quadrangular, hexagonal), a ordem da tabela dessa fase; eliminados no mata-mata, pelos pontos
  por jogo da campanha toda, saldo e gols pró por jogo (D-247);
- números = soma de todos os jogos da edição (a tabela da fase de liga não tem os jogos do mata-mata); o ajuste de pontos
  publicado (punição, bônus) continua.
Edição em que todos os clubes ficaram na mesma fase (liga sem fase final): nada muda.
"""
from __future__ import annotations

import re
from fractions import Fraction

import rsssf_concacaf

# rebaixado de fato ("Relegated", "descends"), não quem só foi à repescagem ("Relegation Playoff") (item 7; HON1-003)
REBAIXADO = re.compile(r"\brelegated\b|\bdescend|rebaix", re.I)


# título da parte da 2ª divisão na página: o rebaixamento da 1ª acaba aí
_SEGUNDA = re.compile(r"^(second|segunda|2nd|tier 2|primera b|liga (nacional )?de ascenso|ascenso|eerste klasse|"
                      r"division 1\b|d2\b|lower level|third|tercera)", re.I)


# frases de rebaixamento das páginas (RC5-055/056/060/061/062, CRC1-012, GUA1-007, SLV1-006, PAN1-005):
# "Relegated: A, B", "Relegated from first level: A", "Relegated in playoffs: A", "A relegated", "A and B relegated",
# "A are relegated.", "NB: A promoted, B relegated", "A lost promotion/relegation playoff to B and were relegated".
# Não contam: "Relegated to third level: ..." e "Relegated from second level: ..." (a 2ª divisão) nem "relegated to
# amateur/futbol aficionado" (clubes que já não estão na 1ª).
_REL_LISTA = re.compile(r"^\s*(?:NB:\s*)?Relegated(?:\s*\([^)]*\))?(?:\s+(?:from\s+(?:the\s+)?first\s+level|to\s+(?:the\s+)?second\s+level|"
                        r"in\s+(?:the\s+)?play-?offs?|after\s+[^:]+))?\s*:\s*(?P<nomes>.+?)\s*\.?\s*$", re.I)
_REL_PERDEU = re.compile(r"^\s*(?:NB:\s*)?(?P<nome>[^,;:]+?)\s+lost\b.*\b(?:were|was|are|is)\s+relegated\b", re.I)
_REL_FRASE = re.compile(r"(?:^\s*|NB:\s*|[,;:]\s*)(?P<nome>[A-ZÁ-ÚÑ][^,;:()\[\]]*?)\s+(?:(?:are|were|is|was|also)\s+)?(?i:relegated)\b"
                        r"(?!\s+(?:to|from)\s+(?:the\s+)?(?:third|3rd|amateur|regional|\"?f[uú]tbol|second\s+level\s+to))")
_TITULO_PLAYOFF_REB = re.compile(r"^(?:Promotion\s*/\s*)?Relegation\s+Play-?offs?\b", re.I)
# frase de rebaixamento negada ou desfeita (reconferência de 15/12): "to be relegated but reprieved" (RC5-108), "were
# readmitted to the first level" (RC5-109), "thereby escaping relegation" (RC5-110), "remained at the top level" (RC5-114),
# "relegation annulled" (D-140)
_REL_NEGADO = re.compile(r"\breprieved\b|\breadmitted\b|\bretained\b|\bescap\w*\s+relegation|\bavoid\w*\s+relegation|\bsaved\s+from\s+relegation|"
                         r"\bremain\w*\s+(?:at|in)\s+(?:the\s+)?(?:top|first)\b|\brelegation\s+(?:was\s+)?(?:annul|cancel|revok|overturn)\w*|"
                         r"\bnot\s+(?:be\s+)?relegated\b|\bno\s+(?:team|club)s?\s+(?:was|were|will\s+be)\s+relegated|"
                         r"\bbu(?:y|ying|ought)\s+(?:their|its)\s+way\s+back\b|\bmanaged\s+to\s+(?:stay|remain)\b|"
                         r"\bremain\w*\s+with\s+\d+\s+(?:clubs|teams)|\bkeep\s+\d+\s+(?:clubs|teams)|\bchanged\s+after\s+the\s+season", re.I)
# quem foi salvo depois de cair (revisão de 24/12: SKN1-002 "Cayon and Mantab were eventually retained for the top level", MTQ1-002
# "therefore, Bélimois and Marinoise were not relegated", BRB1-006 "Haggatt Hall readmitted", RC5-108 "relegated but reprieved")
_SALVO = re.compile(r"\b(?:(?:were|was|are|is|have\s+been|has\s+been)\s+)?(?:(?:eventually|later|subsequently|finally|also|both)\s+)*"
                    r"(?:retained|reprieved|readmitted|not\s+relegated|kept\s+(?:in|at)\s+the)\b|"
                    r"\brelegated\s+but\s+(?:later\s+|eventually\s+)?(?:reprieved|readmitted|retained)\b", re.I)
_ADMITIDO = re.compile(r"\b(?:decided\s+to\s+)?(?:re)?admit\s+(?P<n>[A-Z][\w'’.&() -]{1,40}?)\s+(?:to|into|in)\s+the\b", re.I)
# repescagem perdida escrita em frase (revisão de 24/12: CAY1-003 "Academy lost the relegation playoff against Cayman Brac", GRN1-001
# "Hard Rock lost their promotion/relegation playoff against Ball Dogs", "Chantimelle lost a 2-legged promotion/relegation playoff
# to Five Stars", "Relegation Playoff: Morne Jaloux (lost to South Stars)"; e o lado de quem ganhou: "Cayman Brac ... won the
# promotion/relegation playoff against Academy")
_NOME = r"[A-Z][\w'’.&-]*(?:\s+[A-Z0-9][\w'’.&-]*){0,4}"
_PLAYOFF = r"(?:the\s+|their\s+|its\s+|a\s+|an\s+)?(?:[\w-]+\s+)?(?:promotion\s*/\s*|promotion-)?relegation\s+(?:play-?offs?|tournament|match)"
_PERDEU_FRASE = re.compile(rf"(?P<n>{_NOME})\s+(?:\([^)]*\)\s+)?lost\s+{_PLAYOFF}\s+(?:to|against|with|vs\.?)\s+(?P<w>{_NOME})")
_GANHOU_FRASE = re.compile(rf"\bwon\s+{_PLAYOFF}\s+(?:to|against|with|vs\.?)\s+(?P<n>{_NOME})")
_PERDEU_TITULO = re.compile(rf"^\s*(?:NB:\s*)?(?:Promotion\s*/\s*)?Relegation\s+Play-?offs?(?:\s+\d{{4}})?\s*:\s*(?P<n>{_NOME})\s*\(\s*lost\s+(?:to|against)\s+(?P<w>[^)]+)\)", re.I)
# "bottom team relegated" (NCA1-001, nica99): o último da classificação
_ULTIMO_CAI = re.compile(r"\b(?:bottom|last|last-placed|bottom-placed)\s+(?:placed\s+)?(?:team|club|side)\s+(?:is\s+|are\s+|was\s+|were\s+|will\s+be\s+)?relegated\b", re.I)
# punição ou bônus de pontos escrito na página ("12 points deducted", "[*] 7 points deducted", "docked", "bonus point")
_PUNICAO = re.compile(r"\bdeduct\w*|\bdocked\b|\bpenali[sz]\w*\s+(?:with\s+)?\d+\s+points?|\bpoints?\s+(?:taken|removed|stripped)|"
                      r"\bbonus\s+points?|\bminus\s+\d+\s+points?|\bstripped\s+of\s+\d+|\bloss\s+of\s+\d+\s+points?", re.I)
# linha de corte da tabela ("-----", "- - - -", "=====") entre duas linhas de clube (MTQ1-001, BER1-002, ATG1-001)
_CORTE = re.compile(r"^\s*(?:[-=_]\s?){10,}\s*$")
_POS_NOME = re.compile(r"^\s*(?:\d{1,2}|-)\s*\.\s*(?P<nome>[A-Za-zÀ-ÿ'’&(][^\d\[]*?)(?=\s{2,}|\s*\[|\s*$)")


def _nome_da_linha(l: str) -> str | None:
    """Nome do clube de uma linha de tabela, completa (linha_tabela) ou só com a posição e o nome."""
    if r := rsssf_concacaf.linha_tabela(l):
        return r["nome"]
    m = _POS_NOME.match(l)
    return m.group("nome").strip(" .") if m else None
# título de outra temporada numa página de várias ("1990/91", "1991-92", "Season 1994/95"): o fim da última edição da
# página (RC5-107: a elsalhist da slv-1)
_TITULO_TEMPORADA = re.compile(r"^(?:Season\s+)?(?:19|20)\d{2}(?:\s*[/-]\s*(?:\d{2}|\d{4}))?(?:\s+(?:Season|Championship|"
                               r"Apertura|Clausura|Ouverture|Cl[ôo]ture))?\s*:?\s*$", re.I)


_ANTES = re.compile(r"[;:!?\[\]]|(?<=[a-zà-ÿ]{2})\.(?=\s|$)|\b(?:NB|while|whereas|but|however|therefore|thus|so|apparently|eventually|after|later|then|since|"
                    r"as|which|in\s+which|whom|where|when|if)\b|^", re.I)
_VERBO = r"\b(?:were|was|promoted|relegated|play|played|playoffs?|finished|won|lost|qualif\w*|enter\w*|declined|withdr\w*)\b"
_PALAVRA_SOLTA = re.compile(r"^(?:both|all|also|the|and|eventually|later|apparently|were|was|are|is|have|has|been)$", re.I)


def _sujeito(s: str, fim: int) -> list[str]:
    """Nomes que vêm logo antes da posição fim ("..., while SV Brazil Juniors and SV Sportboys were both relegated" -> os dois;
    "A, B and C relegated" -> os três): o trecho depois do último ponto, ponto e vírgula ou palavra de ligação, cortado nas
    vírgulas e no "and"; só nomes que começam por maiúscula e têm até 6 palavras."""
    pedaco = s[:fim]
    corte = 0
    for m in _ANTES.finditer(pedaco):
        corte = m.end()
    sujeito = pedaco[corte:]
    if (m := re.search(r"\(([^()]*,[^()]*)\)\s*(?:were|are|was|is)?\s*$", sujeito)):   # BON (aruba67)
        sujeito = m.group(1)
    # só as partes depois da última que tem verbo ("Xilotepelt and Managua FC promoted, America and San Marcos" -> os dois de trás)
    partes = re.split(r",\s*", sujeito)
    k = len(partes)
    while k > 0 and not re.search(_VERBO, partes[k - 1], re.I):
        k -= 1
    saida = []
    for n in re.split(r"\s+and\s+|\s*&\s*", ", ".join(partes[k:]).replace(", ", " and ")):
        ws = n.split()
        while ws and _PALAVRA_SOLTA.match(ws[-1]):
            ws.pop()
        while ws and _PALAVRA_SOLTA.match(ws[0]):
            ws.pop(0)
        n = " ".join(ws).strip(" .")
        if n and n[0].isupper() and len(ws) <= 6 and re.search(r"[A-Za-zÀ-ÿ]{2}|[A-Z]\.[A-Z]", n) and \
                not re.search(r"\b(?:were|was|promoted|relegated|play|played|playoff|finished|won|lost|qualif\w*)\b", n, re.I):
            saida.append(n)
    return saida


def _nomes_rebaixados(l: str) -> list[str]:
    """Nomes que a linha (ou o parágrafo já juntado) diz que caíram (ver as frases acima)."""
    s = l.strip()
    if ";" in s and not _REL_LISTA.match(s):   # cada oração por si: a negação de uma não desfaz a outra
        return list(dict.fromkeys(n for o in s.strip("[] ").split(";") for n in _nomes_rebaixados(o)))
    if _REL_NEGADO.search(s):
        return []
    if s.startswith("[") and s.count("[") == 1:   # a linha é toda uma nota ("[Bassa and Liberta relegated; ...]", ATG1-001)
        s = s.strip("[] ")
    # parêntese com o rebaixamento ("(after promotion/relegation playoff in which SV Independiente Caravel were relegated)",
    # ARU1-001) fica; os outros saem, mas o nome do clube entre parênteses fica como apelido ("Mike's Trading (Clarke's Hill)":
    # BRB1-002, resolvido por _resolve)
    s = re.sub(r"\(([^)]*\brelegated\b[^)]*)\)", r"; \1;", s, flags=re.I)
    s = re.sub(r"\[[^\]]*\]|\((?:\d|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|last|tied|on |after |as |"
               r"via |with |for |\w+ place)[^)]*\)", "", s, flags=re.I).strip()
    s = re.sub(r"^(?:\d{1,2}|-)\s*\.\s*", "", s)   # linha de tabela sem números ("11.Toni's Store Jugglers Relegated", VIN1-002)
    # linha de tabela que o leitor não lê ("-.Scorpión (Chinandega)  27  7  2 18 37-84 23  Relegated", NCA1-001; "8.ACS Zebbians
    # 14  [1 pt behind]  Relegated", DMA1-001): os números saem do nome
    s = re.sub(r"^([^\d\[]*?[A-Za-zÀ-ÿ.)'’])\s{2,}[\d\s\-:]+(?=\s{2,}|$)", r"\1  ", s)
    if not re.search(r"\brelegated\b", s, re.I) or re.search(r"\b(third|3rd)\s+level|from\s+second\s+level", s, re.I):
        return []
    if m := _REL_LISTA.match(s):
        nomes = re.sub(r"\s*\((?=[a-z])[^)]*\)", "", m.group("nomes"))
        return [n for n in re.split(r",\s*|\s+and\s+|\s*;\s*", nomes) if n.strip() and n.strip().lower() != "none"]
    if m := _REL_PERDEU.match(s):
        return [m.group("nome")]
    if re.match(r"^[^\d\[]+?\s{2,}(?:\[[^\]]*\]\s*)?relegated\b", s, re.I):   # linha de tabela sem números com a marca
        return [re.split(r"\s{2,}", s)[0].strip(" .")]
    saida = []
    for m in re.finditer(r"\b(?:(?:are|were|is|was|also|both|all|later|eventually|subsequently)\s+)*(?i:relegated)\b"
                         r"(?!\s+(?:to|from)\s+(?:the\s+)?(?:third|3rd|amateur|regional|\"?f[uú]tbol|second\s+level\s+to))", s):
        antes = s[:m.start()].rstrip()
        if re.search(r"\b(?:be|been|to|not|being|avoid\w*|escap\w*)$", antes, re.I):
            continue   # "were to be relegated", "not relegated", "avoid being relegated"
        saida += _sujeito(s, m.start())
    return list(dict.fromkeys(saida))


def _nomes_salvos(s: str) -> list[str]:
    """Nomes que a linha diz que ficaram depois de cair ("Cayon and Mantab were eventually retained", "Haggatt Hall readmitted",
    "it was decided to admit Haggatt Hall to the 2008 top level", "Nissan United relegated but reprieved")."""
    saida = []
    for m in _SALVO.finditer(s):
        if re.search(r"\bnot\s+relegated\b", m.group(0), re.I) and re.search(r"\b(?:to\s+be|were\s+to\s+be)\s*$", s[:m.start()], re.I):
            continue
        antes = s[:m.start()]
        if m.group(0).lower().startswith("relegated"):   # "Nissan United relegated but reprieved"
            saida += _sujeito(s, m.start())
        else:
            nomes = _sujeito(antes, len(antes.rstrip()))
            # "Excelsior and Transvaal were relegated because of their withdrawals, but readmitted" (suri26): o sujeito é o
            # do "relegated" de antes
            if not nomes and (rs := list(re.finditer(r"\b(?:were|was|are|is)\s+(?:\w+\s+)?relegated\b", antes, re.I))):
                nomes = _sujeito(antes, rs[-1].start())
            saida += nomes
    saida += [m.group("n") for m in _ADMITIDO.finditer(s)]
    return list(dict.fromkeys(saida))


def _perdedores_frase(s: str) -> list[str]:
    """Quem perdeu a repescagem, pela frase (ver _PERDEU_FRASE, _GANHOU_FRASE, _PERDEU_TITULO)."""
    saida = [m.group("n") for rx in (_PERDEU_TITULO, _PERDEU_FRASE, _GANHOU_FRASE) for m in rx.finditer(s)]
    return list(dict.fromkeys(n.strip(" .") for n in saida))


def _paragrafos(ls, ini: int, fim: int, fora: set[int]):
    """(linha, texto) dos parágrafos de texto do trecho: a linha e as de baixo recuadas que a continuam (uma nota "NB:" de várias
    linhas, NCA1-001; "Relegated:" com um nome por linha, CAY1-002), até 8. Linhas de tabela e de jogo não entram."""
    k = ini
    while k < fim:
        l = ls[k]
        if k in fora or not l.strip() or rsssf_concacaf.linha_tabela(l):
            k += 1
            continue
        partes, q = [l.strip()], k + 1
        while q < fim and q - k <= 8 and q not in fora:
            t = ls[q]
            if not t.strip() or not t.startswith("  ") or rsssf_concacaf.linha_tabela(t) or rsssf_concacaf._jogo(t) or \
                    t.strip().startswith("[") and not partes[0].startswith(("NB", "[")):
                break
            partes.append(t.strip())
            q += 1
        lista = re.match(r"^\s*(?:NB:\s*)?Relegated\s*:\s*$", partes[0], re.I)
        yield k, (partes[0] + " " + ", ".join(partes[1:])) if lista and len(partes) > 1 else " ".join(partes)
        k = q


def _linhas_fora(e, pag: str, ls) -> set[int]:
    """Linhas das tabelas que a liga tirou da edição (explicacoes.TABELAS_FORA, "página:linha" do início da tabela): não marcam
    rebaixado (GRN1-002: a "Original Final Table" de 2021/22)."""
    try:
        from explicacoes import TABELAS_FORA
    except ImportError:
        return set()
    fora: set[int] = set()
    for (temp, ref), _motivo in TABELAS_FORA.items():
        pg, _, n = ref.rpartition(":")
        if temp != e.temporada or pg != pag or not n.isdigit():
            continue
        k = int(n)
        while k < len(ls) and ls[k].strip():
            fora.add(k)
            k += 1
    return fora


def _resolve(nome: str, clube, ano: int, na_classif: set[str]) -> str | None:
    """Clube de um nome da frase: o nome, o apelido entre parênteses ("Mike's Trading (Clarke's Hill)"), o nome sem o
    parêntese e, por fim, o único clube da classificação cujo nome contém todas as palavras do nome ("Soweto" -> "Soweto
    United", CAY1-001)."""
    nome = nome.strip(" .;,")
    cands = [re.sub(r"\s*\([^)]*\)", "", nome).strip(), nome]
    if m := re.search(r"\(([^)]+)\)", nome):   # (por último: a cidade entre parênteses não é o clube)
        cands.append(m.group(1).strip())
    for c in cands:
        if c and (x := clube(c, ano)):
            return x
    ws = set(rsssf_concacaf.chave(re.sub(r"\s*\([^)]*\)", "", nome)).split()) - {"fc", "sc", "sv", "cs", "as", "us", "club", "the"}
    if not ws:
        return None
    achados = [c for c in na_classif if ws <= set(rsssf_concacaf.chave(c).split())]
    return achados[0] if len(achados) == 1 else None


def _clubes_da_edicao(x, clube) -> set[str]:
    """Clubes que jogam a edição x (tabelas e jogos das páginas dela), para a regra da linha de corte."""
    import ler_rsssf
    saida: set[str] = set()
    for pag, ini, fim in (x.trechos or x.tabelas):
        ls = ler_rsssf.linhas(pag)
        fim = fim if fim is not None else (ler_rsssf.fim_padrao(ls, ini or 0) if hasattr(ler_rsssf, "fim_padrao") else len(ls))
        for l in ls[ini or 0:fim]:
            if n := _nome_da_linha(l):
                nomes = [n]
            elif j := rsssf_concacaf._jogo(l):
                nomes = [j["a"], j["b"]]
            else:
                continue
            for n in nomes:
                if c := clube(re.sub(r"\s*\([^)]*\)?\s*$", "", n).strip(" ."), x.ano_inicio):
                    saida.add(c)
    return saida


def _abaixo_do_corte(ls, ini: int, fim: int, fora: set[int]) -> list[str]:
    """Nomes abaixo da última linha de corte de cada tabela do trecho (no máximo metade da tabela)."""
    saida = []
    k = ini
    while k < fim:
        if k in fora or not _nome_da_linha(ls[k]):
            k += 1
            continue
        bloco, cortes, q = [], [], k
        while q < fim and q not in fora and (_nome_da_linha(ls[q]) or (_CORTE.match(ls[q]) and bloco)):
            if _CORTE.match(ls[q]):
                cortes.append(len(bloco))
            else:
                bloco.append(_nome_da_linha(ls[q]))
            q += 1
        if cortes and 0 < cortes[-1] < len(bloco) and len(bloco) - cortes[-1] <= len(bloco) / 2:
            saida += bloco[cortes[-1]:]
        k = q
    return saida


def linha_sem_posicao(c: str, nota: str, fonte: str = "RSSSF (rebaixado fora da classificação parcial)") -> dict:
    """Linha de quem a página dá como rebaixado e não está na classificação (parcial): entra no fim, sem números, com a marca
    (D-38 e D-134; DMA1-001, GUF1-001, SKN1-003, BER1-003)."""
    return {"clube": c, "pos_pagina": None, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
            "ajuste": None, "obs": "relegated", "fonte": fonte, "nota": f"posição desconhecida; {nota}", "sem_posicao": True}


def posicao_csv(r: dict) -> int | None:
    """A posição que vai para o classificacao_final.csv: vazia na linha sem posição (RC5-193; o número de dentro, a última
    posição + 1, só serve para a ordem e não vai para o banco: o painel mostra a linha no fim, sem número)."""
    return None if r.get("sem_posicao") else r["pos"]


def _itens(v) -> list[tuple[str, str]]:
    return [] if not v else [v] if isinstance(v, tuple) else list(v)


def listas_rebaixados(linhas: list[dict], e, clube, reb: dict | None = None, nao: dict | None = None) -> None:
    """As listas da liga (explicacoes.REBAIXADOS_OUTRAS_FONTES e NAO_REBAIXADOS): temporada -> (nome, fonte) ou [(nome, fonte),
    ...] (vários clubes por edição: ARU1-001, BER1-002, CAY1-004). O rebaixado que não está na classificação entra no fim, sem
    números (linha_sem_posicao)."""
    for nome, fonte in _itens((reb or {}).get(e.temporada)):
        c = clube(nome, e.ano_inicio) or nome
        r = next((r for r in linhas if r["clube"] == c), None)
        if r is None:
            linhas.append(linha_sem_posicao(c, f"rebaixado: {fonte}"))
            continue
        if not REBAIXADO.search(r.get("obs") or ""):
            r["obs"] = f"{r.get('obs') or ''} relegated".strip()
        # (a nota da lista vai também quando o comum já marcou: "eventually Oyapock were relegated", guf-1 2009/10)
        if f"rebaixado: {fonte}" not in (r.get("nota") or ""):
            r["nota"] = "; ".join(x for x in (r.get("nota"), f"rebaixado: {fonte}") if x)
    for nome, motivo in _itens((nao or {}).get(e.temporada)):
        c = clube(nome, e.ano_inicio) or nome
        r = next(r for r in linhas if r["clube"] == c)
        if r.get("sem_posicao"):   # (a linha só existia pela marca: sem ela, sai; RC5-186, skn-1 2001/02 Blackburns)
            linhas.remove(r)
            continue
        r["obs"] = re.sub(r"\s*\(página da RSSSF\)", "", REBAIXADO.sub("", r.get("obs") or "")).strip()
        # (a nota genérica do comum sai: fica só o motivo da lista da liga, crc-1 1989/90)
        nota = re.sub(r"(;\s*)?não rebaixado: a página diz que foi mantido na divisão", "", r.get("nota") or "").strip("; ")
        r["nota"] = "; ".join(x for x in (nota, f"não rebaixado: {motivo}") if x)


def _perdedor_playoff(ls, ini: int, fim: int, clube, ano: int) -> set[str]:
    """Perdedor no agregado de cada playoff de rebaixamento ("Relegation Playoff" e os jogos logo abaixo: 1955 Uruguay x
    UCR, cos55)."""
    import rsssf_concacaf
    saida = set()
    for k in range(ini, min(fim, len(ls))):
        if not _TITULO_PLAYOFF_REB.match(ls[k].strip()):
            continue
        gols: dict[str, int] = {}
        pen: dict[str, int] = {}
        # o jogo na linha do título ("Promotion/Relegation Playoff 2000: Eagles bt Hard Rock", GRN1-001) e nas de baixo
        candidatas = []
        if ":" in ls[k] and (resto := ls[k].split(":", 1)[1].strip()):
            candidatas.append(resto)
        nb = False
        for q in range(k + 1, min(k + 16, len(ls))):
            s = ls[q].strip()
            if not s:
                nb = False
                continue
            if re.match(r"^((First|Second|Third)\s+Legs?|Replay|Playoff|Leg\s*\d|\[.*\])\b", s, re.I):
                continue
            if re.match(r"^NB\b", s, re.I) or (nb and ls[q].startswith("  ")):   # nota no começo do bloco (nica2014, NCA1-001)
                nb = True
                continue
            if not rsssf_concacaf._jogo(ls[q]):
                if re.match(r"^\s{2,}\[|^\s*\[", ls[q]):   # autores, data
                    continue
                break
            candidatas.append(ls[q])
        for l in candidatas:
            j = rsssf_concacaf._jogo(l)
            if not j:
                continue
            a, b = clube(j["a"], ano), clube(j["b"], ano)
            if not a or not b:
                continue
            gm, gv = j["gm"], j["gv"]
            if gm is None and j.get("especial") in ("wo_m", "wo_v"):   # "A bt B": só quem venceu
                gm, gv = (1, 0) if j["especial"] == "wo_m" else (0, 1)
            if gm is None:
                continue
            gols[a] = gols.get(a, 0) + gm
            gols[b] = gols.get(b, 0) + gv
            if j.get("pen_m") is not None:
                pen = {a: j["pen_m"], b: j["pen_v"]}
        if len(gols) == 2:
            (a, ga), (b, gb) = gols.items()
            if ga != gb:
                saida.add(b if ga > gb else a)
            elif pen and pen.get(a) != pen.get(b):
                saida.add(b if pen[a] > pen[b] else a)
    return saida


def nota_classificacao(r: dict, situacao: str) -> str:
    """Observação da linha da classificação: a punição/bônus de pontos da tabela publicada, a nota da linha (r["nota"]) e o
    rebaixamento de quem também é campeão ou vice (a coluna situação guarda um valor só; PAN1-005: Río Abajo 2014 e CAI La
    Chorrera 2015, vices do torneio e rebaixados pela tabela agregada). r["motivo_ajuste"] troca o texto da punição/bônus
    quando o ajuste tem outra causa (Honduras 1974: os pontos dos pênaltis nos empates, HON1-005)."""
    aj = (r.get("motivo_ajuste") or "punição/bônus de pontos (tabela publicada)") if r.get("ajuste") else ""
    return "; ".join(x for x in (aj, r.get("nota", ""),
                                 "rebaixado" if situacao in ("campeao", "vice") and REBAIXADO.search(r.get("obs") or "") else "")
                     if x)


def rebaixados_do_ano(linhas: list[dict], tabelas: list[dict], e=None, edicoes=None, clube=None) -> None:
    """Marca "Relegated" na observação de quem caiu (item 7 de "Antes da próxima coleta"; refeito em 11/12 pela
    reconferência, RC5-055/056/060/061/062):
    - a tabela acumulada do ano lida no trecho (Aggregate Table, Tabla Anual: mais jogos que a edição);
    - no trecho (ou na página só de tabelas) e, na última edição da página, no resto dela até o título da 2ª divisão:
      linhas de tabela com "Relegated" e as frases de `_nomes_rebaixados`;
    - o perdedor do playoff de rebaixamento (`_perdedor_playoff`), se a tabela da edição o marca "Relegation Playoff".
    Só marca clube que está na classificação da edição."""
    caidos = {x.get("clube") for tb in tabelas if tb.get("acumulada") for x in tb["linhas"]
              if x.get("clube") and REBAIXADO.search(x.get("obs") or "")}
    na_classif = {r["clube"] for r in linhas}
    fontes = (e.trechos or e.tabelas) if e is not None else []
    notas: dict[str, str] = {}   # clube -> nota da linha (regra que marcou, além da palavra "Relegated")
    if e is not None and edicoes and clube and fontes:
        import ler_rsssf
        fim_liga0 = getattr(ler_rsssf, "FIM_REBAIXADOS", None)   # título que acaba a divisão na página (BER1-001, GLP1-001)
        # classificação parcial (só o campeão e o vice, a página sem a tabela): quem a página dá como rebaixado entra no fim
        parcial = bool(e.sem_jogos or e.incompleta or len(linhas) <= 3)
        nomes: set[str] = set()       # da linha da tabela (o parêntese é a cidade)
        nomes_txt: set[str] = set()   # das frases (o parêntese pode ser o clube: "Mike's Trading (Clarke's Hill)")
        do_trecho: set[str] = set()   # nomes achados no trecho da edição (podem entrar sem posição na classificação parcial)
        perdedores: set[str] = set()
        frase: set[str] = set()       # perdeu a repescagem, pela frase
        salvos: set[tuple[str, int, str]] = set()   # (página, linha, nome)
        velhos: set[tuple[str, int]] = set()           # frases de salvo que falam da temporada anterior
        salvos_caiu: set[str] = set()   # salvos que a mesma frase diz que caíram ("were relegated ..., but readmitted")
        ultimo_cai = False
        corte: list[str] = []
        punicoes: list[str] = []   # frases de punição ou bônus de pontos (para o motivo do ajuste da tabela)
        for pag, ini, fim in fontes:
            ls = ler_rsssf.linhas(pag)
            ini = ini or 0
            if fim is None:
                fim = ler_rsssf.fim_padrao(ls, ini) if hasattr(ler_rsssf, "fim_padrao") else len(ls)
            # (regex, ou função da página: em Bermudas "First Division" é a 2ª divisão só quando a página tem a "Premier Division")
            fim_liga = fim_liga0(pag, ls) if callable(fim_liga0) else fim_liga0
            # (só os trechos das outras edições: a mesma edição pode ter dois trechos na página, cuw 2014-2016)
            ultima = not any(t[0] == pag and (t[1] or 0) > ini for x in edicoes if x is not e for t in (x.trechos or x.tabelas))
            fim2 = fim
            if ultima:   # o resto da página até o título da 2ª divisão (tabela acumulada, repescagem, notas)
                # (título é linha sem recuo: "    second level runners-up" de uma nota não acaba nada, NCA1-001)
                fim2 = next((q for q in range(fim, len(ls)) if ls[q].strip() and not ls[q].startswith("  ") and
                             ((not re.search(r"\d", re.sub(r"\s+\d{4}(?:\s*[/-]\s*\d{2,4})?:?\s*$", "", ls[q]))
                               and _SEGUNDA.match(ls[q].strip())) or _TITULO_TEMPORADA.match(ls[q].strip())
                              or (fim_liga and re.match(fim_liga, ls[q].strip())))), len(ls))
            if fim_liga:   # o fim da divisão também dentro do trecho (a página segue com as outras divisões)
                fim2 = next((q for q in range(ini + 1, fim2) if ls[q].strip() and not ls[q].startswith("  ") and
                             re.match(fim_liga, ls[q].strip())), fim2)
                fim = min(fim, fim2)
            fora = _linhas_fora(e, pag, ls)
            for k in range(ini, fim2):
                if k in fora:
                    continue
                r = rsssf_concacaf.linha_tabela(ls[k])
                if r and REBAIXADO.search(r["obs"] or ""):
                    nomes.add(r["nome"])
                    if k < fim:
                        do_trecho.add(r["nome"])
            for k, txt in _paragrafos(ls, ini, fim2, fora):
                ns = _nomes_rebaixados(txt)
                nomes_txt.update(ns)
                if k < fim:
                    do_trecho.update(ns)
                ss = _nomes_salvos(txt)
                salvos.update((pag, k, n) for n in ss)
                anos = [int(a) for a in re.findall(r"\b(1[89]\d\d|20\d\d)\b", txt)]
                if ss and anos and max(anos) <= e.ano_inicio:
                    velhos.add((pag, k))
                if re.search(r"\brelegated\b", txt, re.I):
                    salvos_caiu.update(ss)
                frase.update(_perdedores_frase(txt))
                if _PUNICAO.search(txt):
                    punicoes.append(txt)
                if _ULTIMO_CAI.search(txt) and not _REL_NEGADO.search(txt):
                    ultimo_cai = True
            if getattr(ler_rsssf, "CORTE_REBAIXA", False):
                corte += _abaixo_do_corte(ls, ini, fim2, fora)
            if ultima:   # o rebaixamento sai no fim da temporada (o Sporting perdeu o 1º playoff de 2020/21 e se salvou no 2º)
                perdedores |= _perdedor_playoff(ls, ini, fim2, clube, e.ano_inicio)
        desistiu = set()
        for pag, ini, fim in fontes:
            for l in ler_rsssf.linhas(pag)[ini or 0:]:
                if m := re.match(r"^\s*(?:\d{1,2}|-)?\s*\.?\s*(\S.*?)\s+withdr", l, re.I):
                    if c := clube(m.group(1).strip(" ."), e.ano_inicio):
                        desistiu.add(c)
        # (em ordem: os conjuntos mudam de ordem a cada execução, e os sem posição entram no fim nessa ordem; lca-1 2016)
        achados = [(n, clube(re.sub(r"\s*\([^)]*\)?\s*$", "", n).strip(" ."), e.ano_inicio)) for n in sorted(nomes)] + \
                  [(n, _resolve(n, clube, e.ano_inicio, na_classif)) for n in sorted(nomes_txt)]
        for n, c in achados:
            if c:
                caidos.add(c)
                # clube que desistiu sem jogar (" -.Zacapa  withdrew", guat2025) e a página diz que caiu: entra no fim, sem números
                if c not in na_classif and c in desistiu:
                    linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                                   "ajuste": None, "obs": "withdrew", "fonte": "RSSSF (desistiu; a página diz que caiu)"})
                    na_classif.add(c)
                elif c not in na_classif and parcial and n in do_trecho:
                    linhas.append(linha_sem_posicao(c, "a página dá como rebaixado"))
                    na_classif.add(c)
        no_playoff = {r["clube"] for r in linhas if re.search(r"relegation play-?off", r.get("obs") or "", re.I)}
        # (sem marca de repescagem na tabela, vale o perdedor de quem está na classificação: o outro é da 2ª divisão)
        caidos |= perdedores & no_playoff if no_playoff else perdedores
        for n in frase:
            if (c := _resolve(n, clube, e.ano_inicio, na_classif)) and c in na_classif:
                caidos.add(c)
                notas.setdefault(c, "perdeu a repescagem (página da RSSSF)")
        if ultimo_cai:   # "bottom team relegated": o último com números (quem desistiu fica fora)
            ult = next((r for r in reversed(linhas) if r.get("j") is not None and not re.search(r"withdr", r.get("obs") or "", re.I)), None)
            if ult:
                caidos.add(ult["clube"])
                notas.setdefault(ult["clube"], "último colocado; a página: \"bottom team relegated\"")
        if corte and edicoes:
            depois = sorted((x for x in edicoes if x.ano_inicio > e.ano_inicio or (x.ano_inicio == e.ano_inicio and x.ano_fim > e.ano_fim)),
                            key=lambda x: (x.ano_inicio, x.ano_fim))
            seguinte = _clubes_da_edicao(depois[0], clube) if depois else set()
            if len(seguinte) >= 6:   # (a edição seguinte com a tabela inteira: só o campeão não diz quem ficou)
                for n in corte:
                    c = _resolve(re.sub(r"\s*\([^)]*\)?\s*$", "", n).strip(" ."), clube, e.ano_inicio, na_classif)
                    if c and c in na_classif and c not in seguinte and c not in caidos:
                        caidos.add(c)
                        notas.setdefault(c, f"abaixo da linha de corte da tabela da RSSSF; não joga a {depois[0].temporada}")
        for pag_s, k_s, n in sorted(salvos):
            if c := _resolve(n, clube, e.ano_inicio, na_classif):
                # (frase com data até o ano de início da edição fala da temporada anterior: "Haggatt Hall readmitted on Feb 16,
                # 2008" na página de 2008 é a volta depois de cair em 2007, não desfaz a marca de 2008; BRB1-006)
                if (pag_s, k_s) in velhos:
                    continue
                caidos.discard(c)
                if c not in na_classif and c in desistiu and n in salvos_caiu:
                    linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                                   "ajuste": None, "obs": "withdrew", "fonte": "RSSSF (desistiu; a página diz que caiu e voltou)"})
                    na_classif.add(c)
                for r in linhas:
                    if r["clube"] == c and REBAIXADO.search(r.get("obs") or ""):
                        r["obs"] = re.sub(r"\s*\(página da RSSSF\)", "", REBAIXADO.sub("", r.get("obs") or "")).strip()
                        r["nota"] = "; ".join(x for x in (r.get("nota"), "não rebaixado: a página diz que foi mantido na divisão") if x)
        # ajuste de pontos da tabela (pontos da página diferentes da conta V-E-D) sem punição nem bônus na página: é a página que
        # não fecha (erro de digitação, pontos de outra fase), não "punição/bônus" (BER1-008, ARU1-002)
        for r in linhas:
            if r.get("ajuste") and not r.get("motivo_ajuste"):
                ws = set(rsssf_concacaf.chave(r["clube"]).split()) - {"fc", "sc", "sv", "cs", "as", "us", "club", "the", "united"}
                da_linha = re.search(r"\[\s*[-+]\s*\d+\s*\]|deduct|penal|bonus|\*", r.get("obs") or "", re.I)
                da_frase = any(ws & set(rsssf_concacaf.chave(p).split()) for p in punicoes)
                if not (da_linha or da_frase):
                    r["motivo_ajuste"] = "os números da página não fecham com os pontos (a página não fala em punição)"
    for r in linhas:
        if r["clube"] in caidos and r["clube"] in na_classif and not REBAIXADO.search(r.get("obs") or ""):
            r["obs"] = ((r.get("obs") or "") + " Relegated (página da RSSSF)").strip()
            if r["clube"] in notas:
                r["nota"] = "; ".join(x for x in (r.get("nota"), notas[r["clube"]]) if x)


_TITULO_TABELA = re.compile(r"^(Final |Top Final |Reported |Aggregate )?Table\b.*:?\s*$", re.I)
# nome: palavras separadas por um espaço só (as colunas vêm separadas por vários)
_LINHA_PONTOS = re.compile(r"^\s*(?P<pos>\d{1,2}|-)\s*\.\s*(?P<nome>[A-Za-zÀ-ÿ'’&.()\-?]+(?: [A-Za-zÀ-ÿ'’&.()\-?]+)*)"
                           r"(?:\s+(?P<j>\d{1,3}))?(?:\s+(?P<pts>\d{1,3}))?(?:\s+(?P<obs>[^\d\s].*))?\s*$")


_LINHA_VED = re.compile(r"^\s*(?P<pos>\d{1,2}|-)\s*\.\s*(?P<nome>[A-Za-zÀ-ÿ'’&.()\-?]+(?: [A-Za-zÀ-ÿ'’&.()\-?]+)*)\s+(?P<j>\d{1,3})"
                        r"\s+(?P<v>\d{1,3})\s+(?P<e>\d{1,3})\s+(?P<d>\d{1,3})\s+(?P<pts>-?\d{1,3})(?:\s+(?P<obs>[^\d\s].*))?\s*$")


def _linha_ved(s: str) -> dict | None:
    """Linha de tabela com J V E D e pontos, sem os gols (" 1.Transvaal  18  14  3  1   31  Champions")."""
    m = _LINHA_VED.match(s)
    if not m:
        return None
    g = m.groupdict()
    return {"pos": int(g["pos"]) if g["pos"] != "-" else None, "nome": g["nome"], "j": int(g["j"]), "v": int(g["v"]),
            "e": int(g["e"]), "d": int(g["d"]), "pts": int(g["pts"]), "obs": g["obs"] or ""}


def tabela_so_pontos(ls, ini: int, fim: int, clube, ano: int, fonte: str, titulo: re.Pattern = _TITULO_TABELA,
                     misturada: bool = False) -> list[dict]:
    """Tabela final só com pontos (e às vezes os jogos), ou só com a ordem, logo abaixo de um título "Final Table" /
    "Table [only points totals of top-4 confirmed]": "1.Defence Force  28   64", "1.Arnett Gardens (Kingston)  54",
    " 5.Defence Force" (TRI1-003, TRI1-007, JAM1-003, CUW1-005). Devolve as linhas no formato da classificação (V, E, D e
    gols vazios), a maior das tabelas do trecho (4 linhas ou mais), ou [] se não há. `titulo`: o título que abre a tabela
    (a Costa Rica 1992/93 abre por "First Stage.", CRC1-010). `misturada`: aceita também, na mesma tabela, a linha completa e
    a linha com V, E e D sem os gols (Suriname 1956, 1973/74: " 1.Transvaal  18  14  3  1   31  Champions"; SUR1-003,
    RC5-066)."""
    melhor: list[dict] = []
    for i in range(ini, min(fim, len(ls))):
        if not titulo.match(ls[i].strip()):
            continue
        rows, k = [], i + 1
        while k < min(fim, len(ls)) and not ls[k].strip():
            k += 1
        while k < min(fim, len(ls)):
            s = ls[k].rstrip()
            if re.match(r"^\s*[-=_ ]+$", s) and s.strip():
                k += 1
                continue
            m = _LINHA_PONTOS.match(s)
            if (not m or not s.strip()) and misturada and s.strip():
                if (t := rsssf_concacaf.linha_tabela(s)) or (t := _linha_ved(s)):
                    c = clube(re.sub(r"\s*\([^)]*\)?\s*$", "", t["nome"]).strip(), ano)
                    rows.append({"clube": c, "pos": t.get("pos"), "nome": t["nome"], "j": t["j"], "v": t["v"], "e": t["e"],
                                 "d": t["d"], "gp": t.get("gp"), "gc": t.get("gc"), "pts": t["pts"],
                                 "obs": (t.get("obs") or "").strip(), "fonte_linha": k})
                    k += 1
                    continue
            if not m or not s.strip():
                break
            j, pts = m.group("j"), m.group("pts")
            if j and not pts:   # um número só: são os pontos
                j, pts = None, j
            c = clube(re.sub(r"\s*\([^)]*\)?\s*$", "", m.group("nome")).strip(), ano)
            rows.append({"clube": c, "pos": int(m.group("pos")) if m.group("pos") != "-" else None, "nome": m.group("nome"),
                         "j": int(j) if j else None, "v": None, "e": None, "d": None, "gp": None, "gc": None,
                         "pts": int(pts) if pts else None, "obs": (m.group("obs") or "").strip(), "fonte_linha": k})
            k += 1
        if len(rows) >= 4 and all(r["clube"] for r in rows) and len(rows) > len(melhor):
            melhor = rows
    for r in melhor:
        r["fonte"] = fonte
    return melhor


_FASES_FORA_DA_LIGA = ("Desempate", "Repescagem", "Final", "Grande final", "Semifinal", "Quartas de final", "Oitavas de final", "Disputa do")


def completar(linhas: list[dict], clubes: list[str], calc: dict, tabelas: list[dict], jogos: list[dict], pontos,
              parcial: bool) -> None:
    """Clube que jogou a fase de liga e ficou fora da classificação (a tabela escolhida tem só os de cima: "Top Final
    Table" do Suriname, SUR1-003) entra depois dos que estão nela: com todos os jogos na edição, pela soma deles (pontos,
    saldo, gols pró); com parte dos jogos, só pela maior tabela da página que o tenha, na ordem dela (a soma de poucos jogos
    conhecidos não é campanha). Quem só jogou repescagem ou mata-mata (clube da 2ª divisão) não entra."""
    if not linhas:
        return
    na_liga = {c for j in jogos if not str(j.get("fase") or "").startswith(_FASES_FORA_DA_LIGA) for c in (j.get("m"), j.get("v")) if c}
    dentro = {r["clube"] for r in linhas}
    faltam = [c for c in clubes if c not in dentro and c in na_liga]
    if not faltam:
        return
    novas = []
    if parcial and len(dentro) >= 3:   # só o campeão (e o vice) da lista: uma tabela do meio do ano não completa nada
        # só a tabela que tem também todos os que já estão na classificação (a versão completa da mesma tabela; uma tabela
        # de outra fase ou de outra divisão não serve)
        cheias = [tb for tb in tabelas if not tb.get("acumulada") and dentro <= {x.get("clube") for x in tb["linhas"]}]
        # (no empate, a de mais jogos: a tabela final da fase, não a do meio dela; sur 1975/76, SUR1-003)
        for tb in sorted(cheias, key=lambda tb: (-len(tb["linhas"]), -sum(x.get("j") or 0 for x in tb["linhas"])))[:1]:
            for x in tb["linhas"]:
                if x.get("clube") in faltam:
                    novas.append({"clube": x["clube"], "pos_pagina": None, "j": x.get("j"), "v": x.get("v"), "e": x.get("e"),
                                  "d": x.get("d"), "gp": x.get("gp"), "gc": x.get("gc"), "pts": x.get("pts"), "ajuste": None,
                                  "obs": x.get("obs") or "", "fonte": f"RSSSF ({tb.get('fonte', '')}, tabela de outro momento)"})
                    faltam.remove(x["clube"])
    resto = []
    for c in ([] if parcial else faltam):   # com parte dos jogos, a soma deles não é campanha: só entra quem está numa tabela
        x = calc.get(c, [0] * 6)
        if not x[0]:   # sem jogo que conte (anulado, não disputado)
            continue
        resto.append({"clube": c, "pos_pagina": None, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5],
                      "pts": pontos(x[1], x[2], x[3]), "ajuste": 0, "obs": "",
                      "fonte": "calculada (soma dos jogos: o clube não está na tabela publicada)"})
    resto.sort(key=lambda r: (-r["pts"], -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
    linhas.extend(novas + resto)


def posicao_da_pagina(linhas: list[dict]) -> None:
    """Edição só com a tabela da página (ou com parte dos jogos): a posição é a publicada, com os buracos dela ("1.Transvaal
    Champions / . / 6.Robinhood": o Robinhood é 6º, não vice; SUR1-001). Vale quando toda linha tem a posição da página
    (o campeão da lista, sem linha na tabela, fica em 1º) e ela só cresce; senão fica a numeração seguida."""
    # (o rebaixado sem posição, linha_sem_posicao, fica de fora e vai para o fim, depois da maior posição)
    com = [r for r in linhas if not r.get("sem_posicao")]
    pos = [r.get("pos_pagina") for r in com]
    if not com or not any(pos):
        return
    if pos[0] is None:
        pos[0] = 1
    if None in pos or any(b <= a for a, b in zip(pos, pos[1:])) or pos == list(range(1, len(pos) + 1)):
        return
    for r, p in zip(com, pos):
        r["pos"] = p
    for k, r in enumerate((r for r in linhas if r.get("sem_posicao")), pos[-1] + 1):
        r["pos"] = k


def _vencedor(j: dict) -> str | None:
    """Vencedor de um jogo de pacote ({"m", "v", "gm", "gv", "j": Jogo com pen_m/pen_v})."""
    gm, gv = j.get("gm"), j.get("gv")
    if gm is None or gv is None:
        # W.O. (e "bt"/"lt") sem placar: o vencedor é conhecido (disputa do 3º lugar por W.O., nca-1 1999/00)
        return j["m"] if j.get("esp") == "wo_m" else j["v"] if j.get("esp") == "wo_v" else None
    if gm == gv and j.get("j") is not None and j["j"].pen_m is not None and j["j"].pen_v is not None:
        gm, gv = j["j"].pen_m, j["j"].pen_v
    return j["m"] if gm > gv else j["v"] if gv > gm else None


def _sem_desempates(calc: dict, jogos: list[dict]) -> dict:
    """calc menos os jogos das fases que começam por "Desempate" (a mesma conta do conferir.soma de cada liga). Jogo de
    mata-mata que a página chama de "Playoff" (o Arcahaie 1-2 Don Bosco que deu o título do Clôture 2018 do Haiti, RC5-113)
    não é desempate: a liga dá a ele a fase do mata-mata (Final, Semifinal). Grupo do rebaixamento também não (RC5-111)."""
    out = {c: list(x) for c, x in calc.items()}
    for j in jogos:
        if not str(j.get("fase") or "").startswith("Desempate") or j.get("esp") in ("anulado", "n/p", "abd"):
            continue
        gm, gv = j.get("gm"), j.get("gv")
        if j.get("esp") in ("wo_m", "wo_v"):
            res = 1 if j["esp"] == "wo_m" else -1
            gm, gv = (0, 0) if gm is None else (gm, gv)
        elif gm is None or gv is None:
            continue
        else:
            res = (gm > gv) - (gm < gv)
        for a, ga, gb, r_ in ((j.get("m"), gm, gv, res), (j.get("v"), gv, gm, -res)):
            x = out.get(a)
            if not x or x[0] <= 0:
                continue
            x[0] -= 1
            x[1 + (0 if r_ > 0 else 1 if r_ == 0 else 2)] -= 1
            x[4] -= ga
            x[5] -= gb
    return out


def d02(linhas: list[dict], nivel: dict, calc: dict, campeao: str | None, vice: str | None, tabelas: list[dict],
        pontos, jogos: list[dict] | None = None) -> list[dict]:
    """linhas: a classificação montada pela liga (ordem da tabela publicada ou calculada); nivel: fase alcançada por clube;
    calc: clube -> [J, V, E, D, GP, GC] de todos os jogos; tabelas: p["tabelas"] da liga ({"t": Tabela, "linhas": [...]});
    jogos: p["jogos"], para a disputa do 3º lugar (o vencedor fica em 3º, JAM1-002)."""
    terceiro = {_vencedor(j) for j in (jogos or []) if j.get("fase") == "Disputa do 3º lugar"} - {None}
    if not linhas or not campeao:
        return linhas
    niv = {r["clube"]: nivel.get(r["clube"], 0) for r in linhas}
    # ninguém foi mais longe que o campeão (jogo de rebaixamento rotulado como desempate do título não sobe o clube)
    teto = niv.get(campeao, max(niv.values()))
    niv = {c: min(n, teto) for c, n in niv.items()}
    # tabela publicada de uma parte da edição (um torneio de 22 jogos numa temporada de 44, CRC1-001): a maioria dos clubes
    # jogou mais do que ela mostra; aí a ordem da fase de liga sai da soma de todos os jogos, não da tabela
    parcial = sum(1 for r in linhas if r.get("j") is not None and (calc.get(r["clube"]) or [0])[0] > r["j"]) * 2 > len(linhas)
    if len(set(niv.values())) <= 1 and not parcial:
        return linhas
    base = min(niv.values())
    ordem0 = {r["clube"]: k for k, r in enumerate(linhas)}
    # números de todos os jogos para quem jogou mais do que a tabela mostra (os jogos do mata-mata), menos os das fases que
    # não contam ("Desempate - final de turno", "Desempate do rebaixamento"...: RC5-063)
    calc = _sem_desempates(calc, jogos or [])
    for r in linhas:
        x = calc.get(r["clube"])
        if x and r.get("j") is not None and x[0] > r["j"]:
            aj = r.get("ajuste") or 0
            # pontos: os da tabela + os dos jogos a mais; assim fica a pontuação da página onde ela não sai de V-E-D
            # (MLS 1996 e 1999: vitória nos pênaltis vale 1 e a derrota 0, USA1-008); nos outros casos dá o mesmo
            if None not in (r.get("pts"), r.get("v"), r.get("e"), r.get("d")):
                pts = r["pts"] + pontos(x[1] - r["v"], x[2] - r["e"], x[3] - r["d"])
            else:
                pts = pontos(x[1], x[2], x[3]) + aj
            r.update(j=x[0], v=x[1], e=x[2], d=x[3], gp=x[4], gc=x[5], pts=pts)
            if "jogos da fase final" not in r["fonte"]:
                r["fonte"] = r["fonte"].rstrip(")") + " + jogos da fase final)" if r["fonte"].endswith(")") else r["fonte"] + " + jogos da fase final"
    # ordem dentro de uma fase final em liga: a tabela dessa fase que tem todos os clubes do grupo
    por_nivel: dict[int, set] = {}
    for c, n in niv.items():
        por_nivel.setdefault(n, set()).add(c)
    ordem_fase: dict[str, int] = {}
    for n, grupo in por_nivel.items():
        if n == base or len(grupo) < 2:
            continue
        cands = [tb for tb in tabelas if getattr(tb.get("t"), "fase", "") and
                 grupo <= {x.get("clube") for x in tb["linhas"]} and len(tb["linhas"]) <= len(grupo) + 2]
        if cands:
            tb = max(cands, key=lambda tb: sum(x.get("j") or 0 for x in tb["linhas"]))
            for k, x in enumerate(tb["linhas"]):
                if x.get("clube") in grupo:
                    ordem_fase[x["clube"]] = k

    def chave(r):
        c = r["clube"]
        n = niv[c]
        if n == base and not parcial:
            dentro = (ordem0[c],)
        elif c in ordem_fase:
            dentro = (ordem_fase[c],)
        else:
            # pontos por jogo, depois saldo e gols pró por jogo: quem parou na mesma fase pode ter jogado grupos de tamanhos
            # diferentes (D-247, 26/12)
            pj = lambda v: Fraction(v or 0, r["j"]) if r.get("j") else Fraction(0)
            dentro = (-pj(r.get("pts")), -pj((r.get("gp") or 0) - (r.get("gc") or 0)), -pj(r.get("gp")), ordem0[c])
        return (-n, c not in terceiro) + dentro

    novas = sorted(linhas, key=chave)
    topo = [r for r in novas if r["clube"] == campeao]
    if not vice or not any(r["clube"] == vice for r in novas) or vice == campeao:
        vice = next((r["clube"] for r in novas if r["clube"] != campeao), None)
    topo += [r for r in novas if r["clube"] == vice]
    return topo + [r for r in novas if r["clube"] not in (campeao, vice)]
