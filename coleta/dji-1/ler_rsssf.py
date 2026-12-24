"""Lê os jogos de cada edição do campeonato do Djibuti: trechos das páginas da RSSSF (data/coleta/dji-1/rsssf/) com o
leitor comum (rsssf_africa), a tabela final da página e, nos anos antigos, a classificação incompleta (o campeão, o topo
da tabela, "Runners-up", "finished 2nd", os participantes sem posição).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; participantes(edicao)
-> nomes dos outros clubes; campeoes() -> {temporada: (campeão, "")} da lista da RSSSF.
Uso direto: python coleta/dji-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira é a fase de partida); no Djibuti a 1ª divisão é sempre uma liga só, de
# turno e returno (a Super Ligue de 2017 a 2019, depois da liga, fica de fora: FIM_SEMPRE)
FASES: list[tuple[str, str]] = [
    (r"^(First Stage|Regular (Season|Stage))\b", ""),
]


# nome com número -> marca só de letras, desfeita depois da leitura (desfaz)
_NUMERADOS = {"Q5": "Qqcinq", "PK 12": "PKdouze"}


def desfaz(s: str) -> str:
    """Volta as marcas de _NUMERADOS ao nome da página."""
    for nome, marca in _NUMERADOS.items():
        s = s.replace(marca, nome)
    return s


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # nome com apóstrofo ("ASS d'Ali-Sabieh", "Association Sportive d'Ali Sabieh"): o leitor comum recusa a linha em
        # que ele é o mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # nomes com número: "Q5" (uma letra só: o leitor comum recusa o nome e o jogo some) e "EAD/PK 12" (o "12" entra
        # nos números da linha da tabela e a tabela se parte): viram marcas que o ler() desfaz (_NUMERADOS)
        for nome, marca in _NUMERADOS.items():
            l = re.sub(rf"(?<!\w){re.escape(nome)}(?!\w)", marca, l)
        # nota entre o nome e os números numa linha de tabela (" 8.Arta/SIHD  18 5 4 9 30-37 19  [*]" já vem depois; "[-3]"
        # depois dos pontos o leitor já aceita)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo (com nota:
            # "Tadjourah  lt  Poste  [Tadjourah scored 1 goal]" -> "[lt; Tadjourah scored 1 goal]")
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[awarded 0-0 loss to both, originally 1-2]" (2024/25): derrota para os dois; o leitor comum só conhece
            # "against both"
            l = re.sub(r"\bloss(es)? to both\b", r"loss against both", l)
            # "[0-3 awarded; ...]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("Championnat National de 1ère Division", 2002/03 a
    2007/08; "Championship", 2008/09 a 2010/11; "Championnat national de la 1ère division", de 2011/12 em diante); as
    páginas de 2009/10 em diante repetem o título num índice no topo e o põem de novo antes da liga: vale o último dos
    primeiros 40. Sem título (2000/01, 2001/02): o começo da página. O fim é o FIM_PADRAO."""
    rx = r"^(Championnat (?:National|national) de (?:la )?1.re (?:Division|division)|Championship)\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# títulos que encerram o campeonato mesmo antes de uma tabela ou jogo: a copa (Coupe du 27 Juin, Coupe de Djibouti), a
