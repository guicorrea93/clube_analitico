"""Monta o pacote do campeonato maltês (mlt-1), 1909/10 a 2025/26, e o relatório docs/coleta/mlt-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/mlt-1/edicoes.py. A base dos jogos é a matriz de
resultados da Wikipédia (en) de cada fase (as tabelas com os jogos, "show_matches", nas fases finais), que todas as
temporadas têm (1933/34: a tabela de confrontos do artigo). Data, hora, rodada e o código do jogo: o calendário do ogol
desde 2008/09 e as rodadas da RSSSF de 1995/96 a 2007/08 (e 1992/93, por data e sem o mando), casados pelo par e pelo
placar dentro de cada fase; com o placar diferente, fica o que fecha melhor com as tabelas publicadas (Wikipédia e RSSSF),
e o empate fica com a maioria das fontes (a RSSSF é a 3ª fonte). O mando da matriz só muda quando o ogol e a
RSSSF concordam com a outra casa (REGRA_MANDO). Tabelas publicadas: Wikipédia (ordem oficial, ajustes,
notas) e RSSSF (malthist.html até 1998/99 e as páginas de temporada desde 1992/93), casadas pelo nome e pelos números.
As decisões depois da tabela (desempates, Final Four, barragens entre clubes da 1ª divisão): a RSSSF (malthist e as
páginas de temporada), com a data e o código do ogol e as fichas da Wikipédia. Campeões: RSSSF (maltchamp.html);
artilheiros: RSSSF (malttops.html); autores dos gols: as rodadas da RSSSF de 2004/05. Sem a ESPN (só de 2016/17 a
2024/25, sem os autores dos gols) e sem o football-data (não tem Malta).

Uso: python coleta/mlt-1/importar.py
"""
from __future__ import annotations

import json
import math
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
from fuso import hora_local, mudou_dia  # noqa: E402  (PE-T1: hora local)
sys.path.append(str(AQUI.parent / "gre-1"))   # seções da Wikipédia, no fim da busca
import clubes_mlt as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_mlt  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (DADOS, INTERROMPIDA, OGOL_DESDE, PROXIMA, RAIZ, TEMPORADAS, ano_fim, ano_inicio,  # noqa: E402
                     nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "mlt-1.md"
DOIS, TRES = (2, 1, 0), (3, 1, 0)
URL_HIST = "https://www.rsssf.org/tablesm/malthist.html"
URL_TOPS = "https://www.rsssf.org/tablesm/malttops.html"

# ordem das fases (as do 1º e do 2º turno de 2024/25 e 2025/26 com o prefixo)
ORDEM_FASES = {"Liga": 0, "Primeira fase": 1, "Segunda fase": 2, "Grupo do título": 4, "Grupo de rebaixamento": 5,
               "1º Turno - Primeira fase": 10, "1º Turno - Grupo do título": 11, "1º Turno - Grupo de rebaixamento": 12,
               "2º Turno - Primeira fase": 13, "2º Turno - Grupo do título": 14, "2º Turno - Grupo de rebaixamento": 15,
               "Desempate": 20, "Semifinal": 21, "Disputa do 3º lugar": 22, "Final": 23}
DECISOES = ("Desempate", "Semifinal", "Disputa do 3º lugar", "Final")

# a metade dos pontos da 1ª fase (arredondada para cima) levada para as fases finais: regulamento, não punição (Wikipédia:
# "the points obtained during the first phase were halved (and rounded up)"; RSSSF: "In brackets are the points which the
# teams will carry"; 2014/15 e 2015/16: "teams carry half their points (rounded upwards) to final stage")
METADE: set = {f"{a}/{str(a + 1)[-2:]}" for a in range(1999, 2016)}
# grupo final que leva só os jogos da 1ª fase entre os clubes do grupo (1983/84: a RSSSF e a Wikipédia dão 9 jogos no
# grupo do título, os 3 da 1ª fase entre os 4 mais os 6 do grupo)
LEVA_SO_DO_GRUPO: set = {"1983/84"}
# pontos de bônus levados da fase de grupos (1978/79, o grupo de rebaixamento: "[ 1]", "[ 2]" na RSSSF; adjust_points
# positivo na Wikipédia): não é punição
BONUS: dict[str, str] = {
    "1978/79": "levados da fase de grupos para o grupo de rebaixamento",
    # (os pontos tirados de um clube e dados a outro: RSSSF, malthist.html, "[-2]" e "[+2]"; Wikipédia, "2 bonus points
    # awarded")
    "1951/52": "dados pela liga (os 2 pontos tirados do Hibernians; RSSSF, malthist.html: \"[+2]\")",
    "1977/78": "dado pela liga (o ponto tirado do Floriana; RSSSF, malthist.html: \"[+1]\")",
}

# correções no wikitexto antes da leitura: temporada -> [(de, para, motivo)]
TEXTO_WIKI_FIX: dict[str, list[tuple[str, str, str]]] = {
    "1983/84": [("_STP=", "_ZAB=", "a tabela do grupo de rebaixamento da Wikipédia dá os números do Żabbar St. Patrick com "
                                   "o código STP e o nome com ZAB (corrigido para ZAB)")],
}
# link da Wikipédia que, numa temporada e com um nome, é outro clube: (temporada, chave do link, nome na tabela) ->
# (chave certa, motivo)
LINK_NOME: dict[tuple, tuple[str, str]] = {
    ("1920/21", "Sliema Wanderers", "Sliema Rangers"): (
        "Sliema Rangers", "a Wikipédia liga o Sliema Rangers ao artigo do Sliema Wanderers em 1920/21; a RSSSF (malthist.html) "
                          "dá os dois na temporada (o Sliema Rangers em 6º, o Sliema Wanderers retirado), e o Sliema Rangers "
                          "é um time sem artigo nas outras temporadas"),
}
# seções do artigo que não são fases da liga: a classificação agregada (2024/25 e 2025/26, conferida à parte), o
# confronto direto de 1988/89 (não são jogos a mais) e as barragens com a 2ª divisão
FORA_SECAO = re.compile(r"(?i)aggregate|tie-breaker|promotion|premier league play-off|challenge league|first division")

# temporadas sem rebaixamento em campo: até 1944/45 as fontes não têm rebaixamento
SEM_REBAIXAMENTO_ATE = "1944/45"
SEM_REBAIXAMENTO_TXT = ("até 1944/45 as fontes não dão rebaixamento: as tabelas da RSSSF (malthist.html) só trazem a linha "
                        "de rebaixamento desde 1945/46, e os artigos da Wikipédia só marcam rebaixados desde 1945/46 (o "
                        "\"relegated\" da ficha vem vazio antes); quem saiu da liga não caiu em campo (o motivo não está nas "
                        "fontes)")
# clube que não está na temporada seguinte sem ter caído em campo (D-18): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("2008/09", "Marsaxlokk"): ("começou a temporada de 2009/10 na 1ª divisão e foi rebaixado em 11/09/2009, com os "
                                "resultados anulados, por suborno num jogo de 23/11/2008 contra o Msida St. Joseph (RSSSF, "
                                "malt2010.html): exclusão, não queda em campo (D-18)"),
    # (item 1 do parecer de 26/12/2026, D-18: fora da zona de queda)
    ("1993/94", "St. Andrews"): ("7º de 10, fora da zona de queda (RSSSF, malt94.html: \"Rabat and Mqabba relegated\"): "
                                 "o Luxol St Andrews fundiu-se com o Birkirkara no Birkirkara Luxol de 1994/95 (RSSSF: "
                                 "\"Birkirkara and Luxol merged to form Birkirkara Luxol for the 1994/95 season\"; a "
                                 "Wikipédia, 1993–94 Maltese Premier League, diz que ele foi para a 3ª divisão \"due to the "
                                 "refresh the team\"): não queda em campo (D-18)"),
}
# clube que caiu em campo, mas foi readmitido (está na temporada seguinte, e pela regra não é rebaixado): (temporada,
# clube) -> o que houve (vai na observação da linha)
READMITIDOS: dict[tuple, str] = {
    ("2008/09", "Msida Saint-Joseph"): ("perdeu a barragem de rebaixamento (RSSSF, malt09.html: \"Msida St. Joseph "
                                         "relegated\"), mas foi readmitido em 2009/10, depois da exclusão do Vittoriosa Stars "
                                         "e do Marsaxlokk (RSSSF, malt2010.html); pela regra do projeto (rebaixado = quem não "
                                         "está na seguinte), não caiu"),
    ("2008/09", "Hamrun Spartans"): ("terminou em último (RSSSF, malt09.html: \"Relegated\"), mas foi readmitido em 2009/10, "
                                      "depois da exclusão do Vittoriosa Stars e do Marsaxlokk (RSSSF, malt2010.html); pela "
                                      "regra do projeto (rebaixado = quem não está na seguinte), não caiu"),
}
# clubes excluídos depois do início, com os jogos anulados (fora da tabela oficial e do pacote): temporada -> (clubes,
# motivo)
ANULADOS: dict[str, tuple[set, str]] = {
    "2009/10": ({"Vittoriosa Stars", "Marsaxlokk"},
                "Vittoriosa Stars e Marsaxlokk foram rebaixados no começo da temporada por suborno em jogos de 2008/09 (RSSSF, "
                "malt2010.html: \"Vittoriosa Stars and Marsaxlokk excluded after start of season and replaced by Msida St. "
                "Joseph and Ħamrun Spartans\"; os resultados deles foram anulados, e a tabela oficial não os tem)"),
    "1912/13": ({"Valletta"},
                "o Valletta United foi desclassificado (RSSSF, malthist.html: \"disqualified with 7 4-1-2 16-4 record\"); os "
                "jogos dele saem da tabela oficial"),
}
INTERROMPIDA_TEXTO: dict[str, str] = {
    "2019/20": ("interrompida pela covid-19 depois de 20 rodadas (abandonada em 18/05/2020); o conselho da MFA deu o título "
                "ao Floriana em 25/05 e ninguém caiu (RSSSF, malt2020.html)"),
    "2020/21": ("abandonada em 09/04/2021 depois da 23ª rodada; a tabela do abandono foi declarada final, com o Ħamrun "
                "campeão e os 4 últimos rebaixados (RSSSF, malt2021.html; Wikipédia)"),
}
CAMPEAO_DECLARADO: dict[str, str] = {
    "2019/20": ("campeão declarado: o Floriana, 1º na interrupção, recebeu o título por voto do conselho da MFA em 25/05/2020 "
                "(RSSSF, malt2020.html: \"Floriana awarded title on May 25\")"),
    "2020/21": ("campeão declarado: a tabela do abandono foi declarada final, com o Ħamrun Spartans em 1º (RSSSF, "
                "malt2021.html: \"table at abandonment declared final\")"),
}
INTERROMPIDA_COM_QUEDA: set = {"2020/21"}
# observação da edição: temporada -> texto (os W.O. de desempate sem jogo, o ponto incerto de 1983/84)
NOTA_EDICAO: dict[str, str] = {
    "1929/30": ("Sliema Wanderers e Old St. George's empataram em pontos; o desempate ficou para a temporada seguinte e foi "
                "dado ao Sliema por W.O., porque o St. George's não formou time (RSSSF, malthist.html: \"A decider was due to "
                "be played the following season but since St. George's did not form a team, Sliema were awarded a "
                "walk-over\"); sem jogo, fica só esta observação"),
    "1932/33": ("Sliema Wanderers e Hibernians empataram em pontos; o desempate foi dado ao Sliema por W.O., porque o "
                "Hibernians não apareceu (RSSSF, malthist.html: \"A decider was due to be played but since Hibernians did not "
                "show, Sliema were awarded a walk-over\"); sem jogo, fica só esta observação"),
    "1983/84": ("o Valletta perdeu 1 ponto no grupo do título, como na tabela da RSSSF e da Wikipédia; a RSSSF avisa que "
                "algumas fontes dão a punição e outras não (malthist.html: \"last match between Rabat Ajax and Valletta was "
                "abandoned after a pitch invasion and replayed behind closed doors ... some sources indicate a point "
                "deduction for Valletta as a result of this, others do not\"); não muda o campeão"),
    "1984/85": ("a 6ª rodada não foi jogada (greve dos jogadores) nem remarcada: 13 jogos por clube (RSSSF, malthist.html)"),
    "1988/89": ("Naxxar Lions, Hibernians e Rabat Ajax empataram com 12 pontos; a RSSSF dá um mini-torneio de rebaixamento "
                "(\"Relegation Mini-League\", só a tabela, sem os jogos) e a Wikipédia, o confronto direto: o Rabat Ajax caiu. "
                "Os jogos do mini-torneio não estão nas fontes"),
}
EXPLICACOES: dict[str, list[str]] = {}
# jogos que a matriz da Wikipédia não tem (1933/34: a tabela de confrontos do artigo, sem o módulo de matriz): temporada ->
# [(mandante, visitante, gols, gols, W.O., observação)]
EXTRAS_WIKI: dict[str, list[tuple]] = {
    "1933/34": [("Sliema Wanderers", "Hibernians", 2, 2, False, "1º jogo"),
                ("Sliema Wanderers", "Hibernians", 1, 2, False, "2º jogo"),
                ("Sliema Wanderers", "Hibernians", 3, 0, False, "3º jogo"),
                ("Sliema Wanderers", "Hibernians", 3, 0, True, "4º jogo, dado ao Sliema Wanderers como vitória sem gols "
                                                               "(Wikipédia: \"Match was awarded to Sliema Wanderers as a "
                                                               "goalless win\")")],
}
# dois clubes com os rótulos trocados na matriz da Wikipédia: temporada -> [(clube, clube, motivo)]
TROCA_MATRIZ: dict[str, list[tuple]] = {
    "1992/93": [("Hamrun Spartans", "Valletta",
                 "a matriz dá ao Ħamrun os jogos do Valletta e vice-versa: com os dois trocados, os números de cada um fecham "
                 "com as tabelas da Wikipédia e da RSSSF, e os jogos datados da RSSSF (malt93.html) dos dois passam a ter "
                 "par")],
}
# placar da matriz corrigido por outra fonte: (temporada, mandante, visitante, gols, gols) -> (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
# data da RSSSF que é erro de digitação (o mesmo clube com dois jogos no dia): (temporada, mandante, visitante) -> motivo
DATA_RSSSF_ERRADA: dict[tuple, str] = {
    ("2004/05", "Birkirkara", "Lija Athletic"): ("a RSSSF (malt05.html) dá 05/01/2005 na 17ª rodada, entre jogos de 29/01 e "
                                                  "04/02, e o Lija jogou em 05/01 pela 12ª (Sliema W. 0-1 Lija A.): a data "
                                                  "certa não está nas fontes"),
}
# regra única do mando (PE-T2, decisão do Guilherme, 24/12/2026, com o wal-1 como modelo): o mando da matriz da Wikipédia
# fica, a não ser que as duas outras fontes (o ogol e a RSSSF) concordem com a outra casa; com uma fonte só contra, fica o
# da matriz, com a observação no jogo. Até 23/12/2026, as rodadas da RSSSF mudavam o mando sozinhas (91 jogos, 65 em
# 1997/98); 89 voltam ao mando da matriz e 2 continuam trocados (2008/09, pelo ogol e pela RSSSF; 2009/10, abaixo).
REGRA_MANDO = ("o mando da matriz da Wikipédia só muda quando as duas outras fontes (o ogol e a RSSSF) concordam com a "
               "outra casa; com uma fonte só contra, fica o da matriz, com a observação no jogo (regra única do mando, "
               "PE-T2, decisão do Guilherme, 24/12/2026)")
