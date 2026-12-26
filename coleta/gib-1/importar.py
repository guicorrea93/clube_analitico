"""Monta o pacote do campeonato gibraltino (gib-1), 1907/08 a 2025/26, e o relatório docs/coleta/gib-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/gib-1/edicoes.py. Desde 2013/14, pelo calendário do
ogol (data, hora e rodada), conferido com a matriz de resultados da Wikipédia (en) e com as rodadas da RSSSF; as trocas
pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). 2011/12 e 2012/13: a matriz, com
a rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf). De 1999/00 a 2010/11 (sem artigo na Wikipédia), as
rodadas da RSSSF (liga_rsssf), conferidas com a tabela dela. 1950/51, 1951/52, 1993/94, 1994/95 e 1998/99 (parcial): só a
tabela final da RSSSF (e o desempate do título de 1950/51); as outras de 1907/08 a 1998/99: só o campeão (montar_antigas;
em 1952/53, também os 2 jogos que a RSSSF tem). Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página
de cada temporada), casadas pelo nome e pelos números. Campeões: RSSSF (gibchamp.html). Sem a ESPN e sem o football-data.

Uso: python coleta/gib-1/importar.py
"""
from __future__ import annotations

import csv
import html
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
from fuso import hora_local, mudou_dia  # noqa: E402  (PE-T1: hora local)
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
import clubes_gib as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import notas_wiki  # noqa: E402
import ogol_ficha  # noqa: E402
import rsssf_gib  # noqa: E402
import intervalos  # noqa: E402  (D-246: a nota padrão do dia incerto, 26/12/2026)
import wiki_gre  # noqa: E402
from edicoes import (ANTIGAS, DADOS, GRUPOS, INTERROMPIDA, OGOL_DESDE, RAIZ, SEM_CAMPEAO, SO_RSSSF, SO_TABELA,  # noqa: E402
                     TEMPORADAS, WIKI, ano_fim, ano_inicio, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "gib-1.md"
FICHAS = RAIZ / "data" / "cache" / "ogol-gib-1" / "fichas"   # as fichas dos jogos do ogol (baixar.py fichas)
OSLO = ZoneInfo("Europe/Gibraltar")   # fuso dos jogos (o nome vem do importador do nor-1; sem uso: a hora é a do ogol)
LONDRES = ZoneInfo("Europe/London")
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2026/27"   # a temporada depois da última do escopo (o ogol já tem: só para saber quem saiu)
FINAL_GRUPOS: set = set()
METADE: set = set()
PLAYOFF_EUROPA: set = set()
DESEMPATE_OGOL: dict[tuple, str] = {}
PLAYOFF_TITULO: set = set()
RODADA_INTERROMPIDA: dict[str, int] = {}
QUEDA_NA_INTERROMPIDA: dict[str, str] = {}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo intermediário": 5,
               "Grupo inferior": 5, "Grupo de rebaixamento": 6, "Desempate": 7, "Desempate do título": 8, "Final": 10}
# os grupos depois da fase regular (desde 2020/21): o "Championship Group" e o "Challenge Group", este sem rebaixamento
# (a liga é a única divisão desde 2019/20): "Grupo inferior"
NOMES_GRUPOS = ["Grupo do título", "Grupo inferior"]
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
# clube trocado num jogo do ogol: id -> (lado, chave certa, motivo)
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
# códigos de fase do ogol fora da fase regular e dos grupos: os jogos de desempate e as barragens com a 2ª divisão
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
CAMPEAO_RSSSF: dict[str, str] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    ("2022/23", "St Joseph's", "Mons Calpe", "2022-12-16"): (3, 0, "terminou 2-2 e o resultado foi dado como 3-0 ao St "
                                                              "Joseph's (Wikipédia, 2022–23 Gibraltar Football League: \"The "
                                                              "match between St Joseph's and Mons Calpe on 16 December 2022 "
                                                              "originally finished 2–2, but was later awarded as a 3–0 win to "
                                                              "St Joseph's\"; o ogol dá \"DA\", sem placar; a RSSSF dá o 2-2 e "
                                                              "a tabela dela conta o 2-2)"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("2008/09", "Shamrock 101"): ("não está em 2009/10 por ter desistido ou sido excluído antes da temporada (RSSSF, "
                                  "gib2010.html: \"Shamrock 101 apparently withdrew or excluded\"); desistência e exclusão "
                                  "não são queda em campo (D-18)"),
    ("2010/11", "Gibraltar United"): ("juntou-se ao Lions FC em 2011, e o time jogou 2011/12 como Lions Gibraltar (artigos "
                                      "Lions Gibraltar F.C. e Gibraltar United F.C. da Wikipédia; RSSSF, gib2012.html: "
                                      "\"Lions Gibraltar are presumably a merger of Gibraltar United and Lions FC\"); fusão "
                                      "não é queda em campo (D-18)"),
    ("2018/19", "Gibraltar Phoenix"): ("desistiu em 09/08/2019, antes de 2019/20 (RSSSF, gib2020.html: \"Gibraltar Phoenix FC "
                                       "withdrew on Aug 9\"); 2019/20 juntou as duas divisões, sem rebaixamento em 2018/19; "
                                       "desistência não é queda em campo (D-18)"),
    ("2018/19", "Gibraltar United"): ("excluído em 12/08/2019, antes de 2019/20, por não pagar dívidas (RSSSF, gib2020.html: "
                                      "\"Gibraltar United FC were excluded for failure to repay debts on Aug 12\"); exclusão "
                                      "não é queda em campo (D-18)"),
    ("2020/21", "Boca Gibraltar"): ("excluído no meio da temporada, com todos os resultados anulados (RSSSF, gib2021.html: "
                                    "\"FC Boca Juniors Gibraltar had their license revoked and were excluded from the "
                                    "league\"); exclusão não é queda em campo (D-18)"),
    ("2025/26", "Manchester 62"): ("o clube foi dissolvido em 2026 (artigo Manchester 62 F.C. da Wikipédia, \"dissolved = "
                                   "2026\", consulta de 23/12/2026) e não está em 2026/27 no ogol; dissolução não é queda "
                                   "em campo (D-18)"),
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# temporadas em que "rebaixado" é a marca da Wikipédia
REBAIXADOS_PELA_MARCA: set = set()
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {
    "2025/26": ({"Magpies", "Manchester 62"},
                "as duas tabelas, a da Wikipédia e a da RSSSF, dão ao Manchester 62 uma vitória a mais e ao Magpies uma "
                "derrota a mais, com os gols de um 3-0 para o Manchester 62, que os jogos não têm: é o Magpies 2-2 "
                "Manchester 62 da 2ª rodada (23/08/2025) contado como 0-3, sem a nota do motivo nas fontes (os jogos das 2 "
                "rodadas seguintes do Magpies, com o Mons Calpe e o Europa, estão na matriz como 3-0 e 0-3); o jogo fica com "
                "o 2-2 do ogol e da matriz da Wikipédia"),
}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1999/00": ["o Lions (o Lions Gibraltar de hoje) tem a marca \"Relegated\" na tabela da RSSSF, mas a mesma página "
                "anota \"NB: relegation of Lions not carried out\", e ele jogou 2000/01: não caiu"],
    "2022/23": ["a matriz da Wikipédia dá Glacis United 3-0 Mons Calpe e Mons Calpe 0-3 Lynx, e a tabela dela conta "
                "esses placares nas linhas do Glacis e do Lynx, mas não na do Mons Calpe (os gols da tabela não fecham); o "
                "ogol e a RSSSF (jogos e tabela) dão 1-0 e 1-2, e ficam os do ogol"],
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {}
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO: dict[str, str] = {}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
IGNORA_OGOL: dict[str, str] = {}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# a observação de algumas edições (o que a lista de campeões da RSSSF diz)
EDICAO_NOTA: dict[str, str] = {
    "1907/08": ("a 1ª liga de Gibraltar, criada em outubro de 1907 pela Gibraltar Civilian Football Association, com 8 "
                "clubes, parte deles militares (RSSSF, gib1908.html); o campeão é o da RSSSF, que anota \"other sources: "
                "Britannia FC\" (a Wikipédia dá o Britannia XI)"),
    "1945/46": ("o campeão é um time militar, o Fortress Royal Engineers (RSSSF, gibchamp.html), sem artigo na Wikipédia; a "
                "Wikipédia (artigo Gibraltar Premier Division) dá \"No competition\" de 1941 a 1946"),
    "1984/85": "título dividido entre o Glacis United e o Lincoln (RSSSF: \"Glacis United FC and Lincoln FC (shared)\")",
}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}

COMPETICAO = {
    "slug": "gib-1", "nome": "Campeonato Gibraltino", "nome_curto": "Gibraltino", "tipo": "liga", "nivel": 1,
    "pais": "GIB", "pais_nome": "Gibraltar", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Gibraltino", "menu_painel": "Gibraltar · 1ª divisão",
    "do_painel": "do Campeonato Gibraltino", "o_painel": "o Campeonato Gibraltino",
    "observacao": "Os 112 títulos da lista de campeões da RSSSF, de 1907/08 a 2025/26 (113 títulos: o de 1984/85 foi "
                  "dividido). Até 1998/99, quase só o campeão; desde 1999/00, os jogos. Ficam de fora 1915/16, 1941/42 a "
                  "1944/45 e 1977/78 (sem competição), 2019/20 (anulada pela covid) e os \"campeões\" de 1895/96 a 1905/06 "
                  "da Wikipédia (para a RSSSF, a 1ª liga é de 1907).",
}



def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = SO_RSSSF + WIKI   # (as de antes, só o campeão ou só a tabela: montar_antigas)


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES   # 3 pontos por vitória em todas as temporadas (as tabelas da RSSSF e da Wikipédia, desde 1994/95)


def minuto(s: str | None) -> tuple[int | None, int | None]:
    m = re.match(r"^(\d+)'?(?:\+(\d+)'?)?", s or "")
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def _normal(s: str) -> str:
    s = s.replace("ø", "o").replace("Ø", "O").replace("æ", "ae").replace("å", "a").replace("Å", "A")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


# ------------------------------------------------------------------ fontes
def texto_wiki(t: str) -> str:
    return "\n".join(x.read_text(encoding="utf-8") for x in sorted((DADOS / "wikipedia").glob(f"{wiki_titulo(t)}*.wiki")))


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (blocos) e o texto; {{nowrap|...}} desembrulhado (2016/17)."""
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", texto_wiki(t), flags=re.I)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())

    def ident(alvo: str | None, nome: str) -> str:
        c = clubes.link(alvo, nome, t) if alvo else None
        c = LINK_TEMPORADA.get((t, c), c)
        c = c or clubes.link(vis.get((nome or "").strip()), nome, t)
        c = c or (clubes.esd(nome, t) if nome and not alvo else None)   # (o clube sem link: SJ Athletic Corinthians, 2011/12)
        if c is None:   # clube da 2ª divisão sem link, nas tabelas dela no mesmo artigo: só para se cair na 1ª (sem_cadastro)
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            if x["vitorias"] is None and (x["empates"] is not None or x["derrotas"] is not None):
                # campo em branco é zero ("win_ACA= |draw_ACA= |loss_ACA=9": o Clinceni no play-out de 2021/22)
                x["vitorias"], x["empates"], x["derrotas"] = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
            # (o clube com os resultados anulados fica fora da tabela, mesmo com a linha zerada: 2013/14)
            # (e a linha sem os gols: o clube retirado com os resultados anulados, como o de 1992 no grupo A)
            # (e a linha zerada: o clube que desistiu antes de começar, como o Kəpəz em 2006/07 e o Araz em 2014/15)
            x["ativo"] = (x["vitorias"] is not None and x["gols_pro"] is not None
                          and (x["vitorias"], x["empates"], x["derrotas"]) != (0, 0, 0)
                          and x["clube"] != ANULADOS_OGOL.get(t, ("",))[0])
            pw, pl_ = _num(tb["params"].get(f"PKwin_{x['codigo']}")), _num(tb["params"].get(f"PKloss_{x['codigo']}"))
            x["bonus"] = pw or 0   # o ponto a mais do vencedor nos pênaltis
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    # matriz com dois jogos por par no mesmo quadro ("match1_MAR_OLI", "match2_MAR_OLI", 2025/26): um quadro para cada
    variantes = []
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bl = tm[mm.start():_fecha(tm, mm.start())]
        ks = sorted(set(re.findall(r"\|\s*match(\d)_", bl)))
        for k in ks:
            v_ = re.sub(r"\|\s*match(?!" + k + r"_)\d_[^\n]*", "", bl)
            variantes.append((mm, re.sub(r"\|\s*match" + k + "_", "|match_", v_)))
        if not ks:
            variantes.append((mm, bl))
    for mm, bloco in variantes:
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?<sup>\s*\(?\s*(\d+)\s*[–-]\s*(\d+)", bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        # W.O. de 2019/20: "{{small|{{small|+/-}}{{efn|name=karpaty}}}}" -> "+:-"
        limpo = re.sub(r"\{\{\s*small\s*\|\s*\{\{\s*small\s*\|\s*([+-])\s*/\s*([+-])\s*\}\}\s*(?:\{\{\s*efn[^{}]*\}\})?\s*\}\}",
                       r"\1:\2", limpo)
        # nota de rodapé dentro do placar, com modelos aninhados ("3–0{{efn|...{{cite web|...}}...}}", 2016/17): sai
        # inteira (o placar ficava com os números do texto dela) e o texto vira a nota do jogo
        notas_efn = {}
        for me in reversed(list(re.finditer(r"\{\{\s*(?:efn|refn)\s*\|", limpo, flags=re.I))):
            fim = _fecha(limpo, me.start())
            dentro = limpo[me.end():fim - 2]
            antes = limpo[:me.start()]
            mm_ = list(re.finditer(r"\|\s*match\d*_([^_|=\s]+)_([^_|=\s]+)\s*=", antes))   # (também "match2_": 2025/26)
            if mm_ and "\n" not in antes[mm_[-1].end():]:
                txt_n = re.sub(r"<ref.*?(?:</ref>|/>)|\{\{.*?\}\}", "", dentro, flags=re.S)
                txt_n = re.sub(r"^\s*name\s*=\s*[^|]*\|?", "", txt_n).strip()
                if txt_n:
                    notas_efn[(mm_[-1].group(1), mm_[-1].group(2))] = limpar(txt_n)
            limpo = limpo[:me.start()] + limpo[fim:]
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        # W.O. ("+:-" = vitória do mandante, "-:+" = do visitante, sem gols nas tabelas): 3-0 com os gols de campo 0-0
        wo = {(a, b): x for a, b, x in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*([+-])\s*:\s*[+–-]", limpo)}
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)\+\s*:\s*[–-]", r"\g<1>3–0", limpo)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)[–-]\s*:\s*\+", r"\g<1>0–3", limpo)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)", bloco))
        notas = {(a, b): re.split(r"\|\s*[\w ]+=", v)[0].strip()
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        for k_, v_ in notas_efn.items():
            notas.setdefault(k_, v_)
        jogos = []
        for (a, b), pl in g["jogos"].items():
            # o link da própria matriz primeiro: o mesmo código pode ser outro clube noutra tabela do artigo (1960/61: "LIN"
            # é o SVS Linz numa tabela e o LASK noutra; CL4-023); sem link na matriz, o código da tabela
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            # (placar impossível é texto lido como placar: "1962–2004" do nome de um artigo, 1998/99)
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:
                    n = notas[k]
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "nota": limpar(n) or None, "wo": (a, b) in wo})
        for trecho, a, b, motivo in TROCA_MATRIZ.get(t, []):   # dois clubes com os jogos trocados na matriz
            if trecho in " / ".join(caminho(mm.start()) or []):
                sw = {a: b, b: a}
                for j in jogos:
                    # (os jogos entre os dois ficam: em 1989/90 eles batem com o ogol)
                    if {j["m"], j["v"]} & {a, b} and {j["m"], j["v"]} != {a, b}:
                        j["m"], j["v"] = sw.get(j["m"], j["m"]), sw.get(j["v"], j["v"])
                        j["troca"] = f"a matriz da Wikipédia troca os jogos do {a} e do {b}: {motivo}"
        for j in jogos:   # placar da matriz que uma 3ª fonte corrige (HUN1-009)
            k = (t, j["m"], j["v"], j["gm"], j["gv"])
            if k in CORRIGE_MATRIZ:
                USADOS_MATRIZ.add(k)
                gm2, gv2, fonte = CORRIGE_MATRIZ[k]
                j["troca"] = "; ".join(x for x in (j.get("troca"), f"placar de {fonte}; a matriz da Wikipédia (en) e a "
                                                   f"RSSSF dão {j['gm']}-{j['gv']}, que não fecha com as tabelas") if x)
                j["gm"], j["gv"] = gm2, gv2
        # célula "–" com a nota de resultado dado fora de campo ("The match was rated with 2–0 points", 1993/94): W.O. sem
        # placar e sem o vencedor; o vencedor sai das tabelas publicadas (resolver_wo)
        vazios = []
        for a, b in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*[–-]\s*(?=\n|\|)", limpo):
            n = notas.get((a, b), "")
            k = tuple(n.split("_"))
            if len(k) == 2 and k in notas:
                n = notas[k]
            if not n or not FORA_DE_CAMPO.search(n):
                continue
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            vazios.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "nota": limpar(n)})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()), "vazios": vazios})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def hora_ogol(t: str, lista: list) -> list:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, 24/12/2026; fuso.hora_local). A que
    cai depois da meia-noite, no dia seguinte, fica sem hora (como no rus-1): é a que o ogol dá ao jogo sem horário (da
    meia-noite às 4 da manhã na hora local; nenhum jogo começa nessa hora). A data não muda; em parte desses jogos, a
    certa é a do dia seguinte (alb-1 2023/24, pelo transfermarkt), e o relatório avisa."""
    res, n, cedo = [], 0, 0
    for o in lista:
        if isinstance(o, dict) and o.get("hora"):
            # (só os jogos com placar entram na conta do aviso; os sem placar não vão para o pacote)
            jogado = o.get("gols_mandante") is not None and o.get("resultado") not in ("ADI", "ANU", "DA")
            if mudou_dia(o.get("data"), o["hora"], "ogol", "gib-1"):
                n += jogado
                o = dict(o, hora=None)
            else:
                h = hora_local(o.get("data"), o["hora"], "ogol", "gib-1")
                if h and h < "08:00":   # (antes das 8 da manhã: erro do ogol, como nos 5 de 2015/16 do gib-1)
                    cedo += jogado
                    h = None
                o = dict(o, hora=h)
        res.append(o)
    if n:
        OGOL_AVISOS[t].append(f"{n} jogo{'s' if n > 1 else ''} do ogol com a hora (de Brasília) depois da meia-noite na "
                              f"hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): fica{'m' if n > 1 else ''} "
                              "sem hora, com a data do ogol, que pode estar um dia antes")
    if cedo:
        OGOL_AVISOS[t].append(f"{cedo} jogo{'s' if cedo > 1 else ''} do ogol com a hora antes das 8 da manhã na hora local "
                              f"(um erro do ogol): fica{'m' if cedo > 1 else ''} sem hora")
    return res


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in hora_ogol(t, json.loads((DADOS / "ogol" / f"gib1_{t.replace('/', '-')}.json").read_text(encoding="utf-8"))):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2019/20 (23 a 33)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        anu_jogo = o["resultado"] == "ANU" and not (t in INTERROMPIDA and (o.get("rodada") or 0) > RODADA_INTERROMPIDA[t])
        try:   # (o ogol dá "0000-00-00" aos jogos sem data: 1995/96)
            date.fromisoformat(o["data"] or "")
        except ValueError:
            o = dict(o, data=None, hora=None)
        if (o["resultado"] in ("ADI", "ANU") and not anu_jogo) or str(o["id"]) in IGNORA_OGOL:
            if str(o["id"]) in IGNORA_OGOL:
                OGOL_AVISOS[t].append(f"jogo do ogol fora do pacote: {IGNORA_OGOL[str(o['id'])]}")
            elif o["resultado"] in ("ADI", "ANU"):
                SEM_PLACAR_OGOL[t].append({"m": clubes.ogol(o["mandante_id"], t), "v": clubes.ogol(o["visitante_id"], t),
                                           "data": o["data"], "rodada": o.get("rodada"), "id": o["id"],
                                           "resultado": o["resultado"]})
            continue
        m = (OGOL_CLUBE_ERRADO.get((t, o["mandante_id"]), ("",))[0] or clubes.ogol(o["mandante_id"], t)
             or clubes.esd(o["mandante"], t))
        v = (OGOL_CLUBE_ERRADO.get((t, o["visitante_id"]), ("",))[0] or clubes.ogol(o["visitante_id"], t)
             or clubes.esd(o["visitante"], t))
        if str(o["id"]) in CLUBE_OGOL_JOGO:
            lado, certo, motivo = CLUBE_OGOL_JOGO[str(o["id"])]
            OGOL_AVISOS[t].append(f"{m} x {v} ({o['data']}): fica {certo} no lugar do {v if lado == 'v' else m} ({motivo})")
            m, v = (m, certo) if lado == "v" else (certo, v)
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            o_q = "data" if (corr[1], corr[2]) == (o["gols_mandante"], o["gols_visitante"]) else "placar"
            OGOL_AVISOS[t].append(f"{m} x {v}: {o_q} corrigid{'a' if o_q == 'data' else 'o'} para "
                                  f"{corr[0] if o_q == 'data' else f'{corr[1]}-{corr[2]}'} ({corr[3]})")
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    # (só "R1", "R2"...: os grupos depois da fase regular vêm com "POff", "POut", "FF" ou sem código)
                    "regular": bool(r),
                    "fase_fixa": (DESEMPATE_OGOL.get((t, o["fase"])) or
                                  ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                   if (o["fase"] or "") in FASES_OGOL else None))})
    # data do ogol fora da temporada (1946/47: 1944-04-26; 1999/00: 2009-10-26): o mesmo dia e mês no ano da temporada,
    # quando cai perto dos outros jogos da mesma rodada (até 7 dias)
    def na_temporada(d: str) -> bool:
        return (f"{ano_inicio(t)}-06-15" <= d <= f"{ano_inicio(t) + 1}-07-31") if "/" in t else d[:4] == t[:4]
    for j in res:
        if not j["data"] or na_temporada(j["data"]):
            continue
        rod = sorted(k["data"] for k in res if k["rodada"] == j["rodada"] and k is not j and k["data"]
                     and na_temporada(k["data"]))
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            d = f"{a}{j['data'][4:]}"
            if na_temporada(d) and rod and min(abs((date.fromisoformat(d) - date.fromisoformat(r)).days) for r in rod) <= 7:
                quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                j["obs"] = "; ".join(x for x in (j["obs"], f"data do ogol com o ano errado ({j['data']}): o mesmo dia e mês "
                                                 f"no ano da temporada, perto dos outros jogos {quais}") if x)
                j["data_ano"], j["data"] = j["data"], d
                break
    # datas do ogol x RSSSF (mesmo par e mesmo placar): com o mesmo dia e mês e outro ano, o ano do ogol está errado
    # (1926/27, 1943/44); as outras diferenças (muitas são a data da rodada na RSSSF) ficam, contadas no relatório
    rs = datas_rsssf(t)
    for j in res:
        if not j["data"] or j["gm"] is None or str(j["ogol"]["id"]) in CORRIGE_OGOL:
            continue
        cand = [x for x in rs if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
        if len(cand) != 1:
            continue
        # data do ogol fora da temporada, com o mesmo dia e mês da RSSSF: o ano do ogol está errado
        fora = not ((f"{ano_inicio(t)}-06-15" <= j["data"] <= f"{ano_inicio(t) + 1}-07-31") if "/" in t else
                    (f"{ano_inicio(t)}-01-01" <= j["data"] <= f"{ano_inicio(t)}-12-31"))   # (ano civil de 1950 a 1956)
        if fora and cand[0][4][5:] == j["data"][5:]:
            j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"data da RSSSF; o ogol dá {j['data']} (ano errado)"
            j["data_ogol"], j["data"] = j["data"], cand[0][4]
            continue
        # senão, o ano da data da RSSSF é o mais perto da data do ogol (2019/20 foi até julho de 2020)
        validas = []
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            try:
                validas.append((abs((date.fromisoformat(f"{a}{cand[0][4][4:]}") - date.fromisoformat(j["data"])).days),
                                f"{a}{cand[0][4][4:]}"))
            except ValueError:   # 29/02 fora de ano bissexto
                pass
        d_rs = min(validas)[1] if validas else j["data"]
        if d_rs != j["data"]:
            j["data_rs"] = d_rs
    # clube com 2 jogos no mesmo dia no ogol (2021/22: a 21ª rodada inteira na data da 22ª): fica a data da RSSSF do jogo
    # que ela dá noutro dia (o mesmo par e o mesmo placar), quando ela não cria outro choque
    dias = Counter((c, j["data"]) for j in res if j["data"] for c in (j["m"], j["v"]))
    for j in res:
        if not j.get("data_rs") or not any(dias[(c, j["data"])] > 1 for c in (j["m"], j["v"])):
            continue
        if any(dias[(c, j["data_rs"])] for c in (j["m"], j["v"])):
            continue
        for c in (j["m"], j["v"]):
            dias[(c, j["data"])] -= 1
            dias[(c, j["data_rs"])] += 1
        j["obs"] = "; ".join(x for x in (j["obs"], f"data da RSSSF; o ogol dá {j['data']}, o dia de outro jogo do clube") if x)
        OGOL_AVISOS[t].append(f"{j['m']} x {j['v']}: o ogol dá {j['data']}, o dia de outro jogo do clube; fica "
                              f"{j['data_rs']}, a data da RSSSF")
        j["data_ogol2"], j["data"] = j["data"], j.pop("data_rs")
    return res


def rsssf_no_ogol(t: str, jogos: list[dict], cs: set, ocorr: list[str]) -> None:
    """Desde 2016/17, as rodadas da RSSSF completam o ogol: (1) o W.O. da RSSSF ("awd", "awarded 0-3") num jogo que o ogol
    dá com o placar de campo (o mesmo par na mesma rodada): fica o placar dado, com o de campo na observação; (2) o jogo
    que o ogol não tem (o par, nos dois mandos, sem jogo do ogol na rodada): entra pela RSSSF, com a data e a rodada."""
    rs = []
    for r in rodadas_rsssf(t):
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) == 1 and len(b) == 1 and r["gm"] is not None:
            rs.append(dict(r, m=a.pop(), v=b.pop()))
    for r in rs:
        par = [j for j in jogos if {j["m"], j["v"]} == {r["m"], r["v"]} and j.get("rodada") == r["rodada"]]
        if not par:
            if sum(1 for j in jogos if {j["m"], j["v"]} == {r["m"], r["v"]}) >= sum(1 for k in rs if {k["m"], k["v"]} ==
                                                                                       {r["m"], r["v"]}):
                continue   # (o ogol tem os jogos do par, noutra rodada)
            jogos.append({"data": r["data"], "hora": None, "m": r["m"], "v": r["v"], "nm": r["a"], "nv": r["b"],
                          "gm": r["gm"], "gv": r["gv"], "rodada": r["rodada"], "fonte": "RSSSF", "fonte_id": None,
                          "ogol": {"fase": f"R{r['rodada']}", "resultado": "", "id": None}, "fase": "Liga", "grupo": None,
                          "especial": "awd" if r["especial"] == "awd" else None,
                          "obs": "jogo que o ogol não tem: placar, data e rodada da RSSSF", "pen": None, "regular": True,
                          "fase_fixa": None, "mando_certo": False})
            ocorr.append(f"{r['m']} x {r['v']} (rodada {r['rodada']}, {r['data']}): o ogol não tem o jogo; entra "
                         f"{r['gm']}-{r['gv']} pela RSSSF")
            continue
        if r["especial"] != "awd" or len(par) != 1:
            continue
        j = par[0]
        if (j["m"], j["v"]) != (r["m"], r["v"]):
            continue
        og = (j["gm"], j["gv"])
        j["especial"] = "awd"
        if og != (r["gm"], r["gv"]):
            j["gm"], j["gv"] = r["gm"], r["gv"]
            og_txt = f"o ogol dá {og[0]}-{og[1]}" if og[0] is not None else f"o ogol não dá o placar (\"{j['ogol']['resultado']}\")"
            j["obs"] = "; ".join(x for x in (j["obs"], f"resultado decidido fora de campo (RSSSF: \"{r['nota']}\"); {og_txt}")
                                 if x)
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): fica {r['gm']}-{r['gv']}, decidido fora de campo (RSSSF: "
                         f"\"{r['nota']}\"); {og_txt}")
        else:
            j["obs"] = "; ".join(x for x in (j["obs"], f"resultado decidido fora de campo (RSSSF: \"{r['nota']}\")") if x)