# supercopa, a Super Ligue (2017 a 2019), as outras divisões, os torneios regionais e de jovens e a navegação do fim
FIM_SEMPRE = (r"^(Coupe\b|Super ?Coupe|Supercoupe|Super Ligue|Super Cup|Cup Final|Second Level|Third Level|"
              r"Second Division|Third Division|Division [23]\b|Championnat (?:National |national )?de (?:la )?"
              r"(?:2|3|Seconde|Troisi)|Tournoi|Regional Leagues|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição (a copa, a Super Ligue, a
    2ª divisão)."""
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
    """Junta autores que continuam na linha de baixo."""
    saida = list(ls)
    for k in range(1, len(saida)):
        s = saida[k].strip()
        if s and "[" not in s and s.endswith("]"):
            ant = next((i for i in range(k - 1, max(k - 4, -1), -1) if saida[i].strip()), None)
            if ant is not None and saida[ant].strip().startswith("[") and "]" not in saida[ant]:
                saida[ant] = saida[ant].rstrip() + " " + s
                saida[k] = ""
    return saida


def _trecho(pagina: str, ini: int, fim: int | None) -> tuple[list[str], int, int]:
    ls = linhas(pagina)
    if ini == 0:
        ini, _ = secao(ls)
    fim = fim if fim is not None else fim_padrao(ls, ini)
    return [""] * ini + _limpa(list(ls[ini:fim])), ini, fim   # mantém o número da linha da página


def _nota_longa(jogos: list[rsssf_africa.Jogo], pagina: str) -> None:
    """Nota de várias linhas embaixo do jogo ("  [this match was ruled to be arranged ("truqué"); on May 17, the
    Commission de" ... "deducted Garde Côtes 3 points, which handed the league title to Ali Sabieh]", 2024/25): o leitor
    comum lia a primeira linha como os autores dos gols; ela vai inteira para a nota."""
    ls = linhas(pagina)
    for x in jogos:
        if not x.gols_texto or not re.search(r"\b(ruled|Commission|suspended|relegated|deducted)\b", x.gols_texto):
            continue
        k = x.linha + 1
        partes = []
        while k < len(ls) and ls[k].strip():
            partes.append(ls[k].strip())
            if ls[k].rstrip().endswith("]"):
                break
            k += 1
        x.nota = "; ".join(p for p in (x.nota, " ".join(partes).strip("[] ")) if p)
        x.gols_texto = ""


def _rodada_desconhecida(jogos: list[rsssf_africa.Jogo], pagina: str) -> None:
    """Jogos debaixo de "Round ?" ("Round ? [Mar 18]", 2001/02 a 2006/07) ou de "other infos." (2002/03): o leitor comum
    não conhece o título e deixava a rodada de cima; ficam sem rodada."""
    ls = linhas(pagina)
    for x in jogos:
        cab = next((ls[k].strip() for k in range(x.linha - 1, -1, -1)
                    if re.match(r"^(Round\b|other infos)", ls[k].strip(), re.I)), "")
        if cab and not re.match(r"^Round\s+\d", cab):
            x.rodada = None


# (mês, dia) do começo da temporada, quando a 1ª rodada não diz (2003/04: o primeiro jogo, "[Dec 5]", antes da rodada 4
# de 29/12, ia para 2004)
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {"2003/04": (11, 1)}


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
        _rodada_desconhecida(j, pagina)
        _nota_longa(j, pagina)
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    for x in jogos:
        x.mandante, x.visitante = desfaz(x.mandante), desfaz(x.visitante)
    for t in tabelas:
        for r in t.linhas:
            r["nome"] = desfaz(r["nome"])
    # ano das datas pela janela da temporada, com a edição inteira
    rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def _numeros(resto: str) -> dict:
    """Números de uma linha de classificação incompleta ("18  11   3   4   -   36 pts  Champions", "18        43",
    "37 pts [Champions]", "17  10  2  5    32", "(goal record: 55-21 after 18 rounds)"): {j, v, e, d, gp, gc, pts, obs}."""
    x = {"j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None, "obs": ""}
    if (gr := re.search(r"\(goal record:\s*(\d+)-\s*(\d+) after (\d+) rounds\)", resto)):
        x["gp"], x["gc"], x["j"] = int(gr.group(1)), int(gr.group(2)), int(gr.group(3))
        resto = resto[:gr.start()] + resto[gr.end():]
    if (gl := re.search(r"(?<![\d(+-])(\d+)-\s*(\d+)(?![\d)])", resto)):   # "4- 0", "54-14": os gols
        x["gp"], x["gc"] = int(gl.group(1)), int(gl.group(2))
        resto = resto[:gl.start()] + " " + resto[gl.end():]
    obs = re.findall(r"\[[^\]]*\]|\b(?:Champions|Relegated|relegated)\b", resto)
    x["obs"] = " ".join(o.strip("[]") for o in obs)
    resto = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", resto)
    nums = [int(n) for n in re.findall(r"(?<![\d+-])\d+(?![\d-])", resto)]
    if len(nums) == 1:
        x["pts"] = nums[0]
    elif len(nums) == 2:
        x["j"], x["pts"] = nums
    elif len(nums) == 5 and nums[1] + nums[2] + nums[3] == nums[0]:
        x["j"], x["v"], x["e"], x["d"], x["pts"] = nums
    elif len(nums) == 6 and nums[1] + nums[2] + nums[3] == nums[0]:   # (com os gols já fora: J V E D ? P)
        x["j"], x["v"], x["e"], x["d"], x["pts"] = nums[0], nums[1], nums[2], nums[3], nums[-1]
    elif len(nums) >= 2:
        x["j"], x["pts"] = nums[0], nums[-1]
    return x


def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta da página: [{pos, nome, j, v, e, d, gp, gc, pts, obs, participante}], com None no que a
    página não traz. Formatos: " 1. Gendarmerie Nationale  18 11 3 4 - 36 pts  Champions" (o topo com números, o resto
    só a posição), " 1.Force Nationale de Police  18  43", "Champions: AS Merill  19 points", "Champions: CDE/Colas",
    "Runners-up: Société immobilière de Djibouti (SID)", "Kartileh FC (aka Sheraton Hôtel (?)) finished 2nd;" e as linhas
    depois de "Participants:" / "Other participants" (participante sem posição: pos None)."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    participantes = False
    for l in linhas(pagina)[ini:fim]:
        s = l.strip()
        if not s or re.fullmatch(r"[-.\s]+", s) or re.match(r"^(Top )?Final (\(\?\) )?Table", s, re.I):
            continue
        if re.match(r"^(Other )?Participants\b", s, re.I):
            participantes = True
            continue
        if re.match(r"^(NB|Topscorer|Top scorer)\b", s):
            break
        pos, nome, resto, extra = None, "", "", ""
        # "2.Guelleh Batal de la Garde Républicaine (goal record: 55-21 after 18 rounds)": a nota dos gols vai para os
        # números
        if (gr := re.search(r"\s*\(goal record:[^)]*\)", s)):
            s, extra = s.replace(gr.group(), ""), gr.group()
        if (m := re.match(r"^Champions:\s*(.+?)(?:\s{2,}(\d+)\s+points?)?\s*;?\s*$", s)):
            pos, nome, resto = 1, m.group(1), (m.group(2) or "")
        elif (m := re.match(r"^Runners-up:\s*(.+?)\s*;?\s*$", s)):
            pos, nome = 2, m.group(1)
        elif (m := re.match(r"^(.+?)\s+finished\s+(\d+)(?:st|nd|rd|th)\b", s)):
            pos, nome = int(m.group(2)), m.group(1)
        elif (m := re.match(r"^(\d{1,2})\.\s*(\S.*?)(?:\s{2,}(.*))?$", s)):
            pos, nome, resto = int(m.group(1)), m.group(2), (m.group(3) or "")
            if (mn := re.search(r"\s\d", nome)):   # "AS Boreh 37 pts": o nome acaba no primeiro número
                nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        elif participantes:
            nome = s
        else:
            continue
        # "Fratacci (Balbala) (new name for promoted club FC Barwaqo) [sponsored by BB Modis]", "Ali Sabieh (promoted in
        # 2000)": as notas saem do nome
        nome = re.sub(r"\s*\[[^\]]*\]", "", nome)
        nome = desfaz(re.sub(r"\s*\((?:new name|promoted|sponsored)[^)]*\)", "", nome).strip(" ;."))
        x = _numeros(f"{resto} {extra}")
        saida.append({"pos": pos, "nome": nome, "cidade": None, **x, "participante": pos is None})
    return saida


def participantes(e: Edicao) -> list[str]:
    """Nomes dos clubes das linhas de Edicao.participantes: linhas de tabela parcial (" 7. Poste de Djibouti  16"), de
    jogos sem resultado ("Kartileh  -  Police", "Kartileh  ---  CDE") e de jogos ("Poste  6-0  Al Gamil (?)")."""
    nomes: list[str] = []
    for pagina, ini, fim in e.participantes:
        for l in linhas(pagina)[ini:fim]:
            s = l.strip()
            if (m := re.match(r"^(?:\d{1,2}|\?)\.\s*(\S.*?)(?:\s{2,}.*)?$", s)):
                cands = [re.sub(r"\s+\d.*$", "", m.group(1))]
            elif (m := re.match(r"^(\S.*?)\s+(?:-|---|ppd|\d{1,2}-\d{1,2}|w-l|l-w|drw)\s+(\S.*?)(?:\s{2,}.*|\s*\[.*)?$", s)):
                cands = [m.group(1), m.group(2)]
            else:
                continue
            nomes += [desfaz(c.strip()) for c in cands if c.strip()]
    return nomes


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """djichamp.html: temporada -> (campeão, ""), um por linha ("1987       AS Etablissements Merill (Djibouti)", "1988
    AS Compagnie Djibouti-Ethiopie (Djibouti)  [aka CDE]"), do título até a contagem ("Number of Known Titles"). A lista
    não tem vice. "not played" (1989, 1990, 1992, 1993) fica de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for l in linhas("djichamp"):
        if l.strip().startswith("Number of Known Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not played", m.group(2)):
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:5]}  parcial "
              f"{len(parcial(e))}  participantes {len(participantes(e))}")
