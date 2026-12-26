"""Monta o pacote do campeonato das Ilhas Faroé (fro-1), 1942 a 2026, e o relatório docs/coleta/fro-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/fro-1/edicoes.py. De 1942 a 1946, o torneio (fases
regionais, inter-regional e nacional) pela farhist.html da RSSSF, com os W.O. resolvidos pela Wikipédia e os grupos sem
os jogos pelas tabelas da RSSSF. De 1947 a 2004, a matriz de resultados da Wikipédia (en), com a rodada, a data, o 3º
placar e os autores dos gols das páginas de temporada da RSSSF (casar_rsssf). Desde 2005, o calendário do ogol (data,
hora, rodada), conferido com a matriz da Wikipédia; as trocas pela matriz só ficam quando melhoram a conferência da
temporada inteira (trava do isr-1). Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (farhist.html até
1999; as páginas de temporada depois), casadas pelo nome e pelos números. Campeões: RSSSF (farchamp.html). Autores dos
gols: as rodadas da RSSSF (as páginas revisadas por Denis Polsinelli, com o FaroeSoccer.com como fonte). Sem a ESPN e sem
o football-data (não têm a liga).

Uso: python coleta/fro-1/importar.py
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
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
import clubes_fro as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_fro  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, OGOL_COM_JOGOS, RAIZ, SEM_JOGOS, TEMPORADAS, TORNEIO, ano_fim,  # noqa: E402
                     ano_inicio, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "fro-1.md"
SLUG = "fro-1"
LOCAL = fuso.fuso(SLUG)   # fuso dos jogos (coleta/comum-europa/fuso.py; PE-T1)
MEIA_NOITE_EUROPA = (ZoneInfo("Europe/Paris"), ZoneInfo("Europe/Lisbon"), LOCAL,   # (hora_ogol)
                     ZoneInfo(fuso.FUSO_FONTE["ogol"]))
MEIA_NOITE_OGOL: dict[str, list[str]] = defaultdict(list)   # jogos com a hora que o ogol põe quando não a tem
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2027"   # a temporada depois da última do escopo (o ogol ainda não tem: os rebaixados de 2026 pela marca)
FINAL_GRUPOS: set = set()
METADE: set = set()
PLAYOFF_EUROPA: set = set()
DESEMPATE_OGOL: dict[tuple, str] = {}
ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Fase regional": 1, "Fase inter-regional": 2,
               "Eliminatória": 1, "Grupo do título": 4,
               "Grupo intermediário": 5, "Grupo de rebaixamento": 6, "Desempate": 7, "Semifinal": 8,
               "Disputa do 3º lugar": 9, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
CORRIGE_MANDO: dict[str, tuple] = {}
MANDO_OGOL_CERTO: dict[str, str] = {}
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
CORRIGE_RODADA: dict[str, tuple[int, str]] = {
    # 2009: o ogol troca as rodadas dos dois ÍF x B68 (e põe os dois em 21/06). A RSSSF (far09.html) dá ÍF 3-2 B68 na
    # rodada 4 (26/04, a data que o pacote já usa, com a dos outros 4 jogos da rodada no ogol) e B68 2-1 ÍF na 13 (21/06,
    # com os outros jogos da rodada 13 no ogol)
    "740300": (4, "a RSSSF dá o ÍF 3-2 B68 na rodada 4, em 26/04 (far09.html); o ogol, na 13"),
    "740257": (13, "a RSSSF dá o B68 2-1 ÍF na rodada 13, em 21/06 (far09.html); o ogol, na 4"),
}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
# abreviação do clube na lista de artilheiros da RSSSF (fartops.html) que o cadastro não lê sozinho
ARTILHEIRO_CLUBE: dict[str, str] = {}
# nome de jogador com erro de digitação na RSSSF: o nome certo
JOGADOR_NOME: dict[str, str] = {}
CAMPEAO_RSSSF: dict[str, str] = {}
DECIDIDOS: dict[tuple, tuple] = {}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("2004", "VB Vágur"): ("fusão: o futebol do VB juntou-se ao SÍ Sumba no VB/Sumba de 2005 (hoje FC Suðuroy), que ficou com a "
                           "vaga (Wikipédia, \"Vágs Bóltfelag\": \"The football department merged with SÍ Sumba in 2005\"; "
                           "o VB foi 5º)"),
    ("2007", "GÍ Gøta"): ("fusão: o GÍ e o LÍF Leirvík formaram o Víkingur em 2008, que ficou com a vaga (Wikipédia, "
                          "\"Víkingur Gøta\": \"founded in 2008 after the merger of GÍ Gøta and Leirvík ÍF\"; RSSSF, "
                          "farchamp.html: \"merged into Víkingur (Gøta/Leirvík) before the 2008 season\"; o GÍ foi 5º)"),
    ("2016", "TB Tvøroyri"): ("fusão: o TB, o FC Suðuroy e o Royn formaram o TB/FC Suðuroy/Royn de 2017, que ficou com a vaga "
                              "(Wikipédia, \"TB/FC Suðuroy/Royn\": \"a merger between all three clubs from the island of "
                              "Suðuroy\"; o TB foi 7º)"),
    ("2018", "TB/FC Suðuroy/Royn"): ("fim da fusão: em 2019 jogou o TB (Wikipédia, \"2019 Faroe Islands Premier League\", e "
                                     "RSSSF, far2019.html); o TB/FC Suðuroy/Royn foi 7º, fora da zona de queda"),
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# até 1975 não havia acesso nem rebaixamento: o campeonato era dos inscritos (a 2ª divisão começou em 1976)
SEM_2A = ("sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte "
          "não se inscreveu (RSSSF, farhist.html: o primeiro \"Relegated\" é o de 1976)")
REBAIXADOS_PELA_MARCA: set = set()
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
# posição oficial fora da ordem da tabela da Wikipédia: a da RSSSF, que fecha com os jogos
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {
    "1983": {
        "TB Tvøroyri": (5, "5º com 12 pontos, à frente do LÍF Leirvík e do B36 (11 pontos), como na RSSSF (farhist.html) e "
                           "nos jogos; a tabela da Wikipédia dá ao TB 5-0-9 e 10 pontos e ao B36 5-3-6 e 13, que não fecham "
                           "com a própria matriz"),
        "LÍF Leirvík": (6, "6º à frente do B36, os dois com 11 pontos, pelo saldo (-6 a -10), como na RSSSF (farhist.html)"),
    },
    "2004": {
        "EB/Streymur": (5, "5º à frente do NSÍ e do VB, os três com 25 pontos, pelo saldo (+5, +3 e +3; o NSÍ à frente do VB "
                           "pelos gols marcados, 28 a 27), como na RSSSF (far04.html) e no critério das outras temporadas; "
                           "a Wikipédia põe o VB em 5º, o EB/Streymur em 6º e o NSÍ em 7º"),
        "NSÍ Runavík": (6, "6º à frente do VB, os dois com 25 pontos e saldo +3, pelos gols marcados (28 a 27), como na RSSSF "
                           "(far04.html)"),
    },
}
# o que a temporada tem de diferente, explicado no relatório (as datas da RSSSF com um clube em dois jogos no mesmo dia:
# erro da fonte, sem uma 3ª fonte com as datas; ficam as da RSSSF)
_MESMO_DIA = ("um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa "
              "temporada, ficam as dela): ")
EXPLICACOES: dict[str, list[str]] = {
    "1960": [_MESMO_DIA + "o KÍ em 22/05, KÍ 3-3 B36 e TB 2-1 KÍ, os dois na rodada 2 da far60.html"],
    "1966": [_MESMO_DIA + "o HB em 19/06, KÍ 2-1 HB (rodada 5) e TB 2-0 HB (rodada 6), na far66.html"],
    "1970": [_MESMO_DIA + "o VB em 09/08, KÍ 10-0 VB (rodada 9) e VB 2-4 TB (rodada 10), na far70.html"],
    "1971": [_MESMO_DIA + "as rodadas 6 e 7 com a mesma data na far71.html (\"Round 6 [Aug 8]\" e \"Round 7 [Aug 8]\"): os "
             "seis clubes em dois jogos em 08/08"],
    "1978": [_MESMO_DIA + "o ÍF e o MB em 10/09, nas rodadas 13 e 14 da far78.html (HB 2-1 ÍF e MB 0-7 TB; ÍF 4-0 MB)"],
    "1994": ["sem 3ª fonte jogo a jogo: a RSSSF só tem a tabela (far94.html e farhist.html, que não batem entre si nem com a "
             "matriz da Wikipédia); os jogos são os da matriz e a classificação fica com os números publicados nos clubes em "
             "que a matriz não fecha"],
}
INTERROMPIDA_TEXTO: dict[str, str] = {}
INTERROMPIDA_RODADA: dict[str, int] = {}
INTERROMPIDA_COM_QUEDA: set = set()
CAMPEAO_DECLARADO: dict[str, str] = {}
DERROTA_DOIS: dict[str, list[tuple]] = {}
MATRIZ_DOIS: dict[tuple, str] = {}
IGNORA_OGOL: dict[str, str] = {}
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje
EPOCAS: dict[str, list[tuple[str, str, str]]] = {
    "07 Vestur": [("FS Vágar", "1995", "2003")], "VB Vágur": [("Sumba/VB", "1995", "1995")],
    "Suðuroy": [("VB/Sumba", "2005", "2007")], "Hoyvík": [("Fram Tórshavn", "1977", "1977")],
}

COMPETICAO = {
    "slug": "fro-1", "nome": "Campeonato Faroês", "nome_curto": "Faroês", "tipo": "liga", "nivel": 1,
    "pais": "FRO", "pais_nome": "Ilhas Faroé", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Faroês", "menu_painel": "Ilhas Faroé · 1ª divisão",
    "do_painel": "do Campeonato Faroês", "o_painel": "o Campeonato Faroês",
    "observacao": "A 1ª divisão das Ilhas Faroé desde 1942: a Meistaradeildin até 1975 e de novo em 2026, a 1. deild de "
                  "1976 a 2004 e os nomes de patrocínio de 2005 a 2025 (a Betrideildin desde 2018). De 1942 a 1946, um "
                  "torneio com fases regionais "
                  "e mata-mata; 1944 não foi disputado (falta de bolas na ocupação britânica).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = [t for t in TEMPORADAS if t not in SEM_JOGOS]   # (1913 e 1914: só o campeão, sem jogos)


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES if ano_inicio(t) >= 1995 else DOIS   # 3 pontos por vitória desde 1995 (GÍ 1995: 13-2-3, 41 pontos)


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
        c = c or (clubes.esd(nome, t) if nome and not alvo else None)   # (o nome sem link na tabela: 1952)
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
        notas = {(a, b): re.sub(r"\{\{.*$|<ref.*$", "", re.split(r"\|\s*[\w ]+=", v)[0]).strip()   # (sem a ref cortada: 1919)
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
        for a, b in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*[–-]?\s*(?=\n|\|)", limpo):
            n = notas.get((a, b), "")
            k = tuple(n.split("_"))
            if len(k) == 2 and k in notas:
                n = notas[k]
            if a == b:
                continue
            if not n or not FORA_DE_CAMPO.search(n):
                # (a célula vazia sem a nota: só vale se a RSSSF tiver o W.O. do par, em casar_rsssf)
                n = "sem placar na matriz"
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            vazios.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "nota": limpar(n)})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()), "vazios": vazios})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def hora_ogol(t: str, o: dict, m: str, v: str) -> str | None:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, coleta/comum-europa/fuso.py). Quando não tem
    a hora, o ogol põe a meia-noite da Europa (a da Europa Central, a de Lisboa ou a do país), vista de Brasília (na hora
    local, 23:00, 00:00, 01:00 ou 02:00), ou a meia-noite de Brasília. Essa hora, e a que passa da meia-noite na hora
    local, fica sem hora (como no rus-1); a lista vai às ocorrências da temporada."""
    h, d = o.get("hora"), o.get("data")
    if not (h and d):
        return None
    inst = datetime.fromisoformat(f"{d}T{h[:5]}").replace(tzinfo=ZoneInfo(fuso.FUSO_FONTE["ogol"]))
    if fuso.mudou_dia(d, h, "ogol", SLUG) or any(inst.astimezone(z).strftime("%H:%M") == "00:00" for z in MEIA_NOITE_EUROPA):
        MEIA_NOITE_OGOL[t].append(f"{m} x {v} ({d}, {h} no ogol)")
        return None
    return fuso.hora_local(d, h, "ogol", SLUG)


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"fro1_{t}.json").read_text(encoding="utf-8")):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2020 (19 a 22)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        anu_jogo = o["resultado"] == "ANU" and not (t in INTERROMPIDA and (o.get("rodada") or 0) > INTERROMPIDA_RODADA[t])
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
        if rod:
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): rodada {rod[0]} no lugar da "
                                  f"{o.get('rodada')} ({rod[1]})")
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}: {corr[3]}"
        res.append({"data": o["data"], "hora": hora_ogol(t, o, m, v), "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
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
    return res


def football_data() -> dict[str, list[dict]]:
    """(Sem uso na fro-1: o football-data não tem a liga faroesa.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "SRB.csv"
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
    for arq in sorted((DADOS / "espn").glob("fro1_*.json")):
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(LOCAL).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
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


def campeoes_rsssf() -> dict[str, str]:
    """farchamp.html: "1942    KÍ", "2008    EB/Streymur" (1944: "no competition", fora das temporadas)."""
    t = texto_rsssf(DADOS / "rsssf" / "farchamp.html")
    res = {}
    for m in re.finditer(r"^(\d{4})\s+(\S.*?)\s*$", t, re.M):
        res[m.group(1)] = re.sub(r"\s*\(.*?\)$", "", m.group(2)).strip()
    return res


def texto_rsssf(arq: Path) -> str:
    return rsssf_fro.texto(arq)


HIST: dict[str, dict] = {}


def hist() -> dict[str, dict]:
    """As seções da farhist.html (1942 a 1999), lidas uma vez."""
    if not HIST:
        HIST.update(rsssf_fro.hist(DADOS / "rsssf" / "farhist.html"))
    return HIST


URL_HIST = "https://www.rsssf.org/tablesf/farhist.html"


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (desde 1947), que traz depois a copa e
    as divisões de baixo."""
    n = rsssf_nome(t)
    arq = DADOS / "rsssf" / f"{n}.html" if n else None
    if not arq or not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


RSSSF_APELIDOS: dict[str, str] = {}


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """As datas das rodadas da RSSSF (o par e o placar), para conferir as do ogol: (mandantes, visitantes, gols, gols,
    data)."""
    return [(nome_rs(r["a"], t), nome_rs(r["b"], t), r["gm"], r["gv"], r["data"]) for r in rodadas_rsssf(t) if r["data"]]


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s, t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """W.O. das rodadas da RSSSF ("IBV  awd  Valur  [awarded 3-0, originally 0-1]"): (mandante, visitante, nota)."""
    return [(nome_rs(r["a"], t), nome_rs(r["b"], t), r["nota"]) for r in rodadas_rsssf(t) if r.get("awd")]


RODADAS_RS: dict[str, list[dict]] = {}
ANULADOS_RS: dict[str, list[dict]] = defaultdict(list)


def data_entre(iv: tuple[str, str]) -> str:
    """D-228: "data entre 28 e 29/06"; se atravessa o mês, "data entre 28/06 e 05/07"."""
    d1, d2 = date.fromisoformat(iv[0]), date.fromisoformat(iv[1])
    if d1.month == d2.month:
        return f"data entre {d1.day} e {d2.day}/{d2.month:02d}"
    return f"data entre {d1:%d/%m} e {d2:%d/%m}"


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF (rsssf_fro.jogos): só a liga (e, desde 2022, os
    grupos finais, rodadas 23 a 27); os desempates depois da tabela ficam em desempates_rsssf."""
    if t not in RODADAS_RS:
        pg = pagina_rsssf(t)
        res = []
        # (sem as rodadas, a matriz da página: 1993, 2011 e 2012)
        for j in ((rsssf_fro.jogos(pg[0], ano_inicio(t)) or rsssf_fro.matriz(pg[0]) or rsssf_fro.matriz_cruzada(pg[0]))
                  if pg else []):
            if j["secao"] != "liga":
                continue
            if j.get("anulado"):   # (1953 e 1964: os jogos anulados ficam fora, como nas tabelas oficiais)
                ANULADOS_RS[t].append(j)
                continue
            res.append({"secao": "", "rodada": j["rodada"], "data": j["data"], "a": j["m"], "b": j["v"], "gm": j["gm"],
                        "gv": j["gv"], "nota": j["nota"], "awd": j["awd"], "gols_txt": j["gols_txt"],
                        "autores": j.get("autores"), "venc_awd": j.get("venc_awd"), "intervalo": j.get("intervalo")})
        RODADAS_RS[t] = res
    return RODADAS_RS[t]


def autores_rs(r: dict) -> tuple | None:
    """Os autores dos gols de um jogo da RSSSF (quando a conta fecha com o placar)."""
    if r.get("autores"):
        return r["autores"]
    return rsssf_fro.autores(r["gols_txt"], r["gm"], r["gv"]) if r.get("gols_txt") else None


def desempates_rsssf(t: str) -> list[dict]:
    """Os desempates depois da tabela na página da temporada ("Relegation Playoff", "Championship Playoff", "UEFA Cup
    Playoff"), fora os com a 2ª divisão ("Promotion/Relegation Playoff")."""
    pg = pagina_rsssf(t)
    return [j for j in (rsssf_fro.jogos(pg[0], ano_inicio(t)) if pg else [])
            if j["secao"] != "liga" and not re.search(r"(?i)promotion", j["secao"])]


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Radnicki K", "Hajduk K", "Obilic B", "OFK") entre os clubes da temporada: o do cadastro, ou
    os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    n = clubes._normal(nome).split()
    if c in cs:   # (o nome do cadastro basta: "SÍ" é o SÍ Sørvágur, não o SÍF Sandavágur do mesmo começo)
        return {c}
    alt = [x for x in clubes.familia(c) if x in cs] if c else []
    if len(alt) == 1:   # (o "VB" da RSSSF em 2005 é o VB/Sumba: FAMILIAS do cadastro)
        return set(alt)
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


def resolver_vazios_rsssf(t: str, etapas: list[dict], rs: list[dict], cs: set, ocorr: list[str], so_awd: bool) -> None:
    """Jogo sem placar na matriz da Wikipédia (a célula vazia ou "–": wo_pendente) com o jogo do par na rodada da RSSSF:
    o W.O. com o vencedor que a RSSSF dá ("B36  awd SÍF  [awarded 0-0 win to B36]", 1947: as tabelas contam a vitória sem
    os gols), antes do casamento par a par; ou, depois dele, o placar de campo do jogo da RSSSF que sobrou."""
    n_wo = n_pl = 0
    for r in rs:
        if r.get("_j") or bool(r["awd"]) != so_awd:
            continue
        def do_par(j):
            return (j["m"] in r["A"] and j["v"] in r["B"]) or (j["m"] in r["B"] and j["v"] in r["A"])
        pend = [j for e in etapas for j in e["jogos"] if j.get("wo_incerto") and do_par(j)]
        if not pend:
            continue
        pend.sort(key=lambda j: not (j["m"] in r["A"] and j["v"] in r["B"]))   # (o do mesmo mando primeiro)
        j = pend[0]
        direto = j["m"] in r["A"] and j["v"] in r["B"]
        if r["awd"]:
            venc = nome_rs_curto(r["venc_awd"], cs, t) & {j["m"], j["v"]} if r.get("venc_awd") else set()
            if len(venc) != 1:   # (sem o "win to": o vencedor pelo placar dado)
                if r["gm"] == r["gv"]:
                    continue
                venc = {(j["m"] if direto else j["v"]) if r["gm"] > r["gv"] else (j["v"] if direto else j["m"])}
            c = venc.pop()
            j["gm"], j["gv"] = (3, 0) if c == j["m"] else (0, 3)
            j["campo"], j["especial"] = (0, 0), "awd"
            j["obs"] = (f"W.O.: vitória dada ao {c}, sem gols nas tabelas (o 3-0 é o placar do pacote para o W.O.); sem placar "
                        f"na matriz da Wikipédia, o vencedor pela RSSSF")
            n_wo += 1
        else:
            j["gm"], j["gv"] = (r["gm"], r["gv"]) if direto else (r["gv"], r["gm"])
            j["especial"], j["campo"] = None, None
            j["obs"] = "placar da RSSSF (a matriz da Wikipédia não tem o placar do jogo)"
            n_pl += 1
            ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: sem placar na matriz da Wikipédia; placar da RSSSF "
                         f"(rodada {r['rodada']})")
        j.pop("wo_incerto")
        j["_rs"], r["_j"] = r, j
        j["rodada"], j["data"] = r["rodada"], j["data"] or r["data"]
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r["nota"]:
            j["obs"] += f"; RSSSF: {r['nota']}"
    if n_wo:
        ocorr.append(f"{n_wo} W.O. sem placar na matriz da Wikipédia (a célula vazia, com a nota de \"forfeit\" ou sem nota): o "
                     f"vencedor pela RSSSF (\"awarded 0-0 win to ...\"), sem os gols nas tabelas")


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
    resolver_vazios_rsssf(t, etapas, rs, cs, ocorr, so_awd=True)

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
        j["data"] = j["data"] or r["data"]
        if not j["data"] and r.get("intervalo"):   # D-228: a rodada de vários dias fica sem data, com o intervalo
            j["obs"] = "; ".join(x for x in (j["obs"], f"{data_entre(r['intervalo'])} (a página dá só o intervalo)") if x)
            j["_iv"] = True
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r["nota"] and re.search(r"(?i)award", r["nota"]):
            j["especial"] = "awd"
            # (o W.O. com o "0-0" dado ao vencedor, "B36 awd HB [awarded 0-0 win to B36]", que a matriz escreve 0-0: 1962)
            venc = nome_rs_curto(r["venc_awd"], cs, t) & {j["m"], j["v"]} if r.get("venc_awd") else set()
            if len(venc) == 1 and j["gm"] == j["gv"] == 0:
                c = venc.pop()
                j["gm"], j["gv"] = (3, 0) if c == j["m"] else (0, 3)
                j["campo"], j["trocado"] = (0, 0), True
                j["obs"] = "; ".join(x for x in (j["obs"], f"W.O.: vitória dada ao {c}, sem gols nas tabelas (o 3-0 é o placar "
                                                 f"do pacote para o W.O.; a matriz da Wikipédia dá 0-0)") if x)
        if r["nota"]:
            j["obs"] = "; ".join(x for x in (j["obs"], f"RSSSF: {r['nota']}") if x)
    for r in rs:   # 1º, o mesmo par com o mesmo placar
        c_ = cand(r, True)
        if c_:
            marca(c_[0][1], r)
    trocas = []
    for r in rs:   # depois, o mesmo par com outro placar: um jogo só do par sem a RSSSF
        if r.get("_j"):
            continue
        c_ = cand(r, False)
        if len(c_) != 1:
            continue
        e, j = c_[0]
        antes = dist(e, (j["m"], j["v"]))
        velho = (j["gm"], j["gv"])
        j["gm"], j["gv"] = r["gm"], r["gv"]
        if dist(e, (j["m"], j["v"])) < antes:
            j["obs"] = "; ".join(x for x in (j["obs"], f"placar da RSSSF (rodada {r['rodada']}), que fecha com as tabelas; a "
                                             f"matriz da Wikipédia dá {velho[0]}-{velho[1]}") if x)
            j["trocado"] = True
            trocas.append(f"{j['m']} x {j['v']} (rodada {r['rodada']}): fica {r['gm']}-{r['gv']} pela RSSSF, que fecha com as "
                          f"tabelas; a matriz da Wikipédia dá {velho[0]}-{velho[1]}")
        else:
            j["gm"], j["gv"] = velho
            ocorr.append(f"placar diferente na RSSSF — {j['m']} x {j['v']} (rodada {r['rodada']}): matriz {velho[0]}-{velho[1]}, "
                         f"RSSSF {r['gm']}-{r['gv']} (fica a matriz, que fecha melhor com as tabelas)")
        marca(j, r)
    ocorr.extend(trocas)
    # o jogo que a RSSSF dá na outra casa do par (1959: "Valur 0-0 Fram" e "Valur 2-1 Fram", os dois com o Valur em casa; a
    # matriz dá Fram 0-0 Valur e Valur 2-1 Fram): o mesmo placar com os clubes trocados, num jogo da matriz que sobrou. Fica
    # o mando da matriz (a RSSSF repete o mandante)
    for r in rs:
        if r.get("_j"):
            continue
        c_ = [(e, j) for e in etapas for j in e["jogos"] if not j.get("_rs") and j["gm"] is not None and j["m"] in r["B"]
              and j["v"] in r["A"] and (j["gm"], j["gv"]) == (r["gv"], r["gm"])]
        if len(c_) == 1:
            e, j = c_[0]
            marca(j, r)
            j["obs"] = "; ".join(x for x in (j["obs"], f"a RSSSF dá o jogo na casa do {j['v']} (rodada {r['rodada']}); fica o "
                                             f"mando da matriz da Wikipédia") if x)
            ocorr.append(f"{j['m']} x {j['v']} ({j['gm']}-{j['gv']}): a RSSSF dá o jogo na outra casa (rodada {r['rodada']}, "
                         f"{r['a']} x {r['b']}); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF")
            continue
        # (a RSSSF com os clubes trocados e o mesmo placar escrito, o vencedor trocado: 1947, "KÍ 2-1 SÍF" na RSSSF e SÍF
        # 2-1 KÍ na matriz; fica a matriz quando ela fecha melhor com as tabelas)
        c_ = [(e, j) for e in etapas for j in e["jogos"] if not j.get("_rs") and j["gm"] is not None and j["m"] in r["B"]
              and j["v"] in r["A"] and (j["gm"], j["gv"]) == (r["gm"], r["gv"]) and j["gm"] != j["gv"]]
        if len(c_) == 1:
            e, j = c_[0]
            antes = dist(e, (j["m"], j["v"]))
            j["gm"], j["gv"] = j["gv"], j["gm"]
            pior = dist(e, (j["m"], j["v"])) >= antes
            j["gm"], j["gv"] = j["gv"], j["gm"]
            if pior:
                marca(j, r)
                j["obs"] = "; ".join(x for x in (j["obs"], f"a RSSSF dá {r['a']} {r['gm']}-{r['gv']} {r['b']} (rodada {r['rodada']}), "
                                                 f"com o vencedor trocado; fica a matriz da Wikipédia, que fecha com as "
                                                 f"tabelas") if x)
                ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: a RSSSF dá {r['a']} {r['gm']}-{r['gv']} {r['b']} (rodada "
                             f"{r['rodada']}), com o vencedor trocado; fica a matriz, que fecha com as tabelas, com a rodada e "
                             f"a data da RSSSF")
    resolver_vazios_rsssf(t, etapas, rs, cs, ocorr, so_awd=False)
    # o par a par não vê as trocas que só fecham juntas (a matriz e a RSSSF com dois jogos do mesmo clube trocados): as
    # diferenças que ficaram com a matriz, testadas na temporada inteira, uma a uma e duas a duas; fica a RSSSF quando a
    # distância total às duas tabelas publicadas cai
    for e in etapas:
        pend = [j for j in e["jogos"] if j.get("_rs") and not j.get("trocado") and j["gm"] is not None
                and (j["gm"], j["gv"]) != (j["_rs"]["gm"], j["_rs"]["gv"])]
        if not pend:
            continue
        cs_e = [x["clube"] for x in e["tb"]["ativos"]]

        def total():
            return dist(e, cs_e)
        melhorou = True
        while melhorou and pend:
            melhorou = False
            base_d = total()
            grupos_ = [[j] for j in pend] + [[a_, b_] for i_, a_ in enumerate(pend) for b_ in pend[i_ + 1:]]
            melhor = None
            for g_ in grupos_:
                velhos = [(j["gm"], j["gv"]) for j in g_]
                for j in g_:
                    j["gm"], j["gv"] = j["_rs"]["gm"], j["_rs"]["gv"]
                d_ = total()
                for j, vp in zip(g_, velhos):
                    j["gm"], j["gv"] = vp
                if d_ < base_d and (melhor is None or d_ < melhor[0]):
                    melhor = (d_, g_)
            if melhor:
                for j in melhor[1]:
                    velho = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = j["_rs"]["gm"], j["_rs"]["gv"]
                    j["trocado"] = True
                    j["obs"] = "; ".join(x for x in (j["obs"], f"placar da RSSSF (rodada {j['_rs']['rodada']}), que fecha com as "
                                                     f"tabelas junto com {'o outro jogo trocado' if len(melhor[1]) > 1 else 'os outros'}; "
                                                     f"a matriz da Wikipédia dá {velho[0]}-{velho[1]}") if x)
                    ocorr.append(f"{j['m']} x {j['v']} (rodada {j['_rs']['rodada']}): fica {j['gm']}-{j['gv']} pela RSSSF, que "
                                 f"fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá {velho[0]}-{velho[1]}")
                    ocorr[:] = [o for o in ocorr if not (o.startswith(f"placar diferente na RSSSF — {j['m']} x {j['v']} "
                                                                       f"(rodada {j['_rs']['rodada']})"))]
                    pend.remove(j)
                melhorou = True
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
    if ANULADOS_RS.get(t):
        ocorr.append(f"{len(ANULADOS_RS[t])} jogos anulados na RSSSF (\"[annulled]\"), fora do pacote, como nas tabelas "
                     "oficiais: " + "; ".join(f"{x['m']} {x['gm']}-{x['gv']} {x['v']} ({x['data'] or 'sem data'})"
                                              for x in ANULADOS_RS[t]))
    sem = [r for r in rs if not r.get("_j")]
    n_iv = sum(1 for e in etapas for j in e["jogos"] if j.get("_iv"))
    if n_iv:   # (D-228: marca)
        ocorr.append(f"{n_iv} jogos de rodadas de vários dias na RSSSF (\"Round 9 [Jun 28,29]\", sem o dia de cada jogo; "
                     f"D-228): sem data, com o intervalo na observação")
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
        if criterio == "ppj":   # 2020: a média de pontos por jogo, depois o saldo
            return (-(p(c) / t[c][0] if t[c][0] else 0), -(gp - gc), -gp)
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        if criterio == "vitorias":   # 1992 a 1993/94, 2002/03 e 2008/09: o número de vitórias antes do saldo
            return (-v, -(gp - gc), -gp)
        return (-(gp - gc), -gp)
    if criterio == "ppj":
        return sorted(sorted(t), key=geral)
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
    """As tabelas da temporada na RSSSF: até 1999, as da farhist.html (Peter Kungler, Gerd Heuser e Hans Schöggl); desde 2000,
    as da página da temporada (desde 2022, a fase regular e os dois grupos finais)."""
    if ano_inicio(t) <= 1999:
        return [list(x) for x in hist().get(t, {}).get("tabelas", [])]
    pg = pagina_rsssf(t)
    return rsssf_fro.tabelas(pg[0]) if pg else []


def url_tabela_rsssf(t: str) -> str:
    return URL_HIST if ano_inicio(t) <= 1999 else (rsssf_url(t) or URL_HIST)


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da temporada na RSSSF (a da liga ou a da fase regular)."""
    tbs = tabelas_rsssf(t)
    return (tbs[0], url_tabela_rsssf(t)) if tbs else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First Division, Birinci Divizion) e as barragens de
    acesso e rebaixamento ("relegation play-offs", "promotion")."""
    return bool(re.search(r"(?i)first division|birinci|promotion|qualification|relegation play-?offs?\b",
                          " / ".join(tb["caminho"] or [])))


# jogo da matriz da Wikipédia anulado e não refeito, fora do pacote (as tabelas publicadas não o contam): (temporada,
# mandante, visitante) -> motivo e fonte
JOGO_ANULADO_MATRIZ = {
    ("1973", "TB Tvøroyri", "VB Vágur"): (
        "abandonado aos 80 minutos com 1-3 e anulado (RSSSF, far73.html: \"TB abd VB [abandoned at 1-3 in 80'; declared "
        "void]\"; matriz da Wikipédia: \"Match suspended\"); as tabelas publicadas dão 9 jogos ao TB e ao VB"),
}


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    cs = {x["clube"] for x in tb["ativos"]}
    js = []
    for (t_, m_, v_), motivo in JOGO_ANULADO_MATRIZ.items():
        if t_ == t:
            ocorr.append(f"{m_} x {v_}: fora do pacote, {motivo}")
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
            js += [wo_pendente(v, "Liga", None) for v in b.get("vazios", []) if (t, v["m"], v["v"]) not in JOGO_ANULADO_MATRIZ]
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": formato_liga(tb, pts),
            "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


def formato_liga(tb: dict, pts) -> str:
    """Turno único (1947 a 1949), turno e returno ou três turnos (desde 2005), pelos jogos da tabela publicada."""
    n = len(tb["ativos"])
    turnos = round(max(pub_wiki(x, pts)[0] for x in tb["ativos"]) / (n - 1)) if n > 1 else 1
    return "pontos corridos (" + {1: "turno único", 2: "turno e returno", 3: "três turnos"}.get(turnos, f"{turnos} turnos") + \
        f", {n} clubes)"


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992: os grupos A e
# B; de 2016/17 a 2019/20: o grupo do título ("Championship round") e o de rebaixamento ("Relegation round")
FASES_WIKI = [("group a", ("Primeira fase", "Grupo A")), ("group b", ("Primeira fase", "Grupo B")),
              ("7-10 group", ("Grupo intermediário", None)),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first round", ("Fase regular", None)),
              ("regular season", ("Fase regular", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {
    # 2005 e 2006: a tabela liga o "VB Vágur", e a matriz do mesmo artigo, o "VB/Sumba" (a fusão de 2005, que redireciona
    # para o FC Suðuroy; a RSSSF escreve "VB/Sumba" em 2006 e 2007): é o VB/Sumba
    ("2005", "VB Vágur"): "Suðuroy", ("2006", "VB Vágur"): "Suðuroy",
}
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
ANULADOS_OGOL: dict[str, tuple[str, str]] = {}
# clube excluído no meio da temporada, com os jogos depois de uma rodada anulados: temporada -> (clube, última rodada que
# vale, motivo e fonte). Os jogos dele depois dela ficam sem placar (n/p) e os que só a matriz tem não entram
EXCLUIDO_APOS: dict[str, tuple[str, int, str]] = {}
RETIRADO_WO: dict[str, str] = {}
# nota da matriz que diz que o resultado não saiu de campo (não jogado, interrompido, W.O.)
FORA_DE_CAMPO = re.compile(r"(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|"
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive|show)|would not travel|refused|give up|gave up|went off the field|determined to be the winner|"
                           r"left the pitch|withdr")


def wo_pendente(v: dict, fase: str, grupo) -> dict:
    """Jogo da matriz com a célula vazia ou "–" (com a nota de resultado dado fora de campo, ou sem nota): sem placar até
    resolver_vazios_rsssf e resolver_wo."""
    obs = ("sem placar na matriz da Wikipédia (a célula vazia, sem nota)" if v["nota"] == "sem placar na matriz" else
           f"nota da matriz da Wikipédia: {v['nota']}")
    return {"m": v["m"], "v": v["v"], "nm": v["nm"], "nv": v["nv"], "gm": None, "gv": None, "fase": fase, "grupo": grupo,
            "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": "awd",
            "pen": None, "campo": None, "obs": obs, "wo_incerto": True}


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
        for j in an_js:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {an_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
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
        formato = formato_liga(maior, pontos(t))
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
        nomes = ["Grupo do título", "Grupo de rebaixamento"]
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
    if t in TRIANGULAR:
        formato = "pontos corridos (turno e returno); três clubes empatados no 1º lugar decidiram o título num triangular"
    elif len(grupos_tb) == 2:   # 2006/07 e desde 2015/16: o grupo do título e o de rebaixamento
        turno = "turno e returno" if len(grupos_tb[0]["ativos"]) <= 6 else "turno único"
        formato = (f"fase regular em turno e returno; depois, o grupo do título ({len(grupos_tb[0]['ativos'])} clubes) e o "
                   f"de rebaixamento ({len(grupos_tb[1]['ativos'])} clubes) em {turno}, "
                   + ("com a metade dos pontos da fase regular (arredondada para cima)" if t in METADE else
                      "com os pontos da fase regular"))
    else:
        formato = "fase regular em turno e returno; depois, um grupo final em turno e returno"
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


def resolver_mesmo_dia(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """Clube com 2 jogos no mesmo dia no ogol (a data de um jogo adiado copiada de outro): o jogo cuja data na rodada da
    RSSSF (o mesmo par e o mesmo placar) é outra e desfaz o choque fica com a data da RSSSF."""
    def tem_choque(j, d):
        return any(k is not j and k["data"] == d and {k["m"], k["v"]} & {j["m"], j["v"]} for k in jogos)
    cs = {c for j in jogos for c in (j["m"], j["v"])}
    rs_par = defaultdict(list)   # (sem a data_rs pelo placar, a do mesmo par, quando o par tem um jogo só na RSSSF)
    for r in rodadas_rsssf(t):
        a_, b_ = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a_) == 1 and len(b_) == 1 and r["data"]:
            rs_par[(next(iter(a_)), next(iter(b_)))].append(r)
    for j in sorted(jogos, key=lambda j: (j["data"] or "", j["m"])):
        d_rs = j.get("data_rs") or (rs_par[(j["m"], j["v"])][0]["data"] if len(rs_par.get((j["m"], j["v"]), [])) == 1
                                    else None)
        if not j["data"] or not d_rs or d_rs == j["data"] or not tem_choque(j, j["data"]) or tem_choque(j, d_rs):
            continue
        ocorr.append(f"{j['m']} x {j['v']} ({j['gm']}-{j['gv']}): fica {d_rs}, a data da RSSSF; o ogol dá {j['data']}, o dia de "
                     f"outro jogo de um dos dois clubes")
        j["obs"] = "; ".join(x for x in (j["obs"], f"data da RSSSF; o ogol dá {j['data']}, o dia de outro jogo de um dos dois "
                                                   f"clubes") if x)
        j["data"], j["hora"] = d_rs, None
        j.pop("data_rs", None)


# ------------------------------------------------------------------ desempates e temporadas especiais
LINK_W = r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]"


def fichas_wiki(W: dict) -> list[dict]:
    """As fichas ("football box") do artigo: times, placar, data, estádio e os autores dos gols ({{goal|13}})."""
    res = []
    for fb in re.findall(r"(?is)\{\{\s*football box(.*?)\n\}\}", W["texto"]):
        campo = dict((k.strip().lower(), v.strip()) for k, v in re.findall(r"\n\s*\|\s*([A-Za-z0-9_]+)\s*=([^\n]*)", fb))
        a_, b_ = re.search(LINK_W, campo.get("team1", "")), re.search(LINK_W, campo.get("team2", ""))
        pl = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("score", ""))
        gm, gv = (int(pl.group(1)), int(pl.group(2))) if pl else (_num(campo.get("score1")), _num(campo.get("score2")))
        if not (a_ and b_) or gm is None or gv is None:
            continue
        try:
            data = datetime.strptime(re.sub(r"\{\{.*?\}\}", "", campo.get("date", "")).strip(), "%d %B %Y").date().isoformat()
        except ValueError:
            data = None

        def gols(txt):
            out = []
            for pedaco in re.split(r"<br\s*/?>", txt or ""):
                nome = re.search(LINK_W, pedaco)
                nome = (nome.group(2) or nome.group(1)) if nome else re.sub(r"\{\{.*?\}\}", "", pedaco).strip()
                for g in re.findall(r"\{\{\s*goal\s*((?:\|[^{}]*)?)\}\}", pedaco, flags=re.I):
                    mins = [x for x in g.strip("|").split("|") if x.strip()] or [""]
                    for mi in mins:
                        mm = re.match(r"\s*(\d+)(?:\+(\d+))?", mi)
                        out.append((re.sub(r"\s*\(.*?\)\s*$", "", nome).strip(), int(mm.group(1)) if mm else None,
                                    int(mm.group(2)) if mm and mm.group(2) else None,
                                    "penalti" if "pen" in mi.lower() else "contra" if "o.g" in mi.lower() else "normal"))
            return out
        res.append({"m": W["ident"](a_.group(1), a_.group(2) or a_.group(1)),
                    "v": W["ident"](b_.group(1), b_.group(2) or b_.group(1)), "gm": gm, "gv": gv, "data": data,
                    "estadio": re.sub(r"\[\[([^\]|]+\|)?([^\]]*)\]\]", r"\2", campo.get("stadium", "")).strip() or None,
                    "autores": (gols(campo.get("goals1")), gols(campo.get("goals2")))})
    return res


def onelegs_wiki(W: dict) -> list[tuple]:
    """{{OneLegResult|[[A]]||3–0|[[B]]}} (1929 e os desempates de 1964 e 1974): (a, b, gols, gols, posição no texto)."""
    res = []
    for m in re.finditer(r"\{\{\s*OneLegResult\s*\|(.*?)\|\|\s*(\d+)\s*[–-]\s*(\d+)\s*\|(.*?)\}\}", W["texto"]):
        a_, b_ = re.search(LINK_W, m.group(1)), re.search(LINK_W, m.group(4))
        if a_ and b_:
            res.append((W["ident"](a_.group(1), a_.group(2) or a_.group(1)),
                        W["ident"](b_.group(1), b_.group(2) or b_.group(1)), int(m.group(2)), int(m.group(3)), m.start()))
    return res


def _jogo(m, v, gm, gv, fase, data, fonte, obs, grupo=None, autores=None) -> dict:
    return {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase, "grupo": grupo, "rodada": None,
            "data": data, "hora": None, "fonte": fonte, "fonte_id": None, "especial": None, "pen": None, "campo": None,
            "obs": obs, "autores_rs": autores, "autores_fonte": "Wikipédia (ficha)" if autores else None}


def desempates(t: str, W: dict, cs: set, tb: list[dict], pts, ocorr: list[str]) -> list[dict]:
    """Os desempates depois da tabela entre clubes da 1ª divisão (título, rebaixamento, vaga europeia): a página da
    temporada da RSSSF desde 1955 (com a data) e a ijshist antes (e para conferir); as fichas e os {{OneLegResult}} da
    Wikipédia dão a data e os autores. Os com a 2ª divisão ("Promotion/Relegation Playoff", "Prom/Degr") ficam fora do
    escopo."""
    h = [(a, b, gm, gv, rot) for a, b, gm, gv, rot in hist().get(t, {}).get("desempates", []) if rot != "Final"]
    pg = desempates_rsssf(t)
    lista = ([(x["m"], x["v"], x["gm"], x["gv"], x["secao"], x["data"],
               "; ".join(y for y in (x["nota"], f"\"[{x['cabecalho']}]\" no título" if x.get("cabecalho") else "") if y))
              for x in pg] if pg else [(a, b, gm, gv, rot, None, "") for a, b, gm, gv, rot in h])
    maos = [x.get("mao") for x in pg] if pg else [None] * len(lista)
    if pg and h and [(x[2], x[3]) for x in h] != [(x[2], x[3]) for x in lista]:
        ocorr.append(f"desempates da página da temporada da RSSSF ({[x[:4] for x in lista]}) diferentes dos da ijshist "
                     f"({[x[:4] for x in h]}): ficam os da página da temporada")
    fichas = fichas_wiki(W)
    ols = onelegs_wiki(W)
    data_txt = re.search(r"(?i)match was played on (\d{1,2} \w+ \d{4})", W["texto"])
    data_ol = datetime.strptime(data_txt.group(1), "%d %B %Y").date().isoformat() if data_txt else None
    pos = {x["clube"]: x for x in tb}
    res = []
    for k, (a, b, gm, gv, rot, data, nota) in enumerate(lista):
        m_, v_ = nome_rs_curto(a, cs, t), nome_rs_curto(b, cs, t)
        if len(m_) != 1 or len(v_) != 1:
            raise SystemExit(f"{t}: desempate da RSSSF sem os clubes na tabela: {a} x {b} ({sorted(m_)}, {sorted(v_)})")
        m, v = m_.pop(), v_.pop()
        pa, pb = pos[m], pos[v]
        pts_a, pts_b = pub_wiki(pa, pts)[6], pub_wiki(pb, pts)[6]
        if re.search(r"(?i)uefa|europ", rot):
            motivo = "desempate pela vaga na Copa da UEFA"
        elif re.search(r"(?i)releg", rot) or (pts_a == pts_b and max(pa["posicao"], pb["posicao"]) == len(tb)):
            motivo = "desempate pelo rebaixamento (o perdedor caiu)"
        elif re.search(r"(?i)champ", rot) or (pts_a == pts_b and min(pa["posicao"], pb["posicao"]) == 1):
            motivo = "desempate pelo título"
        elif rot == "Finale":
            motivo = "final depois da tabela (\"Finale\" na ijshist da RSSSF; a Wikipédia não traz o jogo)"
        else:
            motivo = f"desempate depois da tabela ({rot})"
        fonte = "RSSSF" if pg else "RSSSF (ijshist)"
        obs = [motivo, f"empatados com {pts_a} pontos" if pts_a == pts_b else "",
               f"RSSSF: {nota}" if nota else ""]
        if maos[k]:
            obs.append(f"{maos[k]}º jogo de dois (RSSSF: \"{'First' if maos[k] == 1 else 'Second'} Leg\")")
        elif any({x[0], x[1]} == {a, b} for x in lista[:k]):
            obs.append("jogo extra (o 1º jogo empatou)")
        autores = None
        fi = [f for f in fichas if {f["m"], f["v"]} == {m, v}]
        if len(fi) == 1:
            f = fi[0]
            if (f["m"], f["v"], f["gm"], f["gv"]) == (m, v, gm, gv):
                data = data or f["data"]
                if [len(x) for x in f["autores"]] == [gm, gv]:
                    autores = f["autores"]
                fonte += " + Wikipédia (ficha)"
            else:
                ocorr.append(f"desempate {m} x {v}: a ficha da Wikipédia dá {f['m']} {f['gm']}-{f['gv']} {f['v']}; fica a "
                             f"RSSSF ({gm}-{gv})")
        ol = [o for o in ols if {o[0], o[1]} == {m, v}]
        if len(ol) == 1 and ol[0][:4] == (m, v, gm, gv):
            data = data or data_ol
            fonte += " + Wikipédia"
        elif len(ol) == 1:
            ocorr.append(f"desempate {m} x {v}: a Wikipédia dá {ol[0][0]} {ol[0][2]}-{ol[0][3]} {ol[0][1]}; fica a RSSSF "
                         f"({gm}-{gv})")
        res.append(_jogo(m, v, gm, gv, "Desempate", data, fonte, "; ".join(x for x in obs if x), autores=autores))
    if res:
        ocorr.append(f"{len(res)} jogo(s) de desempate depois da tabela (fase \"Desempate\", fora dos números da liga): "
                     + "; ".join(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}" + (f" ({j['data']})" if j["data"] else "")
                                 for j in res))
    return res


# ------------------------------------------------------------------ torneio de 1942 a 1946
# W.O. do torneio (a farhist escreve "w/o" e "o/w", que não dizem sempre quem ganhou): (temporada, mandante, visitante) ->
# (vencedor, motivo e fonte). O vencedor é o da Wikipédia, que cita as fichas do FaroeSoccer.com
WO_TORNEIO = {
    ("1942", "Royn Hvalba", "SVB Sandvík"): (
        "Royn Hvalba", "o SVB desistiu depois do 1º jogo (Wikipédia: \"SVB withdrew after the first leg\"; RSSSF: \"w/o\")"),
    ("1942", "Royn Hvalba", "TB Tvøroyri"): (
        "TB Tvøroyri", "o Royn desistiu do 2º jogo da final do Sul (Wikipédia: \"Royn withdrew\"; RSSSF: \"o/w\")"),
    ("1943", "B36 Tórshavn", "BF Sandur"): (
        "B36 Tórshavn", "o Sand desistiu depois do 1º jogo (Wikipédia: \"Sand withdrew after the first leg\"; RSSSF: \"w/o\")"),
    ("1943", "SÍ Sumba", "VB Vágur"): (
        "SÍ Sumba", "W.O. no 2º jogo, e o Sumba passou (Wikipédia: VB 3-0 Sumba e \"W.O.\", com o Sumba classificado; RSSSF: "
                    "\"SB o/w VB\", com o Sumba na semifinal do Sul)"),
    ("1943", "SÍ Sumba", "ØB Øravík"): (
        "SÍ Sumba", "o ØB desistiu da semifinal do Sul, marcada para 22 e 29/08 (Wikipédia: \"ØB withdrew\"; RSSSF: \"w/o\")"),
    ("1946", "B36 Tórshavn", "TB Tvøroyri"): (
        "B36 Tórshavn", "W.O. na semifinal de 04/08 (Wikipédia: \"B36 Tórshavn W.O. TB Tvøroyri\"; RSSSF: \"w/o\")"),
}
FORMATO_TORNEIO = {
    "1942": "torneio em mata-mata: fase regional (Eystan, Sunnan e Vestan, em ida e volta), fase inter-regional (ida e "
            "volta, com prorrogação) e fase nacional (semifinal e final, em jogo único; o TB de folga na semifinal)",
    "1943": "torneio: fase regional (Eystan em grupo de 3, sem os jogos nas fontes, só a tabela; Miðjan e Sunnan em mata-mata; "
            "na Vestan, o MB classificado sem jogar), semifinais e final em jogo único (2-2 e jogo extra, na prorrogação)",
    "1945": "torneio: fase regional (Eystan e Vestan em grupo de 3, sem os jogos nas fontes, só as tabelas; desempate na "
            "Vestan; Sunnan em ida e volta), semifinal (o KÍ de folga) e final em jogo único",
    "1946": "torneio: fase regional (Eystan e Vestan em grupo de 3, sem os jogos nas fontes, só as tabelas; Sunnan em três "
            "jogos, os dois classificados), semifinais e final em jogo único",
}
SUB_TORNEIO = {"semifinal": "semifinal", "final": "final", "playoff": "desempate"}


def confrontos_wiki(W: dict) -> list[tuple]:
    """Os jogos dos confrontos da Wikipédia ({{TwoLegResult}}, {{OneLegResult}}, {{ThreeLegResult}}): [(mandante,
    visitante, gols, gols)]; o 1º jogo na casa do time 1, o 2º na do time 2 (o W.O. e a folga ficam fora)."""
    res = []
    for m in re.finditer(r"\{\{\s*(One|Two|Three)LegResult\s*\|(.*?)\}\}\s*$", W["texto"], re.M):
        corpo = re.sub(r"<ref.*?(?:</ref>|/>)|\{\{\s*aet\s*\}\}", "", m.group(2))
        links = [x for x in re.finditer(LINK_W, corpo) if not re.search(r"(?i)walkover|bye", x.group(1))]
        if len(links) < 2:
            continue
        a = W["ident"](links[0].group(1), links[0].group(2) or links[0].group(1))
        b = W["ident"](links[1].group(1), links[1].group(2) or links[1].group(1))
        # as células, com os links trocados por "@": "@ || 8–3 | @ || 5–2 | 3–1" (o 1º placar é o agregado) ou "@ || 0–5 | @"
        cel = [c.strip(" '") for c in re.sub(LINK_W, "@", corpo).split("|")]
        cel = [c for c in cel if c]
        pos = [i for i, c in enumerate(cel) if c == "@"]
        if len(pos) < 2:
            continue
        pernas = cel[pos[0] + 1:pos[1]] if m.group(1) == "One" else cel[pos[1] + 1:]
        for k, c in enumerate(pernas):
            pl = re.match(r"^(\d+)\s*[–-]\s*(\d+)$", c)
            if pl:   # (o W.O. e a folga ficam fora)
                g1, g2 = int(pl.group(1)), int(pl.group(2))
                res.append((a, b, g1, g2) if k % 2 == 0 else (b, a, g2, g1))
    return res


def torneio_fro(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """1942 a 1946: o torneio da farhist (rsssf_fro.torneio), fase a fase. Os grupos sem os jogos nas fontes entram pela
    tabela da RSSSF (fase sem jogos); os W.O. com o vencedor da Wikipédia (WO_TORNEIO), sem gols. A classificação: o campeão
    e o vice pela final, os outros pela fase a que chegaram, depois pontos, saldo e gols."""
    T = rsssf_fro.torneio(hist()[t]["texto"], ano_inicio(t))

    def clube(n):
        c = nome_rs_1(n, t)
        if c is None:
            raise SystemExit(f"{t}: clube da farhist sem cadastro: {n}")
        return c
    rank = {"Fase regional": 1, "Fase inter-regional": 2, "Semifinal": 3, "Final": 4, "Desempate da final": 4}
    jogos, etapas, nivel = [], [], {}
    for x in T["jogos"]:
        m, v = clube(x["m"]), clube(x["v"])
        sub = (x["sub"] or "").strip()
        if x["fase"] == "Fase nacional":
            fase = ("Desempate da final" if re.search(r"(?i)replay", sub) else "Final" if sub.lower().startswith("final")
                    else "Semifinal")
            grupo = None
        else:
            fase = x["fase"]
            grupo = (x["grupo"] + (f" · {SUB_TORNEIO.get(sub.lower(), sub)}" if sub else "")) if x["grupo"] else None
        obs = []
        if fase == "Fase inter-regional" and sub:
            obs.append("jogo de ida" if "first" in sub.lower() else "jogo de volta")
        if x["nota"] and "aet" in x["nota"]:
            obs.append("prorrogação")
        if fase == "Desempate da final":
            obs.append("jogo extra da final (a 1ª partida empatou), em Tórshavn")
        elif fase == "Final" and t == "1943":
            obs.append("em Tórshavn")
        gm, gv, esp, campo = x["gm"], x["gv"], None, None
        if x["wo"]:
            if (t, m, v) not in WO_TORNEIO:
                raise SystemExit(f"{t}: W.O. sem o vencedor: {m} {x['wo']} {v}")
            venc, motivo = WO_TORNEIO[(t, m, v)]
            gm, gv = (3, 0) if venc == m else (0, 3)
            esp, campo = "awd", (0, 0)
            obs.append(f"W.O.: vitória dada ao {venc}, sem gols (o 3-0 é o placar do pacote para o W.O.); {motivo}")
        j = _jogo(m, v, gm, gv, fase, x["data"], "RSSSF (farhist)", "; ".join(obs) or None, grupo=grupo)
        j.update(especial=esp, campo=campo, nm=x["m"], nv=x["v"])
        jogos.append(j)
        r_ = rank[fase] + (0.1 * {"semifinal": 1, "final": 2}.get(sub.lower(), 0) if fase == "Fase regional" else 0)
        for c in (m, v):
            nivel[c] = max(nivel.get(c, 0), r_)
    for fase, grupo, sub, nome in T["byes"]:
        ocorr.append(f"folga: {clube(nome)} ({'semifinal' if fase == 'Fase nacional' else (grupo or '') + ' · ' + (sub or '')})")
    # os grupos sem os jogos (só a tabela da farhist); a tabela da Wikipédia do mesmo grupo, para conferir
    w_tab = {x["clube"]: pub_wiki(x, pts) for tb in W["tbs"] for x in tb["times"] if x.get("vitorias") is not None}
    for (fase, grupo, sub), linhas in T["tabelas"].items():
        ativos = []
        for x in linhas:
            c = clube(x["nome"])
            ativos.append({"clube": c, "nome": x["nome"], "posicao": x["posicao"], "vitorias": x["vitorias"],
                           "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"],
                           "gols_contra": x["gols_contra"], "ajuste": None, "bonus": 0, "nota": None, "hth": None,
                           "status": None, "resultado": None, "pk": None, "codigo": c, "fonte_nome": "rsssf"})
            nivel[c] = max(nivel.get(c, 0), 1)
            q, w_ = pub_wiki(ativos[-1], pts), w_tab.get(c)
            if w_ and w_ != q:
                ocorr.append(f"tabela do grupo {grupo}: {c} {q[1]}-{q[2]}-{q[3]} {q[4]}-{q[5]} na RSSSF e {w_[1]}-{w_[2]}-{w_[3]} "
                             f"{w_[4]}-{w_[5]} na Wikipédia (fica a RSSSF)")
        etapas.append({"fase": fase, "grupo": grupo, "tb": {"ativos": ativos, "times": ativos, "params": {}, "caminho": []},
                       "rs": None, "jogos": [], "base": [], "sem_jogos": True, "fonte_tb": URL_HIST})
    ocorr.extend(f"RSSSF: {n}" for n in T["notas"] if not n.startswith("NB: inaugural"))
    # conferência com os confrontos da Wikipédia (o mesmo par e o mesmo placar, em qualquer mando)
    cw = confrontos_wiki(W)
    iguais, difs, sem_w = 0, [], []
    for j in jogos:
        if j["especial"]:
            continue
        if (j["m"], j["v"], j["gm"], j["gv"]) in cw:
            iguais += 1
        elif (j["v"], j["m"], j["gv"], j["gm"]) in cw:
            iguais += 1
            ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['data'] or 'sem data'}): a Wikipédia dá o jogo na casa do "
                         f"{j['v']} (fica a ordem da RSSSF)")
        else:
            w_ = [f"{a} {g1}-{g2} {b}" for a, b, g1, g2 in cw if {a, b} == {j["m"], j["v"]}]
            if w_:
                difs.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['data'] or 'sem data'}): a Wikipédia dá "
                            f"{', '.join(w_)} (fica a RSSSF)")
            else:
                sem_w.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}")
    ocorr.append(f"confrontos da Wikipédia: {iguais} de {sum(1 for j in jogos if not j['especial'])} jogos da RSSSF com o "
                 f"mesmo placar" + (f"; {len(sem_w)} que a Wikipédia não traz jogo a jogo ({', '.join(sem_w)})" if sem_w else ""))
    ocorr.extend(f"placar diferente na Wikipédia — {d}" for d in difs)
    fins = [j for j in jogos if j["fase"] in ("Final", "Desempate da final")]
    u = fins[-1]
    if u["gm"] == u["gv"]:
        raise SystemExit(f"{t}: a última partida da final empatou: {u}")
    camp, vice = (u["m"], u["v"]) if u["gm"] > u["gv"] else (u["v"], u["m"])
    num = calcular(jogos, pts)
    pub_ = {x["clube"]: pub_wiki(x, pts) for e in etapas for x in e["tb"]["ativos"]}

    def chave(c):
        q, p_ = num.get(c, [0] * 8), pub_.get(c, [0] * 7)
        return (-nivel.get(c, 0), -(q[6] + p_[6]), -((q[4] - q[5]) + (p_[4] - p_[5])), -(q[4] + p_[4]), c)
    ordem = [camp, vice] + sorted((c for c in nivel if c not in (camp, vice)), key=chave)
    ocorr.append("a classificação traz o campeão e o vice pela final e os outros pela fase a que chegaram (depois pontos, "
                 "saldo e gols, somando os grupos sem jogos pela tabela da RSSSF): " + ", ".join(ordem))
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "numeros": "publicados", "formato": FORMATO_TORNEIO[t],
            "fonte_ordem": "RSSSF (farhist.html: o campeão e o vice pela final; os outros pela fase a que chegaram)",
            "ogol": False}


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """fartops.html (RSSSF), a lista ano a ano desde 1980: "1980     Olgarsson (TB)   18" e os seguintes do mesmo ano nas
    linhas de baixo, sem o ano (2020 repete o Uros Stojanov: fica uma vez); para na primeira linha que não é da lista."""
    txt = texto_rsssf(DADOS / "rsssf" / "fartops.html")
    res, t, comecou = [], None, False
    for l in txt.split("\n"):
        if not l.strip() or re.match(r"^\d{4}\s*$", l):   # (1985: o ano sem o artilheiro)
            continue
        # ("Mihajlo Bibercic (IA) (Yug)": o clube é o 1º parêntese; "(IBV 12/Valur 2)": o primeiro clube)
        m = re.match(r"^(\d{4})?\s+(\S.*?)\s+\(([^()]+)\)(?:\s*\([^()]*\))?\s+(\d+)\b", l)
        if not m:
            if comecou and not l.startswith(" "):
                break
            continue
        if m.group(1):
            comecou = True
            t = m.group(1) if m.group(1) in TEMPORADAS_ORDEM else None
        if t is None or not comecou:
            continue
        jogador, clube_txt = m.group(2).strip(), m.group(3).strip()
        # ("(IBV 12/Valur 2)": o primeiro clube; "B 68" e "EB/Streymur" são um clube só)
        m2 = re.match(r"^(.*?)\s+\d+\s*/", clube_txt)
        um = m2.group(1) if m2 else clube_txt
        if um != clube_txt:
            ocorr[t].append(f"artilheiro por dois clubes na temporada ({jogador}, {clube_txt}): fica o primeiro, {um}")
        c = nome_rs_1(ARTILHEIRO_CLUBE.get(um, um), t)
        if c is None:
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {jogador} ({clube_txt})")
        x_ = {"temporada": t, "jogador": ARTILHEIROS_NOME.get(jogador, jogador),
              "clube": clubes.exibicao(c) if c else None, "gols": int(m.group(4)), "fonte": "RSSSF (tablesf/fartops.html)"}
        if x_ not in res:
            res.append(x_)
    return res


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

    wikis = {t: ler_wiki(t) for t in LIGA}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t in OGOL_COM_JOGOS and (DADOS / "ogol" / f"fro1_{t}.json").exists()}
    ogol = {t: js for t, js in ogol.items() if js}
    # os desempates depois da tabela que o ogol tem (fase que não é rodada nem grupo final): saem do calendário e entram
    # pela RSSSF (desempates), com a data e o código do ogol
    ogol_desempates = defaultdict(list)
    for t, js in ogol.items():
        for j in list(js):
            if not re.match(r"^(R\d+|POff|POut|C|)$", j["ogol"]["fase"] or ""):   # ("": os grupos de 2026; "C": 1955, 1974)
                js.remove(j)
                ogol_desempates[t].append(j)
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

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        if MEIA_NOITE_OGOL.get(t):   # (PE-T1: hora_ogol)
            js_ = MEIA_NOITE_OGOL[t]
            ocorr[t].append(f"{len(js_)} jogo{'s' if len(js_) > 1 else ''} do ogol com a hora que ele põe quando não a tem "
                            f"(a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), "
                            f"sem hora: " + "; ".join(js_[:5]) + (f"; e mais {len(js_) - 5}" if len(js_) > 5 else ""))
        W = wikis[t]
        pts = pontos(t)
        if t in TORNEIO:
            est = torneio_fro(t, W, pts, ocorr[t])
        elif t in MATRIZ_COM_DATAS_OGOL:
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
            for j in ogol[t]:
                for lado in ("m", "v"):
                    nomes[j[lado]][f"ogol:{j['n' + lado]}"].add(t)
            est = liga_ogol(t, W, ogol[t], ocorr[t])
        else:
            est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(
                t, W, pts, ocorr[t])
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
        if est["etapas"] and t not in TORNEIO:   # desempates depois da tabela (título, rebaixamento, vaga europeia)
            e_l = est["etapas"][0]
            des = desempates(t, W, {x["clube"] for e in est["etapas"] for x in e["tb"]["ativos"]}, e_l["tb"]["ativos"],
                             pts, ocorr[t])
            for j in des:   # a data e o código do ogol, pelo par e pelo placar
                og_ = [o for o in ogol_desempates.get(t, []) if {o["m"], o["v"]} == {j["m"], j["v"]}
                       and sorted((o["gm"], o["gv"])) == sorted((j["gm"], j["gv"]))]
                if len(og_) >= 1:
                    o = og_[0]
                    ogol_desempates[t].remove(o)
                    if (o["m"], o["gm"]) != (j["m"], j["gm"]) and o["m"] == j["v"]:
                        j["m"], j["v"], j["gm"], j["gv"] = j["v"], j["m"], j["gv"], j["gm"]
                    if j["data"] and o["data"] and j["data"] != o["data"]:
                        ocorr[t].append(f"desempate {j['m']} x {j['v']}: data {o['data']} do ogol (a RSSSF dá {j['data']})")
                    j["data"], j["hora"], j["fonte_id"] = o["data"] or j["data"], o["hora"], o["fonte_id"]
                    j["fonte"] += " + ogol"
            for o in ogol_desempates.get(t, []):
                ocorr[t].append(f"jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): {o['m']} "
                                f"{o['gm']}-{o['gv']} {o['v']} ({o['data']}, fase \"{o['ogol']['fase']}\")")
            if des:
                est["jogos"] = list(est["jogos"]) + des
                est["formato"] += "; desempate em jogo extra depois da tabela"
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        if era_ogol:
            resolver_mesmo_dia(t, jogos, ocorr[t])
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        # (cada fase com a tabela da RSSSF do mesmo tamanho que casa: os dois grupos; a fase regular, o play-off e o
        # play-out desde 2015/16)
        livres = tabelas_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (farhist e as páginas de temporada)
        url_rs = url_tabela_rsssf(t)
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
            if not e_["rs"] and e_ is e0_:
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
            for par in sorted({frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"}, key=sorted):   # (ordem fixa)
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

            def montar_rs_():
                res_ = []
                for r in rodadas_rsssf(t):
                    a_, b_ = nome_rs_curto(r["a"], cs_rs, t), nome_rs_curto(r["b"], cs_rs, t)
                    if len(a_) == 1 and len(b_) == 1:
                        res_.append({"cm": a_.pop(), "cv": b_.pop(), "gm": r["gm"], "gv": r["gv"], "m": r["a"], "v": r["b"],
                                     "r": r})
                if res_:
                    pares = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos)
                    iguais = sum(1 for x in res_ if pares[(x["cm"], x["cv"], x["gm"], x["gv"])])
                    if iguais < 0.9 * len(res_):
                        ocorr[t].append(f"jogos da página da RSSSF fora da conferência: só {iguais} de {len(res_)} batem com o "
                                        f"ogol (a página mistura outras competições ou a leitura falhou)")
                        res_ = []
                return res_
            rs_jogos = montar_rs_()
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
                # (o placar que o ogol repete no par mais vezes que a matriz também conta: 2012, B68 1-2 EB/Streymur duas
                # vezes no ogol, 1-2 e 0-1 na matriz)
                og_par_ = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"])
                                  and k["fase"] == j["fase"])
                if not (j["fase"] in ("Liga", "Fase regular") and j["fonte"] == "ogol" and not j["especial"] and pl
                        and og_par_[(j["gm"], j["gv"])] > Counter(pl)[(j["gm"], j["gv"])]):
                    continue
                if len(pl) == 1:
                    j["_mz"] = pl[0]
                else:   # liga de três turnos (2 jogos do par na matriz): só quando sobra um placar de cada lado
                    og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"])
                                 and k["fase"] == j["fase"])
                    falta, sobra = Counter(pl) - og, og - Counter(pl)
                    if sum(falta.values()) != 1 or sum(sobra.values()) != 1:
                        continue
                    # (um jogo só do par troca: o ogol com o mesmo placar duas vezes, 2012, KÍ 0-0 TB)
                    if any("_mz" in k for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"]) and k is not j
                           and k["fase"] == j["fase"]):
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
                # (a RSSSF de novo, conferida com o ogol sem as trocas: em 2006 o mando trocado pela matriz a tirava da
                # conferência)
                rs_jogos = montar_rs_()
            # W.O. pelas notas da RSSSF: o ogol já traz o placar dado pela federação; aqui o jogo ganha a marca e a nota
            for a, b, nota in awd_rsssf(t):
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["fonte"].startswith(("ogol", "Wikipédia"))]
                aw = re.search(r"awarded (\d+)[-:](\d+)", nota)
                orig = re.search(r"originally (\d+)[-:](\d+)", nota)
                if len(cand) > 1 and aw:
                    c_aw = [j for j in cand if (j["gm"], j["gv"]) == (int(aw.group(1)), int(aw.group(2)))]
                    # (o ogol com o placar de campo: o jogo do par com o "originally" da nota, 2017 e 2022)
                    c_or = [j for j in cand if orig and (j["gm"], j["gv"]) == (int(orig.group(1)), int(orig.group(2)))]
                    cand = c_aw or c_or
                if len(cand) != 1:
                    ocorr[t].append(f"nota de W.O. da RSSSF sem um jogo do ogol: {sorted(a)} x {sorted(b)} [{nota}]")
                    continue
                j = cand[0]
                if aw and (j["gm"], j["gv"]) != (int(aw.group(1)), int(aw.group(2))):
                    # o resultado dado pela federação no lugar do de campo: os gols dele contam quando fecham melhor com as
                    # tabelas publicadas (2017: 3-0 no lugar de 2-1; 2022: 0-3 no lugar de 3-1)
                    campo_ = (j["gm"], j["gv"])
                    antes_ = distancia((j["m"], j["v"]))
                    j["gm"], j["gv"] = int(aw.group(1)), int(aw.group(2))
                    sem_ = distancia((j["m"], j["v"]))
                    j["campo"] = campo_
                    com_campo_ = distancia((j["m"], j["v"]))
                    if min(sem_, com_campo_) > antes_:
                        j["gm"], j["gv"], j["campo"] = campo_[0], campo_[1], None
                        ocorr[t].append(f"{j['m']} x {j['v']}: a RSSSF dá {aw.group(1)}-{aw.group(2)} dado fora de campo "
                                        f"[{nota}], que não fecha com as tabelas; fica o placar de campo {campo_[0]}-{campo_[1]}")
                        continue
                    if sem_ <= com_campo_:
                        j["campo"] = None
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = (f"resultado dado fora de campo, {j['gm']}-{j['gv']} (RSSSF: \"{nota}\"); em campo, "
                                f"{campo_[0]}-{campo_[1]} (ogol e matriz da Wikipédia); as tabelas publicadas contam "
                                + ("os gols de campo" if j["campo"] else f"o {j['gm']}-{j['gv']}"))
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']}, dado fora de campo (RSSSF: "
                                    f"\"{nota}\"); em campo {campo_[0]}-{campo_[1]}")
                    continue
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
                if not j["fase"].startswith(("Play-off", "Desempate")) and j["especial"] != "n/p":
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
                for m, v, data, gm, gv, nm, nv in lista:
                    if m is None or v is None:
                        ocorr[t].append(f"nome do {fonte} sem cadastro: {nm} x {nv}")
                        continue
                    if (gm, gv) not in por_par.get((m, v), []) and por_par.get((m, v)):
                        difs_f.append(f"{m} x {v}{(' (' + data + ')') if data else ''}: ogol "
                                      f"{', '.join(f'{a}-{b}' for a, b in por_par[(m, v)])}, {fonte} {gm}-{gv}")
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
            for x in rs_jogos:   # autores dos gols da RSSSF (quando a conta fecha com o placar), pelo par e pelo placar
                au = autores_rs(x["r"])
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["cm"], x["cv"]) and (j["gm"], j["gv"]) == (x["gm"], x["gv"])
                        and not j.get("especial")]
                if len(cand) > 1 and x["r"]["data"]:   # (o par com o mesmo placar duas vezes: o jogo da data da RSSSF)
                    cand = [j for j in cand if j["data"] and abs((date.fromisoformat(j["data"]) -
                                                                  date.fromisoformat(x["r"]["data"])).days) <= 3]
                if au and len(cand) == 1 and not cand[0].get("autores_rs"):
                    cand[0]["autores_rs"] = au

        if not era_ogol:
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])   # rodada, data e o 3º placar (desde 1947)
            for j in jogos:   # e os autores dos gols, quando a conta fecha com o placar
                r_ = j.get("_rs")
                if r_ and (r_["gm"], r_["gv"]) == (j["gm"], j["gv"]) and not j.get("autores_rs") and not j.get("especial"):
                    j["autores_rs"] = autores_rs(r_)
            for e in etapas:
                resolver_wo(e, pts, ocorr[t])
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
                nomes[x["clube"]][f"{x.get('fonte_nome', 'wikipedia')}:{x['nome']}"].add(t)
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
                        "fonte": e.get("fonte_tb") or url_wiki(t)})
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
            for fonte, url, linhas, f_pub in (("Wikipédia", url_wiki(t), tb["ativos"], lambda x: pub_wiki(x, pts)),
                                              ("RSSSF", e.get("fonte_rs") or url_tabela_rsssf(t), e["rs"] or [],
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
                    ocorr[t].append(f"os jogos da matriz não fecham com as tabelas publicadas em {len(publicados_liga)} clubes: a "
                                    f"classificação final fica com os números publicados (observação na linha)")
            ordem_tb = [x["clube"] for x in tb["ativos"]]
            crits = ("ppj",) if t in INTERROMPIDA else ("saldo", "confronto", "vitorias", "media")
            so_tb = {c: calc[c] for c in ordem_tb}
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            tent = {cr: ordenar(so_tb, aj_tb, cr, (e["base"] + e["jogos"]) if e.get("acumula") else e["jogos"], pts)
                    for cr in crits}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                # (os empatados que um desempate depois da tabela separou: a ordem oficial é a do desempate)
                pares_des = {frozenset((j["m"], j["v"])) for j in jogos if j["fase"] == "Desempate"}
                if len(d_) == 2 and frozenset(d_) in pares_des:
                    ocorr[t].append(f"a ordem oficial entre {d_[0]} e {d_[1]} (empatados) é a do desempate depois da tabela; o "
                                    f"critério calculado ({cr}) os inverte")
                else:
                    ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere "
                                    f"em {len(d_)} posições (ex.: {d_[:2]})")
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
        todos = (jogos if t in TORNEIO else   # (no torneio de 1942 a 1946, todos os jogos contam)
                 [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa", "Semifinal"))])
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] == "Primeira fase"], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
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
        if ano_inicio(t) < 1976:   # sem acesso e rebaixamento até 1975: quem não volta no ano seguinte não caiu (D-18)
            for c in ordem:
                if prox in clubes_de and c not in clubes_de[prox]:
                    NAO_REBAIXADOS.setdefault((t, c), SEM_2A)
        if t in REBAIXADOS_PELA_MARCA:
            prox = "-"
        if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] not in ordem:   # o clube dos jogos anulados, no fim, sem números
            ordem.append(ANULADOS_OGOL[t][0])
        retirados = []
        if t in RETIRADO_WO:   # o clube retirado (só com as derrotas por W.O.), no fim, sem números
            retirados = sorted({c for j in jogos for c in (j["m"], j["v"])} - set(ordem))
            ordem += retirados
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        if prox not in clubes_de:   # a temporada seguinte ainda não tem jogos (2027): a marca da Wikipédia
            # (com os grupos finais, o "REL" da fase regular é a vaga no grupo de rebaixamento: só os grupos contam)
            rebaixados = {x["clube"] for e in ([e for e in etapas if e["fase"].startswith("Grupo")] or etapas)
                          for x in e["tb"]["ativos"] if caiu_marca(x)}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
            for c in sorted(rebaixados):
                if (t, c) in NAO_REBAIXADOS:
                    rebaixados.discard(c)
                    ocorr[t].append(f"{c} marcado como rebaixado na Wikipédia, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
        else:
            rebaixados = set()
            da_liga_t = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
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
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
        if t in INTERROMPIDA and t not in INTERROMPIDA_COM_QUEDA:   # sem rebaixamento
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
                obs.append(f"números da tabela publicada; os jogos da matriz somam {j_} jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados_liga[c]
                # (o ponto a mais das vitórias nos pênaltis de 1988/89 é o da tabela: HUN1-012)
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, bonus_pk.get(c, 0)
            if c in PUBLICADOS_CONFIRMADOS.get(t, (set(), ""))[0]:   # (HUN1-010)
                x_ = next(x for e in etapas for x in e["tb"]["ativos"] if x["clube"] == c)
                obs.append(f"números da tabela publicada ({PUBLICADOS_CONFIRMADOS[t][1]}); os jogos da matriz somam {j_} "
                           f"jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = pub_wiki(x_, pts)[:6]
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, 0
            if est["numeros"] == "publicados" and c in publicados:
                obs.append("números do grupo pela tabela publicada da RSSSF (sem os jogos), mais os dos outros jogos")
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
        if t in TORNEIO:   # (o torneio fase a fase, na ordem das datas)
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["data"] or "9999"))
        elif era_ogol or all(j["data"] for j in jogos):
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
                hora = fuso.hora_local(x["data"], x["hora"], "football-data", SLUG)
            elif not hora and e:
                local = e["utc"].astimezone(LOCAL)
                if local.date().isoformat() == j["data"]:
                    hora = local.strftime("%H:%M")
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 2 "
                                                   f"pontos e o perdedor 1)") if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio"), "cidade": (e or {}).get("cidade"),
                "publico": (e or {}).get("publico") or None, "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
                "gols_texto": None, "observacao": obs, "arbitro": None, "_derrota_dois": bool(j.get("dois"))})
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
            elif j.get("autores_rs"):
                for c, lista in zip((j["m"], j["v"]), j["autores_rs"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c),
                                            "jogador": JOGADOR_NOME.get(nome, nome), "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": j.get("autores_fonte") or "RSSSF"})
                # (o "N.N." da RSSSF entra como gol sem o nome e não conta como gol com autor)
                autor_ano += sum(1 for lista in j["autores_rs"] for g in lista if g[0] or g[3] == "contra")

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
            "pontos oficiais da RSSSF e do magyarfutball: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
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
                        "RSSSF + Wikipédia" if etapas or jogos else "RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"ppj": "média de pontos por jogo (temporada interrompida), saldo de gols",
                    "saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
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
            ida_volta = f.startswith("Play-off")
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": "soma dos placares; empate, jogo extra ou sorteio" if ida_volta else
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
    tab["paises"] = [{"codigo": "FRO", "nome": "Ilhas Faroé", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(ocorr)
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


def faixas(anos: list[str]) -> str:
    """["1993", "1994", "1995", "1998"] -> "1993 a 1995 e 1998"."""
    a = sorted(int(x) for x in anos)
    if not a:
        return "nenhuma"
    grupos, ini, ant = [], a[0], a[0]
    for x in a[1:] + [None]:
        if x is not None and x == ant + 1 or (x is not None and ant == 1943 and x == 1945):
            ant = x
            continue
        grupos.append(str(ini) if ini == ant else f"{ini} a {ant}")
        if x is not None:
            ini = ant = x
    return ", ".join(grupos[:-1]) + (" e " if len(grupos) > 1 else "") + grupos[-1]


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    autores = sum(1 for g in tab["gols"] if g["jogador"] or g["tipo"] == "contra")   # (sem os "N.N." da RSSSF)
    cr = Counter(c for c, _ in criterios.values())
    por_t = defaultdict(list)
    for x in tab["partidas"]:
        por_t[x["temporada"]].append(x)
    sem_data = [t for t, js in por_t.items() if any(not x["data"] for x in js)]
    so_algumas = [t for t in sem_data if any(x["data"] for x in por_t[t])]
    sem_autor = [x["temporada"] for x in tab["conferencia"] if not x["gols_com_autor"]]
    parcial = [x["temporada"] for x in tab["conferencia"] if x["gols_com_autor"] and x["gols_com_autor"] < 0.8 * x["gols"]]
    out = [
        "# Campeonato Faroês — coleta de dados", "",
        "Gerado por `python coleta/fro-1/importar.py`. Pacote em `data/coleta/fro-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1942 a 2026: os títulos da lista da RSSSF (farchamp.html), um por ano (1944 não foi "
        "disputado, por falta de bolas na ocupação britânica). A 1ª divisão é a Meistaradeildin até 1975, a 1. deild de "
        "1976 a 2004, os nomes de patrocínio de 2005 a 2025 (Formuladeildin, Vodafonedeildin, Effodeildin e Betrideildin) e "
        "de novo a Meistaradeildin em 2026. De "
        "1942 a 1946, o torneio inteiro: as fases regionais (Eystan, Sunnan, Vestan e Miðjan), a inter-regional e a "
        "nacional. Ficam de fora as barragens entre o 9º da 1ª e o 2º da 2ª divisão (1995 a 2005) e 2027.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({autores} com autor), "
        f"{len(tab['clubes'])} clubes. Sem a ESPN e sem o football-data (não têm a liga): sem cartões.", "",
        "**Fontes:**",
        "- ogol (zerozero: \"liga-ilhas-faroe\"): base dos jogos desde 2005, com data, hora (convertida do horário de "
        "Brasília para a hora local) e rodada (as edições de antes vêm "
        "vazias ou com poucos jogos); calendários em `data/cache/ogol-fro-1/`. O ogol troca a página da competição por outra: "
        "a lista de edições só vale com o canonical dela (`baixar.py`);",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1947 a 2004; depois, conferência jogo a jogo), as "
        "tabelas (ordem oficial, notas) e os confrontos de 1942 a 1946 ({{TwoLegResult}}, {{OneLegResult}}: o vencedor dos "
        "W.O. e a conferência);",
        "- RSSSF: a farhist.html (os jogos do torneio de 1942 a 1946, as tabelas dos grupos sem os jogos e as tabelas finais "
        "até 1999), a página de cada temporada desde 1947 (tablesf/far47.html a far2026.html: as tabelas desde 2000, os jogos "
        "rodada a rodada com a data e, nas páginas revisadas por Denis Polsinelli, os autores dos gols; nos anos sem o ogol, "
        "a rodada, a data, os W.O. e o 3º placar dos jogos da matriz; nos do ogol, voto na conferência; em 1993, 2011 e "
        "2012, só a matriz), a lista de campeões (farchamp.html) e a de artilheiros (fartops.html, desde 1980).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só "
        "quando fecha melhor com as tabelas. W.O. (\"awd\" na RSSSF, a célula vazia ou com a nota de \"forfeit\" na "
        "matriz): 3-0 sem os gols nas tabelas quando elas não os contam, com o vencedor da RSSSF; o resultado dado pelo "
        "tribunal no lugar do de campo (2017 e 2022) com os gols que as tabelas contam. Os jogos anulados (1953: o VB; 1964: "
        "o KÍ) e o abandonado e anulado de 1973 ficam fora, como nas tabelas oficiais. Rebaixado = clube que não está na 1ª "
        "divisão na temporada seguinte, depois de buscar o motivo (até 1975 não havia acesso e rebaixamento; as fusões de "
        "2004, 2007, 2016 e o fim da de 2018 não são queda). Pontos: 2 por vitória até 1994, 3 desde 1995.", "",
        "**Formatos:** de 1942 a 1946, o torneio (fases regionais em grupo ou ida e volta, inter-regional em 1942, "
        "semifinal e final em jogo único, com o jogo extra de 1943); 1947 a 1949, turno único (7, 6 e 6 clubes, com os "
        "reservas do HB e do B36 em 1948 e o do HB em 1949); 1950 a 1975, turno e returno com 3 a 6 clubes; 1976 a 1987, 7 "
        "e 8 clubes; 1988 a 2004, 10 clubes em turno e returno; desde 2005, 10 clubes em três turnos (27 rodadas).", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}, média de gols em {cr['media']}; em 1952 o KÍ foi "
        "campeão pela média de gols).", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_fro.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026. Nas fusões, cada clube antigo fica separado do "
        "novo e os títulos não passam ao sucessor: o GÍ Gøta (6 títulos) e o LÍF Leirvík separados do Víkingur Gøta; o VB "
        "Vágur (o título de 2000) separado do Suðuroy (o VB/Sumba de 2005 a 2009, hoje FC Suðuroy); o SÍF Sandavágur e o MB "
        "Miðvágur separados do 07 Vestur (o FS Vágar de 1995 a 2003, com o nome da época); o EB Eiði separado do "
        "EB/Streymur; o TB Tvøroyri separado do TB/FC Suðuroy/Royn (2017 e 2018).",
        "- O \"Sumba/VB\" de 1995 redireciona para o VB (fica no VB Vágur, com o nome da época); o Sumba de 1991 e de 1998 a "
        "2000 (link vermelho) é o SÍ Sumba, para onde a temporada de 1943 liga o \"Sumba\"; o IF Fram de 1977 é o Hoyvík. "
        "Em 2005 e 2006 a tabela da Wikipédia liga o \"VB Vágur\" e a matriz, o \"VB/Sumba\": é o VB/Sumba "
        "(`LINK_TEMPORADA`).",
        "- Os reservas de 1948 e 1949 ficam à parte (escopo, como na arg-2): \"HB (reservas)\" e \"B36 (reservas)\".",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos "
        "das rodadas da RSSSF (\"KI\", \"B 36\", \"GI\", \"Sumba/VB\") entre os clubes da temporada (`nome_rs_curto`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        f"- **Datas:** jogos sem data em {faixas(sem_data)}"
        + (f" (só alguns em {faixas(so_algumas)})" if so_algumas else "")
        + ": a RSSSF não traz as datas de 1991 a 1996 (1991 e 1995: os jogos sem o dia; 1992 e 1994: só a tabela; 1993: só "
          "a matriz; 1996: as rodadas sem o dia) nem as de parte das rodadas de 1997 e 1998; nos outros anos, um jogo da "
          "matriz sem par nas rodadas da RSSSF (e o W.O. sem jogo de 1943); o ogol só começa em 2005. Nos grupos de 1943, "
          "1945 e 1946, nem os jogos (só as tabelas da RSSSF).",
        f"- **Autores dos gols:** só nas páginas da RSSSF que os trazem; nenhum autor em {faixas(sem_autor)}"
        + (f"; poucos em {faixas(parcial)}" if parcial else "") + ". O \"N.N.\" da RSSSF (autor desconhecido) entra como gol "
          "sem o nome.",
        "- **Hora:** só a do ogol, desde 2005, na hora local (o ogol dá a de Brasília; "
        "convertida pelo fuso das Ilhas Faroé).",
        "- **Cartões:** a ESPN e o football-data não têm a liga; o faroesoccer.com (a base da federação) bloqueia o acesso.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
