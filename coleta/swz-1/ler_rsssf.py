"""Lê os jogos de cada edição do campeonato de Essuatíni: trechos das páginas da RSSSF (data/coleta/swz-1/rsssf/) com o
leitor comum (rsssf_africa), a tabela de confrontos de 1997 (matriz_1997) e os jogos da 2011/12 do Soccerway
(soccerway.py: a página da RSSSF só traz a tabela final).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na página}.
Uso direto: python coleta/swz-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
import rsssf_africa  # noqa: E402
from edicoes import EDICOES, FIM_PADRAO, PASTA_DADOS, Edicao  # noqa: E402

PASTA = PASTA_DADOS / "rsssf"

# fases reconhecidas pelo título (a primeira é a fase de partida); em Essuatíni a liga é de turno e returno, com o
# play-off do título de 2002/03 ("Championship Playoff")
FASES = [
    (r"^(Championship Play-?off|Title Play-?off|Play-?off for (the )?(title|championship))", "Desempate do título"),
]


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    anulado = False
    for l in ls:
        l = l.replace("\t", "    ")
        # jogos anulados ("[... annulled]" até a linha em branco): saem da leitura; a linha fica vazia para não mudar a
        # numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo ("Pigg's Peak"): o leitor comum recusa a linha em que ele é o mandante (protege de "58'
        # Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # campanha do clube excluído, na linha de baixo do nome, sem o nome ("   record at disqualification: ..."): era
        # lida como uma tabela de um clube só; sai
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 6.Clube  [-3] 26 ..."): a linha não era lida e a tabela
        # se partia; a nota sai (fica explicada no relatório)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # "[??]" depois dos pontos ("9.Eleven Men In Flight (Siteki) 22 3 10 10 25-33 19  [??]  Relegated", 2002/03): a
        # linha não era lida e a tabela se partia; a marca sai (a dúvida fica explicada no relatório)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+-\s*\d+\s+\d+)\s+\[\?+\]", r"\1", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[0-3 awarded; abd at 1-2]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
            l = re.sub(r"\bloss(es)? to both\b", r"loss against both", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("Premier League", 1992 a 2002/03; "MTN Premier League",
    2003/04 em diante; "First Level (MTN Premier League)", 2005/06); as páginas de 2005/06 e de 2009/10 em diante repetem
    o título no índice do topo e o põem de novo antes da liga: vale o último dos primeiros 40. O fim é o FIM_PADRAO (a
    copa ou outra competição depois da primeira tabela ou jogo)."""
    rx = r"^((?:MTN )?Premier League|First Level \(MTN Premier League\))\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só
ANO_UNICO: dict[str, int] = {}
# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {
    # 2013/14: a 1ª rodada foi adiada para outubro ("Round 1 [moved from Aug 29-Sep 1]", 5/10), e a 2ª abre a página em
    # 6/9: sem isso os jogos de setembro iam para 2014
    "2013/14": (9, 6),
}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram a 1ª divisão mesmo antes de uma tabela ou jogo: as copas (Trade Fair Cup, Swazi Bank Cup,
# Ingwenyama Cup, Charity Cup, Castle Premier Challenge, PLS Cup), a 2ª divisão (First Division, Second Level), as
# ligas regionais (Super Leagues) e o play-off de acesso ("Promotion/Relegation Playoff", que fica de fora como a 2ª
# divisão); a navegação do fim da página ("1997.", "list of champions.")
FIM_SEMPRE = (r"^(Cup Tournaments|Cup Competitions|Cups \d{4}|Cup \d{4}|Other Cups|Cup Final|"
              r"(?:[\w/&' ]+ )?(?:Cup|Challenge) \d{4}|Swazi ?Bank Cup|Ingwenyama Cup|Telecom Charity|Castle Premier|"
              r"(?:[\w' ]+ )?First Division\b|Second Level|Third Level|Fourth and Lower|Provincial Super Leagues|"
              r"Regional Super Leagues|Regionial Super Leagues|Promotion/Relegation Play-?off|Promotion Play-?off|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois do início do trecho, que abre outra competição (FIM_SEMPRE, em qualquer ponto; FIM_PADRAO,
    depois da primeira tabela ou jogo)."""
    viu = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if ls[i][:1].isspace():   # linha recuada é continuação de nota ("    the First Division; ..."), não título
            continue
        if re.match(FIM_SEMPRE, s):
            return i
        if not viu:
            viu = bool(rsssf_africa._jogo(ls[i]) or rsssf_africa.linha_tabela(ls[i]))
            continue
        if re.match(FIM_PADRAO, s, re.I):
            return i
    return len(ls)


def _limpa(ls: list[str]) -> list[str]:
    """Junta os autores que continuam nas linhas de baixo ("  [Darren Christie 4, 8, ...," / "   Bongani Mdaka 44og,
    ...;" / "   Themba Simelane 10]", 2004/05): as linhas recuadas, sem colchete, até a que fecha o "]" (até 3 linhas)."""
    saida = list(ls)
    for k in range(len(saida)):
        s = saida[k].strip()
        if not (s.startswith("[") and "]" not in s):
            continue
        fim = next((i for i in range(k + 1, min(k + 4, len(saida))) if saida[i].strip().endswith("]")), None)
        if fim is None or not all(saida[i][:1].isspace() and "[" not in saida[i] and
                                  not rsssf_africa._jogo(saida[i]) for i in range(k + 1, fim + 1)):
            continue
        saida[k] = " ".join([saida[k].rstrip()] + [saida[i].strip() for i in range(k + 1, fim + 1)])
        for i in range(k + 1, fim + 1):
            saida[i] = ""
    return saida


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    if ini == 0:
        ini, _ = secao(ls)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + _limpa(list(ls[ini:fim])), ini, fim   # mantém o número da linha da página


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    if e.matriz:
        jogos += matriz_1997(e.matriz)
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    # 2011/12: os jogos vêm do Soccerway (a página da RSSSF só traz a tabela final), com data (o ano escrito; sem rodada: o
    # feed não a dá); a
    # grafia do Soccerway vai no jogo (o nomes_fonte "soccerway:") e o Edicao.nomes a leva ao nome do pacote
    if e.soccerway:
        import soccerway
        sw = sorted((g for g in soccerway.jogos(e.temporada) if g["fase"] == "" and g["gm"] is not None),
                    key=lambda g: (g["data"] or "", g["id"]))
        for k, g in enumerate(sw):
            jogos.append(rsssf_africa.Jogo(linha=10 ** 5 + k, mandante=g["m_fonte"], visitante=g["v_fonte"], gm=g["gm"],
                                           gv=g["gv"], rodada=g["rodada"], data=g["data"], ano_fixo=True,
                                           texto=f"soccerway:{g['id']}"))
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ tabela de confrontos