# mando de um jogo que não é o da célula da matriz: (temporada, mandante, visitante da matriz) -> motivo e fonte
CORRECAO_JOGO: dict[tuple, str] = {
    ("2009/10", "Hibernians", "Valletta"): ("mando da nota da própria matriz da Wikipédia (\"Valletta were assigned as home "
                                            "team for both Championship Round matches against Hibernians\"), que a RSSSF "
                                            "(malt2010.html) confirma: a célula Hibernians x Valletta é só o lugar do jogo "
                                            "na matriz; o ogol dá Hibernians x Valletta. Pela regra única do mando (PE-T2, "
                                            "decisão do Guilherme, 24/12/2026), a base é a da nota, e uma fonte só contra "
                                            "não a muda"),
}
# jogo do ogol fora do pacote: id -> motivo
IGNORA_OGOL: dict[str, str] = {}

COMPETICAO = {
    "slug": "mlt-1", "nome": "Campeonato Maltês", "nome_curto": "Maltês", "tipo": "liga", "nivel": 1,
    "pais": "MLT", "pais_nome": "Malta", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Maltês", "menu_painel": "Malta · 1ª divisão",
    "do_painel": "do Campeonato Maltês", "o_painel": "o Campeonato Maltês",
    "observacao": "A 1ª divisão de Malta desde 1909/10: a First Division (até 1979/80) e a Premier League (desde 1980/81). Os "
                  "111 títulos da RSSSF, sem as temporadas não disputadas (1910/11, 1915/16 e 1940/41 a 1943/44); até "
                  "1991/92 os jogos só têm o placar.",
}

TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


def pontos(t: str) -> tuple:
    # 3 pontos por vitória desde 1994/95 (RSSSF, malthist.html: 1993/94 ainda com 2, 1994/95 já com 3)
    return TRES if ano_inicio(t) >= 1994 else DOIS


def _normal(s: str) -> str:
    return clubes._normal(s)


# ------------------------------------------------------------------ Wikipédia
def texto_wiki(t: str) -> str:
    return "\n".join(x.read_text(encoding="utf-8") for x in sorted((DADOS / "wikipedia").glob(f"{wiki_titulo(t)}*.wiki")))


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (blocos; as tabelas com "show_matches" também) e o texto (copiado do alb-1)."""
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", texto_wiki(t), flags=re.I)
    txt = txt.replace("−", "–")
    txt = re.sub(r"(\d)\s*—\s*(\d)", r"\1–\2", txt)   # (2025/26: o travessão longo no placar, "0—0")
    for de, para, _ in TEXTO_WIKI_FIX.get(t, []):
        txt = txt.replace(de, para)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*[^\n|]*?\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())
    usados_link = set()

    def ident(alvo: str | None, nome: str) -> str:
        c = clubes.link(alvo, nome, t) if alvo else None
        c = c or clubes.link(vis.get((nome or "").strip()), nome, t)
        if c is None and not alvo:   # (o nome sem link: os times sem artigo)
            c = clubes.esd(nome or "", t)
        k = (t, c, (nome or "").strip())
        if k in LINK_NOME:
            usados_link.add(k)
            c = LINK_NOME[k][0]
        if c is None:
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            if x["vitorias"] is None and (x["empates"] is not None or x["derrotas"] is not None):
                x["vitorias"], x["empates"], x["derrotas"] = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
            x["ativo"] = (x["vitorias"] is not None and x["gols_pro"] is not None
                          and (x["vitorias"], x["empates"], x["derrotas"]) != (0, 0, 0)
                          and x["clube"] not in ANULADOS.get(t, (set(), ""))[0])
            x["bonus"] = 0
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"]) or []
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bloco = tm[mm.start():_fecha(tm, mm.start())]
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        notas_efn = {}
        for me in reversed(list(re.finditer(r"\{\{\s*(?:efn|refn)\s*\|", limpo, flags=re.I))):
            fim = _fecha(limpo, me.start())
            dentro = limpo[me.end():fim - 2]
            antes = limpo[:me.start()]
            mm_ = list(re.finditer(r"\|\s*match\d*_([^_|=\s]+)_([^_|=\s]+)\s*=", antes))
            if mm_ and "\n" not in antes[mm_[-1].end():]:
                txt_n = re.sub(r"<ref.*?(?:</ref>|/>)|\{\{.*?\}\}", "", dentro, flags=re.S)
                txt_n = re.sub(r"^\s*name\s*=\s*[^|]*\|?", "", txt_n).strip()
                if txt_n:
                    notas_efn[(mm_[-1].group(1), mm_[-1].group(2))] = limpar(txt_n)
            limpo = limpo[:me.start()] + limpo[fim:]
        limpo = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", limpo, flags=re.S)
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        # W.O. ("+:-" = vitória do mandante, "-:+" = do visitante, sem gols nas tabelas): 3-0 com os gols de campo 0-0
        wo = {(a, b): x for a, b, x in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*([+-])\s*:\s*[+–-]", limpo)}
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)\+\s*:\s*[–-]", r"\g<1>3–0", limpo)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)[–-]\s*:\s*\+", r"\g<1>0–3", limpo)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*[^\n|]*?\[\[([^\]|]+)", bloco))
        notas = {(a, b): re.sub(r"\{\{.*$|<ref.*$", "", re.split(r"\|\s*[\w ]+=", v)[0]).strip()
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        for k_, v_ in notas_efn.items():
            notas.setdefault(k_, v_)
        jogos = []
        for (a, b), pl in g["jogos"].items():
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:
                    n = notas[k]
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "nota": limpar(n) or None, "wo": (a, b) in wo})
        for a_, b_, motivo in TROCA_MATRIZ.get(t, []):   # dois clubes com os rótulos trocados na matriz (todos os jogos)
            sw = {a_: b_, b_: a_}
            for j in jogos:
                j["m"], j["v"] = sw.get(j["m"], j["m"]), sw.get(j["v"], j["v"])
                if {j["m"], j["v"]} & {a_, b_}:
                    j["troca"] = f"rótulos da matriz da Wikipédia corrigidos: {motivo}"
        for j in jogos:   # placar da matriz que uma 3ª fonte corrige (HUN1-009)
            k = (t, j["m"], j["v"], j["gm"], j["gv"])
            if k in CORRIGE_MATRIZ:
                gm2, gv2, fonte = CORRIGE_MATRIZ[k]
                j["troca"] = f"placar de {fonte}; a matriz da Wikipédia dá {j['gm']}-{j['gv']}, que não fecha com as tabelas"
                j["gm"], j["gv"] = gm2, gv2
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos, "inicio": mm.start(),
                       "caminho": caminho(mm.start()) or [], "usado": False})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho, "links": usados_link}


def caiu_marca(x: dict) -> bool:
    return bool({s.strip() for s in (x["status"] or "").split(",")} & {"R", "REL"}) or x["resultado"] in ("R", "REL")


def fase_de(cam: list[str]) -> tuple[str, str | None]:
    """A fase de uma tabela pelo título da seção ("Group A", "Second phase / Top Six", "Opening Round / Second phase /
    Play-Out", "Second round")."""
    c = " / ".join(cam).lower()
    turno = "1º Turno - " if "opening" in c else "2º Turno - " if "closing" in c else ""
    if re.search(r"group a\b", c):
        return "Primeira fase", "A"
    if re.search(r"group b\b", c):
        return "Primeira fase", "B"
    if re.search(r"top six|championship", c):
        return turno + "Grupo do título", None
    if re.search(r"play-?out|relegation", c):
        return turno + "Grupo de rebaixamento", None
    if re.search(r"second (round|phase|stage)", c):
        return "Segunda fase", None
    if re.search(r"first (round|phase|stage)", c):
        return turno + "Primeira fase", None
    return "Liga", None


def tabelas_liga(W: dict) -> list[dict]:
    return [tb for tb in W["tbs"] if tb["ativos"] and not FORA_SECAO.search(" / ".join(tb["caminho"]))]


def tabela_agregada(W: dict) -> dict | None:
    return next((tb for tb in W["tbs"] if re.search(r"(?i)aggregate", " / ".join(tb["caminho"]))), None)


def blocos_da(W: dict, tb: dict) -> list[dict]:
    """Os blocos da matriz de uma tabela: os de clubes dela (um a menos: o excluído no meio da temporada), primeiro os da
    mesma seção de cima ("Opening Round", "First round"), depois os sem dono."""
    cs = {x["clube"] for x in tb["ativos"]}
    cand = [b for b in W["blocos"] if not b["usado"] and b["clubes"] <= cs | {x["clube"] for x in tb["times"]}
            and len(b["clubes"] & cs) >= len(cs) - 1]
    mesma = [b for b in cand if b["caminho"][:1] == tb["caminho"][:1]]
    res = mesma or cand
    if len(tbs_iguais := [t_ for t_ in W["tbs"] if {x["clube"] for x in t_["ativos"]} == cs]) > 1 and not mesma:
        res = []   # (duas tabelas com os mesmos clubes e nenhum bloco na seção: não dá para saber de qual é)
    _ = tbs_iguais
    for b in res:
        b["usado"] = True
    return res


# ------------------------------------------------------------------ RSSSF
HIST: dict = {}


def hist() -> dict:
    if not HIST:
        HIST.update(rsssf_mlt.hist(DADOS / "rsssf" / "malthist.html"))
    return HIST


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if ano_inicio(t) < 1992 or not arq.exists():
        return None
    return rsssf_mlt.texto(arq), rsssf_url(t)


def tabelas_rsssf(t: str) -> tuple[list[dict], str]:
    """As tabelas da 1ª divisão na RSSSF: a página da temporada (sem a "Halfway Table"); sem tabela nela (1993/94) ou antes
    de 1992/93, as da malthist.html."""
    pg = pagina_rsssf(t)
    if pg:
        tbs = [b for b in rsssf_mlt.tabelas(pg[0]) if "halfway" not in b["secao"].lower() and len(b["linhas"]) > 1]
        if tbs:
            return tbs, pg[1]
    h = hist().get(t)
    return ([b for b in h["tabelas"] if "mini-league" not in b["secao"].lower()] if h else []), URL_HIST


def campeoes_rsssf() -> dict[str, str]:
    """maltchamp.html: "1909/10 Floriana                 Sliema Wanderers" (o campeão é a 1ª coluna)."""
    t = rsssf_mlt.texto(DADOS / "rsssf" / "maltchamp.html")
    res = {}
    for m in re.finditer(r"^(\d{4})/(\d{2})\s+(\S.*?)\s{2,}", t, re.M):
        if "not organized" in m.group(3) or "not held" in m.group(3):
            continue
        res[f"{m.group(1)}/{m.group(2)}"] = m.group(3).strip()
    return res


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    s = re.sub(r"\s*\((?:luqa|luxol)\)", "", s or "", flags=re.I)
    return clubes.esd(re.sub(r"\b((?:[A-Z]\.){2,})", lambda m: m.group(1).replace(".", ""), s).strip(), t)


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Sliema W.", "Pietà H.", "Msida SJ", "Naxxar L.") entre os clubes da temporada: o do cadastro,
    ou os clubes cujo nome (ou nome de época) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    if c in cs:
        return {c}
    n = _normal(re.sub(r"\(.*?\)", "", nome)).split()
    n = [w for w in n if w not in ("fc", "sc")]
    res = set()
    for c in cs:
        for alvo_ in {c} | set(clubes.NOMES_EPOCA.get(c, [])):
            alvo = _normal(alvo_).split()
            k = 0
            for w in alvo:
                if k < len(n) and w.startswith(n[k]):
                    k += 1
            if n and k == len(n) and alvo[0].startswith(n[0]):
                res.add(c)
    return res


# ------------------------------------------------------------------ ogol
HORA_AVISOS: dict[str, list[str]] = defaultdict(list)   # (PE-T1) os jogos do ogol que ficam sem hora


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
            if mudou_dia(o.get("data"), o["hora"], "ogol", "mlt-1"):
                n += jogado
                o = dict(o, hora=None)
            else:
                h = hora_local(o.get("data"), o["hora"], "ogol", "mlt-1")
                if h and h < "08:00":   # (antes das 8 da manhã: erro do ogol, como nos 5 de 2015/16 do gib-1)
                    cedo += jogado
                    h = None
                o = dict(o, hora=h)
        res.append(o)
    if n:
        HORA_AVISOS[t].append(f"{n} jogo{'s' if n > 1 else ''} do ogol com a hora (de Brasília) depois da meia-noite na "
                              f"hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): fica{'m' if n > 1 else ''} "
                              "sem hora, com a data do ogol, que pode estar um dia antes")
    if cedo:
        HORA_AVISOS[t].append(f"{cedo} jogo{'s' if cedo > 1 else ''} do ogol com a hora antes das 8 da manhã na hora local "
                              f"(um erro do ogol): fica{'m' if cedo > 1 else ''} sem hora")
    return res


def carregar_ogol(t: str) -> list[dict]:
    arq = DADOS / "ogol" / f"mlt1_{t.replace('/', '-')}.json"
    if not arq.exists():
        return []
    res = []
    for o in hora_ogol(t, json.loads(arq.read_text(encoding="utf-8"))):
        m = clubes.ogol(o["mandante_id"], t) or clubes.esd(o["mandante"], t)
        v = clubes.ogol(o["visitante_id"], t) or clubes.esd(o["visitante"], t)
        res.append({"m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"], "gm": o["gols_mandante"],
                    "gv": o["gols_visitante"], "data": o["data"], "hora": o.get("hora") or None, "rodada": o["rodada"],
                    "fase_og": o["fase"] if not o["rodada"] else "R", "id": str(o["id"]), "resultado": o["resultado"],
                    "ids": (o["mandante_id"], o["visitante_id"])})
    return res


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])   # W.O.: as tabelas contam os gols de campo (0-0)
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gp_t; x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += pts[k - 1]
    return t


