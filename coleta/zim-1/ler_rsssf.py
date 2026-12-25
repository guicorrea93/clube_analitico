"""Lê os jogos de cada edição do campeonato do Zimbábue (e da Rodésia): trechos das páginas da RSSSF
(data/coleta/zim-1/rsssf/) com o leitor comum (rsssf_africa); o ogol é só a 2ª fonte (outras_fontes).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/zim-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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

# fases reconhecidas pelo título (a primeira que casa vale); vale para todas as edições
# (no Zimbábue, a liga é de turno e returno; na era da Rodésia, a final entre os campeões das zonas ou das ligas:
# "Championship Final" em 1962 e 1979, "Championship Playoff:" em 1966, "Champion of Champions Final" em 1973)
FASES = [
    (r"^(Championship Final|Championship Playoff|Champion of Champions Final)\b", "Final"),
    (r"^(Promotion/Relegation|Relegation (Group|Round|Stage|Pool|Play-?off))\b", "Grupo do rebaixamento"),
    (r"^(Championship (Group|Round|Stage|Pool)|Final (Group|Stage|Tournament))\b", "Fase final"),
    (r"^(Title Play-?off|Play-?off for (the )?(title|championship))", "Desempate do título"),
]

# cidades que a página põe entre colchetes depois dos números da tabela (" 1.Highlanders  30 ... 72  [Bulawayo]"): vão
# para junto do nome
_CIDADES = (r"Harare|Bulawayo|Gweru|Kwekwe|Mutare|Kadoma|Masvingo|Hwange|Zvishavane|Shabanie|Chitungwiza|Marondera|"
            r"Bindura|Kariba|Chiredzi|Triangle|Ngezi|Norton|Shamva|Gwanda|Beitbridge|Redcliffe|Chegutu|Chinhoyi|Mhangura|"
            r"Rusape|Gokwe|Plumtree|Bulawayo/Gwanda|Mabvuko|Shurugwi|Chisumbanje|Victoria Falls|Banket|Mashava|"
            r"Kwekwe/Harare|Zvishavane/Harare")


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo) e
    os formatos da página levados ao do leitor comum."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-").replace("´", " ") for l in rsssf_africa.texto(PASTA / f"{pagina}.html")]
    saida = []
    for n, l in enumerate(ls):
        l = l.replace("\t", "    ")
        for (pg, k), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
            if pg == pagina and k == n:
                assert antes in l, f"{pagina}:{n} mudou: {l!r}"
                l = l.replace(antes, depois)
        # nome com apóstrofo ("St Paul's", "E'Lands", "G'ma"): o leitor comum recusa a linha em que ele é o mandante
        # (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", l)
        # nota entre o nome e os números numa linha de tabela ("10.Tanganda  30 ... 40  [*2]" vem no fim; " 6.Clube
        # [-16] 19 ..." no meio): a nota do meio sai, senão a tabela se partia
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # campanha do clube excluído, na linha de baixo ("   record at disqualification: ..."): sai
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # tabela sem os gols, com um traço no lugar ("14  8  5  1 - 21"): o traço era lido como "-21" pontos; sai
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\s\d+\s+\d+\s+\d+\s+\d+)\s+-\s+(\d+\b)", r"\1  \2", l)
        # cidade entre colchetes numa linha de tabela antes dos números (" 2.Clube [Harare]  34  20 ..."): vira parênteses
        l = re.sub(r"^(\s*\d{1,2}\.\s*[^\[\d]+?)\s*\[([A-Za-zÀ-ÿ' .]+)\](?=\s+\d)", r"\1 (\2)", l)
        # cidade entre colchetes depois dos números (" 1.Highlanders  30 22 6 2 69-28 72  Champions  [Bulawayo]"): vai
        # para junto do nome, que o clube() usa ("Dynamos (Harare)")
        if (t := rsssf_africa.linha_tabela(l)) and "(" not in t["nome"] and \
                (mc := re.search(rf"\[({_CIDADES})\??\]", l)) and l.find(t["nome"]) >= 0:
            k = l.find(t["nome"]) + len(t["nome"])
            l = l[:k] + f" ({mc.group(1)})" + l[k:mc.start()] + l[mc.end():]
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[0-3 awarded; abd at 1-2]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
            l = re.sub(r"\bloss(es)? to both\b", r"loss against both", l)
        saida.append(l)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("National Premier Soccer League 2002", 2000 a 2009;
    "Premier Soccer League", "Premier Soccer League 2021/22", de 2010 em diante); as páginas de 2010 em diante repetem o
    título no índice do topo e o põem de novo antes da liga: vale o último dos primeiros 40. O fim é o FIM_PADRAO (a copa
    ou outra competição depois da primeira tabela ou jogo)."""
    rx = r"^(?:National )?Premier Soccer League(?: \d{4}(?:/\d{2})?)?\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    return (cab[-1] + 1 if cab else 0), None


# temporadas com rótulo de duas metades jogadas inteiras num ano só
ANO_UNICO: dict[str, int] = {}
# (mês, dia) do começo da temporada, quando a 1ª rodada não diz
INICIO_TEMPORADA: dict[str, tuple[int, int]] = {}