def football_data() -> dict[str, list[dict]]:
    """(Sem uso no bih-1: o football-data não tem a liga bósnia.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "BIH.csv"
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            t = f"{x['Season'][:4]}/{x['Season'][-2:]}"
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            res[t].append({"data": data, "hora": x.get("Time") or None, "m": clubes.esd(x["Home"], t),
                           "v": clubes.esd(x["Away"], t), "nm": x["Home"], "nv": x["Away"],
                           "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("bih1_*.json")):
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(OSLO).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
                              gv=int(j["gols_visitante"])))
        if jogos:
            res[arq.stem[5:].replace("-", "/")] = jogos
    return res


def votar_espn(ogol: dict[str, list[dict]], espn: dict[str, list[dict]]) -> dict[str, str]:
    """Código do clube na ESPN -> chave, pelos jogos de mesma data (±1 dia) e mesmo placar no ogol."""
    votos: dict[str, Counter] = defaultdict(Counter)
    for t, jogos in espn.items():
        por_dia = defaultdict(list)
        for b in ogol.get(t, []):
            if b["data"] and b["gm"] is not None:
                por_dia[(b["data"], b["gm"], b["gv"])].append(b)
        for j in jogos:
            d = date.fromisoformat(j["data"])
            cand = [b for k in (-1, 0, 1) for b in por_dia.get(((d + timedelta(days=k)).isoformat(), j["gm"], j["gv"]), [])]
            if len(cand) == 1:
                votos[j["mandante_id"]][cand[0]["m"]] += 1
                votos[j["visitante_id"]][cand[0]["v"]] += 1
    return {k: c.most_common(1)[0][0] for k, c in votos.items()}


def _texto_html(raw: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", raw)).replace("\r", "").replace("\x96", "-")


def sem_pontos(s: str) -> str:
    """"C.F.R. Cluj" -> "CFR Cluj", "F.C.S.B." -> "FCSB" (as siglas da RSSSF com pontos)."""
    return re.sub(r"\b((?:[A-Z]\.){2,})", lambda m: m.group(1).replace(".", ""), s).strip()


# o 2º campeão do título dividido (1984/85): temporada -> o nome da RSSSF
CO_RSSSF: dict[str, str] = {}


def campeoes_rsssf() -> dict[str, str]:
    """gibchamp.html, de 1907/08 a 2025/26 (até "Number of Titles"): "1907/08 Prince of Wales FC [other sources: Britannia
    FC]", "1951/52 Europa FC (unbeaten)", "1984/85 Glacis United FC and Lincoln FC (shared)" (o 2º vai em CO_RSSSF), "1915/16
    no competition", "1941-45 no competition", "2019/20 season abandoned"."""
    t = rsssf_gib.texto(DADOS / "rsssf" / "gibchamp.html")
    t = t[:t.find("Number of Titles")]
    res = {}
    for m in re.finditer(r"^(\d{4}/\d{2})\s+(\S.*?)\s*$", t, re.M):
        nome = re.sub(r"\s*(\[[^\]]*\]|\([^)]*\))", "", m.group(2)).strip()
        if re.match(r"(?i)(no competition|season abandoned)", nome):
            continue
        a, sep, b = nome.partition(" and ")
        res[m.group(1)] = a.strip()
        if sep and "shared" in m.group(2):
            CO_RSSSF[m.group(1)] = b.strip()
    return res


def texto_rsssf(arq: Path) -> str:
    """(As páginas vêm em windows-1252 ou em UTF-8: rsssf_gib.texto.)"""
    return rsssf_gib.texto(arq)


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da 1ª divisão na página da temporada na RSSSF (rsssf_nome em edicoes.py; rsssf_gib.trecho: sem a copa e as
    divisões de baixo)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return "\n".join(rsssf_gib.trecho(texto_rsssf(arq))), rsssf_url(t)


# nomes curtos das rodadas da RSSSF com erro de digitação, por temporada: (temporada, nome) -> chave
RSSSF_APELIDOS: dict[tuple, str] = {}


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """As datas das rodadas da RSSSF na era do ogol (desde 2016/17), para conferir as do ogol: [(clubes, clubes, gols,
    gols, data)]; os nomes curtos que o cadastro não resolve sozinho ficam de fora."""
    if t < OGOL_DESDE:
        return []
    res = []
    for r in rodadas_rsssf(t):
        a, b = nome_rs(r["a"], t), nome_rs(r["b"], t)
        if r["data"] and a and b and r["gm"] is not None:
            res.append((a, b, r["gm"], r["gv"], r["data"]))
    return res


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return RSSSF_APELIDOS.get((t, s.strip())) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """(Sem uso no gib-1: os W.O. das rodadas da RSSSF entram pela marca "awd" de rodadas_rsssf.)"""
    return []


# ------------------------------------------------------------------ rodadas da RSSSF
# rodada da RSSSF com erro de digitação: (temporada, seção, rodada da página) -> (rodada certa, motivo)
RODADA_RS: dict[tuple, tuple[int, str]] = {}
# temporada em que a rodada é a ordem do cabeçalho "Round" na página (a página repete um número): temporada -> motivo
RODADA_PELA_ORDEM: dict[str, str] = {
    "2001/02": "a página dá duas vezes \"Round 17\" e numera as seguintes de 18 a 20 (são 21 rodadas, 3 turnos de 7): a "
               "rodada é a ordem do cabeçalho na página",
}
# rodada da RSSSF com a data repetida da rodada de cima (erro de digitação): (temporada, rodada) -> motivo; fica sem a data
DATA_RS_ERRADA: dict[tuple, str] = {}


def vencedor_wo(r: dict, t: str) -> str | None:
    """O lado ("m" ou "v") que ganhou o W.O. da RSSSF: "A w/o B" é do mandante e "A o/w B" do visitante; no "awd", o clube
    da nota ("awarded win to Shamrock", "awarded to Lincoln with 0-0 goals", "awarded 0-0 win to Glacis U.") ou o placar
    dado ("awarded 0-3")."""
    if r["especial"] == "w/o":
        return "m"
    if r["especial"] == "o/w":
        return "v"
    if r["gm"] is not None and r["gm"] != r["gv"]:
        return "m" if r["gm"] > r["gv"] else "v"
    m = re.search(r"(?i)award(?:ed)?(?:\s+\d+\s*-\s*\d+)?(?:\s+win)?\s+to\s+([^;,\]]+?)(?:\s+with\b|[;,\]]|$)", r["nota"] or "")
    if not m:
        return None
    alvo, n_alvo = nome_rs_1(m.group(1), t), clubes._normal(m.group(1))
    # (o nome da nota é o do cadastro ou o começo do nome do jogo: "Shamrock" é o "Shamrock 101")
    lados = [k for k, n in (("m", r["a"]), ("v", r["b"]))
             if (alvo and nome_rs_1(n, t) == alvo) or clubes._normal(n).startswith(n_alvo)]
    return lados[0] if len(lados) == 1 else None


# D-228: as contas da regra do intervalo de datas, para o relatório
N_D228: Counter = Counter()