def ordenar(t, ajuste, criterio, jogos, pts) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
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
            g.sort(key=lambda c: (-(mini[c][6] + mini[c][7]), -(mini[c][4] - mini[c][5]), -mini[c][4], *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0)
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ montagem das fases
def _jogo(m, v, gm, gv, fase, grupo=None, fonte="Wikipédia (matriz)", obs=None, nm=None, nv=None) -> dict:
    return {"m": m, "v": v, "nm": nm or m, "nv": nv or v, "gm": gm, "gv": gv, "fase": fase, "grupo": grupo, "rodada": None,
            "data": None, "hora": None, "fonte": fonte, "fonte_id": None, "especial": None, "pen": None, "pen_venc": None,
            "campo": None, "obs": obs, "autores_rs": None, "autores_fonte": None}


def etapas_wiki(t: str, W: dict, ocorr: list[str]) -> list[dict]:
    """Uma etapa por tabela da Wikipédia (a fase pelo título da seção), com os jogos da matriz dela."""
    etapas = []
    for tb in tabelas_liga(W):
        fase, grupo = fase_de(tb["caminho"])
        js = []
        for b in blocos_da(W, tb):
            for w in b["jogos"]:
                j = _jogo(w["m"], w["v"], w["gm"], w["gv"], fase, grupo, nm=w["nm"], nv=w["nv"])
                if w.get("nota"):
                    j["obs"] = f"nota da matriz da Wikipédia: {w['nota']}"
                if w.get("troca"):
                    j["obs"] = "; ".join(x for x in (j["obs"], w["troca"]) if x)
                if w["wo"]:
                    venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                    j["especial"], j["campo"] = "awd", (0, 0)
                    j["obs"] = "; ".join(x for x in (j["obs"], f"W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+:-\" "
                                                                f"na matriz da Wikipédia; o 3-0 é o placar do pacote)") if x)
                elif w.get("nota") and re.search(r"(?i)award|walk ?over|forfeit", w["nota"]):
                    j["especial"] = "awd"
                js.append(j)
        for m, v, gm, gv, wo, obs in EXTRAS_WIKI.get(t, []):
            j = _jogo(m, v, gm, gv, fase, grupo, fonte="Wikipédia (tabela de confrontos)",
                      obs=f"sem data; mando não informado (a ordem da tabela de confrontos da Wikipédia); {obs}")
            if wo:
                j["especial"], j["campo"] = "awd", (0, 0)
            js.append(j)
        if t in EXTRAS_WIKI:
            ocorr.append(f"o artigo não tem a matriz: os {len(EXTRAS_WIKI[t])} jogos da tabela de confrontos da Wikipédia "
                         f"(sem data e sem o mando)")
        turno = fase.split(" - ")[0] + " - " if " - " in fase else ""
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "jogos": js, "base": [], "rs": None, "turno": turno,
                       "sem_jogos": not js, "acumula": False})
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
    # a base das fases finais: os jogos da 1ª fase (do mesmo turno) dos clubes do grupo
    for e in etapas:
        if not e["fase"].endswith(("Grupo do título", "Grupo de rebaixamento", "Segunda fase")):
            continue
        cs = {x["clube"] for x in e["tb"]["ativos"]}
        prim = [k for e2 in etapas if e2["fase"] == e["turno"] + "Primeira fase" for k in e2["jogos"]]
        e["base"] = [k for k in prim if ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))]
    return etapas


def dist_etapa(e: dict, pts, cs=None) -> int:
    """A distância dos jogos da fase às tabelas publicadas (a da Wikipédia e a da RSSSF; a da RSSSF acumulada com a 1ª
    fase quando é assim que ela vem)."""
    c_ = calcular((e["base"] + e["jogos"]) if e["acumula"] else e["jogos"], pts)
    pares = [({x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}, c_)]
    if e["rs"]:
        c_rs = calcular(e["base"] + e["jogos"], pts) if e.get("rs_acum") else c_
        pares.append(({x["clube"]: pub_rs(x)[:6] for x in e["rs"]}, c_rs))
    return sum(abs(cc[c][q] - p_[c][q]) for p_, cc in pares for c in (cs or p_) if c in p_ for q in range(6))


