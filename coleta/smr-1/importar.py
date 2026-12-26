"""Monta o pacote do campeonato samarinês (smr-1), 1985/86 a 2025/26, e o relatório docs/coleta/smr-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/smr-1/edicoes.py. Os 41 títulos da RSSSF, cada um com as
fases que decidem o título: a liga (1985/86 e desde 2022/23), a Serie A1 e o play-off do título (1986/87 a 1995/96), os dois
grupos e o play-off em eliminação dupla (1996/97 a 2017/18), as três fases (2018/19 e 2019/20) e a liga e o play-off do
título (2020/21 e 2021/22).

Os jogos da fase de liga saem de três fontes, casadas par a par (o par de mandante e visitante se enfrenta uma vez por fase;
no turno único e nos jogos entre grupos, o par sem o mando): a matriz de resultados da Wikipédia (en), as rodadas da RSSSF
(coleta/smr-1/rsssf_smr.py) e o calendário do ogol (2008/09, só a fase de grupos, 2012/13 e desde 2018/19). A base de cada
fase é a fonte completa (o número de jogos das tabelas publicadas) que fecha melhor com as tabelas (no empate, a RSSSF, depois
o ogol, depois a matriz); as outras dão a data, a hora e a rodada, conferem o placar e completam os jogos que faltam na base.
Placar diferente: fica o de outra fonte só quando fecha melhor com as tabelas publicadas (Wikipédia e RSSSF) e, no fim, só se
a fase inteira fecha melhor (trava do isr-1). Nos anos dos grupos (1996/97 a 2017/18), os jogos entre clubes de grupos
diferentes ("intergirone") contam na tabela de cada um: ficam sem grupo, com a nota.

O play-off do título vem da RSSSF (todas as temporadas), conferido com a Wikipédia (as listas, os modelos OneLegResult e as
fichas "football box", que dão a data, o estádio e o árbitro desde 2005/06) e com o ogol (2012/13, 2018/19, 2020/21 e 2021/22:
a data e a hora). A eliminação dupla fica na fase "Eliminatória" (como no est-1), com a rodada da RSSSF, e a final à parte.

Classificação final (D-02): o campeão e o vice (a final), depois os do play-off pela fase alcançada (os jogos de colocação de
2018/19 e as disputas do 3º lugar dão a ordem), depois a última fase de liga; os números somam todos os jogos da temporada (a
fase de liga e o play-off); em 1987/88, 1988/89 e 1989/90, a fase de liga pela tabela publicada (sem os jogos).

Uso: python coleta/smr-1/importar.py
"""
from __future__ import annotations

import html
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
import clubes_smr as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_smr  # noqa: E402
import fora_de_campo  # noqa: E402  (W.O. da nota da matriz, item 4 do parecer de 26/12/2026)
import ordem as ordem_comum  # noqa: E402  (D-247: pontos por jogo, 26/12/2026)
from datas import data_ogol  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, LIGA_PLAYOFF, OGOL_COM_JOGOS, RAIZ, SERIE_A1, SO_LIGA,  # noqa: E402
                     SO_TABELA_LIGA, TEMPORADAS, TRES_FASES, ano_fim, ano_inicio, nome_oficial, rsssf_nome, rsssf_url,
                     wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "smr-1.md"
TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS)}
SLUG = "smr-1"
# PE-T1 (Guilherme, 24/12/2026): a hora do pacote é a local (San Marino). O ogol dá a hora no horário de Brasília: vai para
# o fuso da liga pelo fuso.hora_local. Nos jogos sem hora, o ogol mostra a meia-noite do dia seguinte na Europa Central ou
# em Lisboa, no horário de Brasília (19:00, 20:00, 21:00 ou 22:00, conforme os horários de verão): esses ficam sem hora.
BRASILIA = ZoneInfo("America/Sao_Paulo")
MEIA_NOITE_OGOL: set = set()   # códigos do ogol com a meia-noite no lugar da hora
OUTRO_DIA: dict[str, dict] = defaultdict(dict)   # temporada -> {código do ogol: aviso}, a hora local noutro dia


def meia_noite_ogol(data: str, hora: str) -> bool:
    d = date.fromisoformat(data[:10]) + timedelta(days=1)
    for z in ("Europe/Paris", "Europe/Madrid", "Europe/Lisbon"):
        b = datetime(d.year, d.month, d.day, tzinfo=ZoneInfo(z)).astimezone(BRASILIA)
        if (b.date().isoformat(), b.strftime("%H:%M")) == (data[:10], hora[:5]):
            return True
    return False


def hora_ogol(t: str, oid: str, data: str | None, hora: str | None) -> str | None:
    """A hora do ogol (Brasília) na hora local da liga; None sem data, sem hora ou com a meia-noite dos jogos sem hora."""
    if not hora or not data:
        return None
    try:
        date.fromisoformat(data[:10])
    except ValueError:
        return None
    if meia_noite_ogol(data, hora):
        MEIA_NOITE_OGOL.add(oid)
        return None
    local = fuso.hora_local(data, hora, "ogol", SLUG)
    if fuso.mudou_dia(data, hora, "ogol", SLUG):   # (não é a hora de um jogo do dia: fica sem hora, com o aviso)
        OUTRO_DIA[t][oid] = (f"hora do ogol noutro dia (ogol:{oid}, {data}): {hora} em Brasília é {local} do dia seguinte "
                             f"na hora local; o jogo fica sem hora")
        return None
    return local


def outro_dia(t: str, tab: dict) -> list[str]:
    """Os avisos da hora local noutro dia, dos jogos da temporada que estão no pacote."""
    ids = {i[5:] for x in tab["partidas"] if x["temporada"] == t for i in (x["fonte_id"] or "").split("|")
           if i.startswith("ogol:")}
    return [a for i, a in sorted(OUTRO_DIA.get(t, {}).items()) if i in ids]


def hora_texto(tab: dict) -> str:
    """O parágrafo da hora no relatório (PE-T1)."""
    ids = [i[5:] for x in tab["partidas"] for i in (x["fonte_id"] or "").split("|") if i.startswith("ogol:")]
    n_meia = sum(1 for i in ids if i in MEIA_NOITE_OGOL)
    outro = sum(len(outro_dia(t, tab)) for t in sorted(OUTRO_DIA))
    return (f"**Hora:** a hora local de San Marino (PE-T1), em {sum(1 for x in tab['partidas'] if x['hora'])} jogos: a "
            f"do ogol, que vem no horário de Brasília, passada para o fuso da liga (`coleta/comum-europa/fuso.py`)."
            + (f" {n_meia} jogos do ogol sem hora (o ogol mostra a meia-noite do dia seguinte na Europa Central) ficam sem "
               f"hora." if n_meia else "")
            + (f" Jogos com a hora local noutro dia, que ficam sem hora (nas ocorrências da temporada): {outro}." if outro else " Nenhum jogo muda de dia com a conversão."))

COMPETICAO = {
    "slug": "smr-1", "nome": "Campeonato Samarinês", "nome_curto": "Samarinês", "tipo": "liga", "nivel": 1,
    "pais": "SMR", "pais_nome": "San Marino", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Samarinês", "menu_painel": "San Marino · 1ª divisão",
    "do_painel": "do Campeonato Samarinês", "o_painel": "o Campeonato Samarinês",
    "observacao": "O Campionato Sammarinese di Calcio, a liga da federação de San Marino (FSGC), desde 1985/86 (a lista de "
                  "campeões da RSSSF): outono-primavera, com o título decidido num play-off de 1986/87 a 2021/22 (a Serie A1 "
                  "até 1995/96; os dois grupos, com jogos entre eles, de 1996/97 a 2017/18) e pela liga desde 2022/23.",
}

# ------------------------------------------------------------------ correções e textos (cada uma com a fonte)
# temporada interrompida: o que houve, para o formato da edição
INTERROMPIDA_TEXTO = {
    "2019/20": ("interrompida pela covid-19 na 2ª fase (as últimas rodadas e a 3ª fase, o play-off, foram canceladas); o "
                "Tre Fiori, 1º do grupo 1 da 2ª fase, declarado campeão"),
}
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO = {
    "2019/20": ("campeão declarado: a temporada foi abandonada pela covid-19 e o Tre Fiori, 1º do grupo 1 da 2ª fase, "
                "declarado campeão (RSSSF, sanmchamp.html: \"declared champions of abandoned season\"; sanm2020.html, a "
                "tabela do grupo Q1 \"at abandonment\"); a RSSSF não dá vice"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1999/00", "Juvenes"): ("fusão: o SS Juvenes e o GS Dogana se fundiram em 2000 no AC Juvenes/Dogana (artigo \"AC "
                             "Juvenes/Dogana\" da Wikipédia; a RSSSF dá o Juvenes/Dogana desde 2000/01); fica separado pela "
                             "exceção à identidade 1 (Guilherme, 23/12/2026)"),
    ("1999/00", "Dogana"): ("fusão: o GS Dogana e o SS Juvenes se fundiram em 2000 no AC Juvenes/Dogana (artigo \"AC "
                            "Juvenes/Dogana\" da Wikipédia; a RSSSF dá o Juvenes/Dogana desde 2000/01); fica separado pela "
                            "exceção à identidade 1 (Guilherme, 23/12/2026)"),
}
# divergência entre as fontes que fica explicada na edição
DIVERGENCIAS: dict[str, str] = {
    "1987/88": ("a final: 3-3 e 3-2 nos pênaltis na página da temporada da RSSSF (sanm88.html), que fica; a lista de "
                "campeões (sanmchamp.html) dá 6-5 nos pênaltis"),
}
# o play-off do 2º lugar e da vaga europeia (2022/23 a 2025/26; fora do escopo, como no mlt-1): o vice do pacote continua o
# 2º da liga, e o vencedor do play-off fica na observação da edição (PE-44, decisão do Guilherme, 24/12/2026): temporada ->
# texto, com a fonte
PLAYOFF_2O_LUGAR: dict[str, str] = {
    "2022/23": ("vice: o 2º da liga (Cosmos), pela decisão do Guilherme (24/12/2026, PE-44); o play-off do 2º lugar e da "
                "vaga europeia (fora do escopo, como no mlt-1) foi da La Fiorita, 2-1 no Cosmos na final de 20/05/2023, e "
                "por isso a lista de campeões da RSSSF dá a La Fiorita como 2ª (RSSSF, sanm2023.html: \"Second Place "
                "Match\"; sanmchamp.html)"),
    "2023/24": ("vice: o 2º da liga (La Fiorita), pela decisão do Guilherme (24/12/2026, PE-44); o play-off do 2º lugar e "
                "da vaga europeia (fora do escopo, como no mlt-1) foi do Tre Penne, 3-2 no Murata na prorrogação, na final "
                "de 18/05/2024, e por isso a lista de campeões da RSSSF dá o Tre Penne como 2º (RSSSF, sanm2024.html: "
                "\"Second Place Match\"; sanmchamp.html; a Wikipédia também dá o Tre Penne como vencedor do play-off)"),
    "2024/25": ("vice: o 2º da liga (La Fiorita), pela decisão do Guilherme (24/12/2026, PE-44); o play-off do 2º lugar e "
                "da vaga europeia (fora do escopo, como no mlt-1) também foi da La Fiorita, 1-0 no Tre Fiori na final de "
                "17/05/2025 (RSSSF, sanm2025.html: \"Second Place Match\"; a lista de campeões e a Wikipédia dão o mesmo)"),
    "2025/26": ("vice: o 2º da liga (Virtus), pela decisão do Guilherme (24/12/2026, PE-44); o play-off do 2º lugar e da "
                "vaga europeia (fora do escopo, como no mlt-1) também foi do Virtus, 2-1 na La Fiorita na final de "
                "16/05/2026 (RSSSF, sanm2026.html: \"Second Place Match\"; a lista de campeões dá o mesmo)"),
}
SEM_TRADUCAO: list[tuple] = []

# a trava "pontos fora de ordem" (testar_carga.py; parecer de 26/12/2026): os casos legítimos
EXCECOES_ORDEM = {
    ("2018/19", "fase:Segunda fase"): ("a ordem de cada grupo é a da tabela da 2ª fase, que começa do zero; a coluna pontos "
                                       "é a da temporada toda (1ª e 2ª fases)"),
    ("2019/20", "fase:Segunda fase"): ("a ordem de cada grupo é a da tabela da 2ª fase no abandono (covid-19), que começa do "
                                       "zero; a coluna pontos é a da temporada toda (1ª e 2ª fases)"),
}
ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Fase de grupos": 0, "Primeira fase": 0, "Segunda fase": 1,
               "Fase preliminar": 2, "Eliminatória": 3, "Quartas de final": 3, "Semifinal do 5º ao 8º lugar": 4,
               "Disputa do 7º lugar": 5, "Disputa do 5º lugar": 6, "Semifinal": 7, "Disputa do 3º lugar": 8, "Final": 9}
LIGAS = ("Liga", "Fase regular", "Fase de grupos", "Primeira fase", "Segunda fase")


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


def pontos(t: str) -> tuple:
    """2 pontos por vitória até 1994/95; 3 desde 1995/96 (RSSSF, sanm96.html: Cosmos 10-3-5 = 33)."""
    return (2, 1, 0) if ano_inicio(t) <= 1994 else (3, 1, 0)


def ex(c: str | None) -> str | None:
    return clubes.exibicao(c) if c else None


# ------------------------------------------------------------------ fontes
def texto_rsssf(arq: Path) -> str:
    b = arq.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", errors="replace")
    t = re.sub(r"(?is)<br\s*/?>", "\n", t)
    return html.unescape(re.sub(r"<[^>]+>", "", t))


def campeoes_rsssf() -> dict[str, tuple[str, str | None, str]]:
    """A lista de campeões (sanmchamp.html): temporada -> (campeão, vice, a linha)."""
    res = {}
    for l in texto_rsssf(DADOS / "rsssf" / "sanmchamp.html").split("\n"):
        m = re.match(r"^(\d{4}/\d{2})\s+(\S.*?\S)\s{2,}(?:\d+-\d+\s+)?(\S.*?\S)?\s*(\[.*\])?\s*$", l)
        if m:
            vice = m.group(3) if m.group(3) and not m.group(3).startswith("[") else None
            res[m.group(1)] = (m.group(2), vice, l.strip())
    return res


def ler_rs(t: str) -> dict:
    d = rsssf_smr.ler(texto_rsssf(DADOS / "rsssf" / f"{rsssf_nome(t)}.html"), ano_inicio(t))
    for j in d["jogos"]:
        j["cm"], j["cv"] = clubes.esd(j["m"], t), clubes.esd(j["v"], t)
        if j["cm"] is None or j["cv"] is None:
            raise SystemExit(f"{t}: nome da RSSSF sem cadastro: {j['m']} x {j['v']} (linha {j['linha']})")
    for tb in d["tabelas"]:
        for x in tb["linhas"]:
            x["clube"] = clubes.esd(x["nome"], t)
    return d


# D-228: as contas da regra do intervalo de datas, para o relatório
N_D228: Counter = Counter()


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def texto_wiki(t: str) -> str:
    return "\n".join(x.read_text(encoding="utf-8") for x in sorted((DADOS / "wikipedia").glob(f"{wiki_titulo(t)}*.wiki")))


