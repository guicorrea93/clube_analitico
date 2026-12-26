"""Lê os jogos de cada edição do campeonato do Togo: trechos das páginas da RSSSF (data/coleta/tog-1/rsssf/) com o leitor
comum (rsssf_africa), as tabelas e as classificações incompletas das páginas antigas. A 2011/12 (só a tabela final na
RSSSF) tem os jogos do Flashscore (flashscore.py, texto "flashscore:<id>").

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); parcial(edicao) -> classificação incompleta; campeoes() ->
{temporada: (campeão, vice) como na lista}.
Uso direto: python coleta/tog-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
# (no Togo: liga única; 2001 com dois grupos e a "Super Division"; 2004/05 com quatro poules e a "Second Stage"; 2021
# com duas poules e o mata-mata ("Playoff Stage"); 2021/22 com duas poules e o "Playoff Stage" em liga)
FASES = [
    (r"^(First Stage|First Phase|Group Stage)\b", ""),
    (r"^Second Stage\b", "Segunda fase"),
    (r"^(Super[- ]?Division|Championship (Group|Round|Stage|Pool|Play-?off))\b", "Fase final"),
    (r"^(Third Place Match|3rd[-/ ]4th|\w+ Place Match)", "Jogos de classificação"),
    (r"^(Quarter[- ]?finals?)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Relegation (Group|Round|Stage|Pool|Poule|Play-?offs?)|Poule de relégation|Play-?out)\b", "Grupo do rebaixamento"),
    (r"^(Playoff Stage|Play-?offs?\s*$)", "Fase final"),
    (r"^(Championship Final|Final(?!\s*(Table|top|Tournament|Group|Standing|phase|stage|Round|Placing|Ranking))\b)",
     "Final"),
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
        # nome com apóstrofo ("Ifodjè d'Atakpamé", "Gbohloé-su d'Aného"): o leitor comum recusa a linha em que ele é o
        # mandante (protege de "58' Kempes") e o jogo some; sem o apóstrofo a linha é lida (o clube() aceita os dois)
        l = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-zÀ-ÿ])", " ", l)
        # campanha do clube excluído, na linha de baixo do nome ("   record at disqualification: 26 3 2 21 18-60 11"):
        # era lida como uma tabela de um clube só; sai
        if re.match(r"^\s+(?:last known )?record(?: (?:at|of) [\w ]+)?:?\s+\d", l):
            saida.append("")
            continue
        # nota entre o nome e os números numa linha de tabela (" 6.Clube  [-3] 30 ..."): a linha não era lida e a tabela
        # se partia; a nota sai (fica explicada no relatório)
        l = re.sub(r"^(\s*\d{1,2}\.\s*\S.*?\S)\s+\[(?:[-*]\d*|\*\d+)\](?=\s+\d+\s+\d+\s+\d+\s+\d+)", r"\1", l)
        # (a tabela com o saldo no lugar dos gols, 2001, o leitor comum não lê: vai pelo tabela_saldo)
        # "Poule A", "Poule A (Zone Sud)", "Poule B [Sep 18]" (2004/05, 2021, 2021/22): o leitor comum só reconhece
        # "Group A" como título de grupo
        l = re.sub(r"^\s*(?:Poule|Pool|Groupe) ([A-Z])\b(?:\s*\((?:Zone|Zône) [^)]*\))?(\s*\[[^\]]*\])?\s*$", r"Group \1\2", l)
        if not rsssf_africa.linha_tabela(l):
            # "A   bt  B" / "A   lt  B": venceu / perdeu, sem placar conhecido; a nota "[bt]" fica no jogo
            l = re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*(?:\[([^\[\]]*?)(\]?))?\s*$",
                       lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}"
                                 f"{'; ' + m[4].strip() if m[4] and m[4].strip() else ''}{m[5] if m[4] is not None else ']'}", l)
            # "[3-0 awarded; Doumbé dns]": o leitor comum só pega o placar dado quando vem depois de "awarded"
            l = re.sub(r"\[(\d{1,2})-(\d{1,2}) awarded", r"[awarded \1-\2", l)
            # "[awarded 0-0 loss to both]": derrota para os dois; o leitor comum só conhece "against both"
            l = re.sub(r"\bloss(es)? to both\b", r"loss against both", l)
        saida.append(l)
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in saida[n], f"{pagina}:{n} mudou: {saida[n]!r}"
            saida[n] = saida[n].replace(antes, depois)
    return tuple(saida)


def secao(ls: tuple[str, ...]) -> tuple[int, int | None]:
    """(início, fim) da 1ª divisão: começa logo depois do título ("Première Division", 2000 a 2002; "Championnat National
    de 1ère Division", 2003/04 em diante, e "... 1ère Division 2009"); de 2009 em diante o topo repete o título num índice
    e o põe de novo antes da liga: vale o último dos primeiros 40. O fim é o FIM_PADRAO (a copa ou outra competição depois
    da primeira tabela ou jogo)."""
    rx = r"^(Premi[èe]re Division|Championnat National de 1[èe]re Division(?: \d{4})?)\s*$"
    cab = [i for i, l in enumerate(ls[:40]) if re.match(rx, l.strip())]
    ini = cab[-1] + 1 if cab else 0
    while ini < len(ls) and re.fullmatch(r"\s*=+\s*", ls[ini]):   # o sublinhado "=====" do título
        ini += 1
    return ini, None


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


# títulos que encerram o campeonato nacional mesmo antes de uma tabela ou jogo: as copas (Coupe du Togo, Coupe
# Nationale, Coupe de l'Indépendance, Royals Cup, Coupe de la Fédération, Coupe du 13 Janvier...), as supercopas, os
# torneios de pré-temporada, a 2ª e a 3ª divisões e a navegação do fim da página ("2001", "1998/99")
FIM_SEMPRE = (r"^(Coupe\b|Cups? \d{4}|Cup\s*$|Cup Final|Cup Tournaments|Royals Cup|Pre-Season Cup|Super ?Coupe|"
              r"Supercoupe|Troph[ée]e des Champions|Deuxi[èe]me Division|Troisi[èe]me Division|Division 3\b|"
              r"Second Division|Second Level|Second/Third Level|Third Level|2\. Division|"
              r"Championnat National de [23][èe]me Division|Lom[ée] Commune Championship|"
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


def _limpa(ls: list[str]) -> list[str]:
    """Tira as linhas da tabela de confrontos ("Cross-Table", 2017/18: os jogos vêm das rodadas) e junta autores que
    continuam na linha de baixo."""
    saida = ["" if _linha_matriz(l) or re.search(r"\binstead of\b|\bxxx\b", l) else l for l in ls]
    for k in range(1, len(saida)):
        s = saida[k].strip()
        if s and "[" not in s and s.endswith("]"):
            ant = next((i for i in range(k - 1, max(k - 4, -1), -1) if saida[i].strip()), None)
            if ant is not None and saida[ant].strip().startswith("[") and "]" not in saida[ant]:
                saida[ant] = saida[ant].rstrip() + " " + s
                saida[k] = ""
    return saida


# ida e volta na mesma linha: "AC Merlan  5-0  1-0 OTP" ("bt" no lugar de um placar: só o vencedor)
_RE_DOIS = re.compile(r"^(\S.*?)(?:\s{2,}|(?<=\))\s)(\d{1,2}-\d{1,2}|bt|lt)\s+(\d{1,2}-\d{1,2}|bt|lt|\?)(?:\s+w/o)?\s+(\S.*?)\s*(\[.*)?$")


def _ida_e_volta(ls: list[str]) -> tuple[list[str], list[tuple[int, str, str, int, int]]]:
    """Separa a linha de ida e volta: a linha fica com a ida (o leitor comum a lê) e a volta sai à parte, com o mando
    trocado: [(linha, mandante, visitante, gols do mandante, gols do visitante)]."""
    saida, voltas = [], []
    for i, l in enumerate(ls):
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
# contaminava os jogos seguintes): o grupo sai das tabelas
# (2021 e 2021/22: cada rodada traz os jogos das duas poules juntos)
GRUPO_PELA_TABELA: set[str] = {"2021", "2021/22"}


def ler(e: Edicao) -> tuple[list[rsssf_africa.Jogo], list[rsssf_africa.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        trecho, ini, fim = _trecho(pagina, ini, fim)
        trecho, voltas = _ida_e_volta(trecho)
        j, t = rsssf_africa.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES, ignorar=IGNORAR)
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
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
    # 2011/12: a página só tem a tabela final; os jogos vêm do Flashscore (flashscore.py), com data e rodada, e a tabela
    # da RSSSF continua a classificação (decisão do Guilherme, 26/12/2026)
    if e.flashscore:
        import flashscore
        fs = sorted((g for g in flashscore.jogos(e.temporada) if g["gm"] is not None),
                    key=lambda g: (g["rodada"] or 0, g["data"] or "", g["id"]))
        for k, g in enumerate(fs):
            jogos.append(rsssf_africa.Jogo(linha=10 ** 5 + k, mandante=g["m"], visitante=g["v"], gm=g["gm"], gv=g["gv"],
                                           rodada=g["rodada"], data=g["data"], fase=g["fase"], ano_fixo=True,
                                           texto=f"flashscore:{g['id']}"))
    # ano das datas pela janela da temporada, com a edição inteira (a fase final não define o começo)
    _acerta_anos([x for x in jogos if not x.texto.startswith(("ogol", "flashscore"))], e)
    return jogos, tabelas


# ------------------------------------------------------------------------------------------------ classificação parcial

def parcial(e: Edicao) -> list[dict]:
    """Classificação incompleta das páginas antigas: [{pos, nome, j, v, e, d, gp, gc, pts, obs, grupo}], com None no que
    a página não traz. Formatos: " 1.Sèmassi Sokodé  25" (só os pontos), " 1.ASKO Kara  16  28  Champions" (jogos e
    pontos), " 1.Gomido de Kpalimé  14  28  GD: + 8" (2000: jogos, pontos e saldo), " 2.ASKO Kara" (sem números),
    " .Doumbé Sausanne-Moungo" e as linhas depois de "Other participants" (participante sem posição: pos None), "   Doumbé
    Susanne-Moungo  40" (1996: sem o número da posição, com os pontos). "Poule A" / "Poule B" (2000) dão o grupo; a
    linha "excluded" fica na observação."""
    if not e.parcial:
        return []
    pagina, ini, fim = e.parcial
    saida = []
    grupo, participantes = "", False
    for l in rsssf_africa.texto(PASTA / f"{pagina}.html")[ini:fim]:
        s = l.strip()
        if not s or re.fullmatch(r"[-\s]+", s) or re.match(r"^(Final Table|Top Final Table|Table with)", s):
            continue
        if (mg := re.fullmatch(r"Poule ([A-Z])", s)):
            grupo, participantes = mg.group(1), False
            continue
        if re.match(r"^Others? [Pp]articipants", s):
            participantes = True
            continue
        if re.match(r"^(NB|Promoted|Played|Topscorer)\b", s):
            break
        m = re.match(r"^\s*(\d{1,2}|-)?\.\s*(\S.*?)(?:\s{2,}(.*))?$", l)
        if not m:
            m = re.match(r"^\s+()(\S.*?)(?:\s{2,}(.*))?$", l)   # "   Agaza Lomé", "   Doumbé ...   40"
        if not m:
            continue
        pos = int(m.group(1)) if m.group(1) and m.group(1).isdigit() else None
        nome, resto = m.group(2).strip(), (m.group(3) or "")
        if (mn := re.search(r"\s(\d+)$", nome)):   # "Doumbé Sausanné-Moungo 16": um espaço só antes dos jogos
            nome, resto = nome[:mn.start()].strip(), f"{mn.group(1)}  {resto}"
        obs = []
        if (sd := re.search(r"GD:\s*([+-])\s*(\d+)", resto)):   # o saldo (2000)
            obs.append(f"saldo {sd.group(1)}{sd.group(2)}")
            resto = resto[:sd.start()] + resto[sd.end():]
        if (np := re.search(r"\(([^)]*)\)", resto)):   # "(newly promoted)"
            obs.append(np.group(1))
            resto = resto[:np.start()] + resto[np.end():]
        if (ms := re.search(r"\((suspended)\)", nome)):
            obs.append(ms.group(1))
            nome = nome[:ms.start()].strip()
        for pal in re.findall(r"[A-Za-z]+", resto):
            obs.append(pal)
        nums = [int(x) for x in re.findall(r"\b\d+\b", resto)]
        j = pts = None
        if len(nums) == 1:
            pts = nums[0]
        elif len(nums) >= 2:
            j, pts = nums[0], nums[-1]
        saida.append({"pos": pos, "nome": nome, "cidade": None, "j": j, "v": None, "e": None, "d": None, "gp": None,
                      "gc": None, "pts": pts, "obs": " ".join(obs), "grupo": grupo,
                      "participante": participantes or (pos is None and pts is None)})
    return saida


def tabela_saldo(pagina: str, ini: int, fim: int) -> list[dict]:
    """Tabelas por grupo com o saldo no lugar dos gols (" 1.AS Douanes (Lomé)  14  8  4  2  +8   28  Qualified", 2001):
    [{pos, nome, j, v, e, d, saldo, pts, obs, grupo, linha}]; a nota entre colchetes ("[or 6 3 5]", "[11 pts?]") vai
    para a observação."""
    saida, grupo = [], ""
    ls = rsssf_africa.texto(PASTA / f"{pagina}.html")
    for k in range(ini, fim):
        l = ls[k]
        if (mg := re.fullmatch(r"\s*Group ([A-Z])\s*", l)):
            grupo = mg.group(1)
            continue
        m = re.match(r"^\s*(\d{1,2})\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+([+-]?\d+)\s+(\d+)\s*(.*)$", l)
        if not m:
            continue
        notas = re.findall(r"\[([^\]]*)\]", m.group(9))
        notas = [n for n in notas if not n.startswith("aka ")]
        saida.append({"pos": int(m.group(1)), "nome": m.group(2), "j": int(m.group(3)), "v": int(m.group(4)),
                      "e": int(m.group(5)), "d": int(m.group(6)), "saldo": int(m.group(7)), "pts": int(m.group(8)),
                      "obs": "; ".join(f"a página: \"{n}\"" for n in notas), "grupo": grupo, "linha": k})
    return saida


# ------------------------------------------------------------------------------------------------ campeões

def campeoes() -> dict[str, tuple[str, str]]:
    """togochamp.html: temporada -> (campeão, vice), um por linha ("1961     Etoile Filante (Lomé)"), de "since
    independence" em diante (antes, a era colonial, fora do escopo) até a contagem ("Championships (55; ..."). A lista só
    tem o vice em 1982 ("[runners-up: ASFOSA (Lomé)]"). "not known" (1963), "no competition" (1977, 1991, 1998, 2008,
    2010, 2015) e "not finished" (2000) ficam de fora."""
    from edicoes import ROTULO_LISTA
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    ls = linhas("togochamp")
    ini = next(i for i, l in enumerate(ls) if l.strip() == "since independence")
    for l in ls[ini:]:
        if l.strip().startswith("Championships ("):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"not known|no competition|not finished", m.group(2)):
            continue
        nome = re.split(r"\s{2,}|\s*\[", m.group(2))[0].strip()
        vice = re.search(r"\[runners-up:\s*([^\]]+)\]", m.group(2))
        t = ROTULO_LISTA.get(m.group(1), m.group(1))
        if t in temporadas:
            saida[t] = (nome, vice.group(1).strip() if vice else "")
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


def ogol_jogos(e: Edicao) -> list[rsssf_africa.Jogo]:
    """Calendário do ogol do ano como jogos (texto "ogol:<id do jogo>"). A fase "R12" é a 12ª rodada. (Não usado: o ogol
    não é a base de nenhuma edição do Togo; fica para o caso de uma edição sem os jogos na RSSSF.)"""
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
        saida.append(rsssf_africa.Jogo(linha=k, mandante=g["mandante"], visitante=g["visitante"], gm=g["gols_mandante"],
                                       gv=g["gols_visitante"], rodada=int(rod.group(1)) if rod else g.get("rodada"),
                                       data=g["data"] if g["data"][:4] != "0000" else None, fase=fase, grupo=grupo,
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
        print(f"{e.temporada:8s} {len(js):4d} jogos  {len(ts):2d} tabelas {[len(t.linhas) for t in ts][:6]}  parcial "
              f"{len(parcial(e))}  fases {fases}")