def casar_rs_tabela(t: str, etapas: list[dict], pts, ocorr: list[str]) -> None:
    """A tabela da RSSSF de cada fase, casada pelo nome e, no que sobrar, pelos números (casar_tabela); a RSSSF dá as fases
    finais acumuladas (28 jogos) e a Wikipédia só a 2ª fase: casa a que tiver os mesmos jogos por clube que a da Wikipédia
    ou que a 1ª fase mais a 2ª."""
    livres, url = tabelas_rsssf(t)
    livres = list(livres)
    for e in sorted(etapas, key=lambda e: -len(e["tb"]["ativos"])):
        if e["sem_jogos"]:
            continue
        n = len(e["tb"]["ativos"])
        casadas = []
        for k, b in enumerate(livres):
            tr = b["linhas"]
            if len(tr) != n:
                continue
            pw = Counter(pub_wiki(y, pts)[0] for y in e["tb"]["ativos"])
            acum = Counter(calcular(e["base"] + e["jogos"], pts)[y["clube"]][0] for y in e["tb"]["ativos"])
            jr = Counter(x["jogos"] for x in tr)
            if sum((jr & pw).values()) < n / 2 and sum((jr & acum).values()) < n / 2:
                continue
            f_ = []
            ok = casar_tabela.casar(tr, e["tb"]["ativos"],
                                    lambda nm: set(clubes.familia(nome_rs_1(nm, t))) if nome_rs_1(nm, t) else set(),
                                    lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
            if not ok:
                cs_ = {y["clube"] for y in e["tb"]["ativos"]}
                ok = []
                for x in tr:   # (pelo nome curto, entre os clubes da fase)
                    c_ = nome_rs_curto(x["nome"], cs_, t)
                    if len(c_) != 1:
                        ok = []
                        break
                    ok.append(dict(x, clube=c_.pop(), casado_por="nome"))
                if len({x["clube"] for x in ok}) != n:
                    ok = []
            if ok:
                casadas.append((0 if sum((jr & pw).values()) >= n / 2 else 1, k, ok, sum((jr & pw).values()) < n / 2))
        if casadas:
            _, k, ok, acum_rs = min(casadas, key=lambda c_: c_[:2])
            e["rs"], e["fonte_rs"], e["rs_acum"] = ok, url, acum_rs
            livres.pop(k)
        elif e is max(etapas, key=lambda e: len(e["tb"]["ativos"])):
            ocorr.append("tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)")


# ------------------------------------------------------------------ fontes jogo a jogo (ogol e RSSSF)
def etapa_rs(secao: str, etapas: list[dict]) -> dict | None:
    """A fase da seção da RSSSF ("Championship Pool", "Opening Round / Top-6 Playoff", "Final Stage")."""
    s = secao.lower()
    turno = "1º Turno - " if "opening" in s else "2º Turno - " if "closing" in s else ""
    if re.search(r"championship|top-6", s):
        alvo = turno + "Grupo do título"
    elif re.search(r"relegation|bottom-6", s):
        alvo = turno + "Grupo de rebaixamento"
    elif "final stage" in s:
        alvo = "Segunda fase"
    else:
        alvo = turno + "Primeira fase"
    for f in (alvo, "Liga"):
        e = next((e for e in etapas if e["fase"] == f), None)
        if e:
            return e
    return None


# D-228: as contas da regra do intervalo de datas, para o relatório
N_D228: Counter = Counter()


def externos_rsssf(t: str, etapas: list[dict], cs: set, ocorr: list[str]) -> tuple[list[dict], list[dict]]:
    """Os jogos das rodadas da RSSSF (a liga, por fase) e as decisões depois da tabela da página da temporada."""
    pg = pagina_rsssf(t)
    if not pg:
        return [], []
    lista = rsssf_mlt.jogos(pg[0], t)
    if t == "1993/94":
        lista = rsssf_mlt.cruzada(pg[0])
    liga, decisoes, sem_nome = [], [], []
    for r in lista:
        sec = r["secao"]
        if re.search(r"(?i)promotion", sec):
            continue
        a_, b_ = nome_rs_curto(r["m"], cs, t), nome_rs_curto(r["v"], cs, t)
        if len(a_) != 1 or len(b_) != 1:
            sem_nome.append(f"{r['m']} x {r['v']}")
            continue
        x = dict(r, m=a_.pop(), v=b_.pop(), nm=r["m"], nv=r["v"])
        decisao = (re.search(r"(?i)final four|place playoff|place match|playoff against|^relegation playoff$|"
                             r"^championship playoff$", sec) and r["rodada"] is None) or \
            re.search(r"(?i)final four|place playoff|place match|playoff against", sec)
        if decisao:
            decisoes.append(x)
        else:
            x["etapa"] = etapa_rs(sec, etapas)
            liga.append(x)
    if sem_nome:
        ocorr.append(f"{len(sem_nome)} jogos da RSSSF com clube fora da temporada ou sem cadastro (fora da conferência; ex.: "
                     f"{sem_nome[0]})")
    return liga, decisoes


def etapa_ogol(o: dict, etapas: list[dict], datas_turno: dict) -> dict | None:
    """A fase de um jogo do ogol: "R" (rodada) é a 1ª fase (2014/15 e 2015/16: até a 22ª; depois, a 2ª fase), "POff" o grupo
    do título, "POut" o de rebaixamento; em 2024/25 e 2025/26, o turno pela data."""
    turno = ""
    if datas_turno:
        turno = "2º Turno - " if o["data"] >= datas_turno["2º Turno - "] else "1º Turno - "
    f = o["fase_og"]
    if f in ("R", "1F", "C"):   # ("1F" em 2021/22 e "C" em 2008/09: a 1ª fase, sem a rodada)
        if any(e["fase"] == "Segunda fase" for e in etapas) and (o["rodada"] or 0) > 22:
            alvo = "Segunda fase"
        else:
            alvo = turno + "Primeira fase"
    elif f == "2F":   # (2014/15 e 2015/16: a 3ª volta, depois da divisão dos pontos)
        alvo = "Segunda fase"
    elif f == "POff":
        alvo = turno + "Grupo do título"
    elif f == "POut":
        alvo = turno + "Grupo de rebaixamento"
    else:
        return None
    for nome in (alvo, "Liga"):
        e = next((e for e in etapas if e["fase"] == nome), None)
        if e:
            return e
    return None


def casar(js: list[dict], xs: list[dict]) -> tuple[list[tuple], list[dict], list[dict]]:
    """Casa os jogos da matriz (js) com os de outra fonte (xs) na mesma fase, par a par (o par sem ordem): a combinação
    que mais casa o mesmo mando com o mesmo placar, depois o mando trocado com o mesmo resultado, depois o mesmo mando com
    outro placar (nas ligas de três turnos o par se enfrenta três vezes). Devolve [(jogo, externo, tipo)], os jogos sem
    par e os externos sem par."""
    from itertools import permutations

    def nota(j, x):
        if (x["m"], x["v"], x["gm"], x["gv"]) == (j["m"], j["v"], j["gm"], j["gv"]):
            return 3, "igual"
        if (x["v"], x["m"], x["gv"], x["gm"]) == (j["m"], j["v"], j["gm"], j["gv"]):
            return 2, "mando"
        if (x["m"], x["v"]) == (j["m"], j["v"]):
            return 1, "placar"
        if (x["v"], x["m"]) == (j["m"], j["v"]):   # (o mando trocado e outro placar: 2002/03, Mosta x Hamrun)
            return 0.5, "mando_placar"
        return 0, None
    por_j, por_x = defaultdict(list), defaultdict(list)
    for j in js:
        por_j[frozenset((j["m"], j["v"]))].append(j)
    for x in xs:
        por_x[frozenset((x["m"], x["v"]))].append(x)
    pares, sem, livres = [], [], []
    for k in sorted(set(por_j) | set(por_x), key=lambda k: sorted(k)):
        a, b = por_j.get(k, []), por_x.get(k, [])
        if not a or not b:
            sem += a
            livres += b
            continue
        melhor = None
        if len(a) <= len(b):
            for perm in permutations(range(len(b)), len(a)):
                s_ = [nota(a[i], b[q]) for i, q in enumerate(perm)]
                tot = sum(n for n, _ in s_)
                if melhor is None or tot > melhor[0]:
                    melhor = (tot, [(i, q, tp) for i, (q, (n, tp)) in enumerate(zip(perm, s_))])
        else:
            for perm in permutations(range(len(a)), len(b)):
                s_ = [nota(a[i], b[q]) for q, i in enumerate(perm)]
                tot = sum(n for n, _ in s_)
                if melhor is None or tot > melhor[0]:
                    melhor = (tot, [(i, q, tp) for q, (i, (n, tp)) in enumerate(zip(perm, s_))])
        usados_a, usados_b = set(), set()
        for i, q, tp in melhor[1]:
            if tp is None:
                continue
            pares.append((a[i], b[q], tp))
            usados_a.add(i)
            usados_b.add(q)
        sem += [j for i, j in enumerate(a) if i not in usados_a]
        livres += [x for q, x in enumerate(b) if q not in usados_b]
    return pares, sem, livres


def esperados_fase(e: dict, pts) -> int:
    """Os jogos da fase pela tabela publicada (sem os da 1ª fase, quando ela acumula)."""
    tot = sum(pub_wiki(x, pts)[0] for x in e["tb"]["ativos"])
    if e["acumula"]:
        cs = {x["clube"] for x in e["tb"]["ativos"]}
        tot -= sum((j["m"] in cs) + (j["v"] in cs) for j in e["base"])
    return tot // 2


def aplicar_externo(t: str, etapas: list[dict], xs: list[dict], fonte: str, pts, ocorr: list[str],
                    com_data: bool = True) -> list[dict]:
    """Os jogos de uma fonte (ogol ou RSSSF) nos da matriz, fase a fase: data, hora, rodada e código; o placar diferente
    fica o que fecha melhor com as tabelas (o da matriz no empate, a menos que a outra fonte jogo a jogo concorde com o
    novo). Devolve os jogos da fonte sem par na matriz."""
    sobras = []
    por_e = defaultdict(list)
    for x in xs:
        if x.get("etapa") is not None:
            por_e[id(x["etapa"])].append(x)
        else:
            sobras.append(x)
    n_casados = n_dif = 0
    for e in etapas:
        lista = por_e.get(id(e), [])
        if not lista:
            continue
        pares, sem_j, sem_x = casar(e["jogos"], lista)
        # a matriz incompleta (2014/15: a da 3ª volta só com 42 dos 66 jogos; 2025/26: quase vazia): os jogos da outra
        # fonte sem par entram, quando cabem nos jogos que a tabela publicada conta
        falta = esperados_fase(e, pts) - len(e["jogos"])
        if sem_x and 0 < len(sem_x) <= falta:
            for x in sorted(sem_x, key=lambda x: (x.get("data") or "", x["m"])):
                j = _jogo(x["m"], x["v"], x["gm"], x["gv"], e["fase"], e["grupo"], fonte=fonte, nm=x["nm"], nv=x["nv"],
                          obs=f"jogo que a matriz da Wikipédia não tem: placar d{'o' if fonte == 'ogol' else 'a'} {fonte}")
                j["data"], j["rodada"] = x.get("data"), x.get("rodada")
                if fonte == "RSSSF" and x.get("intervalo"):
                    j["_iv"] = x["intervalo"]   # (D-228)
                j["hora"] = x.get("hora") if fonte == "ogol" else None
                j["fonte_id"] = f"ogol:{x['id']}" if x.get("id") else None
                if x.get("nota") and re.search(r"(?i)award", x["nota"]):
                    j["especial"] = "awd"
                if x.get("nota"):
                    j["obs"] += f"; RSSSF: {x['nota']}"
                j.setdefault("ext", {})[fonte] = (x["gm"], x["gv"], "igual")
                e["jogos"].append(j)
            ocorr.append(f"{len(sem_x)} jogos que a matriz da Wikipédia não tem na fase {e['fase']} (ela tem "
                         f"{len(e['jogos']) - len(sem_x)} dos {esperados_fase(e, pts)}): entram pel{'o' if fonte == 'ogol' else 'a'} "
                         f"{fonte}")
        else:
            sobras += sem_x
        for j, x, tipo in pares:
            n_casados += 1
            j.setdefault("ext", {})[fonte] = (x["gm"], x["gv"], tipo)
            if fonte == "RSSSF" and x.get("intervalo"):
                j["_iv"] = x["intervalo"]   # (D-228: a RSSSF dá só o intervalo de datas da rodada)
            if com_data:
                if x.get("data") and (not j["data"] or fonte == "ogol"):
                    if j["data"] and j["data"] != x["data"]:
                        j["data_outra"] = j["data"]
                    j["data"] = x["data"]
                if x.get("hora") and fonte == "ogol":
                    j["hora"] = x["hora"]
                if x.get("rodada") and (not j["rodada"] or fonte == "ogol"):
                    j["rodada"] = x["rodada"]
                if x.get("id"):
                    j["fonte_id"] = f"ogol:{x['id']}"
                j["fonte"] = "ogol" if fonte == "ogol" else (j["fonte"] + " + RSSSF" if "RSSSF" not in j["fonte"] else
                                                             j["fonte"])
                if fonte == "ogol":
                    j["fonte"] = "ogol + Wikipédia (matriz)"
            if fonte == "RSSSF" and x.get("nota"):
                if re.search(r"(?i)award", x["nota"]):
                    j["especial"] = j["especial"] or "awd"
                j["obs"] = "; ".join(y for y in (j["obs"], f"RSSSF: {x['nota']}") if y)
            if fonte == "RSSSF" and x.get("gols_txt") and tipo == "igual":
                au = rsssf_mlt.autores(x["gols_txt"], j["gm"], j["gv"])
                if au:
                    j["autores_rs"], j["autores_fonte"] = au, "RSSSF"
            tp_og = j["ext"].get("ogol", (None, None, None))[2] if fonte == "RSSSF" else None
            nota_m = CORRECAO_JOGO.get((t, j["m"], j["v"])) if fonte == "RSSSF" else None
            if (tipo in ("mando", "mando_placar") and fonte == "RSSSF" and not x.get("matriz")
                    and tp_og not in ("mando", "mando_placar") and not nota_m):
                # a RSSSF sozinha dá a outra casa: fica o mando da matriz (REGRA_MANDO)
                j["obs"] = "; ".join(y for y in (j["obs"], f"a RSSSF dá o jogo na outra casa ({x['nm']} x {x['nv']}); fica "
                                                           f"o mando da matriz da Wikipédia") if y)
                j["_mando_so_rs"] = f"{j['m']} x {j['v']} ({j['gm']}-{j['gv']})"
            elif tipo in ("mando", "mando_placar") and fonte == "RSSSF" and not x.get("matriz"):
                # a outra casa com duas fontes: o ogol e a RSSSF, ou a nota da matriz e a RSSSF (REGRA_MANDO, CORRECAO_JOGO)
                velho = f"{j['m']} {j['gm']}-{j['gv']} {j['v']}"
                if j.get("_obs_og_mando"):   # (a observação do ogol, de quando ele estava sozinho, sai)
                    j["obs"] = "; ".join(y for y in j["obs"].replace(j["_obs_og_mando"], "").split("; ") if y)
                    if j.get("_ocorr_og_mando") in ocorr:
                        ocorr.remove(j["_ocorr_og_mando"])
                j["m"], j["v"], j["nm"], j["nv"], j["gm"], j["gv"] = j["v"], j["m"], j["nv"], j["nm"], j["gv"], j["gm"]
                if j.get("campo"):
                    j["campo"] = (j["campo"][1], j["campo"][0])
                for f_, (g1, g2, tp) in list(j["ext"].items()):
                    if f_ != fonte:
                        j["ext"][f_] = (g1, g2, {"igual": "mando", "mando": "igual", "placar": "mando_placar",
                                                 "mando_placar": "placar"}.get(tp, tp))
                j["ext"][fonte] = (x["gm"], x["gv"], "igual" if tipo == "mando" else "placar")
                if nota_m:
                    o_ = (f"mando da nota da matriz da Wikipédia e das rodadas da RSSSF (a célula da matriz dá {velho}, que é só "
                          f"o lugar do jogo nela)")
                else:
                    o_ = f"mando do ogol e das rodadas da RSSSF, que concordam (a matriz da Wikipédia dá {velho}, na outra casa)"
                j["obs"] = "; ".join(y for y in (j["obs"], o_) if y)
                if j["ext"].get("ogol", (None, None, None))[2] in ("mando", "mando_placar"):   # (o ogol fica sozinho contra)
                    j["obs"] = "; ".join(y for y in (j["obs"], "o ogol dá o jogo na outra casa; fica o mando da nota da "
                                                               "matriz e da RSSSF (regra única do mando, decisão do "
                                                               "Guilherme, 24/12/2026)") if y)
                n_dif += 1
                j["_mando_rs"] = velho
            elif tipo in ("mando", "mando_placar"):
                o_ = (f"{'o' if fonte == 'ogol' else 'a'} {fonte} dá o jogo na outra casa ({x['nm']} x {x['nv']}); fica "
                      f"o mando da matriz da Wikipédia")
                j["obs"] = "; ".join(y for y in (j["obs"], o_) if y)
                ocorr.append(f"{j['m']} x {j['v']} ({j['gm']}-{j['gv']}): {'o' if fonte == 'ogol' else 'a'} {fonte} dá o jogo na outra casa; fica o mando da "
                             f"matriz da Wikipédia")
                if fonte == "ogol":   # (sai, se a RSSSF concordar com o ogol: REGRA_MANDO)
                    j["_obs_og_mando"], j["_ocorr_og_mando"] = o_, ocorr[-1]
            if tipo == "placar":
                n_dif += 1
        for j in sem_j:
            j.setdefault("sem_par", []).append(fonte)
    return sobras


def resolver_placares(t: str, etapas: list[dict], pts, ocorr: list[str]) -> None:
    """Placar diferente entre a matriz e as outras fontes (ogol, RSSSF): as trocas que diminuem a distância da fase inteira
    às tabelas publicadas (Wikipédia e RSSSF), uma a uma e duas a duas (a matriz com dois jogos do mesmo clube trocados só
    fecha com as duas trocas juntas); no empate, fica o placar das duas outras fontes quando elas concordam entre si, e a
    matriz nos outros casos."""
    for e in etapas:
        pend = []
        for j in e["jogos"]:
            difs = {}
            for f, (gm, gv, tipo) in sorted(j.get("ext", {}).items()):
                pl = (gm, gv) if tipo not in ("mando", "mando_placar") else (gv, gm)
                if tipo in ("placar", "mando", "mando_placar") and pl != (j["gm"], j["gv"]):
                    difs[f] = pl
            for pl in dict.fromkeys(difs.values()):
                pend.append((j, pl, [f for f, x in difs.items() if x == pl], (j["gm"], j["gv"])))
        if not pend:
            continue
        feitos = set()
        while True:
            base = dist_etapa(e, pts)
            melhor = None
            cands = [[x] for x in pend] + [[a, b] for i, a in enumerate(pend) for b in pend[i + 1:] if a[0] is not b[0]]
            for grupo in cands:
                if any(id(x[0]) in feitos for x in grupo):
                    continue
                velhos = [(x[0]["gm"], x[0]["gv"]) for x in grupo]
                for x in grupo:
                    x[0]["gm"], x[0]["gv"] = x[1]
                d = dist_etapa(e, pts)
                for x, v in zip(grupo, velhos):
                    x[0]["gm"], x[0]["gv"] = v
                if d < base and (melhor is None or d < melhor[0]):
                    melhor = (d, grupo)
            if not melhor:
                break
            for j, pl, fontes, mz in melhor[1]:
                j["gm"], j["gv"] = pl
                feitos.add(id(j))
                junto = " (junto com o outro jogo trocado)" if len(melhor[1]) > 1 else ""
                nome = " e ".join(fontes)
                j["obs"] = "; ".join(y for y in (j["obs"], f"placar d{'o' if fontes[0] == 'ogol' else 'a'} {nome}, que fecha com "
                                                           f"as tabelas{junto}; a matriz da Wikipédia dá {mz[0]}-{mz[1]}") if y)
                ocorr.append(f"{j['m']} x {j['v']} ({j['data'] or 'sem data'}): fica {pl[0]}-{pl[1]} ({nome}), que fecha melhor "
                             f"com as tabelas{junto}; a matriz da Wikipédia dá {mz[0]}-{mz[1]}")
        for j, pl, fontes, mz in pend:
            if id(j) in feitos:
                continue
            base = dist_etapa(e, pts)
            j["gm"], j["gv"] = pl
            d = dist_etapa(e, pts)
            if len(fontes) >= 2 and d == base:
                feitos.add(id(j))
                j["obs"] = "; ".join(y for y in (j["obs"], f"placar do {' e da '.join(fontes)} (as duas concordam; as tabelas não "
                                                           f"decidem); a matriz da Wikipédia dá {mz[0]}-{mz[1]}") if y)
                ocorr.append(f"{j['m']} x {j['v']} ({j['data'] or 'sem data'}): fica {pl[0]}-{pl[1]} ({' e '.join(fontes)}, que "
                             f"concordam; as tabelas não decidem); a matriz da Wikipédia dá {mz[0]}-{mz[1]}")
                continue
            j["gm"], j["gv"] = mz
            como = "melhor" if d > base else "igual"
            ocorr.append(f"placar diferente — {j['m']} x {j['v']} ({j['data'] or 'sem data'}): matriz da Wikipédia "
                         f"{mz[0]}-{mz[1]}, {' e '.join(fontes)} {pl[0]}-{pl[1]} (fica a matriz, que fecha {como} com as "
                         f"tabelas)")


# ------------------------------------------------------------------ decisões depois da tabela
LINK_W = r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]"