def rodadas_rsssf(t: str, trecho: tuple | None = None) -> list[dict]:
    """Os jogos da 1ª divisão, rodada a rodada, na página da temporada da RSSSF (rsssf_gib.rodadas): [{secao, rodada,
    data, a, b, gm, gv, especial ("awd", "abd", "n/p"), campo (o placar de campo do W.O.), nota}]. O W.O. ("awd", "w/o",
    "o/w") fica "awd", com o placar dado ("awarded 3-0") ou, sem ele, 3-0 para o vencedor (vencedor_wo), e "sem_gols"
    quando a nota diz que a vitória foi dada sem os gols ("awarded 0-0 win", "with 0-0 goals"); o abandonado e o não
    jogado ("abd", "n/p") vêm sem placar."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return []
    res = rsssf_gib.rodadas(rsssf_gib.trecho(texto_rsssf(arq)), ano_inicio(t))
    for r in res:
        if t in RODADA_PELA_ORDEM:
            r["rodada_pagina"], r["rodada"] = r["rodada"], r["ordem_rodada"]
        k = (t, r["secao"], r["rodada"])
        if k in RODADA_RS:
            r["rodada_pagina"], r["rodada"] = r["rodada"], RODADA_RS[k][0]
        if r["especial"] in ("awd", "w/o", "o/w"):
            lado = vencedor_wo(r, t)
            marca = r["especial"]
            r["especial"] = "awd"
            r["nota"] = r["nota"] or {"w/o": "walkover", "o/w": "walkover (other way)"}.get(marca, "awarded")
            if lado is None:
                raise SystemExit(f"{t}: W.O. da RSSSF sem o vencedor: {r['a']} {marca} {r['b']} [{r['nota']}]")
            if r["gm"] is None or r["gm"] == r["gv"]:
                r["gm"], r["gv"] = (3, 0) if lado == "m" else (0, 3)
                r["sem_gols"] = bool(re.search(r"(?i)0-0", r["nota"]))
        if (t, r["rodada"]) in DATA_RS_ERRADA:
            r["data"] = None
    return res


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Radnicki K", "Hajduk K", "Obilic B", "OFK") entre os clubes da temporada: o do cadastro, ou
    os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    if c in cs:   # (o nome que o cadastro reconhece, entre os clubes da fase: "Trepça" não é o Trepça '89)
        return {c}
    n = clubes._normal(nome).split()
    res = set()
    for c in cs:
        alvo = clubes._normal(f"{c} {clubes.CLUBES[c][0]}").split()
        k = 0
        for w in alvo:
            if k < len(n) and w.startswith(n[k]):
                k += 1
        if n and k == len(n) and alvo[0].startswith(n[0]):
            res.add(c)
    return res


def casar_rsssf(t: str, etapas: list[dict], jogos: list[dict], pts, ocorr: list[str]) -> None:
    """Rodada e data da RSSSF nos jogos da matriz da Wikipédia (o mesmo par, e o mesmo placar quando o par tem mais de um
    jogo na fase); com o placar diferente, fica o da RSSSF só quando ele fecha melhor com as tabelas publicadas (a da
    Wikipédia e a da RSSSF) — a RSSSF é a 3ª fonte. Jogo da matriz a mais (a fase com a RSSSF inteira e um jogo da matriz
    sem par nela, que, tirado, fecha as tabelas: a matriz repetida, 1996/97): sai."""
    rs = rodadas_rsssf(t)
    if not rs:
        return
    cs = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)

    def fase_da(r):
        s_ = r["secao"].lower()
        return "Primeira fase" if "fall" in s_ else "Segunda fase" if "spring" in s_ else None

    def liga_da(r):
        m_ = re.search(r"1/([ab])\b", r["secao"].lower())
        return f"Liga I{m_.group(1).upper()}" if m_ else None

    def cand(r, mesmo_placar):
        res = []
        for e in etapas:
            if fase_da(r) and e["fase"] != fase_da(r) or liga_da(r) and e["grupo"] and e["grupo"] != liga_da(r):
                continue
            for j in e["jogos"]:
                if j.get("_rs") or j["gm"] is None or j["m"] not in r["A"] or j["v"] not in r["B"]:
                    continue
                if mesmo_placar and (j["gm"], j["gv"]) != (r["gm"], r["gv"]):
                    continue
                res.append((e, j))
        return res

    def dist(e, par):
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
        if e["rs"]:
            pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})
        c_ = calcular(e["base"] + e["jogos"] if e.get("acumula") else e["jogos"], pts)
        return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in par if c in p_ for q in range(6))

    def marca(j, r):
        j["_rs"] = r
        r["_j"] = j
        j["rodada"] = r["rodada"]
        if not j["data"] and r["data"] and r.get("data_incerta"):   # (D-246: o dia com "?" da RSSSF)
            j["_d246"] = True
        j["data"] = j["data"] or r["data"]
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r["nota"] and re.search(r"(?i)award", r["nota"]):
            j["especial"] = "awd"
        if r["nota"]:
            j["obs"] = "; ".join(x for x in (j["obs"], f"RSSSF: {r['nota']}") if x)
    for r in rs:   # 1º, o mesmo par com o mesmo placar
        c_ = cand(r, True)
        if c_:
            marca(c_[0][1], r)
    trocas = []
    # depois, o mesmo par com outro placar: um jogo só do par sem a RSSSF. Duas passadas: a troca de um jogo pode depender
    # da de outro do mesmo clube (2009/10: Ferizaj x Drenica 2-1 só fecha depois do Flamurtari 3-1 Ferizaj)
    adiados = []
    for passada in range(2):
        for r in (rs if passada == 0 else adiados):
            if r.get("_j") or r["gm"] is None:
                continue
            c_ = cand(r, False)
            if len(c_) != 1:
                continue
            e, j = c_[0]
            antes = dist(e, (j["m"], j["v"]))
            velho = (j["gm"], j["gv"])
            j["gm"], j["gv"] = r["gm"], r["gv"]
            if dist(e, (j["m"], j["v"])) < antes:
                j["obs"] = "; ".join(x for x in (j["obs"], f"placar da RSSSF (rodada {r['rodada']}), que fecha com as tabelas; "
                                                 f"a matriz da Wikipédia dá {velho[0]}-{velho[1]}") if x)
                j["trocado"] = True
                trocas.append(f"{j['m']} x {j['v']} (rodada {r['rodada']}): fica {r['gm']}-{r['gv']} pela RSSSF, que fecha com "
                              f"as tabelas; a matriz da Wikipédia dá {velho[0]}-{velho[1]}")
            else:
                j["gm"], j["gv"] = velho
                if passada == 0:
                    adiados.append(r)
                    continue
                ocorr.append(f"placar diferente na RSSSF — {j['m']} x {j['v']} (rodada {r['rodada']}): matriz "
                             f"{velho[0]}-{velho[1]}, RSSSF {r['gm']}-{r['gv']} (fica a matriz, que fecha melhor com as "
                             f"tabelas)")
            marca(j, r)
    ocorr.extend(trocas)
    # o jogo da RSSSF com o mando invertido (o par ao contrário, com o mesmo placar visto de cada clube, e sem outro jogo da
    # matriz para ele): a rodada e a data dela; fica o mando da matriz (2012/13: Besa 2-0 Drita, "Drita 0-2 Besa" na RSSSF)
    for r in rs:
        if r.get("_j") or r["gm"] is None:
            continue
        inv = [(e, j) for e in etapas for j in e["jogos"] if not j.get("_rs") and j["gm"] is not None
               and j["m"] in r["B"] and j["v"] in r["A"] and (j["gm"], j["gv"]) == (r["gv"], r["gm"])]
        if len(inv) != 1:
            continue
        e, j = inv[0]
        marca(j, r)
        j["obs"] = "; ".join(x for x in (j["obs"], f"a RSSSF dá o mando ao contrário ({r['a']} {r['gm']}-{r['gv']} {r['b']}, "
                                         f"rodada {r['rodada']}): fica o da matriz da Wikipédia") if x)
        ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: a RSSSF dá o mando ao contrário ({r['a']} {r['gm']}-{r['gv']} "
                     f"{r['b']}, rodada {r['rodada']}); fica o da matriz, com a rodada da RSSSF")
    for e in etapas:
        n_esp = sum(pub_wiki(x, pts)[0] for x in e["tb"]["ativos"]) // 2
        sobra = [j for j in e["jogos"] if not j.get("_rs")]
        if not sobra or sum(1 for j in e["jogos"] if j.get("_rs")) != n_esp:
            continue
        for j in sobra:
            antes = dist(e, (j["m"], j["v"]))
            e["jogos"].remove(j)
            if dist(e, (j["m"], j["v"])) < antes:
                if jogos is not e["jogos"]:
                    jogos.remove(j)
                ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: jogo a mais na matriz da Wikipédia (a RSSSF tem os "
                             f"{n_esp} jogos da {(e['grupo'] or e['fase'])}, sem este; sem ele, as tabelas fecham): fora do "
                             f"pacote")
            else:
                e["jogos"].append(j)
    total = sum(len(e["jogos"]) for e in etapas)
    casados = sum(1 for e in etapas for j in e["jogos"] if j.get("_rs"))
    sem = [r for r in rs if not r.get("_j")]
    ocorr.append(f"RSSSF rodada a rodada: {casados} de {total} jogos da matriz com a rodada"
                 f" ({sum(1 for e in etapas for j in e['jogos'] if j.get('_rs') and j['data'])} com a data)"
                 + (f"; {len(sem)} jogos da RSSSF sem par na matriz (ex.: {sem[0]['a']} {sem[0]['gm']}-{sem[0]['gv']} "
                    f"{sem[0]['b']}, rodada {sem[0]['rodada']})" if sem else ""))


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto a mais do vencedor nos pênaltis de 1987)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # derrota para os dois: um jogo e uma derrota para cada, sem gols
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                t[c][3] += 1
            continue
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])   # resultado de mesa: as tabelas contam os gols de campo
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gp_t; x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += 0 if len(pts) > 3 and gp == gc == 0 else pts[k - 1]   # o 0-0 sem ponto (SEM_PONTO_0A0)
        if j["gm"] == j["gv"] and j["fase"] == "Liga" and (j.get("pen") or j.get("pen_venc")):
            t[j.get("pen_venc") or (j["m"] if j["pen"][0] > j["pen"][1] else j["v"])][7] += 1
    return t


def ordenar(t, ajuste, criterio, jogos, pts) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        if criterio == "vitorias":   # 1992 a 1993/94, 2002/03 e 2008/09: o número de vitórias antes do saldo
            return (-v, -(gp - gc), -gp)
        return (-(gp - gc), -gp)
    if criterio != "confronto":
        return sorted(sorted(t), key=lambda c: (-p(c), *geral(c)))
    grupos = defaultdict(list)
    for c in sorted(t):
        grupos[p(c)].append(c)
    res = []
    for pt in sorted(grupos, reverse=True):
        g = grupos[pt]
        if len(g) > 1:
            mini = calcular([j for j in jogos if j["m"] in g and j["v"] in g], pts)
            g.sort(key=lambda c: (-(mini[c][6] + mini[c][7]), -(mini[c][4] - mini[c][5]), *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)
    if len(pts) > 3:   # os 0-0 que a tabela da Wikipédia não conta (SEM_PONTO_0A0): empates sem ponto
        e += pts[3] - (v + e + d)
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da 1ª divisão na página da temporada da RSSSF, na ordem (rsssf_gib.tabelas): a final aparece no começo e
    no fim da página; desde 2020/21, a da fase regular e as dos grupos finais (acumuladas)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    return rsssf_gib.tabelas(pg[0].split("\n"))


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da temporada na RSSSF (a da liga ou a da fase regular)."""
    tbs = tabelas_rsssf(t)
    return (tbs[0], pagina_rsssf(t)[1]) if tbs else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: as ligas croata (Herceg-Bosna) e sérvia (Republika Srpska) dos anos de
    1990, as barragens de acesso e rebaixamento ("relegation play-offs", "promotion") e o play-off do título de 1997/98 e
    1999/00 (montar_playoff, à parte); e a tabela do confronto direto ("Head-to-head table")."""
    # (não "herzeg" sozinho: "Bosnia and Herzegovina" está no título da seção da liga de 1999/00)
    return bool(re.search(r"(?i)herceg-bosn|herzeg-bosn|srpska|\bcroat|promotion|qualification|relegation play-?offs?\b|"
                          r"^play-offs\b",
                          " / ".join(tb["caminho"] or []))
                or re.search(r"(?i)head-to-head", tb["params"].get("title", "")))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    cs = {x["clube"] for x in tb["ativos"]}
    js = []
    for b in W["blocos"]:
        if not b["clubes"] <= cs:
            ocorr.append(f"matriz da Wikipédia com outros clubes, fora do pacote: {sorted(b['clubes'] - cs)}")
            continue
        for j in b["jogos"]:
            nota = j["nota"]
            obs = f"nota da matriz da Wikipédia: {nota}" if nota else None
            if j["wo"]:
                venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                obs = "; ".join(x for x in (f"W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+:-\" na matriz da "
                                            f"Wikipédia; o 3-0 é o placar do pacote para o W.O.)", obs) if x)
            if j.get("troca"):
                obs = "; ".join(x for x in (obs, j["troca"]) if x)
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                       "campo": (0, 0) if j["wo"] else None, "obs": obs})
    for (t_, m, v), (venc, motivo) in PENALTI_VENCEDOR.items():   # vencedor dos pênaltis trocado na matriz (HUN1-012)
        cand = [j for j in js if t_ == t and (j["m"], j["v"]) == (m, v) and j["gm"] == j["gv"]]
        if t_ == t and len(cand) != 1:
            raise SystemExit(f"{t}: pênaltis sem o jogo: {m} x {v}")
        for j in cand:
            j["pen"], j["pen_venc"] = None, venc
            j["obs"] = "; ".join(x for x in (j["obs"], f"empate; {venc} venceu nos pênaltis: {motivo}") if x)
            ocorr.append(f"{m} x {v}: {venc} venceu nos pênaltis ({motivo})")
    for m, v, motivo in JOGOS_SEM_PONTOS.get(t, []):   # anulados e registrados 0-0 sem pontos, fora da matriz (HUN1-011)
        if any((j["m"], j["v"]) == (m, v) for j in js):
            raise SystemExit(f"{t}: o jogo anulado {m} x {v} já está na matriz")
        js.append({"m": m, "v": v, "nm": m, "nv": v, "gm": 0, "gv": 0, "fase": "Liga", "grupo": None, "rodada": None,
                   "data": None, "hora": None, "fonte": "magyarfutball", "fonte_id": None, "especial": "awd", "pen": None,
                   "campo": None, "obs": motivo})
        ocorr.append(f"{m} x {v}: a matriz da Wikipédia não tem o jogo; entra 0-0 decidido fora de campo, sem pontos ({motivo})")
    if t in VAGA_VENDIDA:   # os jogos do clube que vendeu a vaga, na matriz com o nome do comprador (D-70)
        comprador, vendedor, lista, motivo = VAGA_VENDIDA[t]
        for m, v, gm, gv, data, rodada in lista:
            alvo = (comprador if m == vendedor else m, comprador if v == vendedor else v, gm, gv)
            cand = [j for j in js if (j["m"], j["v"], j["gm"], j["gv"]) == alvo]
            if len(cand) != 1:
                raise SystemExit(f"{t}: jogo do {vendedor} sem um jogo só na matriz: {m} x {v} {gm}-{gv}")
            j = cand[0]
            j["m"], j["v"], j["data"], j["rodada"] = m, v, data, rodada
            j["fonte"] = "Wikipédia (matriz) + transfermarkt"
            j["obs"] = "; ".join(x for x in (j["obs"], motivo) if x)
        ocorr.append(f"os {len(lista)} jogos do {vendedor} (rodadas 1 a 17) estão na matriz com o nome do {comprador}: voltam ao "
                     f"{vendedor} (transfermarkt; D-70); a classificação fica com a linha oficial do {comprador}")
    if t in ANULADOS_CLUBE:   # resultados apagados: o jogo fica, sem placar (n/p), com o placar de campo na observação
        c, motivo = ANULADOS_CLUBE[t]
        anul = [j for j in js if c in (j["m"], j["v"])]
        for j in anul:
            j["obs"] = "; ".join(x for x in (f"jogo anulado ({j['gm']}-{j['gv']}): {motivo}",
                                             (j["obs"] or "").replace("nota da matriz da Wikipédia: Due to the exclusion of "
                                                                      "Szeged LC, the results against him did not count "
                                                                      "towards the final table of the championship.", "")) if x)
            j["gm"] = j["gv"] = None
            j["especial"], j["campo"] = "n/p", None
        ocorr.append(f"{len(anul)} jogos do {c} anulados (n/p, sem placar; o de campo na observação): {motivo}")
    for b in W["blocos"]:
        if b["clubes"] <= cs:
            js += [wo_pendente(v, "Liga", None) for v in b.get("vazios", [])]
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992: os grupos A e
# B; de 2016/17 a 2019/20: o grupo do título ("Championship round") e o de rebaixamento ("Relegation round")
FASES_WIKI = [("group a", ("Primeira fase", "Grupo A")), ("group b", ("Primeira fase", "Grupo B")),
              ("7-10 group", ("Grupo intermediário", None)),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first round", ("Fase regular", None)),
              ("regular season", ("Fase regular", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS)
LEVA_SO_DO_GRUPO: set = set()
ULTIMA_FASE: dict[str, tuple] = {}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {}


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)^(?!.*group).*final standings", " / ".join(tb["caminho"] or []))]


def mata_mata_wiki(W: dict) -> list[tuple]:
    """Tabela de confrontos de colocação ("|1st place || Time 1 || 4–3 || Time 2 || 3–2 || 1–1"): [(posição, mandante
    do 1º jogo, visitante, gols, gols, gols, gols)]."""
    res = []
    for m in re.finditer(r"^\|\s*(\d+)(?:st|nd|rd|th) place\s*\|\|(.*)$", W["texto"], re.M):
        cel = [c.strip() for c in m.group(2).split("||")]
        alvos = [re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", c) for c in cel]
        pl = [re.match(r"^\s*(\d+)\s*[–-]\s*(\d+)", limpar(c)) for c in cel]
        if len(cel) < 5 or not alvos[0] or not alvos[2] or not pl[3] or not pl[4]:
            continue
        a = W["ident"](alvos[0].group(1), alvos[0].group(2) or alvos[0].group(1))
        b = W["ident"](alvos[2].group(1), alvos[2].group(2) or alvos[2].group(1))
        res.append((int(m.group(1)), a, b, int(pl[3].group(1)), int(pl[3].group(2)), int(pl[4].group(1)), int(pl[4].group(2))))
    return res


def liga_wiki_fases(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Temporada com grupos e fase final (1945/46: grupos Leste e Oeste, depois o grupo do título e o de rebaixamento;
    1970: grupos A e B e os confrontos de colocação entre as mesmas posições). Cada tabela, com a sua matriz, é uma fase."""
    etapas, jogos = [], []
    for tb in tabelas_liga(W):
        cam = " / ".join(tb["caminho"] or []).lower()
        fase, grupo = next((fg for k, fg in FASES_WIKI if k in cam), ("Liga", None))
        cs = {x["clube"] for x in tb["ativos"]}
        js = []
        for b in blocos_da(W, cs):
            for j in b["jogos"]:
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None,
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None})
        for b in blocos_da(W, cs):
            js += [wo_pendente(v, fase, grupo) for v in b.get("vazios", [])]
        if t in RETIRADO_WO and not fase.startswith("Grupo d"):
            # o clube retirado com os resultados anulados (linha sem os números): os adversários ganham por W.O. os jogos
            # que a matriz não tem (o vencedor pelas tabelas, em resolver_wo)
            tem_ = {(j["m"], j["v"]) for j in js}
            for x in tb["times"]:
                if x["clube"] in cs or x["clube"].startswith("?"):
                    continue
                for c in sorted(cs):
                    for m_, v_ in ((c, x["clube"]), (x["clube"], c)):
                        if (m_, v_) not in tem_:
                            js.append(wo_pendente({"m": m_, "v": v_, "nm": m_, "nv": v_, "nota": RETIRADO_WO[t]}, fase, grupo))
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] in ("Primeira fase", "Fase regular") and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
            if fase.startswith(("Grupo d", "Grupo i")) else []
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": not js})
        jogos += js
    # os dois placares da tabela de confrontos estão do ponto de vista do time 1 (MTK 2-6 Honvéd = 1-3 e 1-3): o 2º jogo, no
    # campo do time 2, é h2-h1 (HUN1-016); as datas da final, pelas fichas do artigo
    for pos, a, b, g1, g2, h1, h2 in mata_mata_wiki(W):
        fase = "Final" if pos == 1 else "Play-off de colocação"
        for m, v, gm, gv, k in ((a, b, g1, g2, 1), (b, a, h2, h1, 2)):
            jogos.append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase,
                          "grupo": None if pos == 1 else f"{pos}º lugar", "rodada": None,
                          "data": DATAS_FINAL.get(t, ("", ""))[k - 1] or None if pos == 1 else None, "hora": None,
                          "fonte": "Wikipédia (confrontos)", "fonte_id": None, "especial": None, "pen": None,
                          "obs": f"{'final' if pos == 1 else f'disputa do {pos}º lugar'}, {k}º jogo"})
    if t in FINAL_GRUPOS:
        # 1993: semifinais (1º de um grupo x 2º do outro) e final em jogo único, pelas fichas da Wikipédia (seção
        # "Championship play-offs"); empate, pênaltis. Data e hora do ogol depois, pelo par e pelo placar
        txt = W["texto"]
        i = txt.find("==Championship play-offs==")
        sec = txt[i:txt.find("\n==Season statistics", i)] if i >= 0 else ""
        decisoes = {"Semifinal": [], "Final": []}
        for sub in re.split(r"\n===\s*", sec)[1:]:
            fase = "Final" if sub.lower().startswith("final") else "Semifinal"
            for fb in re.findall(r"\{\{\s*football box(.*?)\n\}\}", sub, flags=re.S | re.I):
                campo = dict((k.strip(), v.strip()) for k, v in re.findall(r"\n\s*\|\s*([a-z0-9_]+)\s*=([^\n]*)", fb))
                a_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team1", ""))
                b_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team2", ""))
                pl = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("score", ""))
                if not (a_ and b_ and pl):
                    raise SystemExit(f"{t}: ficha da fase final sem times ou placar: {campo}")
                a, b = W["ident"](a_.group(1), a_.group(2) or a_.group(1)), W["ident"](b_.group(1), b_.group(2) or b_.group(1))
                gm, gv = int(pl.group(1)), int(pl.group(2))
                pk = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("penaltyscore", ""))
                pen = (int(pk.group(1)), int(pk.group(2))) if pk else None
                if gm == gv and not pen:
                    raise SystemExit(f"{t}: jogo da fase final empatado sem pênaltis: {a} x {b}")
                venc = (a if gm > gv else b) if gm != gv else (a if pen[0] > pen[1] else b)
                data = None
                try:
                    data = datetime.strptime(re.sub(r"\{\{.*?\}\}", "", campo.get("date", "")).strip(), "%d %B %Y").date().isoformat()
                except ValueError:
                    pass
                obs = "jogo único" + ("; prorrogação" if campo.get("aet", "").lower() == "yes" else "")
                jogos.append({"m": a, "v": b, "nm": a_.group(2) or a_.group(1), "nv": b_.group(2) or b_.group(1), "gm": gm, "gv": gv,
                              "fase": fase, "grupo": None, "rodada": None, "data": data, "hora": None,
                              "fonte": "Wikipédia (fichas)", "fonte_id": None, "especial": None, "pen": pen,
                              "pen_venc": venc if pen else None, "obs": obs})
                decisoes[fase].append((venc, b if venc == a else a))
        if len(decisoes["Final"]) != 1 or len(decisoes["Semifinal"]) != 2:
            raise SystemExit(f"{t}: fase final sem as duas semifinais e a final: {decisoes}")
        campeao, vice = decisoes["Final"][0]
        semi = [p for _, p in decisoes["Semifinal"]]
        pos_tb = {x_["clube"]: x_ for e in etapas for x_ in e["tb"]["ativos"]}

        def chave(c):
            x_ = pos_tb[c]
            return (x_["posicao"], -pub_wiki(x_, pts)[6], -(pub_wiki(x_, pts)[4] - pub_wiki(x_, pts)[5]))
        topo = [campeao, vice] + sorted(semi, key=chave)
        ordem = topo + sorted((c for c in pos_tb if c not in topo), key=chave)
        fonte_ordem = ("Wikipédia (o campeão e o vice pela final, os eliminados nas semifinais em 3º e 4º; os outros pela "
                       "posição no grupo, depois pontos e saldo)")
        formato = (f"dois grupos (turno e returno); semifinais entre os dois primeiros de cada grupo e final, em jogo único "
                   "(empate, pênaltis); os números da classificação são os dos grupos")
        return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
                "numeros": None, "ogol": False}
    final = next((tb for tb in W["tbs"] if re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))), None)
    if final:
        ordem = [x["clube"] for x in final["ativos"] or final["times"]]
        fonte_ordem = "Wikipédia (classificação final, depois dos confrontos de colocação)"
    else:
        ordem = [x["clube"] for nome in ("Grupo do título", "Segunda fase", "Grupo intermediário", "Grupo de rebaixamento")
                 for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
        ordem = list(dict.fromkeys(ordem + [x["clube"] for e in etapas for x in e["tb"]["ativos"]]))
        fonte_ordem = "Wikipédia (grupo do título, depois o de rebaixamento)"
    formato = "fase regular; depois, o grupo do título e o de rebaixamento em turno e returno"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


# clube que desistiu no meio da temporada, com os resultados anulados (fora das tabelas; o ogol não tem os jogos):
# temporada -> (clube, motivo e fonte)
ANULADOS_OGOL: dict[str, tuple[str, str]] = {
    "2020/21": ("Boca Gibraltar", "o Boca Juniors (F.C. Boca Gibraltar) não compareceu em 05/12/2020 (Mons Calpe) e em "
                                  "09/12/2020 (Europa), perdeu a licença e foi excluído da liga, com todos os resultados "
                                  "anulados (RSSSF, gib2021.html: \"all their results were annulled\"; Wikipédia, 2020–21 "
                                  "Gibraltar National League)"),
}
# clube excluído no meio da temporada, com os jogos depois de uma rodada anulados: temporada -> (clube, última rodada que
# vale, motivo e fonte). Os jogos dele depois dela ficam sem placar (n/p) e os que só a matriz tem não entram
EXCLUIDO_APOS: dict[str, tuple[str, int, str]] = {}
RETIRADO_WO: dict[str, str] = {}
# nota da matriz que diz que o resultado não saiu de campo (não jogado, interrompido, W.O.)
FORA_DE_CAMPO = re.compile(r"(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|"
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused")


def wo_pendente(v: dict, fase: str, grupo) -> dict:
    """Jogo da matriz com a célula "–" e a nota de resultado dado fora de campo: sem placar até resolver_wo."""
    return {"m": v["m"], "v": v["v"], "nm": v["nm"], "nv": v["nv"], "gm": None, "gv": None, "fase": fase, "grupo": grupo,
            "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": "awd",
            "pen": None, "campo": None, "obs": f"nota da matriz da Wikipédia: {v['nota']}", "wo_incerto": True}


def resolver_wo(e: dict, pts, ocorr: list[str]) -> None:
    """O vencedor dos W.O. sem placar da matriz, pelas tabelas publicadas (a da Wikipédia e a da RSSSF, quando casou):
    o clube que ainda precisa de uma vitória contra o que ainda precisa de uma derrota. Fica o 3-0 (ou 0-3) sem os gols,
    como os outros W.O.; os que não dá para decidir ficam sem placar (n/p)."""
    pend = [j for j in e["jogos"] if j.get("wo_incerto")]
    if not pend:
        return
    pub = {x["clube"]: pub_wiki(x, pts) for x in e["tb"]["ativos"]}
    base = e["base"] if e.get("base") else []
    mudou = True
    while mudou and pend:
        mudou = False
        calc = calcular([j for j in base + e["jogos"] if not j.get("wo_incerto")], pts)
        falta_v = {c: pub[c][1] - calc[c][1] for c in pub}
        # (o clube retirado, fora da tabela, perde todos)
        falta_d = defaultdict(lambda: 99, {c: pub[c][3] - calc[c][3] for c in pub})
        for j in list(pend):
            a, b = j["m"], j["v"]
            ga = falta_v.get(a, 0) > 0 and falta_d[b] > 0
            gb = falta_v.get(b, 0) > 0 and falta_d[a] > 0
            dois = not ga and not gb and a in pub and b in pub and falta_d[a] > 0 and falta_d[b] > 0
            if ga == gb and not dois:
                continue
            if dois:
                j.update(gm=None, gv=None, dois=True)
                j["obs"] += "; derrota para os dois (pelas tabelas da Wikipédia e da RSSSF)"
            else:
                venc = a if ga else b
                j["gm"], j["gv"] = (3, 0) if ga else (0, 3)
                j["campo"] = (0, 0)
                j["obs"] += (f"; W.O.: vitória dada ao {venc}, pelas tabelas da Wikipédia e da RSSSF (sem os gols; o 3-0 é o "
                             f"placar do pacote para o W.O.)")
            j.pop("wo_incerto")
            pend.remove(j)
            mudou = True
            break
    for j in pend:
        j.pop("wo_incerto")
        j["especial"] = "n/p"
        j["obs"] += "; o vencedor não sai das tabelas: fica sem placar"
    n_ok = sum(1 for j in e["jogos"] if j["fonte"] == "Wikipédia (matriz)" and "W.O.: vitória dada" in (j["obs"] or ""))
    ocorr.append(f"{n_ok + len(pend)} W.O. sem placar na matriz da Wikipédia (\"–\", com a nota de resultado dado fora "
                 f"de campo): {n_ok} com o vencedor pelas tabelas" + (f", {len(pend)} sem decidir (n/p)" if pend else ""))


def marca_matriz(j: dict, w: dict) -> None:
    """Jogo que entra pela matriz da Wikipédia: a nota dela na observação; W.O. ("+:-", sem os gols nas tabelas) e
    resultado dado fora de campo (pela nota) com a marca "awd"."""
    if w.get("nota"):
        j["obs"] = "; ".join(x for x in (j["obs"], f"nota da matriz da Wikipédia: {w['nota']}") if x)
    if w.get("wo"):
        j["especial"], j["campo"] = "awd", (0, 0)
        venc = j["m"] if j["gm"] > j["gv"] else j["v"]
        j["obs"] += f"; W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+/-\" na matriz; o 3-0 é o placar do pacote)"
    elif w.get("nota") and FORA_DE_CAMPO.search(w["nota"]):
        j["especial"] = "awd"


def caiu_marca(x: dict) -> bool:
    """A marca de rebaixado na tabela da Wikipédia: "R", "REL" ou junto com outra ("R,X" = caiu e desistiu: 2017/18)."""
    return bool({s.strip() for s in (x["status"] or "").split(",")} & {"R", "REL"}) or x["resultado"] in ("R", "REL")


def blocos_da(W: dict, cs: set) -> list[dict]:
    """Blocos da matriz de uma fase: todos com os clubes dela (a liga de 10 tem dois, rodadas 1-18 e 19-36); aceita um clube
    a menos (clube excluído no meio da temporada só está no primeiro)."""
    return [b for b in W["blocos"] if b["clubes"] <= cs and len(b["clubes"]) >= len(cs) - 1]


def separar(jogos: list[dict], so: set) -> tuple[list[dict], list[dict]]:
    """Fase regular (o primeiro jogo de cada par mandante x visitante, pela data, entre os clubes de `so`) e o resto."""
    vistos, regular, resto = set(), [], []
    for j in sorted(jogos, key=lambda j: (j["data"] or "9999", j["rodada"] or 0)):
        if (j["m"], j["v"]) in vistos or not {j["m"], j["v"]} <= so:
            resto.append(j)
        else:
            vistos.add((j["m"], j["v"]))
            regular.append(j)
    return regular, resto


def liga_ogol(t: str, W: dict, jogos: list[dict], ocorr: list[str]) -> dict:
    tbs = [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)]
    sem_cadastro(t, tbs)
    cs_reg = {c for j in jogos if j["regular"] for c in (j["m"], j["v"])}
    maior = max(tbs, key=lambda tb: (len({x["clube"] for x in tb["ativos"]} & cs_reg), len(tb["ativos"])))
    liga = {x["clube"] for x in maior["ativos"]}
    if t in EXCLUIDO_APOS:
        ex_c, ex_r, ex_m = EXCLUIDO_APOS[t]
        ex_js = [j for j in jogos if ex_c in (j["m"], j["v"]) and (j["rodada"] or 99) > ex_r and j["gm"] is not None]
        for j in ex_js:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {ex_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        ocorr.append(f"{len(ex_js)} jogos do {ex_c} depois da {ex_r}ª rodada anulados (n/p, sem placar; o de campo na "
                     f"observação): {ex_m}")
    if t in ANULADOS_OGOL:
        an_c, an_m = ANULADOS_OGOL[t]
        an_js = [j for j in jogos if an_c in (j["m"], j["v"]) and {j["m"], j["v"]} - {an_c} <= liga]
        # (o ogol dá os jogos anulados sem placar, "ANU": o de campo vem das rodadas da RSSSF, entre colchetes; os que a
        # RSSSF não tem com placar não foram jogados e ficam fora do pacote)
        cs_an = liga | {an_c}
        rs_an = {}
        for r in rodadas_rsssf(t):
            a_, b_ = nome_rs_curto(r["a"], cs_an, t), nome_rs_curto(r["b"], cs_an, t)
            if len(a_) == 1 and len(b_) == 1 and an_c in a_ | b_:
                rs_an[(a_.pop(), b_.pop())] = r
        nao_jogados_an = []
        for j in an_js:
            r = rs_an.get((j["m"], j["v"]))
            if j["gm"] is None and (r is None or r["gm"] is None):
                nao_jogados_an.append(j)
                continue
            gm_, gv_ = (j["gm"], j["gv"]) if j["gm"] is not None else (r["gm"], r["gv"])
            fonte_ = "" if j["gm"] is not None else ", pela RSSSF"
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({gm_}-{gv_} em campo{fonte_}): {an_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        for j in nao_jogados_an:
            jogos.remove(j)
            r = rs_an.get((j["m"], j["v"]))
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}, rodada {j['rodada']}): \"{j['ogol']['resultado']}\" no ogol, "
                         + (f"\"n/p\" na RSSSF ({r['nota']})" if r else "sem o jogo na RSSSF") + ": não jogado, fora do pacote")
        an_js = [j for j in an_js if j not in nao_jogados_an]
        liga = liga | {an_c}
        ocorr.append(f"{len(an_js)} jogos do {an_c} anulados (n/p, sem placar; o de campo na observação): {an_m}" if an_js else
                     f"{an_c}: {an_m}; o ogol não tem os jogos dele, e ele fica no fim da classificação, sem números")
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    if fora:
        ocorr.append(f"{len(fora)} jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou "
                     f"play-off com a 2ª divisão), fora do pacote; ex.: {fora[0]['m']} x {fora[0]['v']} ({fora[0]['data']})")
    jogos = [j for j in jogos if j not in fora]
    if t in EXCLUI_CLUBE:
        c, motivo = EXCLUI_CLUBE[t]
        ocorr.append(f"{c}: {motivo}; os {sum(1 for j in jogos if c in (j['m'], j['v']))} jogos dele ficam no pacote")
    fixos = [j for j in jogos if j.get("fase_fixa")]   # desempates, fora da fase regular e dos grupos
    if fixos and t in PLAYOFF_EUROPA:   # o play-off pela vaga na Liga Europa (2019/20): fora do campeonato
        ocorr.append(f"{len(fixos)} jogos do play-off pela vaga europeia (entre o play-off e o play-out, depois da liga), fora "
                     f"do pacote: " + "; ".join(f"{j['m']} x {j['v']} ({j['data']})" for j in fixos))
        jogos = [j for j in jogos if j not in fixos]
        fixos = []
    for j in fixos:
        j["fase"] = j["fase_fixa"]
    base_js = [j for j in jogos if not j.get("fase_fixa")]
    grupos_tb = [tb for tb in tbs if tb is not maior and {x["clube"] for x in tb["ativos"]} < liga]
    if not grupos_tb:
        e = {"fase": "Liga", "grupo": None, "tb": maior, "rs": None, "jogos": base_js, "base": [], "sem_jogos": False}
        formato = "pontos corridos (turno e returno)"
        if fixos:
            formato += "; desempate em jogo extra"
        return {"etapas": [e], "jogos": jogos, "ordem": None, "formato": formato,
                "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": True}
    regular, resto = separar([j for j in base_js if j["regular"]], liga)
    resto += [j for j in base_js if not j["regular"]]
    for j in regular:
        j["fase"] = "Fase regular"
    etapas = [{"fase": "Fase regular", "grupo": None, "tb": maior, "rs": None, "jogos": regular, "base": [],
               "sem_jogos": False}]
    ordem_reg = [x["clube"] for x in maior["ativos"]]
    if t in TRIANGULAR:
        nomes = ["Desempate da final"]
    else:
        nomes = NOMES_GRUPOS
    grupos_tb.sort(key=lambda tb: min(ordem_reg.index(x["clube"]) for x in tb["ativos"]))
    sobra = list(resto)
    for tb, fase in zip(grupos_tb, nomes):
        cs = {x["clube"] for x in tb["ativos"]}
        cand = [j for j in sobra if {j["m"], j["v"]} <= cs]
        js, _ = separar(cand, cs)
        sobra = [j for j in sobra if j not in js]
        for j in js:
            j["fase"] = fase
        # (2009/10: os grupos finais levam só os jogos da fase regular entre os clubes do mesmo grupo)
        base = [j for j in regular if ({j["m"], j["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (j["m"] in cs or j["v"] in cs))]
        etapas.append({"fase": fase, "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": False})
    if sobra:   # jogos entre clubes da 1ª no grupo de acesso e rebaixamento com a 2ª divisão (fora do escopo)
        ocorr.append(f"{len(sobra)} jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de "
                     f"acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: {sobra[0]['m']} x {sobra[0]['v']} "
                     f"({sobra[0]['data']})")
        jogos = [j for j in jogos if j not in sobra]
    ordem = [x["clube"] for nome in nomes for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
    ordem += [c for c in ordem_reg if c not in ordem]
    n_reg = len(maior["ativos"])
    j_reg = round(2 * len(regular) / n_reg) if n_reg else 0
    partes = []
    for e in etapas[1:]:
        n_g = len(e["tb"]["ativos"])
        partes.append(f"o {e['fase'].lower()} ({n_g} clubes, {turnos(n_g, round(2 * len(e['jogos']) / n_g))})")
    formato = (f"fase regular ({turnos(n_reg, j_reg)}, {n_reg} clubes); depois, " + " e ".join(partes) +
               ", com os pontos da fase regular")
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (o grupo do título, depois o grupo inferior, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ 1999/00 a 2010/11: as rodadas da RSSSF
# clube desclassificado com os resultados anulados (os placares entre colchetes na RSSSF): temporada -> (clube, motivo)
ANULADOS_RS: dict[str, tuple[str, str]] = {}


def ler_rs(t: str) -> dict:
    """As tabelas da 1ª divisão na RSSSF no lugar das da Wikipédia (1999/00 a 2010/11 não têm artigo): o mesmo formato de
    ler_wiki (clube, posição, V-E-D, gols, o ajuste de pontos e a marca de rebaixado), sem matriz. A tabela final aparece
    duas vezes na página (no começo e no fim): fica uma."""
    tbs, vistos = [], set()
    for k, linhas in enumerate(tabelas_rsssf(t)):
        chave_ = tuple((x["nome"], x["jogos"], x["pontos"]) for x in linhas)
        if chave_ in vistos:
            continue
        vistos.add(chave_)
        times = []
        for x in linhas:
            c = nome_rs_1(x["nome"], t)
            if c is None:
                raise SystemExit(f"{t}: clube da tabela da RSSSF sem cadastro: {x['nome']}")
            aj = x["pontos"] - (3 * x["vitorias"] + x["empates"])
            times.append({"clube": c, "nome": x["nome"], "nome_wiki": x["nome"], "codigo": f"rs{k}_{x['posicao']}",
                          "posicao": x["posicao"], "vitorias": x["vitorias"], "empates": x["empates"],
                          "derrotas": x["derrotas"], "gols_pro": x["gols_pro"], "gols_contra": x["gols_contra"],
                          "ajuste": aj or None, "nota": None, "hth": None,
                          "status": "R" if re.search(r"(?i)relegated", x["resto"]) else None, "resultado": None,
                          "ativo": True, "bonus": 0, "pk": None, "resto": x["resto"]})
        tbs.append({"times": times, "ativos": list(times), "params": {}, "caminho": [], "inicio": 0,
                    "fonte_nome": "RSSSF", "url": rsssf_url(t)})
    return {"tbs": tbs, "blocos": [], "texto": "", "ident": None, "caminho": lambda _: [], "rsssf": True}


def autores_rs(txt: str | None, gm: int, gv: int) -> list[list[tuple]] | None:
    """Os autores dos gols da linha de baixo da RSSSF ("[Kollari 17, Patoku 21, 59; Zeka 45, Nallbani 69pen]"): os do
    mandante antes do ";". Cada item é "Nome minuto" (o minuto sozinho é outro gol do mesmo jogador), "Nome" (sem o
    minuto), "Nome (2)" (2 gols, sem os minutos), com "pen" ou "(pen)" no pênalti e "og" no contra. Só fica quando os
    gols de cada lado batem com o placar; senão None (o jogo fica sem autores)."""
    if not txt:
        return None
    s = txt.strip().lstrip("[").split("]")[0]
    lados = [x.strip() for x in s.split(";")]
    if gm == 0 and len(lados) == 1:
        lados = [""] + lados
    elif gv == 0 and len(lados) == 1:
        lados = lados + [""]
    if len(lados) != 2:
        return None
    res = []
    for lado, n in zip(lados, (gm, gv)):
        gols, nome = [], None
        for it in [x.strip() for x in lado.split(",") if x.strip()]:
            if "?" in it:
                return None
            m = re.match(r"^(?:(.*?[^\d\s(])\s*)?(?:(\d{1,3})(?:\+(\d+))?'?)?\s*(pen|p|og|o\.g\.)?\s*(?:\((pen|og|\d)\))?$",
                         it, re.I)
            if not m:
                return None
            nm, mi, ac, tipo1, par = m.groups()
            nome = (nm or "").strip() or nome
            if not nome:
                return None
            tipo = (tipo1 or (par if par and not par.isdigit() else "") or "").lower()
            tipo = "penalti" if tipo.startswith("p") else "contra" if tipo.startswith("o") else "normal"
            vezes = int(par) if par and par.isdigit() else 1
            for _ in range(vezes):
                gols.append((nome, int(mi) if mi and vezes == 1 else None, int(ac) if ac and vezes == 1 else None, tipo))
        if len(gols) != n:
            return None
        res.append(gols)
    return res


def turnos(n: int, jogos: int) -> str:
    """"turno e returno", "três turnos"... pelos jogos de cada clube numa liga de n clubes (o mais perto)."""
    k = max(1, round(jogos / max(n - 1, 1)))
    return {1: "turno único", 2: "turno e returno", 3: "três turnos", 4: "quatro turnos"}.get(k, f"{k} turnos")


def liga_rsssf(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """2001/02 a 2006/07: os jogos pelas rodadas da RSSSF (o nome curto entre os clubes da fase: nome_rs_curto), a tabela
    da RSSSF como a publicada. Em 2004/05 e 2005/06, a fase regular (22 rodadas) e os dois grupos finais (rodadas 23 a
    32, com os pontos levados: a tabela deles é acumulada). W.O. ("awd"): o placar dado; o de campo na observação. Jogo
    abandonado e jogado de novo: fica o novo. Os jogos do clube desclassificado (ANULADOS_RS): sem placar (n/p)."""
    rs = rodadas_rsssf(t)
    tbs = W["tbs"]
    regular = tbs[0]
    grupos = [tb for tb in tbs[1:] if len(tb["ativos"]) < len(regular["ativos"])]
    fases = [("Fase regular" if grupos else "Liga", regular)]
    if grupos:
        lider = regular["ativos"][0]["clube"]
        for tb in grupos:
            fases.append(("Grupo do título" if lider in {x["clube"] for x in tb["ativos"]} else "Grupo de rebaixamento", tb))
    secao_fase = {"": fases[0][0], "Championship Playoff": "Grupo do título", "Relegation Playoff": "Grupo de rebaixamento"}
    an_c, an_m = ANULADOS_RS.get(t, ("", ""))
    etapas = []
    for fase, tb in fases:
        etapas.append({"fase": fase, "grupo": None, "tb": tb, "rs": None, "jogos": [], "base": [], "sem_jogos": False})
    por_fase = {e["fase"]: e for e in etapas}
    jogos = []
    for r in rs:
        e = por_fase[secao_fase[r["secao"]]]
        cs = {x["clube"] for x in e["tb"]["ativos"]} | ({an_c} if an_c else set())
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) != 1 or len(b) != 1:
            raise SystemExit(f"{t}: nome da rodada da RSSSF sem um clube só: {r['a']} {sorted(a)} x {r['b']} {sorted(b)} "
                             f"(rodada {r['rodada']})")
        m, v = a.pop(), b.pop()
        obs = []
        if r.get("rodada_pagina") and r["rodada_pagina"] != r["rodada"]:
            obs.append(f"rodada {r['rodada']} (\"Round {r['rodada_pagina']}\" na página): " +
                       (RODADA_PELA_ORDEM.get(t) or RODADA_RS[(t, r['secao'], r['rodada_pagina'])][1]))
        j = {"m": m, "v": v, "nm": r["a"], "nv": r["b"], "gm": r["gm"], "gv": r["gv"], "fase": e["fase"], "grupo": None,
             "rodada": r["rodada"], "data": r["data"], "hora": None, "fonte": "RSSSF", "fonte_id": None, "especial": None,
             "pen": None, "campo": None, "obs": None, "_r": r}
        nota = r["nota"] or ""
        if an_c in (m, v) and (re.search(r"(?i)annul", nota) or r["especial"] == "n/p"):
            j["obs_"] = (f"jogo anulado ({r['gm']}-{r['gv']} em campo): {an_m}" if r["gm"] is not None else
                         f"não jogado ({nota or 'n/p'}): {an_m}")
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        elif r["especial"] == "awd":
            j["especial"] = "awd"
            j["obs_"] = f"resultado decidido fora de campo (RSSSF: \"{nota}\")"
        elif r["especial"] in ("abd", "n/p"):
            # (o abandonado jogado de novo na mesma rodada; o par se enfrenta até 4 vezes, 2 com o mesmo mando)
            de_novo = [k for k in rs if k is not r and (k["a"], k["b"]) == (r["a"], r["b"]) and k["secao"] == r["secao"]
                       and k["gm"] is not None and k["rodada"] == r["rodada"] and r["especial"] == "abd"]
            if de_novo:
                ocorr.append(f"{m} x {v} (rodada {r['rodada']}): abandonado ({nota}) e jogado de novo "
                             f"({de_novo[0]['gm']}-{de_novo[0]['gv']}): fica o jogo novo")
                continue
            j["especial"] = "n/p"
            j["obs_"] = f"sem resultado na RSSSF ({r['especial']}: {nota})"
        elif nota:
            obs.append(f"RSSSF: {nota}")
        if j.get("obs_"):
            obs.insert(0, j.pop("obs_"))
        j["obs"] = "; ".join(obs) or None
        if j["gm"] is not None and not j["especial"]:
            j["autores_rs"] = autores_rs(r["autores"], j["gm"], j["gv"])
        e["jogos"].append(j)
        jogos.append(j)
    if grupos:   # os grupos finais levam os jogos da fase regular (a tabela deles é acumulada, 32 jogos)
        reg = etapas[0]["jogos"]
        for e in etapas[1:]:
            cs = {x["clube"] for x in e["tb"]["ativos"]}
            e["base"] = [j for j in reg if j["m"] in cs or j["v"] in cs]
    # W.O.: as tabelas da RSSSF contam o placar dado, o de campo ou a vitória sem os gols? o que fecha melhor com elas
    for e in etapas:
        pub = {x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}

        def dist(par):
            c_ = calcular(e["base"] + e["jogos"], pts)
            return sum(abs(c_[c][q] - pub[c][q]) for c in par if c in pub for q in range(6))
        for j in e["jogos"]:
            if j["especial"] != "awd" or j["gm"] is None:
                continue
            opcoes = [(None, "o placar dado")] + [((0, 0), "a vitória sem os gols")]
            if j["_r"]["campo"]:
                opcoes.append((j["_r"]["campo"], f"os gols de campo ({j['_r']['campo'][0]}-{j['_r']['campo'][1]})"))
            melhor = min(opcoes, key=lambda o: (j.update(campo=o[0]) or dist((j["m"], j["v"]))))
            j["campo"] = melhor[0]
            if melhor[0] is not None:
                j["obs"] += f"; a tabela da RSSSF conta {melhor[1]}"
    n_tab = sum(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]) // 2
    nd = sum(1 for j in jogos if j["data"])
    ocorr.append(f"RSSSF rodada a rodada: {len(jogos)} jogos ({nd} com a data do dia; os outros só com a rodada, quando a "
                 f"RSSSF dá mais de um dia para ela)")
    if an_c:
        ocorr.append(f"{an_c}: {an_m}; os {sum(1 for j in jogos if an_c in (j['m'], j['v']))} jogos dele ficam no pacote sem "
                     f"placar (n/p), com o de campo na observação, e ele fica no fim da classificação, sem números")
    if grupos:
        formato = ("fase regular; depois, o grupo do título e o de rebaixamento, com os pontos da fase regular; jogos "
                   "pelas rodadas da RSSSF")
    else:
        n_c = len(regular["ativos"])
        formato = f"pontos corridos ({turnos(n_c, max(pub_wiki(x, pts)[0] for x in regular['ativos']))}, {n_c} clubes); "                   f"jogos pelas rodadas da RSSSF" + ("" if nd else " (sem as datas)")
    if t in RODADA_PELA_ORDEM:
        ocorr.append(f"rodadas: {RODADA_PELA_ORDEM[t]}")
    for j in jogos:
        r_ = j.pop("_r", None)
        if r_ and r_.get("data_incerta") and j["data"] == r_["data"]:   # (D-246: o dia com "?" da RSSSF)
            j["_d246"] = True
        if r_ and r_.get("intervalo"):   # (D-228: o intervalo de datas da rodada vai até a gravação das partidas)
            j["_iv"] = r_["intervalo"]
    ordem = None
    if grupos:
        ordem = [x["clube"] for nome in ("Grupo do título", "Grupo de rebaixamento") for e in etapas if e["fase"] == nome
                 for x in e["tb"]["ativos"]]
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "RSSSF (ordem da tabela final" + (", o grupo do título e depois o de rebaixamento)" if grupos
                                                             else ")"),
            "numeros": None, "ogol": False, "n_tab": n_tab}


def _jogador(cel: str) -> str:
    """"{{flagicon|CRO}} [[Ivan Lendrić]]" -> "Ivan Lendrić"; "[[Luka Juričić (footballer)|Luka Juričić]]" -> "Luka
    Juričić" (o artigo sem a desambiguação)."""
    lk = re.search(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]", cel)
    nome = lk.group(1) if lk else limpar(re.sub(r"\{\{[^{}]*\}\}", "", cel))
    return re.sub(r"\s*\([^)]*\)$", "", nome).strip()


def _tabela_artilheiros(t: str, W: dict) -> list[tuple[str, str | None, int]]:
    """As linhas da tabela "Top goalscorers" do artigo: [(jogador, clube, gols)], com os gols repetidos pelo rowspan."""
    txt = W["texto"]
    m = re.search(r"(?im)^=+\s*top (goal)?scorers\s*=+\s*$", txt)
    if not m:
        return []
    sec = txt[m.end():]
    prox = re.search(r"(?m)^=", sec)
    sec = sec[:prox.start()] if prox else sec
    i = sec.find("{|")
    if i < 0:
        return []
    corpo = sec[i:sec.find("\n|}", i)]
    res, gols_span = [], (None, 0)
    for ln in re.split(r"\n\|-[^\n]*", corpo)[1:]:
        cels = []
        for l in ln.strip().split("\n"):
            if not l[:1] in ("|", "!"):
                continue
            for c in l[1:].split("||"):
                c = c.lstrip("!|")
                if re.match(r"^[^|\[\]{}]*=[^|\[\]{}]*\|", c):   # ("align=left|", "rowspan=2|")
                    span = re.search(r'rowspan\s*=\s*"?(\d+)', c.split("|")[0])
                    c = c.split("|", 1)[1]
                else:
                    span = None
                cels.append((c.strip(), int(span.group(1)) if span else 1))
        if not cels or any(re.match(r"(?i)^(rank|player|scorer|club|goals)", c) for c, _ in cels):
            continue
        nums = [(int(limpar(c)), sp) for c, sp in cels if re.fullmatch(r"\d+", limpar(c).strip())]
        txts = [c for c, _ in cels if not re.fullmatch(r"\d+\.?", limpar(c).strip())]
        if len(txts) < 2:
            continue
        jog, clube_txt = txts[0], txts[1]
        lk = re.search(r"\[\[([^\]|]+)", clube_txt)
        clube = (clubes.link(lk.group(1), None, t) if lk else None) or clubes.esd(limpar(clube_txt), t)
        # os gols: a última coluna numérica da linha (a 1ª é a posição) ou a do rowspan de cima
        if len(nums) >= 2 or (nums and len(cels) == 3 and gols_span[1] <= 0):
            g, sp = nums[-1]
            gols_span = (g, sp)
        else:
            g = gols_span[0]
        gols_span = (gols_span[0], gols_span[1] - 1)
        if g is not None:
            res.append((_jogador(jog), clube, g))
    return res


# temporada em que o artilheiro sai da tabela "Top goalscorers" e não da ficha do artigo: temporada -> motivo
ARTILHEIRO_TABELA: dict[str, str] = {}


def artilheiros_wiki(t: str, W: dict, ocorr: list[str]) -> list[dict]:
    """O artilheiro (ou os empatados no 1º lugar): o "top_goalscorer" da ficha do artigo da temporada (nome e gols) e o
    clube pela tabela "Top goalscorers"; sem a ficha, os da tabela com o maior número de gols."""
    tab_ = _tabela_artilheiros(t, W)
    m = re.search(r"\|\s*top_goalscorer\s*=([^\n]*)", W["texto"])
    fonte = f"Wikipédia ({wiki_titulo(t)})"
    # (a ficha vazia ou "TBA": a tabela; a de 2024/25 é de agosto de 2024, do começo da temporada: a tabela)
    if m and (limpar(re.sub(r"<ref.*?(?:</ref>|/>)", "", m.group(1))).strip() in ("", "TBA") or t in ARTILHEIRO_TABELA):
        if t in ARTILHEIRO_TABELA:
            ocorr.append(f"artilheiro: {ARTILHEIRO_TABELA[t]}")
        m = None
    if m:
        v = re.sub(r"<ref.*?(?:</ref>|/>)", "", m.group(1))
        g = re.search(r"\((\d+)\s*(?:goals?)?(?:\s*each)?\)", v)
        nomes = [_jogador(x) for x in re.split(r"<br\s*/?>", re.sub(r"\(\d+\s*(?:goals?)?(?:\s*each)?\)", "", v))
                 if limpar(x).strip()]
        if not g or not nomes:
            ocorr.append(f"artilheiro da ficha do artigo sem ler: {limpar(v)}")
            return []
        res = []
        for n in nomes:
            linha = next((x for x in tab_ if _normal(x[0]) == _normal(n)), None)
            if linha and linha[2] != int(g.group(1)):
                ocorr.append(f"artilheiro: {n} com {g.group(1)} gols na ficha do artigo e {linha[2]} na tabela \"Top "
                             f"goalscorers\" (fica o da ficha)")
            if not linha:
                ocorr.append(f"artilheiro: {n} ({g.group(1)} gols, ficha do artigo) sem a linha na tabela \"Top goalscorers\": "
                             f"sem o clube")
            res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(n, n),
                        "clube": clubes.exibicao(linha[1]) if linha and linha[1] else None, "gols": int(g.group(1)),
                        "fonte": fonte + " ficha e tabela Top goalscorers" if linha else fonte + " ficha"})
        return res
    if not tab_:
        return []
    topo = max(x[2] for x in tab_)
    return [{"temporada": t, "jogador": ARTILHEIROS_NOME.get(n, n), "clube": clubes.exibicao(c) if c else None, "gols": g,
             "fonte": fonte + " tabela Top goalscorers"} for n, c, g in tab_ if g == topo]


# artilheiros da RSSSF (a lista "Topscorers:" da página, com o clube entre parênteses quando há): temporada -> fonte
ARTILHEIROS_RS: dict[str, str] = {}


def artilheiros_rs(t: str) -> list[dict]:
    """O 1º da lista "Topscorers:" da página da RSSSF (sem uso no gib-1: as páginas não têm a lista)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    txt = texto_rsssf(arq)
    mt = re.search(r"(?m)^Topscorers:?\s*$", txt)   # (a lista final; "Topscorers (Apr 17)" de 2005/06 é parcial)
    if not mt:
        return []
    linhas = []
    for l in txt[mt.start():].split("\n")[1:]:
        m = re.match(r"^\s*(\d+)\s+([^(]*?)\s*(?:\(([^)]*)\)?)?\s*$", l)   # ("Kushtrim Munishi(Besiana": sem o fecho)
        if not m:
            if linhas:
                break
            continue
        linhas.append((int(m.group(1)), m.group(2).strip(), m.group(3)))
    if not linhas:
        return []
    topo = linhas[0][0]
    res = []
    for g, nome, cl in linhas:
        if g != topo:
            break
        c = nome_rs_1(cl, t) if cl else None
        res.append({"temporada": t, "jogador": nome, "clube": clubes.exibicao(c) if c else None, "gols": g,
                    "fonte": ARTILHEIROS_RS[t]})
    return res


# ------------------------------------------------------------------ 1907/08 a 1998/99: só o campeão ou só a tabela
# o que se sabe das edições só com o campeão
ANTIGAS_TEXTO = ("só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a "
                 "Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia")
# o que a página da temporada na RSSSF tem, nas edições só com o campeão: temporada -> texto
ANTIGAS_PAGINA = {
    "1907/08": "a página da RSSSF (gib1908.html) só tem o texto: \"League started Oct 1907 with 8 participating clubs\"",
    "1952/53": ("a página da RSSSF (gib53.html) só tem os 2 primeiros jogos (rodadas 1 e 2, com o público) e o campeão; "
                "os 2 jogos entram no pacote, sem a classificação"),
    "1987/88": ("a página da RSSSF (gib88.html) só tem o campeão e o rebaixado (\"Relegated: St Joseph's FC [promoted "
                "again 1988/89 after winning Second Division]\"), sem a tabela"),
}
# pontos por vitória nas tabelas de antes de 1999/00 (conferidos com o V-E-D de cada uma)
PONTOS_ANTIGAS = {"1950/51": 2, "1951/52": 2, "1993/94": 2, "1994/95": 2, "1998/99": 3}
# o que a RSSSF anota em cada tabela: temporada -> texto
NOTA_TABELA = {
    "1950/51": ("Gibraltar United e Europa empataram em pontos no 1º lugar (9) e decidiram o título num jogo extra "
                "(\"Tie-breaker playoff [9-Dec-1950]\": Gibraltar United 3-2 Europa, RSSSF gib51.html)"),
    "1951/52": "o Europa foi campeão invicto (RSSSF, gibchamp.html: \"(unbeaten)\")",
    "1993/94": "a RSSSF (gib94.html) anota \"[1 more goal scored than conceded]\": os gols da tabela não fecham",
    "1994/95": "a RSSSF (gib95.html) dá a tabela como J-Pts (GP-GC) V E D e anota \"Promotion / Relegation unknown\"",
    "1998/99": ("tabela parcial da RSSSF (gib99.html, \"Table:\", atualizada em 25/02/2000): de 10 a 13 jogos por clube, "
                "não a final; o campeão é o da lista de campeões (Manchester United)"),
}
# jogos que a RSSSF dá nas temporadas sem os jogos todos: temporada -> [(fase, data, mandante, visitante, gols, gols,
# público, observação)]
JOGOS_ANTIGAS = {
    "1950/51": [("Desempate do título", "1950-12-09", "Gibraltar United", "Europa", 3, 2, None,
                 "desempate do título (\"Tie-breaker playoff\"), jogo único (RSSSF, gib51.html)")],
    "1952/53": [("Liga", "1952-10-04", "Britannia XI", "St Joseph's", 5, 0, 1613,
                 "rodada 1; o 1º jogo do St Joseph's na 1ª divisão (RSSSF, gib53.html)"),
                ("Liga", "1952-10-10", "St Joseph's", "Gibraltar United", 3, 1, 772, "rodada 2 (RSSSF, gib53.html)")],
}
# rebaixados que a página da RSSSF dá em texto ("Relegated: Sheffield"), nas tabelas antigas sem a temporada seguinte
# com a lista dos clubes
TABELA_9495 = re.compile(r"^\s*(\d+)\.\s*(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+\(\s*(\d+)\s*-\s*(\d+)\)\s+(\d+)\s+(\d+)\s+(\d+)\s*(.*)$")


def tabela_antiga(t: str) -> list[dict]:
    """A tabela final da RSSSF de uma temporada antiga: o formato comum (rsssf_gib.tabelas) e o de 1994/95 ("15-21 (36-15)
    8 5 2": jogos-pontos, gols e V E D)."""
    txt = texto_rsssf(DADOS / "rsssf" / f"{rsssf_nome(t)}.html")
    if t == "1994/95":
        res = []
        for l in txt.split("\n"):
            m = TABELA_9495.match(l)
            if m:
                pos, nome, j, p, gp, gc, v, e, d, resto = m.groups()
                res.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v),
                            "empates": int(e), "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc),
                            "pontos": int(p), "resto": resto.strip()})
        return res
    return rsssf_gib.tabelas(rsssf_gib.trecho(txt))[0]


