"""Lê os jogos de cada edição do campeonato da Guiné-Bissau: trechos das páginas da RSSSF (data/coleta/gnb-1/rsssf/) com
o leitor comum (rsssf_africa), depois de levar os formatos das páginas ao do leitor (linhas()).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na página}.
Uso direto: python coleta/gnb-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (na Guiné-Bissau: liga de turno e returno; dois grupos e a final em 1986/87; três grupos e o playoff do título em 1996;
# duas séries e a final em 2020/21)
FASES = [
    # (as fases de partida dos anos antigos: "Regional stage", "Preliminary stage [aka Regional Stage]", "Zonal Stage",
    # "First Stage [aka Zonal Stage]", "Preliminar Stage")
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


_MESES ="Janeiro|Fevereiro|Março|Abril|Maio|Junho|Julho|Agosto|Setembro|Outubro|Novembro|Dezembro"
# "1º de Agosto", "17 de Maio", "1° de Agosto", "1º Agosto" (sem o "de" só com o º ou o °)
_RE_DATA_NOME = re.compile(rf"(?<![\w-])(\d{{1,2}})(?:[ºo°]? de|[º°]) ({_MESES})\b")
_EXTENSO = dict(enumerate(
    "Zero Primeiro Dois Três Quatro Cinco Seis Sete Oito Nove Dez Onze Doze Treze Catorze Quinze Dezasseis Dezassete "
    "Dezoito Dezanove Vinte Vinte-e-Um Vinte-e-Dois Vinte-e-Três Vinte-e-Quatro Vinte-e-Cinco Vinte-e-Seis Vinte-e-Sete "
    "Vinte-e-Oito Vinte-e-Nove Trinta Trinta-e-Um".split()))


# cidades que a página põe entre colchetes depois dos números de uma linha de tabela
_CIDADES = (r"Bissau|Bafatá|Gabú|Bolama|Bula|Canchungo|Mansôa|Mansabá|Bissorã|Farim|Buba|Catió|Pefine|Cuntum|"
            r"Bubaque|Pelundo|São Domingos|Sonaco|Cacine|Cumura|Bambadinca|Nhacra|Binar")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    modo, pos = "", 0
    anulado = False
    fase2 = False
    for l in ls:
        l = l.replace("\t", "    ")
        # grupos da 2ª fase ("Final Stage" / "Super Division" / "Championship Playoff" com "Group 1", "Group 2"): o leitor
        # comum volta à 1ª fase num "Group 1" depois da fase final (nas outras ligas ela é mata-mata); com o parêntese o
        # título fica na fase em vigor
        if re.match(r"^\s*(Final Stage|Second Stage|Super Division|Championship (Round|Stage|Group|Playoff)|"
                    r"Relegation (Playoff|Round|Group|Stage)|Promotion/Relegation)\b", l):
            fase2 = True
        elif re.match(r"^\s*(First Stage|Group Stage|Cup|Super Cup|Premier League|League Division)\s*$", l):
            fase2 = False
        if fase2 and re.match(r"^\s*Group \w+\s*$", l):
            l = f"{l.rstrip()} (Final Stage)"
        # jogos anulados ("[Apr 25 - annulled]" até a linha em branco, 2018/19: "all matches played prior to Jun 20 were
        # annulled"): saem da leitura; a linha fica vazia para não mudar a numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo ("Jeanne d'Arc", "Centre d'Animation"): o leitor comum recusa a linha em que ele é o mandante
        # (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # 1984: linha da matriz numerada ("1. Simba ...  0-0 1-1 ...  14 7 6 1 17-10 20" ou "... 14- 9 ( 7-17)  1 7 6"):
        # vira a linha da tabela; os jogos saem da matriz (matriz_numerada, que lê o texto cru)
        if pagina in MATRIZ_NUMERADA and (t := _linha_da_matriz(l)):
            l = t
        # clubes com data no nome ("1º de Agosto", "17 de Maio", "4 de Abril"): o número quebra a linha da tabela e a do
        # jogo; vira o número por extenso ("Primeiro de Agosto", "Dezassete de Maio"); o nome de exibição volta ao número
        l = _RE_DATA_NOME.sub(lambda m: f"{_EXTENSO[int(m.group(1))]} de {m.group(2)}", l)
        # tabela com a cidade depois dos números ("3.Clube  26 12 9 5 33-23 45  (Cidade)"): a cidade vai para junto
        # do nome
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?)(\s+\d+(?:\s+\d+){3}\s+\d+-\s*\d+\s+\d+)\s+(\([^)]+\))(.*)$", r"\1 \3\2\4", l)
        # campanha do clube excluído, na linha de baixo do nome, sem o nome ("   record at disqualification:  26  3  2 21
        # 18-60  11", 2006/07, 2019/20, 2020/21): era lida como uma tabela de um clube só; sai (o clube vai pelo
        # ANULA_CLUBE)
        # (e "  last known record:  25  4  7 14  24-54  19", 2000: a campanha do State House, que desistiu)
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 6.KCB (Nairobi)  [-16] 19  5  9 ...", "[*2]", "[-]",
        # 2002/03): a linha não era lida e a tabela se partia; a nota sai (fica explicada no relatório)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # nome antigo com "ex-" ("ex-Benfica"): o leitor comum recusa o mandante em minúscula e o jogo sumia; o "ex-" sai
        l = re.sub(r"(?<![\w-])ex-(?=[A-Z])", "", l)
        # tabela sem os gols, com um traço no lugar ("1. Atlético Clube de Bissorã   7  4  2  1  -  14", 2010/11): o
        # traço era lido como "-14" pontos; sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+\s+\d+\s+\d+\s+\d+)\s+-\s+(\d+\b)", r"\1  \2", l)
        # "Estrela Negra Bolama    1t  Benfica" (1991/92, 1993, 1997, 2006/07): o "lt" (perdeu) digitado com o número 1
        l = re.sub(r"(?<=\S)(\s+)1t(\s+)(?=\S)", r"\1lt\2", l)
        # zonas (1976 a 1999): "Zona Norte", "Zona Centro", "Zona Sul", "North Group", "Center Group", "South Group"
        # viram "Group N", "Group C", "Group S" (o leitor comum não conhece "Centro"); "Grupo A" o leitor já conhece
        l = re.sub(r"^\s*(?:Zona Norte|North Group|North Zone)\b", "Group N", l)
        l = re.sub(r"^\s*(?:Zona Centro|Center Group|Centre Group|Center Zone|Central Zone)\b", "Group C", l)
        l = re.sub(r"^\s*(?:Zona Sul|South Group|South Zone)\b", "Group S", l)
        # "Série A", "Série B [Jun 23]" (2020/21): viram "Group A", "Group B"
        l = re.sub(r"^\s*S[ée]rie ([A-Z])\b", r"Group \1", l)
        # "Poule A" (2004, 2019): o leitor comum só reconhece "Group A" como título de grupo
        l = re.sub(r"^(?:Poule|Pool) ([A-Z])(\s*\[[^\]]*\])?\s*$", r"Group \1\2", l)
        # tabelas dos anos 1990 sem posição: "Teams  P  W  SD  GLD  L  GF  GA  GD  PTS" (empate com gols e empate sem gols,
        # 1993 e 1994) ou "Teams  P  W  D  L  GF  GA  GD  PTS" (1995 e 1996): viram "N.Clube  J V E D GP-GC PTS"
        if re.match(r"^\s*Teams\s+P\s+W\b", l):
            modo, pos = ("sd" if re.search(r"\bSD\b", l) else "d"), 0
            saida.append(l)
            continue
        if modo:
            n = r"(\d+|-)"
            m = re.match(rf"^(\S.*?)\s+(\d+)\s+{n}\s+{n}\s+{n}" + (rf"\s+{n}" if modo == "sd" else "")
                         + r"\s+(\d+)\s+(\d+)\s+[+-]?\s?\d*\s+(\d+)\s*$", l)
            if m:
                g = [0 if x == "-" else int(x) for x in m.groups()[1:]]
                if modo == "sd":
                    j, v, sd, gld, d, gp, gc, pts = g
                    e, nota = sd + gld, f"  [{sd} com gols, {gld} sem gols]"
                else:
                    j, v, e, d, gp, gc, pts = g
                    nota = ""
                pos += 1
                saida.append(f"{pos:2d}.{m.group(1).strip():30s} {j:3d} {v:3d} {e:3d} {d:3d} {gp:3d}-{gc:<3d} {pts:3d}{nota}")
                continue
            if l.strip() and not re.match(r"^[\s-]+$", l):
                modo = ""
        # tabela sem o ponto depois da posição (" 1 Sporting     24  15   6   3  47-19  36 Champions", 1993/94; "  1 Benfica
        # 6   6   0   0  22   4  12", 1995, com os gols separados): vira "N.Clube  J V E D GP-GC P"
        m = re.match(r"^\s*(\d{1,2})\s+([A-Za-zÀ-ÿ][^\d\[]*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*(?:-|\s)\s*(\d+)\s+(\d+)"
                     r"(\s.*)?$", l)
        if m:
            g = [int(x) for x in m.groups()[2:9]]
            l = f"{int(m.group(1)):2d}.{m.group(2).strip():28s} {g[0]:3d} {g[1]:3d} {g[2]:3d} {g[3]:3d} {g[4]:3d}-{g[5]:<3d} {g[6]:3d}" \
                f"{m.group(10) or ''}"
        # o topo da tabela só com os pontos, sem o ponto depois da posição ("  1 Mansabá     27 pts", "  2 Portos      25",
        # 1995): ganha o ponto
        l = re.sub(r"^(\s*\d{1,2}) (?=[A-Za-zÀ-ÿ][^\d]*\s\d+\s*(?:pts)?\s*$)", r"\1.", l)
        # 1990 a 1992: "14  9/ 3   4" (vitórias, empates com gols / sem gols, derrotas)
        m = re.match(r"^(\s*\d{1,2}\.\s*\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)/\s*(\d+)\s+(\d+)\s+(\d+-\s*\d+)\s+(\d+)(.*)$", l)
        if m:
            e = int(m.group(4)) + int(m.group(5))
            l = (f"{m.group(1)}  {m.group(2)} {m.group(3)} {e} {m.group(6)} {m.group(7)} {m.group(8)}"
                 f"  [{m.group(4)} com gols, {m.group(5)} sem gols]{m.group(9)}")
        # 1985 e 1986: " 1. Young Africans  14-18  (19- 9)  6  6  2" (jogos-pontos, gols, vitórias, empates, derrotas)
        m = re.match(r"^(\s*\d{1,2}\.\s*\S.*?)\s+(\d+)-\s*(\d+)\s+\(\s*(\d+)-\s*(\d+)\)\s+(\d+)\s+(\d+)\s+(\d+)(.*)$", l)
        if m:
            l = (f"{m.group(1)}  {m.group(2)} {m.group(6)} {m.group(7)} {m.group(8)} {m.group(4)}-{m.group(5)} {m.group(3)}"
                 f"{m.group(9)}")
        # cidade entre colchetes numa linha de tabela (" 2.Bush Bucks [Durban]  34  20 ..."): a linha não era lida e a
        # tabela se partia (1985, 1986); vira parênteses, que o clube() ignora
        # (com acento: "[Labé]", "[Boké]", "[Dubréka]", 2006)
        l = re.sub(r"^(\s*\d{1,2}\.\s*[^\[\d]+?)\s*\[([A-Za-zÀ-ÿ' .]+)\](?=\s+\d)", r"\1 (\2)", l)
        # cidade entre colchetes depois dos números (" 4.Al-Ahli  30 13 12 5 48-31 51  [Tripoli]", "35 [Tripoli] Champions"):
        # vai para junto do nome, que o clube() usa ("Al-Ahli" sozinho é o de Trípoli ou o de Benghazi)
        if (t := rsssf_africa.linha_tabela(l)) and "(" not in t["nome"] and \
                (mc := re.search(rf"\[({_CIDADES})\??\]", l)) and l.find(t["nome"]) >= 0:
            k = l.find(t["nome"]) + len(t["nome"])
            l = l[:k] + f" ({mc.group(1)})" + l[k:mc.start()] + l[mc.end():]
        if not rsssf_africa.linha_tabela(l):
            # "Heroes   ann  Akol   [annulled; originally 3-0]" (2002/03: os jogos do Akol no returno): o placar original
            # volta para o lugar do "ann"; a nota "annulled" faz do jogo um anulado (o pacote guarda o placar na observação)
            m = re.match(r"^(\S.*?)\s+ann\s+(\S.*?)\s+(\[annulled[;,] originally (\d{1,2})-(\d{1,2}).*)$", l)
            if m:
                l = f"{m.group(1)}  {m.group(4)}-{m.group(5)}  {m.group(2)}  {m.group(3)}"
            # "COD Meknes     - SA Sale           5-2" (placar no fim, 1990s): volta ao "A  5-2  B"
            m = re.match(r"^(\S.*?\S)\s+-\s+(\S.*?\S)\s{2,}(\d{1,2}-\d{1,2})(.*)$", l)
            if m:
                l = f"{m.group(1)}  {m.group(3)}  {m.group(2)}{m.group(4)}"
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido (como no ven-1); a nota "[bt]" fica no jogo
            # (com nota: "Man  lt  Alliance   [by 1 goal?]" -> "[lt; by 1 goal?]", a marca e a nota juntas)
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "Sonni   awd CO Bamako   [awarded 0-0 win to Sonni, COB dns]": vitória dada sem gols (a tabela conta a
            # vitória com 0-0); o leitor lia empate. Vira "w-l" / "l-w" pelo nome do vencedor na nota
            m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s+(\[awarded 0-0 win to ([^;,\]]+).*)$", l)
            if m:
                quem = rsssf_africa.chave(m.group(4))
                casa = re.sub(r"^(as|fc|cs|us|js|ac) ", "", rsssf_africa.chave(m.group(1)))
                lado = "w-l" if re.sub(r"^(as|fc|cs|us|js|ac) ", "", quem)[:5] == casa[:5] else "l-w"
                l = f"{m.group(1)}  {lado}  {m.group(2)}  {m.group(3)}"
            # "USFAS   V-D Djoliba" (victoire / défaite, 2000/01): o mesmo que "bt" / "lt"
            l = re.sub(r"^(\S.*?)\s+V-D\s+(\S.*?)\s*$", r"\1  w-l  \2  [bt]", l)
            l = re.sub(r"^(\S.*?)\s+D-V\s+(\S.*?)\s*$", r"\1  l-w  \2  [lt]", l)
            # "[0-3 awarded; abd at 1-2]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            # (e "[2-0, awarded; Tombali dns]", 1993 a 1996, "[awd 3-0; Mansabá player inelegible ...]", 2000)
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}),? awarded", r"[awarded \1-\2", l)
            l = re.sub(r"\[awd (\d{1,2})-(\d{1,2})\b", r"[awarded \1-\2", l)
            # "FC Canchungo  awd Sporting Bafatá  [0-0 awarded; Canchungo dns]" (1974/75 e 1976/77): vitória dada sem gols
            # ao adversário de quem não apareceu (a tabela conta a vitória com 0-0); o leitor lia empate. Vira "w-l" /
            # "l-w" pelo nome de quem não apareceu
            m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s+(\[awarded 0-0; ([^;,\]]+?) dns.*)$", l)
            if m:
                falta = rsssf_africa.chave(m.group(4)).split()
                casa = rsssf_africa.chave(m.group(1)).split()
                lado = "l-w" if falta and falta[-1] in casa else "w-l"
                # (o "0-0" sai da nota: não houve jogo, e o leitor o tomava pelo placar de campo)
                l = f"{m.group(1)}  {lado}  {m.group(2)}  {m.group(3).replace('[awarded 0-0;', '[awarded;')}"
            # derrota dada aos dois ("[0-3 awarded; both teams dns]", 1981/82 a 1985/86; "[0-3 awarded to both; ...]"): as
            # tabelas contam a derrota dos dois; o leitor lia a vitória de um deles. Vira o "against both" do leitor comum
            # ("[0-3 awarded; both teams / with same colours!]", 2004/05, é a derrota só do mandante)
            l = re.sub(r"\[awarded (\d{1,2})-(\d{1,2})(?=;\s*both teams dns|\s+to both)", r"[awarded \1-\2 against both", l)
            # "[awarded 0-0 loss to both]" (2023/24, rodadas 13 e 14 boicotadas): derrota para os dois; o leitor comum só
            # conhece "against both"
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
    """(início, fim) da 1ª divisão: começa logo depois do título ("Campeonato Nacional da 1ª Divisão", 1974/75 a 1989/90 e
    2000 a 2008/09, às vezes com "[National Championship]"; "Campeonato Nacional", 1990/91 a 1997; "I Divisão", de 2009/10
    em diante); as páginas de 2016/17 em diante repetem o título no índice do topo e o põem de novo antes da liga: vale o
    último dos primeiros 40. O fim é o FIM_PADRAO (a copa ou outra competição depois da primeira tabela ou jogo)."""
    rx = r"^(Campeonato Nacional da 1. Divis[ãa]o\b.*|Campeonato Nacional|I Divis[ãa]o)\s*$"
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


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo (a copa e os torneios regionais)
# (na Guiné-Bissau: a Taça Nacional e a Supertaça, os torneios ("Torneio Início", "Taça PNUD", "Other cup
# tournaments", "Other Tournaments"), a 2ª e a 3ª divisões e os campeonatos provinciais; a navegação do fim da página,
# "1975/76", "2000")
FIM_SEMPRE = (r"^(Cup Tournaments|Other [Cc]up [Tt]ournaments|Other Tournaments|Cups \d{4}|Cup \d{4}|Ta[çc]a\b|"
              r"Super ?Ta[çc]a|National (Super )?Cup|Super Cup|SuperCup|Second Level|Second level|"
              r"Campeonato Nacional da 2|Campeonato Nacional da II|II Divis[ãa]o|III Divis[ãa]o|"
              r"Campeonato Provincial|Provincial Championships|Promotion tournaments|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|older data)")
# ("Table (based on known results):", 2006/07; a nota da anulação de 1977/78, "Bula FC 0-6 UDIB and FC Tombali 4-12
# Benfica Bissau.", lida como jogo: os dois jogos estão nas rodadas)
IGNORAR: list[str] = [r"^Table \(based on known results", r"^Bula FC 0-6 UDIB and FC Tombali"]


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


# edições em que as rodadas da 1ª fase misturam os dois grupos sem dizer qual é qual (o título "Group B" da tabela
# contaminava os jogos seguintes)
GRUPO_PELA_TABELA: set[str] = set()


# página em que, de um título em diante, os autores vêm sem colchetes, numa coluna à direita do placar, e continuam na
# linha de baixo, bem recuados ("Africa   11-0 Korhogo     Fadel Kéita (2), Koné Ibrahim (pen.), ..."): a fase final de 1999
AUTORES_EM_COLUNA: dict[str, str] = {}


def _autores_em_coluna(jogos: list[rsssf_africa.Jogo], pagina: str) -> None:
    """A "nota" sem colchetes dos jogos depois do título é a lista dos autores: vai para gols_texto, com a continuação."""
    ls = linhas(pagina)
    ini = next((i for i, l in enumerate(ls) if l.strip() == AUTORES_EM_COLUNA[pagina]), None)
    if ini is None:
        return
    for x in jogos:
        if x.linha < ini or not x.nota or "[" in ls[x.linha] or rsssf_africa._NOTA_KW.search(x.nota):
            continue
        txt, k = x.nota, x.linha + 1
        while k < len(ls) and re.match(r"^\s{20,}\S", ls[k]) and not re.search(r"\d-\d", ls[k]):
            txt, k = f"{txt} {ls[k].strip()}", k + 1
        x.gols_texto, x.nota = f"{x.gols_texto} {txt}".strip(), ""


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
        if pagina in AUTORES_EM_COLUNA:
            _autores_em_coluna(j, pagina)
            if e.temporada in GRUPO_PELA_TABELA and x.fase == "":
                x.grupo = ""   # a conferência tira o grupo das tabelas (cada clube está num grupo só)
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
    if e.hist:   # tabela final da lista de tabelas finais (ghahist.html, 1958 a 2000)
        ini, fim = secao_hist(e)
        for t in rsssf_africa.ler([""] * ini + list(linhas(e.hist)[ini:fim]), e.ano_inicio, e.ano_fim)[1]:
            t.secao = "@" + e.hist   # a conferência mostra a página certa (ghahist)
            tabelas.append(t)
    if e.matriz in MATRIZ_NUMERADA:
        jogos += matriz_numerada(e.matriz)
    elif e.matriz in MATRIZ_GRUPOS:
        jogos += matriz_grupos(e.matriz)
    elif e.matriz:
        jogos += matriz(e.matriz, tabelas)
    # ano das datas pela janela da temporada, com a edição inteira (a fase final não define o começo)
    _acerta_anos([x for x in jogos if not x.texto.startswith("ogol")], e)
    return jogos, tabelas


def secao_hist(e: Edicao) -> tuple[int, int]:
    """Linhas da seção da temporada na lista de tabelas finais (o título é a própria temporada: "1958", "1959/60"):
    (início, fim)."""
    ls = linhas(e.hist)
    ini = next((i for i, l in enumerate(ls) if l.strip() == e.temporada), None)
    if ini is None:
        return 0, 0
    fim = next((i for i in range(ini + 1, len(ls)) if re.fullmatch(r"\d{4}(/\d{2})?( \(.*\))?", ls[i].strip())), len(ls))
    return ini, fim


# ------------------------------------------------------------------------------------------------ tabela de confrontos

def matriz(pagina: str, tabelas: list) -> list[rsssf_africa.Jogo]:
    """Tabela de confrontos: cabeçalho de siglas ("WAC KACM MCO ...") e uma linha por clube, mandante na linha e visitante
    na coluna (a diagonal fica em branco). As siglas se repetem (KAC = Kawkab Marrakech e Kénitra), então cada linha é
    ligada ao clube da tabela final pela campanha que a matriz dá (jogos, vitórias, empates, derrotas e gols); sem campanha
    igual, pela ordem (a do cabeçalho é a da tabela). Os jogos vêm sem data e sem rodada (texto "pagina:linha:coluna")."""
    ls = linhas(pagina)
    def _cabecalho(i: int) -> bool:   # linha de siglas seguida de uma linha que começa por uma delas
        t = ls[i].split()
        if len(t) < 8 or not all(re.fullmatch(r"[A-Z][A-Za-z.]{1,7}", x) for x in t):
            return False
        prox = next((ls[k] for k in range(i + 1, min(i + 3, len(ls))) if ls[k].strip()), "")
        return bool(prox.split()) and prox.split()[0] in t and len(re.findall(r"\d{1,2}-\d{1,2}", prox)) >= 5
    h = next((i for i in range(len(ls)) if _cabecalho(i)), None)
    if h is None:
        return matriz_nomes(pagina)
    cab = [(m.start(), m.end(), m.group()) for m in re.finditer(r"\S+", ls[h])]
    centros = [(a + b) / 2 for a, b, _ in cab]
    linhas_m = []
    for i in range(h + 1, min(h + 3 + 2 * len(cab), len(ls))):
        l = ls[i]
        t = l.split()
        if not t:
            continue
        if not re.fullmatch(r"[A-Z][A-Za-z.]{1,7}", t[0]):   # "LARACHE" (1960/61)
            break
        linhas_m.append(i)
    n = len(cab)
    res: dict[tuple[int, int], tuple[int, int, int, int]] = {}
    for k, i in enumerate(linhas_m[:n]):
        for m in re.finditer(r"(\d{1,2})-(\d{1,2})", ls[i]):
            c = (m.start() + m.end()) / 2
            col = min(range(n), key=lambda x: abs(centros[x] - c))
            if col != k:
                res[(k, col)] = (int(m.group(1)), int(m.group(2)), i, col)
    # campanha de cada índice, sem os jogos do clube que desistiu (linha com vários "n/p": a tabela não os conta)
    fora = {k for k, i in enumerate(linhas_m[:n]) if len(re.findall(r"\bn/p\b", ls[i])) >= 3}
    camp = []
    for k in range(n):
        x = [0] * 6
        for (a, b), (gm, gv, _, _) in res.items():
            if k in (a, b) and not ({a, b} & fora and k not in fora):
                gp, gc = (gm, gv) if k == a else (gv, gm)
                x[0] += 1
                x[1 + (0 if gp > gc else 1 if gp == gc else 2)] += 1
                x[4] += gp
                x[5] += gc
        camp.append(x)
    tab = next((t for t in tabelas if len(t.linhas) >= n - 2), None)
    nomes: dict[int, str] = {}
    if tab:
        # o par (linha da matriz, linha da tabela) de campanha mais parecida primeiro (vitórias, empates, derrotas e gols;
        # a campanha da matriz pode ter jogos que a tabela não conta, como os do clube que desistiu); no empate, a ordem
        dist = lambda k, r: sum(abs(a - b) for a, b in zip(camp[k][1:], [r["v"], r["e"], r["d"], r["gp"], r["gc"]]))
        pares = sorted((dist(k, r), abs(k - p), k, p) for k in range(n) for p, r in enumerate(tab.linhas))
        usados_k, usados_p = set(), set()
        for d, _, k, p in pares:
            if k in usados_k or p in usados_p:
                continue
            nomes[k] = tab.linhas[p]["nome"]
            usados_k.add(k)
            usados_p.add(p)
    jogos = []
    for (a, b), (gm, gv, i, col) in sorted(res.items(), key=lambda x: (x[1][2], x[1][3])):
        jogos.append(rsssf_africa.Jogo(linha=i * 100 + col, mandante=nomes.get(a, cab[a][2]), visitante=nomes.get(b, cab[b][2]),
                                       gm=gm, gv=gv, texto=f"{pagina}:{i}:{col}"))
    return jogos


# matriz numerada: cabeçalho "1   2   3 ..." e uma linha por clube ("1. Simba ...  0-0 1-1 ..."), com a campanha nas
# pontas da linha (1984)
MATRIZ_NUMERADA: set[str] = set()
_RE_LINHA_MATRIZ = re.compile(r"^\s*(\d{1,2})\.\s+(\S.*?)\s{2,}(.*)$")


def _linha_da_matriz(l: str) -> str | None:
    """Linha da matriz numerada -> linha de tabela "N.Clube  J V E D GP-GC P". A campanha vem no fim ("14 7 6 1 17-10
    20") ou no formato jogos-pontos ("14- 9 ( 7-17)  1 7 6"; na 1ª linha o "14-20" vem antes dos placares)."""
    m = _RE_LINHA_MATRIZ.match(l)
    if not m or len(re.findall(r"\d+-\s*\d+", l)) < 6:
        return None
    pos, nome, resto = m.groups()
    a = re.search(r"(?<![\d-])(\d+) (\d+) (\d+) (\d+) (\d+)-(\d+) (\d+)\s*$", resto)
    if a:
        j, v, e, d, gp, gc, pts = (int(x) for x in a.groups())
    else:
        b = re.search(r"\(\s*(\d+)-\s*(\d+)\)\s+(\d+)\s+(\d+)\s+(\d+)\s*$", resto)
        if not b:
            return None
        gp, gc, v, e, d = (int(x) for x in b.groups())
        jp = re.findall(r"(\d+)-\s*(\d+)", resto[:b.start()])
        j, pts = next(((int(x), int(y)) for x, y in reversed(jp) if int(x) == v + e + d), (v + e + d, 2 * v + e))
    return f"{int(pos):2d}.{nome}  {j} {v} {e} {d} {gp}-{gc} {pts}"


def matriz_numerada(pagina: str) -> list[rsssf_africa.Jogo]:
    """Jogos da matriz numerada (mandante na linha, visitante na coluna): cada placar vai para a coluna do cabeçalho mais
    próxima; a diagonal e o que passa da última coluna (a campanha) ficam de fora."""
    ls = [l.replace("\t", "    ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    h = next(i for i, l in enumerate(ls) if re.fullmatch(r"\s*1(\s+\d+){5,}\s*", l))
    cols = [(m.start() + m.end() - 1) / 2 for m in re.finditer(r"\d+", ls[h])]
    n = len(cols)
    linhas_m = [i for i in range(h + 1, h + 3 + n) if _RE_LINHA_MATRIZ.match(ls[i])][:n]
    nomes = [_RE_LINHA_MATRIZ.match(ls[i]).group(2).strip() for i in linhas_m]
    jogos = []
    for k, i in enumerate(linhas_m):
        for m in re.finditer(r"(?<![\d(-])(\d{1,2})-(\d{1,2})(?![\d)])", ls[i]):
            c = (m.start() + m.end() - 1) / 2
            col = min(range(n), key=lambda x: abs(cols[x] - c))
            if col == k or abs(cols[col] - c) > 2.5:
                continue
            jogos.append(rsssf_africa.Jogo(linha=i * 100 + col, mandante=nomes[k], visitante=nomes[col],
                                           gm=int(m.group(1)), gv=int(m.group(2)), texto=f"{pagina}:{i}:{col}"))
    return jogos


# matrizes por grupo (2000): título do grupo ("Eastern"), cabeçalho de siglas ("Ban Kaj Kar Rel Yan") e uma linha por
# clube com o nome escrito, "xxx" na diagonal e "awd" no jogo dado fora de campo (o placar dado vai no CORRIGE)
MATRIZ_GRUPOS: set[str] = set()


def matriz_grupos(pagina: str) -> list[rsssf_africa.Jogo]:
    """Jogos das matrizes por grupo (mandante na linha, visitante na coluna, na ordem do cabeçalho); o grupo é o título
    de cima. Célula em branco: jogo sem resultado na página (fica de fora)."""
    ls = [l.replace("\t", "    ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    ini, _ = secao(linhas(pagina))
    fim = fim_padrao(linhas(pagina), ini)   # só o trecho da liga do continente (a Union League vem depois)
    jogos = []
    for h, l in enumerate(ls[:fim]):
        t = l.split()
        if not (3 <= len(t) <= 10 and all(re.fullmatch(r"[A-Z][A-Za-z]{2}", x) for x in t)):
            continue
        cols = [(m.start() + m.end() - 1) / 2 for m in re.finditer(r"\S+", l)]
        n = len(cols)
        grupo = next((ls[k].strip() for k in range(h - 1, max(h - 4, -1), -1) if ls[k].strip()), "")
        linhas_m = [k for k in range(h + 1, h + 1 + n) if " xxx" in ls[k]]
        if len(linhas_m) != n:
            continue
        nomes = [re.split(r"\s{2,}", ls[k].strip())[0] for k in linhas_m]
        for r, k in enumerate(linhas_m):
            ini_cel = len(nomes[r]) + (len(ls[k]) - len(ls[k].lstrip()))
            for m in re.finditer(r"\d{1,2}-\d{1,2}|awd|xxx", ls[k][ini_cel:]):
                c = ini_cel + (m.start() + m.end() - 1) / 2
                col = min(range(n), key=lambda x: abs(cols[x] - c))
                if col == r or m.group() == "xxx":
                    continue
                gm = gv = None
                esp = ""
                if m.group() == "awd":
                    esp = "awd"
                else:
                    gm, gv = (int(x) for x in m.group().split("-"))
                jogos.append(rsssf_africa.Jogo(linha=k * 100 + col, mandante=nomes[r], visitante=nomes[col], gm=gm,
                                               gv=gv, grupo=grupo, especial=esp, texto=f"{pagina}:{k}:{col}"))
    return jogos


def matriz_nomes(pagina: str) -> list[rsssf_africa.Jogo]:
    """Tabela de confrontos sem cabeçalho (1987/88 a 1995/96): uma linha por clube, com o nome escrito ("CS Sfaxien      1-0
    4-1 ..."), e as colunas na mesma ordem das linhas (a diagonal em branco). As colunas saem das posições dos placares,
    agrupadas; o nome da linha é o do mandante."""
    ls = linhas(pagina)
    blocos, atual = [], []
    for i, l in enumerate(ls):
        if len(re.findall(r"\b\d{1,2}-\d{1,2}\b", l)) >= 5 and not rsssf_africa.linha_tabela(l):
            atual.append(i)
        elif atual:
            blocos.append(atual)
            atual = []
    if atual:
        blocos.append(atual)
    if not blocos:
        return []
    bloco = max(blocos, key=len)
    n = len(bloco)
    centros: list[float] = []
    for i in bloco:
        for m in re.finditer(r"\d{1,2}-\d{1,2}", ls[i]):
            centros.append((m.start() + m.end()) / 2)
    grupos: list[list[float]] = []
    for c in sorted(centros):
        if grupos and c - grupos[-1][-1] <= 2:
            grupos[-1].append(c)
        else:
            grupos.append([c])
    cols = [sum(g) / len(g) for g in grupos]
    if len(cols) != n:
        return []
    nomes = []
    for i in bloco:
        m = re.search(r"\d{1,2}-\d{1,2}", ls[i])
        nomes.append(re.sub(r"\s+xxx\s*$", "", ls[i][:m.start()].strip()))   # (a diagonal "xxx" antes do 1º placar)
    jogos = []
    for k, i in enumerate(bloco):
        for m in re.finditer(r"(\d{1,2})-(\d{1,2})", ls[i]):
            col = min(range(n), key=lambda x: abs(cols[x] - (m.start() + m.end()) / 2))
            if col != k:
                jogos.append(rsssf_africa.Jogo(linha=i * 100 + col, mandante=nomes[k], visitante=nomes[col], gm=int(m.group(1)),
                                               gv=int(m.group(2)), texto=f"{pagina}:{i}:{col}"))
    return jogos


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta ("Final Standings" só com posição, ou posição, jogos e pontos): [{pos, nome, j, v, e, d,
    gp, gc, pts, obs}], com None no que a página não traz."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    for l in linhas(pagina)[ini:fim]:
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        if not m and saida:   # "   USY      30     57": empatado com o de cima, sem o número da posição
            m = re.match(rf"^\s+()([A-Z]\S.*?)\s{{2,}}(\d.*)$", l)
        if not m:
            continue
        cheia = rsssf_africa.linha_tabela(l)
        if cheia:
            saida.append({**cheia, "obs": cheia.get("obs", "")})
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
        if len(nums) == 1:   # "1.Djoliba   54   Champions", "1.Stade Malien 10 pts": só os pontos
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
                      "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """gbischamp.html: temporada -> (campeão, ""), um por linha ("1975 - Clube de Futebol "Os Balantas" de Mansôa (9)": o
    ano do fim da temporada e o campeão), de "since independence" em diante (antes, a era colonial, fora do escopo) até a
    contagem ("Championships (45; since independence)"). A lista não tem vice. "not awarded" (1978 e 1995), "no
    competition" (1999, 2001 e 2012) e "abandoned" (2016 e 2020) ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("gbischamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "since independence")
    for l in ls[ini:]:
        if l.strip().startswith("Championships ("):
            break
        m = re.match(r"^(\d{4})\s+-\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not awarded|no competition|abandoned", m.group(2)):
            continue
        nome = re.sub(r"\s*(\(\d+\)|\[\*\])\s*$", "", m.group(2)).strip()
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
