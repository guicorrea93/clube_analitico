"""Lê o trecho de cada edição nas páginas da RSSSF com o leitor comum (rsssf_sul): as do 3º nível em
data/coleta/arg-3/rsssf/ (arg3-*) e as anuais de 2010/11 em diante em data/coleta/arg-1/rsssf/ (arg20*, só leitura). Copiado
do leitor da arg-2 (mesmas páginas anuais, mesmo autor nas antigas); a promoção é contra a 2ª divisão.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}.
Uso direto: python coleta/arg-3/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

import re
import sys
import tempfile
from collections import Counter
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(AQUI))
import rsssf_sul  # noqa: E402
from edicoes import EDICOES, FIM_PADRAO, PASTA_ARG1, PASTA_DADOS, Edicao  # noqa: E402
from explicacoes import CONSERTA_TEXTO, TABELAS_FORA  # noqa: E402

PASTA = PASTA_DADOS / "rsssf"
DATAS: dict[tuple[str, int], str] = {}   # (página, linha) -> data tirada do começo da linha (2004/05)

# fases reconhecidas pelo título (a primeira que casa vale); vale para todas as edições. Os títulos dentro do playoff pelo
# 2º acesso ("reducido") e da promoção contra a 1ª divisão ganham o prefixo do bloco em linhas() ("Reducido: Semifinals").
FASES = [
    # título do campeonato (no alto da seção ou depois do índice): volta à fase regular
    (r"^(Regular Season|Campeonato de Primera|Primera B Nacional|Primera Nacional|Nacional B)\b", ""),
    (r"^Reducido: (Preliminary Round|First Round|First Stage|Primera fase)\b", "Reducido: 1ª fase"),
    (r"^Reducido: (Second Round|Second Stage|Segunda fase)\b", "Reducido: 2ª fase"),
    (r"^Reducido: (Third Round|Third Stage|Tercera fase)\b", "Reducido: 3ª fase"),
    (r"^Reducido: (Round of 16|Eighth|Octavos)", "Reducido: oitavas de final"),
    (r"^Reducido: (Quarter|Cuartos)", "Reducido: quartas de final"),
    (r"^Reducido: Semi", "Reducido: semifinal"),
    (r"^Reducido: Final", "Reducido: final"),
    (r"^Reducido:", "Reducido"),
    (r"^Promoção:", "Desempate da promoção (contra a 2ª divisão)"),
    (r"^(\d+(st|nd|rd|th) and \d+(st|nd|rd|th) positions playoff|Promotion Playoff:?$)", "Reducido"),
    # torneios dentro da temporada (Nacional B 1995/96, 2002/03 a 2006/07): fases com tabela própria
    (r"^(Torneo )?Apertura( \d{4}(/\d{2,4})?)?\s*$", "Apertura"),
    (r"^(Torneo )?Clausura( \d{4}(/\d{2,4})?)?\s*$", "Clausura"),
    (r"^(Round of 16|Octavos de final|1/8 Final|Eighth[- ]?finals?)\b", "Oitavas de final"),
    (r"^(Quarter[- ]?finals?|Quarterfinal round|Cuartos de final|Quarter Final)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?|Semifinal round|Semifinales)\b", "Semifinal"),
    (r"^(Final(?!\s*(Table|Tournament|Group|Standing|phase|stage|Round))|Grand Final|Finals?\s*[–-]\s*(first|second) leg|"
     r"Final matches|Championship Final|Final \[|First Promotion Playoff|Championship Playoff|Champions?hip Final)", "Final"),
    (r"^(First place playoffs?|Playoff to define the first|Desempate|Tie-?break)", "Desempate do título"),
    (r"^Fourth places? playoff", "Desempate do 4º lugar"),   # 1996/97: entre os 4ºs das subzonas, pela vaga no grupo final
    (r"^(Second [Pp]lace [Pp]layoffs?|Runner-up playoff|Playoff to define the runner-up)", "Desempate do 2º lugar"),
    (r"^(\d+(st|nd|rd|th)\.? place playoffs?|Relegation [Pp]layoffs?|Relegation [Mm]atch|RELEGATION PLAYOFF)", "Desempate do rebaixamento"),
    (r"^(Final Tournament|FINAL TOURNAMENT|Final Group|Championship Group|Zona Campeonato|Championship$)", "Fase final"),
    (r"^(Relegation Group|Zona Permanencia|Relegation\s*$)", "Grupo do rebaixamento"),
    (r"^(PROMOTION TOURNAMENT|Promotion Tournament|Primera B\s+Promotional\s+Tournament)", "Torneio de promoção"),
]

# blocos cujos títulos internos ganham prefixo: (regex do título que abre o bloco, prefixo)
_BLOCOS = [
    (r"(?i)^(playoff\s+for (the )?second promotion|second promotion playoff|tournament for the second promotion|"
     r"playoff tournament for an additional promotion|tournament for an additional promotion|torneo\s*[“\"]?reducido|reducido|"
     r".*\b2(º|nd|do\.?) (ascenso|promotion)|for the second promotion place)", "Reducido"),
    # promoção contra a 1ª divisão ("Third and Fourth Promotion/Relegation Playoff" de 1999/00 a 2002/03); os títulos sem o
    # nível ("Promotion/Relegation Playoff" de 2004/05 a 2006/07) servem também ao playoff contra a 3ª: vão por Edicao.zonas
    (r"(?i)^(promotion/relegation playoffs? 1st/2nd|promotion playoff:?$|promoci[oó]n|third and fourth promotion)", "Promoção"),
]
# título que fecha o bloco (volta aos títulos sem prefixo)
_FECHA_BLOCO = (r"(?i)^(relegation|promotion/relegation playoffs? 2nd|playoff to confirm|reclassification|third and fourth|"
                r"regular season|campeonato de primera|primera b nacional|primera nacional|nacional b|second level)")
# títulos de subfase dentro de um bloco
_SUBFASE = r"(?i)^(preliminary round|first round|second round|third round|first stage|second stage|third stage|round of 16|" \
           r"quarter[- ]?finals?|semi[- ]?finals?|final(?!\s*(table|standings))|primera fase|segunda fase|tercera fase|octavos|cuartos|" \
           r"semifinales)\b"


def _texto(arq: Path) -> list[str]:
    """rsssf_sul.texto, também para as páginas em UTF-16 (arg2-61)."""
    b = arq.read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        with tempfile.TemporaryDirectory() as d:
            novo = Path(d) / arq.name
            novo.write_bytes(b.decode("utf-16").encode("utf-8"))
            return rsssf_sul.texto(novo)
    return rsssf_sul.texto(arq)


def _arquivo(pagina: str) -> Path:
    return PASTA / f"{pagina}.html" if pagina.startswith("arg3") else PASTA_ARG1 / f"{pagina}.html"


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e os
    títulos de dentro do reducido e da promoção com prefixo."""
    ls = [l.replace("–", "-").replace("—", "-") for l in _texto(_arquivo(pagina))]
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in ls[n], f"{pagina}:{n} mudou: {ls[n]!r}"
            ls[n] = "" if depois is None else ls[n].replace(antes, depois)   # None: a linha toda sai (jogo repetido)
    for k, l in enumerate(ls):
        # 1981: posição do time na tabela entre chaves ("{12} Quilmes   1-1   Almirante Brown   {6}")
        l = re.sub(r"\{\d{1,2}\}", lambda m: " " * len(m.group(0)), l)
        # 2014: marca de acesso ("^") ou de promoção ("P") antes da posição na tabela
        l = re.sub(r"^[\^PRSF] (?=\s*\d{1,2}\.)", "  ", l)   # (arg-3, 2014: também "R", "S", "F")
        # 2004/05: data no começo da linha do jogo ("01/10/04: Juventud Antoniana 0-0 Defensores"): vai para DATAS
        if m := re.match(r"^(\d{2})/(\d{2})/(\d{2}): ", l):
            DATAS[(pagina, k)] = f"20{m.group(3)}-{m.group(2)}-{m.group(1)}"
            l = " " * len(m.group(0)) + l[len(m.group(0)):]
        # ARG3-001 (23/12/2026): as tabelas do Apertura, do Clausura e a "Total" de 2004/05 trazem a posição sem ponto
        # (" 1 Tigre   20 12 ..."), que o leitor comum não lê como tabela
        if pagina == "arg3-05" and 12 <= k <= 83:
            l = re.sub(r"^(\s*\d{1,2}) (?=[A-Z])", r"\1.", l)
        # ARG3-014/022: "[Bye]" (o clube de folga na rodada, 2014) logo abaixo de um jogo virava autor de gol
        if l.strip() == "[Bye]":
            l = ""
        ls[k] = l
    # páginas anuais (2016...): estádio, cidade ou nota depois do visitante, sem colchetes, numa coluna fixa; com o nome
    # longo ("C. y Biblioteca Ramón Santamarina Tres de Febrero, ...") só um espaço separa os dois: corta na coluna
    if pagina.startswith("arg20"):
        cols: Counter = Counter()
        for l in ls:
            if (m := re.match(r"^(.*?\S\s{2,}\d{1,2}-\d{1,2}\s{2,}\S.*?)\s{3,}(\S.*)$", l)) and rsssf_sul._jogo(m.group(1)):
                cols[len(l) - len(m.group(2))] += 1
        col = cols.most_common(1)[0][0] if cols and cols.most_common(1)[0][1] >= 20 else None
        for k, l in enumerate(ls):
            if col and len(l) > col and l[col - 1] == " " and l[col] != " " and "[" not in l[:col] \
                    and rsssf_sul._jogo(l[:col]) and re.search(r"\d-\d", l[:col]):
                ls[k] = f"{l[:col].rstrip()}   [{l[col:].strip()}]"
            elif (m := re.match(r"^(.*?\S\s{2,}\d{1,2}-\d{1,2}\s{2,}\S.*?)\s{3,}([^\[\s].*)$", l)) and rsssf_sul._jogo(m.group(1)):
                ls[k] = f"{m.group(1)}   [{m.group(2)}]"
    # tabelas de promédio do rebaixamento ("Relegation Table   03-04 04-05 05-06 TOTAL GP AVG"): não são classificação
    k = 0
    while k < len(ls):
        if re.match(r"^\s*((General )?Relegation Table|Descenso\b|Promedios?\b)", ls[k]):
            n = k
            while n < len(ls) and n < k + 45 and (n == k or re.match(
                    r"^\s*(\d{1,2}\s*\.?\s+\S|Teams|-{5,}|\(MP\)|$|.*(Relegated|Average|TOTAL|AVG))", ls[n])):
                ls[n] = ""
                n += 1
            k = n
        k += 1
    bloco = ""
    for k, l in enumerate(ls):
        s = l.strip()
        if not s or rsssf_sul._jogo(l) or rsssf_sul.linha_tabela(l):
            continue
        novo = next((p for rx, p in _BLOCOS if re.match(rx, s)), None)
        # só abre o bloco um título seguido de jogos ou de subfases (no índice do alto da seção, "Torneo Reducido - Second
        # Promotion" é só uma linha da lista, e no resumo "Reducido's winner" vem uma tabela)
        if novo and re.search(r"(?i)\btable\b", s):   # "Reducido Table:" é a tabela, não o começo do bloco
            novo = None
        if novo:
            prox = [x for x in ls[k + 1:k + 25] if x.strip()][:12]
            if not any(rsssf_sul._jogo(x) or re.match(_SUBFASE, x.strip()) for x in prox):
                novo = None
        if novo:
            bloco = novo
            ls[k] = f"{bloco}: {s}"
        elif re.match(_FECHA_BLOCO, s):
            bloco = ""
        elif bloco and re.match(_SUBFASE, s):
            ls[k] = f"{bloco}: {s}"
    return tuple(ls)


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois do primeiro jogo do trecho, que abre outra competição."""
    viu_jogo = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if not viu_jogo:
            viu_jogo = bool(rsssf_sul._jogo(ls[i]))
            continue
        if re.match(FIM_PADRAO, s, re.I):
            return i
    return len(ls)


def reservas(trecho: list[str]) -> set[str]:
    """Nomes que a tabela do trecho marca com "[R]" (time reserva)."""
    saida = set()
    for l in trecho:
        if "[R]" in l and (r := rsssf_sul.linha_tabela(l.replace("[R]", "   "))):
            saida.add(r["nome"].strip())
    return saida


# ARG3-014/022 (23/12/2026): linhas de nota entre colchetes logo abaixo do jogo que o leitor comum junta aos autores dos gols:
# o agregado e quem passou ("[Agg: 3-3 - Estudiantes qualified on better record]"), o resto de um jogo suspenso ("[Remaining
# 23']") e "[Score Allowed to stand]". Vão para a nota do jogo
_NOTA_NOS_AUTORES = re.compile(r"Agg:\s*\d+\s*-\s*\d+(?:\s*[-/]\s*[^\[\]]*?qualified on better record)?|"
                               r"[A-Z][\w().' ]*? qualified on better record|Remaining \d+'|Score Allowed to stand", re.I)


def _limpa_notas(x: rsssf_sul.Jogo) -> None:
    """Tira dos autores dos gols as notas da página (vão para a nota do jogo) e acerta a nota "jogo repetido" do leitor comum
    quando o jogo suspenso foi completado depois ("remaining 23'": é o mesmo jogo, não outro)."""
    if x.gols_texto and (achou := [m.group(0) for m in _NOTA_NOS_AUTORES.finditer(x.gols_texto)]):
        resto = x.gols_texto
        for a in achou:
            resto = resto.replace(a, " ")
        x.gols_texto = re.sub(r"\s+", " ", resto).strip(" ;,/-")
        x.nota = "; ".join(t for t in (x.nota, *achou) if t)
    if re.search(r"\bremaining\b", x.nota, re.I) and "jogo repetido (o primeiro foi suspenso)" in x.nota:
        x.nota = x.nota.replace("jogo repetido (o primeiro foi suspenso)", "o resto do jogo suspenso, jogado depois")


def ler_com_inicio(trecho: list[str], *a, **kw):
    """QU-005 (29/12/2026, parte 4): rsssf_sul.ler, guardando no jogo que fica (a linha da continuação) a data da linha da
    suspensão, que o rsssf_sul._continuados tira da lista (Jogo.data_inicio): o importador grava a data em que o jogo
    começou (critério único para jogo suspenso e completado depois). O leitor comum não muda: os pares são os mesmos que
    ele junta, calculados antes, e o resultado da leitura é o mesmo, só com o atributo a mais."""
    orig = rsssf_sul._continuados

    def _cont(jogos: list) -> None:
        pares = []
        for i, j in enumerate(jogos):
            if (re.search(r"suspend|interrupt|abandon", j.nota, re.I) and j.gm_of is None
                    and re.search(r"continu|resum|complet|finished on|played on", j.nota, re.I)):
                k = next((k for k in jogos[i + 1:i + 400] if k.mandante == j.mandante and k.visitante == j.visitante
                          and k.especial != "duplicado"), None)
                if k is not None:
                    pares.append((j, k))
        orig(jogos)
        for j, k in pares:   # em ordem: num jogo suspenso duas vezes, vale a 1ª data
            if j.especial == "duplicado" and (getattr(j, "data_inicio", None) or j.data):
                k.data_inicio = getattr(j, "data_inicio", None) or j.data
    rsssf_sul._continuados = _cont
    try:
        return rsssf_sul.ler(trecho, *a, **kw)
    finally:
        rsssf_sul._continuados = orig


def ler(e: Edicao) -> tuple[list[rsssf_sul.Jogo], list[rsssf_sul.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        trecho = [""] * ini + [l.replace("[R]", "   ") for l in ls[ini:fim]]   # mantém o número da linha da página
        rs = reservas(list(ls[ini:fim]))
        j, t = ler_com_inicio(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES)

        def _r(nome: str) -> str:
            n = nome.strip()
            if n in rs or (e.reservas_exceto and n not in e.reservas_exceto and not n.endswith("[R]")):
                return f"{n} [R]"
            return nome
        for pg_z, z0, z1, fz, gz in e.zonas:   # fase e grupo por faixa de linhas (edicoes.Edicao.zonas)
            if pg_z != pagina:
                continue
            for x in [*j, *t]:
                if z0 <= x.linha < z1:
                    if fz is not None:
                        x.fase = fz
                    if gz is not None:
                        x.grupo = gz
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            x.data = DATAS.get((pagina, x.linha), x.data)
            x.mandante, x.visitante = _r(x.mandante), _r(x.visitante)
            _limpa_notas(x)
        # tabela com linhas separadas por linha em branco (1934 Liga): o leitor faz uma tabela por linha; junta as que seguem
        # a numeração logo abaixo, na mesma fase e grupo
        juntas: list = []
        ultima: dict[int, int] = {}   # id da tabela -> linha da página da última linha dela
        for tb in t:
            ant = juntas[-1] if juntas else None
            if ant and len(tb.linhas) == 1 and ant.linhas and tb.fase == ant.fase and tb.grupo == ant.grupo and \
                    0 < tb.linha - ultima[id(ant)] <= 4 and \
                    str(tb.linhas[0].get("pos") or "").isdigit() and str(ant.linhas[-1].get("pos") or "").isdigit() and \
                    int(tb.linhas[0]["pos"]) == int(ant.linhas[-1]["pos"]) + 1:
                ant.linhas += tb.linhas
                ultima[id(ant)] = tb.linha
            else:
                juntas.append(tb)
                ultima[id(tb)] = tb.linha + len(tb.linhas) - 1
        t = juntas
        # tabelas que não são classificação: a "não oficial" com todas as fases, a de média para a Copa Argentina
        t = [tb for tb in t if not re.search(r"(?i)non[- ]official|copa argentina|sorted by average|\baverage\b",
                                             " ".join(ls[max(0, tb.linha - 6):tb.linha]))]
        t = [tb for tb in t if (pagina, tb.linha) not in TABELAS_FORA]   # (explicacoes.TABELAS_FORA, com o motivo)
        for tb in t:
            for r in tb.linhas:
                r["nome"] = _r(r["nome"])
        jogos += j
        tabelas += t
    if e.wiki is not None:   # 2012/13 e 2026: a RSSSF não traz; jogos e tabelas da Wikipédia em espanhol
        import wiki_tabelas
        import wikipedia_jogos
        jogos += wikipedia_jogos.jogos(e.wiki)
        tabelas += [t for t in wiki_tabelas.tabelas(e.wiki) if len(t.linhas) <= 30]
    return jogos, tabelas


def campeoes() -> dict[str, str]:
    """arg3champ.html: temporada como em EDICOES -> campeão como na lista."""
    return {e.temporada: e.campeao_rsssf for e in EDICOES if e.campeao_rsssf}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    for e in EDICOES:
        if alvo and e.temporada not in alvo:
            continue
        js, ts = ler(e)
        fases = sorted({j.fase for j in js})
        print(f"{e.temporada:18s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:6]}  fases {fases}")