def fichas_wiki(W: dict) -> list[dict]:
    """As fichas ("football box") do artigo: times, placar, data, pênaltis e os autores dos gols ({{goal|13}})."""
    res = []
    for fb in re.findall(r"(?is)\{\{\s*(?:#invoke:\s*)?football box(.*?)\n\}\}", W["texto"]):
        campo = dict((k.strip().lower(), v.strip()) for k, v in re.findall(r"\n\s*\|\s*([A-Za-z0-9_]+)\s*=([^\n]*)", fb))
        a_, b_ = re.search(LINK_W, campo.get("team1", "")), re.search(LINK_W, campo.get("team2", ""))
        pl = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("score", ""))
        if not (a_ and b_ and pl):
            continue
        try:
            data = datetime.strptime(re.sub(r"\{\{.*?\}\}|<.*?>", "", campo.get("date", "")).strip(), "%d %B %Y").date().isoformat()
        except ValueError:
            data = None
        pk = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("penaltyscore", ""))
        res.append({"m": W["ident"](a_.group(1), a_.group(2) or a_.group(1)),
                    "v": W["ident"](b_.group(1), b_.group(2) or b_.group(1)), "gm": int(pl.group(1)), "gv": int(pl.group(2)),
                    "data": data, "hora": (re.match(r"\d{1,2}:\d{2}", campo.get("time", "")) or [None])[0],
                    "pen": (int(pk.group(1)), int(pk.group(2))) if pk else None,
                    "aet": campo.get("aet", "").strip().lower() in ("y", "yes")})
    return res


def _motivo_hist(tipo: str) -> str:
    return {"título": "desempate pelo título", "league": "desempate pelo título",
            "relegation": "desempate pela queda (o perdedor caiu)", "second place": "desempate pelo 2º lugar",
            "third place": "desempate pelo 3º lugar", "replay": "jogo extra do desempate (o 1º empatou)"}.get(tipo, "desempate")


def decisoes(t: str, W: dict, cs: set, rs_dec: list[dict], ogol_dec: list[dict], pts, etapas, ocorr: list[str]) -> list[dict]:
    """As decisões depois da tabela entre clubes da 1ª divisão: os desempates da malthist (até 1998/99) e os das páginas de
    temporada (desempates de colocação, Final Four, barragens internas), com a data da RSSSF, das fichas da Wikipédia ou do
    ogol (o código do jogo também)."""
    lista = []
    h = hist().get(t) if ano_inicio(t) <= 1998 else None
    tipo_ant = None
    for d in (h or {}).get("decisoes", []):
        a_, b_ = nome_rs_curto(d["a"], cs, t), nome_rs_curto(d["b"], cs, t)
        if len(a_) != 1 or len(b_) != 1:
            raise SystemExit(f"{t}: desempate da RSSSF sem os clubes na tabela: {d['linha']} ({sorted(a_)}, {sorted(b_)})")
        tipo = tipo_ant if d["replay"] and tipo_ant else d["tipo"]
        tipo_ant = tipo
        motivo = _motivo_hist(tipo) + ("; jogo extra (o 1º empatou)" if d["replay"] else "")
        lista.append({"m": a_.pop(), "v": b_.pop(), "gm": d["gm"], "gv": d["gv"], "pen": d["pen"], "data": None,
                      "fase": "Desempate", "motivo": motivo, "nota": None, "fonte": f"RSSSF ({URL_HIST})"})
    for x in rs_dec:
        sec = x["secao"].lower()
        if "semifinal" in sec:
            fase, motivo = "Semifinal", "semifinal da Final Four (jogo único)"
        elif "third place match" in sec and "final four" in sec:
            fase, motivo = "Disputa do 3º lugar", "disputa do 3º lugar da Final Four (jogo único)"
        elif "final four" in sec:
            fase, motivo = "Final", "final da Final Four (jogo único)"
        elif "11th place" in sec:
            fase, motivo = "Desempate", "jogo do 11º lugar do 2º turno (o perdedor foi à barragem de rebaixamento)"
        elif "relegation" in sec:
            fase, motivo = "Desempate", "barragem de rebaixamento entre clubes da 1ª divisão (o perdedor caiu)"
        elif "championship" in sec:
            fase, motivo = "Desempate", "desempate pelo título"
        elif "third place" in sec:
            fase, motivo = "Desempate", "desempate pelo 3º lugar"
        elif "sixth place" in sec:
            fase, motivo = "Desempate", "desempate pelo 6º lugar (a vaga no grupo do título)"
        else:
            fase, motivo = "Desempate", "desempate de colocação"
        nota = x.get("nota") or ""
        mp = re.search(r"(\d+)-(\d+) pen", nota)
        lista.append({"m": x["m"], "v": x["v"], "gm": x["gm"], "gv": x["gv"], "data": x["data"],
                      "pen": (int(mp.group(1)), int(mp.group(2))) if mp else None, "fase": fase, "motivo": motivo,
                      "nota": nota, "fonte": f"RSSSF ({rsssf_url(t)})", "aet": bool(re.search(r"(?i)\baet\b", nota))})
    fichas = fichas_wiki(W)
    res = []
    pos = {x["clube"]: x for e in etapas for x in e["tb"]["ativos"]}
    for d in lista:
        obs = [d["motivo"]]
        pa, pb = pos.get(d["m"]), pos.get(d["v"])
        if pa and pb and d["fase"] == "Desempate" and "título" in d["motivo"]:
            if pub_wiki(pa, pts)[6] == pub_wiki(pb, pts)[6]:
                obs.append(f"empatados com {pub_wiki(pa, pts)[6]} pontos")
        if d.get("aet"):
            obs.append("prorrogação")
        nota = re.sub(r"(?i)\baet\b,?\s*|\d+-\d+ pen\.?", "", d.get("nota") or "").strip(" ,;")
        if nota:
            obs.append(f"RSSSF: {nota}")
        if not d.get("data"):
            obs.append("local e mando não informados (a ordem é a da RSSSF)" if "malthist" in d["fonte"] else "")
        j = _jogo(d["m"], d["v"], d["gm"], d["gv"], d["fase"], fonte=d["fonte"].split(" (")[0])
        j["data"] = d.get("data")
        if d.get("pen"):
            j["pen"] = d["pen"]
            j["pen_venc"] = d["m"] if d["pen"][0] > d["pen"][1] else d["v"]
        fi = next((f for f in fichas if {f["m"], f["v"]} == {d["m"], d["v"]}
                   and sorted((f["gm"], f["gv"])) == sorted((d["gm"], d["gv"]))), None)
        if fi:
            if (fi["m"], fi["gm"]) != (d["m"], d["gm"]) and fi["m"] == d["v"]:   # (o mando da ficha da Wikipédia)
                j["m"], j["v"], j["gm"], j["gv"] = j["v"], j["m"], j["gv"], j["gm"]
                j["nm"], j["nv"] = j["m"], j["v"]
                if j["pen"]:
                    j["pen"] = (j["pen"][1], j["pen"][0])
            j["data"] = j["data"] or fi["data"]
            # (a hora da ficha é a local; a do pacote é a do ogol, convertida de Brasília para a de Malta: hora_ogol)
            j["fonte"] += " + Wikipédia (ficha)"
            if fi["pen"] and not j["pen"]:
                j["pen"] = fi["pen"] if fi["m"] == j["m"] else (fi["pen"][1], fi["pen"][0])
                j["pen_venc"] = j["m"] if j["pen"][0] > j["pen"][1] else j["v"]
        og = [o for o in ogol_dec if {o["m"], o["v"]} == {j["m"], j["v"]} and o["gm"] is not None
              and sorted((o["gm"], o["gv"])) == sorted((j["gm"], j["gv"]))]
        if og:
            o = og[0]
            ogol_dec.remove(o)
            if j["data"] and o["data"] and j["data"] != o["data"]:
                ocorr.append(f"decisão {j['m']} x {j['v']}: data {o['data']} do ogol (a RSSSF dá {j['data']})")
            j["data"], j["hora"], j["fonte_id"] = o["data"] or j["data"], o["hora"] or j["hora"], f"ogol:{o['id']}"
            j["fonte"] += " + ogol"
        j["obs"] = "; ".join(y for y in obs if y)
        res.append(j)
    for o in ogol_dec:
        if o["m"] in cs and o["v"] in cs:
            ocorr.append(f"jogo do ogol sem par na matriz da Wikipédia nem nas decisões da RSSSF (fora do pacote): {o['m']} "
                         f"{o['gm']}-{o['gv']} {o['v']} ({o['data']}, fase \"{o['fase_og']}\")")
    if res:
        ocorr.append(f"{len(res)} jogo(s) depois da tabela (fora dos números da liga): "
                     + "; ".join(f"{j['fase'].lower()} {j['m']} {j['gm']}-{j['gv']} {j['v']}"
                                 + (f" ({j['data']})" if j["data"] else "") for j in res))
    return res


def vencedor(j: dict) -> str | None:
    if j["gm"] is None:
        return None
    if j["gm"] != j["gv"]:
        return j["m"] if j["gm"] > j["gv"] else j["v"]
    return j.get("pen_venc")


def ordem_final(t: str, etapas: list[dict], jogos: list[dict], W: dict, pts, ocorr: list[str]) -> tuple[list[str], str]:
    """A classificação final: a última fase de cada clube (o grupo do título, depois o de rebaixamento; em 1978/79 os
    eliminados nos grupos não há); a Final Four de 2024/25 e 2025/26 (o campeão e o vice pela final, o 3º e o 4º pela
    disputa do 3º lugar, os outros pela classificação agregada da Wikipédia); o desempate pelo título (o vencedor à
    frente)."""
    ag = tabela_agregada(W)
    finais = [j for j in jogos if j["fase"] == "Final"]
    if finais:
        if not ag:
            raise SystemExit(f"{t}: Final Four sem a classificação agregada da Wikipédia")
        f = finais[-1]
        camp = vencedor(f)
        topo = [camp, f["v"] if camp == f["m"] else f["m"]]
        terc = [j for j in jogos if j["fase"] == "Disputa do 3º lugar"]
        if terc:
            v3 = vencedor(terc[-1])
            topo += [v3, terc[-1]["v"] if v3 == terc[-1]["m"] else terc[-1]["m"]]
        resto = [x["clube"] for x in ag["ativos"] if x["clube"] not in topo]
        return topo + resto, ("RSSSF e Wikipédia (o campeão e o vice pela final da Final Four, o 3º e o 4º pela disputa do 3º "
                              "lugar, os outros pela classificação agregada dos dois turnos)")
    nomes = ["Grupo do título", "Grupo de rebaixamento"]
    if any(e["fase"] in nomes for e in etapas):
        ordem = [x["clube"] for n in nomes for e in etapas if e["fase"] == n for x in e["tb"]["ativos"]]
        ordem += [x["clube"] for e in etapas for x in e["tb"]["ativos"] if x["clube"] not in ordem]
        fonte = "Wikipédia (grupo do título, depois o de rebaixamento)"
    elif any(e["fase"] == "Segunda fase" for e in etapas):
        ordem = [x["clube"] for e in etapas if e["fase"] == "Segunda fase" for x in e["tb"]["ativos"]]
        fonte = "Wikipédia (a tabela da 2ª fase, acumulada)"
    else:
        ordem = [x["clube"] for x in etapas[0]["tb"]["ativos"]]
        fonte = "Wikipédia (ordem oficial)"
    des = [j for j in jogos if j["fase"] == "Desempate" and "título" in (j["obs"] or "")]
    if des:
        u = des[-1]
        venc = vencedor(u)
        perd = u["v"] if venc == u["m"] else u["m"]
        if venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
            i, k = ordem.index(perd), ordem.index(venc)
            ordem[i], ordem[k] = venc, perd
            ocorr.append(f"{venc} à frente do {perd} pelo desempate do título")
    return ordem, fonte


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """malttops.html: "1934/35 Tony Nicholl (Sliema W.)   11", com os empatados na mesma linha ou na de baixo ("1954/55
    Lolly Borg, Tony Cauchi (Floriana)  13"); "1911-28 unknown" fica de fora."""
    t = rsssf_mlt.texto(DADOS / "rsssf" / "malttops.html")
    # cada pedaço termina no número de gols: a linha de baixo sem o número continua a de cima ("1948/49 Salvinu Schembri
    # (Valletta)," + "Tony Nicholl (Sliema W.)  11"); a linha de baixo com o número é outro artilheiro com os mesmos gols
    # ("2013/14 Benitez ... (Birkirkara) 21" + "Dos Santos Edison Luis (Hibs) 21")
    entradas, temp, pend = [], None, ""
    for l in t.split("\n"):
        m = re.match(r"^(\d{4})/(\d{2})\s+(.*)$", l)
        if m:
            temp, txt = f"{m.group(1)}/{m.group(2)}", m.group(3)
            pend = ""
        elif temp and l.startswith("        ") and l.strip():
            txt = l.strip()
        else:
            temp = None if (not l.strip() or re.match(r"^\d{4}-\d{2}", l) or l.startswith("About")) else temp
            continue
        txt = (pend + " " + txt).strip()
        if re.search(r"\d+\s*$", txt):
            entradas.append((temp, txt))
            pend = ""
        else:
            pend = txt
    res = []
    for temp, txt in entradas:
        if temp not in TEMPORADAS_ORDEM or temp == PROXIMA:
            continue
        mg = re.search(r"(\d+)\s*$", txt)
        if not mg:
            continue
        gols = int(mg.group(1))
        corpo = txt[:mg.start()].strip().rstrip(",")
        # "A (X), B (Y)" ou "A, B (X)": cada nome com o clube do parêntese que vem depois dele
        pedacos = re.findall(r"([^()]+?)(?:\(([^()]*)\)?|$)", corpo)
        for nomes_, clube_txt in pedacos:
            for nome in [n.strip() for n in nomes_.split(",") if n.strip()]:
                c = None
                if clube_txt:
                    c = nome_rs_1(clube_txt.split(",")[0], temp)
                    if c is None:
                        ocorr[temp].append(f"artilheiro com o clube sem cadastro na RSSSF: {nome} ({clube_txt})")
                    elif "," in clube_txt:
                        ocorr[temp].append(f"artilheiro em dois clubes na temporada ({nome}: {clube_txt}): fica o 1º")
                res.append({"temporada": temp, "jogador": nome, "clube": clubes.exibicao(c) if c else None, "gols": gols,
                            "fonte": f"RSSSF ({URL_TOPS})"})
    return res


