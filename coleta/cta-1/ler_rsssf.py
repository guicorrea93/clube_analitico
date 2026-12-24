"""Lê os jogos de cada edição do campeonato da República Centro-Africana: trechos das páginas da RSSSF
(data/coleta/cta-1/rsssf/) com o leitor comum (rsssf_africa).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, "")} da lista da RSSSF.
Uso direto: python coleta/cta-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira é a fase de partida); na República Centro-Africana a liga é de turno e
# returno, com três exceções: 1999 (só o playoff de 4 clubes que decidiu o título), 2003 (dois grupos de 8 e a fase final
# de 4, "Final Stage") e 2020/21 (dois grupos de 10, "Group Stage", e o playoff do título entre os vencedores,
# "Championship Playoff": ida, volta e desempate)
FASES = [
    (r"^Qualified for playoffs\b", "Fase final"),
    (r"^Final Stage\b", "Fase final"),
    (r"^Group Stage\s*$", ""),
    (r"^Championship Playoff\s*$", "Final"),
]


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for l in ls:
        l = l.replace("\t", "    ")
        # "[tba]" (data a anunciar) na linha de baixo de um jogo era lido como o autor dos gols do jogo de cima ("tba");
        # vira "[date?]", que o leitor comum entende como cabeçalho sem data
        l = re.sub(r"^(\s*)\[tba\]\s*$", r"\1[date?]", l)
        # nome com apóstrofo ("M'poko Sport", "Ombella-M'poko"): o leitor comum recusa a linha em que ele é o mandante
        # (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # nota entre o nome e os números numa linha de tabela ("[-3]", "[*]"): a linha não era lida e a tabela se
        # partia; a nota sai (fica explicada no relatório)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # tabela sem os gols, com um traço no lugar ("1.AS Tempête Mocaf   21 14  2  5  -  44", 2013/14): o traço era
        # lido como "-44" pontos; sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+\s+\d+\s+\d+\s+\d+)\s+-\s+(\d+\b)", r"\1  \2", l)
        # "Poule A" (2020/21) e "Groupe A" (2003): o leitor comum só reconhece "Group A" como título de grupo
        l = re.sub(r"^(?:Poule|Pool|Groupe) ([A-Z])\b.*$", r"Group \1", l)
        if not rsssf_africa.linha_tabela(l):
            # "Anges de Fatima ann ECB   [annulled; originally 1-0]" (2021/22: os jogos anulados e jogados de novo): o
            # placar original volta para o lugar do "ann"; a nota "annulled" faz do jogo um anulado (o pacote guarda o
            # placar na observação)
            m = re.match(r"^(\S.*?)\s+ann\s+(\S.*?)\s+(\[annulled[;,] originally (\d{1,2})-(\d{1,2}).*)$", l)
            if m:
                l = f"{m.group(1)}  {m.group(4)}-{m.group(5)}  {m.group(2)}  {m.group(3)}"
            # "Sica Sport   awd Anges de Fatima [awarded 2-0; originally 1-7]" (2020/21, 2021/22): o placar de campo volta
            # para o lugar do "awd" (o leitor comum pega o placar dado da nota; o pacote guarda o de campo na observação)
            m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s+(\[awarded \d{1,2}-\d{1,2}; originally (\d{1,2})-(\d{1,2})\].*)$", l)
            if m:
                l = f"{m.group(1)}  {m.group(4)}-{m.group(5)}  {m.group(2)}  {m.group(3)}"
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "ASCOM   awd USCA   [awarded 0-0 win to USCA]" (1993): vitória dada sem gols (a tabela conta a vitória com
            # 0-0); o leitor lia empate. Vira "w-l" / "l-w" pelo nome do vencedor na nota
            m = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s+(\[awarded 0-0 win to ([^;,\]]+).*)$", l)
            if m:
                quem = rsssf_africa.chave(m.group(4))
                lado = "w-l" if quem == rsssf_africa.chave(m.group(1)) else "l-w"
                l = f"{m.group(1)}  {lado}  {m.group(2)}  {m.group(3)}"
            # "[3-0 awarded; Espoir dns]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


# temporadas com rótulo de duas metades em que as datas sem ano são todas de um ano só (2018/19: o começo foi adiado
# para fevereiro de 2019; os quatro jogos da página são de maio de 2019)
ANO_UNICO: dict[str, int] = {"2018/19": 2019}
# temporada de ano civil que começou no fim do ano anterior: (ano do começo, (mês, dia) do começo); 1993: a 1ª rodada é
# de 24/12/1992 a 03/01/1993
JANELA: dict[str, tuple[int, tuple[int, int]]] = {"1993": (1992, (12, 1))}

# (mês, dia) do começo da temporada, quando a janela calculada erra: 2015/16 começou em 14/04/2015 (a 1ª rodada) e
# acabou em 24/01/2016 ("[Jan 23 2016]"); sem isso, os jogos de abril a setembro iam para 2016
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {"2015/16": (4, 14)}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira. ANO_UNICO: as datas sem ano são todas de um ano só;
    JANELA: a temporada de ano civil que começou em dezembro do ano anterior; INICIO_TEMPORADA: (mês, dia) do começo,
    quando a 1ª rodada não diz."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    elif e.temporada in JANELA:
        a0, ini = JANELA[e.temporada]
        rsssf_africa.acerta_anos(jogos, a0, e.ano_fim, ini)
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram a liga mesmo antes de uma tabela ou jogo: as copas (Coupe Nationale, Coupe Barthélémy Boganda,
# Coupe de la Ligue, Coupe Touadéra), a 2ª divisão, os torneios e a navegação do fim da página ("2015/16", "1993")
FIM_SEMPRE = (r"^(Cup Tournaments|Cup Final|Central African Republic Cup|.*\bCoupe\b|Super Cup|Tournoi\b|"
              r"Deuxi[èe]me Division|Division 2\b|Second Level|"
              r"\d{4}(/\d{2,4})?\.?\s*$|list of (cup )?(champions|winners)|About this document)")
IGNORAR: list[str] = []


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois da primeira tabela ou jogo do trecho, que abre outra competição (a copa e a 2ª divisão, em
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
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta (o topo da tabela final, só com a posição, ou com os pontos, ou com os jogos e os pontos):
    [{pos, nome, j, v, e, d, gp, gc, pts, obs}], com None no que a página não traz."""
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
        # "Olympique Réal 22 42 champions": o nome acaba no 1º número solto (o "8ème" de "Diplomates Football Club du 8ème
        # arrondissement" e o "5ème" de "Espérance Club du 5ème" ficam no nome)
        if (mn := re.search(r"\s\d+(?=\s|$)", nome)):
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        nome = re.sub(r"\s+(champions|Champions)$", "", nome)
        # as notas entre colchetes e o "Relegated" do fim da linha (a situação sai dele)
        obs = " ".join(re.findall(r"\[[^\]]*\]", resto) + re.findall(r"(?i)\brelegated\b", resto))
        sem_nota = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto)
        gols = re.search(r"(\d+)-\s*(\d+)", sem_nota)   # "33 16 7 9 60-39 55": os gols saem antes dos números
        if gols:
            sem_nota = sem_nota[:gols.start()] + " " + sem_nota[gols.end():]
        nums = [int(x) for x in re.findall(r"(?<![\d+-])\d+", sem_nota)]
        # "22 18 3 1 57" (jogos, vitórias, empates, derrotas e pontos; "33 16 7 9 60-39 55", com os gols, a linha que
        # não fecha em 2015/16: como publicada), "22 42" (jogos e pontos), "41 pts" (só os pontos) ou nada (só a posição)
        j = nums[0] if len(nums) >= 2 else None
        pts = nums[-1] if nums else None
        ved = nums[1:4] if len(nums) == 5 else [None] * 3
        saida.append({"pos": int(m.group(1)), "nome": nome, "cidade": None, "j": j, "v": ved[0], "e": ved[1],
                      "d": ved[2], "gp": int(gols.group(1)) if gols else None, "gc": int(gols.group(2)) if gols else None,
                      "pts": pts, "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """cafrchamp.html: temporada -> (campeão, ""), um por linha ("1968    US Cattin", "2013/14 AS Tempête Mocaf"), de
    "since independence" em diante (o 1958, "before independence", fica de fora) até a nota de baixo ("[*] according to
    [Bak 01]"). A lista não tem vice. As linhas sem nome (1969, 1970, 1972), "not known" (1987, 2007), "discontinued"
    (1998), "annulled" (2002), "not held" (2014/15) e "abandoned" (2019/20) ficam de fora; o "1994" e o "2019" da lista
    são a 1993/94 e a 2018/19 (ROTULO_LISTA). A lista do Championnat National, mais abaixo, fica de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("cafrchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "since independence")
    for l in ls[ini + 1:]:
        if l.strip().startswith("[*]") or l.strip().startswith("Championships ("):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not known|discontinued|annulled|not held|abandoned", m.group(2)):
            continue
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (m.group(2).strip(), "")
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[(t.linha, len(t.linhas)) for t in ts][:8]}  "
              f"parcial {len(parcial(e))}  fases {fases}")