def ident_wiki(alvo: str | None, nome: str, t: str) -> str | None:
    c = clubes.link(alvo, nome, t) if alvo else None
    return c or clubes.esd(nome or "", t)


def _limpa_celula(bloco: str) -> str:
    bloco = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
    for me in reversed(list(re.finditer(r"\{\{\s*(?:efn|refn)\s*\|", bloco, flags=re.I))):
        bloco = bloco[:me.start()] + bloco[_fecha(bloco, me.start()):]
    return re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", bloco, flags=re.I)


def _wiki_jogo_po(a: str, b: str, placar: str, resto: str, t: str) -> dict | None:
    """Um jogo do play-off da Wikipédia: os dois links e o placar (com os pênaltis e a prorrogação)."""
    ma = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", a)
    mb = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", b)
    mp = re.search(r"(\d+)\s*[–-]\s*(\d+)", placar)
    if not (ma and mb and mp):
        return None
    cm = ident_wiki(ma.group(1), ma.group(2) or ma.group(1), t)
    cv = ident_wiki(mb.group(1), mb.group(2) or mb.group(1), t)
    tudo = placar + " " + resto
    pen = re.search(r"(?i)(?:pso\|\s*|\()\s*(\d+)\s*[–-]\s*(\d+)\s*(?:\)|\}\}|pen)", tudo)
    return {"m": cm, "v": cv, "gm": int(mp.group(1)), "gv": int(mp.group(2)),
            "pen": (int(pen.group(1)), int(pen.group(2))) if pen and placar.count("–") + placar.count("-") > 1 or
            (pen and re.search(r"(?i)pso|pen", tudo)) else None,
            "aet": bool(re.search(r"(?i)aet|a\.e\.t|extra time", tudo)), "data": None, "estadio": None, "cidade": None,
            "arbitro": None}


MESES_EN = {m: i for i, m in enumerate("January February March April May June July August September October November "
                                       "December".split(), 1)}


def _fbox(corpo: str, t: str) -> dict | None:
    """Ficha "football box": os times, o placar, os pênaltis, a data, o estádio e o árbitro."""
    p = {}
    for k, v in re.findall(r"\|\s*(\w+)\s*=\s*((?:[^|{}\[\]]|\{\{[^{}]*\}\}|\[\[[^\]]*\]\])*)", corpo):
        p[k.strip()] = v.strip()
    j = _wiki_jogo_po(p.get("team1", ""), p.get("team2", ""), p.get("score", ""), "", t)
    if j is None:
        return None
    if p.get("penaltyscore") or p.get("penalties"):
        mp = re.search(r"(\d+)\s*[–-]\s*(\d+)", p.get("penaltyscore") or p.get("penalties"))
        j["pen"] = (int(mp.group(1)), int(mp.group(2))) if mp else j["pen"]
    j["aet"] = j["aet"] or (p.get("aet") or "").lower() in ("yes", "y")
    d = p.get("date", "")
    m = re.search(r"(?i)start date\|\s*(\d{4})\|(\d{1,2})\|(\d{1,2})", d)
    if m:
        j["data"] = f"{int(m.group(1)):04d}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    else:
        m = re.search(r"(\d{1,2})\s+([A-Z][a-z]+)\s+(\d{4})", d)
        if m and m.group(2) in MESES_EN:
            j["data"] = f"{m.group(3)}-{MESES_EN[m.group(2)]:02d}-{int(m.group(1)):02d}"
    est = p.get("stadium", "")
    if est:
        partes = [limpar(x) for x in re.split(r",\s*", est) if limpar(x)]
        j["estadio"] = partes[0] if partes else None
        j["cidade"] = partes[1] if len(partes) > 1 else None
    j["arbitro"] = re.sub(r"\s*\(.*?\)\s*$", "", limpar(p.get("referee", ""))) or None
    return j