def rebaixados_texto(t: str) -> set:
    """Os clubes da linha "Relegated: ..." da página da RSSSF (1993/94: "Relegated: Sheffield")."""
    txt = texto_rsssf(DADOS / "rsssf" / f"{rsssf_nome(t)}.html")
    res = set()
    for m in re.finditer(r"(?m)^\s*Relegated:\s*([^\[\n]+)", txt):
        for n in re.split(r",| and ", m.group(1)):
            c = nome_rs_1(n.strip(), t)
            if c:
                res.add(c)
    return res


def montar_antigas(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict, clubes_de: dict) -> list[tuple]:
    """1907/08 a 1998/99. Só o campeão da lista da RSSSF (sem classificação no pacote: o carregador põe o campeão em 1º; em
    1984/85, o co-campeão), e os 2 jogos de 1952/53. 1950/51, 1951/52, 1993/94, 1994/95 e 1998/99 (parcial): só a tabela
    final da RSSSF (a classificação com os números publicados), e o desempate do título de 1950/51. Uma fonte só para a
    tabela: não há outra para conferir (fica sem conferência, com as contas internas no relatório). Rebaixado: quem não está
    na temporada seguinte, quando ela tem a lista dos clubes (1993/94 e 1998/99); senão, só o que a RSSSF diz em texto."""
    linhas_rel = []

    def jogos_da(t: str, cs: set | None) -> list[dict]:
        res = []
        for k, (fase, d, m, v, gm, gv, pub, obs) in enumerate(JOGOS_ANTIGAS.get(t, []), 1):
            if cs is not None and not {m, v} <= cs:
                raise SystemExit(f"{t}: jogo da RSSSF com clube fora da tabela: {m} x {v}")
            for c in (m, v):   # (o nome da página: "Britannia" é o Britannia XI)
                nomes[c][f"rsssf:{'Britannia' if c == 'Britannia XI' else c}"].add(t)
            res.append({"id": f"{t.replace('/', '-')}-{k:04d}", "temporada": t, "fase": fase, "grupo": None,
                        "rodada": int(re.search(r"rodada (\d+)", obs).group(1)) if "rodada" in obs else None,
                        "data": d, "hora": None, "mandante": clubes.exibicao(m), "visitante": clubes.exibicao(v),
                        "gols_mandante": gm, "gols_visitante": gv, "penaltis_mandante": None, "penaltis_visitante": None,
                        "resultado_especial": None, "estadio": None, "cidade": None, "publico": pub, "fonte": "RSSSF",
                        "fonte_id": None, "gols_texto": None, "observacao": obs, "arbitro": None, "_derrota_dois": False})
        return res
    for t in ANTIGAS:
        nome = camp_rs[t]
        c = nome_rs_1(nome, t)
        if c is None:
            raise SystemExit(f"{t}: campeão da RSSSF sem cadastro: {nome}")
        nomes[c][f"rsssf:{nome}"].add(t)
        co = None
        if t in CO_RSSSF:
            co = nome_rs_1(CO_RSSSF[t], t)
            nomes[co][f"rsssf:{CO_RSSSF[t]}"].add(t)
        txt_t = ANTIGAS_PAGINA.get(t) or ANTIGAS_TEXTO
        ocorr[t].append(txt_t)
        if t in EDICAO_NOTA:
            ocorr[t].append(EDICAO_NOTA[t])
        jogos = jogos_da(t, None)
        tab["partidas"] += jogos
        if jogos:
            tab["fases"].append({"temporada": t, "ordem": 1, "fase": "Liga", "tipo": "liga", "num_grupos": None,
                                 "formato_serie": "pontos_corridos", "criterio": "pontos"})
            ocorr[t].append(f"{len(jogos)} jogos da RSSSF: " + "; ".join(f"{p['mandante']} {p['gols_mandante']}-"
                                                                       f"{p['gols_visitante']} {p['visitante']} ({p['data']})"
                                                                       for p in jogos))
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": None, "pontos_vitoria": None, "pontos_empate": None, "pontos_derrota": None,
            "formato": "liga em pontos corridos; só o campeão (sem a tabela" + (" e com 2 jogos)" if jogos else
                                                                               " nem os jogos)"),
            "campeao": clubes.exibicao(c), "vice": None, "co_campeao": clubes.exibicao(co) if co else None,
            "fontes": "RSSSF", "observacao": "; ".join(x for x in (EDICAO_NOTA.get(t), txt_t) if x), "oficial": None})
        gols = sum(p["gols_mandante"] + p["gols_visitante"] for p in jogos)
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None, "tabelas_conferidas": 0,
                                   "tabelas_divergentes": 0, "gols": gols, "gols_com_autor": 0,
                                   "observacao": f"só o campeão ({clubes.exibicao(c)}"
                                                 + (f" e {clubes.exibicao(co)}, título dividido" if co else "")
                                                 + f"); lista da RSSSF: {nome}" + (f" e {CO_RSSSF[t]}" if co else "")})
        linhas_rel.append((t, 0, len(jogos), gols, 0, 0, 0,
                           clubes.exibicao(c) + (f" e {clubes.exibicao(co)}" if co else ""), ""))
        print(f"{t}: só o campeão, {c}" + (f" e {co}" if co else ""), flush=True)
    seguintes = {"1950/51": "1951/52", "1993/94": "1994/95", "1998/99": SO_RSSSF[0]}
    for t in SO_TABELA:
        pv = PONTOS_ANTIGAS[t]
        tb = tabela_antiga(t)
        for i, x in enumerate(tb, 1):   # (o empatado sem a posição na página, como o Europa de 1950/51: a ordem da tabela)
            x["posicao"] = i
        url = rsssf_url(t)
        cs = []
        for x in tb:
            c = nome_rs_1(x["nome"], t)
            if c is None:
                raise SystemExit(f"{t}: clube da tabela da RSSSF sem cadastro: {x['nome']}")
            x["clube"] = c
            cs.append(c)
            nomes[c][f"rsssf:{x['nome']}"].add(t)
        clubes_de[t] = set(cs)
        prox = seguintes.get(t)
        seguinte = (clubes_de.get(prox) or {nome_rs_1(y["nome"], prox) for y in tabela_antiga(prox)}) if prox else None
        # as contas da tabela (uma fonte só): J = V + E + D, pontos = pv V + E, gols pró = gols contra
        contas = []
        for x in tb:
            if x["jogos"] != x["vitorias"] + x["empates"] + x["derrotas"]:
                contas.append(f"{x['clube']}: {x['jogos']} jogos e {x['vitorias']}-{x['empates']}-{x['derrotas']}")
            if x["pontos"] != pv * x["vitorias"] + x["empates"]:
                contas.append(f"{x['clube']}: {x['pontos']} pontos e o V-E-D dá {pv * x['vitorias'] + x['empates']}")
        gp, gc = sum(x["gols_pro"] for x in tb), sum(x["gols_contra"] for x in tb)
        v, d = sum(x["vitorias"] for x in tb), sum(x["derrotas"] for x in tb)
        if gp != gc:
            contas.append(f"a soma dos gols pró ({gp}) não é a dos gols contra ({gc})")
        if v != d:
            contas.append(f"a soma das vitórias ({v}) não é a das derrotas ({d})")
        ocorr[t].append(f"tabela final da RSSSF ({pv} pontos por vitória; uma fonte só, sem outra para conferir): " +
                        ("as contas fecham (jogos, pontos, gols e vitórias x derrotas)" if not contas else
                         "as contas não fecham — " + "; ".join(contas)))
        if t in NOTA_TABELA:
            ocorr[t].append(NOTA_TABELA[t])
        jogos = jogos_da(t, set(cs))
        tab["partidas"] += jogos
        rebaixados = set()
        if seguinte is not None:
            for c in cs:
                if c not in seguinte:
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            ocorr[t].append(f"rebaixados (não estão em {prox}): {', '.join(sorted(rebaixados)) or '—'}")
        else:
            rebaixados = rebaixados_texto(t)
            ocorr[t].append("rebaixados: a temporada seguinte só tem o campeão; " +
                            (f"os da página da RSSSF ({', '.join(sorted(rebaixados))})" if rebaixados else
                             "a RSSSF não dá nenhum"))
        texto_reb = rebaixados_texto(t)
        if texto_reb and texto_reb != rebaixados:
            ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes dos da página da RSSSF "
                            f"({', '.join(sorted(texto_reb))})")
        campeao = nome_rs_1(camp_rs[t], t)
        if campeao != tb[0]["clube"] and t != "1950/51":
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {camp_rs[t]} (tabela: {tb[0]['clube']})")
        for x in tb:
            aj = x["pontos"] - (pv * x["vitorias"] + x["empates"])
            obs = ["números da tabela publicada (sem os jogos)"]
            if t == "1950/51" and x["clube"] in ("Gibraltar United", "Europa"):
                obs.append("1º lugar decidido no desempate (Gibraltar United 3-2 Europa, 09/12/1950)")
            if t == "1998/99":
                obs.append("tabela parcial (de 10 a 13 jogos por clube)")
            if (t, x["clube"]) in NAO_REBAIXADOS:
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, x['clube'])]}")
            tab["classificacao_final"].append({
                "temporada": t, "posicao": x["posicao"], "clube": clubes.exibicao(x["clube"]), "jogos": x["jogos"],
                "vitorias": x["vitorias"], "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"],
                "gols_contra": x["gols_contra"], "pontos": x["pontos"], "ajuste_pontos": aj,
                "situacao": "campeao" if x["clube"] == campeao else "rebaixado" if x["clube"] in rebaixados else None,
                "fonte": "RSSSF (tabela final)" if t != "1998/99" else "RSSSF (tabela parcial)",
                "observacao": "; ".join(obs)})
            tab["tabelas_publicadas"].append({
                "temporada": t, "fase": "Liga", "grupo": None, "posicao": x["posicao"], "nome_fonte": x["nome"],
                "clube": clubes.exibicao(x["clube"]), "jogos": x["jogos"], "vitorias": x["vitorias"],
                "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"],
                "gols_contra": x["gols_contra"], "pontos": x["pontos"], "fonte": url})
        n = len(tb)
        vice = next(x["clube"] for x in tb if x["clube"] != campeao)
        tab["fases"].append({"temporada": t, "ordem": 1, "fase": "Liga", "tipo": "liga", "num_grupos": None,
                             "formato_serie": "pontos_corridos", "criterio": "pontos (a ordem da tabela publicada)"})
        if any(p["fase"] == "Desempate do título" for p in jogos):
            tab["fases"].append({"temporada": t, "ordem": 2, "fase": "Desempate do título", "tipo": "mata_mata",
                                 "num_grupos": None, "formato_serie": "jogo_unico", "criterio": "jogo único"})
        jpc = max(x["jogos"] for x in tb)
        formato = (f"pontos corridos ({turnos(n, jpc) + ', ' if t != '1998/99' else ''}{n} clubes); " +
                   ("só uma tabela parcial (RSSSF)" if t == "1998/99" else "só a tabela final (RSSSF)") +
                   ("; desempate do título em jogo extra" if t == "1950/51" else ""))
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": n, "pontos_vitoria": pv, "pontos_empate": None, "pontos_derrota": None,
            "formato": formato, "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(vice), "co_campeao": None,
            "fontes": "RSSSF", "observacao": "; ".join(x for x in (EDICAO_NOTA.get(t), NOTA_TABELA.get(t)) if x) or None,
            "oficial": None})
        gols = sum(p["gols_mandante"] + p["gols_visitante"] for p in jogos)
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None, "tabelas_conferidas": 0,
                                   "tabelas_divergentes": 0, "gols": gols, "gols_com_autor": 0,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {camp_rs[t]}; só a "
                                                 f"tabela {'parcial' if t == '1998/99' else 'final'} da RSSSF (sem outra "
                                                 f"fonte para conferir)"})
        linhas_rel.append((t, n, len(jogos), gols, 0, 0, 0, clubes.exibicao(campeao), ""))
        print(f"{t}: tabela final, {n} clubes, {len(jogos)} jogos, campeão {campeao}", flush=True)
    return linhas_rel


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    fd = football_data()
    espn = carregar_espn()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}
    fichas_sem = Counter()   # jogos com a ficha do ogol cujos gols não batem com o placar do pacote

    wikis = {t: ler_rs(t) if t in SO_RSSSF else ler_wiki(t) for t in LIGA}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    for t, (c, _) in ANULADOS_RS.items():   # (o desclassificado de 2003/04 não está na tabela da RSSSF, mas jogou a liga)
        clubes_de[t].add(c)
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"gib1_{t.replace('/', '-')}.json").exists()}
    ogol = {t: js for t, js in ogol.items() if js}
    # clube que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt): o membro da família que está nas
    # tabelas da temporada
    for t, js in ogol.items():
        cs = clubes_de.get(t, set())
        for j in js:
            for k in ("m", "v"):
                if cs and j[k] not in cs:
                    alt = [c for c in clubes.familia(j[k]) if c in cs]
                    if len(alt) == 1:
                        j[k] = alt[0]
    if PROXIMA in ogol:
        clubes_de[PROXIMA] = {c for j in ogol[PROXIMA] for c in (j["m"], j["v"])}
    for t, lista in EXTRAS_OGOL.items():
        for d, m, v, gm, gv, fase, obs, fonte in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)
    linhas_rel += montar_antigas(tab, nomes, ocorr, camp_rs, clubes_de)   # (1991/92 a 2000/01)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        if t in MATRIZ_COM_DATAS_OGOL:
            # fases que o ogol não separa (a rodada recomeça em "R1" na 2ª fase): base na matriz da Wikipédia, que separa as
            # fases; data e hora do ogol, pelo par e pelo placar (um jogo só)
            est = liga_wiki_fases(t, W, pts, ocorr[t])
            usados_og: set = set()
            for j in est["jogos"]:
                cand = [o for o in ogol.get(t, []) if (o["m"], o["v"], o["gm"], o["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
                        and id(o) not in usados_og]
                if len(cand) == 1:
                    usados_og.add(id(cand[0]))
                    j["data"], j["hora"] = cand[0]["data"], cand[0]["hora"]
                    j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", cand[0]["fonte_id"]
            sem_d = [j for j in est["jogos"] if not j["data"]]
            if sem_d:
                ocorr[t].append(f"{len(sem_d)} jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data "
                                f"(ex.: {sem_d[0]['m']} x {sem_d[0]['v']} {sem_d[0]['gm']}-{sem_d[0]['gv']})")
        elif t in ogol:
            # jogos que o ogol não tem e o football-data tem (grupos de classificação de 2016/17): entram pelo football-data
            for x in fd.get(t, []) if t in COMPLETA_FD else []:
                if x["m"] is None or x["v"] is None:
                    continue
                d = date.fromisoformat(x["data"])
                if any((j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] and
                       abs((date.fromisoformat(j["data"]) - d).days) <= 2 for j in ogol[t]):
                    continue
                ogol[t].append({"data": x["data"], "hora": None, "m": x["m"], "v": x["v"], "nm": x["nm"], "nv": x["nv"],
                                "gm": x["gm"], "gv": x["gv"], "rodada": None, "fonte": "football-data", "fonte_id": None,
                                "ogol": {"fase": "", "resultado": "", "id": None}, "fase": "Liga", "grupo": None,
                                "especial": None, "obs": "jogo que o ogol não tem: placar e data do football-data", "pen": None})
                ocorr[t].append(f"{x['m']} x {x['v']} ({x['data']}): o ogol não tem o jogo; entra {x['gm']}-{x['gv']} pelo "
                                f"football-data")
            rsssf_no_ogol(t, ogol[t], clubes_de[t], ocorr[t])   # (o W.O. e o jogo que o ogol não tem, pela RSSSF)
            for j in ogol[t]:
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'ogol' if j['fonte'] == 'ogol' else 'rsssf'}:{j['n' + lado]}"].add(t)
            est = liga_ogol(t, W, ogol[t], ocorr[t])
        elif t in SO_RSSSF:   # 2001/02 a 2006/07: as rodadas da RSSSF (sem artigo na Wikipédia)
            est = liga_rsssf(t, W, pts, ocorr[t])
        else:   # 2007/08 a 2015/16: a matriz da Wikipédia
            est = liga_wiki(t, W, pts, ocorr[t])
        # (pontos corridos em três ou quatro turnos: de 2018/19 a 2024/25, 33 rodadas; 2025/26, 36; 2019/20 parou na 22ª)
        if est["ogol"] and len(est["etapas"]) == 1 and est["formato"].startswith("pontos corridos (turno e returno)"):
            n_ = len(est["etapas"][0]["tb"]["ativos"])
            k_ = 3 if t in INTERROMPIDA else round(len(est["jogos"]) / (n_ * (n_ - 1) / 2))
            if k_ != 2:
                est["formato"] = est["formato"].replace("(turno e returno)", f"({ {3: 'três', 4: 'quatro'}[k_]} turnos)")
        if t in FASE_NACIONAL:   # depois da liga de Budapeste: os jogos da fase nacional, fora da tabela
            est["jogos"] = list(est["jogos"])   # a lista da liga (a da conferência) fica sem eles
            for fase, m, v, gm, gv, obs in FASE_NACIONAL[t]:
                est["jogos"].append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase, "grupo": None,
                                     "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                                     "especial": None, "pen": None,
                                     "obs": "; ".join(x for x in (obs, "sem data; mando não informado (a ordem é a da "
                                                                       "RSSSF)") if x)})
            # a classificação é só a da liga de Budapeste: os clubes do interior jogaram só a fase nacional, uma fase à parte
            # (D-72, HUN1-013)
            est["formato"] += ("; depois, a fase nacional contra os campeões do interior (RSSSF), uma fase à parte, fora "
                               "dos números da liga")
            est["fonte_ordem"] = "Wikipédia (ordem oficial da liga de Budapeste)"
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        # (cada fase com a tabela da RSSSF do mesmo tamanho que casa: os dois grupos; a fase regular, o play-off e o
        # play-out desde 2015/16)
        # (2001/02 a 2006/07: a tabela da RSSSF já é a publicada da edição, sem outra para conferir)
        livres = [] if t in SO_RSSSF else tabelas_rsssf(t)
        url_rs = (pagina_rsssf(t) or ("", ""))[1]
        e0_ = max(etapas, key=lambda e: len(e["tb"]["ativos"]), default=None)
        for e_ in sorted(etapas, key=lambda e: -len(e["tb"]["ativos"])):
            if e_["rs"] or e_["sem_jogos"]:
                continue
            faltam = []
            # (as tabelas que casam pelo nome: a de números mais iguais aos da Wikipédia. Nos anos da IA e da IB, o outono e
            # a primavera têm quase os mesmos clubes)
            casadas = []
            for k_, tr in enumerate(livres):
                if len(tr) != len(e_["tb"]["ativos"]):
                    continue
                f_ = []
                ok = casar_tabela.casar(tr, e_["tb"]["ativos"],
                                        lambda n: set(clubes.familia(nome_rs_1(n, t))) if nome_rs_1(n, t) else set(),
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
                if ok:
                    pw_ = {y["clube"]: pub_wiki(y, pts)[1:6] for y in e_["tb"]["ativos"]}
                    casadas.append((-sum(pub_rs(x)[1:6] == pw_.get(x["clube"]) for x in ok), k_, ok))
                faltam = faltam or f_
            if casadas:
                _, k_, ok = min(casadas, key=lambda c_: c_[:2])
                e_["rs"], e_["fonte_rs"] = ok, url_rs
                livres.pop(k_)
            if not e_["rs"] and e_ is e0_ and t not in SO_RSSSF:
                ocorr[t].append("tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)"
                                + (f": {', '.join(faltam)}" if faltam else ""))
        mz_w = defaultdict(list)
        pen_w = {}
        for b in W["blocos"]:
            for w in b["jogos"]:
                mz_w[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                if w["pen"]:
                    pen_w[(w["m"], w["v"])] = w["pen"]

        if era_ogol:
            e0 = etapas[0]
            # ---- decididos fora de campo (sem placar no ogol): placar da matriz da Wikipédia
            nao_jogados = []
            for j in jogos:
                if j.get("especial") == "n/p":   # (os anulados, sem placar de propósito)
                    continue
                chave_d = (t, j["m"], j["v"], j["data"]) if (t, j["m"], j["v"], j["data"]) in DECIDIDOS else (t, j["m"], j["v"])
                if chave_d in DECIDIDOS and len(chave_d) == 4 and not j.get("especial"):
                    j["gm"], j["gv"], motivo = DECIDIDOS[chave_d]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
                    continue
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA:
                    continue
                if (t, j["m"], j["v"]) in DECIDIDOS:
                    j["gm"], j["gv"], motivo = DECIDIDOS[(t, j["m"], j["v"])]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    continue
                # a matriz da fase do jogo (todos os blocos dela: 1-18 e 19-36 na liga de 10), sem o placar dos outros
                # jogos do mesmo par nessa fase
                e_j = next((e for e in etapas if j in e["jogos"]), etapas[0])
                cs_e = {x["clube"] for x in e_j["tb"]["ativos"]}
                cand = [(w["gm"], w["gv"]) for b in blocos_da(W, cs_e) for w in b["jogos"]
                        if (w["m"], w["v"]) == (j["m"], j["v"])] or list(mz_w.get((j["m"], j["v"]), []))
                for k in e_j["jogos"]:
                    if k is not j and (k["m"], k["v"]) == (j["m"], j["v"]) and k["gm"] is not None and (k["gm"], k["gv"]) in cand:
                        cand.remove((k["gm"], k["gv"]))
                if not cand and j["ogol"]["resultado"] == "ANU":   # não jogado e fora das tabelas (2014/15)
                    nao_jogados.append(j)
                    continue
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                j["especial"] = "awd"
                j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar "
                            f"oficial pela matriz da Wikipédia")
                w_ = next((w for b in blocos_da(W, cs_e) for w in b["jogos"]
                           if (w["m"], w["v"], w["gm"], w["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])), None)
                if w_:   # a nota da matriz e o W.O. sem gols ("+/-")
                    marca_matriz(j, w_)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
            for j in nao_jogados:   # "ANU" sem o jogo na matriz nem nas tabelas: não houve
                jogos.remove(j)
                for e in etapas:
                    if j in e["jogos"]:
                        e["jogos"].remove(j)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}, rodada {j['rodada']}): \"ANU\" no ogol, sem o jogo na matriz "
                                f"da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote")
            for j in jogos:
                mesa = MESA.get((t, j["m"], j["v"], j["data"]))
                if mesa:
                    venc, cm, cv, motivo = mesa
                    j["campo"] = (cm, cv)
                    j["gm"], j["gv"] = (3, 0) if venc == j["m"] else (0, 3)
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
            if t in PENALTIS:
                for j in jogos:
                    if j["gm"] == j["gv"] and (j["m"], j["v"]) in pen_w:
                        j["pen"] = pen_w[(j["m"], j["v"])]
                sem = [j for j in jogos if j["gm"] == j["gv"] and not j["pen"]]
                pk = {x["clube"]: x["pk"][0] or 0 for x in e0["tb"]["ativos"] if x["pk"]}
                feitas = Counter(j["m"] if j["pen"][0] > j["pen"][1] else j["v"] for j in jogos if j["pen"])
                for j in sem:   # o vencedor pela contagem de vitórias nos pênaltis da tabela
                    falta_m, falta_v = pk.get(j["m"], 0) - feitas[j["m"]], pk.get(j["v"], 0) - feitas[j["v"]]
                    if (falta_m, falta_v) in ((1, 0), (0, 1)) and sum(1 for k in sem if j["m"] in (k["m"], k["v"])) == 1:
                        j["pen_venc"] = j["m"] if falta_m else j["v"]
                        j["obs"] = (f"empate; {j['pen_venc']} venceu nos pênaltis (pela contagem da tabela da Wikipédia; o "
                                    f"placar dos pênaltis não está nas fontes)")
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia; "
                                        f"{j['pen_venc']} venceu, pela contagem da tabela")
                    else:
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia")
            for m, v, fase, motivo in DERROTA_DOIS.get(t, []):
                e_ = next(e for e in etapas if e["fase"] == fase)
                j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": fase, "grupo": None, "rodada": None,
                     "data": None, "hora": None, "fonte": "Wikipédia (tabela)", "fonte_id": None, "especial": "awd", "pen": None,
                     "obs": f"derrota para os dois: {motivo}", "dois": True}
                e_["jogos"].append(j)
                jogos.append(j)
                ocorr[t].append(f"{m} x {v}: derrota para os dois ({motivo})")
            mz_reg = defaultdict(list)
            for e in etapas:
                blocos_e = blocos_da(W, {x["clube"] for x in e["tb"]["ativos"]})
                for w in (w for b in blocos_e for w in b["jogos"]):
                    if e is e0:
                        mz_reg[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                    if not (w["nota"] and re.search(r"(?i)awarded|walk ?over|forfeit", w["nota"])):
                        continue
                    par = [j for j in e["jogos"] if (j["m"], j["v"]) == (w["m"], w["v"])]
                    if any(j["especial"] and (j["gm"], j["gv"]) == (w["gm"], w["gv"]) for j in par):
                        continue   # já resolvido (jogo sem placar no ogol)
                    cand = [j for j in par if not j["especial"]]
                    orig = re.search(r"(?i)original (?:result|score)(?: was)?:?\s*(\d+)\s*[–-]\s*(\d+)", w["nota"])
                    if len(cand) > 1 and orig:   # o jogo do par com o placar de campo da nota
                        cand = [j for j in cand if (j["gm"], j["gv"]) == (int(orig.group(1)), int(orig.group(2)))]
                    if len(cand) != 1:
                        continue
                    j = cand[0]
                    if (j["gm"], j["gv"]) != (w["gm"], w["gv"]):
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {w['gm']}-{w['gv']}, decidido fora de campo "
                                        f"(nota da matriz da Wikipédia); o ogol dá {j['gm']}-{j['gv']}")
                    j["gm"], j["gv"], j["especial"] = w["gm"], w["gv"], "awd"
                    j["obs"] = "resultado decidido fora de campo pela federação (nota da matriz da Wikipédia)"
            if not mz_reg:
                mz_reg = mz_w
            # trava (do isr-1): as trocas pela matriz (mando, placar, W.O.) só ficam se melhoram a conferência da temporada
            # inteira com a tabela da Wikipédia (a matriz de três e quatro turnos confunde o casamento jogo a jogo)
            CAMPOS_ = ("m", "v", "nm", "nv", "gm", "gv", "especial", "obs", "campo", "trocado")
            foto_ = [(j, {k: j.get(k) for k in CAMPOS_}) for j in jogos]
            n_oc_ = len(ocorr[t])
            pub_e0_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}

            def dist_total_():
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - v[q]) for c, v in pub_e0_.items() for q in range(6))
            d_ogol_ = dist_total_()
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            for par in dict.fromkeys(frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"):
                js_par = [j for j in jogos if j["fonte"] == "ogol" and j["fase"] in ("Liga", "Fase regular") and not j["especial"]
                          and frozenset((j["m"], j["v"])) == par and j["gm"] is not None and not j.get("mando_certo")]
                if len(par) != 2 or not js_par:
                    continue
                a_, b_ = sorted(par)
                mz_p = Counter((m, v, gm, gv) for m, v in ((a_, b_), (b_, a_)) for gm, gv in mz_reg.get((m, v), []))
                og_p = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in js_par)
                if og_p == mz_p or sum(og_p.values()) != sum(mz_p.values()):
                    continue
                for j in js_par:
                    sobra_og, falta_og = og_p - mz_p, mz_p - og_p
                    k = (j["m"], j["v"], j["gm"], j["gv"])
                    if not sobra_og[k]:
                        continue
                    for novo, como in (((j["v"], j["m"], j["gv"], j["gm"]), "mando"),
                                       ((j["v"], j["m"], j["gm"], j["gv"]), "mando e placar")):
                        if falta_og[novo]:
                            og_p[k] -= 1
                            og_p[novo] += 1
                            j["obs"] = "; ".join(x for x in (j["obs"], f"{como} da matriz da Wikipédia (o par invertido, com o "
                                                             f"mesmo placar); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}") if x)
                            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {novo[0]} {novo[2]}-{novo[3]} {novo[1]} "
                                            f"({como} da matriz da Wikipédia); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}")
                            j["m"], j["v"], j["gm"], j["gv"] = novo
                            j["nm"], j["nv"] = j["nv"], j["nm"]
                            j["trocado"] = True
                            break
            # ---- RSSSF: tabela e jogos da página da temporada (desde 1998)
            # (os nomes curtos da RSSSF, entre os clubes da temporada: nome_rs_curto; só os de um clube só)
            cs_rs = {x["clube"] for e_ in etapas for x in e_["tb"]["ativos"]}
            rs_jogos = []
            for r in rodadas_rsssf(t):
                a_, b_ = nome_rs_curto(r["a"], cs_rs, t), nome_rs_curto(r["b"], cs_rs, t)
                if len(a_) == 1 and len(b_) == 1:
                    rs_jogos.append({"cm": a_.pop(), "cv": b_.pop(), "gm": r["gm"], "gv": r["gv"], "m": r["a"], "v": r["b"]})
            if rs_jogos:
                pares = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos)
                iguais = sum(1 for x in rs_jogos if pares[(x["cm"], x["cv"], x["gm"], x["gv"])])
                if iguais < 0.9 * len(rs_jogos):
                    ocorr[t].append(f"jogos da página da RSSSF fora da conferência: só {iguais} de {len(rs_jogos)} batem com o "
                                    f"ogol (a página mistura outras competições ou a leitura falhou)")
                    rs_jogos = []
            # ---- ogol x matriz da Wikipédia: placar diferente; fica a matriz quando fecha melhor com as tabelas ou, empatada,
            # quando o football-data ou a RSSSF concordam com ela
            fd_idx = defaultdict(list)
            for x in fd.get(t, []):
                fd_idx[(x["m"], x["v"])].append((x["gm"], x["gv"]))
            rs_idx = defaultdict(list)
            for x in rs_jogos:
                rs_idx[(x["cm"], x["cv"])].append((x["gm"], x["gv"]))
            pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}]
            if e0["rs"]:
                pubs.append({x["clube"]: pub_rs(x)[:6] for x in e0["rs"]})

            def distancia(cs, qs=range(6)):
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs if c in p_ for q in qs)
            difs = defaultdict(list)
            mudados = []
            for j in jogos:
                pl = mz_reg.get((j["m"], j["v"]))
                if not (j["fase"] in ("Liga", "Fase regular") and j["fonte"] == "ogol" and not j["especial"] and pl
                        and (j["gm"], j["gv"]) not in pl):
                    continue
                if len(pl) == 1:
                    j["_mz"] = pl[0]
                else:   # liga de três turnos (2 jogos do par na matriz): só quando sobra um placar de cada lado
                    og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"])
                                 and k["fase"] == j["fase"])
                    falta, sobra = Counter(pl) - og, og - Counter(pl)
                    if sum(falta.values()) != 1 or sum(sobra.values()) != 1:
                        continue
                    j["_mz"] = next(iter(falta))
                difs[frozenset((j["m"], j["v"]))].append(j)
            # (duas passadas: a troca de um par pode depender da de outro, como o Partizan com o OFK e com o Radnički Niš
            # em 1999/00)
            for _passada in range(2):
                for par, js in difs.items():
                    for grupo_js in ([js] if len(js) > 1 else []) + [[j] for j in js]:
                        if any(j.get("trocado") for j in grupo_js):
                            continue
                        antes = distancia(tuple(par))
                        antes_res = distancia(tuple(par), (1, 2, 3))
                        velhos = [(j["gm"], j["gv"]) for j in grupo_js]
                        for j in grupo_js:
                            j["gm"], j["gv"] = j["_mz"]
                        d = distancia(tuple(par))
                        # W.O. dos primeiros anos: o ogol dá 3-0 e a matriz o placar de campo; as tabelas contam os gols de campo
                        # e a vitória dada pela federação. Fica o 3-0 (o resultado que vale), com o placar de campo na observação
                        if all(vp in ((3, 0), (0, 3)) for vp in velhos) and antes_res < distancia(tuple(par), (1, 2, 3)):
                            campos = [(j["gm"], j["gv"]) for j in grupo_js]
                            for j, vp, campo in zip(grupo_js, velhos, campos):
                                j["gm"], j["gv"], j["especial"], j["trocado"], j["campo"] = vp[0], vp[1], "awd", True, campo
                            # os gols das tabelas: os de campo (W.O. dos primeiros anos) ou os do 3-0 (placar de campo)
                            com_campo = distancia(tuple(par), (4, 5))
                            for j in grupo_js:
                                j["campo"] = None
                            usa_campo = com_campo < distancia(tuple(par), (4, 5))
                            if not usa_campo:
                                # as tabelas contam os gols do 3-0: é o placar de campo, e a matriz está errada (1960/61
                                # Schwechat 3-0 LASK, 1924/25 Hakoah 3-0 Amateure, pela RSSSF); W.O. assim vai em DECIDIDOS
                                for j, vp, campo in zip(grupo_js, velhos, campos):
                                    j["especial"] = None
                                    j["obs"] = f"placar do ogol, que fecha com as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}"
                                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (ogol), que fecha com "
                                                    f"as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}")
                                continue
                            for j, vp, campo in zip(grupo_js, velhos, campos):
                                j["campo"] = campo
                                j["obs"] = (f"resultado decidido fora de campo ({vp[0]}-{vp[1]} no ogol); placar de campo "
                                            f"{campo[0]}-{campo[1]} pela matriz da Wikipédia, cujos gols as tabelas contam")
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (W.O., ogol), que fecha "
                                                f"os resultados com as tabelas; placar de campo {campo[0]}-{campo[1]} pela matriz; "
                                                f"as tabelas contam os gols de campo")
                            continue
                        vts = [[f for f, ok in (("football-data", (j["gm"], j["gv"]) in fd_idx.get((j["m"], j["v"]), [])),
                                                ("RSSSF", (j["gm"], j["gv"]) in rs_idx.get((j["m"], j["v"]), []))) if ok]
                               for j in grupo_js]
                        if d < antes or (d == antes and all(vts)):
                            for j, vp, vt in zip(grupo_js, velhos, vts):
                                j["trocado"] = True
                                art_ = {"football-data": "ao football-data", "RSSSF": "à RSSSF"}
                                txt = f" (igual {' e '.join(art_[f] for f in vt)})" if vt else ""
                                j["obs"] = f"placar da matriz da Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                                f"Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                                + (", que fecha pior com as tabelas" if d < antes else ""))
                                mudados.append((j, vp, ocorr[t][-1], bool(vt)))
                        else:
                            for j, vp in zip(grupo_js, velhos):
                                j["gm"], j["gv"] = vp
            # a troca vista par a par depende da ordem (2006/07: o Pandurii 2-0 Gloria Bistrița da matriz só parecia melhor
            # antes de os jogos do Gloria com o Argeș mudarem): volta ao ogol a troca que, com todas feitas, fecha pior
            for j, vp, txt_oc, com_voto in mudados:
                if com_voto:
                    continue
                antes = distancia((j["m"], j["v"]))
                mz_ = (j["gm"], j["gv"])
                j["gm"], j["gv"] = vp
                if distancia((j["m"], j["v"])) < antes:
                    j["trocado"], j["obs"] = False, None
                    ocorr[t].remove(txt_oc)
                else:
                    j["gm"], j["gv"] = mz_
            # ---- W.O. sem os gols (até 2004/05): as tabelas contam a vitória dada pela federação, mas não os gols do 3-0. O
            # ogol dá o placar de campo (0-0, 2-1) ou o 3-0; a matriz da Wikipédia, o 3-0. Fica o 3-0, sem os gols nas
            # tabelas, quando os dois clubes passam a fechar melhor com elas
            for j in jogos:
                if j["fase"] not in ("Liga", "Fase regular") or j.get("campo"):
                    continue
                pl = mz_reg.get((j["m"], j["v"]), [])
                wo = [x for x in pl if x in ((3, 0), (0, 3))]
                if not ((j["especial"] == "awd" and (j["gm"], j["gv"]) in ((3, 0), (0, 3))) or
                        (not j["especial"] and wo and (j["gm"], j["gv"]) not in pl) or
                        (j.get("trocado") and (j["gm"], j["gv"]) in wo)):   # (já com o placar da matriz: 1993/94)
                    continue
                antes = distancia((j["m"], j["v"]))
                velho = (j["gm"], j["gv"], j["especial"], j["obs"])
                if not j["especial"]:
                    j["gm"], j["gv"] = wo[0]
                j["campo"] = (0, 0)
                if distancia((j["m"], j["v"])) < antes:
                    venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                    era = f"; o ogol dá {velho[0]}-{velho[1]}" if not velho[2] else ""
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = (f"W.O.: vitória dada ao {venc} ({j['gm']}-{j['gv']} na matriz da Wikipédia), sem os gols nas "
                                f"tabelas da Wikipédia e da RSSSF{era}")
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): W.O., fica {j['gm']}-{j['gv']} sem os gols nas tabelas"
                                    + era)
                else:
                    j["gm"], j["gv"], j["especial"], j["obs"] = velho
                    j["campo"] = None
            if dist_total_() >= d_ogol_ and len(ocorr[t]) > n_oc_:
                for j, f_ in foto_:
                    j.update(f_)
                del ocorr[t][n_oc_:]
                ocorr[t].append("as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela "
                                "dela: ficam os placares do ogol")
            # W.O. pelas notas da RSSSF: o ogol já traz o placar dado pela federação; aqui o jogo ganha a marca e a nota
            for a, b, nota in awd_rsssf(t):
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["fonte"] == "ogol"]
                aw = re.search(r"awarded (\d+)[-:](\d+)", nota)
                if len(cand) > 1 and aw:
                    cand = [j for j in cand if (j["gm"], j["gv"]) == (int(aw.group(1)), int(aw.group(2)))]
                if len(cand) != 1:
                    ocorr[t].append(f"nota de W.O. da RSSSF sem um jogo do ogol: {sorted(a)} x {sorted(b)} [{nota}]")
                    continue
                j = cand[0]
                if not j["especial"]:
                    j["especial"] = "awd"
                    j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"resultado decidido fora de campo (RSSSF: \"{nota}\")"
            for j in jogos:
                if j.get("data_ano"):
                    quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                    ocorr[t].append(f"{j['m']} x {j['v']}: o ogol dá {j['data_ano']} (fora da temporada); fica {j['data']}, o "
                                    f"mesmo dia e mês no ano da temporada (perto dos outros jogos {quais})")
            ano_rs = [j for j in jogos if j.get("data_ogol")]
            if ano_rs:
                ocorr[t].append(f"{len(ano_rs)} datas do ogol com o ano errado, corrigidas pela RSSSF (mesmo dia e mês; ex.: "
                                f"{ano_rs[0]['m']} x {ano_rs[0]['v']}, {ano_rs[0]['data_ogol']} -> {ano_rs[0]['data']})")
            outra = [j for j in jogos if j.get("data_rs")]
            if outra:
                ocorr[t].append(f"{len(outra)} datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data "
                                f"da rodada; ex.: {outra[0]['m']} x {outra[0]['v']}, ogol {outra[0]['data']}, RSSSF "
                                f"{outra[0]['data_rs']})")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]
                        and j["fonte"] == "ogol" and not j["especial"] and (j["gm"], j["gv"]) != (x["gm"], x["gv"])]
                if len(cand) != 1:
                    continue
                j = cand[0]
                # o par com os mesmos placares nas duas fontes, só em outra data (o ogol trocou as datas): fica o ogol
                par_og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"]) and k["fase"] == j["fase"])
                par_fd = Counter((y["gm"], y["gv"]) for y in fd.get(t, []) if (y["m"], y["v"]) == (j["m"], j["v"]))
                if par_og == par_fd:
                    continue
                vt = [f for f, ok in (("RSSSF", (x["gm"], x["gv"]) in rs_idx.get((j["m"], j["v"]), [])),
                                      ("matriz da Wikipédia", (x["gm"], x["gv"]) in mz_w.get((j["m"], j["v"]), []))) if ok]
                if vt:
                    velho = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                    j["obs"] = f"placar do football-data (igual à {' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {x['gm']}-{x['gv']} pelo football-data (igual à "
                                    f"{' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}")
            novos = []   # (jogo, fase) que entram pela matriz: depois, o teste do W.O. sem os gols
            for e in etapas[1:]:
                cs = {x["clube"] for x in e["tb"]["ativos"]}
                bloco = next((b for b in W["blocos"] if b["clubes"] == cs), None)
                if bloco is None:
                    continue
                tem_e = Counter((j["m"], j["v"]) for j in e["jogos"])
                # turno único (o play-out desde 2020/21: 9 jogos de cada um entre 10): a matriz mostra o jogo nas duas
                # casas; basta o jogo num sentido
                unico = all(pub_wiki(x, pts)[0] == len(cs) - 1 for x in e["tb"]["ativos"])
                tem_par_e = Counter(frozenset((j["m"], j["v"])) for j in e["jogos"])
                for w in bloco["jogos"]:
                    if tem_e[(w["m"], w["v"])]:
                        tem_e[(w["m"], w["v"])] -= 1
                        continue
                    if unico and tem_par_e[frozenset((w["m"], w["v"]))]:
                        continue
                    j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "fase": e["fase"],
                         "grupo": e["grupo"], "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                         "fonte_id": None, "especial": None, "pen": None,
                         "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    marca_matriz(j, w)
                    e["jogos"].append(j)
                    jogos.append(j)
                    novos.append((j, e))
                    ocorr[t].append(f"{w['m']} x {w['v']} ({e['fase'].lower()}): o ogol não tem o jogo; entra "
                                    f"{w['gm']}-{w['gv']} pela matriz da Wikipédia, sem data")
            # ---- jogos que faltam no ogol: da matriz da Wikipédia, sem data
            anulados_t = []
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            # (o ogol já tem todos os jogos que a tabela publicada conta: a matriz não acrescenta nada, 2001/02)
            n_tab_ = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2
            completo_ = unica and sum(1 for j in e0["jogos"] if j["especial"] != "n/p") >= n_tab_
            for (m, v), pl in ([] if completo_ else mz_w.items()):
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]} | {ANULADOS_OGOL.get(t, ("",))[0]}:
                    continue
                if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] in (m, v):
                    continue
                falta = min(len(pl) - tem[(m, v)], len(pl) + len(mz_w.get((v, m), [])) - tem_par[frozenset((m, v))])
                # a matriz com o mesmo jogo duas vezes (2000/01: Dinamo București 4-5 Foresta Fălticeni em duas linhas):
                # cada par se enfrenta tantas vezes quantas a tabela publicada dá
                n_e0 = len(e0["tb"]["ativos"])
                por_par_esp = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2 / (n_e0 * (n_e0 - 1)) if n_e0 > 1 else 1
                if falta > 0 and len(pl) > por_par_esp and tem[(m, v)] >= por_par_esp:
                    ocorr[t].append(f"{m} x {v}: a matriz da Wikipédia tem o jogo repetido ({', '.join(f'{a}-{b}' for a, b in pl)}); "
                                    f"fica o do ogol")
                    continue
                for gm, gv in (pl[len(pl) - falta:] if falta > 0 else []):
                    w = next((w for b in W["blocos"] for w in b["jogos"]
                              if (w["m"], w["v"], w["gm"], w["gv"]) == (m, v, gm, gv)), None)
                    if t in EXCLUIDO_APOS and EXCLUIDO_APOS[t][0] in (m, v):
                        continue   # (os jogos anulados do excluído que o ogol não tem: fora)
                    if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] in (m, v):
                        # resultados anulados (o clube desistiu no meio da temporada): o jogo fica sem placar (n/p), com o
                        # de campo na observação, fora das tabelas
                        j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": "Liga", "grupo": None,
                             "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None,
                             "especial": "n/p", "pen": None,
                             "obs": f"jogo anulado ({gm}-{gv} em campo, pela matriz da Wikipédia; sem data): {ANULADOS_OGOL[t][1]}"}
                        jogos.append(j)
                        if e0["jogos"] is not jogos:
                            e0["jogos"].append(j)
                        anulados_t.append(j)
                        continue
                    # o jogo que o ogol tem sem placar ("ANU", "ADI"): a data e a rodada dele
                    anu = next((o for o in SEM_PLACAR_OGOL.get(t, []) if (o["m"], o["v"]) == (m, v)), None)
                    j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Liga", "grupo": None,
                         "rodada": anu["rodada"] if anu else None, "data": anu["data"] if anu else None, "hora": None,
                         "fonte": "Wikipédia (matriz)" + (" + ogol" if anu else ""),
                         "fonte_id": f"ogol:{anu['id']}" if anu else None, "especial": None, "pen": pen_w.get((m, v)),
                         "obs": (f"no ogol, \"{anu['resultado']}\" sem placar: placar da matriz da Wikipédia (que as tabelas "
                                 f"contam), data e rodada do ogol" if anu else
                                 "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data")}
                    if anu:
                        SEM_PLACAR_OGOL[t].remove(anu)
                        j["especial"] = "awd"   # (sem placar no ogol: o resultado foi dado pela federação)
                    if w:
                        marca_matriz(j, w)
                    jogos.append(j)
                    if e0["jogos"] is not jogos:   # (a lista da fase, que a conferência usa)
                        e0["jogos"].append(j)
                    novos.append((j, e0))
                    ocorr[t].append(f"{m} x {v}: " + (f"no ogol, \"{anu['resultado']}\" sem placar ({anu['data']}); entra "
                                                      f"{gm}-{gv} pela matriz da Wikipédia" if anu else
                                                      f"o ogol não tem o jogo; entra {gm}-{gv} pela matriz da Wikipédia, "
                                                      f"sem data"))
            if anulados_t:
                ocorr[t].append(f"{len(anulados_t)} jogos do {ANULADOS_OGOL[t][0]} anulados (n/p, sem placar; o de campo na "
                                f"observação; o ogol não os tem): {ANULADOS_OGOL[t][1]}")

            def dist_fase(e_, cs_):
                c_ = calcular(e_["base"] + e_["jogos"], pts)
                c_so = calcular(e_["jogos"], pts)
                pub_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e_["tb"]["ativos"]}
                return min(sum(abs(cc[c][q] - pub_[c][q]) for c in cs_ if c in pub_ for q in range(6)) for cc in (c_, c_so))
            # W.O. que entrou pela matriz com o 3-0 (ou sem placar no ogol): sem os gols, quando fecha melhor com a tabela
            for j, e_ in novos:
                if j["especial"] != "awd" or (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j.get("campo"):
                    continue
                antes = dist_fase(e_, (j["m"], j["v"]))
                j["campo"] = (0, 0)
                if dist_fase(e_, (j["m"], j["v"])) < antes:
                    j["obs"] += "; sem os gols nas tabelas da Wikipédia e da RSSSF"
                    ocorr[t].append(f"{j['m']} x {j['v']}: W.O., {j['gm']}-{j['gv']} sem os gols nas tabelas")
                else:
                    j["campo"] = None
            # ---- conferência: matriz da Wikipédia, football-data, RSSSF
            por_par = defaultdict(list)
            for j in jogos:
                # (o play-off do título não está na matriz da liga; os anulados ficam sem placar)
                if not j["fase"].startswith("Play-off") and j["especial"] != "n/p":
                    por_par[(j["m"], j["v"])].append((j["gm"], j["gv"]))
            dif = [f"{m} x {v}: ogol {', '.join(f'{a}-{b}' for a, b in sorted(por_par[(m, v)]))}; Wikipédia "
                   f"{', '.join(f'{a}-{b}' for a, b in pl)}" for (m, v), pl in mz_w.items()
                   if por_par.get((m, v)) and (sorted(pl) != sorted(por_par[(m, v)]) if unica else
                                               any(x not in por_par[(m, v)] for x in pl))]
            ocorr[t] += [f"placar diferente na matriz da Wikipédia — {d}" for d in dif[:15]]
            if len(dif) > 15:
                ocorr[t].append(f"... e mais {len(dif) - 15} pares com placar diferente na matriz da Wikipédia")
            for fonte, lista in (("football-data", [(x["m"], x["v"], x["data"], x["gm"], x["gv"], x["nm"], x["nv"]) for x in fd.get(t, [])]),
                                 ("RSSSF", [(x["cm"], x["cv"], None, x["gm"], x["gv"], x["m"], x["v"]) for x in rs_jogos])):
                if not lista:
                    continue
                difs_f = []
                invertidos = []
                for m, v, data, gm, gv, nm, nv in lista:
                    if m is None or v is None:
                        ocorr[t].append(f"nome do {fonte} sem cadastro: {nm} x {nv}")
                        continue
                    if gm is None:   # (o abandonado e o não jogado da RSSSF: sem placar para conferir)
                        continue
                    if (gm, gv) not in por_par.get((m, v), []) and (gv, gm) in por_par.get((v, m), []):
                        invertidos.append(f"{nm} {gm}-{gv} {nv}")   # (o mesmo jogo com o mando ao contrário)
                        continue
                    if (gm, gv) not in por_par.get((m, v), []) and por_par.get((m, v)):
                        difs_f.append(f"{m} x {v}{(' (' + data + ')') if data else ''}: ogol "
                                      f"{', '.join(f'{a}-{b}' for a, b in por_par[(m, v)])}, {fonte} {gm}-{gv}")
                if invertidos:
                    ocorr[t].append(f"{fonte} com o mando ao contrário do ogol (o mesmo placar visto de cada clube) em "
                                    f"{len(invertidos)} jogos: " + "; ".join(invertidos[:5]))
                ocorr[t] += [f"{fonte} — {d}" for d in difs_f[:10]]
                if len(difs_f) > 10:
                    ocorr[t].append(f"... e mais {len(difs_f) - 10} diferenças com o {fonte}")
            # ---- ESPN (gols e cartões) e football-data (hora), casados pelo par e pela data
            usados = set()
            for x in espn.get(t, []):
                m, v = mapa_espn.get(x["mandante_id"]), mapa_espn.get(x["visitante_id"])
                cand = [j for j in jogos if (j["m"], j["v"]) == (m, v) and id(j) not in usados and j["data"]]
                if not cand:
                    continue
                j = min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days))
                if abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) > 3:
                    continue
                usados.add(id(j))
                j["espn"] = x
                nomes[m][f"espn:{x['mandante']}"].add(t)
                if (x["gm"], x["gv"]) != (j["gm"], j["gv"]) and not j["especial"]:
                    ocorr[t].append(f"placar diferente na ESPN — {m} x {v} ({j['data']}): {j['gm']}-{j['gv']}, ESPN "
                                    f"{x['gm']}-{x['gv']}")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]]
                if cand:
                    cand[0]["fd"] = x
                    nomes[x["m"]][f"football-data:{x['nm']}"].add(t)

        if not era_ogol and t not in SO_RSSSF:   # (2001/02 a 2006/07: os jogos já são os da RSSSF)
            # rodada, data e o 3º placar (1995/96 a 2001/02); só na liga (o play-off do título vem das fichas)
            casar_rsssf(t, [e for e in etapas if not e.get("playoff")], jogos, pts, ocorr[t])
            for e in etapas:
                resolver_wo(e, pts, ocorr[t])
            if t not in PLAYOFF_TITULO:   # (o formato dos anos do play-off é o de montar_playoff)
                lj = etapas[0]["jogos"]
                nd, nr = sum(1 for j in lj if j["data"]), sum(1 for j in lj if j["rodada"])
                n_l = len(etapas[0]["tb"]["ativos"])
                t_l = turnos(n_l, max(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]))
                est["formato"] = (f"pontos corridos ({t_l}, {n_l} clubes); jogos pela matriz da Wikipédia, " +
                                  ("com a rodada e a data das rodadas da RSSSF" if nd == nr == len(lj) else
                                   "com a rodada das rodadas da RSSSF (sem a data, que ela não dá)" if nr == len(lj) and not nd
                                   else f"com a rodada das rodadas da RSSSF e a data delas em {nd} dos {len(lj)} jogos"))
        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
            # derrota para os dois (nota da matriz "lost by both teams", ou a RSSSF): o jogo fica sem placar, com o de campo
            # na observação, e conta uma derrota para cada, sem gols
            for e in etapas:
                for j in e["jogos"]:
                    k_ = (t, j["m"], j["v"])
                    if not (k_ in MATRIZ_DOIS or re.search(r"(?i)lost by both", j["obs"] or "")):
                        continue
                    if j["gm"] is None and k_ not in MATRIZ_DOIS:   # (sem placar: só o da lista, como o abandonado de 1998/99)
                        continue
                    motivo = MATRIZ_DOIS.get(k_) or "nota da matriz da Wikipédia: " + (j["obs"] or "").split(": ", 1)[-1]
                    campo = f" (em campo {j['gm']}-{j['gv']})" if j["gm"] is not None else ""
                    j["obs"] = f"derrota para os dois{campo}: {motivo}"
                    j["gm"] = j["gv"] = None
                    j.update(dois=True, especial="awd", campo=None)
                    ocorr[t].append(f"{j['m']} x {j['v']}: derrota para os dois ({motivo})")
            # W.O. sem os gols: o 3-0 da matriz que as duas tabelas publicadas contam como vitória sem gols (os dois clubes
            # passam a fechar exatamente com elas quando o jogo fica sem os gols)
            for e in etapas:
                if e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
                if e["rs"]:
                    pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})

                def dist_wo(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j["especial"] or not dist_wo((j["m"], j["v"])):
                        continue
                    j["campo"] = (0, 0)
                    if dist_wo((j["m"], j["v"])) == 0:
                        venc = j["m"] if j["gm"] else j["v"]
                        j["especial"] = "awd"
                        j["obs"] = "; ".join(x for x in (j["obs"], f"W.O.: vitória dada ao {venc}, sem gols nas tabelas da "
                                                         f"Wikipédia{' e da RSSSF' if e['rs'] else ''} (o 3-0 é o placar "
                                                         f"do pacote para o W.O.)") if x)
                        ocorr[t].append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: W.O. (as tabelas contam a vitória sem os "
                                        f"gols)")
                    else:
                        j["campo"] = None
            for e in etapas:
                if not e["rs"] or e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]},
                        {x["clube"]: pub_rs(x)[:6] for x in e["rs"]}]

                def dist_inv(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if j["gm"] == j["gv"] or j["especial"] or not dist_inv((j["m"], j["v"])):
                        continue
                    j["gm"], j["gv"] = j["gv"], j["gm"]
                    if dist_inv((j["m"], j["v"])) == 0:
                        j["obs"] = "; ".join(x for x in (j["obs"], f"placar invertido: a matriz da Wikipédia dá {j['gv']}-{j['gm']}, "
                                                         f"que não fecha com as tabelas da Wikipédia e da RSSSF") if x)
                        ocorr[t].append(f"{j['m']} x {j['v']}: fica {j['gm']}-{j['gv']}; a matriz da Wikipédia dá "
                                        f"{j['gv']}-{j['gm']} (invertido), que não fecha com as tabelas")
                    else:
                        j["gm"], j["gv"] = j["gv"], j["gm"]

        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        punicao: dict[str, int] = {}   # só a da fase regular; nos grupos finais o ajuste é a divisão dos pontos ao meio
        bonus: dict[str, int] = {}     # pontos levados da 1ª fase para a 2ª (2000/01)
        publicados: dict[str, list[int]] = {}
        publicados_liga: dict[str, list[int]] = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"{'rsssf' if tb.get('fonte_nome') == 'RSSSF' else 'wikipedia'}:{x['nome']}"].add(t)
                if x["ajuste"] and EXCLUIDO.get(t, ("",))[0] != x["clube"]:   # (o excluído com os jogos anulados: sem ajuste)
                    ajuste[x["clube"]] = x["ajuste"]
                    if t in BONUS and x["ajuste"] > 0:
                        bonus[x["clube"]] = x["ajuste"]
                    # (nos grupos finais, a tabela leva os pontos da fase regular: a punição dela é a total, 2016/17)
                    elif ((not e["fase"].startswith("Grupo") or t not in METADE) and (t, x["clube"]) not in PONTOS_OFICIAIS
                          and (t, x["clube"]) not in PUNICAO_DEVOLVIDA):
                        punicao[x["clube"]] = x["ajuste"]
            for x in e["rs"] or []:
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:   # nome sem casar de fato não vira apelido
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            rot = f" ({e['grupo']})" if e["grupo"] else ""
            if e["sem_jogos"] or est["numeros"] == "publicados":
                for x in tb["ativos"]:
                    publicados[x["clube"]] = pub_wiki(x, pts)[:6]
            if e["sem_jogos"]:
                for x in tb["ativos"]:
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                                                         "gols_contra", "pontos"), pub_wiki(x, pts))),
                        "fonte": e.get("fonte_tb") or tb.get("url") or url_wiki(t)})
                continue
            so = calcular(e["jogos"], pts)
            if e["base"]:
                com = calcular(e["base"] + e["jogos"], pts)

                def dist(c_):
                    return sum(abs(c_[x["clube"]][q] - pub_wiki(x, pts)[q]) for x in tb["ativos"] for q in range(1, 6))
                e["acumula"] = dist(com) <= dist(so)
                calc = com if e["acumula"] else so
            else:
                calc = so
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            erros = {}
            for fonte, url, linhas, f_pub in ((tb.get("fonte_nome", "Wikipédia"), tb.get("url") or url_wiki(t), tb["ativos"],
                                               lambda x: pub_wiki(x, pts)),
                                              ("RSSSF", e.get("fonte_rs") or (pagina_rsssf(t) or ("", ""))[1], e["rs"] or [],
                                               pub_rs)):
                if not linhas:
                    continue
                erro = []
                for x in linhas:
                    c = calc.get(x["clube"])
                    pub = f_pub(x)
                    meu = (c[:6] + [c[6] + c[7] + aj_tb.get(x["clube"], 0)]) if c else None
                    if pub != meu:
                        erro.append((x["clube"], pub, meu))
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1], "empates": pub[2],
                        "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5], "pontos": pub[6], "fonte": url})
                erros[fonte] = erro
                if erro:
                    divergentes += 1
                else:
                    conferidas += 1
            for fonte, erro in erros.items():
                outra = [f_ for f_ in erros if f_ != fonte]
                for c, pub, meu in erro[:8]:
                    fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                    ocorr[t].append(f"tabela{rot} da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                                    + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
            if not era_ogol and (len(etapas) == 1 or t in FINAL_GRUPOS or all(e_["fase"] == "Liga" for e_ in etapas)):
                for x in tb["ativos"]:
                    y = next((y for y in e["rs"] or [] if y["clube"] == x["clube"]), None)
                    pub = pub_wiki(x, pts)[:6]
                    c_ = calc.get(x["clube"])
                    if (y is None or pub_rs(y)[:6] == pub) and (c_ is None or pub != c_[:6]):
                        publicados_liga[x["clube"]] = pub
                if publicados_liga:
                    ocorr[t].append(f"os jogos {'das rodadas da RSSSF' if t in SO_RSSSF else 'da matriz'} não fecham com as "
                                    f"tabelas publicadas em {len(publicados_liga)} clubes: a "
                                    f"classificação final fica com os números publicados (observação na linha)")
            ordem_tb = [x["clube"] for x in tb["ativos"]]
            crits = ("saldo", "confronto", "vitorias")
            so_tb = {c: calc[c] for c in ordem_tb}
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            tent = {cr: ordenar(so_tb, aj_tb, cr, (e["base"] + e["jogos"]) if e.get("acumula") else e["jogos"], pts)
                    for cr in crits}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere em "
                                f"{len(d_)} posições (ex.: {d_[:2]})")
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = None if e.get("acumula") else sum(pub_wiki(x, pts)[0] for x in tb["ativos"]) // 2   # pela tabela publicada
            n_jogos = sum(1 for j in e["jogos"] if j["especial"] != "n/p")   # (sem os anulados)
            if n_esp is not None and n_jogos != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        # o vencedor do jogo extra pelo título fica à frente (a tabela da Wikipédia de 1970/71 põe o Basel em 1º)
        fin_ = sorted((j for j in jogos if j["fase"] == "Desempate da final" and j["gm"] is not None and j["gm"] != j["gv"]),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc, perd = (u["m"], u["v"]) if u["gm"] > u["gv"] else (u["v"], u["m"])
            if venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
                i, k = ordem.index(perd), ordem.index(venc)
                ordem[i], ordem[k] = venc, perd
        # play-off do título (1982-1990): o campeão (o da lista da RSSSF, conferido com a final) e o vice (o outro finalista)
        # em 1º e 2º; os outros pela ordem da liga
        if t in PLAYOFF:
            finais_p = [j for j in jogos if j["fase"] == "Play-off · Final"]
            camp_p = clubes.esd(camp_rs.get(t, "")) if camp_rs.get(t) else None
            par = {c for j in finais_p for c in (j["m"], j["v"])}
            if camp_p not in par or len(par) != 2:
                raise SystemExit(f"{t}: campeão da RSSSF ({camp_p}) fora da final do play-off ({sorted(par)})")
            vice_p = next(iter(par - {camp_p}))
            ordem = [camp_p, vice_p] + [c for c in ordem if c not in par]
            ocorr[t].append(f"play-off do título: {camp_p} campeão e {vice_p} vice (a liga: {etapas[0]['tb']['ativos'][0]['clube']} "
                            f"em 1º); a classificação traz os dois em 1º e 2º, depois a ordem da liga")
        # (os jogos do play-off ficam fora dos números da classificação: são os da liga)
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa", "Semifinal"))]
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] == "Primeira fase"], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
        elif est["numeros"] == "todos":   # 1994/95 e os anos do play-off do título: todas as fases somadas
            numeros = calcular(jogos, pts)
        elif est["numeros"] == "publicados":   # tabelas sem os jogos: o grupo pela tabela, mais o mata-mata
            numeros = defaultdict(lambda: [0] * 8)
            ko = calcular(todos, pts)
            for c in set(publicados) | set(ko):
                q = publicados.get(c, [0] * 6)
                k_ = ko.get(c, [0] * 8)
                numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3] + k_[6], 0]
        else:
            numeros = calcular(todos, pts)
        # pontos oficiais dos grupos finais (acumulados ou com o ponto de partida): o ajuste é a diferença
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas
                   if e["fase"].startswith(("Grupo d", "Grupo i")) or e.get("oficial")
                   for x in e["tb"]["ativos"]}
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
        if t in REBAIXADOS_PELA_MARCA:
            prox = "-"
        if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] not in ordem:   # o clube dos jogos anulados, no fim, sem números
            ordem.append(ANULADOS_OGOL[t][0])
        if t in ANULADOS_RS and ANULADOS_RS[t][0] not in ordem:   # o desclassificado de 2003/04, no fim, sem números
            ordem.append(ANULADOS_RS[t][0])
        retirados = []
        if t in RETIRADO_WO:   # o clube retirado (só com as derrotas por W.O.), no fim, sem números
            retirados = sorted({c for j in jogos for c in (j["m"], j["v"])} - set(ordem))
            ordem += retirados
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        if prox not in clubes_de:   # a temporada seguinte ainda não tem jogos (2027): a marca da Wikipédia
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if caiu_marca(x)}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
            for c in sorted(rebaixados):
                if (t, c) in NAO_REBAIXADOS:
                    rebaixados.discard(c)
                    ocorr[t].append(f"{c} marcado como rebaixado na Wikipédia, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
        else:
            rebaixados = set()
            # (só a liga: os clubes croatas do play-off do título voltam à liga deles, não caem)
            da_liga_t = {x["clube"] for e in etapas if not e.get("playoff") for x in e["tb"]["ativos"]}
            for c in ordem:
                if c not in clubes_de[prox] and c in da_liga_t:   # os clubes da fase nacional não eram da liga
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            # na 1ª fase dos anos com grupos, "R" é a vaga no grupo de rebaixamento: aí só os grupos contam
            com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
            marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"]
                       if caiu_marca(x)}
            if marca_w and marca_w != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da "
                                f"{'RSSSF' if t in SO_RSSSF else 'Wikipédia'} "
                                f"({', '.join(sorted(marca_w))})")
        if t in INTERROMPIDA and t not in QUEDA_NA_INTERROMPIDA:   # sem rebaixamento (o campeão foi declarado)
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if t in INTERROMPIDA and t not in CAMPEAO_DECLARADO else ordem[0]
        nome_rs = camp_rs.get(t)
        if (nome_rs or campeao) and CAMPEAO_RSSSF.get(nome_rs, nome_rs_1(nome_rs or "", t)) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (classificação: {campeao})")
        bonus_pk = {x["clube"]: x.get("bonus", 0) for e in etapas for x in e["tb"]["ativos"]}
        notas_tb = {}
        for e in etapas:
            for x in e["tb"]["ativos"]:
                if x["nota"] or x["hth"]:
                    try:
                        notas_tb.setdefault(x["clube"], notas_wiki.traduzir(x["nota"] or x["hth"]))
                    except KeyError as k:
                        notas_tb.setdefault(x["clube"], None)
                        ocorr[t].append(f"nota da tabela sem tradução: {k}")
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p, b = numeros[c] if c in numeros else [0] * 8
            obs = []
            if c in publicados_liga and (t, c) not in PONTOS_OFICIAIS:
                obs.append(f"números da tabela publicada; os jogos {'das rodadas da RSSSF' if t in SO_RSSSF else 'da matriz'} "
                           f"somam {j_} jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados_liga[c]
                # (o ponto a mais das vitórias nos pênaltis de 1988/89 é o da tabela: HUN1-012)
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, bonus_pk.get(c, 0)
            if c in PUBLICADOS_CONFIRMADOS.get(t, (set(), ""))[0]:   # (HUN1-010)
                x_ = next(x for e in etapas for x in e["tb"]["ativos"] if x["clube"] == c)
                obs.append(f"números da tabela publicada ({PUBLICADOS_CONFIRMADOS[t][1]}); os jogos da matriz somam {j_} "
                           f"jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = pub_wiki(x_, pts)[:6]
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, 0
            if est["numeros"] == "publicados":
                obs.append("números do grupo pela tabela publicada (sem os jogos), mais os do mata-mata")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] == c:
                obs.append(EXCLUI_CLUBE[t][1])
            if (t, c) in NAO_REBAIXADOS and t not in INTERROMPIDA:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if c in REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]:
                obs.append(REBAIXADOS_SEM_SEGUINTE[t][1])
            if c in POSICAO_OFICIAL.get(t, {}):
                obs.append(POSICAO_OFICIAL[t][c][1])
            if t in VAGA_VENDIDA and c == VAGA_VENDIDA[t][0]:
                obs.append(f"linha oficial: soma os 17 jogos do {VAGA_VENDIDA[t][1]} (rodadas 1 a 17), que lhe vendeu a vaga; "
                           f"nos jogos, cada um com o seu clube (D-70)")
            if t in ANULADOS_OGOL and c == ANULADOS_OGOL[t][0]:
                obs.append(f"sem números (resultados anulados): {ANULADOS_OGOL[t][1]}")
            if t in ANULADOS_RS and c == ANULADOS_RS[t][0]:
                obs.append(f"sem números (desclassificado, resultados anulados): {ANULADOS_RS[t][1]}")
            if est["numeros"] == "todos" and t in PLAYOFF_TITULO and any(c in (j["m"], j["v"]) for j in jogos
                                                                         if j["fase"] != "Liga"):
                obs.append("números da liga bosníaca e do play-off do título somados" if any(
                    c in (j["m"], j["v"]) for j in jogos if j["fase"] == "Liga") else
                    "clube da liga croata (Herceg-Bosna): só os jogos do play-off do título")
            if c in retirados:
                obs.append(f"sem números (fora da tabela): {RETIRADO_WO[t]}")
                j_ = v_ = e_ = d_ = gp = gc = p = b = 0
            if t in ANULADOS_CLUBE and c == ANULADOS_CLUBE[t][0]:
                obs.append(f"sem números: {ANULADOS_CLUBE[t][1]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            if (t, c) in PONTOS_OFICIAIS:   # (HUN1-011)
                aj = PONTOS_OFICIAIS[(t, c)][0] - p
                obs.append(PONTOS_OFICIAIS[(t, c)][1])
            if (t, c) in PUNICAO_DEVOLVIDA:
                obs.append(PUNICAO_DEVOLVIDA[(t, c)])
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        # ---- partidas, gols e cartões
        if era_ogol or all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["rodada"] or 99, j["data"] or "",
                                      j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            hora = j["hora"]
            if not hora and x and x.get("hora"):
                hora = datetime.fromisoformat(f"{x['data']}T{x['hora']}").replace(tzinfo=LONDRES).astimezone(OSLO).strftime("%H:%M")
            elif not hora and e:
                local = e["utc"].astimezone(OSLO)
                if local.date().isoformat() == j["data"]:
                    hora = local.strftime("%H:%M")
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            iv = j.get("_iv") or (j.get("_rs") or {}).get("intervalo")
            if iv:   # D-228 (Guilherme, 25/12/2026): a RSSSF dá só o intervalo de datas da rodada ("Round 1 [Oct 6-9]")
                N_D228["sob intervalo"] += 1
                if not j["data"]:
                    obs = "; ".join(x_ for x_ in (obs, rsssf_gib.texto_intervalo(iv)) if x_)
                    N_D228["sem data"] += 1
                else:
                    N_D228["data exata de outra fonte"] += 1
                    if not iv[0] <= j["data"] <= iv[1]:
                        N_D228["fora do intervalo"] += 1
                        obs = "; ".join(x_ for x_ in (obs, f"a RSSSF dá só o intervalo (entre {rsssf_gib.dias_intervalo(iv)}); "
                                                           "a data do ogol, que fica, cai fora dele") if x_)
            if j.get("_d246") and j["data"]:   # D-246 (26/12/2026): "data incerta (a página: 19/04?)"
                obs = "; ".join(x_ for x_ in (obs, intervalos.nota_d246(j["data"])) if x_)
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 2 "
                                                   f"pontos e o perdedor 1)") if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio") or j.get("estadio"),
                "cidade": (e or {}).get("cidade") or j.get("cidade"),
                "publico": (e or {}).get("publico") or j.get("publico") or None, "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
                "gols_texto": None, "observacao": obs, "arbitro": j.get("arbitro"), "_derrota_dois": bool(j.get("dois"))})
            gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
            lado_de = {"home": j["m"], "away": j["v"]}
            if e and e["lances"] and not j["especial"]:
                vistos = set()
                lances = [l for l in e["lances"] if not ((k_ := (l["tipo"], l["minuto"], l["lado"], tuple(l["jogadores"] or ()),
                                                                 l["gol"], l["amarelo"], l["vermelho"])) in vistos or vistos.add(k_))]
                gl = [l for l in lances if l["gol"]]
                if all(l["lado"] in lado_de for l in gl) and \
                        (sum(l["lado"] == "home" for l in gl), sum(l["lado"] == "away" for l in gl)) == (j["gm"], j["gv"]):
                    for l in gl:
                        mi, ac = minuto(l["minuto"])
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                            "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                            "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else "normal",
                                            "fonte": "ESPN"})
                    autor_ano += len(gl)
                for l in lances:
                    if (l["amarelo"] or l["vermelho"]) and l["lado"] in lado_de:
                        mi, ac = minuto(l["minuto"])
                        tab["cartoes"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                               "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                               "cor": "vermelho" if l["vermelho"] else "amarelo", "fonte": "ESPN"})
            elif j.get("autores_wiki") and not j["especial"]:   # as fichas da Wikipédia (play-offs de 1997/98 e 1999/00)
                for c, lista in zip((j["m"], j["v"]), j["autores_wiki"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia (ficha)"})
                autor_ano += j["gm"] + j["gv"]
            elif j.get("autores_rs"):
                for c, lista in zip((j["m"], j["v"]), j["autores_rs"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": "RSSSF"})
                autor_ano += j["gm"] + j["gv"]
            elif (j["fonte_id"] or "").startswith("ogol:") and not j["especial"] and (j["gm"] or 0) + (j["gv"] or 0) > 0:
                # a ficha do ogol (baixar.py fichas): só quando os gols de cada lado batem com o placar do pacote
                oid = j["fonte_id"].split("|")[0][5:]
                arq_f = FICHAS / f"{oid}.html"
                g_ = ogol_ficha.gols(arq_f.read_text(encoding="utf-8", errors="replace")) if arq_f.exists() else []
                if g_ and (sum(x_[0] == "m" for x_ in g_), sum(x_[0] == "v" for x_ in g_)) == (j["gm"], j["gv"]):
                    for lado_, nome, mi, ac, tipo in g_:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(j[lado_]), "jogador": nome,
                                            "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": f"ogol (ficha {oid})"})
                    autor_ano += len(g_)
                elif arq_f.exists():
                    fichas_sem[(t, bool(g_))] += 1

        if fichas_sem[(t, True)]:
            ocorr[t].append(f"{fichas_sem[(t, True)]} jogos com a ficha do ogol cujos gols não batem com o placar do pacote: "
                            f"ficam sem os autores")
        if fichas_sem[(t, False)]:
            ocorr[t].append(f"{fichas_sem[(t, False)]} jogos com gols e a ficha do ogol sem os autores")
        # ---- classificação rodada a rodada (era do ogol)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular")]
        if reg and all(j["rodada"] for j in reg) and len({j["grupo"] for j in reg}) == 1:   # (e os anos com a RSSSF)
            jogos_r, jogos = jogos, reg
            e0 = etapas[0]
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            for r in sorted({j["rodada"] for j in jogos}):
                ate = [j for j in jogos if j["rodada"] <= r]
                parcial = calcular(ate, pts)
                for pos, c in enumerate(ordenar(parcial, ajuste, e0["criterio"], ate, pts), 1):
                    jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos,
                        "pontos": p + b + ajuste.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
            jogos = jogos_r

        # ---- edição, fases, conferência
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items())
        metade = t in METADE
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): "
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) if bonus else "",
            "pontos oficiais: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            EDICAO_NOTA.get(t, ""),
            "pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a "
            "diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": est["formato"] + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao else None,
            "co_campeao": None,
            "fontes": (("Wikipédia + ogol + RSSSF" if t in MATRIZ_COM_DATAS_OGOL else
                        "RSSSF" if t in SO_RSSSF else "Wikipédia + RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols",
                    "vitorias": "pontos, número de vitórias, saldo de gols"}
        fases_ed = {}
        for e in etapas:
            if e["fase"] not in fases_ed:
                n_g = sum(1 for x in etapas if x["fase"] == e["fase"])
                liga_ = e["fase"] in ("Liga", "Fase regular")
                fases_ed[e["fase"]] = {"temporada": t, "fase": e["fase"], "tipo": "liga" if liga_ else "grupos",
                                       "num_grupos": None if liga_ else n_g, "formato_serie": "pontos_corridos",
                                       "criterio": crit_txt[e.get("criterio", "saldo")] +
                                       ("; pontos acumulados com a fase regular" if e.get("acumula") else "")}
        for f in dict.fromkeys(j["fase"] for j in jogos):
            if f in fases_ed:
                continue
            if f.startswith(("Grupo", "Fase regional")):   # grupo sem tabela publicada
                grupo_ = f.startswith("Grupo")
                fases_ed[f] = {"temporada": t, "fase": f, "tipo": "grupos" if grupo_ else "mata_mata",
                               "num_grupos": 1 if grupo_ else None,
                               "formato_serie": "pontos_corridos" if grupo_ else "jogo_unico",
                               "criterio": "pontos, saldo de gols" if grupo_ else "jogo único; empate, jogo extra"}
                continue
            ida_volta = f.startswith("Play-off") or (f == "Final" and sum(1 for j in jogos if j["fase"] == f) == 2)
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": ("soma dos placares; empate, gols fora de casa" if f == "Final" else
                                        "soma dos placares; empate, jogo extra ou sorteio") if ida_volta else
                           "jogo único; empate, jogo extra"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        # jogos esperados pela tabela publicada (só nas temporadas de uma fase sem a fase nacional e sem desempates): a ficha
        # lista as temporadas com jogos a menos ou a mais (HUN1-020)
        esperados = (sum(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]) // 2
                     if len(etapas) == 1 and t not in FASE_NACIONAL and not any(j["fase"] != etapas[0]["fase"] for j in jogos)
                     else None)
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": (f"campeão {clubes.exibicao(campeao)}" if campeao else
                                                  "sem campeão (temporada interrompida)") + f"; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes,
                           clubes.exibicao(campeao) if campeao else "— (interrompida)",
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {campeao or '—'}", flush=True)

    for x in tab["classificacao_final"]:   # quem só está nas tabelas (a seleção de 1953, sem jogos): o nome da Wikipédia
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "GIB", "nome": "Gibraltar", "confederacao": "UEFA"}]
    tab["artilheiros"] = ([a for t in sorted(ARTILHEIROS_RS, key=TEMPORADAS_ORDEM.get) for a in artilheiros_rs(t)] +
                          [a for t in LIGA for a in artilheiros_wiki(t, wikis[t], ocorr[t])])
    da_liga = defaultdict(set)
    for x in tab["classificacao_final"]:
        da_liga[x["temporada"]].add(x["clube"])
    for a in tab["artilheiros"]:   # "Tirol", "Innsbruck", "Linz": o membro da família que está na classificação da temporada
        cs = da_liga.get(a["temporada"], set())
        if a["clube"] and cs and a["clube"] not in cs:
            alt = [c for c in clubes.familia(a["clube"]) if c in cs]
            if len(alt) == 1:
                a["clube"] = clubes.exibicao(alt[0])
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    cr = Counter(c for c, _ in criterios.values())
    so_camp = sum(1 for x in tab["edicoes"] if x["num_clubes"] is None)
    out = [
        "# Campeonato Gibraltino — coleta de dados", "",
        "Gerado por `python coleta/gib-1/importar.py`. Pacote em `data/coleta/gib-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1907/08 a 2025/26: os títulos da lista de campeões da RSSSF (gibchamp.html; escopo "
        "A, Guilherme, 23/12/2026): 119 temporadas menos as 7 sem campeão (1915/16, 1941/42 a 1944/45 e 1977/78, \"no "
        "competition\", e 2019/20, \"season abandoned\"). São 113 títulos: o de 1984/85 foi dividido entre o Glacis United e o "
        f"Lincoln (`co_campeao`). {so_camp} edições, de 1907/08 a 1997/98, têm só o campeão (como as antigas do kvx-1); "
        "1950/51, 1951/52, 1993/94, 1994/95 e 1998/99 (parcial) têm só a tabela da RSSSF; desde 1999/00, os jogos. Ficam de "
        "fora os 11 \"campeões\" de 1895/96 a 1905/06 do artigo \"Gibraltar Premier Division\" da Wikipédia (Gibraltar, "
        "Jubilee, Albion, Exiles, Prince of Wales e Athletic: para a RSSSF, a 1ª liga é de outubro de 1907, e antes havia só "
        "a Merchants Cup, uma copa), 2019/20 (anulada pela covid, \"null and void\"), as barragens com a 2ª divisão e "
        "2026/27.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols, {len(tab['clubes'])} clubes. "
        f"Gols com autor: {len(tab['gols'])}, das fichas do ogol desde 2017/18 (só nos jogos em que os gols da ficha batem "
        "com o placar; de 2013/14 a 2016/17 as fichas vêm sem os autores, e a RSSSF não os tem na liga). Sem a ESPN e sem o "
        "football-data (não têm a liga): sem cartões.", "",
        "**Fontes:**",
        "- ogol (zerozero: \"liga-gibraltina/2631\"; o endereço sem o id cai em \"Competições\"): base dos jogos desde "
        "2013/14, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no "
        "dia seguinte fica sem hora) e rodada, pelo id de cada edição (`OGOL_ID` em edicoes.py; as edições de antes "
        "vêm vazias, e a de 2012/13 com 30 dos 45 jogos); calendários em `data/cache/ogol-gib-1/`; as fichas dos "
        "jogos desde 2017/18, "
        "com os autores dos gols, em `data/cache/ogol-gib-1/fichas/`;",
        "- Wikipédia (en): os artigos de temporada desde 2011/12 (\"2011–12 Gibraltar Premier Division\", \"2020–21 "
        "Gibraltar National League\", \"2022–23 Gibraltar Football League\"...): a matriz de resultados (base dos jogos de "
        "2011/12 e 2012/13; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas) e os artilheiros; "
        "não há artigo antes de 2011/12;",
        "- RSSSF: a lista de campeões (gibchamp.html) e a página de cada temporada (tablesg/gib1908, gib51, gib52, gib53, "
        "gib88, gib94, gib95, gib99, gib00 a gib09, gib2010 a gib2026), lidas por `coleta/gib-1/rsssf_gib.py`: as tabelas e "
        "os jogos rodada a rodada (de 1999/00 a 2010/11, a base dos jogos; em 2011/12 e 2012/13, a rodada, a data e o 3º "
        "placar dos jogos da matriz; desde 2013/14, os W.O., o voto na conferência e as datas; 2025/26 só tem as tabelas).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (2011/12 e "
        "2012/13): fica a RSSSF só quando fecha melhor com as tabelas. De 1999/00 a 2010/11, a tabela da RSSSF é a única "
        "publicada (sem artigo na Wikipédia). Antes, a classificação é a tabela da RSSSF, sem outra para conferir, ou só o "
        "campeão. Rebaixado = clube que não está na 1ª divisão na temporada seguinte do escopo, depois de buscar o motivo "
        "(D-18; para 2018/19, a seguinte é 2020/21). 2 pontos por vitória nas tabelas de 1950/51 a 1994/95, 3 desde 1998/99 "
        "(o ano da troca entre 1995/96 e 1997/98 não se sabe).", "",
        "**Formatos:** até 1998/99, liga única pequena (4 clubes em 1950/51 e 1951/52, 6 nos anos 1990). De 1999/00 a "
        "2012/13, de 5 a 8 clubes em 2, 3 ou 4 turnos (2008/09 só começou em janeiro de 2009, com 7 clubes em 2 turnos). "
        "2013/14, 8 clubes em 2 turnos; 2014/15, 8 em 3; de 2015/16 a 2018/19, 10 em 3. Desde 2020/21 (National League, a "
        "única divisão): fase regular em turno único (11 clubes) e depois o grupo do título (6) e o grupo inferior (o "
        "\"Challenge Group\", 5), em turno e returno, com os pontos da fase regular (2020/21 a 2022/23); em 2023/24 e "
        "2024/25, 11 clubes em 2 turnos e o grupo do título (6) em turno único, sem o grupo inferior; em 2025/26, 12 clubes "
        "em 2 turnos e o grupo do título em turno único.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n or '—'} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_gib.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/gib-1/wikipedia/"
        "_redirecionamentos.json`). País GIB.",
        "- Juntos pelo artigo: o Lincoln, o Newcastle FC (2002/03 a 2006/07, \"a temporary name for Lincoln FC\" na RSSSF) e "
        "o Lincoln Red Imps; o Manchester United FC e o Manchester 62; o Europa antigo, o College Cosmos, o College Europa e "
        "o Europa de hoje (artigo único do Europa F.C., \"founded in 1925\"; o artigo do College 1975 F.C. conta outra "
        "história, e o College 1975 é outro clube); o Lions FC e o Lions Gibraltar (o Gibraltar United é outro artigo, que "
        "se juntou ao Lions em 2011 e voltou sozinho em 2014); o Britannia FC e o F.C. Britannia XI; o Bruno's Magpies e o "
        "F.C. Magpies; o Boca Juniors de 2020/21 e o F.C. Boca Gibraltar; o Pegasus FC e o Europa Pegasus F.C. (\"Pegasus "
        "F.C. (Gibraltar)\" redireciona para ele); o Chief Construction (1934/35) e o Chief Constructor (1935/36), que a RSSSF "
        "conta como um clube só (\"2 Chief Construction FC\").",
        "- Sem artigo em inglês (chave pelo nome da RSSSF): South United, Royal Sovereign, Commander of the Yard, Chief "
        "Construction, Fortress Royal Engineers (time militar, campeão de 1945/46), St Theresa's, Sheffield, Combined "
        "Services, Rock Wolves, Shamrock 101, PwC Laguna e SJ Athletic Corinthians.",
        "- Nomes que já existem noutro país: o Europa fica \"Europa (Gibraltar)\" (o CE Europa do esp-1) e o Sheffield fica "
        "\"Sheffield (Gibraltar)\"; o Gibraltar F.C. fica \"Gibraltar FC\" (sem a sigla, seria o nome do país). Os outros "
        "nomes que podiam colidir já são os dos artigos (Manchester 62, Lincoln Red Imps, Boca Gibraltar, Lions Gibraltar, "
        "Glacis United).",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos "
        "das rodadas da RSSSF (\"Gib Utd\", \"Gibraltar U.\", \"Man Eurobet\", \"Newcastle U.\", \"St. Theresia\") entre os "
        "clubes da temporada (`nome_rs_curto`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        f"- **1907/08 a 1997/98:** só o campeão em {so_camp} edições (nenhuma fonte acessível tem a tabela ou os jogos; o "
        "vice também falta); 1952/53 tem só os 2 primeiros jogos.",
        "- **1950/51, 1951/52, 1993/94, 1994/95 e 1998/99:** só a tabela da RSSSF, sem outra fonte para conferir (a de "
        "1998/99 é parcial, de 10 a 13 jogos por clube); os gols de 1993/94 não fecham, como a própria RSSSF anota.",
        "- **Datas:** 1999/00 quase sem datas (a RSSSF só dá a rodada, salvo 10 jogos); de 2000/01 a 2012/13, a data do dia "
        "ou da rodada na RSSSF (as rodadas de mais de um dia ficam sem a data); hora só desde 2013/14 (ogol).",
        f"- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** {N_D228['sob intervalo']} jogos com só o intervalo de "
        "datas na RSSSF (as rodadas de 2001/02, como \"Round 1 [Oct 6-9]\" e \"[Nov 3-6]\"; os outros intervalos das "
        "páginas, em gib2011.html e gib2016.html, são da copa): "
        f"{N_D228['sem data']} sem data, com \"data entre ... (a página dá só o intervalo)\" na observação, e "
        f"{N_D228['data exata de outra fonte']} com a data exata de outra fonte ({N_D228['fora do intervalo']} fora do "
        "intervalo); o ogol só tem a liga desde 2013/14.",
        "- **Autores dos gols e cartões:** só os das fichas do ogol desde 2017/18 (as de 2013/14 a 2016/17 vêm sem os "
        "autores; a RSSSF não os traz na liga; a ESPN e o football-data não têm a liga); sem cartões.",
        "- **Artilheiros:** só os da Wikipédia, desde 2011/12 (a ficha do artigo ou a tabela \"Top goalscorers\").",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
