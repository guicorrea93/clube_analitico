"""Lê os jogos de cada edição do campeonato do Gabão: trechos das páginas da RSSSF (data/coleta/gab-1/rsssf/) com o leitor
comum (rsssf_africa) e as classificações incompletas (só a ordem, ou sem os gols) dos anos em que a página não traz a
tabela inteira.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice da final)}.
Uso direto: python coleta/gab-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (no Gabão: de 1978/79 a 1981/82 dois grupos, semifinais e final; 2005 com dois grupos e uma fase final; 2018 com 10
# rodadas e um mata-mata de 4; 2019 e 2022 com grupos e uma fase final; 2019 com o grupo do rebaixamento)
FASES = [
    # ("Phase Final", de 1977/78 a 1983/84, é o torneio inteiro: fica na fase de partida)
    (r"^(Regular (Season|Stage)|Group Stage|First Stage|First Phase)\b", ""),
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(3rd|third)[-/ ]|^Third Place Match\b", "Jogos de classificação"),
    (r"^(Relegation (Group|Round|Stage|Pool|Poule|Section|Play-?off)|Play-?out)\b", "Grupo do rebaixamento"),
    (r"^(Second Stage|Championship (Group|Round|Stage|Pool|Play-?off)|Final (Group|Round(?!s)|Stage|Tournament)|"
     r"Poule finale|Playoff Stage)\b", "Fase final"),
    (r"^(Championship Final|Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)",
     "Final"),
    (r"^(Title Play-?off|Play-?off for (the )?(title|championship))", "Desempate do título"),
]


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
        # grupos da 2ª fase ("Second Stage", "Championship Playoff" com "Poule A", "Poule B"): o leitor comum volta à 1ª
        # fase num "Group A" depois da fase final; com o parêntese o título fica na fase em vigor
        if re.match(r"^\s*(Second Stage|Championship (Round|Stage|Group|Playoff)|Relegation (Playoff|Round|Group|Stage))\b", l):
            fase2 = True
        elif re.match(r"^\s*(First Stage|Group Stage|Regular Stage|Coupe|Cup)\b", l):
            fase2 = False
        if fase2 and re.match(r"^\s*(?:Group|Groupe|Poule) \w+\s*$", l):
            l = re.sub(r"^(\s*)(?:Groupe|Poule)\b", r"\1Group", l.rstrip()) + " (Final Stage)"
        # jogos anulados ("[Apr 25 - annulled]" até a linha em branco): saem da leitura; a linha fica vazia para não mudar
        # a numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo ("Stade d'Akébé", "O'Mbilia Nzami", "Nguen'Asuku"): o leitor comum recusa a linha em que ele
        # é o mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-zÀ-ÿ])['’](?=[A-Za-zÀ-ÿ])", " ", l)
        # campanha do clube excluído, na linha de baixo do nome, sem o nome ("   record at exclusion:  ..."): era lida como
        # uma tabela de um clube só; sai (o clube vai pelo ANULA_CLUBE)
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 6.Clube  [-3] 19  5  9 ...", "[*2]", "[-]"): a linha não
        # era lida e a tabela se partia; a nota sai (fica explicada no relatório)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # tabela sem os gols, com um traço no lugar ("18  11  5  2    -    27"): o traço era lido como "-27" pontos; sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+\s+\d+\s+\d+\s+\d+)\s+-\s+(\d+\b)", r"\1  \2", l)
        # "Aigles Verts  1t  FC 105" (1999): o "lt" (perdeu) digitado com o número 1
        l = re.sub(r"(?<=\S)(\s+)1t(\s+)(?=\S)", r"\1lt\2", l)
        # linha de tabela com o "105" do FC 105 logo antes dos números ("14.FC 105   26  5  3 18 21-50 18", "11.F Canon 105
        # 26 ..."): o leitor comum tomava o 105 por número da tabela e recusava a linha (a tabela se partia); com o hífen
        # ("FC-105") a linha é lida (o clube() aceita os dois)
        if re.match(r"^\s*\d{1,2}\.", l) and not rsssf_africa.linha_tabela(l):
            t = re.sub(r"\b(FC|Canon) (105|120)(?=\s{2,}\d)", r"\1-\2", l)
            l = t if rsssf_africa.linha_tabela(t) else l
        # "Poule A", "Groupe A" (francês): o leitor comum só reconhece "Group A" como título de grupo
        l = re.sub(r"^(?:Poule|Pool|Groupe) ([A-Z])(\s*\[[^\]]*\])?\s*$", r"Group \1\2", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido (a nota "[bt]" fica no jogo); com nota:
            # "Petrosport  bt  Aigles Verts   (by 3 goals)" (1999) -> "[bt; by 3 goals]"
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:[\[(]([^\[\]()]*?)([\])]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}]", l)
            # "[0-3 awarded; abd at 1-2]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
            # "[awarded 0-0 loss to both]": derrota para os dois; o leitor comum só conhece "against both"
            l = re.sub(r"\bloss(es)? to both\b", r"loss against both", l)
            # "A  bye B" (2019, 2020, 2022: os dois clubes de folga na rodada, lado a lado): não é jogo
            l = re.sub(r"^(\S.*?)\s+bye\s+\S.*$", "", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("Championnat National", 1977/78 a 1987/88;
    "Championnat National Expérimental", 1983/84; "Championnat National de D1", 1987/88 a 2011/12; "Championnat
    National Professionnel", 2012/13 a 2018; "Gabon Oil National Foot 1", 2019 e 2020; "LINAF National Foot 1", 2022 em
    diante). As páginas de 2009/10 em diante repetem o título no índice do topo e o põem de novo antes da liga: vale o
    último dos primeiros 40. Sem título (1996, 1997, 1999 a 2001), do começo. O fim é o FIM_PADRAO (a copa ou outra
    competição depois da primeira tabela ou jogo)."""
    rx = (r"^(Championnat National(?: Exp[ée]rimental| de D1| Professionnel)?|Gabon Oil National Foot 1|"
          r"LINAF National Foot 1)\s*$")
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só: de 1977/78 a 1983/84 a fase final, no fim da
# temporada (a de 1978/79 em junho de 1979, a de 1983/84 em junho de 1984; sem a regra, a de 1981/82, em julho, ia
# para 1981)
ANO_UNICO: dict[str, int] = {f"{a}/{(a + 1) % 100:02d}": a + 1 for a in range(1977, 1984)}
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


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo: as copas (Coupe du Gabon, Coupe du Gabon
# Interclubs, Coupe Nationale Interclubs, Coupe de l'Indépendance, Super Coupe, Coupe de la Ligue), a 2ª e a 3ª divisões
# ("Division 2", "Championnat National de D2", "Gabon Oil National Foot 2", "LINAF National Foot 2", "Second Level"), os
# play-offs de acesso com os clubes da 2ª divisão ("Promotion/Relegation Playoff", 1988/89 e 2001; "Tournoi de la
# Montée"), os torneios regionais (Ligue des Champions de Woleu, Tournoi Interclubs de Port-Gentil, Provincial
# Leagues) e a navegação do fim da página ("1998", "2000")
FIM_SEMPRE = (r"^(Coupe\b|Super Coupe|FA Cup|Cup\b|Division [23]\b|Championnat (?:National )?de (?:la )?D(?:ivision )?[23]\b|"
              r"Championnat de troisi|(?:Gabon Oil|LINAF) National Foot [23]\b|Second Level|Promotion/Relegation Playoff|"
              r"Promotion Playoff|Tournoi\b|Ligue des Champions|Provincial|League Cup|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
# (2008/09: a continuação recuada da nota do Mangasport, "    10) awarded 0-3 losses by the LINAF ...", era lida como jogo)
IGNORAR: list[str] = [r"^\d+\) awarded \d"]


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
    """Tira as linhas da tabela de confrontos (2012/13: a página também traz as rodadas) e junta autores que continuam na
    linha de baixo."""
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


def _linha_matriz(l: str) -> bool:
    return len(re.findall(r"\b\d{1,2}-\d{1,2}\b", l)) >= 5 and not rsssf_africa.linha_tabela(l)


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    if ini == 0:
        ini, _ = secao(ls)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + _limpa(list(ls[ini:fim])), ini, fim   # mantém o número da linha da página


# edições em que as rodadas da 1ª fase misturam os grupos sem dizer qual é qual (o título "Group B" da tabela contaminava
# os jogos seguintes): o grupo sai da tabela de cada grupo
GRUPO_PELA_TABELA: set[str] = {"2019", "2020", "2022"}


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            if e.temporada in GRUPO_PELA_TABELA and x.fase == "":
                x.grupo = ""   # a conferência tira o grupo das tabelas (cada clube está num grupo só)
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    # ano das datas pela janela da temporada, com a edição inteira (a fase final não define o começo)
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (só a ordem; a ordem e os pontos; ou jogos, vitórias, empates, derrotas e pontos, sem os
    gols ou só com o saldo): [{pos, nome, j, v, e, d, gp, gc, pts, obs}], com None no que a página não traz. Os nomes com
    número ("FC 105", "FC 120", "Munadji 76") não se partem no número."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    for l in linhas(pagina)[ini:fim]:
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        if not m:
            continue
        cheia = rsssf_africa.linha_tabela(l)
        if cheia:
            saida.append({**cheia, "obs": cheia.get("obs", "")})
            continue
        # o nome acaba onde começam os números do fim da linha ("Clube (Cidade) 16   8  5  3    21", "Clube  31 pts",
        # "Clube  14  8  6  0  +19  30  [*]"); o número dos nomes "FC 105", "Football Canon 105", "FC 120" e "Munadji 76"
        # fica no nome
        txt = re.sub(r"\b(FC|Canon|Munadji|Munadi) (105|120|76)\b", r"\1§\2", f"{m.group(2)}  {m.group(3) or ''}")
        cauda = r"(?:\s+[+-]?\s?\d+(?:-\s*\d+)?)+(?:\s+pts)?(?:\s+(?:\[[^\]]*\]|[A-Z][A-Za-z,']*))*\s*"
        corte = next((k.start() for k in re.finditer(r"\s+(?=[+-]?\s?\d)", txt) if re.fullmatch(cauda, txt[k.start():])),
                     len(txt))
        nome, resto = txt[:corte].replace("§", " ").strip(), txt[corte:]
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        # (a observação é o que sobra sem os números: "Relegated   [*]", "[-2]", "Champions")
        obs = re.sub(r"\s+", " ", re.sub(r"(?<![\w\[])[+-]?\s?\d+(?:-\s*\d+)?(?![\w\]])|\bpts\b", " ", resto)).strip()
        gols = re.search(r"(\d+)-\s*(\d+)", resto)
        if gols:
            resto = resto[:gols.start()] + " " + resto[gols.end():]
        nums = re.findall(r"(?<![\d+-])[+-]?\s?\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)|\bpts\b", "", resto))
        nums = [int(x.replace(" ", "")) for x in nums]
        if len(nums) == 1:   # "1. AS SOGARA (Port-Gentil)   31 pts": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums and nums[0] is not None and nums[0] >= 0 else None
        pts = nums[-1] if len(nums) >= 2 else None
        ved = [None] * 3
        if len(nums) in (5, 6) and nums[1] + nums[2] + nums[3] == j:   # "20 13 4 3 30"; "14 8 6 0 +19 30" (com o saldo)
            ved = nums[1:4]
        if gols and len(nums) == 5 and nums[1] + nums[2] + nums[3] == j:
            ved = nums[1:4]
        saldo = nums[4] if len(nums) == 6 and ved[0] is not None else None
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j, "v": ved[0], "e": ved[1], "d": ved[2],
                      "gp": int(gols.group(1)) if gols else None, "gc": int(gols.group(2)) if gols else None, "pts": pts,
                      "saldo": saldo, "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """gabchamp.html: temporada -> (campeão, vice), uma por linha ("1977/78 FC 105 (Libreville)"; com a final de 1978/79
    a 1981/82: "1979/80 USM (Libreville)   1-1 FC 105 (Libreville)   [aet, 6-5 pen]", o vice é o perdedor da final), do
    título "Championnat National" em diante (antes, o "Championnat de l'Estuaire", fora do escopo) até a contagem
    ("Number of Titles"). "cancelled" (1976/77), "championship abandoned" (1997, 2020 e 2022/23) e "not held" (2021 e
    2023/24) ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("gabchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "Championnat National")
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"cancelled|abandoned|not held", m.group(2)):
            continue
        partes = re.split(r"\s{2,}", m.group(2))
        nome = partes[0].strip()
        vice = ""
        if len(partes) > 1 and (mv := re.match(r"^\d+-\d+\s+(\S.*?)$", partes[1].strip())):
            vice = mv.group(1)
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, vice)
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:6]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
