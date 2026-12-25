"""Lê os jogos de cada edição do campeonato da Libéria: trechos das páginas da RSSSF (data/coleta/lbr-1/rsssf/) com o
leitor comum (rsssf_africa) e a classificação incompleta das páginas antigas (só a ordem, a ordem e os pontos, o topo ou
os participantes).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")}.
Uso direto: python coleta/lbr-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (na Libéria: grupos e uma fase final em 1992, 2000/01, 2002, 2015 e 2018; os play-offs do rebaixamento entre clubes da
# 1ª divisão de 2015 e 2021/22)
FASES = [
    (r"^(Group Stage|Group Phase|First Stage|Regular (Season|Stage))\b", ""),
    (r"^(Final stage|Final Phase|Final Round|Championship Playoff|Championship Final)\b", "Fase final"),
    (r"^Second Relegation Play-?off\b", "Grupo do rebaixamento"),   # (2021/22: o triangular dos três últimos)
    (r"^(First )?Relegation Play-?off\b", "Desempate do rebaixamento"),
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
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
        # jogos anulados ("[Apr 25 - annulled]" até a linha em branco): saem da leitura; a linha fica vazia para não
        # mudar a numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo ("St. Joseph's Warriors"): o leitor comum recusa a linha em que ele é o mandante (protege de
        # "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # campanha do clube excluído, na linha de baixo do nome, sem o nome ("   record at disqualification:  26  3  2 21
        # 18-60  11"): era lida como uma tabela de um clube só; sai (o clube vai pelo ANULA_CLUBE)
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 6.Clube  [*] 19  5  9 ...", "[*2]", "[-]"): a linha não
        # era lida e a tabela se partia; a nota sai (fica explicada no relatório)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # "4,St Anthony" (2000/01): a vírgula no lugar do ponto da posição
        l = re.sub(r"^(\s*\d{1,2}),(?=[A-Z])", r"\1.", l)
        # tabela com o espaço depois do traço dos gols ("25-  9", 2000/01) o leitor já aceita; a coluna de pontos com
        # "pts" ("15 pts") é a classificação incompleta (parcial)
        # cidade entre colchetes depois dos números (" 1. Mighty Barolle  14 12 0 2 23- 6 36  [Monrovia]", 1993): sai
        # (a cidade não muda o clube)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*\d)\s+(?:\w+\s+)?\[(?:Monrovia|Yakepa|Sanniquellie|Ganta|Buchanan)\]\s*$", r"\1",
                   l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido (como no ven-1); a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "Invincible Eleven  awd LPRC Oilers  [awarded to LPRC Oilers; IE forfeit]": vitória dada sem placar; o
            # leitor lia empate. Vira "w-l" / "l-w" pelo nome do vencedor na nota
            m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s+(\[awarded (?:0-0 win )?to ([^;,\]]+).*)$", l)
            if m:
                quem = rsssf_africa.chave(m.group(4))
                casa = rsssf_africa.chave(m.group(1))
                # (pelo começo do nome ou pelas iniciais: "awarded to IE" é o Invincible Eleven)
                lado = ("w-l" if quem[:5] == casa[:5] or quem.split()[0] == casa.split()[0] or
                        quem == "".join(p[0] for p in casa.split()) else "l-w")
                l = f"{m.group(1)}  {lado}  {m.group(2)}  {m.group(3)}"
            # "[0-2, awarded; ...]" e "[0-3 awarded; abd at 1-2]": o leitor comum só pega o placar dado quando vem depois
            # de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}),? awarded", r"[awarded \1-\2", l)
            # "[awarded 0-0 loss to both]": derrota para os dois; o leitor comum só conhece "against both"
            l = re.sub(r"\bloss(es)? to both\b", r"loss against both", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("First Division 1992", "Championship 1993", "First
    Division 1999/2000", "National Football Championship League", 2002; "National Premiership League", 2003 a 2012;
    "First Division" ou "First Division 2016", de 2013 em diante); as páginas de 2010 em diante repetem o título no índice
    do topo e o põem de novo antes da liga: vale o último dos primeiros 40 (em 2010/11 e 2012 o "First Division" do índice
    é a 2ª divisão e vem antes). O fim é o FIM_PADRAO (a copa ou outra competição depois da primeira tabela ou jogo)."""
    rx = (r"^(First Division(?: \d{4}(?:/\d{2,4})?)?|Championship \d{4}|National (?:Football Championship|Premiership) "
          r"League)\s*$")
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só
ANO_UNICO: dict[str, int] = {}


# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
# (2024/25: a página começa pela 4ª rodada, em 16 de outubro; as rodadas 1 a 3 foram jogadas em dezembro, depois da 13ª,
# e o começo estimado pela 1ª rodada punha outubro e novembro em 2025)
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {"2024/25": (10, 1)}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. ANO_UNICO: temporada de duas metades jogada inteira num
    ano só; INICIO_TEMPORADA: (mês, dia) do começo, quando a 1ª rodada não diz (retomada depois de parada longa)."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo (as copas, os torneios e as divisões de
# baixo; a navegação do fim da página, "1998/99", "2002", "1997/98 (cup)")
FIM_SEMPRE = (r"^(Cup Tournaments|Cups \d{4}|Cup Final|Super ?Cup|FA Cup|LFA\b.*\bCup\b|Liberia\b.*\b(Cup|Tourney)\b|"
              r"\d{4} Knock-?out|Knock-?out Tournament|Sillah|Year-End|Second Level|Third Level|Fourth Level|"
              r"Second Division|Third Division|Fourth Division|Regional Leagues|National County|"
              r"\d{4}(/\d{2,4})?( \(cup\))?\s*$|list of (cup )?(champions|winners)|About this document)")