def _acerta_anos(jogos: list, e: Edicao) -> None:
    """Ano de cada data pela janela da temporada (rsssf_africa.acerta_anos: do começo da temporada até dezembro, o ano
    de início; antes, o de fim), com os jogos da edição inteira."""
    if e.temporada in ANO_UNICO:
        rsssf_africa.acerta_anos(jogos, ANO_UNICO[e.temporada], ANO_UNICO[e.temporada])
    else:
        rsssf_africa.acerta_anos(jogos, e.ano_inicio, e.ano_fim, INICIO_TEMPORADA.get(e.temporada))


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo (as copas, os torneios, a repescagem e
# as divisões de baixo; a navegação do fim da página, "1999", "2001")
FIM_SEMPRE = (r"^(Cup Tournaments|Cups \d{4}|Cup \d{4}|Other Cups|Madison Trophy|Castle Cup|Chibuku (?:Cup|Super Cup|Trophy)|BP League Cup|"
              r"Charity Shield|Independence (Trophy|Cup)|Promotion/Relegation|Relegation Playoff|Second Level|"
              r"Division One|First Division|Northern Region Division|Austen Cup|Rothmans|ZIFA Cup|"
              r"\d{4}(/\d{2,4})?(\s*\((cup|Zimbabwe|Rhodesia)\))?\.?\s*$|\d{4} \(Rhodesia and Nyasaland\)|"
              r"list of (cup )?(champions|winners)|About this document)")
# ("St Pauls win 5-4 on agg and are champions", 1966: o resumo do playoff, não um jogo)
IGNORAR: list[str] = [r"\bon agg\b"]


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


def _limpa(ls: list[str]) -> list[str]:
    """Tira as linhas de tabela de confrontos e junta autores que continuam na linha de baixo."""
    saida = ["" if len(re.findall(r"\b\d{1,2}-\d{1,2}\b", l)) >= 5 and not rsssf_africa.linha_tabela(l) else l
             for l in ls]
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
    # ano das datas pela janela da temporada, com a edição inteira
    _acerta_anos(jogos, e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta ("Top of Final Table" só com posição, ou posição, jogos e pontos): [{pos, nome, j, v, e,
    d, gp, gc, pts, obs}], com None no que a página não traz."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    for l in linhas(pagina)[ini:fim]:
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        if not m and saida:   # "   Dynamos   22   30": empatado com o de cima, sem o número da posição
            m = re.match(r"^\s+()([A-Z]\S.*?)\s{2,}(\d.*)$", l)
        if not m:
            continue
        cheia = rsssf_africa.linha_tabela(l)
        if cheia:
            saida.append({**cheia, "obs": cheia.get("obs", "")})
            continue
        nome, resto = m.group(2).strip(), (m.group(3) or "")
        if (mn := re.search(r"\s\d", nome)):   # "Dynamos 26 18 6 2 42": o nome acaba no primeiro número
            nome, resto = nome[:mn.start()].strip(), nome[mn.start():] + "  " + resto
        nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", nome)
        obs = " ".join(re.findall(r"\[[^\]]*\]|[A-Z][a-z]+(?:,? [A-Za-z' ]+)?$", resto))
        gols = re.search(r"(\d+)-\s*(\d+)", resto)
        if gols:
            resto = resto[:gols.start()] + " " + resto[gols.end():]
        # (a observação entre parênteses, "36  (GD +36)", não é número da tabela)
        nums = re.findall(r"(?<![\d+-])[+-]?\s?\d+", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", resto))
        nums = [int(x.replace(" ", "")) for x in nums]
        if len(nums) == 1:   # "1.Dynamos   41": só os pontos
            nums = [None, nums[0]]
        j = nums[0] if nums and nums[0] is not None and nums[0] >= 0 else None
        pts = nums[-1] if len(nums) >= 2 else None
        ved = nums[1:4] if len(nums) == 5 and nums[1] + nums[2] + nums[3] == j else [None] * 3   # "26 18 6 2 42"
        saida.append({"pos": int(m.group(1)) if m.group(1) else saida[-1]["pos"], "nome": nome, "cidade": None, "j": j,
                      "v": ved[0], "e": ved[1], "d": ved[2],
                      "gp": int(gols.group(1)) if gols else None, "gc": int(gols.group(2)) if gols else None, "pts": pts,
                      "obs": obs})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """zimbchamp.html: temporada -> (campeão, ""), um por linha ("1962    Bulawayo Rovers", "1998/99 Highlanders
    (Bulawayo)"), de "before independence (as Rhodesia)" até a contagem ("Number of Titles"). A lista não tem vice.
    "not held" (2020) fica de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("zimbchamp")
    ini = next(i for i, l in enumerate(ls) if l.strip().startswith("before independence"))
    for l in ls[ini:]:
        if l.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not held", m.group(2)):
            continue
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (m.group(2).strip(), "")
    return saida


# ------------------------------------------------------------------------------------------------ ogol

def ogol_jogos(e: Edicao) -> list[rsssf_africa.Jogo]:
    """Calendário do ogol da edição como jogos (texto "ogol:<id do jogo>"); só para consulta (ver.py): a base dos jogos é
    sempre a RSSSF."""
    arq = PASTA_DADOS / "ogol" / f"{e.ogol_id}.json"
    if not e.ogol_id or not arq.exists():
        return []
    saida = []
    for k, g in enumerate(sorted(json.loads(arq.read_text(encoding="utf-8")), key=lambda g: (g["data"], g["id"]))):
        if g["gols_mandante"] is None:
            continue
        saida.append(rsssf_africa.Jogo(linha=k, mandante=g["mandante"], visitante=g["visitante"], gm=g["gols_mandante"],
                                       gv=g["gols_visitante"], rodada=g.get("rodada"), data=g["data"],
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
