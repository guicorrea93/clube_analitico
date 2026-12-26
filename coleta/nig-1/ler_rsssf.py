"""Lê os jogos de cada edição do campeonato do Níger: trechos das páginas da RSSSF (data/coleta/nig-1/rsssf/) com o
leitor comum (rsssf_africa). As páginas do Níger não têm tabela de confrontos (as linhas com cinco placares ou mais saem
do trecho) e o ogol não é a base de nenhuma edição.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na página}.
Uso direto: python coleta/nig-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

import json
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

# fases reconhecidas pelo título (a primeira é a fase de partida); vale para todas as edições
FASES = [
    # (no Níger, de 2001 a 2010: 1ª fase em grupos ("First Stage", "Group Stage") e a fase final: "Super League" (2001),
    # "Final Stage [aka Super Division]" (2003, 2005/06), "Super Division (Final Stage)" (2004), "Super Ligue" (2008),
    # "Super Huit" (2009), "Carré d'As" (2010); o "Relegation Playoff" dos quintos colocados em 2008 e 2009)
    (r"^(Super League|Super Ligue|Super Huit)\b", "Fase final"),
    (r"^(Regional stage|Preliminary stage|Preliminar Stage|Zonal Stage|First Stage)\b", ""),
    (r"^(Final stage|Final Phase|National Championship\s*$)", "Fase final"),
    (r"^Third Stage\b", "Terceira fase"),
    (r"^Second Stage\b", "Segunda fase"),
    (r"^(3rd|third)[-/ ]", "Jogos de classificação"),   # "3rd-5th qualification", "3rd/4th match" (1976)
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Final Stage|Second Stage|Championship Stage|Super[- ]?Division|Playoffs?\s*$)", "Fase final"),
    (r"^Replay final\b", "Final"),
    (r"^Promotion/Relegation\b", "Grupo do rebaixamento"),   # (2005/06)
    (r"^(Relegation (Group|Round|Stage|Pool|Poule|Section|Play-?off)|Poule de relégation|Play-?out)\b", "Grupo do rebaixamento"),
    # ("Final Rounds:", 1993, e "Final Rounds included:", 1986: as últimas rodadas da liga, não uma fase)
    (r"^(Championship (Group|Round|Stage|Pool|Play-?off)|Final (Group|Round(?!s)|Stage|Tournament)|Poule finale)\b", "Fase final"),
    (r"^(Carr[ée] d.As|Second Stage \(Carr[ée] d.As\)|Playoff Stage)", "Fase final"),
    (r"^(First Stage|First Phase|Regular (Season|Stage)|Group Stage)\b", ""),
    (r"^(Final Placing Matches|\w+ Place Match)", "Jogos de classificação"),
    (r"^(Second Place (Match|Play-?off)|Play-?off for (second|2nd) place)", "Desempate do 2º lugar"),
    (r"^(Championship Final|Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)",
     "Final"),   # ("Final Ranking", 1987, é a tabela final)
    (r"^(Title Play-?off|Play-?off for (the )?(title|championship))", "Desempate do título"),
]


# cidades e regiões do Níger que as tabelas põem entre colchetes ("[Niamey]", "[Agadez]", "[Tillabéri]")
_CIDADES = (r"Niamey|Agadez|Agadèz|Arlit|Zinder|Maradi|Tahoua|Dosso|Diffa|Tillab[ée]ri|Tillab[ée]ry|Gaya|Konni|"
            r"Birni.n Konni|Malbaza|Madaoua|Ader|Téra|Tera|Ouallam|Dogondoutchi|Mainé-Soroa|Aguié|Tessaoua")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    anulado = False
    fase2 = False
    for l in ls:
        l = l.replace("\t", "    ")
        # "Poule A", "Poule B [Feb 29]" (2003 a 2004/05) e "Groupe A", "Groupe B (Niamey-Diffa)" (2008 a 2010): o leitor
        # comum só reconhece "Group A" como título de grupo (o nome das regiões entre parênteses sai)
        l = re.sub(r"^(?:Poule|Pool|Groupe) ([A-Z])(?: \([^)]*\))?(\s*\[[^\]]*\])?\s*$", r"Group \1\2", l)
        # grupos da 2ª fase ("Super Division (Final Stage)" com "Poule A", "Poule B", 2004): o leitor comum volta à 1ª
        # fase num "Group A" depois da fase final (nas outras ligas ela é mata-mata); com o parêntese o título fica na
        # fase em vigor
        if re.match(r"^\s*(Final Stage|Second Stage|Super Division|Super Ligue|Super League|Super Huit|Carr[ée] d.As\s*$|"
                    r"Championship (Round|Stage|Group|Playoff)|Relegation (Playoff|Round|Group|Stage)|"
                    r"Promotion/Relegation)\b", l):
            fase2 = True
        elif re.match(r"^\s*(First Stage|Group Stage|Cup|Super Cup|Premier League|League Division|Coupe Nationale)\s*$",
                      l):
            fase2 = False
        if fase2 and re.match(r"^\s*Group \w+(\s*\[[^\]]*\])?\s*$", l):
            l = re.sub(r"^(\s*Group \w+)", r"\1 (Final Stage)", l.rstrip())
        # jogos anulados num bloco ("[Apr 25 - annulled]" até a linha em branco; visto em outras ligas, não no Níger):
        # saem da leitura; a linha fica vazia para não mudar a numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # "[tba]" (to be announced: os jogos de baixo sem data, 2006/07 a 2019/20): o leitor comum o lia como os autores
        # dos gols do jogo de cima; vira "[date?]", que ele já conhece como data desconhecida
        l = re.sub(r"^(\s*)\[tba\]\s*$", r"\1[date?]", l)
        # nome com apóstrofo ("Akokana FC d'Arlit", "Aigle de l'Aïr", "Gourama FC de Birni'n Konni"): o leitor comum
        # recusa a linha em que ele é o mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida
        # (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # tabela com a cidade depois dos números ("3.Clube  26 12 9 5 33-23 45  (Cidade)"): a cidade vai para junto
        # do nome
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?)(\s+\d+(?:\s+\d+){3}\s+\d+-\s*\d+\s+\d+)\s+(\([^)]+\))(.*)$", r"\1 \3\2\4", l)
        # cidade entre colchetes numa linha de tabela (" 1. Akokana FC d Arlit [Agadez]   8  4  0  4  15- 7 12", 2004 e
        # 2004/05): a linha não era lida e a tabela se partia; vira parênteses, que o clube() ignora
        l = re.sub(r"^(\s*\d{1,2}\.\s*[^\[\d]+?)\s*\[([A-Za-zÀ-ÿ' .]+)\](?=\s+\d)", r"\1 (\2)", l)
        # cidade entre colchetes depois dos números (" 1.AS-FNIS  18 12  3  3  31-12  45  [Niamey]", 2001 e 2003): vai
        # para junto do nome
        if (t := rsssf_africa.linha_tabela(l)) and "(" not in t["nome"] and \
                (mc := re.search(rf"\[({_CIDADES})\??\]", l)) and l.find(t["nome"]) >= 0:
            k = l.find(t["nome"]) + len(t["nome"])
            l = l[:k] + f" ({mc.group(1)})" + l[k:mc.start()] + l[mc.end():]
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo (com nota:
            # "Nassara  bt  Urana  [by 1 goal]" -> "[bt; by 1 goal]", a marca e a nota juntas)
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "Espoir FC  awd AS Police  [awarded 0-0 win to Police; abandoned due to crowd trouble]" (2024/25): vitória
            # dada sem gols; o leitor lia empate. Vira "w-l" / "l-w" pelo nome do vencedor na nota
            m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s+(\[awarded 0-0 win to ([^;,\]]+).*)$", l)
            if m:
                quem = rsssf_africa.chave(m.group(4))
                casa = re.sub(r"^(as|fc|cs|us|js|ac) ", "", rsssf_africa.chave(m.group(1)))
                lado = "w-l" if re.sub(r"^(as|fc|cs|us|js|ac) ", "", quem)[:5] == casa[:5] else "l-w"
                l = f"{m.group(1)}  {lado}  {m.group(2)}  {m.group(3)}"
            # "Malbaza  1-2 Police  [annulment revoked]" (2010/11: os jogos do Malbaza antes da saída valeram): o leitor
            # comum lia "annul" e anulava o jogo; a nota vira "anulação revogada"
            l = re.sub(r"\[annulment revoked\]", "[anulação revogada: o resultado vale]", l)
            # "Malbaza  n/p Racing  [awarded 0-3]" (2010/11, depois da saída do Malbaza): não jogado, com o placar dado
            # ("all remaining matches awarded 0-3 losses"): vira "awd", como os outros jogos dados
            l = re.sub(r"^(\S.*?)\s+n/p\s+(\S.*?)\s+(\[awarded \d{1,2}-\d{1,2}\])\s*$", r"\1  awd  \2  \3", l)
            # "USGN  awd JST  [awarded to USGN; originally 1-1;", "Liberté  awd Gendarmerie  [forfait Gendarmerie]",
            # "USGN  awd Urana  [Urana dns; ...]", "Akokana  awd Zumunta AC  [Zumunta forfait]" (2001 a 2004): vitória dada
            # sem placar (as tabelas contam a vitória "w/o goals"); o leitor contava derrota para os dois. Vira "w-l" /
            # "l-w" pelo nome na nota (o vencedor, ou quem não compareceu); com placar na nota ("awarded 0-1",
            # "abandoned at 7-0 ... result stood") fica como está
            m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s+(\[.*)$", l)
            if m and not re.search(r"awarded\s*\(?\d|\d\s*-\s*\d\s*awarded|result stood|win to", m.group(3)) and \
                    (lado := _lado_awd(m.group(1), m.group(2), m.group(3))):
                l = f"{m.group(1)}  {lado}  {m.group(2)}  {m.group(3)}"
            # "[3-0 awarded; Douanes forfait]" (2004, 2006/07): o leitor comum só pega o placar dado quando vem depois de
            # "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def _lado_awd(a: str, b: str, nota: str) -> str | None:
    """"w-l" ou "l-w" do jogo "A awd B [nota]": o vencedor da nota ("awarded to X") ou o outro lado de quem não
    compareceu ("X dns", "forfait X", "X forfait", "X withdrew"); None quando a nota não diz."""
    tira = {"as", "fc", "sc", "ac", "us", "ja", "de", "du"}
    pal = lambda s: set(rsssf_africa.chave(s).split()) - tira
    pa, pb = pal(a), pal(b)

    def lado(nome: str) -> str | None:
        k = pal(nome)
        if k & pa and not k & pb:
            return "m"
        if k & pb and not k & pa:
            return "v"
        return None
    if (m := re.search(r"awarded to ([^;,\]]+)", nota)):
        q = lado(m.group(1))
        return {"m": "w-l", "v": "l-w"}.get(q or "")
    m = re.search(r"(?:forfait|forfeit)\s+([A-Z][^;,\]]*)|([A-Z][\w' -]*?)\s+(?:dns|forfaits?|forfeits?|withdrew)\b", nota)
    if m:
        q = lado(m.group(1) or m.group(2))
        return {"m": "l-w", "v": "w-l"}.get(q or "")
    return None


def _vitoria_dada(jogos: list[rsssf_africa.Jogo]) -> None:
    """Vitória dada fora de campo com os gols do campo mantidos ("Jangorzo FC  1-2 Espoir FC  [awarded as win to
    Jangorzo; goal records remained unchanged]", 2020/21 a 2025/26; "[awarded win to Sahel; originally 0-0, goal records
    unchanged]"): pontos para o vencedor da nota (wo_m / wo_v) e o placar do campo, que as tabelas contam nos gols. Sem
    placar na linha ("Urana FC  awd Sahel SC  [awarded win to Sahel; originally 0-0"), o "originally" dá o placar do
    campo. "[awarded 0-0 to Zumunta, match not played]" (2023/24): vitória sem gols."""
    for j in jogos:
        # "USGN  awd JST  [awarded to USGN; originally 1-1;" (2003): a vitória dada (o "w-l" de linhas) entra sem os gols
        # do campo, que as tabelas não contam ("w/o goals of various matches"); o leitor comum punha o 1-1 no jogo
        if j.especial in ("wo_m", "wo_v") and re.search(r"originally \d", j.nota) and "goal records" not in j.nota:
            j.gm = j.gv = j.gm_of = j.gv_of = None
            continue
        m = re.search(r"awarded (?:as )?win to ([A-Z][\w.' -]*?)(?=[;,]|\s+but\b|\s*$)", j.nota) or \
            re.search(r"\bwin awarded to ([A-Z][\w.' -]*?)(?=[;,]|\s*$)", j.nota) or \
            re.search(r"awarded 0-0 to ([A-Z][\w.' -]*?)(?=[;,]|\s*$)", j.nota)
        if not m:
            continue
        lado = _lado_awd(j.mandante, j.visitante, f"[awarded to {m.group(1)}]")
        if not lado:
            continue
        if j.gm is None and (o := re.search(r"originally (\d{1,2})-(\d{1,2})", j.nota)):
            j.gm, j.gv = int(o.group(1)), int(o.group(2))
        if "awarded 0-0 to" in j.nota:
            j.gm = j.gv = None
        j.especial = "wo_m" if lado == "w-l" else "wo_v"
        j.gm_of = j.gv_of = None


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("Championnat national de première division", 2003 a
    2010; "Ligue 1 Orange", 2010/11 e 2011/12; "Ligue 1", 2012/13 a 2017/18; "Superligue", de 2018/19 em diante); as
    páginas de 2013/14 em diante repetem o título no índice do topo e o põem de novo antes da liga: vale o último dos
    primeiros 40. O fim é o FIM_PADRAO (a copa ou outra competição depois da primeira tabela ou jogo)."""
    rx = r"^(Championnat national de premi[èe]re division|Ligue 1( Orange)?|Superligue)\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip(), re.I)]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só