def matriz_1997(pagina: str) -> list[rsssf_africa.Jogo]:
    """Tabela de confrontos de 1997: cabeçalho de siglas ("C&M Den Ele Gre ..."), uma linha por clube com o nome cortado
    em 10 letras ("C&M Eagles", "Denver Sun", "Eleven MiF") e "xxx" na diagonal; o mandante é o da linha (a página: "whether
    matches were home or away is not known"). "awd" é o jogo dado fora de campo: o placar dado vem da lista de baixo
    ("Mbabane Swallows  0-2 Mbabane Highlanders  awarded") e vira o placar oficial. Os jogos vêm sem data e sem rodada
    (texto "pagina:linha:coluna")."""
    ls = linhas(pagina)
    h = next(i for i, l in enumerate(ls) if re.fullmatch(r"\s*(?:\S{3}\s+){10,}\S{3}\s*", l))
    cols = [(m.start() + m.end()) / 2 for m in re.finditer(r"\S+", ls[h])]
    n = len(cols)
    linhas_m = [i for i in range(h + 1, h + 1 + n) if " xxx" in ls[i]]
    assert len(linhas_m) == n, (pagina, len(linhas_m), n)
    nomes = [ls[i][:10].strip() for i in linhas_m]
    # os resultados dados ("A  0-2 B  awarded"): o par (mandante, visitante) como a linha diz -> placar
    dados: dict[tuple[str, str], tuple[int, int]] = {}
    for l in ls[h + n:h + n + 12]:
        m = re.match(r"^(\S.*?)\s+(\d)-(\d)\s+(\S.*?)\s+awarded\s*$", l)
        if m:
            dados[(rsssf_africa.chave(m.group(1)), rsssf_africa.chave(m.group(4)))] = (int(m.group(2)), int(m.group(3)))
    jogos = []
    for k, i in enumerate(linhas_m):
        for m in re.finditer(r"\d{1,2}-\d{1,2}|awd|xxx", ls[i][10:]):
            c = 10 + (m.start() + m.end()) / 2
            col = min(range(n), key=lambda x: abs(cols[x] - c))
            if col == k or m.group() == "xxx":
                continue
            j = rsssf_africa.Jogo(linha=i * 100 + col, mandante=nomes[k], visitante=nomes[col], gm=None, gv=None,
                                  texto=f"{pagina}:{i}:{col}")
            if m.group() == "awd":
                j.especial = "awd"
                j.nota = "awarded"
            else:
                j.gm, j.gv = (int(x) for x in m.group().split("-"))
            jogos.append(j)
    from clubes_swz import clube
    for j in jogos:
        if j.especial != "awd":
            continue
        cm, cv = clube(j.mandante, 1997), clube(j.visitante, 1997)
        for (a, b), (ga, gb) in dados.items():
            if clube(a, 1997) == cm and clube(b, 1997) == cv:
                j.gm_of, j.gv_of = ga, gb
                j.nota = f"awarded {ga}-{gb}"
    return jogos


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta da página (não usada em Essuatíni: as edições com só o topo ficam com o campeão)."""
    return []


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """swazchamp.html: temporada -> (campeão, ""), um por linha ("1971    Milling Hotspurs", "1985    Manzini Wanderers
    [*1]"), da primeira temporada até a contagem ("Number of Known Titles (51)"). A lista não tem vice. "not known" (1973
    e 1978-79) e a 2026/27 sem campeão (em andamento) ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for l in linhas("swazchamp"):
        if l.strip().startswith("Number of Known Titles"):
            break
        m = re.match(r"^(\d{4}(?:[/-]\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not known", m.group(2)):
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, "")
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    for e in EDICOES:
        if alvo and e.temporada not in alvo:
            continue
        js, ts = ler(e)
        fases = {}
        for j in js:
            fases[j.fase] = fases.get(j.fase, 0) + 1
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:5]}  fases {fases}")
