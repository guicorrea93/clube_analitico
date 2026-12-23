"""Lê os jogos de cada edição do campeonato do Burundi: trechos das páginas da RSSSF (data/coleta/bdi-1/rsssf/) com o
leitor comum (rsssf_africa).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/bdi-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (no Burundi: liga de turno e returno; a fase final de 1999 e a fase nacional de 2005 a 2007, com grupos, semifinais e
# final)
FASES = [
    (r"^(Quarterfinal Groups|Quarter-?final Groups)\b", "Fase final"),   # 2007: "Quarterfinal Groups" (Poule A e B)
    (r"^(Third Place Match|3rd Place)\b", "Jogos de classificação"),     # 1999
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Championship Final|Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)",
     "Final"),
]

# nomes de clube no Burundi com o ano no nome não há; as cidades que aparecem entre colchetes ou parênteses nas tabelas
_CIDADES = (r"Bujumbura|Gitega|Ngozi|Muyinga|Makamba|Ruyigi|Rumonge|Cibitoke|Kayanza|Muramvya|Bubanza|Mutimbuzi|"
            r"Kanyosha|Nyanza|Rutana|Karuzi|Kirundo|Cankuzo|Mwaro|Bururi|Buganda|Gatumba|Muramvya")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # "Royal Vision 2026" (2024/25 e 2025/26): o ano no fim do nome confunde o leitor (lido como número da tabela, e a
        # tabela se partia); o clube() reconhece "Royal Vision"
        l = re.sub(r"\bRoyal Vision 2026\b", "Royal Vision", l)
        # nome com apóstrofo ("Vital'ô", "Vital'O", "Brother's Men", "Flambeau de l'Est"): o leitor comum recusa a linha em
        # que ele é o mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita
        # os dois)
        l = re.sub(r"(?<=[A-Za-zÀ-ÿ])['’](?=[A-Za-zÀ-ÿ])", " ", l)
        # nota entre o nome e os números numa linha de tabela ("[*]", "[-3]", "[*2]"): a linha não era lida e a tabela
        # se partia; a nota sai (fica explicada no relatório)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # tabela sem os gols, com um traço no lugar ("1.Inter Star (Bujumbura)  28  22  4  2    -    70", 2008): o traço
        # era lido como "-70" pontos; sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+\s+\d+\s+\d+\s+\d+)\s+-\s+(\d+\b)", r"\1  \2", l)
        # posição sem o ponto ("15 Wazee FC (Rumonge)  15  3  2 10 ...", 2008): o leitor lia o número como parte do nome
        l = re.sub(r"^(\s?\d{1,2}) (?=[A-Z][a-z])", r"\1.", l)
        # cidade entre colchetes numa linha de tabela: vira parênteses, que o clube() ignora
        l = re.sub(r"^(\s*\d{1,2}\.\s*[^\[\d]+?)\s*\[([A-Za-zÀ-ÿ' .]+)\](?=\s+\d)", r"\1 (\2)", l)
        # "Poule A" (2007, os grupos da fase nacional): o leitor comum só reconhece "Group A" como título de grupo
        l = re.sub(r"^(?:Poule|Pool) ([A-Z])\s*$", r"Group \1", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[3-0 awarded; ...]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão nas páginas de 2010 em diante: começa logo depois do título "Ligue A"; as páginas
    repetem o título no índice do topo e o põem de novo antes da liga: vale o último dos primeiros 40. O fim é o
    FIM_SEMPRE (a Ligue B, a copa ou outra competição)."""
    cab = [i for i, l in enumerate(ls[:40]) if l.strip() == "Ligue A"]
    return (cab[-1] + 1 if cab else 0), None


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. O 2010 começou em 24/12/2009: INICIO_TEMPORADA."""
    if e.temporada in INICIO_TEMPORADA:
        a0, md = INICIO_TEMPORADA[e.temporada]
        rsssf_africa.acerta_anos(jogos, a0, e.ano_fim, md)
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim)


# temporada -> (ano, (mês, dia)) do começo, quando ele cai no ano anterior ao do rótulo
INICIO_TEMPORADA: dict[str, tuple[int, tuple[int, int]]] = {"2010": (2009, (12, 24))}

# títulos que encerram o campeonato mesmo antes de uma tabela ou jogo: a Ligue B, as copas, as divisões de baixo, os
# torneios de acesso e a navegação do fim da página ("2009.", "2010/11.")
FIM_SEMPRE = (r"^(Ligue B\b|Coupe\b|Super Coupe|Supercoupe|Cup\b|Coupe du Pr[ée]sident|3e Division|4e Division|"
              r"Division \d|Lower Levels|Tournoi\b|Second Level|Third Division|Bujumbura Second Level|"
              r"Interieur Second Level|\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição."""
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


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            # o mata-mata não tem rodada: o leitor comum levava a rodada dos grupos ("Round 3", 2007) para as semifinais
            # e a final
            if x.fase in ("Quartas de final", "Semifinal", "Final", "Jogos de classificação"):
                x.rodada = None
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        tabelas += rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)[1]
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta ("Top of Final Table" só com a posição, ou a posição e os pontos): [{pos, nome, j, v, e,
    d, gp, gc, pts, obs}], com None no que a página não traz."""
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
        if (mn := re.search(r"\s\d", nome)):   # o nome acaba no primeiro número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        obs = " ".join(re.findall(r"\[[^\]]*\]|[A-Z][a-z]+(?:,? [A-Za-z' ]+)?$", resto))
        gols = re.search(r"(\d+)-\s*(\d+)", resto)
        if gols:
            resto = resto[:gols.start()] + " " + resto[gols.end():]
        nums = re.findall(r"(?<![\d+-])[+-]?\s?\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))
        nums = [int(x.replace(" ", "")) for x in nums]
        if len(nums) == 1:   # "38 pts  [Champions]": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums and nums[0] is not None and nums[0] >= 0 else None
        pts = nums[-1] if len(nums) >= 2 else None
        ved = nums[1:4] if len(nums) == 5 and nums[1] + nums[2] + nums[3] == j else [None] * 3   # "30 24 4 2 76"
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j,
                      "v": ved[0], "e": ved[1], "d": ved[2],
                      "gp": int(gols.group(1)) if gols else None, "gc": int(gols.group(2)) if gols else None, "pts": pts,
                      "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """buruchamp.html: temporada -> (campeão, vice), um por linha ("1963    Stella Matutina (Bujumbura)"), até a contagem
    ("Number of Titles (61)"). A lista não tem vice, só a nota [*2] ("Vital'ô finished second"), que vale como vice.
    "no championship" (1973, 1993), "abandoned" (2003) e o 2027 (em andamento, sem campeão) ficam de fora. Os anos de
    2011 em diante são o ano do fim da temporada (2011 = 2010/11: edicoes.ROTULO_LISTA)."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for l in linhas("buruchamp"):
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4})\s+(\S.*?)\s*$", l)
        if not m or re.search(r"no championship|abandoned", m.group(2)):
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        vice = "Vital ô" if "[*2]" in m.group(2) else ""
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:5]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