def ler_wiki(t: str) -> dict:
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", texto_wiki(t), flags=re.I)   # ({{nowrap|[[...]]}}: 2023/24)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident_wiki(m.group(1) if m else None, x["nome"], t)
            if x["clube"] is None:
                raise SystemExit(f"{t}: clube da tabela da Wikipédia sem cadastro: {x['nome_wiki']}")
            for k in ("vitorias", "empates", "derrotas"):
                x[k] = x[k] or 0
        tbs.append(tb)
    cod_tb = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    matrizes = []
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", txt, flags=re.I):
        bloco = txt[mm.start():_fecha(txt, mm.start())]
        notas = {(a, b): limpar(v) for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n|]*)", bloco)}
        limpo = _limpa_celula(re.sub(r"\|\s*match_[^_|=\s]+_[^_|=\s]+_note\s*=[^\n|]*", "", bloco))
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = {a: (b.strip(), (n or b).strip()) for a, b, n in
                 re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", bloco)}
        jogos = []
        for (a, b), pl in g["jogos"].items():
            ca = ident_wiki(*alvos[a], t) if a in alvos else cod_tb.get(a)
            cb = ident_wiki(*alvos[b], t) if b in alvos else cod_tb.get(b)
            if ca is None or cb is None:
                raise SystemExit(f"{t}: código da matriz sem clube: {a} x {b}")
            for gm, gv in pl:
                jogos.append({"m": ca, "v": cb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm,
                              "gv": gv, "nota": notas.get((a, b))})
        matrizes.append({"jogos": jogos, "inicio": mm.start()})
    # play-off: as listas ("*[[A]] 3-0 [[B]]"), os modelos OneLegResult e as fichas football box
    i_po = re.search(r"(?im)^==+\s*(championship\s+)?play.?offs?\b|^==+\s*(second phase|play–offs?|final stage)\b", txt)
    po = []
    if i_po:
        resto = txt[i_po.start():]
        for l in resto.split("\n"):
            mb = re.match(r"^\*\s*(\[\[[^\]]+\]\])\s*(\d+\s*[-–]\s*\d+)\s*(\[\[[^\]]+\]\])(.*)$", l.strip())
            if mb:
                j = _wiki_jogo_po(mb.group(1), mb.group(3), mb.group(2), mb.group(4), t)
                if j:
                    j["forma"] = "lista"
                    po.append(j)
        for mo in re.finditer(r"\{\{\s*OneLegResult\s*\|", resto, flags=re.I):
            corpo = resto[mo.end():_fecha(resto, mo.start()) - 2]
            partes = re.split(r"\|(?![^\[]*\]\])(?![^{]*\}\})", corpo)
            if len(partes) >= 4:
                j = _wiki_jogo_po(partes[0], partes[3], partes[2], "|".join(partes[2:]), t)
                if j:
                    j["forma"] = "OneLegResult"
                    po.append(j)
        for mf in re.finditer(r"\{\{\s*football ?box\s*\|", resto, flags=re.I):
            j = _fbox(resto[mf.end():_fecha(resto, mf.start()) - 2], t)
            if j:
                j["forma"] = "football box"
                po.append(j)
    # o resumo (OneLegResult) que repete a ficha do mesmo jogo (2018/19: a final nos dois): fica a ficha
    fichas = {(frozenset((j["m"], j["v"])), (j["gm"], j["gv"]) if j["m"] <= j["v"] else (j["gv"], j["gm"]))
              for j in po if j["forma"] == "football box"}
    po = [j for j in po if j["forma"] == "football box" or
          (frozenset((j["m"], j["v"])), (j["gm"], j["gv"]) if j["m"] <= j["v"] else (j["gv"], j["gm"])) not in fichas]
    return {"tbs": tbs, "matrizes": matrizes, "po": po, "texto": txt}


def carregar_ogol(t: str) -> list[dict]:
    arq = DADOS / "ogol" / f"smr1_{t.replace('/', '-')}.json"
    if t not in OGOL_COM_JOGOS or not arq.exists():
        return []
    res = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        cm, cv = clubes.ogol(o["mandante_id"], t), clubes.ogol(o["visitante_id"], t)
        if cm is None or cv is None:
            raise SystemExit(f"{t}: código do ogol sem cadastro: {o['mandante_id']} {o['mandante']} x {o['visitante_id']} "
                             f"{o['visitante']}")
        data = data_ogol(o["data"], ano_inicio(t))
        res.append({"id": o["id"], "data": data, "hora": hora_ogol(t, str(o["id"]), data, o["hora"]), "m": cm, "v": cv,
                    "nm": o["mandante"], "nv": o["visitante"], "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "resultado": o["resultado"], "fase": o["fase"], "rodada": o["rodada"]})
    return res


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts (o jogo decidido nos pênaltis conta como empate)."""
    t = defaultdict(lambda: [0] * 7)
    for j in jogos:
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1
            x[4] += gp_t
            x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += pts[k - 1]
    return t


def ordenar(tab, ajuste, criterio, jogos, pts) -> list[str]:
    def p(c):
        return tab[c][6] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, _ = tab[c]
        return (-(gp - gc), -gp)
    if criterio != "confronto":
        return sorted(sorted(tab), key=lambda c: (-p(c), *geral(c)))
    grupos = defaultdict(list)
    for c in sorted(tab):
        grupos[p(c)].append(c)
    res = []
    for pt in sorted(grupos, reverse=True):
        g = grupos[pt]
        if len(g) > 1:
            mini = calcular([j for j in jogos if j["m"] in g and j["v"] in g], pts)
            g.sort(key=lambda c: (-mini[c][6], -(mini[c][4] - mini[c][5]), *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"], x["empates"], x["derrotas"]
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0)]


def pub_rs(x: dict) -> list[int]:
    return [x["j"], x["v"], x["e"], x["d"], x["gp"], x["gc"], x["pts"]]


# ------------------------------------------------------------------ autores dos gols (RSSSF)
def _gols_lado(txt: str) -> list[tuple] | None:
    """ "Marco de Luigi 45, 66, Nicola Albani 90+" -> [(jogador, minuto, acréscimo, tipo)]; "38' S.Bianchi" também."""
    res, atual = [], None
    for tok in [x.strip() for x in txt.split(",") if x.strip()]:
        m = re.fullmatch(r"(?:(.*?\D)\s*)?(\d{1,3})(?:\+(\d{1,2})?)?\s*(pen|p|og)?\.?", tok)
        m2 = re.fullmatch(r"(\d{1,3})'\s*(\S.*)", tok)
        if m2:
            atual = m2.group(2).strip()
            mi, ac, tipo = int(m2.group(1)), None, "normal"
        elif m:
            if m.group(1):
                atual = m.group(1).strip()
            if atual is None:
                return None
            mi = int(m.group(2))
            ac = int(m.group(3)) if m.group(3) else None
            tipo = {"pen": "penalti", "p": "penalti", "og": "contra"}.get((m.group(4) or "").lower(), "normal")
        else:
            return None
        nome = atual
        if re.fullmatch(r"(?i)own goal|og|o\.g\.", nome or ""):
            nome, tipo = None, "contra"
        if mi > 130:
            return None
        res.append((nome, mi, ac, tipo))
    return res


def autores_rs(r: dict, gm: int, gv: int) -> tuple | None:
    """Os autores do colchete da RSSSF, quando a conta fecha com o placar: (gols do mandante, gols do visitante)."""
    txt = r.get("gols_txt")
    if not txt or r.get("awd") or gm is None:
        return None
    corpo = re.sub(r"\s+", " ", txt.strip())
    corpo = corpo[1:corpo.rfind("]")] if "]" in corpo else corpo[1:]
    if re.search(r"(?i)missing|unknown|award|\?|att\b", corpo):
        return None
    lados = [x.strip() for x in corpo.split(";")]
    if len(lados) == 1:
        if gm and gv:
            return None
        lados = [lados[0], ""] if gm else ["", lados[0]]
    if len(lados) != 2:
        return None
    res = [_gols_lado(x) if x else [] for x in lados]
    if any(x is None for x in res) or (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return tuple(res)


# ------------------------------------------------------------------ fases
def fase_po(t: str, rot: str | None) -> tuple[str, str | None]:
    """A fase do jogo do play-off pelo título da rodada da RSSSF: (fase, rótulo da rodada da eliminação dupla)."""
    r = (rot or "").lower()
    if r == "final":
        return "Final", None
    if t == "1986/87":
        return "Semifinal", None
    if t in TRES_FASES + LIGA_PLAYOFF:
        for k, f in (("semifinals 5-8", "Semifinal do 5º ao 8º lugar"), ("seventh place", "Disputa do 7º lugar"),
                     ("fifth place", "Disputa do 5º lugar"), ("third place", "Disputa do 3º lugar"),
                     ("quarter", "Quartas de final"), ("semi", "Semifinal"), ("round 1", "Fase preliminar")):
            if r.startswith(k):
                return f, None
        raise SystemExit(f"{t}: rodada do play-off sem fase: {rot}")
    return "Eliminatória", rot


ORDINAL = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7}


def rodada_elim(rotulos: list[str]) -> dict[str, tuple[int, str]]:
    """A rodada da eliminação dupla (1, 2, ...) e o texto: "First Round" = 1; "Round 3" = 3; a semifinal e a final
    preliminar (o jogo dos que perderam uma vez) vêm depois da última rodada numerada."""
    res, n = {}, 0
    for r in rotulos:
        rl = r.lower()
        m = re.match(r"(\w+) round", rl)
        m2 = re.match(r"round (\d+)", rl)
        if m and m.group(1) in ORDINAL:
            k = ORDINAL[m.group(1)]
        elif m2:
            k = int(m2.group(1))
        else:
            k = n + 1
        n = max(n, k)
        txt = (f"{k}ª rodada da eliminação dupla" if (m and m.group(1) in ORDINAL) or m2 else
               "semifinal da eliminação dupla (a última rodada antes da final)" if rl.startswith("semi") else
               "final preliminar da eliminação dupla (a última rodada antes da final)" if rl.startswith("preliminary") else
               f"{rl} da eliminação dupla")
        res[r] = (k, txt)
    return res


# ------------------------------------------------------------------ temporada
def montar_etapas(t: str, W: dict, R: dict, ocorr: list[str]) -> list[dict]:
    """As fases de liga, com as tabelas publicadas de cada grupo (Wikipédia e RSSSF)."""
    # as tabelas da RSSSF (a última de cada fase e grupo: as páginas repetem as tabelas antes e depois das rodadas)
    rs = {}
    for tb in R["tabelas"]:
        if tb["tipo"] in ("final", "abandono") and tb["modo"] == "liga":
            k = (tb["fase"], tb["grupo"])
            if k in rs and [pub_rs(x) for x in rs[k]["linhas"]] != [pub_rs(x) for x in tb["linhas"]]:
                ocorr.append(f"a RSSSF dá duas tabelas diferentes para a fase{' (grupo ' + str(k[1]) + ')' if k[1] else ''}: "
                             "fica a do fim da página (depois das rodadas); "
                             + "; ".join(f"{x['clube']} {pub_rs(x)} e {pub_rs(y)}" for x, y in zip(rs[k]["linhas"], tb["linhas"])
                                         if pub_rs(x) != pub_rs(y)))
            rs[k] = tb
    tbs = [tb for tb in W["tbs"]]
    if t in GRUPOS:
        defs = [("Fase de grupos", 1, ["A", "B"])]
    elif t in TRES_FASES:
        defs = [("Primeira fase", 1, ["A", "B"]), ("Segunda fase", 2, ["Q1", "Q2"])]
    else:
        defs = [("Liga" if t in SO_LIGA else "Fase regular", 1, [None])]
    etapas = []
    k_w = 0
    for fase, nf, grupos in defs:
        e = {"fase": fase, "nf": nf, "grupos": {}, "tw": {}, "tr": {}, "jogos": [], "sem_jogos": t in SO_TABELA_LIGA}
        for g in grupos:
            tr = rs.get((nf, g))
            # a tabela da Wikipédia do grupo: pelo nome da seção ("Group A", "Group 1") ou pela ordem do artigo
            tw = None
            if k_w < len(tbs):
                tw = tbs[k_w]
                k_w += 1
            if tr and tw and {x["clube"] for x in tr["linhas"]} != {x["clube"] for x in tw["times"]}:
                outra = next((tb for tb in tbs if {x["clube"] for x in tr["linhas"]} == {x["clube"] for x in tb["times"]}), None)
                if outra is None:
                    raise SystemExit(f"{t} {fase} {g}: tabelas da Wikipédia e da RSSSF com clubes diferentes")
                tw = outra
            base = tw["times"] if tw else tr["linhas"]
            # a ordem da RSSSF quando ela difere da Wikipédia e mostra o confronto direto dos empatados (o colchete "[2 2 0 0
            # 6-2 6]" ou "[1-0]" na linha): o regulamento desempata pelo confronto direto
            if tw and tr and [x["clube"] for x in tw["times"]] != [x["clube"] for x in tr["linhas"]]:
                dif_c = {a for a, b in zip([x["clube"] for x in tw["times"]], [x["clube"] for x in tr["linhas"]]) if a != b}
                if all("[" in x["resto"] for x in tr["linhas"] if x["clube"] in dif_c):
                    base = tr["linhas"]
                    ocorr.append(f"{fase}{' (grupo ' + g + ')' if g else ''}: a ordem é a da RSSSF, que mostra o confronto "
                                 f"direto dos empatados (a da Wikipédia troca {', '.join(sorted(dif_c))})")
            e["grupos"][g] = [x["clube"] for x in base]
            e["tw"][g] = tw
            e["tr"][g] = tr
        etapas.append(e)
    return etapas


def grupo_de(e: dict, m: str, v: str) -> str | None:
    for g, cs in e["grupos"].items():
        if m in cs and v in cs:
            return g
    return None


def dist(jogos: list[dict], e: dict, cs, pts) -> int:
    """Distância dos clubes `cs` às tabelas publicadas da fase (Wikipédia e RSSSF): soma das diferenças de J V E D GP GC."""
    c_ = calcular(jogos, pts)
    tot = 0
    for g in e["grupos"]:
        for linhas, f in ((e["tw"][g]["times"] if e["tw"][g] else [], lambda x: pub_wiki(x, pts)),
                          (e["tr"][g]["linhas"] if e["tr"][g] else [], pub_rs)):
            for x in linhas:
                if x["clube"] in cs:
                    p = f(x)
                    tot += sum(abs(c_[x["clube"]][q] - p[q]) for q in range(6))
    return tot


FONTE_TXT = {"wiki": "a matriz da Wikipédia", "rs": "a RSSSF", "ogol": "o ogol"}
FONTE_DE = {"wiki": "da matriz da Wikipédia", "rs": "da RSSSF", "ogol": "do ogol"}
FONTE_NOME = {"wiki": "matriz da Wikipédia", "rs": "RSSSF", "ogol": "ogol"}


def jogos_liga(t: str, e: dict, idx: int, W: dict, R: dict, O: list[dict], pts, ocorr: list[str], nomes) -> None:
    """Os jogos da fase de liga `e`: a base é a fonte completa (o número de jogos das tabelas publicadas) que fecha melhor
    com as tabelas (no empate, a RSSSF, depois o ogol, depois a matriz); as outras dão a data, a hora e a rodada, conferem o
    placar e completam os jogos que faltam na base."""
    cs = {c for g in e["grupos"].values() for c in g}
    mz = []
    if W["matrizes"]:   # (2018/19: uma matriz por fase)
        mz = (W["matrizes"][idx]["jogos"] if idx < len(W["matrizes"]) else []) if t in TRES_FASES else W["matrizes"][0]["jogos"]
    rs = [j for j in R["jogos"] if j["modo"] == "liga" and j["fase"] == e["nf"] and j["esp"] not in ("abd", "n/p")]
    og_fases = {"Primeira fase": {"A", "B"}, "Segunda fase": {"1", "2"}}.get(e["fase"])
    if og_fases:   # 2018/19 e 2019/20: "A" e "B" na 1ª fase, "1" e "2" na 2ª
        og = [o for o in O if o["fase"] in og_fases]
    else:   # a rodada ("R12") ou o grupo ("A", "B": 2012/13)
        og = [o for o in O if o["rodada"] is not None or o["fase"] in ("A", "B")]
    sem_placar_og = [o for o in og if o["gm"] is None and o["resultado"] != "DA"]
    og = [o for o in og if o["gm"] is not None or o["resultado"] == "DA"]
    # o par que se enfrenta uma vez na fase (o turno único e os jogos entre grupos): a chave é o par sem o mando (uma fonte
    # pode dar o mando ao contrário da outra), e o mando é o da base
    unico = e["fase"] != "Fase de grupos" and all(
        max((pub_wiki(x, pts)[0] for x in e["tw"][g]["times"]) if e["tw"][g] else
            (x["j"] for x in (e["tr"][g]["linhas"] if e["tr"][g] else [])), default=0) <= len(cs_g) - 1
        for g, cs_g in e["grupos"].items())

    def chave(m, v):
        entre_grupos = len(e["grupos"]) > 1 and grupo_de(e, m, v) is None
        return tuple(sorted((m, v))) if unico or entre_grupos else (m, v)
    listas = {}
    for fonte, lista in (("wiki", mz), ("rs", rs), ("ogol", og)):
        res = []
        for x in lista:
            m, v = (x["cm"], x["cv"]) if fonte == "rs" else (x["m"], x["v"])
            if not ({m, v} <= cs):
                if fonte == "ogol":
                    continue
                raise SystemExit(f"{t} {e['fase']}: jogo de clube fora das tabelas ({fonte}): {m} x {v}")
            res.append(dict(x, m=m, v=v, mv=(m, v), **({"nm": x["m"], "nv": x["v"]} if fonte == "rs" else {})))
        if res:
            listas[fonte] = res
    if not listas:
        raise SystemExit(f"{t} {e['fase']}: nenhuma fonte tem os jogos")
    # os jogos esperados: pelas tabelas publicadas (a maior das duas: em 2007/08 a da Wikipédia dá 17 jogos ao San
    # Giovanni, e a da RSSSF, 20)
    n_esp = max(sum(pub_wiki(x, pts)[0] for g in e["grupos"] for x in (e["tw"][g]["times"] if e["tw"][g] else [])) // 2,
                sum(x["j"] for g in e["grupos"] for x in (e["tr"][g]["linhas"] if e["tr"][g] else [])) // 2)
    prio = {"rs": 0, "ogol": 1, "wiki": 2}
    nota_fit = {f: dist([x for x in l if x["gm"] is not None], e, cs, pts) for f, l in listas.items()}
    completas = [f for f, l in listas.items() if len(l) == n_esp]
    base = min(completas or listas, key=lambda f: (0 if completas else -len(listas[f]), nota_fit[f], prio[f]))
    e["base"] = base
    e["fit"] = {f: (len(l), nota_fit[f]) for f, l in listas.items()}
    # a base, par a par (o par repetido na base com o par invertido faltando: o mando da outra fonte)
    pares: dict[tuple, dict] = {}
    dup = []
    for x in listas[base]:
        k = chave(x["m"], x["v"])
        if k in pares:
            dup.append(x)
            continue
        pares[k] = {base: x}
    for x in dup:
        inv = chave(x["v"], x["m"])
        k = chave(x["m"], x["v"])
        # outra fonte com o mesmo par duas vezes, no mesmo mando (2012/13: Tre Penne 2-0 San Giovanni em 20/10 e em 29/03,
        # na RSSSF e no ogol): ficam os dois jogos como a base dá
        repete = [f for f, l in listas.items() if f != base and sum(1 for y in l if (y["m"], y["v"]) == (x["m"], x["v"])) > 1]
        outra = [f for f, l in listas.items() if f != base and any((y["m"], y["v"]) == (x["v"], x["m"]) for y in l)]
        if inv in pares or repete or not outra:
            pares[k + ("2",)] = {base: dict(x, repetido=repete or ["—"])}
            ocorr.append(f"{x['m']} x {x['v']}: o par aparece duas vezes na {FONTE_NOME[base]} da {e['fase'].lower()}, com o "
                         f"mesmo mando; ficam os dois jogos"
                         + (f" ({' e '.join(FONTE_TXT[f] for f in repete)} também os {'dá' if len(repete) == 1 else 'dão'} assim)"
                            if repete else " (nenhuma outra fonte dá o par invertido)"))
            continue
        xi = dict(x, m=x["v"], v=x["m"], mv=(x["v"], x["m"]), gm=x["gv"], gv=x["gm"], mando_inv=outra)
        pares[inv] = {base: xi}
        ocorr.append(f"{x['m']} {x['gm']}-{x['gv']} {x['v']}: o par aparece duas vezes na {FONTE_NOME[base]} e falta o "
                     f"par invertido; fica {xi['m']} {xi['gm']}-{xi['gv']} {xi['v']}, o mando "
                     f"{' e '.join(FONTE_DE[f] for f in outra)}")
    # as outras fontes: pelo par
    sobras = defaultdict(list)
    for f, l in listas.items():
        if f == base:
            continue
        usados = set()
        for x in l:
            k = chave(x["m"], x["v"])
            if k in pares and f in pares[k] and k + ("2",) in pares:
                k = k + ("2",)
            if k in pares and f not in pares[k] and k not in usados:
                pares[k][f] = x
                usados.add(k)
            else:
                sobras[f].append(x)
        # o mesmo jogo com o mando ao contrário (o par invertido da base com o placar invertido): a data e a hora dele
        for x in list(sobras[f]):
            k = chave(x["v"], x["m"])
            if k in pares and f not in pares[k] and base in pares[k] and                     (pares[k][base]["gm"], pares[k][base]["gv"]) == (x["gv"], x["gm"]):
                pares[k][f] = x
                sobras[f].remove(x)
    # jogos que faltam na base: das outras fontes (a de melhor conferência primeiro), até o número das tabelas
    faltam = n_esp - len(pares)
    entrou = []
    for f in sorted(sobras, key=lambda f: (nota_fit[f], prio[f])):
        for x in sobras[f]:
            k = chave(x["m"], x["v"])
            if faltam <= 0 or k in pares:
                continue
            pares[k] = {f: x}
            entrou.append((f, x))
            faltam -= 1
    for f in sorted(sobras):
        fora = [x for x in sobras[f] if not any(x is y for _, y in entrou)]
        if fora:
            ocorr.append(f"{e['fase']}: {len(fora)} {'jogo' if len(fora) == 1 else 'jogos'} {FONTE_DE[f]} sem par na base ({FONTE_NOME[base]}), fora (mando ou par trocado: "
                         + ", ".join(f"{x['m']} {x['gm']}-{x['gv']} {x['v']}" for x in fora[:6])
                         + (", ..." if len(fora) > 6 else "") + ")")
    if entrou:
        ocorr.append(f"{e['fase']}: {len(entrou)} jogos que a {FONTE_NOME[base]} não tem entram por outra fonte: "
                     + ", ".join(f"{x['m']} {x['gm']}-{x['gv']} {x['v']} ({FONTE_NOME[f]})" for f, x in entrou))
    for k, fx in sorted(pares.items()):
        b0 = next(iter(fx.values())) if base not in fx else fx[base]
        bf = base if base in fx else next(iter(fx))
        m, v = b0["mv"]
        for f, x in list(fx.items()):   # o placar das outras fontes no mando da base
            if x["mv"] != (m, v):
                fx[f] = dict(x, gm=x["gv"], gv=x["gm"], invertido=True)
        inv = sorted(f for f, x in fx.items() if x.get("invertido"))
        j = {"m": m, "v": v, "fase": e["fase"], "grupo": grupo_de(e, m, v), "rodada": None, "data": None, "hora": None,
             "gm": b0["gm"], "gv": b0["gv"], "especial": None, "pen": None, "aet": False, "obs": [], "campo": None,
             "fontes": fx, "base": bf, "autores": None, "estadio": None, "cidade": None, "arbitro": None, "fonte_id": None}
        if bf != base:
            j["obs"].append(f"jogo que {FONTE_TXT[base]} não tem: placar {FONTE_DE[bf]}")
        if b0.get("mando_inv"):
            j["obs"].append(f"{FONTE_TXT[base]} dá o outro jogo do par duas vezes com o mesmo mando; fica o mando "
                            f"{' e '.join(FONTE_DE[f] for f in b0['mando_inv'])}")
        if b0.get("repetido"):
            j["obs"].append(f"{FONTE_TXT[base]} dá este par duas vezes com o mesmo mando"
                            + (f", como {' e '.join(FONTE_TXT[f] for f in b0['repetido'])}" if b0["repetido"] != ["—"] else ""))
        if inv:
            j["obs"].append(f"{' e '.join(FONTE_TXT[f] for f in inv)} {'dá' if len(inv) == 1 else 'dão'} o mando ao "
                            f"contrário")
            j["mando_dif"] = inv
        if "ogol" in fx:
            o = fx["ogol"]
            j["data"], j["hora"], j["rodada"], j["fonte_id"] = o["data"], o["hora"], o["rodada"], f"ogol:{o['id']}"
            nomes[o["m"]][f"ogol:{o['nm']}"].add(t)
            nomes[o["v"]][f"ogol:{o['nv']}"].add(t)
        if "rs" in fx:
            r = fx["rs"]
            mr = re.match(r"(?i)(?:round|roudn)\s+(\d+)|(\d+)\.\s*giornata", r["rodada_rs"] or "")
            j["rodada"] = j["rodada"] or (int(mr.group(1) or mr.group(2)) if mr else None)
            if j["data"] is None:
                j["data"] = r["data"]
            elif r["data"] and r["data"] != j["data"]:
                j["data_rs"] = r["data"]
            nomes[r["cm"]][f"rsssf:{r['nm']}"].add(t)
            nomes[r["cv"]][f"rsssf:{r['nv']}"].add(t)
            if r["awd"]:
                j["especial"] = "awd"
                j["gm"], j["gv"] = r["gm"], r["gv"]
                j["obs"].append("resultado decidido fora de campo (RSSSF: \"" + re.sub(r"\s+", " ", r["nota"]).strip() + "\")")
            elif r["nota"] and re.search(r"(?i)correct", r["nota"]):
                j["obs"].append("RSSSF: \"" + r["nota"] + "\"")
        if "wiki" in fx:
            w = fx["wiki"]
            nomes[w["m"]][f"wikipedia:{w['nm']}"].add(t)
            nomes[w["v"]][f"wikipedia:{w['nv']}"].add(t)
            if w.get("nota"):
                j["nota_wiki"] = w["nota"]
                wo = fora_de_campo.ler(w["nota"])   # (item 4 do parecer de 26/12/2026: "awarded to Tre Fiori 3-0")
                if wo and wo["tipo"] == "awd" and j["especial"] != "awd":
                    j["especial"] = "awd"
                    venc = j["m"] if (j["gm"] or 0) > (j["gv"] or 0) else j["v"] if (j["gv"] or 0) > (j["gm"] or 0) else None
                    j["obs"].append(fora_de_campo.observacao(wo, "nota da matriz da Wikipédia", ex(venc) if venc else None))
        if j["gm"] is None:   # "DA" no ogol (W.O., sem placar): o placar da RSSSF ou da matriz
            alt = fx.get("rs") or fx.get("wiki")
            if alt is None:
                raise SystemExit(f"{t}: W.O. do ogol sem placar em outra fonte: {m} x {v}")
            j["gm"], j["gv"] = alt["gm"], alt["gv"]
            j["especial"] = "awd"
            j["obs"].append("no ogol, \"DA\" (W.O.), sem placar")
        e["jogos"].append(j)
    # ---- placar diferente entre as fontes: fica o que fecha melhor com as tabelas (no empate, o da base, depois o das mais
    # fontes)
    trocas = []
    for j in e["jogos"]:
        pl = {f: (x["gm"], x["gv"]) for f, x in j["fontes"].items() if x["gm"] is not None}
        if j["especial"] == "awd":
            j["difs"] = {f: p for f, p in pl.items() if p != (j["gm"], j["gv"])} and pl
            continue
        cand = sorted(set(pl.values()))
        if len(cand) <= 1:
            continue
        atual = (j["gm"], j["gv"])
        melhor = []
        for c_ in cand:
            j["gm"], j["gv"] = c_
            melhor.append((dist(e["jogos"], e, {j["m"], j["v"]}, pts), 0 if c_ == atual else 1,
                           -sum(1 for p in pl.values() if p == c_), c_))
        melhor.sort()
        j["gm"], j["gv"] = melhor[0][3]
        if melhor[0][3] != atual:
            trocas.append((j, atual))
        j["difs"] = pl
    # trava (do isr-1): as trocas só ficam se a fase inteira fecha melhor com as tabelas
    if trocas:
        d_novo = dist(e["jogos"], e, cs, pts)
        for j, atual in trocas:
            j["_novo"] = (j["gm"], j["gv"])
            j["gm"], j["gv"] = atual
        d_base = dist(e["jogos"], e, cs, pts)
        if d_novo < d_base:
            for j, atual in trocas:
                j["gm"], j["gv"] = j["_novo"]
                j["trocado"] = atual
        else:
            ocorr.append(f"{e['fase']}: as trocas de placar pelas outras fontes não melhoram a conferência da fase "
                         f"inteira: ficam os placares da base")
    n_dif = Counter()
    linhas_dif = []
    for j in e["jogos"]:
        if j.get("difs"):
            iguais = [FONTE_DE[f] for f, p in sorted(j["difs"].items()) if p == (j["gm"], j["gv"])]
            outras = [f"{FONTE_TXT[f]} {p[0]}-{p[1]}" for f, p in sorted(j["difs"].items()) if p != (j["gm"], j["gv"])]
            if outras:
                txt = (f"placar {' e '.join(iguais) or FONTE_DE[j['base']]}"
                       + (", que fecha melhor com as tabelas" if j.get("trocado") else "") + f"; {', '.join(outras)}")
                j["obs"].append(txt)
                for f, p in j["difs"].items():
                    if p != (j["gm"], j["gv"]):
                        n_dif[f] += 1
                linhas_dif.append((bool(j.get("trocado")),
                                   f"{j['m']} x {j['v']} ({j['data'] or 'sem data'}): fica {j['gm']}-{j['gv']} ({txt})"))
        if j["grupo"] is None and len(e["grupos"]) > 1:
            j["obs"].append("jogo entre clubes de grupos diferentes (intergirone): conta na tabela dos dois grupos")
    # (muitos placares diferentes: só as trocas, uma a uma; o resto vai no resumo e na observação de cada jogo)
    ocorr.extend(txt for troca, txt in linhas_dif if troca or len(linhas_dif) <= 20)
    txt_fit = "; ".join(f"{FONTE_NOME[f]} {n} jogos, distância {d}" for f, (n, d) in sorted(e["fit"].items(),
                                                                                         key=lambda x: prio[x[0]]))
    ocorr.append(f"{e['fase']}: base {FONTE_NOME[base]} ({len(e['jogos'])} jogos para {n_esp} das tabelas; cada fonte "
                 f"sozinha contra as tabelas publicadas: {txt_fit})"
                 + (f"; placares diferentes da base: " + ", ".join(f"{FONTE_NOME[f]} {n}" for f, n in sorted(n_dif.items()))
                    if n_dif else ""))
    n_inv = Counter(f for j in e["jogos"] for f in j.get("mando_dif", []))
    if n_inv:
        ocorr.append(f"{e['fase']}: mando ao contrário da base ({FONTE_NOME[base]}) em "
                     + ", ".join(f"{n} {'jogo' if n == 1 else 'jogos'} d{'o' if f == 'ogol' else 'a'} {FONTE_NOME[f]}" for f, n in sorted(n_inv.items()))
                     + " (fica o da base)")
    if sem_placar_og:
        n_anu = Counter(o["resultado"] for o in sem_placar_og)
        ocorr.append(f"{e['fase']}: jogos do ogol sem placar, fora do pacote (não jogados): "
                     + ", ".join(f"{n} \"{k}\"" for k, n in sorted(n_anu.items())))


def jogos_playoff(t: str, W: dict, R: dict, O: list[dict], ocorr: list[str], nomes) -> list[dict]:
    """Os jogos do play-off do título (RSSSF), com a data e a hora do ogol e a ficha da Wikipédia."""
    if t in SO_LIGA:
        return []
    rs = [j for j in R["jogos"] if j["modo"] == "playoff" and j["esp"] not in ("abd", "n/p")]
    rot_el = rodada_elim(list(dict.fromkeys(j["rodada_rs"] for j in rs if fase_po(t, j["rodada_rs"])[0] == "Eliminatória")))
    og = [o for o in O if o["rodada"] is None and o["fase"] not in ("A", "B", "1", "2") and o["gm"] is not None]
    usados_og, usados_w = set(), set()
    res = []
    for r in rs:
        fase, rot = fase_po(t, r["rodada_rs"])
        j = {"m": r["cm"], "v": r["cv"], "fase": fase, "grupo": None, "rodada": None, "data": r["data"], "hora": None,
             "gm": r["gm"], "gv": r["gv"], "especial": "awd" if r["awd"] else None, "pen": None, "aet": r["aet"], "obs": [],
             "campo": None, "fontes": {"rs": r}, "base": "rs", "autores": None, "estadio": None, "cidade": None,
             "arbitro": None, "fonte_id": None}
        if rot:
            j["rodada"], txt = rot_el[rot]
            j["obs"].append(txt)
        if r["perna"]:
            j["obs"].append(f"{'jogo de ida' if r['perna'] == 1 else 'jogo de volta'}")
        if r["pen"]:
            a, b, quem = r["pen"]
            if quem and clubes.esd(quem, t) == j["v"]:
                a, b = b, a
            j["pen"] = (a, b)
        nomes[j["m"]][f"rsssf:{r['m']}"].add(t)
        nomes[j["v"]][f"rsssf:{r['v']}"].add(t)
        # o ogol: o mesmo par, no mesmo mando, com o mesmo placar
        # o ogol: o mesmo par com o mesmo placar (no mesmo mando ou ao contrário); placar diferente fica fora (2021/22: as
        # duas semifinais Tre Penne x Tre Fiori com outros placares, as duas em 22/05)
        cand = [o for o in og if o["id"] not in usados_og and (((o["m"], o["v"]) == (j["m"], j["v"]) and
                                                              (o["gm"], o["gv"]) == (j["gm"], j["gv"])) or
                                                             ((o["m"], o["v"]) == (j["v"], j["m"]) and
                                                              (o["gv"], o["gm"]) == (j["gm"], j["gv"])))]
        sem_par = [o for o in og if o["id"] not in usados_og and (o["m"], o["v"]) == (j["m"], j["v"])]
        if not cand and sem_par and j["fase"] != "Eliminatória":
            o = sem_par[0]
            j["obs"].append(f"o ogol dá {o['gm']}-{o['gv']} em {o['data']} (outro placar; fica a RSSSF, com a data dela)")
            ocorr.append(f"{j['fase']}: {j['m']} x {j['v']}: RSSSF {j['gm']}-{j['gv']} ({j['data']}), ogol {o['gm']}-{o['gv']} "
                         f"({o['data']}); fica a RSSSF")
            usados_og.add(o["id"])
        if cand:
            o = cand[0]
            usados_og.add(o["id"])
            j["fontes"]["ogol"] = o
            invertido_og = (o["m"], o["v"]) != (j["m"], j["v"])
            if invertido_og and j["data"] and o["data"] != j["data"]:
                # o ogol com o mando ao contrário e outra data: ficam a data da RSSSF e o jogo sem hora (2021/22: as duas
                # semifinais Tre Penne x Tre Fiori no mesmo dia no ogol)
                j["obs"].append(f"o ogol dá a data {o['data']} (fica a da RSSSF)")
                j["fonte_id"] = f"ogol:{o['id']}"
            else:
                if j["data"] and o["data"] != j["data"]:
                    j["data_rs"] = j["data"]
                j["data"], j["hora"], j["fonte_id"] = o["data"], o["hora"], f"ogol:{o['id']}"
            if invertido_og:
                j["obs"].append(f"o ogol dá o mando ao contrário ({o['nm']} {o['gm']}-{o['gv']} {o['nv']})")
                ocorr.append(f"{j['fase']}: {j['m']} x {j['v']}: o ogol dá o mando ao contrário (fica a RSSSF)")
            elif (o["gm"], o["gv"]) != (j["gm"], j["gv"]):
                j["obs"].append(f"o ogol dá {o['gm']}-{o['gv']}")
                ocorr.append(f"{j['fase']}: {j['m']} x {j['v']}: RSSSF {j['gm']}-{j['gv']}, ogol {o['gm']}-{o['gv']} (fica a RSSSF)")
            nomes[o["m"]][f"ogol:{o['nm']}"].add(t)
            nomes[o["v"]][f"ogol:{o['nv']}"].add(t)
        # a Wikipédia: o mesmo par (no mesmo mando ou invertido)
        cw = [k for k, w in enumerate(W["po"]) if k not in usados_w and {w["m"], w["v"]} == {j["m"], j["v"]}]
        def _igual(w):   # o placar da Wikipédia no mando da RSSSF
            return ((w["gm"], w["gv"]) if (w["m"], w["v"]) == (j["m"], j["v"]) else (w["gv"], w["gm"])) == (j["gm"], j["gv"])
        cw = sorted(cw, key=lambda k: (not _igual(W["po"][k]), (W["po"][k]["m"], W["po"][k]["v"]) != (j["m"], j["v"]),
                                       W["po"][k]["forma"] != "football box", k))
        if cw:
            k = cw[0]
            usados_w.add(k)
            w = W["po"][k]
            j["fontes"]["wiki"] = w
            gw = (w["gm"], w["gv"]) if (w["m"], w["v"]) == (j["m"], j["v"]) else (w["gv"], w["gm"])
            if gw != (j["gm"], j["gv"]):
                j["obs"].append(f"a Wikipédia dá {gw[0]}-{gw[1]}")
                ocorr.append(f"{j['fase']}: {j['m']} x {j['v']}: RSSSF {j['gm']}-{j['gv']}, Wikipédia {gw[0]}-{gw[1]} "
                             f"(fica a RSSSF)")
            if (w["m"], w["v"]) != (j["m"], j["v"]):
                j["mando_w"] = True
            if w["forma"] == "football box":
                if not j["data"] and w["data"]:
                    j["data"] = w["data"]
                    j["data_wiki"] = True
                j["estadio"], j["cidade"], j["arbitro"] = w["estadio"], w["cidade"], w["arbitro"]
            if w["pen"] and not j["pen"] and j["gm"] == j["gv"]:
                j["pen"] = w["pen"] if (w["m"], w["v"]) == (j["m"], j["v"]) else (w["pen"][1], w["pen"][0])
                j["obs"].append("os pênaltis pela Wikipédia (a RSSSF não os dá)")
            elif w["pen"] and j["pen"]:
                pw = w["pen"] if (w["m"], w["v"]) == (j["m"], j["v"]) else (w["pen"][1], w["pen"][0])
                if pw != j["pen"]:
                    ocorr.append(f"{j['fase']}: {j['m']} x {j['v']}: pênaltis {j['pen'][0]}-{j['pen'][1]} na RSSSF e "
                                 f"{pw[0]}-{pw[1]} na Wikipédia (fica a RSSSF)")
        if j["especial"] == "awd":
            j["obs"].append("resultado decidido fora de campo (RSSSF: \"" + r["nota"] + "\")")
        if j["gm"] == j["gv"] and not j["pen"] and fase != "Eliminatória" or (j["gm"] == j["gv"] and not j["pen"]):
            nota = r["nota"] or ""
            if re.search(r"(?i)qualified on better|better record|better regular", nota) or                     (t in LIGA_PLAYOFF and r["perna"] is None and not j["aet"]):
                j["obs"].append("empate, sem prorrogação nem pênaltis: passou o mais bem colocado na fase regular (RSSSF: "
                                "\"qualified on better record regular stage\"; Wikipédia: \"When a match ends in a draw, the "
                                "team with the better regular season position advances\")")
            elif r["perna"] is None:
                j["sem_venc"] = True
        if j["aet"]:
            j["obs"].append("prorrogação")
        if j["pen"]:
            j["obs"].append(f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis")
        res.append(j)
    n_po_og = len(og)
    if n_po_og and n_po_og != len(usados_og):
        ocorr.append(f"play-off: {n_po_og - len(usados_og)} {'jogo' if n_po_og - len(usados_og) == 1 else 'jogos'} do ogol sem par na RSSSF: "
                     + ", ".join(f"{o['m']} x {o['v']} {o['gm']}-{o['gv']} ({o['fase']})" for o in og if o["id"] not in usados_og))
    sobra_w = [w for k, w in enumerate(W["po"]) if k not in usados_w]
    if sobra_w and t not in SO_LIGA:
        ocorr.append(f"play-off: {len(sobra_w)} {'jogo' if len(sobra_w) == 1 else 'jogos'} da Wikipédia sem par na RSSSF: "
                     + ", ".join(f"{w['m']} x {w['v']} {w['gm']}-{w['gv']}" for w in sobra_w[:6]))
    if res:
        n_w = sum(1 for j in res if "wiki" in j["fontes"])
        n_o = sum(1 for j in res if "ogol" in j["fontes"])
        ocorr.append(f"play-off: {len(res)} jogos da RSSSF; {n_w} conferidos com a Wikipédia"
                     + (f", {n_o} com o ogol (data e hora)" if n_o else ""))
    return res


# ------------------------------------------------------------------ artilheiros (ajuste de 25/12/2026)
# O artilheiro da temporada pelo voto das fontes (PE-T2: duas fontes de sites diferentes que concordam valem contra uma;
# o artigo da temporada e a lista da liga na mesma Wikipédia contam como um site só): a Wikipédia em inglês (a ficha e a
# tabela "Top scorers" do artigo da temporada, e a tabela "Top scorers" do artigo da liga, "Campionato Sammarinese di
# Calcio"), a Wikipédia em italiano (o "miglior marcatore" da ficha e a "Classifica marcatori" do artigo da temporada, em
# data/coleta/smr-1/wikipedia-it/), a RSSSF (a linha "Topscorer" de 1990/91, 1997/98, 1998/99 e 2004/05 e a lista
# "GOALSCORERS" de 2003/04), as estatísticas de cada edição do ogol (desde 2019/20: antes ele não tem os autores dos gols) e
# a lista do transfermarkt (desde 2013/14). Cada fonte dá o seu topo; o voto e a leitura do ogol e do transfermarkt estão em
# coleta/and-1/artilheiros_fontes.py. O clube tem de ser um da classificação da temporada.
sys.path.append(str(AQUI.parent / "and-1"))
from artilheiros_fontes import DOIS_CLUBES, ler_ogol, ler_tm, mesmo, tabela_da_secao, topo as topo_lista, votar  # noqa: E402

# a mesma pessoa com outra grafia numa fonte (fica a do artigo dele na Wikipédia em inglês)
ARTILHEIROS_APELIDOS = {
    "Davide Vanucci": "Damiano Vannucci",   # (RSSSF, sanm98.html: o Vannucci do Virtus, 21 gols, como na lista da liga)
}
FLAG = r"\{\{(?:flagicon|#invoke:flag\|icon|flag|bandiera)\|[^{}]*\}\}"


def _limpo(s: str) -> str:
    s = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", s, flags=re.S | re.I)
    return s.replace("'''", "").replace("''", "")


def _nome_jog(s: str) -> str:
    """"[[Roberto Gatti (footballer, born 1975)|Roberto Gatti]]" -> "Roberto Gatti"; "[[Klauss (footballer)]]" -> "Klauss"."""
    s = _limpo(s).strip()
    lk = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", s)
    nome = (lk.group(2) or lk.group(1)) if lk else re.sub(r"\{\{[^{}]*\}\}|<[^>]+>", "", s)
    return re.sub(r"\s*\([^)]*\)\s*$", "", html.unescape(nome)).strip(" *;:")


def clube_art(txt: str | None, t: str) -> str | None:
    """O clube de uma célula ou nome de fonte: o link da Wikipédia, o nome do cadastro, o nome sem o ano ("La Fiorita
    1967", no transfermarkt), sem o "FC" do fim ("Tre Fiori FC") ou sem o "Calcio" do modelo italiano ("{{Calcio Cosmos}}")."""
    if not txt:
        return None
    txt = _limpo(txt)
    lk = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt)
    if lk:
        c = clubes.link(lk.group(1).strip(), (lk.group(2) or lk.group(1)).strip(), t)
        if c:
            return c
        txt = lk.group(2) or lk.group(1)
    txt = re.sub(r"^\{\{\s*Calcio\s+([^{}|]+)\}\}$", r"\1", txt.strip())
    txt = re.sub(r"\{\{[^{}]*\}\}|<[^>]+>", "", txt).strip(" ()'")
    for n in (txt, re.sub(r"\s+\d{4}$", "", txt), re.sub(r"\s+F\.?C\.?$", "", txt)):
        c = clubes.esd(n, t) if n else None
        if c:
            return c
    return None


def _linhas_tabela(tabela: str) -> list[tuple[str, str | None, int]]:
    """As linhas de uma tabela de artilheiros da Wikipédia (Posição, Jogador, Clube, Gols, em qualquer forma: células em
    linhas próprias, separadas por "||" ou por " | " na mesma linha, a posição como cabeçalho "!"): [(jogador, célula do
    clube, gols)]; o jogador sem os gols (rowspan dos empatados) fica com os da linha de cima."""
    res, gols_ant = [], None
    for bloco in re.split(r"\n\|-[^\n]*", tabela)[1:]:
        b = _limpo(bloco)
        mf = re.search(FLAG + r"\s*(\[\[[^\]]+\]\]|[^|\n{}]+)", b, flags=re.I)
        if not mf:
            continue
        jog = _nome_jog(mf.group(1))
        resto = b[mf.end():]
        # as células depois do jogador: a 1ª é o clube, a última com um número é a dos gols
        cels = [re.sub(r"^\s*(?:style=\"[^\"]*\"|align=\"?\w+\"?|rowspan=\"?\d+\"?)\s*\|", "", c).strip()
                for c in re.split(r"\n\s*[|!]|\|\||\s\|\s", resto)]
        cels = [c for c in cels if c and not c.startswith("}") and
                not re.fullmatch(r"(?:style|align|rowspan|colspan|bgcolor)\s*=\s*\"?[^\"|]*\"?", c)]
        clube = cels[0] if cels and not re.fullmatch(r"\d+(?:\s*\(\d+\))?", cels[0]) else None
        nums = [int(re.match(r"\d+", c).group(0)) for c in cels if re.fullmatch(r"\d{1,2}(?:\s*\(\d+\))?", c)]
        gols = nums[-1] if nums else gols_ant
        if gols is None or not jog:
            continue
        gols_ant = gols
        res.append((jog, clube, gols))
    return res


def _ficha(txt: str, campo: str) -> list[tuple[str, str | None, int]]:
    """A ficha: "top_goalscorer = [[Cristian Rubén Menin]] (12)", "Alberto Cannini<br />Denis Iencinella<br />(17 goals)",
    "miglior marcatore = '''Campionato'''<br />{{Bandiera|SMR}} [[Denis Iencinella]] (17)<br />... '''Play-off'''...": os
    jogadores com os gols (só os do campeonato, antes do "Play-off")."""
    m = re.search(rf"(?im)^\|\s*{campo}\s*=(.*)$", txt)
    if not m:
        return []
    v = re.split(r"(?i)'''\s*play-?off", re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", m.group(1), flags=re.S | re.I))[0]
    v = v.replace("'''", "").replace("''", "")
    partes = [x for x in re.split(r"<br\s*/?>", v) if re.sub(r"\{\{[^{}]*\}\}", "", x).strip()]
    res, sem = [], []
    for x in partes:
        x = re.sub(r"\{\{small\|([^{}]*)\}\}", r"\1", x)
        g = re.search(r"\(\s*(\d+)(?:\s*goals?)?\s*\)", x)
        nome = _nome_jog(re.sub(r"\(\s*\d+[^)]*\)", "", re.sub(FLAG, "", x, flags=re.I)))
        if nome.lower() in ("campionato", "play-off", "playoff"):
            nome = ""
        if g:
            for n in sem:   # ("Alberto Cannini<br />Denis Iencinella<br />(17 goals)": os gols valem para os de cima)
                res.append((n, None, int(g.group(1))))
            sem = []
            if nome:
                res.append((nome, None, int(g.group(1))))
        elif nome:
            sem.append(nome)
    return res


def _com_clube(ficha: list[tuple], tab: list[tuple]) -> list[tuple]:
    """Os primeiros da ficha (sem o artilheiro das finais, "Enrico Cibelli (3)" em 2011/12), com o clube da tabela."""
    return [(n, next((c for n2, c, _ in tab if mesmo(n, n2, ARTILHEIROS_APELIDOS)), None), g)
            for n, _, g in topo_lista(ficha)]


def wiki_en_temporada(t: str) -> list[tuple[str, list[tuple]]]:
    arq = DADOS / "wikipedia" / f"{wiki_titulo(t)}.wiki"
    if not arq.exists():
        return []
    txt = arq.read_text(encoding="utf-8")
    tb = tabela_da_secao(txt, r"top (?:goal)?scorers?")
    tab = _linhas_tabela(tb) if tb else []
    fonte = f"Wikipédia ({wiki_titulo(t)})"
    res = []
    fi = _ficha(txt, r"top_?goal_?scorer")
    if fi:
        res.append((fonte + " ficha", _com_clube(fi, tab)))
    if tab:
        res.append((fonte + " tabela Top scorers", topo_lista(tab)))
    return res


def lista_en() -> dict[str, list[tuple]]:
    """A tabela "Top scorers" do artigo "Campionato Sammarinese di Calcio": temporada -> [(jogador, célula do clube,
    gols)], com os empatados de uma célula (separados por <br />) casados um a um com os clubes."""
    txt = (DADOS / "wikipedia" / "Campionato Sammarinese di Calcio.wiki").read_text(encoding="utf-8")
    tb = tabela_da_secao(txt, r"top scorers") or ""
    res: dict[str, list] = {}
    for bloco in re.split(r"\n\|-[^\n]*", tb)[1:]:
        m = re.search(r"\[\[(\d{4})[–-](\d{2})\s+Campionato[^\]]*\]\]'*", bloco)
        if not m:
            continue
        t = f"{m.group(1)}/{m.group(2)}"
        b = re.sub(r"\n\|\}.*$", "", _limpo(bloco[m.end():]), flags=re.S)   # (a última linha vem com o fim da tabela)
        cels = [c.strip() for c in re.split(r"\n\||\|\|", b) if c.strip()]
        cels = [re.sub(r"^(?:align=\"?\w+\"?|bgcolor=\w+|style=\"[^\"]*\")\s*\|", "", c).strip() for c in cels]
        if len(cels) < 3:
            continue
        jogs = [x for x in re.split(r"<br\s*/?>", cels[0]) if re.sub(FLAG, "", x, flags=re.I).strip()]
        cls = [x for x in re.split(r"<br\s*/?>", cels[1]) if x.strip()]
        g = re.search(r"\d+", cels[-1])
        if not g:
            continue
        for k, j in enumerate(jogs):
            res.setdefault(t, []).append((_nome_jog(re.sub(FLAG, "", j, flags=re.I)),
                                          cls[k] if k < len(cls) else None, int(g.group(0))))
    return res


def it_arquivo(t: str) -> Path:
    a = int(t[:4])
    nome = f"Campionato sammarinese di calcio {a}-{a + 1}" if a < 2012 else f"Campionato Sammarinese {a}-{a + 1}"
    return DADOS / "wikipedia-it" / f"{nome}.wiki"


def wiki_it_temporada(t: str) -> list[tuple[str, list[tuple]]]:
    """O artigo da temporada na Wikipédia em italiano: o "miglior marcatore" da ficha e a "Classifica marcatori" (o modelo
    {{Classifica marcatori|reti=..|nome=..|squadra=..}} ou, em 2007/08, a lista "; 12 goal" / "* jogador ''(clube)''" dos
    dois grupos)."""
    arq = it_arquivo(t)
    if not arq.exists():
        return []
    txt = arq.read_text(encoding="utf-8")
    fonte = f"Wikipédia (it) ({arq.stem})"
    tab = []
    m = re.search(r"(?im)^==+\s*classifica marcatori[^=\n]*==+", txt)
    if m:
        prox = re.search(r"(?m)^==\s*[^=]", txt[m.end():])
        sec = txt[m.end():m.end() + prox.start()] if prox else txt[m.end():]
        for x in re.finditer(r"\{\{Classifica marcatori\|((?:\{\{[^{}]*\}\}|[^{}])*)\}\}", sec):
            campos = dict(re.findall(r"(\w+)\s*=\s*((?:\{\{[^{}]*\}\}|\[\[[^\]]*\]\]|[^|])*)", x.group(1)))
            if campos.get("reti", "").strip().isdigit() and campos.get("nome"):
                tab.append((_nome_jog(campos["nome"]), campos.get("squadra"), int(campos["reti"])))
        gols = None
        for ln in sec.split("\n"):   # (2007/08)
            mg = re.match(r"^;\s*(\d+)\s*goal", ln.strip())
            if mg:
                gols = int(mg.group(1))
                continue
            mj = re.match(r"^\*\s*(.*?)\s*''\((.*)\)''", ln.strip())
            if mj and gols:
                tab.append((_nome_jog(re.sub(FLAG, "", mj.group(1), flags=re.I)), mj.group(2), gols))
    res = []
    fi = _ficha(txt, r"miglior marcatore")
    if fi:
        res.append((fonte + " ficha", _com_clube(fi, tab)))
    if tab:
        res.append((fonte + " Classifica marcatori", topo_lista(tab)))
    return res


def rsssf_artilheiro(t: str) -> list[tuple]:
    """"Topscorer: Stefano De Luigi (Faetano) 13" (1990/91); "Topscorer:" e, embaixo, "Davide Vanucci (Virtus)   21"
    (1997/98) ou "Gualtieri [Pennarossa]  21" (1998/99, um por grupo); "Topscorers:" e "19 Matteo Pazzaglia   Montevito"
    (2004/05: fica a lista da temporada inteira, não a da "regular season"); "GOALSCORERS (Regular season):" e "Damiano
    Vannucci           Virtus         15(3)" (2003/04)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return []
    linhas = texto_rsssf(arq).split("\n")
    listas = []
    for i, l in enumerate(linhas):
        m = re.match(r"(?i)^\s*(topscorers?|goalscorers)\b\s*(\(regular season\))?\s*:\s*(.*)$", l)
        if not m:
            continue
        lista = [m.group(3)] if m.group(3).strip() else []
        k = i + 1
        while k < len(linhas) and len(lista) < 12:
            x = linhas[k]
            if re.match(r"(?i)^\s*(girone|cup|serie|championship|topscorer|goalscorer|nb\b)", x):
                break
            if not x.strip() and lista and k + 1 < len(linhas) and not linhas[k + 1].strip():
                break
            if x.strip():
                lista.append(x)
            k += 1
        lidos = []
        for x in lista:
            x = x.strip()
            a = re.match(r"^(\d+)\s+(\S.*?)\s{2,}(\S.*)$", x)                                  # 19 Matteo Pazzaglia   Montevito
            b = re.match(r"^(\S.*?)\s*[(\[]([^)\]]+)[)\]]\s*-?\s*(\d+)$", x)                  # De Luigi (Faetano) 13
            c = re.match(r"^(\S.*?)\s{2,}(\S.*?)\s{2,}(\d+)(?:\(\d+\))?(?:\s*\[.*\])?$", x)   # Vannucci  Virtus  15(3)
            if a:
                lidos.append((a.group(2), a.group(3).strip(), int(a.group(1))))
            elif b:
                lidos.append((b.group(1), b.group(2), int(b.group(3))))
            elif c:
                lidos.append((c.group(1), c.group(2), int(c.group(3))))
        listas.append((bool(m.group(2)), lidos))
    # (a lista da temporada inteira vale mais que a da fase regular; as de cada grupo, de 1998/99, juntas)
    inteiras = [x for regular, lst in listas if not regular for x in lst]
    return topo_lista(inteiras or [x for _, lst in listas for x in lst])


def artilheiros(tab: dict, ocorr: dict) -> list[dict]:
    en_l = lista_en()
    da_liga = defaultdict(set)
    for x in tab["classificacao_final"]:
        da_liga[x["temporada"]].add(x["clube"])
    res = []
    for t in TEMPORADAS:
        fontes = []
        for f, lst in wiki_en_temporada(t):
            fontes.append({"site": "wiki-en", "fonte": f, "artilheiros": lst})
        fontes.append({"site": "wiki-en", "fonte": "Wikipédia (Campionato Sammarinese di Calcio, Top scorers)",
                       "artilheiros": en_l.get(t, [])})
        for f, lst in wiki_it_temporada(t):
            fontes.append({"site": "wiki-it", "fonte": f, "artilheiros": lst})
        fontes.append({"site": "rsssf", "fonte": f"RSSSF ({rsssf_nome(t)}.html, Topscorer)", "artilheiros": rsssf_artilheiro(t)})
        arq_og = next(iter(sorted((DADOS / "ogol" / "artilheiros").glob(f"artilheiros_{t.replace('/', '-')}_*.html"))),
                      Path("-"))
        fontes.append({"site": "ogol", "fonte": "ogol (estatísticas da edição)", "artilheiros": topo_lista(ler_ogol(arq_og))})
        fontes.append({"site": "tm", "fonte": "transfermarkt (torschuetzenliste)",
                       "artilheiros": topo_lista(ler_tm(DADOS / "transfermarkt" / f"tm_{t.replace('/', '-')}.html"))})
        fontes = [f for f in fontes if f["artilheiros"]]
        for f in fontes:   # (o nome da mesma pessoa com outra grafia)
            f["artilheiros"] = [(ARTILHEIROS_APELIDOS.get(j, j), c, g) for j, c, g in f["artilheiros"]]
        escolhidos, oc = votar(fontes, ARTILHEIROS_APELIDOS)
        ocorr[t].extend(oc)
        cs = da_liga.get(t, set())
        for x in escolhidos:
            # o nome: o da 1ª fonte (na ordem acima) que traz o jogador; o clube: o que mais sites dão a ele (com
            # qualquer número de gols), entre os da classificação da temporada; no empate, o da 1ª fonte
            mesmos = [(f["site"], a) for f in fontes for a in f["artilheiros"]
                      if mesmo(a[0], x["jogador"], ARTILHEIROS_APELIDOS)]
            nome = mesmos[0][1][0] if mesmos else x["jogador"]
            por_site: dict[str, set] = {}   # (um voto por site: o artigo e a lista da liga na mesma Wikipédia contam um só)
            for site, a in mesmos:
                c = clube_art(a[1], t)
                if c and clubes.exibicao(c) in cs:
                    por_site.setdefault(c, set()).add(site)
            votos = Counter({k: len(v) for k, v in por_site.items()})
            c = votos.most_common(1)[0][0] if votos else None
            outros = {clubes.exibicao(k) for k in votos} - ({clubes.exibicao(c)} if c else set())
            if len(votos) > 1 and votos.most_common(2)[0][1] == votos.most_common(2)[1][1]:
                ocorr[t].append(f"artilheiro {nome}: as fontes de sites diferentes dão clubes diferentes em igual número "
                                f"({', '.join(sorted(clubes.exibicao(k) for k in votos))}); fica {clubes.exibicao(c)}")
            elif outros:
                ocorr[t].append(f"artilheiro {nome}: clube {clubes.exibicao(c)} (outras fontes: {', '.join(sorted(outros))})")
            if c is None:
                ocorr[t].append(f"artilheiro {nome}: sem o clube (nenhuma fonte dá um clube da temporada)")
            if len(nome.split()) == 1:
                ocorr[t].append(f"artilheiro {nome}: a fonte dá só o sobrenome ({', '.join(x['fontes'])})")
            if t == "1998/99":
                ocorr[t].append("artilheiro: a RSSSF dá o de cada grupo (Gualtieri, Pennarossa, 21 gols, no grupo A; Renzi, "
                                "Tre Penne, 22, no B); fica o de mais gols")
            dois = next((v for (a_, j_), v in DOIS_CLUBES.items() if a_ == arq_og.name and mesmo(j_, nome)), None)
            if dois:
                ocorr[t].append(f"artilheiro {nome}: jogou por dois clubes na temporada (ogol: {', '.join(dois)}); fica "
                                f"{clubes.exibicao(c) if c else '(nenhum)'}, o clube que as fontes dão")
            res.append({"temporada": t, "jogador": nome, "clube": clubes.exibicao(c) if c else None, "gols": x["gols"],
                        "fonte": " + ".join(x["fontes"])})
    return res


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}
    dados = {}
    for t in TEMPORADAS:
        dados[t] = (ler_wiki(t), ler_rs(t), carregar_ogol(t))
    # clubes da 1ª divisão de cada temporada (a Serie A1 até 1995/96; todos depois): as tabelas da fase de liga
    clubes_de = {}
    etapas_de = {}
    for t in TEMPORADAS:
        W, R, O = dados[t]
        etapas_de[t] = montar_etapas(t, W, R, ocorr[t])
        clubes_de[t] = {c for e in etapas_de[t] for g in e["grupos"].values() for c in g}

    for t in TEMPORADAS:
        W, R, O = dados[t]
        pts = pontos(t)
        etapas = etapas_de[t]
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        for k, e in enumerate(etapas):
            if not e["sem_jogos"]:
                jogos_liga(t, e, k, W, R, O, pts, ocorr[t], nomes)
        po = jogos_playoff(t, W, R, O, ocorr[t], nomes)
        liga_js = [j for e in etapas for j in e["jogos"]]
        # o 1985/86 da RSSSF (só a 1ª rodada, com a data)
        # ---- autores dos gols (RSSSF), quando a conta fecha com o placar
        for j in liga_js + po:
            r = j["fontes"].get("rs")
            if r and (r["gm"], r["gv"]) == (j["gm"], j["gv"]) and not j["especial"] and not r.get("invertido"):
                j["autores"] = autores_rs(r, j["gm"], j["gv"])
        # ---- tabelas publicadas x jogos
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        notas_tb: dict[str, str] = {}
        publicados_liga: dict[str, list[int]] = {}   # os jogos não fecham com as duas tabelas, que concordam entre si
        for e in etapas:
            calc = calcular(e["jogos"], pts)
            for g in e["grupos"]:
                rot = f" (grupo {g})" if g else ""
                tw, tr = e["tw"][g], e["tr"][g]
                if tw:
                    for x in tw["times"]:
                        nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                        if x["ajuste"]:
                            ajuste[x["clube"]] = x["ajuste"]
                        if x["nota"] or x["hth"]:
                            try:
                                tr_ = notas_wiki.traduzir(x["nota"] or x["hth"])
                            except KeyError as k:
                                SEM_TRADUCAO.append((t, str(k)))
                                tr_ = None
                            if tr_:
                                notas_tb.setdefault(x["clube"], tr_)
                if tr:
                    for x in tr["linhas"]:
                        nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
                        if x["ajuste"] and x["clube"] not in ajuste:
                            ajuste[x["clube"]] = x["ajuste"]
                erros = {}
                for fonte, url, linhas, f_pub in (("Wikipédia", url_wiki(t), tw["times"] if tw else [],
                                                   lambda x: pub_wiki(x, pts)),
                                                  ("RSSSF", rsssf_url(t), tr["linhas"] if tr else [], pub_rs)):
                    if not linhas:
                        continue
                    erro = []
                    for pos_, x in enumerate(linhas, 1):
                        pub = f_pub(x)
                        tab["tabelas_publicadas"].append({
                            "temporada": t, "fase": e["fase"], "grupo": g, "posicao": x.get("posicao") or x.get("pos") or pos_,
                            "nome_fonte": x["nome"], "clube": ex(x["clube"]), "jogos": pub[0], "vitorias": pub[1],
                            "empates": pub[2], "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5],
                            "pontos": pub[6], "fonte": url})
                        if e["sem_jogos"]:
                            continue
                        c = calc.get(x["clube"])
                        meu = (c[:6] + [c[6] + ajuste.get(x["clube"], 0)]) if c else None
                        if pub != meu:
                            erro.append((x["clube"], pub, meu))
                    if e["sem_jogos"]:
                        continue
                    erros[fonte] = erro
                    if erro:
                        divergentes += 1
                    else:
                        conferidas += 1
                if tw and tr and [x["clube"] for x in tw["times"]] != [x["clube"] for x in tr["linhas"]] and \
                        e["grupos"][g] != [x["clube"] for x in tr["linhas"]]:
                    dif_o = [f"{a_} e {b_}" for k_, (a_, b_) in enumerate(zip([x["clube"] for x in tw["times"]],
                                                                           [x["clube"] for x in tr["linhas"]])) if a_ != b_]
                    ocorr[t].append(f"a ordem da tabela{rot} da Wikipédia e a da RSSSF não é a mesma (posições trocadas: "
                                    f"{'; '.join(dif_o[:6])}); fica a da Wikipédia")
                # a tabela publicada que não fecha sozinha (a soma dos gols pró e contra, V+E+D e os jogos)
                for fonte, linhas, f_pub in (("Wikipédia", tw["times"] if tw else [], lambda x: pub_wiki(x, pts)),
                                             ("RSSSF", tr["linhas"] if tr else [], pub_rs)):
                    if not linhas or len(e["grupos"]) > 1:
                        continue
                    ps = [f_pub(x) for x in linhas]
                    sem_fechar = [f"{x['clube']} {p[1]}-{p[2]}-{p[3]} em {p[0]} jogos" for x, p in zip(linhas, ps)
                                  if p[1] + p[2] + p[3] != p[0]]
                    gp_, gc_ = sum(p[4] for p in ps), sum(p[5] for p in ps)
                    if gp_ != gc_ or sum(p[1] for p in ps) != sum(p[3] for p in ps) or sem_fechar:
                        ocorr[t].append(f"a tabela{rot} da {fonte} não fecha sozinha: {gp_} gols pró e {gc_} contra, "
                                        f"{sum(p[1] for p in ps)} vitórias e {sum(p[3] for p in ps)} derrotas"
                                        + (f"; {', '.join(sem_fechar)}" if sem_fechar else ""))
                if tw and tr and not e["sem_jogos"] and len(e["grupos"]) == 1:
                    pr_ = {x["clube"]: pub_rs(x) for x in tr["linhas"]}
                    for x in tw["times"]:
                        pw1 = pub_wiki(x, pts)
                        c_ = calc.get(x["clube"])
                        if pr_.get(x["clube"], [None])[:6] == pw1[:6] and (c_ is None or c_[:6] != pw1[:6]):
                            publicados_liga[x["clube"]] = pw1
                    if publicados_liga:
                        ocorr[t].append(f"os jogos não fecham com as tabelas publicadas (a da Wikipédia e a da RSSSF, iguais "
                                        f"entre si) em {len(publicados_liga)} clubes: a classificação final fica com os "
                                        f"números publicados da fase de liga, mais os do play-off (observação na linha)")
                for fonte, erro in erros.items():
                    outra = [f_ for f_ in erros if f_ != fonte]
                    for c, pub, meu in erro[:8]:
                        fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                        ocorr[t].append(f"tabela{rot} da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                                        + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
                if tw and tr and not e["sem_jogos"]:
                    pw_ = {x["clube"]: pub_wiki(x, pts) for x in tw["times"]}
                    dif_ = [f"{x['clube']}: RSSSF {pub_rs(x)}, Wikipédia {pw_.get(x['clube'])}" for x in tr["linhas"]
                            if pub_rs(x) != pw_.get(x["clube"])]
                    if dif_ and not erros.get("RSSSF") and not erros.get("Wikipédia"):
                        pass
                elif tw and tr:
                    pw_ = {x["clube"]: pub_wiki(x, pts) for x in tw["times"]}
                    dif_ = [f"{x['clube']}: RSSSF {pub_rs(x)}, Wikipédia {pw_.get(x['clube'])}" for x in tr["linhas"]
                            if pub_rs(x) != pw_.get(x["clube"])]
                    ocorr[t].append(f"tabela{rot} sem os jogos (nenhuma fonte os tem): a da RSSSF e a da Wikipédia "
                                    + ("iguais" if not dif_ else "diferentes — " + "; ".join(dif_)))
                # o critério que reproduz a ordem oficial
                if not e["sem_jogos"]:
                    ordem_tb = e["grupos"][g]
                    so_tb = {c: calc[c] for c in ordem_tb}
                    tent = {cr: ordenar(so_tb, ajuste, cr, e["jogos"], pts) for cr in ("saldo", "confronto")}
                    ok = [cr for cr, o in tent.items() if o == ordem_tb]
                    cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
                    if not ok:
                        d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                        ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) "
                                        f"difere em {len(d_)} posições (ex.: {d_[:2]})")
                    criterios[(t, e["fase"], g)] = (cr, bool(ok))
                    e.setdefault("criterio", cr)
            if not e["sem_jogos"]:
                n_esp = max(sum(pub_wiki(x, pts)[0] for g in e["grupos"] for x in (e["tw"][g]["times"] if e["tw"][g] else [])),
                            sum(x["j"] for g in e["grupos"] for x in (e["tr"][g]["linhas"] if e["tr"][g] else [])))
                e["esperados"] = n_esp // 2
                if len(e["jogos"]) != e["esperados"]:
                    ocorr[t].append(f"{e['fase']}: {len(e['jogos'])} jogos para {e['esperados']} esperados pelas tabelas")

        # ---- classificação final (D-02)
        reg_final = etapas[-1]   # a última fase de liga
        ordem_liga = []
        if len(reg_final["grupos"]) == 1:
            ordem_liga = list(next(iter(reg_final["grupos"].values())))
        elif reg_final["fase"] == "Segunda fase":   # o grupo 1 (o do título) acima do grupo 2
            ordem_liga = reg_final["grupos"]["Q1"] + reg_final["grupos"]["Q2"]
        else:   # os dois grupos (D-247, 26/12/2026): pelos pontos por jogo, depois o saldo e os gols pró por jogo
            calc = calcular(reg_final["jogos"], pts)
            linha_ = {c: {"pontos": calc[c][6] + ajuste.get(c, 0), "jogos": calc[c][0], "gols_pro": calc[c][4],
                          "gols_contra": calc[c][5]} for g in reg_final["grupos"].values() for c in g}
            ordem_liga = sorted(linha_, key=lambda c: (ordem_comum.chave_d247(linha_[c]), c))
        finais = [j for j in po if j["fase"] == "Final"]
        campeao = vice = None
        nome_c = camp_rs.get(t, (None, None, ""))
        if finais:
            u = finais[-1]
            if u["gm"] != u["gv"]:
                campeao = u["m"] if u["gm"] > u["gv"] else u["v"]
            elif u["pen"]:
                campeao = u["m"] if u["pen"][0] > u["pen"][1] else u["v"]
            else:
                raise SystemExit(f"{t}: final empatada sem pênaltis: {u['m']} x {u['v']}")
            vice = u["v"] if campeao == u["m"] else u["m"]
        elif t in INTERROMPIDA:
            campeao = ordem_liga[0]
        else:
            campeao, vice = ordem_liga[0], ordem_liga[1]
        if t in INTERROMPIDA:
            ocorr[t].append(f"{campeao} campeão (temporada interrompida; ver o formato)")
        # o placar da final na lista de campeões (o campeão primeiro) x o jogo da página da temporada
        mf = re.search(r"\s(\d+)-(\d+)\s", nome_c[2] or "")
        if finais and mf:
            u = finais[-1]
            pl_f = (u["gm"], u["gv"]) if u["m"] == campeao else (u["gv"], u["gm"])
            pen_f = (u["pen"] if u["m"] == campeao else (u["pen"][1], u["pen"][0])) if u["pen"] else None
            mp = re.search(r"(\d+)-(\d+) pen", nome_c[2])
            pen_l = (int(mp.group(1)), int(mp.group(2))) if mp else None
            if (int(mf.group(1)), int(mf.group(2))) != pl_f or pen_l != pen_f:
                ocorr[t].append(f"a final na lista de campeões da RSSSF (\"{nome_c[2]}\") difere da página da temporada "
                                f"({pl_f[0]}-{pl_f[1]}" + (f", {pen_f[0]}-{pen_f[1]} nos pênaltis" if pen_f else "")
                                + "); fica a página da temporada")
        if clubes.esd(nome_c[0] or "", t) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_c[0]} (classificação: {campeao})")
        vice_rs = clubes.esd(nome_c[1] or "", t) if nome_c[1] else None
        if vice and vice_rs and vice_rs != vice:
            ocorr[t].append(f"vice diferente na lista de campeões da RSSSF: {nome_c[1]} (classificação: {vice})"
                            + ("; desde 2022/23 o 2º lugar sai do play-off do 2º lugar e da vaga europeia, que fica fora "
                               "do escopo (como no mlt-1): o vice do pacote é o 2º da liga (PE-44, decisão do Guilherme, 24/12/2026), "
                               "com o vencedor do play-off na observação da edição" if ano_inicio(t) >= 2022 else ""))
        # os do play-off: a fase alcançada (a última fase jogada), e os jogos de colocação
        no_po = []
        if po:
            ultima = {}
            for j in po:
                for c in (j["m"], j["v"]):
                    k = (ORDEM_FASES[j["fase"]], j["rodada"] or 0)
                    ultima[c] = max(ultima.get(c, (-1, -1)), k)
            pos_liga = {c: k for k, c in enumerate(ordem_liga)}
            colocacao = {}
            for j in po:
                if j["fase"] in ("Disputa do 3º lugar", "Disputa do 5º lugar", "Disputa do 7º lugar"):
                    base_ = {"Disputa do 3º lugar": 3, "Disputa do 5º lugar": 5, "Disputa do 7º lugar": 7}[j["fase"]]
                    venc = j["m"] if (j["gm"], (j["pen"] or (0, 0))[0]) > (j["gv"], (j["pen"] or (0, 0))[1]) else j["v"]
                    colocacao[venc] = base_
                    colocacao[j["v"] if venc == j["m"] else j["m"]] = base_ + 1
            resto_po = sorted((c for c in ultima if c not in (campeao, vice)),
                              key=lambda c: (colocacao.get(c, 99), -ultima[c][0], -ultima[c][1], pos_liga.get(c, 99), c))
            no_po = [campeao, vice] + resto_po
        ordem = no_po + [c for c in ordem_liga if c not in no_po]
        if not po:
            ordem = [campeao] + [c for c in ordem_liga if c != campeao]
        # números: todos os jogos (a fase de liga e o play-off); sem os jogos da liga, a tabela publicada
        todos = [j for e in etapas for j in e["jogos"]] + po
        numeros = calcular(todos, pts)
        publicados = {}
        if t in SO_TABELA_LIGA:
            e = etapas[0]
            tw = e["tw"][None]
            for x in tw["times"]:
                publicados[x["clube"]] = pub_wiki(x, pts)
            for c, q in publicados.items():
                k_ = numeros.get(c, [0] * 7)
                numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + k_[6]]
        ko = calcular(po, pts)
        soma_jogos = {}
        for c, q in publicados_liga.items():
            soma_jogos[c] = numeros.get(c, [0] * 7)
            k_ = ko.get(c, [0] * 7)
            numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + k_[6]]
        # rebaixados: quem não está na Serie A1 da temporada seguinte (até 1995/96); depois, liga única sem rebaixamento
        prox = TEMPORADAS[TEMPORADAS.index(t) + 1] if t != TEMPORADAS[-1] else None
        rebaixados = set()
        if prox:
            for c in sorted(clubes_de[t]):
                if c not in clubes_de[prox]:
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
        if ano_inicio(t) >= 1996 and rebaixados:
            raise SystemExit(f"{t}: clube fora da temporada seguinte sem motivo, na liga única: {sorted(rebaixados)}")
        marca_w = set()
        for e in etapas:
            for g in e["grupos"]:
                tw = e["tw"][g]
                for x in (tw["times"] if tw else []):
                    txt_r = tw["params"].get(f"text_{x['resultado']}", "") if x["resultado"] else ""
                    if x["resultado"] == "R" or re.search(r"(?i)relegat", txt_r):
                        marca_w.add(x["clube"])
        marca_rs = {x["clube"] for e in etapas for g in e["grupos"] for x in (e["tr"][g]["linhas"] if e["tr"][g] else [])
                    if re.search(r"(?i)relegated", x["resto"])}
        for nome_m, marca in (("Wikipédia", marca_w), ("RSSSF", marca_rs)):
            if marca and marca != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da {nome_m} "
                                f"({', '.join(sorted(marca))})")
        if rebaixados:
            ocorr[t].append(f"rebaixados para a Serie A2 (não estão na Serie A1 de {prox}): {', '.join(sorted(rebaixados))}")
        fonte_ordem = ("RSSSF e Wikipédia (o campeão e o vice pela final do play-off, depois os do play-off pela fase "
                       "alcançada, depois a última fase de liga; D-02)" if po else
                       "Wikipédia e RSSSF (a ordem oficial da tabela)" if t not in INTERROMPIDA else
                       "RSSSF e Wikipédia (o campeão declarado; o grupo 1 da 2ª fase, depois o grupo 2, pela tabela no "
                       "abandono)")
        if len(reg_final["grupos"]) == 2 and reg_final["fase"] == "Fase de grupos":
            fonte_ordem = fonte_ordem.replace("depois a última fase de liga", "depois os outros pelos pontos por jogo, o "
                                              "saldo por jogo e os gols pró por jogo (D-247: os grupos têm tamanhos "
                                              "diferentes)")
        if t in SO_TABELA_LIGA:
            fonte_ordem += "; os números da fase de liga pela tabela publicada (sem os jogos), mais os do play-off"
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p = numeros[c] if c in numeros else [0] * 7
            obs = []
            if c in soma_jogos:
                q = soma_jogos[c]
                obs.append(f"números da tabela publicada na fase de liga; os jogos da matriz da Wikipédia somam "
                           f"{q[0]} jogos, {q[1]}-{q[2]}-{q[3]} e {q[4]}-{q[5]} gols (com os do play-off)")
            if c not in clubes_de[t]:
                obs.append("clube da Serie A2 que jogou o play-off do título (a tabela da A2 fica fora; os números são só "
                           "os do play-off)")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if (t, c) in NAO_REBAIXADOS:
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            aj = ajuste.get(c, 0)
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": ex(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": fonte_ordem, "observacao": "; ".join(obs) or None})

        # ---- partidas e gols
        jogos = todos
        datas_ok = all(j["data"] for j in jogos)
        jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50) if not datas_ok else 0, j["data"] or "9999",
                                  ORDEM_FASES.get(j["fase"], 50), j["rodada"] or 99, j["grupo"] or "", j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            fs = j["fontes"]
            fontes = [n for f, n in (("ogol", "ogol"), ("rs", "RSSSF"), ("wiki", "Wikipédia")) if f in fs]
            if j.get("data_rs"):
                j["obs"].append(f"a RSSSF dá a data {j['data_rs']} (fica a do ogol)")
            if j.get("data_wiki"):
                j["obs"].append("data da ficha da Wikipédia")
            iv = fs["rs"].get("intervalo") if "rs" in fs else None
            if iv:   # D-228 (Guilherme, 25/12/2026): a RSSSF dá só o intervalo de datas ("[Mar 1,2]", "[May 24,26]")
                N_D228["sob intervalo"] += 1
                if not j["data"]:
                    j["obs"].append(rsssf_smr.texto_intervalo(iv))
                    N_D228["sem data"] += 1
                else:
                    N_D228["data exata de outra fonte"] += 1
                    if not iv[0] <= j["data"] <= iv[1]:
                        N_D228["fora do intervalo"] += 1
                        j["obs"].append(f"a RSSSF dá só o intervalo (entre {rsssf_smr.dias_intervalo(iv)}); a data "
                                        f"{'da ficha da Wikipédia' if j.get('data_wiki') else 'do ogol'}, que fica, cai fora dele")
            if j.get("nota_wiki"):
                j["obs"].append("nota da matriz da Wikipédia: \"" + j["nota_wiki"] + "\"")
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": j["hora"], "mandante": ex(j["m"]), "visitante": ex(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j["pen"] else None, "penaltis_visitante": j["pen"][1] if j["pen"] else None,
                "resultado_especial": j["especial"], "estadio": j["estadio"], "cidade": j["cidade"], "publico": None,
                "fonte": " + ".join(fontes), "fonte_id": j["fonte_id"] or (f"rsssf:{rsssf_nome(t)}:{fs['rs']['linha']}"
                                                                          if "rs" in fs else None),
                "gols_texto": None, "observacao": "; ".join(dict.fromkeys(j["obs"])) or None, "arbitro": j["arbitro"]})
            gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
            if j["autores"]:
                for c, lista in zip((j["m"], j["v"]), j["autores"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": ex(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": "RSSSF"})
                autor_ano += j["gm"] + j["gv"]

        # ---- classificação rodada a rodada (a liga de uma tabela só, com todas as rodadas)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular")]
        if reg and all(j["rodada"] for j in reg) and len(etapas) == 1 and len(etapas[0]["grupos"]) == 1:
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            e0 = etapas[0]
            for r in sorted({j["rodada"] for j in reg}):
                ate = [j for j in reg if j["rodada"] <= r]
                parcial = calcular(ate, pts)
                for pos, c in enumerate(ordenar(parcial, ajuste, e0.get("criterio", "saldo"), ate, pts), 1):
                    jj, v_, e_, d_, gp, gc, p = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": ex(c), "posicao": pos, "pontos": p + ajuste.get(c, 0),
                        "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_, "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})

        # ---- edição, fases, conferência
        pun = "; ".join(f"{c} {v:+d} {'ponto' if abs(v) == 1 else 'pontos'}" for c, v in sorted(ajuste.items()))
        obs_ed = [x for x in (f"punições: {pun}" if pun else "", DIVERGENCIAS.get(t, ""), PLAYOFF_2O_LUGAR.get(t, ""),
                              CAMPEAO_DECLARADO.get(t, "")) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0], "pontos_empate": None, "pontos_derrota": None,
            "formato": formato(t, etapas, po) + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": ex(campeao), "vice": ex(vice) if t not in INTERROMPIDA else None, "co_campeao": None,
            "fontes": " + ".join(x for x in ("RSSSF", "Wikipédia", "ogol" if any("ogol" in j["fontes"] for j in jogos) else "")
                                 if x),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols, gols marcados", "confronto": "pontos, confronto direto, saldo de gols"}
        fases_ed = []
        for e in etapas:
            liga_ = len(e["grupos"]) == 1
            fases_ed.append({"temporada": t, "fase": e["fase"], "tipo": "liga" if liga_ else "grupos",
                             "num_grupos": None if liga_ else len(e["grupos"]), "formato_serie": "pontos_corridos",
                             "criterio": (crit_txt[e.get("criterio", "saldo")] if not e["sem_jogos"] else
                                          "pontos (a ordem da tabela publicada)")
                             + ("; jogos entre clubes de grupos diferentes contam na tabela dos dois grupos"
                                if e["fase"] == "Fase de grupos" else "")})
        for f in sorted(dict.fromkeys(j["fase"] for j in po), key=lambda f: ORDEM_FASES[f]):
            js_f = [j for j in po if j["fase"] == f]
            ida_volta = any(Counter(frozenset((j["m"], j["v"])) for j in js_f).values()) and \
                max(Counter(frozenset((j["m"], j["v"])) for j in js_f).values()) > 1 and f != "Eliminatória"
            fases_ed.append({"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                             "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                             "criterio": ("eliminação dupla: o clube sai depois da segunda derrota; jogo único, empate com "
                                          "prorrogação e pênaltis" if f == "Eliminatória" else
                                          "soma dos placares; empate, o mais bem colocado na fase de liga ou pênaltis"
                                          if ida_volta else
                                          "jogo único; empate, o mais bem colocado na fase de liga" if f == "Fase preliminar" or
                                          (f == "Quartas de final" and t == "2020/21") else
                                          "jogo único; empate, prorrogação e pênaltis")})
        for k, f in enumerate(fases_ed, 1):
            tab["fases"].append({"ordem": k, **f})
        esperados = sum(e.get("esperados", 0) for e in etapas) + len(po)
        tab["conferencia"].append({
            "temporada": t, "jogos": len(jogos), "jogos_esperados": esperados if not any(e["sem_jogos"] for e in etapas) else None,
            "tabelas_conferidas": conferidas, "tabelas_divergentes": divergentes, "gols": gols_ano,
            "gols_com_autor": autor_ano,
            "observacao": f"campeão {ex(campeao)}; lista da RSSSF: {nome_c[0] or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, ex(campeao), pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores "
              f"{autor_ano}, campeão {campeao}", flush=True)

    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": ex(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))})
    usados = {x["clube"] for x in tab["classificacao_final"]}
    faltam = sorted(usados - {x["clube"] for x in tab["clubes"]})
    if faltam:
        raise SystemExit(f"clubes da classificação fora do clubes.csv: {faltam}")
    tab["paises"] = [{"codigo": "SMR", "nome": "San Marino", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(tab, ocorr)
    if SEM_TRADUCAO:
        raise SystemExit("notas das tabelas sem tradução (pôr no MANUAL do notas_wiki.py): " + "; ".join(f"{t} {k}" for t, k in SEM_TRADUCAO))
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios)


_TURNOS = {1: "turno único", 2: "turno e returno", 3: "três turnos", 4: "quatro turnos"}


def formato(t: str, etapas: list[dict], po: list[dict]) -> str:
    """O formato da edição, pelas tabelas e pelos jogos."""
    partes = []
    for e in etapas:
        ns = [len(g) for g in e["grupos"].values()]
        js = []
        for g in e["grupos"]:
            tb = e["tw"][g]
            js.append(max((sum(pub_wiki(x, pontos(t))[:1]) for x in tb["times"]), default=0) if tb else
                      max((x["j"] for x in e["tr"][g]["linhas"]), default=0))
        if len(ns) == 1:
            k = round(js[0] / (ns[0] - 1)) if ns[0] > 1 else 0
            rot = {"Liga": "pontos corridos", "Fase regular": "fase regular"}.get(e["fase"], e["fase"].lower())
            nome_a1 = " (a Serie A1)" if t in SERIE_A1 else ""
            partes.append(f"{rot}{nome_a1} em {_TURNOS.get(k, f'{k} turnos')}, {ns[0]} clubes ({js[0]} jogos cada)")
        elif e["fase"] == "Fase de grupos":
            partes.append(f"fase de grupos: dois grupos ({ns[0]} e {ns[1]} clubes), em turno e returno dentro do grupo e "
                          f"turno único contra os clubes do outro grupo (intergirone), que contam na tabela dos dois grupos "
                          f"({js[0]} e {js[1]} jogos cada)")
        elif e["fase"] == "Primeira fase":
            partes.append(f"1ª fase em dois grupos ({ns[0]} e {ns[1]} clubes), em turno único")
        else:
            partes.append(f"2ª fase em dois grupos pelo desempenho na 1ª (o grupo 1, com {ns[0]} clubes, e o grupo 2, com "
                          f"{ns[1]}), em turno e returno, sem os pontos da 1ª fase")
    if e["sem_jogos"]:
        partes[-1] += " (só a tabela final: nenhuma fonte tem os jogos)"
    fases_po = list(dict.fromkeys(j["fase"] for j in sorted(po, key=lambda j: ORDEM_FASES[j["fase"]])))
    n_po = len({c for j in po for c in (j["m"], j["v"])})
    if "Eliminatória" in fases_po:
        partes.append(f"depois, o play-off do título em eliminação dupla ({n_po} clubes; o clube sai depois da segunda "
                      f"derrota) e a final")
    elif fases_po:
        trad = {"Fase preliminar": "fase preliminar", "Quartas de final": "quartas de final", "Semifinal": "semifinais",
                "Disputa do 3º lugar": "disputa do 3º lugar", "Final": "final",
                "Semifinal do 5º ao 8º lugar": "semifinais do 5º ao 8º lugar", "Disputa do 7º lugar": "disputa do 7º lugar",
                "Disputa do 5º lugar": "disputa do 5º lugar"}
        partes.append(f"depois, o play-off do título ({n_po} clubes: " + ", ".join(trad[f] for f in fases_po) + ")")
    if t in SERIE_A1 and t != "1986/87":
        partes[-1] += ", com clubes da Serie A2 (a tabela da A2 fica fora)" if any(
            c not in {c for e in etapas for g in e["grupos"].values() for c in g} for j in po for c in (j["m"], j["v"])) else ""
    if ano_inicio(t) >= 2022:
        partes.append("o campeão é o 1º da liga (o play-off do 2º lugar e da vaga europeia fica fora, como no mlt-1)")
    if t == "1985/86":
        partes.append("os 8 últimos caem para a Serie A2, criada em 1986/87")
    elif t in SERIE_A1:
        partes.append("os últimos caem para a Serie A2" if t != "1995/96" else
                      "sem rebaixamento (a liga única de 1996/97 juntou a A1 e a A2)")
    return "; ".join(partes)


def relatorio(linhas, ocorr, tab, criterios) -> None:
    ocorr_rel = ocorr
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_hora = sum(1 for x in tab["partidas"] if x["hora"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    sem_data = Counter(x["temporada"] for x in tab["partidas"] if not x["data"])
    autores = len(tab["gols"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Samarinês — coleta de dados", "",
        "Gerado por `python coleta/smr-1/importar.py`. Pacote em `data/coleta/smr-1/pacote/`.", "",
        TEXTO_EDICOES.format(n=len(linhas)), "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_hora} com hora, {com_rodada} com rodada), {gols} gols "
        f"({autores} com o autor, da RSSSF), {len(tab['clubes'])} clubes. Sem a ESPN e sem o football-data (não têm a "
        "liga samarinesa): sem cartões.", "",
        hora_texto(tab), "",
    ] + TEXTO_FIXO + [
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) + outro_dia(t, tab) or ["sem ocorrências"]] + [""]
    out += TEXTO_IDENTIDADE + [
        "", "## O que não deu para coletar", "",
        "- **1987/88, 1988/89 e 1989/90:** a fase de liga só com a tabela final (a RSSSF e a Wikipédia não têm os jogos); "
        "os jogos do play-off entram.",
        "- **Datas:** jogos sem data por temporada: " + ", ".join(
            f"{t} ({n})" for t, n in sorted(sem_data.items(), key=lambda x: TEMPORADAS_ORDEM[x[0]]))
        + ". A RSSSF dá as datas desde 1998/99 (menos as rodadas de dois dias, como \"[Dec 8, 9]\", e alguns jogos do "
        "play-off); antes, só a da 1ª rodada de 1985/86 e a de algumas finais. Em 2010/11 e 2011/12 a RSSSF só tem as tabelas e o play-off, e a base é a matriz da "
        "Wikipédia (sem datas). A hora só vem do ogol (2008/09, só a fase de grupos; 2012/13; desde 2018/19).",
        f"- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** {N_D228['sob intervalo']} jogos com só o intervalo de "
        "datas na RSSSF (as rodadas de dois dias, como \"Round 16 [Mar 8,9]\" ou \"[Dec 8, 9]\", e os jogos do play-off "
        f"de 2000/01 a 2002/03, como \"[May 24,26]\"): {N_D228['sem data']} sem data, com \"data entre ... (a página dá só o "
        f"intervalo)\" na observação, e {N_D228['data exata de outra fonte']} com a data exata de outra fonte (a ficha "
        f"football box da Wikipédia ou o ogol; {N_D228['fora do intervalo']} fora do intervalo).",
        f"- **Autores dos gols:** {autores} gols, das rodadas da RSSSF (quase todos de 2004/05; nas outras temporadas, só "
        "alguns jogos), quando a conta fecha com o placar. A ESPN não tem a liga e o ogol não foi usado para as fichas. Sem "
        "cartões.",
        f"- **Artilheiros (ajuste de 25/12/2026):** {len({a['temporada'] for a in tab['artilheiros']})} temporadas, pelo voto "
        "das fontes (duas de sites diferentes que concordam valem contra uma; `artilheiros`): a Wikipédia em inglês (a ficha "
        "e a tabela \"Top scorers\" de cada temporada e a lista do artigo da liga), a Wikipédia em italiano (a ficha e a "
        "\"Classifica marcatori\", em `data/coleta/smr-1/wikipedia-it/`), a RSSSF (só em 1990/91, 1997/98, 1998/99, 2003/04 e "
        "2004/05), o ogol (desde 2019/20) e o transfermarkt (desde 2013/14). Sem nenhuma fonte em "
        + ", ".join(t for t in TEMPORADAS if t not in {a["temporada"] for a in tab["artilheiros"]} and
                    not any(o.startswith("artilheiro: as fontes divergem") for o in ocorr_rel.get(t, [])))
        + "; com as fontes divergentes e nenhuma versão com dois sites (fica sem artilheiro, com as versões nas "
        "ocorrências): " + ", ".join(t for t in TEMPORADAS if any(o.startswith("artilheiro: as fontes divergem")
                                                                    for o in ocorr_rel.get(t, []))) + ".",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


TEXTO_EDICOES = (
    "**Edições:** {n}, de 1985/86 a 2025/26: os 41 títulos da lista de campeões da RSSSF (sanmchamp.html; opção A e "
    "identidade 1, Guilherme, 23/12/2026), cada um com as fases que decidem o título: a liga única em 1985/86 e desde "
    "2022/23 (o campeão é o 1º); a Serie A1 e o play-off do título de 1986/87 a 1995/96 (com os clubes da Serie A2 que o "
    "jogaram); os dois grupos e o play-off em eliminação dupla de 1996/97 a 2017/18; as três fases em 2018/19 e 2019/20 "
    "(2019/20 interrompida pela covid-19, com o Tre Fiori campeão declarado); a liga e o play-off em 2020/21 e 2021/22. "
    "Ficam de fora a tabela da Serie A2, o play-off do 2º lugar e da vaga europeia de 2022/23 a 2025/26 (como no mlt-1) e "
    "2026/27. Nessas quatro edições o vice é o 2º da liga, e o vencedor do play-off do 2º lugar fica na observação da "
    "edição (PE-44, decisão do Guilherme, 24/12/2026).")
TEXTO_FIXO = [
    "**Fontes:**",
    "- RSSSF: a página de cada temporada (tabless/sanm86.html a sanm09.html, com sanm00 = 1999/2000, e sanm2010.html a "
    "sanm2026.html), lida por `coleta/smr-1/rsssf_smr.py`: as tabelas de cada fase e grupo, os jogos rodada a rodada (de "
    "1995/96 a 2024/25, menos 2010/11, 2011/12 e 2025/26, que só têm as tabelas; as datas desde 1999/2000), os W.O. "
    "(\"awd\", com o placar de campo), o play-off de todas as temporadas e os autores dos gols (quase só 2004/05); a lista "
    "de campeões (sanmchamp.html). Páginas em ASCII ou cp1252;",
    "- Wikipédia (en): a matriz de resultados (de 1985/86, 1986/87, 1990/91 a 2018/19 e desde 2020/21; 2012/13 com 150 dos "
    "154 jogos; 1987/88 a 1989/90 e 2019/20 sem matriz), as tabelas (ordem oficial, punições, notas) e o play-off (listas, "
    "modelos OneLegResult e fichas football box, que dão a data, o estádio e o árbitro);",
    "- ogol (zerozero, \"liga-sao-marino\"): a data, a hora (a do ogol vem no horário de Brasília e vai para a hora local "
    "de San Marino) e a rodada em 2008/09 (só a fase de "
    "grupos), 2012/13 e desde 2018/19, pelo id de cada edição (`OGOL_ID` em edicoes.py; as edições de 1985/86 a 2007/08, "
    "2009/10 a 2011/12 e 2013/14 a 2017/18 vêm vazias, os ids 30555 a 30579 e 47195, 72143, 87866, 98209, 109210 e 125380); "
    "os jogos \"ANU\" e \"ADI\" (sem placar: a 2ª fase de 2019/20 e o returno de 2020/21, cancelados) ficam fora. "
    "Calendários em `data/cache/ogol-smr-1/`.", "",
    "**Regras:** os jogos da fase de liga vêm das três fontes, casadas par a par (o par de mandante e visitante se "
    "enfrenta uma vez por fase; no turno único e nos jogos entre grupos, o par sem o mando). A base de cada fase é a fonte "
    "completa (o número de jogos das tabelas publicadas) que fecha melhor com as tabelas, no empate a RSSSF, depois o ogol, "
    "depois a matriz (a RSSSF em quase todas desde 1995/96; a matriz de 1985/86 a 1994/95, em 2010/11 e 2011/12; o ogol em "
    "2025/26); as outras dão a data, a hora e a rodada, conferem o placar e completam os jogos que faltam. Placar diferente: "
    "fica o de outra fonte só quando fecha melhor com as tabelas publicadas (Wikipédia e RSSSF) e, no fim, só se a fase "
    "inteira fecha melhor (trava do isr-1). Par repetido na RSSSF com o mesmo mando: fica o mando da outra fonte que tem o "
    "par invertido, ou os dois jogos quando outra fonte também os repete (2008/09, 2012/13). Nos anos dos grupos (1996/97 a "
    "2017/18), os jogos entre clubes de grupos diferentes (\"intergirone\") contam na tabela de cada grupo: ficam sem grupo, "
    "com a observação. Cada tabela publicada (Wikipédia e RSSSF) é comparada com a tabela calculada dos jogos; os jogos que "
    "não fecham com as duas tabelas, iguais entre si (1985/86, 1986/87 e 1992/93, só com a matriz), deixam na classificação "
    "final os números publicados (observação na linha). Ordem dos empatados: a da Wikipédia, ou a da RSSSF quando ela mostra "
    "o confronto direto e a Wikipédia não o segue. O play-off é o da RSSSF, conferido com a Wikipédia e o ogol (o ogol só "
    "casa pelo mesmo placar). Classificação final (D-02): o campeão e o vice pela final, depois os do play-off pela fase "
    "alcançada (as disputas do 3º, 5º e 7º lugar dão a ordem), depois a última fase de liga; os números somam todos os jogos "
    "(a liga e o play-off). Rebaixado = clube que não está na Serie A1 seguinte (até 1995/96; D-18, `NAO_REBAIXADOS`); desde "
    "1996/97 não há rebaixamento (liga única). Pontos: 2 por vitória até 1994/95, 3 desde "
    "1995/96.", "",
    "**Formatos:** 1985/86, 17 clubes em turno único. 1986/87, a Serie A1 de 9 clubes em turno e returno e o play-off dos 4 "
    "primeiros (semifinais e final). 1987/88 a 1995/96, a Serie A1 de 10 clubes em turno e returno e o play-off do título "
    "em eliminação dupla, com os 4 primeiros da A1 e os promovidos ou o campeão da Serie A2. 1996/97 a 2017/18, liga única "
    "de 14 a 16 clubes em dois grupos (turno e returno no grupo e turno único contra o outro grupo) e o play-off em "
    "eliminação dupla dos 3 primeiros de cada grupo. 2018/19 e 2019/20, três fases: dois grupos em turno único, depois "
    "dois grupos pelo desempenho (o grupo 1, do título, e o grupo 2) e o play-off (2018/19: quartas, semifinais, disputa do "
    "3º lugar, final e os jogos do 5º ao 8º lugar; 2019/20 cancelado). 2020/21 e 2021/22, a liga (turno único e turno e "
    "returno) e o play-off (fase preliminar, quartas, semifinais, disputa do 3º lugar, final). Desde 2022/23, a liga em "
    "turno e returno (15 e 16 clubes).", "",
]
TEXTO_IDENTIDADE = [
    "## Identidade dos clubes", "",
    "- Cadastro em `coleta/comum-europa/clubes_smr.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
    "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/smr-1/wikipedia/"
    "_redirecionamentos.json`) e os links das tabelas de cada temporada. O SS Montevito (até 2004/05) é o FC Fiorentino "
    "(redirecionamento; RSSSF: \"now called Fiorentino\"); o Tre Fiori, também de Fiorentino, é outro clube.",
    "- Exceção aprovada: o SS Juvenes e o GS/SGS Dogana ficam separados até a fusão de 2000 (os links levam os dois ao "
    "artigo do AC Juvenes/Dogana, mas os dois jogaram juntos em 1985/86 e de 1996/97 a 1999/2000); o Juvenes/Dogana é o "
    "clube do artigo desde 2000/01. A fusão não é queda (`NAO_REBAIXADOS`).",
    "- O San Marino Academy U-22 (desde 2023/24) tem chave própria: o link das tabelas é vermelho e \"San Marino Academy\" "
    "leva ao time feminino.",
    "- Nomes que já existem noutro país: \"Aurora (San Marino)\" (há o Aurora boliviano) e \"Cosmos (San Marino)\" (há o "
    "Cosmos panamenho).",
    "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`). Os nomes de cada "
    "fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.",
]


if __name__ == "__main__":
    main()