# ------------------------------------------------------------------ formato
TURNOS = {1: "turno único", 2: "turno e returno", 3: "três turnos", 4: "quatro turnos"}
FORMATO: dict[str, str] = {
    "1978/79": ("dois grupos de 5 clubes (turno e returno); depois, o grupo do título (os 2 primeiros de cada grupo, turno e "
                "returno, do zero) e o de rebaixamento (os outros 6, turno e returno, com 1 ou 2 pontos de bônus da fase de "
                "grupos)"),
    "1983/84": ("1ª fase em turno único (8 clubes); depois, o grupo do título e o de rebaixamento (4 clubes cada, turno e "
                "returno), com os jogos e os pontos da 1ª fase entre os clubes do grupo"),
    "2014/15": ("12 clubes em três turnos (33 rodadas); depois da 22ª rodada, os pontos foram divididos ao meio (arredondados "
                "para cima), e a 3ª volta foi em turno único com todos"),
    "2015/16": ("12 clubes em três turnos (33 rodadas); depois da 22ª rodada, os pontos foram divididos ao meio (arredondados "
                "para cima), e a 3ª volta foi em turno único com todos"),
    "2024/25": ("dois turnos (1º e 2º), cada um com uma 1ª fase de 12 clubes em turno único e uma 2ª fase em turno único: o "
                "grupo do título (os 6 primeiros) e o de rebaixamento (os outros 6), com os pontos da 1ª fase; depois, a Final "
                "Four (os 2 primeiros do grupo do título de cada turno: semifinais, disputa do 3º lugar e final, em jogo "
                "único) e a barragem de rebaixamento entre os últimos dos grupos de rebaixamento; a classificação dos outros é "
                "a agregada dos dois turnos"),
    "2025/26": ("dois turnos (1º e 2º), cada um com uma 1ª fase de 12 clubes em turno único e uma 2ª fase em turno único: o "
                "grupo do título (os 6 primeiros) e o de rebaixamento (os outros 6), com os pontos da 1ª fase; depois, a Final "
                "Four (os 2 primeiros do grupo do título de cada turno e o melhor 3º agregado: semifinais, disputa do 3º lugar "
                "e final, em jogo único), o jogo do 11º lugar do 2º turno e as barragens de rebaixamento entre os últimos dos "
                "grupos de rebaixamento; a classificação dos outros é a agregada dos dois turnos"),
}


