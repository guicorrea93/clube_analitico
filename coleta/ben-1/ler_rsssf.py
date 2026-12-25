"""Lê os jogos de cada edição do campeonato do Benin: trechos das páginas da RSSSF (data/coleta/ben-1/rsssf/) com o
leitor comum (rsssf_africa), as tabelas e, nos anos sem jogos, a classificação incompleta da página.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/ben-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (no Benin: 1ª fase em grupos ("Poule A", "Zone A") e a fase final ("Super-Ligue", "Super-Division", "Championship
# Playoff", "Playoff Stage", "Super Ligue Pro"); o "mini tournoi" de 1999 com semifinais e final)
FASES = [
    (r"^(First Stage|Group Stage|Regular Season)\b", ""),
    (r"^(Final Stage|Super[- ]?(League|Ligue|Division)|Championship Playoff|Playoff Stage|Play-?offs?\s*$|"
     r"Championship (Group|Round|Stage|Pool)|Final (Group|Round(?!s)|Tournament)|Poule finale|Carr[ée] d.As)", "Fase final"),
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Place 5|\w+ Place (Match|Play-?offs?))", "Jogos de classificação"),
    # ("Barrage", 2005/06: os 5º a 8º dos dois grupos, sem o Vautours, que desistiu; "Bottom Playoff (Super Ligue Suite)",
    # 2021; "Relegation Playoff", de 2021/22 a 2023/24)
    (r"^(Relegation (Group|Round|Stage|Pool|Poule|Play-?off)|Poule de relégation|Play-?out|Barrage|Bottom Playoff)\b",
     "Grupo do rebaixamento"),
    (r"^(Championship Final|Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)", "Final"),
    (r"^(Title Play-?off|Play-?off for (the )?(title|championship))", "Desempate do título"),
]


def _formas(nome: str) -> set[str]:
    """Formas curtas de um nome, para achar o clube citado numa nota: o nome todo, as 4 primeiras letras, as iniciais
    ("Jeunesse Sportive de Pobè" -> "jsp") e a 1ª palavra com as iniciais das outras ("JS Pobè" -> "jsp")."""
    ps = [p for p in rsssf_africa.chave(nome).split() if p not in ("de", "du", "d", "l", "la", "fc", "as")]
    if not ps:
        return set()
    return {"".join(ps), "".join(ps)[:4], "".join(p[0] for p in ps), ps[0] + "".join(p[0] for p in ps[1:])}


def _eh_o_mesmo(quem: str, a: str, b: str) -> bool:
    """O clube citado na nota ("awarded 0-0 to JSP") é o da esquerda (a) e não o da direita (b)?"""
    q = "".join(p for p in rsssf_africa.chave(quem).split() if p not in ("de", "du", "d", "l", "la", "fc", "as"))
    na = sum(1 for f in _formas(a) if f and (q.startswith(f) or f.startswith(q)))
    nb = sum(1 for f in _formas(b) if f and (q.startswith(f) or f.startswith(q)))
    return na > nb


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
        # jogos anulados ("[annulled]" num cabeçalho, até a linha em branco): saem da leitura; a linha fica vazia para
        # não mudar a numeração
        if re.match(r"^\s*\[[^\]]*\bannulled\]\s*$", l):
            anulado = True
        elif anulado and (not l.strip() or re.match(r"^\s*(Round|\[)", l)):
            anulado = False
        if anulado:
            saida.append("")
            continue
        # nome com apóstrofo ("Dragons de l'Ouémé", "Requins de l'Atlantique", "Ayéma d'Adjarra"): o leitor comum recusa a
        # linha em que ele é o mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube()
        # aceita os dois)
        l = re.sub(r"(?<=[A-Za-zÀ-ÿ])['’](?=[A-Za-zÀ-ÿ])", " ", l)
        # "Poule A", "Pool B", "Zone A (Zone Nord)", "Zône B": o leitor comum só reconhece "Group A" como título de grupo
        # (com a data: "Poule A [Aug 16,17]")
        l = re.sub(r"^(?:Poule|Pool|Z[ôo]ne) ([A-Z])\b(?:\s*\([^)]*\))?(\s*\[[^\]]*\])?\s*$", r"Group \1\2", l)
        # grupos dentro da fase final ("Championship Playoff" com "Poule A" e "Poule B", 2017): o leitor comum volta à 1ª
        # fase num "Group A" depois da fase final; com o parêntese o título fica na fase em vigor
        if re.match(r"^\s*(Final Stage|Super[- ]?(League|Ligue|Division)|Championship Playoff|Playoff Stage|Barrage|"
                    r"Bottom Playoff)\b", l):
            fase2 = True
        elif re.match(r"^\s*(First Stage|Group Stage|Regular Stage|Regular Season)\s*$", l):
            fase2 = False
        if fase2 and (mg := re.match(r"^Group ([A-Z])(\s*\[[^\]]*\])?\s*$", l)):
            l = f"Group {mg.group(1)} (Final Stage){mg.group(2) or ''}"
        # "Mogas 90" numa linha de tabela (" 3.Mogas 90   16  8  5  3  17- 7  29", 2003): o 90 era lido como o 1º número
        # da tabela, a linha não fechava e a tabela se partia; com o "FC" ("Mogas 90 FC", como nas outras páginas) ela é lida
        l = re.sub(r"^(\s*\d{1,2}\.\s*Mogas 90)(?=\s+\d)", r"\1 FC", l)
        # "Groupe A" (francês)
        l = re.sub(r"^(\s*)Groupe\b", r"\1Group", l)
        # campanha do clube excluído, na linha de baixo do nome ("   record at disqualification: ..."): sai
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 6.ASPAC  [-3] 19  5  9 ..."): sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "Postel   awd Cavaliers   [awarded 3-0 to Postel, Cavaliers dns]", "[awarded 3-0 win to Vautour, originally
            # 1-0]", "[3-0 awarded; Lions forfait]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
            # "JSP   w/o Tonnerre   [awarded 0-0 win to JSP, forfait Tonnerre]", "Espoir  n/p JA Missérété  [awarded 0-0
            # win to Espoir, ...]" (2005/06), "Tatapouranou  awd Lions  [awarded 0-0 to Lions, ...]" (2001/02): vitória
            # dada sem gols (a tabela conta a vitória com 0-0); o leitor lia empate ou jogo não jogado. Vira "w-l" / "l-w"
            # pelo nome do vencedor na nota
            # (com o placar de campo: "JA Missérété  1-1 Mambas Noirs  [0-0 awarded to JA Missérété]", 2007: o placar de
            # campo vai para o começo da nota, e o "0-0" sai dela, senão o leitor comum lia um empate dado)
            # (a nota fica "win without goals given to X": com "awarded", o "originally 2-2" da continuação, na linha de
            # baixo, virava o placar dado; "[replay; awarded 0-0 win to Buffles; ...]", 2013/14, também vale)
            m = re.match(r"^(\S.*?)\s+(awd|w/o|n/p|\d{1,2}-\d{1,2})\s+(\S.*?)\s+\[([^\[\]]*?)awarded 0-0 (?:win )?to "
                         r"([^;,\]]+)(.*)$", l)
            if m:
                lado = "w-l" if _eh_o_mesmo(m.group(5), m.group(1), m.group(3)) else "l-w"
                campo = f"placar em campo {m.group(2)}; " if m.group(2)[0].isdigit() else ""
                l = f"{m.group(1)}  {lado}  {m.group(3)}  [{m.group(4)}{campo}win without goals given to {m.group(5)}{m.group(6)}"
            # "[awarded 0-0 loss to both]": derrota para os dois; o leitor comum só conhece "against both"
            l = re.sub(r"\bloss(es)? to both\b", r"loss against both", l)
            # "Lions   drw Tatapouranou [awarded 3-0 win to Lions, originally draw]" (2001/02): o empate de campo virou
            # vitória dada; o leitor lia empate sem placar. Vira "awd" (o placar dado sai da nota)
            l = re.sub(r"^(\S.*?\s)drw(\s+\S.*?\[awarded \d{1,2}-\d{1,2}\b.*)$", r"\1awd\2", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("Championnat National du Bénin", 2001/02 a 2008/09;
    "Première Division", 2009/10 a 2011/12; "Ligue 1 du Bénin", 2012/13 a 2014/15; "Championnat de transition de première
    division", 2016; "Championnat National de la Ligue 1", 2017; "Vitalor Ligue 1", 2018/19; "Ligue 1", 2019/20; "Ligue
    de Football Pro du Bénin", de 2021 em diante; "Mini Tournoi de Football", 1999); de 2009/10 em diante o topo repete o
    título num índice e o põe de novo antes da liga: vale o último dos primeiros 40. O fim é o FIM_PADRAO (a copa ou outra
    competição depois da primeira tabela ou jogo)."""
    rx = (r"^(Championnat National du B[ée]nin|Premi[èe]re Division|Championnat de [Tt]ransition (de premi[èe]re division|"
          r"- Premi[èe]re Division)|Ligue 1 du B[ée]nin|Championnat National de la Ligue 1|Vitalor Ligue 1|Ligue 1|"
          r"Ligue de Football Pro du B[ée]nin|Mini Tournoi de Football)\s*$")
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


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo (as copas, as divisões de baixo e os
# torneios regionais; a navegação do fim da página, "2000", "2003")
FIM_SEMPRE = (r"^(Cup Tournaments|Cups \d{4}|Cup \d{4}|Other Cups|Regional Cups|Coupe\b|Super ?Coupe|Supercoupe|"
              r"Second Level|Third Level|Second level|Ligue 2|Ligue 3|Ligue 4|Ligue Amateur|Vitalor Ligue [23]|"
              r"Championnat (National )?(de )?(la )?(Ligue [234]|2[èe]me|Deuxi[èe]me|Troisi[èe]me)|"
              r"Championnat de transition de (deuxi[èe]me|troisi[èe]me)|Championnat Amateur|Championnat R[ée]gional|"
              r"Regional Leagues|Tournoi\b|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|older data)")
IGNORAR: list[str] = []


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
    """Tira as linhas das tabelas de confrontos ("Cross-Tables", 2017: "Buffles du Borgou   1-1  0-0  0-1 ...", lidas
    como jogo) e as notas de outra fonte que repetem números, e junta autores que continuam na linha de baixo."""
    saida = ["" if _linha_matriz(l) or re.search(r"\binstead of\b|\bxxx\b", l, re.I) else l for l in ls]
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
    # ano das datas pela janela da temporada, com a edição inteira (a fase final não define o começo)
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (a ordem dos primeiros, sem números): [{pos, nome, j, v, e, d, gp, gc, pts, obs}], com
    None no que a página não traz. Linha sem posição ("   Energie Sport", 1996) fica com a posição do de cima mais um."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    for l in linhas(pagina)[ini:fim]:
        m = re.match(r"^\s*(\d{1,2}|-)\.\s*(\S.*?)(?:\s{2,}(.*))?$", l) or \
            (re.match(r"^\s{3}()([A-Z]\S.*?)(?:\s{2,}(.*))?$", l) if saida else None)
        if not m:
            continue
        nome, resto = m.group(2).strip(), (m.group(3) or "").strip()
        if (mn := re.search(r"\s(?=\d+\s+\d+\s+\d+\s+\d+)", nome)):   # "Avrankou Omnisport 34  8  9 17 (-46) 33": o nome acaba no 1º número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():].strip() + "  " + resto
        elif (mn := re.match(r"^(.*\S)\s+(\d+)$", nome)) and re.match(r"^\d+\s+\d+\s+\d+\s", resto):   # (com só um espaço
            nome, resto = mn.group(1), f"{mn.group(2)}  {resto}"   # antes dos jogos: o número fica no fim do nome)
        pos = int(m.group(1)) if m.group(1) and m.group(1).isdigit() else (saida[-1]["pos"] + 1 if saida else 1)
        r = {"pos": pos, "nome": nome, "cidade": None, "j": None, "v": None, "e": None, "d": None, "gp": None,
             "gc": None, "pts": None, "obs": resto}
        # tabela oficial sem os gols, só com o saldo ("34 21  8  5 (+29) 71  Champions", 2007): jogos, vitórias,
        # empates, derrotas e pontos (o saldo vai para a observação)
        if (mt := re.match(r"^(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+\(([+-])\s*(\d+)\)\s+(\d+)\s*(.*)$", resto)):
            j, v, e_, d = (int(x) for x in mt.group(1, 2, 3, 4))
            if v + e_ + d == j:
                r.update({"j": j, "v": v, "e": e_, "d": d, "pts": int(mt.group(7)),
                          "obs": f"saldo {mt.group(5)}{mt.group(6)}" + (f"; {mt.group(8)}" if mt.group(8) else "")})
        saida.append(r)
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """beninchamp.html: temporada -> (campeão, ""), um por linha ("1969    Forces Armées du Dahomey (Cotonou)"), do
    começo da lista até a contagem ("Number of Championships (43)"). A lista não tem vice. "no competition" (1975 a 1977,
    1988), "no official championship" (2000, 2001), "abandoned" (2004, 2010/11, 2014/15, 2016, 2019/20) e
    "transitional championship, declared invalid" (2008/09) ficam de fora, e a 2026/27, em branco."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for l in linhas("beninchamp"):
        if l.strip().startswith("Number of Championships"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"no competition|no official|abandoned|declared invalid", m.group(2)):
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:8]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