IGNORAR: list[str] = [r"^Table \(based on known"]


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição (a copa e os torneios, em
    qualquer ponto)."""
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


def _limpa(ls: list[str]) -> list[str]:
    """Tira as notas de outra fonte que repetem números e junta autores que continuam na linha de baixo."""
    saida = ["" if re.search(r"\binstead of\b", l) else l for l in ls]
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


# edições em que as rodadas da 1ª fase misturam os dois grupos sem dizer qual é qual (2002: as tabelas dos grupos vêm
# antes dos jogos, e o título "Group 2" da última contaminava todos os jogos)
GRUPO_PELA_TABELA: set[str] = {"2002"}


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
    """Classificação incompleta das páginas antigas: [{pos, nome, j, v, e, d, gp, gc, pts, obs, participante}], com None
    no que a página não traz. Formatos: " 1.St Joseph Warriors" (só a ordem, 1979 e 1996), " 1.Mighty Barolle  22  34"
    (jogos e pontos, 1986 e 1989), "12.Roosters   Relegated" (só a posição), "  ." (as posições que faltam), as linhas
    depois de "Participants (8):" (uma ou duas colunas, o nome com a cidade sem parêntese: "Bame Monrovia", 1984 e 1986),
    "Other Participants:" (1994) e "Participants:" (1999: "Invincible Eleven  (champions)", "Young Eagles  (relegated)").
    Participante sem posição: pos None e participante True; o clube que já tem posição não se repete."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida: list[dict] = []
    participantes = False
    grupo = ""
    for l in linhas(pagina)[ini:fim]:
        s = l.strip()
        if not s or re.fullmatch(r"[-.\s]+", s) or re.match(r"^(First Division|Top Final Table|Final Table)", s):
            continue
        if re.match(r"^(Other )?Participants\b", s):
            participantes = True
            continue
        if re.match(r"^Champions:", s):
            participantes = False
            continue
        if (mg := re.fullmatch(r"Group ([A-Z])", s)):   # 2015: os topos dos dois grupos
            grupo = mg.group(1)
            continue
        if re.match(r"^NB\b", s) or (l[:1].isspace() and re.match(r"^[a-z]", s)):   # nota e a continuação dela
            continue
        if re.match(r"^(Second Division|Promoted|Relegated|Topscorer)\b", s):
            break
        m = re.match(r"^\s*(\d{1,2})(\?)?\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        if m and not participantes:
            nome, resto = m.group(3).strip(), (m.group(4) or "")
            incerta = bool(m.group(2))   # "4?.Monrovia Club Breweries" (2007): posição com interrogação
            if (mn := re.search(r"\s(\d+)$", nome)):   # "Black Star            5" (um espaço só antes dos jogos)
                nome, resto = nome[:mn.start()].strip(), f"{mn.group(1)}  {resto}"
            nums = [int(x) for x in re.findall(r"(?<![\d?-])\d+(?![\d-])", re.sub(r"(?:\?|\d+)-\s*\d+", " ", resto))]
            j = nums[0] if len(nums) >= 2 else None
            pts = nums[-1] if nums else None
            # "30  17 10  3   61" (jogos, vitórias, empates, derrotas e pontos, sem os gols: 2005, 2008, 2012)
            ved = nums[1:4] if len(nums) == 5 and nums[1] + nums[2] + nums[3] == nums[0] else [None] * 3
            obs = " ".join(re.findall(r"[A-Za-z]+", resto))
            gols = re.search(r"(?<![\d?])(\d+)-\s*(\d+)", resto) if ved[0] is not None else None
            saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j, "v": ved[0], "e": ved[1],
                          "d": ved[2], "gp": int(gols.group(1)) if gols else None,
                          "gc": int(gols.group(2)) if gols else None, "pts": pts, "obs": obs, "participante": False,
                          "grupo": grupo, "incerta": incerta})
            continue
        if participantes:
            for parte in re.split(r"\s{3,}(?![\s(])", s):
                obs = ""
                if (mo := re.search(r"\s*\((champions|relegated)\)\s*$", parte)):
                    obs = mo.group(1)
                    parte = parte[:mo.start()]
                saida.append({"pos": None, "nome": parte.strip(), "cidade": None, "j": None, "v": None, "e": None,
                              "d": None, "gp": None, "gc": None, "pts": None, "obs": obs, "participante": True,
                              "grupo": "", "incerta": False})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """liberchamp.html: temporada -> (campeão, ""), um por linha ("1963    Invincible Eleven (Monrovia)"), até a contagem
    ("Number of (Known) Titles (52)"). A lista não tem vice. "not known" (1956-62), "no competition", "competition
    apparently annulled" (1969), "abandoned due to civil war" (2003), "abandoned" (2019/20) e a 2026/27 em branco ficam
    de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for l in linhas("liberchamp"):
        if l.strip().startswith("Number of (Known) Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not known|no competition|annulled|abandoned", m.group(2)):
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, "")
    return saida


# ------------------------------------------------------------------------------------------------ ogol

def _ogol_por_ano() -> dict[int, list[dict]]:
    """Jogos do ogol por edição (id da edição)."""
    pasta = PASTA_DADOS / "ogol"
    saida: dict[int, list[dict]] = {}
    for ed in json.loads((pasta / "edicoes.json").read_text(encoding="utf-8")):
        f = pasta / f"{ed['id']}.json"
        if f.exists():
            saida.setdefault(ed["id"], []).extend(json.loads(f.read_text(encoding="utf-8")))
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:8]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