def formato_edicao(t: str, etapas: list[dict], jogos: list[dict], pts) -> str:
    if t in FORMATO:
        txt = FORMATO[t]
    elif len(etapas) > 1:
        e1 = etapas[0]
        n = len(e1["tb"]["ativos"])
        jj = max((pub_wiki(x, pts)[0] for x in e1["tb"]["ativos"]), default=0)
        g = [e for e in etapas[1:]]
        txt = (f"1ª fase em {TURNOS.get(round(jj / (n - 1)) if n > 1 else 0, f'{jj} jogos')} ({n} clubes); depois, "
               + " e ".join(f"o {e['fase'].lower()} ({len(e['tb']['ativos'])} clubes)" for e in g)
               + f" em {TURNOS.get(round(2 * len(g[-1]['jogos']) / (len(g[-1]['tb']['ativos']) * (len(g[-1]['tb']['ativos']) - 1))), 'turno e returno')}, "
               + ("com a metade dos pontos da 1ª fase (arredondada para cima; em ajuste_pontos)" if t in METADE else
                  "com os jogos e os pontos da 1ª fase"))
    else:
        tb = etapas[0]["tb"]["ativos"] if etapas else []
        n = len(tb)
        jj = max((pub_wiki(x, pts)[0] for x in tb), default=0)
        turnos = TURNOS.get(round(jj / (n - 1)) if n > 1 else 0, f"{jj} jogos por clube")
        if n == 2:
            turnos = f"{jj} jogos entre os dois"
        txt = f"pontos corridos ({n} clubes, {turnos})"
    liga_ = [j for j in jogos if j["fase"] not in DECISOES]
    n_d, n_r = sum(1 for j in liga_ if j["data"]), sum(1 for j in liga_ if j["rodada"])
    if not n_d:
        txt += "; sem datas (só a matriz de resultados)"
    elif n_d < len(liga_):
        txt += f"; a data só em {n_d} dos {len(liga_)} jogos"
    if t in INTERROMPIDA:
        txt += "; " + INTERROMPIDA_TEXTO[t]
    des = [j for j in jogos if j["fase"] == "Desempate"]
    if des and t not in FORMATO:
        txt += "; desempate depois da tabela (" + ", ".join(dict.fromkeys(
            "pelo título" if "título" in (j["obs"] or "") else "pela queda" if "queda" in (j["obs"] or "") or
            "barragem" in (j["obs"] or "") else "de colocação" for j in des)) + ")"
    return txt


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}
    wikis = {t: ler_wiki(t) for t in TEMPORADAS}
    clubes_de = {t: {x["clube"] for tb in tabelas_liga(w) for x in tb["ativos"]} for t, w in wikis.items()}
    og_prox = carregar_ogol(PROXIMA)
    if og_prox:
        clubes_de[PROXIMA] = {c for o in og_prox for c in (o["m"], o["v"]) if c}
    for t in TEMPORADAS:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        for de, para, motivo in TEXTO_WIKI_FIX.get(t, []):
            ocorr[t].append(f"wikitexto corrigido ({de} -> {para}): {motivo}")
        etapas = etapas_wiki(t, W, ocorr[t])
        for k in sorted(W["links"]):
            ocorr[t].append(f"{k[2]}: {LINK_NOME[k][1]}")
        for tb in tabelas_liga(W):
            for x in tb["ativos"]:
                if x["clube"].startswith("?"):
                    raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")
        cs = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
        for e in etapas:   # a base acumulada (a 2ª fase com os jogos da 1ª) quando fecha melhor com a tabela
            if e["base"]:
                so = dist_etapa(e, pts)
                e["acumula"] = True
                if dist_etapa(e, pts) > so:
                    e["acumula"] = False
        casar_rs_tabela(t, etapas, pts, ocorr[t])
        # ---- ogol (desde 2008/09): data, hora, rodada e código; os jogos sem placar (não disputados) ficam de fora
        og = carregar_ogol(t) if TEMPORADAS_ORDEM[t] >= TEMPORADAS_ORDEM[OGOL_DESDE] else []
        ocorr[t].extend(HORA_AVISOS.get(t, []))
        if og:
            sem_cad = [o for o in og if o["m"] is None or o["v"] is None]
            for o in sem_cad:
                if o["gm"] is not None and o["fase_og"] in ("R", "1F", "C", "2F", "POff", "POut"):
                    raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['nm']} ({o['ids'][0]}) x {o['nv']} ({o['ids'][1]})")
            og = [o for o in og if o["m"] and o["v"]]
            for o in og:
                for lado in ("m", "v"):
                    nomes[o[lado]][f"ogol:{o['n' + lado]}"].add(t)
            nao_jog = [o for o in og if o["gm"] is None]
            og = [o for o in og if o["gm"] is not None and o["id"] not in IGNORA_OGOL]
            if nao_jog:
                ocorr[t].append(f"{len(nao_jog)} jogos do ogol sem placar (não disputados: {Counter(o['resultado'] or '—' for o in nao_jog).most_common(3)}), "
                                f"fora do pacote")
            datas_turno = {}
            if any(e["fase"].startswith("2º Turno") for e in etapas):
                # (o ogol põe as rodadas dos dois turnos juntas, "R1" a "R11", 12 jogos cada: os 66 primeiros pela data
                # são do 1º turno; o 2º começa no 67º)
                rr = sorted(o["data"] for o in og if o["fase_og"] == "R")
                datas_turno = {"2º Turno - ": rr[len(rr) // 2]}
            og_liga = [o for o in og if o["fase_og"] in ("R", "1F", "C", "2F", "POff", "POut")]
            og_dec = [o for o in og if o["fase_og"] not in ("R", "1F", "C", "2F", "POff", "POut")]
            for o in og_liga:
                o["etapa"] = etapa_ogol(o, etapas, datas_turno)
            fora_og = [o for o in og_liga if not ({o["m"], o["v"]} <= cs)]
            sobras = aplicar_externo(t, etapas, [o for o in og_liga if o not in fora_og], "ogol", pts, ocorr[t])
            anul = ANULADOS.get(t, (set(), ""))[0]
            s_an = [o for o in sobras + fora_og if {o["m"], o["v"]} & anul]
            if s_an:
                ocorr[t].append(f"{len(s_an)} jogos do ogol de clubes com os resultados anulados, fora do pacote: "
                                f"{ANULADOS[t][1]}")
            outros = [o for o in sobras + fora_og if o not in s_an]
            for o in outros:
                if {o["m"], o["v"]} <= cs:   # (pode ser uma decisão que o ogol põe numa fase da liga: 2024/25)
                    og_dec.append(o)
                else:
                    ocorr[t].append(f"jogo do ogol com clube de fora da 1ª divisão (barragem com a 2ª divisão), fora do "
                                    f"pacote: {o['m']} {o['gm']}-{o['gv']} {o['v']} ({o['data']}, fase \"{o['fase_og']}\")")
        else:
            og_dec = []
        # ---- RSSSF: as rodadas (3ª fonte do placar; antes do ogol, a data e a rodada) e as decisões
        cs_rs = cs | ANULADOS.get(t, (set(), ""))[0]
        rs_liga, rs_dec = externos_rsssf(t, etapas, cs_rs, ocorr[t])
        if rs_liga:
            sem_mando = [x for x in rs_liga if not x.get("mando", True)]
            com = [x for x in rs_liga if x.get("mando", True)]
            sobras_rs = aplicar_externo(t, etapas, com, "RSSSF", pts, ocorr[t], com_data=True)
            for e in etapas:
                for j in e["jogos"]:
                    k_ = (t, j["m"], j["v"])
                    if k_ in DATA_RSSSF_ERRADA and j["data"]:
                        ocorr[t].append(f"{j['m']} x {j['v']}: sem data ({DATA_RSSSF_ERRADA[k_]})")
                        j["obs"] = "; ".join(y for y in (j["obs"], f"sem data: {DATA_RSSSF_ERRADA[k_]}") if y)
                        j["data"] = None
            mando_rs = [j for e in etapas for j in e["jogos"] if j.get("_mando_rs")]
            for j in mando_rs:
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['gm']}-{j['gv']}): mando "
                                + ("da nota da matriz da Wikipédia e da RSSSF" if CORRECAO_JOGO.get((t, j["v"], j["m"]))
                                   else "do ogol e da RSSSF, que concordam")
                                + f"; a célula da matriz dá {j['_mando_rs']}")
            so_rs = [j["_mando_so_rs"] for e in etapas for j in e["jogos"] if j.get("_mando_so_rs")]
            if so_rs:
                ocorr[t].append(f"{len(so_rs)} jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da "
                                f"Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, "
                                f"24/12/2026); ex.: " + "; ".join(so_rs[:4]))
            if sem_mando:   # (1992/93: sem o mando; a data pelo par sem ordem e pelo placar)
                n_ = 0
                for x in sem_mando:
                    e = x["etapa"]
                    c_ = [j for j in e["jogos"] if {j["m"], j["v"]} == {x["m"], x["v"]} and not j["data"] and
                          (j["gm"], j["gv"]) == ((x["gm"], x["gv"]) if j["m"] == x["m"] else (x["gv"], x["gm"]))]
                    if len(c_) == 1:
                        c_[0]["data"] = x["data"]
                        c_[0]["fonte"] = "Wikipédia (matriz) + RSSSF"
                        c_[0]["obs"] = "; ".join(y for y in (c_[0]["obs"], "data da RSSSF (que não dá o mando: o par e o placar)")
                                                 if y)
                        n_ += 1
                    else:
                        sobras_rs.append(x)
                ocorr[t].append(f"RSSSF (malt93.html, sem o mando): a data de {n_} dos {len(sem_mando)} jogos, pelo par e pelo "
                                f"placar")
            anul = ANULADOS.get(t, (set(), ""))[0]
            s_an = [x for x in sobras_rs if {x["m"], x["v"]} & anul]
            if s_an:
                ocorr[t].append(f"{len(s_an)} jogos da RSSSF de clubes com os resultados anulados, fora do pacote: "
                                f"{ANULADOS[t][1]}")
            for x in [x for x in sobras_rs if x not in s_an][:8]:
                ocorr[t].append(f"jogo da RSSSF sem par na matriz da Wikipédia: {x['m']} {x['gm']}-{x['gv']} {x['v']} "
                                f"(rodada {x['rodada']}, {x['data'] or 'sem data'})")
            n_c = sum(1 for e in etapas for j in e["jogos"] if "RSSSF" in j.get("ext", {}))
            n_t = sum(len(e["jogos"]) for e in etapas)
            if com:
                ocorr[t].append(f"RSSSF rodada a rodada: {n_c} de {n_t} jogos da matriz com par nela"
                                + (" (a data e a rodada, quando ela dá)" if not og else " (3ª fonte do placar)"))
        if og:
            n_c = sum(1 for e in etapas for j in e["jogos"] if "ogol" in j.get("ext", {}))
            n_t = sum(len(e["jogos"]) for e in etapas)
            ocorr[t].append(f"ogol: {n_c} de {n_t} jogos da matriz com par nele (data, hora, rodada)")
        resolver_placares(t, etapas, pts, ocorr[t])
        sem_data = [j for e in etapas for j in e["jogos"] if not j["data"]]
        if (og or rs_liga) and sem_data and len(sem_data) < sum(len(e["jogos"]) for e in etapas):
            ocorr[t].append(f"{len(sem_data)} jogos da matriz sem par datado no ogol ou na RSSSF: ficam sem data (ex.: "
                            f"{sem_data[0]['m']} x {sem_data[0]['v']} {sem_data[0]['gm']}-{sem_data[0]['gv']}, "
                            f"{sem_data[0]['fase']})")
        # ---- decisões depois da tabela
        des = decisoes(t, W, cs, rs_dec, og_dec, pts, etapas, ocorr[t])
        jogos = [j for e in etapas for j in e["jogos"]] + des
        for j in jogos:
            for lado in ("m", "v"):
                nomes[j[lado]][f"{'rsssf' if j['fonte'].startswith('RSSSF') else 'wikipedia'}:{j['n' + lado]}"].add(t)
        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        punicao: dict[str, int] = {}
        bonus: dict[str, int] = {}
        partida: dict[str, int] = {}   # os pontos de partida das fases finais (a metade da 1ª fase)
        for e in etapas:
            tb = e["tb"]
            p1 = {}
            if t in METADE and e["fase"] != etapas[0]["fase"]:
                e1 = next(e2 for e2 in etapas if e2["fase"] == "Primeira fase")
                p1 = {x["clube"]: pub_wiki(x, pts)[6] for x in e1["tb"]["ativos"]}
            for x in tb["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                aj = x["ajuste"] or 0
                if t in METADE and x["clube"] in p1:
                    partida[x["clube"]] = math.ceil(p1[x["clube"]] / 2)
                    continue   # (a punição das fases finais sai dos pontos oficiais, depois)
                if t in BONUS and aj > 0:
                    bonus[x["clube"]] = aj
                elif aj:
                    punicao[x["clube"]] = punicao.get(x["clube"], 0) + aj
            for x in e["rs"] or []:
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            rot = f" ({e['fase']}{' · ' + e['grupo'] if e['grupo'] else ''})" if len(etapas) > 1 else ""
            if e["sem_jogos"]:
                for x in tb["ativos"]:
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"],
                        "nome_fonte": x["nome"], "clube": clubes.exibicao(x["clube"]),
                        **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos"),
                                   pub_wiki(x, pts))), "fonte": url_wiki(t)})
                continue
            calc = calcular((e["base"] + e["jogos"]) if e["acumula"] else e["jogos"], pts)
            calc_ac = calcular(e["base"] + e["jogos"], pts)
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            pts_w = {x["clube"]: pub_wiki(x, pts)[6] for x in tb["ativos"]}
            erros = {}
            for fonte, url, linhas_, f_pub in (("Wikipédia", url_wiki(t), tb["ativos"], lambda x: pub_wiki(x, pts)),
                                               ("RSSSF", e.get("fonte_rs"), e["rs"] or [], pub_rs)):
                if not linhas_:
                    continue
                erro = []
                acum_rs = fonte == "RSSSF" and e.get("rs_acum")
                for x in linhas_:
                    c = (calc_ac if acum_rs else calc).get(x["clube"])
                    pub = f_pub(x)
                    if acum_rs:   # (a RSSSF acumula os jogos das duas fases; os pontos são os oficiais, os da Wikipédia)
                        meu = (c[:6] + [pts_w.get(x["clube"])]) if c else None
                    else:
                        meu = (c[:6] + [c[6] + c[7] + aj_tb.get(x["clube"], 0)]) if c else None
                    if pub != meu:
                        erro.append((x["clube"], pub, meu))
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"],
                        "nome_fonte": x["nome"], "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1],
                        "empates": pub[2], "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5],
                        "pontos": pub[6], "fonte": url})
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
            ordem_tb = [x["clube"] for x in tb["ativos"]]
            so_tb = {c: calc[c] for c in ordem_tb}
            jogos_e = (e["base"] + e["jogos"]) if e["acumula"] else e["jogos"]
            tent = {cr: ordenar(so_tb, aj_tb, cr, jogos_e, pts) for cr in ("saldo", "confronto", "media")}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                pares_des = {frozenset((j["m"], j["v"])) for j in des}
                if len(d_) == 2 and frozenset(d_) in pares_des:
                    ocorr[t].append(f"a ordem oficial{rot} entre {d_[0]} e {d_[1]} (empatados) é a do desempate depois da "
                                    f"tabela; o critério calculado ({cr}) os inverte")
                else:
                    ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere em "
                                    f"{len(d_)} posições (ex.: {d_[:2]})")
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = sum(pub_wiki(x, pts)[0] for x in tb["ativos"]) // 2
            n_jogos = len(e["jogos"]) + (len({id(k) for k in e["base"]}) if e["acumula"] and t not in LEVA_SO_DO_GRUPO else 0)
            if not e["acumula"] and len(e["jogos"]) != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")
            _ = n_jogos
        ag = tabela_agregada(W)
        # os jogos da matriz que não fecham com as tabelas publicadas, sem outra fonte jogo a jogo (antes de 1992/93): a
        # classificação final fica com os números publicados (as duas tabelas concordam), com a observação na linha
        publicados = {}
        tem_3a = any(j.get("ext") for e in etapas for j in e["jogos"])
        if len(etapas) == 1 and not etapas[0]["sem_jogos"] and not tem_3a:
            e0 = etapas[0]
            calc0 = calcular(e0["jogos"], pts)
            rs0 = {y["clube"]: pub_rs(y)[:6] for y in e0["rs"] or []}
            for x in e0["tb"]["ativos"]:
                pub = pub_wiki(x, pts)[:6]
                if calc0[x["clube"]][:6] != pub and rs0.get(x["clube"], pub) == pub:
                    publicados[x["clube"]] = pub
            if publicados:
                ocorr[t].append(f"os jogos da matriz não fecham com as tabelas publicadas em {len(publicados)} clubes: a "
                                f"classificação final fica com os números publicados (observação na linha)")
        if len(etapas) == 1 and etapas[0]["sem_jogos"]:
            publicados = {x["clube"]: pub_wiki(x, pts)[:6] for x in etapas[0]["tb"]["ativos"]}
        # ---- classificação final
        ordem, fonte_ordem = ordem_final(t, etapas, jogos, W, pts, ocorr[t])
        liga_js = [j for j in jogos if j["fase"] not in DECISOES]
        numeros = calcular(liga_js, pts)
        if ag:   # a classificação agregada da Wikipédia (2024/25 e 2025/26) x a soma dos jogos dos dois turnos
            dif_ag = [x["clube"] for x in ag["ativos"] if pub_wiki(x, pts) != numeros[x["clube"]][:6] + [numeros[x["clube"]][6]
                                                                                                    + (x["ajuste"] or 0)]]
            ocorr[t].append("classificação agregada da Wikipédia x jogos dos dois turnos: "
                            + (f"diverge em {dif_ag}" if dif_ag else "fecha em todos os clubes"))
            if dif_ag:
                divergentes += 1
            else:
                conferidas += 1
            for x in ag["ativos"]:
                q = pub_wiki(x, pts)
                tab["tabelas_publicadas"].append({
                    "temporada": t, "fase": "Classificação agregada", "grupo": None, "posicao": x["posicao"],
                    "nome_fonte": x["nome"], "clube": clubes.exibicao(x["clube"]),
                    **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos"), q)),
                    "fonte": url_wiki(t)})
        # pontos oficiais: os das tabelas das últimas fases (com a metade da 1ª fase e as punições); nas outras, os
        # calculados mais o ajuste da tabela
        oficial, oficial_rs = {}, {}
        for e in etapas:
            # (os pontos da tabela da fase final são os oficiais da temporada quando ela leva toda a 1ª fase: a metade, de
            # 1999/2000 a 2015/16, ou os pontos todos, em 2021/22; em 1978/79 e 1983/84 os grupos não levam a 1ª fase
            # inteira, e os pontos são os dos jogos mais os ajustes)
            if e["fase"] == etapas[0]["fase"] or e["fase"].startswith(("1º Turno", "2º Turno")) or \
                    not (t in METADE or (e["acumula"] and t not in LEVA_SO_DO_GRUPO)):
                continue
            calc_so = calcular(e["jogos"], pts)
            rs_e = {y["clube"]: y for y in e["rs"] or []}
            for x in e["tb"]["ativos"]:
                c = x["clube"]
                oficial[c] = pub_wiki(x, pts)[6]
                if t not in METADE or c not in partida:
                    continue
                # os pontos pela regra: a metade da 1ª fase (para cima) mais os da fase final (os jogos dela)
                esperado = partida[c] + calc_so[c][6]
                y = rs_e.get(c)
                nota_pun = re.search(r"(?i)deduct|docked", (x["nota"] or "") + (x["hth"] or ""))
                if oficial[c] != esperado and y and pub_rs(y)[6] == esperado and not nota_pun:
                    # (a Wikipédia arredonda a metade para baixo em 2000/01 e 2007/08 e troca os ajustes do Msida e do
                    # Balzan em 2003/04; a RSSSF segue a regra, "rounded upwards")
                    oficial_rs[c] = (oficial[c], esperado)
                    oficial[c] = esperado
                elif oficial[c] != esperado:
                    punicao[c] = punicao.get(c, 0) + oficial[c] - esperado
        for c, (pw, pr) in sorted(oficial_rs.items()):
            ocorr[t].append(f"{c}: pontos oficiais da RSSSF ({pr}: a metade dos pontos da 1ª fase, arredondada para cima, mais "
                            f"os da fase final); a tabela da Wikipédia da fase final dá {pw}")
        ajuste_1 = defaultdict(int)   # (as punições e os bônus de todas as tabelas: 1983/84 e 1978/79 nos grupos)
        for e in etapas:
            for x in e["tb"]["ativos"]:
                ajuste_1[x["clube"]] += x["ajuste"] or 0
        if ag:
            ajuste_1 = {x["clube"]: x["ajuste"] or 0 for x in ag["ativos"]}
        prox = TEMPORADAS[TEMPORADAS.index(t) + 1] if t != TEMPORADAS[-1] else PROXIMA
        rebaixados = set()
        if TEMPORADAS_ORDEM[t] <= TEMPORADAS_ORDEM[SEM_REBAIXAMENTO_ATE]:
            saiu = [c for c in ordem if prox in clubes_de and c not in clubes_de[prox]]
            if saiu:
                ocorr[t].append(f"não estão na temporada seguinte, sem queda em campo ({', '.join(saiu)}): até 1944/45 as "
                                f"fontes não dão rebaixamento (ver as regras no começo)")
        elif prox in clubes_de:
            for c in ordem:
                if c not in clubes_de[prox]:
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            for (t_, c), motivo in sorted(READMITIDOS.items()):
                if t_ == t and c in ordem:
                    ocorr[t].append(f"{c}: {motivo}")
            marca = {x["clube"] for e in etapas for x in e["tb"]["ativos"] if caiu_marca(x)}
            if ag:
                marca = {x["clube"] for x in ag["ativos"] if caiu_marca(x)}
            if marca and marca != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca))})")
        if t in INTERROMPIDA and t not in INTERROMPIDA_COM_QUEDA:
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento)")
            rebaixados = set()
        if t in INTERROMPIDA:
            ocorr[t].append(INTERROMPIDA_TEXTO[t])
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        campeao = ordem[0]
        nome_c = camp_rs.get(t)
        if nome_rs_1(nome_c or "", t) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_c} (classificação: {campeao})")
        notas_tb = {}
        # (o critério de desempate, "hth", só da tabela que dá a classificação final: a agregada, as das fases finais ou a da
        # liga; as notas, de todas)
        finais_tb = [ag] if ag else ([e["tb"] for e in etapas if e["fase"] in ("Grupo do título", "Grupo de rebaixamento",
                                                                               "Segunda fase")] or [e["tb"] for e in etapas])
        for tb_n in sorted([e["tb"] for e in etapas] + ([ag] if ag else []), key=lambda tb_: tb_ not in finais_tb):
            for x in tb_n["ativos"]:
                txt_n = x["nota"] or (x["hth"] if tb_n in finais_tb else None)
                if txt_n:
                    try:
                        notas_tb.setdefault(x["clube"], notas_wiki.traduzir(txt_n))
                    except KeyError as k:
                        notas_tb.setdefault(x["clube"], None)
                        ocorr[t].append(f"nota da tabela sem tradução: {k}")
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p, b = numeros[c] if c in numeros else [0] * 8
            obs = []
            if c in publicados:
                if c in numeros:
                    obs.append(f"números da tabela publicada; os jogos da matriz somam {j_} jogos, {v_}-{e_}-{d_} e "
                               f"{gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados[c]
                p = pts[0] * v_ + pts[1] * e_ + pts[2] * d_
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if (t, c) in NAO_REBAIXADOS:
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if (t, c) in READMITIDOS:
                obs.append(READMITIDOS[(t, c)])
            if c in oficial:
                aj = oficial[c] - p
                if t in METADE and c in partida:
                    obs.append(f"pontos oficiais da tabela da última fase (a metade dos pontos da 1ª fase, arredondada para "
                               f"cima, mais os da 2ª{', com a punição' if punicao.get(c) else ''})")
            else:
                aj = ajuste_1.get(c, 0)
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": fonte_ordem, "observacao": "; ".join(obs) or None})
        # ---- partidas e gols
        if all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"], j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["data"] or "9999",
                                      j["rodada"] or 99, j["m"], j["v"], j["gm"] if j["gm"] is not None else -1))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            obs = j["obs"]
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis") if x_)
            if j.get("data_outra"):
                obs = "; ".join(x_ for x_ in (obs, f"a RSSSF dá a data {j['data_outra']}") if x_)
            iv = j.get("_iv")
            if iv:   # D-228 (Guilherme, 25/12/2026): a RSSSF dá só o intervalo de datas ("Round 3 [Sep 7,8,9]")
                N_D228["sob intervalo"] += 1
                if not j["data"]:
                    obs = "; ".join(x_ for x_ in (obs, rsssf_mlt.texto_intervalo(iv)) if x_)
                    N_D228["sem data"] += 1
                else:
                    N_D228["data exata de outra fonte"] += 1
                    if not iv[0] <= j["data"] <= iv[1]:
                        N_D228["fora do intervalo"] += 1
                        obs = "; ".join(x_ for x_ in (obs, f"a RSSSF dá só o intervalo (entre {rsssf_mlt.dias_intervalo(iv)}); "
                                                           "a data de outra fonte, que fica, cai fora dele") if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": j["hora"], "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": None, "cidade": None, "publico": None,
                "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": None, "observacao": obs, "arbitro": None,
                "_derrota_dois": False})
            gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
            if j.get("autores_rs") and not j["especial"]:
                for c, lista in zip((j["m"], j["v"]), j["autores_rs"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": j.get("autores_fonte") or "RSSSF"})
                autor_ano += j["gm"] + j["gv"]
        # ---- classificação rodada a rodada (liga de uma fase com todas as rodadas)
        if len(etapas) == 1 and etapas[0]["jogos"] and all(j["rodada"] for j in etapas[0]["jogos"]):
            e0 = etapas[0]
            aj0 = {x["clube"]: x["ajuste"] or 0 for x in e0["tb"]["ativos"]}
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            js0 = e0["jogos"]
            for r in sorted({j["rodada"] for j in js0}):
                ate = [j for j in js0 if j["rodada"] <= r]
                parcial = calcular(ate, pts)
                for pos, c in enumerate(ordenar(parcial, aj0, e0.get("criterio", "saldo"), ate, pts), 1):
                    jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos,
                        "pontos": p + b + aj0.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
        # ---- edição, fases, conferência
        pun = "; ".join(f"{c} {v:+d} ponto{'s' if abs(v) > 1 else ''}" for c, v in sorted(punicao.items()))
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): " + "; ".join(f"{c} +{v}" for c, v in sorted(bonus.items()))
            if bonus else "",
            ("pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a "
             "classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)") if t in METADE else "",
            NOTA_EDICAO.get(t, ""),
            ANULADOS[t][1] if t in ANULADOS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0], "pontos_empate": None, "pontos_derrota": None,
            "formato": formato_edicao(t, etapas, jogos, pts),
            "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(ordem[1]) if len(ordem) > 1 else None,
            "co_campeao": None,
            "fontes": " + ".join(x for x in ("Wikipédia", "ogol" if og else "", "RSSSF") if x),
            "observacao": "; ".join(dict.fromkeys(obs_ed)) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols"}
        fases_ed = {}
        for e in etapas:
            if e["fase"] not in fases_ed:
                n_g = sum(1 for x in etapas if x["fase"] == e["fase"])
                liga_ = e["fase"] in ("Liga", "Primeira fase", "1º Turno - Primeira fase", "2º Turno - Primeira fase",
                                      "Segunda fase") and not e["grupo"]
                fases_ed[e["fase"]] = {"temporada": t, "fase": e["fase"], "tipo": "liga" if liga_ else "grupos",
                                       "num_grupos": None if liga_ else n_g, "formato_serie": "pontos_corridos",
                                       "criterio": crit_txt[e.get("criterio", "saldo")] +
                                       ("; pontos acumulados com a 1ª fase" if e.get("acumula") else "")}
        for f in dict.fromkeys(j["fase"] for j in jogos):
            if f not in fases_ed:
                fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                               "formato_serie": "jogo_unico", "criterio": "jogo único; empate, prorrogação ou pênaltis"
                               if ano_inicio(t) >= 1976 else "jogo único; empate, jogo extra"}
        # (com todas as datas, pela data do 1º jogo da fase: o desempate do 6º lugar de 2001/02 vem antes dos grupos, o
        # grupo de rebaixamento que começa antes vem antes do grupo do título, a barragem de 2024/25 entre as semifinais e a
        # final; sem data, pela ordem fixa)
        ini_f = {f: min((j["data"] for j in jogos if j["fase"] == f and j["data"]), default=None) for f in fases_ed}
        com_datas = all(ini_f.values())
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ((ini_f[f] if com_datas else ""), ORDEM_FASES.get(f, 50))), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        esperados = (sum(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]) // 2
                     if len(etapas) == 1 and not des else None)
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados,
                                   "tabelas_conferidas": conferidas, "tabelas_divergentes": divergentes, "gols": gols_ano,
                                   "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_c or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, clubes.exibicao(campeao),
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {campeao}", flush=True)

    for x in tab["classificacao_final"]:
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))})
    tab["paises"] = [{"codigo": "MLT", "nome": "Malta", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(ocorr)
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios)


def relatorio(linhas, ocorr, tab, criterios) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    autores = len(tab["gols"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Maltês — coleta de dados", "",
        "Gerado por `python coleta/mlt-1/importar.py`. Pacote em `data/coleta/mlt-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1909/10 a 2025/26: os títulos da lista da RSSSF (maltchamp.html). Ficam de fora "
        "1910/11, 1915/16 e 1940/41 a 1943/44 (não disputados), as barragens com a 2ª divisão, os play-offs de vaga europeia "
        "e 2026/27.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({autores} com autor), "
        f"{len(tab['clubes'])} clubes. Sem a ESPN e sem o football-data: sem cartões.", "",
        "**Fontes:**",
        "- Wikipédia (en): a matriz de resultados de todas as temporadas e as tabelas com os jogos das fases finais (base dos "
        "jogos), as tabelas (ordem oficial, ajustes, notas, a classificação agregada de 2024/25 e 2025/26) e as fichas das "
        "decisões; em 1933/34, a tabela de confrontos do artigo;",
        "- ogol (zerozero: \"liga-maltesa/513\"): data, hora (a do ogol, que vem no horário de Brasília, convertida "
        "para a local; a que cai no dia seguinte fica sem hora), rodada e o código dos jogos desde 2008/09 (as "
        "edições de antes vêm vazias), casados pelo par e pelo placar em cada fase; calendários em "
        "`data/cache/ogol-mlt-1/`; a 2026/27, para "
        "saber quem caiu em 2025/26;",
        "- RSSSF (tablesm): as tabelas finais de 1909/10 a 1998/99 e os desempates (malthist.html); as páginas de temporada "
        "desde 1992/93 (as tabelas; as rodadas de 1995/96 a 2024/25, com a data desde 1998/99 e sem 2010/11 e 2011/12, que "
        "dão a data e a rodada antes do ogol, a 2ª fonte do mando e o 3º placar; os autores dos gols de 2004/05; as decisões depois da "
        "tabela); a lista de campeões (maltchamp.html) e a de artilheiros (malttops.html).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar da matriz diferente do ogol ou da RSSSF: fica o que fecha melhor com as tabelas da fase; "
        "no empate, o das mais fontes; a matriz incompleta (2014/15, 2025/26) ganha os jogos que faltam pelo ogol. Mando: "
        f"{REGRA_MANDO}; a nota da própria matriz conta como a base (2009/10, Hibernians x Valletta). "
        "Antes de 1992/93, quando os jogos da matriz não fecham com as tabelas publicadas (e as duas concordam), a "
        "classificação final fica com os números publicados, com a observação na linha. As fases finais de 1999/2000 a "
        "2015/16 começam com a metade dos pontos da 1ª fase (arredondada para cima): é regulamento, e a classificação final "
        "traz os pontos oficiais da última fase (a diferença em ajuste_pontos); onde a tabela da Wikipédia arredonda para "
        "baixo ou troca os ajustes, ficam os da RSSSF, que seguem a regra. Os clubes com os resultados anulados (1912/13, "
        "2009/10) ficam fora das tabelas e do pacote, como na tabela oficial. Rebaixado = clube que não está na 1ª divisão "
        "na temporada seguinte, depois de buscar o motivo "
        f"(D-18); {SEM_REBAIXAMENTO_TXT}. Pontos: 2 por vitória até 1993/94, 3 desde 1994/95. As "
        "decisões depois da tabela entre clubes da 1ª divisão ficam na fase \"Desempate\" (título, colocação, barragem "
        "interna) ou nas fases da Final Four, fora dos números da liga.", "",
        "**Formatos:** pontos corridos quase sempre (2 a 16 clubes; de 1 a 4 turnos). Grupos e pools em 1978/79 e 1983/84; "
        "fase regular e grupos do título e de rebaixamento de 1999/2000 a 2013/14 e em 2021/22; três turnos com os pontos "
        "divididos depois do 2º em 2014/15 e 2015/16; dois turnos (1º e 2º, cada um com 1ª fase e grupos), Final Four e "
        "barragens internas em 2024/25 e 2025/26.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, média de gols em {cr['media']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_mlt.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/mlt-1/wikipedia/"
        "_redirecionamentos.json`), com as junções que a Wikipédia faz (Valletta United no Valletta, Ħamrun United no Hamrun "
        "Spartans, Sliema Athletics no Sliema Wanderers, Vittoriosa Rovers no Vittoriosa Stars...).",
        "- Os links que não são de clube ficam com chave própria: King's Own Malta Regiment (1918/19), Malta University "
        "(1909/10), Cottonera (o artigo das Três Cidades) e Malta Police; os times militares e de bairro sem artigo ficam com "
        "o nome da tabela.",
        "- Nas fontes sem link (ogol, RSSSF): o código do ogol (os nomes de patrocínio) e os padrões do cadastro; os nomes "
        "curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`, com `NOMES_EPOCA`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1909/10 a 1991/92 e de 1993/94 a 1995/96:** nenhuma fonte tem a data jogo a jogo (só algumas fichas "
        "de desempate da Wikipédia); esses jogos ficam só com o placar da matriz. Em 1996/97 e 1997/98 a RSSSF dá os dias "
        "da rodada (\"[Aug 24,25,26]\"), e só 31 e 21 jogos têm a data; em 1992/93 a RSSSF tem as datas, mas sem o mando "
        "(86 dos 90 jogos casados pelo par e pelo placar).",
        f"- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** {N_D228['sob intervalo']} jogos de 1996/97 e 1997/98 "
        "com só os dias da rodada na RSSSF (\"Round 1 [Aug 24,25,26]\", \"Round 2 [Sep 5-7]\", \"Round 6 [Oct 15, Nov 8, "
        f"Dec 3]\"): {N_D228['sem data']} sem data, com \"data entre ... (a página dá só o intervalo)\" na observação (do "
        f"1º ao último dia do colchete), e {N_D228['data exata de outra fonte']} com a data exata de outra fonte "
        f"({N_D228['fora do intervalo']} fora do intervalo); nessas temporadas não há o ogol nem as fichas da Wikipédia.",
        "- **Rodadas antes de 1995/96:** não há (1993/94: a matriz da RSSSF, sem rodada).",
        "- **2010/11, 2011/12 e 2025/26:** a RSSSF só tem as tabelas; a data, a hora e a rodada são as do ogol, sem a 3ª "
        "fonte do placar.",
        "- **Autores dos gols:** só em 2004/05 (as rodadas da RSSSF); as fichas do ogol não foram baixadas.",
        "- **Cartões, estádio, público e árbitro:** não há fonte em lote.",
        "- **O mini-torneio de rebaixamento de 1988/89:** a RSSSF só dá a tabela.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
