"""Futebol Nacional (futebolnacional.com.br): jogos das edições que a RSSSF Brasil não tem ou tem pela metade (D-60,
decisão do Guilherme em 09/12/2026: completar os estaduais pelo Futebol Nacional).

As páginas foram baixadas pela revisão (revisao/BRB/fn_jogos.py -> revisao/BRB/fn_jogos.json). `copiar` leva as edições
de uma coleta para data/coleta/<slug>/futebolnacional/<temporada>.json (a coleta não depende da pasta da revisão), e
`jogos` as lê no formato da RSSSF (rsssf.Jogo), para o importador seguir o caminho de sempre (casamento dos nomes,
fases, classificação, conferência).

Fases: a página escreve "1º Turno - 2ª Fase - Grupo B", "2° Turno - Final", "1º Turno - 1ª Fase - Extra"; saem como os
importadores dos estaduais já entendem ("1º Turno - Segunda fase", "2º Turno - Final", "1º Turno - Desempate"). O grupo
sai dos jogos (os clubes que jogam entre si na mesma fase), porque a página às vezes põe um jogo sob o grupo errado e
não escreve o nome do outro grupo.

Uso: python coleta/comum/futebol_nacional.py <slug> <UF> <temporada> [...]     (copia as edições)
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import rsssf  # noqa: E402

RAIZ = AQUI.parent.parent
ORIGEM = RAIZ / "revisao" / "BRB" / "fn_jogos.json"
FONTE = "Futebol Nacional"
ORDINAL_FASE = {1: "", 2: "Segunda fase", 3: "Terceira fase", 4: "Quarta fase"}
NOME_FASE = {1: "Primeira fase", 2: "Segunda fase", 3: "Terceira fase", 4: "Quarta fase"}
# notas que não são autores de gols (o resto entre colchetes é a lista de autores, como na RSSSF)
NAO_AUTORES = re.compile(r"campe[ãaõo]|\bpro\b|prorroga|\bp[êe]n(?:altis|altys|\.|\s*\d)|\bjogos?\b|\bw\.?o\b|interromp|"
                         r"anulad|\bturno|\bfase\b|\bvit[óo]ria\b|\bperde|\bpontos\b|rebaix|classific|suspens|abandon|"
                         r"desist|tribunal|\bsem\b|\bn[ãa]o\b|adiad|\bdia\b|regulament|placar|agregad|realizad|"
                         r"est[áa]dio|\bcampo\b|\bem \d", re.I)


def pasta(pasta_dados: Path) -> Path:
    return pasta_dados / "futebolnacional"


def copiar(pasta_dados: Path, uf: str, temporadas: list[str]) -> None:
    """Do arquivo da revisão (revisao/BRB/fn_jogos.json, por UF) ou, para os estaduais da D-67 (RJ, RS, PR, MG), de
    revisao/BRA/fn_jogos_<slug>.json, que traz a data como "17/08/1952" e o campeão em "campeao_fn"."""
    todos = json.loads(ORIGEM.read_text(encoding="utf-8"))
    if uf in todos:
        origem = todos[uf]
    else:
        origem = json.loads((RAIZ / "revisao" / "BRA" / f"fn_jogos_{pasta_dados.name}.json").read_text(encoding="utf-8"))
    destino = pasta(pasta_dados)
    destino.mkdir(parents=True, exist_ok=True)
    for t in temporadas:
        ed = dict(origem[t])
        ed.setdefault("campeao", ed.get("campeao_fn"))
        ed["jogos"] = [{**j, "data": f"{j['data'][6:10]}-{j['data'][3:5]}-{j['data'][:2]}"
                        if re.match(r"^\d\d/\d\d/\d{4}$", j.get("data") or "") else j.get("data")} for j in ed["jogos"]]
        (destino / f"{t}.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
        print(uf, t, len(ed["jogos"]), "jogos")


def tem(pasta_dados: Path, temporada: str) -> bool:
    return (pasta(pasta_dados) / f"{temporada}.json").exists()


def info(pasta_dados: Path, temporada: str) -> dict:
    return json.loads((pasta(pasta_dados) / f"{temporada}.json").read_text(encoding="utf-8"))


def url(pasta_dados: Path, temporada: str) -> str:
    return info(pasta_dados, temporada).get("url", "")


_DATAS_E_PLACARES: dict[tuple, dict] = {}
_ARQUIVOS_DA_REVISAO: dict[str, dict] = {}


def _jogos_para_conferir(pasta_dados: Path, temporada: str) -> list[dict]:
    """Jogos do Futebol Nacional da temporada para conferir datas: o arquivo da coleta (data/coleta/<slug>/futebolnacional)
    ou, sem ele, os da revisão, só para consulta (o mesmo arquivo de que `copiar` tira os jogos: revisao/BRB/fn_jogos.json
    por UF, revisao/BRA/fn_jogos_<slug>.json e revisao/BR<UF>1/fn_jogos.json). Datas "17/08/1952" viram "1952-08-17"."""
    if tem(pasta_dados, temporada):
        return info(pasta_dados, temporada)["jogos"]
    slug = pasta_dados.name
    uf = slug.split("-")[1].upper() if slug.count("-") >= 2 else ""
    for f, chave in ((ORIGEM, uf), (RAIZ / "revisao" / "BRA" / f"fn_jogos_{slug}.json", None),
                     (RAIZ / "revisao" / f"BR{uf}1" / "fn_jogos.json", slug)):
        if str(f) not in _ARQUIVOS_DA_REVISAO:
            try:
                _ARQUIVOS_DA_REVISAO[str(f)] = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
            except ValueError:
                _ARQUIVOS_DA_REVISAO[str(f)] = {}
        d = _ARQUIVOS_DA_REVISAO[str(f)]
        if chave and chave in d:
            d = d[chave]
        ed = d.get(temporada) if isinstance(d, dict) else None
        jogos = ed.get("jogos") if isinstance(ed, dict) else ed if isinstance(ed, list) else None
        if jogos:
            return [{**j, "data": f"{j['data'][6:10]}-{j['data'][3:5]}-{j['data'][:2]}"
                     if re.match(r"^\d\d/\d\d/\d{4}$", j.get("data") or "") else j.get("data")} for j in jogos]
    return []


def _parecido(a: str, b: str) -> bool:
    """Nome do Futebol Nacional x nome do clube: as 4 primeiras letras da chave batem ("Corintians" e "Coríntians-RN")."""
    ka, kb = rsssf.chave(a), rsssf.chave(b)
    return bool(ka and kb) and (ka.startswith(kb[:4]) or kb.startswith(ka[:4]))


def confirma(pasta_dados: Path, temporada: str, data: str | None, gm: int | None, gv: int | None, mandante: str,
             visitante: str) -> bool:
    """O Futebol Nacional tem esse jogo nessa data (os mesmos clubes, pelo começo do nome, e o mesmo placar; o mando trocado
    vale)? É a 3ª fonte da data quando a RSSSF e o ogol divergem (revisão de 23/12, item 6: a data do ogol não vence a da
    página sem uma 3ª fonte)."""
    if not data or gm is None or gv is None:
        return False
    k = (str(pasta_dados), str(temporada))
    if k not in _DATAS_E_PLACARES:
        por_data: dict[str, list] = {}
        for j in _jogos_para_conferir(pasta_dados, str(temporada)):
            a, b, _ = _placar(j["placar"])
            if a is not None and j.get("data"):
                por_data.setdefault(j["data"], []).append((j["mandante"], j["visitante"], a, b))
        _DATAS_E_PLACARES[k] = por_data
    for m, v, a, b in _DATAS_E_PLACARES[k].get(data, []):
        if (a, b) == (gm, gv) and _parecido(m, mandante) and _parecido(v, visitante):
            return True
        if (a, b) == (gv, gm) and _parecido(m, visitante) and _parecido(v, mandante):
            return True
    return False


def fase_e_grupo(fase_fn: str) -> tuple[str, str]:
    """"1° Turno - 2ª Fase - Grupo B" -> ("1º Turno - Segunda fase", "Grupo B")."""
    partes = [p.strip() for p in re.sub(r"(\d)\s*[°o]", r"\1º", fase_fn or "").split(" - ") if p.strip()]
    turno = num_fase = None
    grupo, resto, regional = "", [], False
    for p in partes:
        if m := re.fullmatch(r"(\d)º\s*Turno", p, re.I):
            turno = int(m[1])
        elif re.fullmatch(r"Turno|Returno", p, re.I):   # Catarinense 1967, 1981, 1990
            turno = 2 if p.lower() == "returno" else 1
        elif m := re.fullmatch(r"(\d)[ªaº]\s*Fase", p, re.I):
            num_fase = int(m[1])
        elif re.fullmatch(r"Fase Regional", p, re.I):   # Catarinense 1965: as zonas antes da fase estadual
            regional = True
        elif re.fullmatch(r"Fase Estadual", p, re.I):
            continue
        elif re.fullmatch(r"(Quadrangular|Hexagonal|Octogonal|Pentagonal|Triangular)\s+(Final|Decisivo)|Fase Final", p, re.I):
            resto.append("Fase final")
        elif re.fullmatch(r"Decis[ãa]o do 3º Lugar", p, re.I):
            resto.append("Disputa do 3º lugar")
        elif re.fullmatch(r"Quartas de Final", p, re.I):
            resto.append("Quartas de final")
        elif re.fullmatch(r"Decis[ãa]o (do )?Ponto Extra", p, re.I):
            return "Desempate do ponto extra", grupo
        elif re.fullmatch(r"Decis[ãa]o (da )?\d[ªa] Vaga", p, re.I):
            return "Desempate da vaga", grupo
        elif re.match(r"Grupo\b", p, re.I):
            grupo = p
        elif re.fullmatch(r"Extra|Jogo extra|Desempate", p, re.I) or re.match(r"Jogo (de )?desempate", p, re.I):
            resto.append("Desempate")   # "Jogo Desempate da Série A" (Baiano 1923): desempate fora da tabela
        elif re.match(r"Jogo classificat", p, re.I):
            resto.append("Repescagem")   # "Jogo Classificatório para a Série A" (Baiano 1923): vaga contra a 2ª divisão
        elif re.fullmatch(r"Semi-?finais?|Semifinal", p, re.I):
            resto.append("Semifinal")
        elif re.fullmatch(r"Finais|Final", p, re.I):
            resto.append("Final")
        else:
            resto.append(p)
    if regional:
        nomes = ["Fase regional"] + ([ORDINAL_FASE.get(num_fase, f"{num_fase}ª fase")] if num_fase and num_fase > 1 else [])
    elif turno:
        nomes = [f"{turno}º Turno"] + ([ORDINAL_FASE.get(num_fase, f"{num_fase}ª fase")] if num_fase and num_fase > 1 else [])
    elif resto == ["Fase final"]:   # "2ª Fase - Quadrangular Final": a fase final do campeonato
        nomes = []
    elif num_fase:
        nomes = [NOME_FASE.get(num_fase, f"{num_fase}ª fase")]
    else:
        nomes = []
    nomes += resto
    return " - ".join(n for n in nomes if n) or "Fase única", grupo


def _grupos(jogos: list[rsssf.Jogo], rotulos: list[str]) -> None:
    """Grupo de cada jogo pelos clubes que jogam entre si na mesma fase; o nome vem do rótulo que a maioria dos jogos
    do grupo tem na página (o grupo sem rótulo ganha a primeira letra livre). Fase com um grupo só fica sem grupo."""
    por_fase: dict[str, list[int]] = {}
    for k, j in enumerate(jogos):
        por_fase.setdefault(j.fase, []).append(k)
    for fase, ks in por_fase.items():
        pai: dict[str, str] = {}

        def raiz(x):
            while pai.setdefault(x, x) != x:
                x = pai[x]
            return x
        for k in ks:
            pai[raiz(jogos[k].mandante)] = raiz(jogos[k].visitante)
        comp: dict[str, list[int]] = {}
        for k in ks:
            comp.setdefault(raiz(jogos[k].mandante), []).append(k)
        # um confronto (dois clubes) não é grupo: as semifinais em jogos separados ficam sem grupo
        if len(comp) == 1 or any(len({x for k in kk for x in (jogos[k].mandante, jogos[k].visitante)}) < 3
                                 for kk in comp.values()):
            for k in ks:
                jogos[k].grupo = ""
            continue
        nomes: dict[str, str] = {}
        for r, kk in comp.items():
            votos = Counter(rotulos[k] for k in kk if rotulos[k])
            if votos and votos.most_common(1)[0][1] * 2 > len(kk):
                nomes[r] = votos.most_common(1)[0][0]
        livres = (f"Grupo {c}" for c in "ABCDEFGHIJKLMNOP" if f"Grupo {c}" not in nomes.values())
        for r in sorted(comp, key=lambda r: min(comp[r])):
            if r not in nomes:
                nomes[r] = next(livres)
            for k in comp[r]:
                jogos[k].grupo = nomes[r]


def _placar(s: str) -> tuple[int | None, int | None, str]:
    m = re.match(r"^\s*(\d+)\s*[-xX]\s*(\d+)\s*$", s or "")
    if m:
        return int(m[1]), int(m[2]), ""
    # W.O.: "0-WO" (vitória do visitante), "WO-0" (do mandante); sem gols (D-15)
    if m := re.match(r"^\s*(\d+|w\.?o\.?)\s*[-xX]\s*(\d+|w\.?o\.?)\s*$", s or "", re.I):
        wo_m, wo_v = (bool(re.match(r"w", x, re.I)) for x in (m[1], m[2]))
        if wo_m != wo_v:
            return None, None, "wo-m" if wo_m else "wo-v"
    return None, None, ("awd" if re.search(r"w\.?o", s or "", re.I) else "")


CANCELADO = re.compile(r"\[\s*(cancelad|anulad)", re.I)


def tirados(pasta_dados: Path, temporada: str) -> list[str]:
    """Jogos que a página marca "[Cancelado]" ou "[Anulado]" (clube que desistiu, partida cancelada pela federação):
    ficam fora da edição, como os cancelados da RSSSF; a lista vai para o relatório."""
    return [f"{j['mandante']} {j['placar']} {j['visitante']} ({j.get('data')}) {j.get('nota') or ''}".strip()
            for j in info(pasta_dados, temporada)["jogos"] if CANCELADO.search(j.get("nota") or "")]


# acento quebrado (UTF-8 lido como Latin-1) na nota de alguns jogos do Futebol Nacional ("GessÃ©", "JoÃ£o Paulo", "devido
# Ã s chuvas", Acreano 2022; BRAC1-012)
_MOJIBAKE = {"Ã©": "é", "Ã£": "ã", "Ã¡": "á", "Ã­": "í", "Ã³": "ó", "Ãº": "ú", "Ã§": "ç", "Ãª": "ê", "Ã´": "ô", "Ã¢": "â",
             "Ãµ": "õ", "Ã‰": "É", "Ã ": "à", "Ã ": "à"}   # o "à" é "Ã" + espaço sem quebra


def _sem_mojibake(t: str) -> str:
    if "Ã" not in t:
        return t
    try:
        return t.encode("latin-1").decode("utf-8")
    except UnicodeError:
        for errado, certo in _MOJIBAKE.items():
            t = t.replace(errado, certo)
        return t


def jogos(pasta_dados: Path, temporada: str, fases: dict[str, str] | None = None) -> list[rsssf.Jogo]:
    """Jogos da edição no formato da RSSSF. `fases`: título da página -> nome da fase, para os anos em que a leitura
    geral não basta (edicoes.FASES_FN de cada estadual)."""
    saida, rotulos = [], []
    titulo = ""
    for n, j in enumerate(info(pasta_dados, temporada)["jogos"], 1):
        # "__/__/____ - Returno": a rodada sem data (a página escreve a data no lugar do título); o jogo fica na fase de cima
        if not (j["fase"] or "").startswith("__/__/____"):
            titulo = j["fase"] or ""
        if CANCELADO.search(j.get("nota") or ""):   # fora (tirados)
            continue
        fase, grupo = (fases[titulo], "") if fases and titulo in fases else fase_e_grupo(titulo)
        gm, gv, especial = _placar(j["placar"])
        autores, notas = [], []
        for pedaco in re.findall(r"\[[^\]]*\]", j.get("nota") or ""):
            (notas if NAO_AUTORES.search(pedaco) or not re.search(r"\d", pedaco) else autores).append(pedaco)
        sobra = re.sub(r"\[[^\]]*\]", "", j.get("nota") or "").strip()
        if sobra:
            notas.append(sobra)
        if especial in ("wo-m", "wo-v"):   # na forma da RSSSF: o importador escreve "W.O.: vitória do <nome do clube>"
            notas.insert(0, f"[W.O.: victory awarded to {j['mandante' if especial == 'wo-m' else 'visitante'].strip()}]")
            especial = "awd"
        # pontos dados fora de campo ("[Santa Cruz ganhou os pontos da partida]", PE 1990): vitória sem gols, como o W.O.
        # (plano de coleta, "Decidido fora de campo"); o placar de campo vai para a nota
        mp = re.search(r"([^\[\].]+?) ganhou os pontos", j.get("nota") or "")
        if mp and gm is not None and mp[1].strip() in (j["mandante"].strip(), j["visitante"].strip()):
            notas.append(f"[placar de campo {gm}-{gv}]")
            especial = "wo-m" if mp[1].strip() == j["mandante"].strip() else "wo-v"
            gm = gv = None
        data = j.get("data")
        if data:   # data que não existe na página ("1993-02-29", Catarinense): fica sem data, com a da página na nota
            try:
                date.fromisoformat(data)
            except ValueError:
                notas.append(f"[data na página: {data[8:10]}/{data[5:7]}/{data[:4]}, que não existe]")
                data = None
        # autores: "[Amaro | Mesquita, Mozart (2)]" (mandante | visitante) -> o ";" da RSSSF (coleta/comum/gols.py)
        gols = autores[0].replace("|", ";") if len(autores) == 1 else ""
        saida.append(rsssf.Jogo(fase, grupo, None, data, j["mandante"].strip(), j["visitante"].strip(), gm, gv,
                                nota=_sem_mojibake(" ".join(notas)), gols=_sem_mojibake(gols), especial=especial,
                                linha=n))
        rotulos.append(grupo)
    _grupos(saida, rotulos)
    return saida


def datas_que_faltam(pasta_dados: Path, temporada: str, partidas: list, nome, log: list[str]) -> None:
    """Data do Futebol Nacional para o jogo que ficou sem data (a RSSSF não traz, e o ogol não tem o jogo: Carioca 1991,
    BRARJ1-006). Os nomes da página não se casam pelo texto ("America" e "América(TR)" dão a mesma chave): os jogos que já
    têm data ensinam quem é quem (mesma data e mesmo placar na página, um só jogo). Depois, o jogo sem data ganha a data do
    jogo da página com os mesmos clubes e o mesmo placar (com o mando trocado também); quando o confronto tem mais de um
    jogo sem data com o mesmo placar, vão na ordem da edição e das datas. O que não casar fica sem data, no relatório."""
    if not tem(pasta_dados, temporada) or not any(not p.data for p in partidas):
        return
    fn, vistos = [], set()
    ano = int(temporada[:4])
    for j in info(pasta_dados, temporada)["jogos"]:
        gm, gv, _ = _placar(j["placar"])
        if gm is None or not j.get("data") or CANCELADO.search(j.get("nota") or ""):
            continue
        if not ano - 1 <= int(j["data"][:4]) <= ano + 1:   # data errada na página (Paranaense 1993: dois jogos em 1997)
            continue
        f = (j["data"], j["mandante"].strip(), j["visitante"].strip(), gm, gv)
        # o mesmo jogo duas vezes na página, uma com cada mando (Catarinense 1959: Paula Ramos 2-1 Atlético Operário
        # e Atlético Operário 1-2 Paula Ramos, os dois em 17/04/1960)
        chave = (f[0], frozenset(((f[1], gm), (f[2], gv))))
        if chave in vistos:
            continue
        vistos.add(chave)
        fn.append(f)
    votos: dict[str, Counter] = {}
    usados: set[int] = set()
    for p in partidas:
        if not p.data or p.gm is None:
            continue
        direto = [i for i, f in enumerate(fn) if f[0] == p.data and (f[3], f[4]) == (p.gm, p.gv)]
        trocado = [i for i, f in enumerate(fn) if f[0] == p.data and (f[4], f[3]) == (p.gm, p.gv)]
        if len(direto) == 1:
            f = fn[direto[0]]
            votos.setdefault(f[1], Counter())[p.mandante] += 1
            votos.setdefault(f[2], Counter())[p.visitante] += 1
        elif not direto and len(trocado) == 1:
            f = fn[trocado[0]]
            votos.setdefault(f[1], Counter())[p.visitante] += 1
            votos.setdefault(f[2], Counter())[p.mandante] += 1
    codigo = {}
    for n_fn, c in votos.items():
        (top, a), *resto = c.most_common()
        if a >= 2 and (not resto or a >= 3 * resto[0][1]):
            codigo[n_fn] = top
    # os clubes que não aparecem em jogo com data (1991: o Grupo B inteiro, que o ogol não tem) casam pelo nome, só entre
    # os nomes da página e os clubes da edição que ainda não têm par (assim "America" e "América(TR)" não se confundem)
    sem_par = {nome(c): c for p in partidas for c in (p.mandante, p.visitante) if c not in codigo.values()}
    nomes_livres = sorted({x for f in fn for x in (f[1], f[2]) if x not in codigo})
    for n_fn, n_ex in rsssf.casar(nomes_livres, set(sem_par)).items():
        codigo[n_fn] = sem_par[n_ex]
    # o nome antigo que o texto não casa ("Floriano", o Novo Hamburgo até 1968, com todos os jogos sem data em 1962): o
    # clube da edição ainda sem par cujos jogos têm os mesmos adversários e placares (3 jogos ou mais, o dobro do 2º)
    livres_c = {c for c in sem_par.values() if c not in codigo.values()}
    for n_fn in [x for x in nomes_livres if x not in codigo]:
        cont = Counter()
        for f in fn:
            if n_fn not in (f[1], f[2]):
                continue
            outro = codigo.get(f[2] if f[1] == n_fn else f[1])
            if not outro:
                continue
            for c in livres_c:
                m_, v_ = (c, outro) if f[1] == n_fn else (outro, c)
                if any((p.mandante, p.visitante, p.gm, p.gv) in ((m_, v_, f[3], f[4]), (v_, m_, f[4], f[3])) for p in partidas):
                    cont[c] += 1
        top = cont.most_common(2)
        if top and top[0][1] >= 3 and (len(top) == 1 or top[0][1] >= 2 * top[1][1]):
            codigo[n_fn] = top[0][0]
            livres_c.discard(top[0][0])
    par = lambda f: (codigo.get(f[1]), codigo.get(f[2]))
    for p in partidas:   # os jogos da página que já estão no pacote não servem para outro jogo
        if p.data and p.gm is not None:
            for i, f in enumerate(fn):
                if i not in usados and f[0] == p.data and {*par(f)} == {p.mandante, p.visitante} and (
                        (par(f), (f[3], f[4])) in (((p.mandante, p.visitante), (p.gm, p.gv)), ((p.visitante, p.mandante), (p.gv, p.gm)))):
                    usados.add(i)
                    break
    # o jogo dos pontos dados fora de campo (D-15) não tem placar; casa pelo placar de campo da nota (PI 1973, Flamengo 1-0
    # Tiradentes: "placar de campo 1-0"; sem isto perdia a data do Futebol Nacional)
    def _pl(p):
        if p.gm is not None:
            return p.gm, p.gv
        m = re.search(r"placar de campo (\d+)-(\d+)", getattr(p, "obs", "") or getattr(p, "nota", "") or "")
        return (int(m[1]), int(m[2])) if m else (None, None)
    sem = [p for p in partidas if not p.data and _pl(p)[0] is not None]
    grupos: dict[tuple, list] = {}
    for p in sem:
        gm, gv = _pl(p)
        grupos.setdefault((frozenset((p.mandante, p.visitante)), frozenset(((p.mandante, gm), (p.visitante, gv)))), []).append(p)
    n = 0
    for (clubes, placar), ps in grupos.items():
        livres = sorted((i for i, f in enumerate(fn) if i not in usados and None not in par(f) and {*par(f)} == clubes
                         and frozenset(((par(f)[0], f[3]), (par(f)[1], f[4]))) == placar), key=lambda i: fn[i][0])
        if len(livres) < len(ps):
            continue
        for p, i in zip(ps, livres):
            # clube que já joga naquele dia não ganha outro jogo nele (a página também erra: Baiano 1973, 7 jogos em 13/05
            # com o Atlético e o Conquista duas vezes; Gaúcho 1990, Caxias x Juventude em 29/07): o jogo fica sem data
            if any(q.data == fn[i][0] and {q.mandante, q.visitante} & {p.mandante, p.visitante} for q in partidas):
                continue
            p.data = fn[i][0]
            usados.add(i)
            n += 1
    if n:
        log.append(f"{temporada}: {n} jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)")
    falta = [p for p in partidas if not p.data]
    if falta:
        log.append(f"{temporada}: {len(falta)} jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: "
                   f"{nome(falta[0].mandante)} {falta[0].gm}-{falta[0].gv} {nome(falta[0].visitante)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    copiar(RAIZ / "data" / "coleta" / sys.argv[1], sys.argv[2], sys.argv[3:])