ANO_UNICO: dict[str, int] = {}


# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. ANO_UNICO: temporada de duas metades jogada inteira num
    ano só; INICIO_TEMPORADA: (mês, dia) do começo, quando a 1ª rodada não diz (retomada depois de parada longa)."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo (a copa e os torneios regionais)
# (no Níger: a Coupe Nationale e a Super Coupe, as copas da liga de Niamey de 2001, a 2ª divisão (Deuxième Division,
# Ligue Nationale) e as ligas regionais, e a repescagem com a 2ª divisão ("Promotion/Relegation Playoff"); a navegação do
# fim da página, "1999", "2004/05")
FIM_SEMPRE = (r"^(Cup Tournaments|Cups \d{4}|Cup \d{4}|Cup\s*$|Other Cups|Various Cup|Coupe\b|Super ?Coupe|Supercoupe|"
              r"Cup Winners|Cup Final|Niamey Dissident|Championnat national de (2.me|deuxi.me) division|"
              r"Deuxi.me Division|Division 2|Ligue Nationale|Ligues R.gionales|Tournoi\b|"
              r"Promotion/Relegation Play-?offs?|"
              r"\d{4}(/\d{2,4})?( \(cup\))?\.?\s*$|list of (cup )?(champions|winners)|older data)")
# ("Table (based on known results; [real points]):", 2006/07, era lida como jogo)
IGNORAR: list[str] = [r"^Table \(based on known results"]


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição (a copa e as ligas
    regionais, em qualquer ponto)."""
    viu = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if re.match(FIM_SEMPRE, s):
            return i
        if ls[i][:1].isspace():   # linha recuada é continuação de nota ("    Cup, together with ..."), não título
            continue
        if not viu:
            viu = bool(rsssf_africa._jogo(ls[i]) or rsssf_africa.linha_tabela(ls[i]))
            continue
        if re.match(FIM_PADRAO, s, re.I):
            return i
    return len(ls)


def _limpa(ls: list[str]) -> list[str]:
    """Tira as linhas da tabela de confrontos (lida à parte) e junta autores que continuam na linha de baixo."""
    # (e as notas de outra fonte que repetem números: "OC Khouribga   38-21 instead of 40-22")
    saida = ["" if _linha_matriz(l) or re.search(r"\binstead of\b|\bxxx\b", l) else l for l in ls]
    for k in range(1, len(saida)):
        s = saida[k].strip()
        if s and "[" not in s and s.endswith("]"):
            ant = next((i for i in range(k - 1, max(k - 4, -1), -1) if saida[i].strip()), None)
            # (linha em duas colunas, autores à esquerda e o resto da nota à direita: o leitor comum separa; RC5-122)
            if ant is not None and saida[ant].strip().startswith("[") and "]" not in saida[ant] and \
                    not re.search(r"\S\s{6,}\S", s) and not re.search(r"\S\s{6,}\S", saida[ant].strip()):
                saida[ant] = saida[ant].rstrip() + " " + s
                saida[k] = ""
    return saida


# ida e volta na mesma linha: "Union St-Gilloise (Luluabourg)  2-4 5-0 Union Sud-Kasai (Mbuji-Mayi)" (1964 a 1997;
# "bt" no lugar de um placar: só o vencedor)
_RE_DOIS = re.compile(r"^(\S.*?)(?:\s{2,}|(?<=\))\s)(\d{1,2}-\d{1,2}|bt|lt)\s+(\d{1,2}-\d{1,2}|bt|lt|\?)(?:\s+w/o)?\s+(\S.*?)\s*(\[.*)?$")
# adversário sem nome na página ("champion of (Butembo)", "winner of (Bukavu/Butembo)"): o jogo fica de fora
_RE_SEM_NOME = re.compile(r"\b(champion|winner) of\b")


def _ida_e_volta(ls: list[str]) -> tuple[list[str], list[tuple[int, str, str, int, int]]]:
    """Separa a linha de ida e volta: a linha fica com a ida (o leitor comum a lê) e a volta sai à parte, com o mando
    trocado: [(linha, mandante, visitante, gols do mandante, gols do visitante)]. Tira a data do começo da linha ("23-Feb-68
    Englebert 5-1 Sporting") e as linhas com adversário sem nome."""
    saida, voltas = [], []
    for i, l in enumerate(ls):
        if _RE_SEM_NOME.search(l):
            saida.append("")
            continue
        l = re.sub(r"^\s*\d{1,2}-(?:[A-Z][a-z]{2}|\d{1,2})-\d{2}\s+", "", l)
        m = _RE_DOIS.match(l)
        if m and not rsssf_africa.linha_tabela(l):
            a, ida, volta, b, resto = m.groups()
            l = f"{a}  {ida}  {b}  {resto or ''}".rstrip() if re.fullmatch(r"\d+-\d+", ida) else ""
            if re.fullmatch(r"\d+-\d+", volta):
                gb, ga = (int(x) for x in volta.split("-"))   # a volta vem do ponto de vista do clube da esquerda
                voltas.append((i, b.strip(), a.strip(), ga, gb))
        saida.append(l)
    return saida, voltas


def _linha_matriz(l: str) -> bool:
    return len(re.findall(r"\b\d{1,2}-\d{1,2}\b", l)) >= 5 and not rsssf_africa.linha_tabela(l)


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    if ini == 0:
        ini, _ = secao(ls)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + _limpa(list(ls[ini:fim])), ini, fim   # mantém o número da linha da página


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    if e.ogol is not None:
        jogos += ogol_jogos(e)
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        trecho, voltas = _ida_e_volta(trecho)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
        _vitoria_dada(j)
        for i, m, v, gm, gv in voltas:   # o jogo de volta, com a fase e o grupo do de ida
            ida = next((x for x in j if x.linha == i), None)
            j.append(rsssf_africa.Jogo(linha=i, mandante=m, visitante=v, gm=gm, gv=gv, fase=ida.fase if ida else "",
                                       grupo=ida.grupo if ida else "", secao=ida.secao if ida else "",
                                       texto=f"{pagina}:{i}:volta"))
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    # ano das datas pela janela da temporada, com a edição inteira (a fase final não define o começo)
    _acerta_anos([x for x in jogos if not x.texto.startswith("ogol")], e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta ("Final Table" só com posição, ou posição, jogos e pontos): [{pos, nome, j, v, e, d,
    gp, gc, pts, obs, pagina, linha, bloco}], com None no que a página não traz. Edicao.parcial pode ser um trecho ou uma
    lista deles (bloco: o índice do trecho)."""
    if not e.parcial:
        return []
    saida = []
    for bloco, (pagina, ini, fim) in enumerate([e.parcial] if isinstance(e.parcial, tuple) else e.parcial):
        saida += [{**r, "pagina": pagina, "bloco": bloco} for r in _parcial(pagina, ini, fim)]
    return saida


def _parcial(pagina: str, ini: int, fim: int) -> list[dict]:
    saida = []
    for k, l in enumerate(linhas(pagina)[ini:fim], ini):
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        if not m and saida:   # "   USY      30     57": empatado com o de cima, sem o número da posição
            m = re.match(rf"^\s+()([A-Z]\S.*?)\s{{2,}}(\d.*)$", l)
        if not m:
            continue
        cheia = rsssf_africa.linha_tabela(l)
        if cheia:
            saida.append({**cheia, "obs": cheia.get("obs", ""), "linha": k})
            continue
        nome, resto = m.group(2).strip(), (m.group(3) or "")
        if (mn := re.search(r"\s\d", nome)):   # "Olympique Casablanca 30 17 12  1   76": o nome acaba no primeiro número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        cid = re.search(rf"\[({_CIDADES})\]", resto)   # a cidade entre colchetes ("19 pts [Conakry] Champions")
        resto = re.sub(rf"\[({_CIDADES})\]", "", resto)
        obs = " ".join(re.findall(r"\[[^\]]*\]|[A-Z][a-z]+(?:,? [A-Za-z' ]+)?$", resto))
        gols = re.search(r"(\d+)-\s*(\d+)", resto)   # "22   42- 9  53" (jogos, gols, pontos); "37-13" (só os gols)
        if gols:
            resto = resto[:gols.start()] + " " + resto[gols.end():]
        # (a observação entre parênteses, "9 pts (GD +12)", não é número da tabela)
        nums = re.findall(r"(?<![\d+-])[+-]?\s?\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))
        nums = [int(x.replace(" ", "")) for x in nums]
        if len(nums) == 1 and re.search(r"\d\s+\?\?", resto):   # "16. ASAF Zinder 27 ?? Relegated" (2006/07): os
            nums = [nums[0], None]                              # jogos, e os pontos que a página não sabe
        elif len(nums) == 1:   # "1.Djoliba   54   Champions", "1.Stade Malien 10 pts": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums and nums[0] is not None and nums[0] >= 0 else None
        pts = nums[-1] if len(nums) >= 2 else None
        ved = nums[1:4] if len(nums) == 5 and nums[1] + nums[2] + nums[3] == j else [None] * 3   # "30 17 12 1  76"
        if len(nums) == 6 and nums[1] + nums[2] + nums[3] == j:   # "6  2  3  1  +2  13" (com o saldo)
            ved = nums[1:4]
        if gols and len(nums) == 4 and nums[1] + nums[2] + nums[3] == j:   # "22 19 3 0 52- 6 60"
            ved = nums[1:4]
        saida.append({"pos": int(m.group(1)) if m.group(1) else saida[-1]["pos"], "nome": nome,
                      "cidade": cid.group(1) if cid else None, "j": j,
                      "v": ved[0], "e": ved[1], "d": ved[2],
                      "gp": int(gols.group(1)) if gols else None, "gc": int(gols.group(2)) if gols else None, "pts": pts,
                      "obs": obs, "linha": k})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """nigerchamp.html: temporada -> (campeão, ""), um por linha ("1966    Secteur 6 (Niamey)"), de "since independence"
    em diante (antes, a era colonial, fora do escopo) até a contagem ("Championships (55; since independence)"). A lista
    não tem vice. "no competition" (1972, 1979, 1995, 2002), "abandoned" (2019/20) e a 2026/27 sem campeão ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("nigerchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "since independence")
    for l in ls[ini:]:
        if l.strip().startswith("Championships ("):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"no competition|abandoned", m.group(2)):
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, "")
    return saida


# ------------------------------------------------------------------------------------------------ ogol

def _ogol_por_ano() -> dict[int, list[dict]]:
    """Jogos do ogol por edição (id da edição: a edição.ogol é o id)."""
    pasta = PASTA_DADOS / "ogol"
    saida: dict[int, list[dict]] = {}
    for ed in json.loads((pasta / "edicoes.json").read_text(encoding="utf-8")):
        f = pasta / f"{ed['id']}.json"
        if f.exists():
            saida.setdefault(ed["id"], []).extend(json.loads(f.read_text(encoding="utf-8")))
    return saida


_OG: dict[int, list[dict]] | None = None
OGOL_FASES = {"POff": "Desempate do título", "POut": "Desempate do rebaixamento", "F": "Final", "RF": "Fase final"}
# temporada -> (data do último jogo dos grupos, fase dos jogos depois dela)
OGOL_FASE_DEPOIS: dict[str, tuple[str, str]] = {}


def ogol_jogos(e: Edicao) -> list[rsssf_africa.Jogo]:
    """Calendário do ogol do ano como jogos (texto "ogol:<id do jogo>"). A fase "R12" é a 12ª rodada."""
    global _OG
    if _OG is None:
        _OG = _ogol_por_ano()
    saida = []
    for k, g in enumerate(sorted(_OG.get(e.ogol, []), key=lambda g: (g["data"], g["id"]))):
        if g["gols_mandante"] is None:
            continue
        f = g.get("fase") or ""
        rod = re.fullmatch(r"R(\d+)", f)
        fase, grupo = e.ogol_fases.get(f) or ("" if rod or not f else OGOL_FASES.get(f, f), "")
        # fase final misturada nas rodadas dos grupos (2011/12: "R1" a "R6" com os 12 jogos do "Championship Playoff"
        # depois do fim dos grupos, 20/05/2012): pela data
        if (dp := OGOL_FASE_DEPOIS.get(e.temporada)) and (g["data"] or "") > dp[0]:
            fase, grupo = dp[1], ""
        pen = re.search(r"\((\d+)-(\d+) Pen", g.get("resultado") or "")   # "1-1 (4-3 Pen.)"
        saida.append(rsssf_africa.Jogo(linha=k, mandante=g["mandante"], visitante=g["visitante"], gm=g["gols_mandante"],
                                       gv=g["gols_visitante"], rodada=int(rod.group(1)) if rod else g.get("rodada"),
                                       data=g["data"] if g["data"][:4] != "0000" else None, fase=fase, grupo=grupo,
                                       pen_m=int(pen.group(1)) if pen else None, pen_v=int(pen.group(2)) if pen else None,
                                       texto=f"ogol:{g['id']}"))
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:5]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
