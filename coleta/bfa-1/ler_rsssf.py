"""Lê os jogos de cada edição de Burkina Faso: trechos das páginas da RSSSF (data/coleta/bfa-1/rsssf/) com o leitor comum
(rsssf_africa) e, em 2011/12, as tabelas de confrontos dos dois grupos regionais (matriz_por_cabecalho).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na página}.
Uso direto: python coleta/bfa-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira é a fase de partida); vale para todas as edições
# (em Burkina Faso: liga em turno e returno; em 1997/98 as duas poules da "Superdivision" e o "Final Tournament" de 6;
# em 2011/12 os grupos A e B da "First Stage" e a "Super Division" de 8; em 1963/64 a "Championship Final")
FASES = [
    # (a fase de partida: "First Stage", "First Stage | Super Division", 2011/12)
    (r"^(Regional stage|Preliminary stage|Preliminar Stage|Zonal Stage|First Stage)\b", ""),
    (r"^(Final stage|Final Phase|National Championship\s*$)", "Fase final"),
    (r"^Third Stage\b", "Terceira fase"),
    (r"^Second Stage\b", "Segunda fase"),
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Final Stage|Second Stage|Championship Stage|Super[- ]?Division|Playoffs?\s*$)", "Fase final"),
    (r"^Replay final\b", "Final"),
    (r"^(Championship (Group|Round|Stage|Pool|Play-?off)|Final (Group|Round(?!s)|Stage|Tournament)|Poule finale)\b", "Fase final"),
    (r"^(First Stage|First Phase|Regular (Season|Stage)|Group Stage)\b", ""),
    (r"^(Championship Final|Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)",
     "Final"),
    (r"^(Title Play-?off|Play-?off for (the )?(title|championship))", "Desempate do título"),
]

_CIDADES = (r"Ouagadougou|Bobo-Dioulasso|Bobo Dioulasso|Banfora|Koudougou|Ouahigouya|Tenkodogo|Kaya|Koupèla|Koupéla|"
            r"Tougan|Boromo|Pô|Saponé|Dédougou|Fada N'Gourma|Niangoloko|Gaoua|Dori|Manga|Yako|Zorgho")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    # (de 2007/08 a 2009/10 parte dos placares usa o travessão 0x96 da página em cp1252, que vira "–": volta ao hífen)
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    anulado = False
    fase2 = False
    for l in ls:
        l = l.replace("\t", "    ")
        # grupos da 2ª fase ("Final Stage" / "Super Division" com "Group 1", "Group 2"): o leitor comum volta à 1ª fase
        # num "Group 1" depois da fase final; com o parêntese o título fica na fase em vigor
        if re.match(r"^\s*(Final Stage|Second Stage|Super Division|Final Tournament|Championship (Round|Stage|Group|"
                    r"Playoff))\b", l):
            fase2 = True
        elif re.match(r"^\s*(First Stage|Group Stage|Cup|Super Cup)\s*$", l):
            fase2 = False
        if fase2 and re.match(r"^\s*Group \w+\s*$", l):
            l = f"{l.rstrip()} (Final Stage)"
        # jogos anulados ("[Apr 25 - annulled]" até a linha em branco): saem da leitura; a linha fica vazia para não mudar
        # a numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo ("Jeanne d'Arc", "Fada N'Gourma"): o leitor comum recusa a linha em que ele é o mandante
        # (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # tabela com a cidade depois dos números ("3.Clube  26 12 9 5 33-23 45  (Cidade)"): a cidade vai para junto
        # do nome
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?)(\s+\d+(?:\s+\d+){3}\s+\d+-\s*\d+\s+\d+)\s+(\([^)]+\))(.*)$", r"\1 \3\2\4", l)
        # nota entre o nome e os números numa linha de tabela ("[-3]", "[*2]"): a linha não era lida e a tabela se partia
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # "Poule A:", "Pool B" (1997/98): o leitor comum só reconhece "Group A" como título de grupo
        l = re.sub(r"^(?:Poule|Pool) ([A-Z]):?(\s*\[[^\]]*\])?\s*$", r"Group \1\2", l)
        # tabela sem os gols, com um traço no lugar ("14  8  5  1 - 21"): o traço era lido como "-21" pontos; sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+\s+\d+\s+\d+\s+\d+)\s+-\s+(\d+\b)", r"\1  \2", l)
        # cidade entre colchetes depois dos números ("11.USCO  22  4  8 10 17-27 20  Relegation Playoff  [Banfora]",
        # 2002 a 2005/06): vai para junto do nome, que o clube() usa
        if (t := rsssf_africa.linha_tabela(l)) and "(" not in t["nome"] and \
                (mc := re.search(rf"\[({_CIDADES})\??\]", l)) and l.find(t["nome"]) >= 0:
            k = l.find(t["nome"]) + len(t["nome"])
            l = l[:k] + f" ({mc.group(1)})" + l[k:mc.start()] + l[mc.end():]
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            # (com nota: "Boulgou lt  USFA   [by 4 or 5 goals]" -> "[lt; by 4 or 5 goals]", a marca e a nota juntas)
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[0-3 awarded; ...]", "[1-0 awarded; EFO players abd ...]": o leitor comum só pega o placar dado quando vem
            # depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
            # "[awarded 0-3 loss to both]": derrota para os dois; o leitor comum só conhece "against both"
            l = re.sub(r"\bloss(es)? to both\b", r"loss against both", l)
            # "Groupe A" (francês): o leitor comum só conhece "Group"
            l = re.sub(r"^(\s*)Groupe\b", r"\1Group", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("Championnat National de 1ère Division", 2001 a
    2008/09; "Championnat National Première Division", 2009/10 a 2022/23; "Ligue 1", de 2023/24 em diante); as páginas de
    2009/10 em diante repetem o título no índice do topo e o põem de novo antes da liga: vale o último dos primeiros 40.
    Sem título (1963/64, 1998/99, 2000), logo depois do cabeçalho. O fim é o FIM_PADRAO (a copa ou outra competição depois
    da primeira tabela ou jogo)."""
    rx = r"^(Championnat National (de 1[èe]re Division|Premi[èe]re Division)|Ligue 1)\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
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


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo: as copas (Coupe du Faso, Coupe Nationale,
# Super Coupe, Supercoupe AJSB, Coupe des Leaders, Coupe de Radio National), a 2ª e a 3ª divisões, as ligas regionais, os
# play-offs de acesso e de rebaixamento com clubes da 2ª divisão (fora do escopo, como o play-off de acesso de Moçambique)
# e a navegação do fim da página ("1997.", "1998/99.")
FIM_SEMPRE = (r"^(Cup\b|Cups\b|Cup Tournaments|Coupe\b|Super ?Coupe|Supercoupe|Super Cup|FA Cup|Burkina Faso Cups|"
              r"Championnat National (de )?(Deuxi[èe]me )?Division ?2|Championnat National Deuxi[èe]me|Super Division 2|"
              r"Division [23]\b|Troisi[èe]me Division|Regional Leagues|Ligue R[ée]gional|Tournoi\b|"
              r"(Ouagadougou |Bobo(-Dioulasso)? )?Promotion/Relegation|Relegation Play-?offs?\b|Bobo Playoff|"
              r"Promotion Play-?off|Play[- ]?Off\s*$|\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|older data)")
# ("Rounds 10-14 and final tables missing.", 1997/98, era lida como jogo pelo "10-14")
IGNORAR: list[str] = [r"^Rounds \d+-\d+ and final"]


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição (a copa e as ligas
    regionais, em qualquer ponto)."""
    viu = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if re.match(FIM_SEMPRE, s):
            return i
        if ls[i][:1].isspace():   # linha recuada é continuação de nota, não título
            continue
        if not viu:
            viu = bool(rsssf_africa._jogo(ls[i]) or rsssf_africa.linha_tabela(ls[i]))
            continue
        if re.match(FIM_PADRAO, s, re.I):
            return i
    return len(ls)


def _linha_matriz(l: str) -> bool:
    return len(re.findall(r"\b\d{1,2}-\d{1,2}\b", l)) >= 5 and not rsssf_africa.linha_tabela(l)


def _limpa(ls: list[str]) -> list[str]:
    """Tira as linhas das tabelas de confrontos (lidas à parte) e junta autores que continuam na linha de baixo."""
    saida = ["" if _linha_matriz(l) else l for l in ls]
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
        jogos += matriz_por_cabecalho(e.matriz)
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ tabela de confrontos

# tabelas de confrontos com cabeçalho de siglas ("Team  ASS  AFY  UFA ..."): página -> [(linha do cabeçalho, grupo)]
# (2011/12: os grupos A e B da "First Stage"; a da "Super Division" repete os jogos das rodadas, que valem)
MATRIZES: dict[str, list[tuple[int, str]]] = {"burkf2012": [(42, "A"), (71, "B")]}


def matriz_por_cabecalho(pagina: str) -> list[rsssf_africa.Jogo]:
    """Jogos das tabelas de confrontos de MATRIZES: mandante na linha (o nome escrito, até a primeira lacuna de dois
    espaços), visitante na coluna (as colunas são as siglas do cabeçalho, na ordem das linhas). A diagonal não tem célula
    (na 1ª linha os placares começam na coluna da 1ª sigla): os n-1 placares de cada linha vão, na ordem, para as colunas
    dos outros clubes. Os jogos vêm sem data e sem rodada (texto "pagina:linha:coluna")."""
    ls = linhas(pagina)
    jogos = []
    for h, grupo in MATRIZES.get(pagina, []):
        assert ls[h].split()[0] == "Team", (pagina, h, ls[h])
        n = len(ls[h].split()) - 1
        linhas_m = [k for k in range(h + 1, h + 1 + n)]
        nomes = [re.split(r"\s{2,}", ls[k].strip())[0] for k in linhas_m]
        for r, k in enumerate(linhas_m):
            placares = list(re.finditer(r"(?<![\d-])(\d{1,2})-(\d{1,2})(?![\d-])", ls[k]))
            assert len(placares) == n - 1, (pagina, k, len(placares))
            for col, m in zip([c for c in range(n) if c != r], placares):
                jogos.append(rsssf_africa.Jogo(linha=k * 100 + col, mandante=nomes[r], visitante=nomes[col],
                                               gm=int(m.group(1)), gv=int(m.group(2)), grupo=grupo,
                                               texto=f"{pagina}:{k}:{col}"))
    return jogos


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (só a posição, ou a posição, os jogos e os pontos; a de 2000 com os números de parte dos
    clubes): [{pos, nome, j, v, e, d, gp, gc, pts, obs}], com None no que a página não traz."""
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
        nome, resto = m.group(2).strip(), (m.group(3) or "")
        if (mn := re.search(r"\s\d", nome)):   # "Association Sportive Forces Arme National (ASFAN) 24": o nome acaba no número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        resto = re.sub(r"\[[A-Z/]+\]", "", resto)   # a sigla ("[EFO]", "[ASFA/Y]", 2000)
        obs = " ".join(re.findall(r"\[[^\]]*\]|[A-Z][a-z]+(?:,? [A-Za-z' ]+)?$", resto))
        gols = re.search(r"(\d+)-\s*(\d+)", resto)   # "22 14 4 4  50-21  46"
        if gols:
            resto = resto[:gols.start()] + " " + resto[gols.end():]
        # (o saldo sem os gols, "+30", "-12", "GD:+26", e o traço sozinho, "-", não são números da tabela)
        resto = re.sub(r"GD:\s*[+-]\s*\d+|(?<!\d)[+-]\s*\d+|(?<!\S)-(?!\S)", " ", resto)
        nums = [int(x) for x in re.findall(r"(?<![\d+-])\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))]
        if len(nums) == 1:   # "1.ASFAN  24": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums and nums[0] is not None else None
        pts = nums[-1] if len(nums) >= 2 else None
        ved = nums[1:4] if len(nums) == 5 and nums[1] + nums[2] + nums[3] == j else [None] * 3   # "22 5 5 12  20"
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j,
                      "v": ved[0], "e": ved[1], "d": ved[2],
                      "gp": int(gols.group(1)) if gols else None, "gc": int(gols.group(2)) if gols else None, "pts": pts,
                      "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """burkfchamp.html: temporada -> (campeão, ""), um por linha ("1961  ASFB", "1975  Silures   2-1 RC Kadiogo": o
    campeão e, ao lado, um placar que a lista não explica), até a contagem ("Number of Championships (63)"). A lista usa o
    ano do fim da temporada (ROTULO_LISTA) e não tem vice. "no competition" (1981, 1982), "abandoned" (2020) e o 2027 vazio
    ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for l in linhas("burkfchamp"):
        if l.strip().startswith("Number of Championships"):
            break
        m = re.match(r"^(\d{4})\s+(\S.*?)\s*$", l)
        if not m or re.search(r"no competition|abandoned", m.group(2)):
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:6]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
