"""Monta o pacote do campeonato iugoslavo (yug-1), 1923 a 1991/92, e o relatório docs/coleta/yug-1.md.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): ver coleta/yug-1/edicoes.py. Base: as páginas de temporada da
RSSSF jogo a jogo (rsssf_yug.py), de 1923 a 1986/87, com a rodada, a data e (de 1927 a 1979/80) os autores dos gols;
conferidas com a matriz de resultados e com a tabela da Wikipédia (en) da mesma fase (a liga desde 1946/47 e a fase final
do entreguerras). Placar da RSSSF diferente da matriz: fica o da matriz só quando ele fecha melhor com as duas tabelas
publicadas (a da Wikipédia e a da RSSSF), e as trocas só ficam se melhoram a conferência da temporada inteira (a trava do
isr-1). De 1987/88 a 1991/92, a matriz da Wikipédia (a RSSSF só tem as tabelas), sem datas (1991/92: as datas parciais
da RSSSF). Ordem final: a da tabela publicada (D-02: nas temporadas com fases, a fase alcançada; D-74 A: os números da
última fase, e os eliminados antes pelos jogos da fase em que caíram). Campeões: RSSSF (joegchamp.html).

Uso: python coleta/yug-1/importar.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
import clubes_yug as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import ordem as ordem_comum  # noqa: E402
import epocas  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_yug  # noqa: E402
from edicoes import (DADOS, ENTREGUERRAS, LIGA, PENALTIS, RAIZ, SO_MATRIZ, TEMPORADAS, ano_fim, ano_inicio,  # noqa: E402
                     nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

# nomes de época (D-03): nome de exibição -> [(nome, 1ª temporada, última)], pela regra comum (epocas.py)
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}
# nomes da fonte que a regra comum (epocas.py) tomaria por nome de época e não são (a conferência à mão, 26/12/2026):
# nome de exibição -> [nomes]
EPOCAS_IGNORAR: dict[str, list[str]] = {
    # (a tradução em inglês do nome de hoje, nas seleções das repúblicas de 1945 e na tabela de 1945/46; o prefixo do clube)
    "Bosna i Hercegovina": ["Bosnia and Herzegovina"], "Crna Gora": ["Montenegro"], "Hrvatska": ["Croatia"],
    "Jugoslovenska armija": ["Yugoslav Army"], "Red Star Belgrade": ["Crvena zvezda"], "Concordia": ["HŠK Concordia"],
    "RNK Split": ["Split"], "ASK Primorje": ["Primorje (Ljubljana)"],
}

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "yug-1.md"
REDIR = json.loads((DADOS / "wikipedia" / "_redirecionamentos.json").read_text(encoding="utf-8"))
SRB_SEGUINTE = RAIZ / "data" / "coleta" / "srb-1" / "pacote" / "classificacao_final.csv"

COMPETICAO = {
    "slug": "yug-1", "nome": "Campeonato Iugoslavo", "nome_curto": "Iugoslavo", "tipo": "liga", "nivel": 1,
    "pais": "YUG", "pais_nome": "Iugoslávia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Iugoslavo", "menu_painel": "Iugoslávia · 1ª divisão",
    "do_painel": "do Campeonato Iugoslavo", "o_painel": "o Campeonato Iugoslavo",
    "observacao": "Campeonato da Iugoslávia de 1923 a 1991/92: o Campeonato Estatal do entreguerras (mata-mata e "
                  "fases de grupos entre os campeões regionais, liga nacional em 1933 e de 1936/37 a 1938/39), o "
                  "torneio das seleções de 1945, o grupo final sérvio de 1945/46 (título reconhecido pela federação "
                  "sérvia em 2019) e a Prva savezna liga (1946/47 a 1991/92). Depois de 1992: o Campeonato Sérvio "
                  "(srb-1, a sucessora) e as ligas da Croácia, da Eslovênia, da Bósnia e da Macedônia.",
}
PAISES = [{"codigo": "YUG", "nome": "Iugoslávia", "confederacao": "UEFA"},
          {"codigo": "SRB", "nome": "Sérvia", "confederacao": "UEFA"},
          {"codigo": "CRO", "nome": "Croácia", "confederacao": "UEFA"},
          {"codigo": "SVN", "nome": "Eslovênia", "confederacao": "UEFA"},
          {"codigo": "BIH", "nome": "Bósnia e Herzegovina", "confederacao": "UEFA"},
          {"codigo": "MKD", "nome": "Macedônia do Norte", "confederacao": "UEFA"},
          {"codigo": "MNE", "nome": "Montenegro", "confederacao": "UEFA"},
          {"codigo": "KVX", "nome": "Kosovo", "confederacao": "UEFA"},
          {"codigo": "ITA", "nome": "Itália", "confederacao": "UEFA"}]

ORDEM_FASES = {"Qualificação": 0, "Fase de grupos": 1, "Qualificação adicional": 2, "Segunda fase": 3, "Liga": 4,
               "Fase final": 5, "Oitavas de final": 6, "Quartas de final": 7, "Semifinal": 8, "Disputa do 3º lugar": 9,
               "Final": 10, "Desempate": 11}
MATA = {"Oitavas de final", "Quartas de final", "Semifinal", "Disputa do 3º lugar", "Final"}

# critério de desempate (RSSSF): média de gols até 1963/64, saldo de gols desde 1964/65
def criterio_de(t: str) -> str:
    return "media" if ano_inicio(t) <= 1963 else "saldo"


def pontos(t: str) -> tuple:
    # 2 por vitória; de 1988/89 a 1991/92, o empate vale 0 e o vencedor dos pênaltis ganha 1 (o "ponto extra")
    return (2, 0, 0) if t in PENALTIS else (2, 1, 0)


# ------------------------------------------------------------------ decisões e correções (todas com a fonte)
# os títulos de 1985/86 e 1986/87 (o oficial, depois dos processos de 1987)
CAMPEAO_OFICIAL = {
    "1985/86": ("Partizan", "a federação mandou repetir a 34ª rodada por suspeita de resultados combinados; o Partizan não "
                            "jogou e perdeu por W.O. (3-0 para o Željezničar), e a Crvena zvezda ficou com o título e jogou a "
                            "Copa dos Campeões de 1986/87; em 1987 a Justiça restabeleceu a tabela original, com o Partizan "
                            "campeão (RSSSF, joegchamp.html, nota [3]; a tabela da Wikipédia é a original)"),
    "1986/87": ("Partizan", "10 clubes começaram com -6 pontos pelo caso de 1985/86; com eles o Vardar terminou em 1º e jogou a "
                            "Copa dos Campeões de 1987/88, mas a punição foi anulada depois e o título foi para o Partizan, 1º "
                            "sem os -6 (RSSSF, joegchamp.html, nota [4]); a classificação fica sem os -6"),
}
SEM_PUNICAO = {"1986/87"}   # os -6 anulados: a ordem e os pontos sem eles
# clube que não está na temporada seguinte sem ter caído em campo (D-18): o motivo e a fonte
_CRO = ("saiu antes de 1991/92 para o campeonato croata (RSSSF, joeg92.html: \"Before the season, Dinamo Zagreb, Hajduk "
        "Split, NK Osijek, NK Rijeka and (newly promoted) NK Zagreb had withdrawn and entered the Croatian championship\")")
_BIH = ("saiu depois de 1991/92, com a guerra na Bósnia (RSSSF, joeg92.html: \"After the season, the Bosnian teams "
        "(Sarajevo, Zeljeznicar, Sloboda, Velez) left the championship\")")
_MKD = ("saiu depois de 1991/92 para o campeonato macedônio (RSSSF, joeg92.html: \"as did the Macedonian clubs (Vardar "
        "Skopje, Pelister Bitola)\")")
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1950", "Naša Krila Zemun"): "dissolvido depois da temporada (RSSSF, joeg50.html: \"Disbanded after the season\")",
    ("1990/91", "Dinamo Zagreb"): _CRO, ("1990/91", "Hajduk Split"): _CRO, ("1990/91", "Osijek"): _CRO,
    ("1990/91", "Rijeka"): _CRO,
    ("1990/91", "Olimpija Ljubljana (1945)"): ("saiu antes de 1991/92 para o campeonato esloveno (RSSSF, joeg92.html: "
                                               "\"Olimpija Ljubljana had withdrawn to enter the new Slovenian championship\")"),
    ("1991/92", "Sarajevo"): _BIH, ("1991/92", "Željezničar Sarajevo"): _BIH, ("1991/92", "Sloboda Tuzla"): _BIH,
    ("1991/92", "Velež Mostar"): _BIH, ("1991/92", "Vardar"): _MKD, ("1991/92", "Pelister"): _MKD,
    # item 1 do parecer da revisão de 26/12/2026 (D-18: só a zona de queda e o play-off perdido são rebaixamento): saídas
    # da liga fora da zona, por licença negada, desistência, dissolução ou fusão, e as sem motivo nas fontes
    ("1938/39", "Sparta Zemun"): "fundiu-se em janeiro de 1939 com o ZAŠK no SK Zemun, que jogou 1939/40; a temporada não teve rebaixamento (RSSSF, joeg39.html: \"in January 1939, Sparta (Zemun) merged with ZAŠK into SK Zemun\")",
}
EXPLICACOES: dict[str, list[str]] = {
    "1950": ["a marca de rebaixado do Spartak Subotica nas tabelas é a vaga na barragem de rebaixamento (RSSSF: "
             "\"Relegation Playoff\"), que ele venceu: está em 1951"],
    "1963/64": ["o Vardar, 14º e com a marca de rebaixado, ficou na 1ª divisão por causa do terremoto de Skopje (RSSSF, "
                "joeg64.html: \"Vardar remained at top level due to the disastrous earthquake destroying the city of "
                "Skopje\"; Wikipédia, nota da tabela)"],
    "1989/90": ["o Velež Mostar, 17º e com a marca de rebaixado, ficou na 1ª divisão: depois do protesto dele (o Sarajevo x "
                "Dinamo de 25/04/1990, interrompido, foi jogado de novo e decidiu a queda), a federação ampliou a 1ª divisão "
                "para 19 clubes em 1990/91 (RSSSF, joeg90.html e joeghist.html)"],
}
# o mata-mata (1923 a 1926, 1932, 1936 e 1945) conferido com as chaves da Wikipédia em 25/12/2026 (pendência da seção 6
# do pendencias-europa.md): 55 jogos, 50 iguais à RSSSF; os 5 abaixo diferem, sem 3ª fonte. Fica a RSSSF (o vencedor do
# confronto é o mesmo nas duas; no 1932 e no 1945 a RSSSF traz os autores, que fecham com o placar dela), com a nota.
# (temporada, data, mandante, visitante) -> observação
CHAVE_WIKI: dict[tuple, str] = {
    ("1924", "1924-09-07", "Hajduk Split", "Građanski Zagreb"):
        "a chave da Wikipédia dá 4-4 (agregado 9-4 com o desempate); fica o 3-3 da RSSSF, sem 3ª fonte",
    ("1925", "1925-06-14", "Ilirija", "Bačka 1901"): "a chave da Wikipédia dá 0-3; fica o 2-3 da RSSSF, sem 3ª fonte",
    ("1925", "1925-06-14", "Jugoslavija", "Hajduk Split"):
        "a Wikipédia dá um jogo só (3-2 na prorrogação); a RSSSF dá este 2-2 e a continuação de 16/06 (3-2): ficam os "
        "dois jogos da RSSSF",
    ("1925", "1925-06-16", "Jugoslavija", "Hajduk Split"):
        "a Wikipédia dá um jogo só (3-2 na prorrogação), sem o 2-2 de 14/06",
    ("1932", "1932-10-09", "Concordia", "Viktorija Zagreb"):
        "a chave da Wikipédia dá 3-0 (agregado 6-0); fica o 7-3 da RSSSF, que traz os 10 autores dos gols; sem 3ª fonte",
    ("1945", "1945-09-03", "Srbija", "Crna Gora"):
        "a chave da Wikipédia dá 2-0; fica o 2-1 da RSSSF, que traz os 3 autores dos gols; sem 3ª fonte",
}
CHAVE_USADA: set = set()
# placar da linha da RSSSF trocado, com prova de duas fontes: (temporada, mandante e visitante como na RSSSF, placar da
# RSSSF) -> (gols, gols, observação). 1936, 1/8 de final: a RSSSF escreve "Građanski (Niš) 1-2 Građanski (Skoplje)", mas
# os autores que ela mesma dá ("[Tričković (2); Atanacković]", o Atanacković é do Građanski Skopje, que ele também
# marca na volta) e a chave da Wikipédia (2-1, agregado 2-5) dão 2-1 (conferência de 25/12/2026)
PLACAR_RSSSF: dict[tuple, tuple] = {
    ("1936", "Građanski (Niš)", "Građanski (Skoplje)", 1, 2):
        (2, 1, "placar 2-1 pela chave da Wikipédia (agregado 2-5) e pelos autores da própria RSSSF (Tričković 2; "
               "Atanacković); a linha da RSSSF dá 1-2"),
}
PLACAR_USADO: set = set()
# nome curto da RSSSF que a busca entre os clubes da temporada não resolve: (temporada, nome) -> chave
NOME_TEMPORADA: dict[tuple, str] = {("1945", "Vojvodina"): "Vojvodina (seleção)"}


# ------------------------------------------------------------------ utilidades
def _n(s: str) -> str:
    return clubes._normal(s.replace(".", ". "))


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS.index)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto dos pênaltis de 1988/89 a 1991/92)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])
        for c, gp, gc, gpt, gct in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gpt; x[5] += gct
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += pts[k - 1]
        if j["gm"] == j["gv"] and (j.get("pen") or j.get("pen_venc")):
            venc = j.get("pen_venc") or (j["m"] if j["pen"][0] > j["pen"][1] else j["v"])
            t[venc][7] += 1
    return t


def ordenar(t, ajuste, criterio, pts=None) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        return (-(gp - gc), -gp)
    return sorted(sorted(t), key=lambda c: (-p(c), *geral(c)))


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)
    return [v + e + d, v, e, d, x["gols_pro"] or 0, x["gols_contra"] or 0, p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ Wikipédia
def texto_wiki(t: str) -> str:
    w = wiki_titulo(t)
    arq = DADOS / "wikipedia" / f"{w}.wiki"
    return arq.read_text(encoding="utf-8") if w and arq.exists() else ""


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def alvo_clube(alvo: str | None, nome: str | None, t: str) -> str | None:
    """O link (seguindo o redirecionamento) -> chave; sem link, o nome."""
    if alvo:
        a = alvo.strip()
        a = a[0].upper() + a[1:]
        c = clubes.link(REDIR.get(a) or a) or clubes.link(a)
        if c:
            return c
    return clubes.esd(nome or "", t) if nome else None


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (com os pênaltis entre parênteses, de 1988/89 a 1991/92)."""
    txt = texto_wiki(t)
    txt = re.sub(r"\{\{\s*flagdeco\s*\|[^{}]*\}\}\s*", "", txt, flags=re.I)
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", txt, flags=re.I)
    txt = txt.replace("&nbsp;", " ")
    cod = {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, (alvo.strip(), (nome or alvo).strip()))
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            alvo = m.group(1) if m else cod.get(x["codigo"], (None,))[0]
            x["clube"] = alvo_clube(alvo, x["nome"], t) or f"?{x['nome']} ({alvo})"
            if x["vitorias"] is None and (x["empates"] is not None or x["derrotas"] is not None):
                x["vitorias"], x["empates"], x["derrotas"] = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
            pw = tb["params"].get(f"PKwin_{x['codigo']}")
            pl_ = tb["params"].get(f"PKloss_{x['codigo']}")
            pw = int(re.sub(r"\D", "", pw) or 0) if pw else None
            pl_ = int(re.sub(r"\D", "", pl_) or 0) if pl_ else None
            x["bonus"] = pw or 0
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
            x["ativo"] = x["vitorias"] is not None and x["gols_pro"] is not None
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", txt, flags=re.I):
        bloco = txt[mm.start():_fecha(txt, mm.start())]
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?<sup>\s*\(?\s*(\d+)\s*[–-]\s*(\d+)", bloco)}
        italico = {(a, b) for a, b in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*''", bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)", bloco))
        # notas dos jogos ("match_BUD_SAR_note=..."; "match_BUD_SLO_note=BUD_SAR" aponta para a de outro jogo)
        notas = {(a, b): limpar(v.split(chr(10))[0]) for a, b, v in
                 re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        for k, v in list(notas.items()):
            ap = tuple(v.split("_"))
            if len(ap) == 2 and ap in notas:
                notas[k] = notas[ap]
        jogos = []
        for (a, b), pl in g["jogos"].items():
            ma = alvo_clube(alvos.get(a), g["nomes"].get(a, a), t) if a in alvos else tbl_cod.get(a) or \
                alvo_clube(cod.get(a, (None,))[0], g["nomes"].get(a, a), t)
            mb = alvo_clube(alvos.get(b), g["nomes"].get(b, b), t) if b in alvos else tbl_cod.get(b) or \
                alvo_clube(cod.get(b, (None,))[0], g["nomes"].get(b, b), t)
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "italico": (a, b) in italico, "nota": notas.get((a, b))})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos})
    return {"tbs": tbs, "blocos": blocos, "texto": txt}


# ------------------------------------------------------------------ RSSSF
def texto_rs(t: str) -> str | None:
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    return rsssf_yug.texto(arq) if arq.exists() else None


def campeoes_rsssf() -> dict[str, str]:
    """joegchamp.html: "1923    Građanski (Zagreb)", "1945    Srbija    [1]", "1991/92 Crvena zvezda (Beograd)  [5]"."""
    txt = rsssf_yug.texto(DADOS / "rsssf" / "joegchamp.html")
    res = {}
    for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*(?:\[\d+\])?\s*$", txt, re.M):
        if m.group(1) in TEMPORADAS and m.group(1) not in res and not re.search(r"cancel|no champ", m.group(2)):
            res[m.group(1)] = m.group(2).strip()
    return res


CAMPEAO_NOME_RS = {"Beogradski SK (Beograd)": "OFK Beograd", "FK Sarajevo (Sarajevo)": "Sarajevo", "Srbija": "Srbija",
                   "Concordia (Zagreb)": "Concordia"}


class Nomes:
    """Os nomes da RSSSF de uma temporada -> chave: o cadastro (o nome com a cidade) e, para os nomes curtos das rodadas
    ("Radnički N", "Proleter B", "Slavija O."), os clubes da temporada cujos nomes (a chave, a cidade, os nomes das
    tabelas da Wikipédia e da RSSSF) começam pelas palavras dele, na ordem."""

    def __init__(self, t: str):
        self.t = t
        self.apelidos: dict[str, set] = defaultdict(set)   # chave -> nomes normalizados

    def add(self, chave: str, nome: str) -> None:
        self.apelidos[chave].add(_n(re.sub(r"[()]", " ", nome)))
        self.apelidos[chave].add(_n(chave))
        if chave in clubes.CLUBES:
            self.apelidos[chave].add(_n(f"{chave} {clubes.CLUBES[chave][0]}"))

    def __call__(self, nome: str, restrito: set | None = None) -> str:
        """restrito: os clubes da fase do jogo (a tabela dela), onde o nome curto é procurado primeiro."""
        k = (self.t, nome)
        if k in NOME_TEMPORADA:
            return NOME_TEMPORADA[k]
        if restrito:
            c = self._achar(nome, {c_: ns for c_, ns in self.apelidos.items() if c_ in restrito})
            if c:
                return c
        c = self._achar(nome, self.apelidos)
        if c:
            return c
        c = clubes.esd(nome, self.t)
        if c:
            return c
        raise SystemExit(f"{self.t}: nome da RSSSF sem clube: {nome!r} (candidatos: {sorted(self._cand(nome, self.apelidos))})")

    def _cand(self, nome: str, apelidos: dict) -> set:
        n = _n(re.sub(r"[()]", " ", nome))
        ws = n.split()
        cand = set()
        for c_, ns in apelidos.items():
            for alvo in ns:
                aw = alvo.split()
                k_, i_ = 0, 0
                while i_ < len(aw) and k_ < len(ws):
                    w, q = aw[i_], ws[k_]
                    if w.startswith(q):
                        k_ += 1
                    elif 1 < len(q) <= 3 and "".join(x[0] for x in aw[i_:i_ + len(q)]) == q:   # "BL" = Banja Luka
                        k_ += 1
                        i_ += len(q) - 1
                    i_ += 1
                if ws and k_ == len(ws) and aw and aw[0].startswith(ws[0]):
                    cand.add(c_)
        return cand

    def _achar(self, nome: str, apelidos: dict) -> str | None:
        n = _n(re.sub(r"[()]", " ", nome))
        c = clubes.esd(nome, self.t)
        if c in apelidos:
            return c
        exato = {c_ for c_, ns in apelidos.items() if n in ns}
        if len(exato) == 1:
            return exato.pop()
        cand = self._cand(nome, apelidos)
        return cand.pop() if len(cand) == 1 else None


# ------------------------------------------------------------------ montagem de uma temporada
def etapas_da(t: str, R: dict, W: dict, nomes_t: Nomes, pts, ocorr: list[str]) -> list[dict]:
    """As fases com tabela (RSSSF e/ou Wikipédia). Cada uma: {fase, grupo, rs (linhas com clube), tb (Wikipédia)}."""
    etapas = []
    vistos = {}
    for tb in R["tabelas"]:
        k = (tb["fase"], tb["grupo"])
        if k in vistos:   # (a RSSSF repete a tabela antes e depois dos jogos)
            continue
        linhas = [dict(x) for x in tb["linhas"]]
        for x in linhas:
            x["clube"] = clubes.esd(x["nome"], t)
        vistos[k] = {"fase": tb["fase"], "grupo": tb["grupo"], "rs": linhas, "tb": None}
        etapas.append(vistos[k])
    wtbs, vistos_w = [], []
    for tb in W["tbs"]:
        cs_ = {x["clube"] for x in tb["ativos"]}
        if not tb["ativos"]:
            continue
        if cs_ in vistos_w:   # (1986/87: a tabela de antes da anulação dos -6, "Standing before the court annulled...")
            ocorr.append("a 2ª tabela da Wikipédia com os mesmos clubes fica fora (a de antes da anulação da punição); vale a "
                         "1ª, a oficial")
            continue
        vistos_w.append(cs_)
        wtbs.append(tb)
    for tb in wtbs:
        cs = {x["clube"] for x in tb["ativos"]}
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da tabela da Wikipédia sem cadastro: {x['clube'][1:]}")
        alvo = None
        for e in etapas:
            if e["tb"] is None and len(e["rs"]) == len(tb["ativos"]):
                f_ = []
                ok = casar_tabela.casar(e["rs"], tb["ativos"], lambda n: {clubes.esd(n, t)} - {None},
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
                if ok:
                    e["rs"], e["tb"] = ok, tb
                    alvo = e
                    break
        if alvo is None:
            # a tabela da Wikipédia sem a da RSSSF (1987/88 a 1991/92; e a RSSSF que não casou): a fase da liga
            fase = "Liga" if ano_inicio(t) >= 1946 else "Fase final"
            par = next((e for e in etapas if e["tb"] is None and e["fase"] == fase and
                        len(e["rs"]) == len(tb["ativos"])), None)
            if par:
                ocorr.append(f"tabela da RSSSF ({par['fase']}{' · ' + par['grupo'] if par['grupo'] else ''}) sem casar com a da "
                             f"Wikipédia pelo nome nem pelos números (não conferida uma com a outra)")
                par["tb"] = tb
            else:
                etapas.append({"fase": fase, "grupo": None, "rs": [], "tb": tb})
    for e in etapas:
        for x in e["rs"]:
            if x["clube"] is None:
                raise SystemExit(f"{t}: clube da tabela da RSSSF sem cadastro: {x['nome']!r}")
            nomes_t.add(x["clube"], x["nome"])
        for x in (e["tb"] or {}).get("ativos", []):
            nomes_t.add(x["clube"], x["nome"])
        e["clubes"] = {x["clube"] for x in e["rs"]} | {x["clube"] for x in (e["tb"] or {}).get("ativos", [])}
    return etapas


def jogos_rs(t: str, R: dict, nomes_t: Nomes, etapas: list[dict], ocorr: list[str]) -> list[dict]:
    js = []
    for r in R["jogos"]:
        restrito = set().union(*[e["clubes"] for e in etapas if e["fase"] == (r["fase"] or "Liga")
                                 and (r["grupo"] is None or e["grupo"] in (None, r["grupo"]))]) or None
        j = {"m": nomes_t(r["a"], restrito), "v": nomes_t(r["b"], restrito), "nm": r["a"], "nv": r["b"], "gm": r["gm"], "gv": r["gv"],
             "fase": r["fase"] or "Liga", "grupo": r["grupo"], "rodada": r["rodada"], "data": r["data"], "perna": r["perna"],
             "especial": r["especial"], "replay": r["replay"], "fonte": "RSSSF", "pen": None, "campo": None, "obs": [],
             "autores": r["autores"] if r["autores"] and r["especial"] is None else None, "nota": r["nota"]}
        if r["nota"]:
            j["obs"].append(f"RSSSF: {r['nota']}")
        k_pl = (t, r["a"], r["b"], r["gm"], r["gv"])
        if k_pl in PLACAR_RSSSF:
            j["gm"], j["gv"], motivo = PLACAR_RSSSF[k_pl]
            j["obs"].append(motivo)
            PLACAR_USADO.add(k_pl)
            ocorr.append(f"{r['a']} x {r['b']}: {motivo}")
        if r["especial"] == "awd":
            j["obs"].append("resultado dado fora de campo (RSSSF: \"awd\")")
        # o grupo pela tabela que tem os dois clubes (1952: os jogos dos grupos A e B vêm juntos, rodada a rodada)
        da_fase = [e for e in etapas if e["fase"] == j["fase"]]
        dono = [e for e in da_fase if {j["m"], j["v"]} <= e["clubes"]]
        if len(dono) == 1:
            j["grupo"] = dono[0]["grupo"]
        elif not da_fase:   # (fase sem tabela, como a qualificação adicional de 1934/35: sem grupo)
            j["grupo"] = None
        js.append(j)
    # o ano das datas de julho (a RSSSF dá só o dia e o mês; o leitor põe julho no ano do início): na temporada que começa
    # em agosto, julho é o fim dela (1946/47, 1966/67, 1968/69, 1975/76); na que começa em julho, o fim só na 2ª metade
    if "/" in t and js:
        d0 = next((j["data"] for j in js if j["data"]), None)
        rmax = max((j["rodada"] or 0) for j in js)
        n_mudou = 0
        for i_, j in enumerate(js):
            if not (j["data"] and j["data"][5:7] == "07" and j["data"][:4] == str(ano_inicio(t))):
                continue
            if d0[5:7] >= "08":
                fim = j["data"] < d0
            else:
                fim = (j["rodada"] > rmax / 2) if j["rodada"] else i_ > len(js) / 2
            if fim:
                j["data"] = f"{ano_inicio(t) + 1}{j['data'][4:]}"
                n_mudou += 1
        if n_mudou:
            ocorr.append(f"{n_mudou} jogos de julho no fim da temporada: o ano da data é o do fim (a RSSSF só dá o dia e o mês)")
    for r in R["anulados"]:
        ocorr.append(f"{r['a']} {r['gm']}-{r['gv']} {r['b']} ({r['data']}): anulado e jogado de novo (RSSSF: \"{r['nota']}\"); "
                     f"fica o novo jogo")
        for j in js:   # a observação no jogo que valeu
            if {j["nm"], j["nv"]} == {r["a"], r["b"]} and j["fase"] == r["fase"] and j["data"] and r["data"] and j["data"] > r["data"]:
                j["obs"].append(f"o jogo de {r['data']} ({r['gm']}-{r['gv']}) foi anulado e este é o novo jogo (RSSSF)")
                break
    for x in R["sorteios"]:
        ocorr.append(f"{x['fase'] or ''}: {x['a']} x {x['b']} sem jogo (RSSSF: \"{x['tipo']}\""
                     + (f", {x['nota']}" if x["nota"] else "") + ")")
    for x in [x for x in R["byes"] if x["fase"] in MATA or x["fase"] is None or x["fase"].startswith("Qualifica")]:
        ocorr.append(f"{(x['fase'] or '').lower()}: {x['a']} passou sem jogo (bye)")
    return js


def dist(jogos: list[dict], pubs: list[dict], pts, cs=None) -> int:
    c_ = calcular(jogos, pts)
    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in (cs or p_) if c in p_ for q in range(6))


def conferir_matriz(t: str, e: dict, W: dict, pts, ocorr: list[str]) -> None:
    """A matriz da Wikipédia da fase contra os jogos da RSSSF: o mesmo par; placar diferente, fica o da matriz só quando
    fecha melhor com as tabelas (e as trocas só ficam se melhoram a fase inteira: a trava do isr-1). Jogos que só a
    matriz tem entram sem data quando faltam jogos na fase."""
    if not e.get("tb"):
        return
    cs = e["clubes"]
    mz = [w for b in W["blocos"] if b["clubes"] <= cs and len(b["clubes"]) >= len(cs) - 1 for w in b["jogos"]]
    if not mz:
        if e["jogos"]:
            ocorr.append(f"fase {rot(e)}: sem a matriz da Wikipédia (conferida só pelas tabelas)")
        return
    pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
    if e["rs"]:
        pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})
    d0 = dist(e["jogos"], pubs, pts)
    foto = [(j, (j["gm"], j["gv"], list(j["obs"]), j.get("fonte"))) for j in e["jogos"]]
    n0 = len(ocorr)
    por_par = defaultdict(list)
    for w in mz:
        por_par[(w["m"], w["v"])].append(w)
    usados = set()
    difs = []
    for j in e["jogos"]:
        ws = [w for w in por_par.get((j["m"], j["v"]), []) if id(w) not in usados]
        igual = next((w for w in ws if (w["gm"], w["gv"]) == (j["gm"], j["gv"])), None)
        if igual:
            usados.add(id(igual))
            j["fonte"] = "RSSSF + Wikipédia (matriz)"
            if igual["pen"]:
                j["pen"] = igual["pen"]
            continue
        if ws:
            difs.append((j, ws))
    trocas = []
    for j, ws in difs:
        ws = [w for w in ws if id(w) not in usados]
        if len(ws) != 1 or j["especial"]:
            if ws:
                usados.add(id(ws[0]))
                ocorr.append(f"placar diferente na matriz da Wikipédia — {j['m']} x {j['v']} ({j['data']}): RSSSF {j['gm']}-{j['gv']}, "
                             f"matriz {ws[0]['gm']}-{ws[0]['gv']} (fica a RSSSF)")
            continue
        w = ws[0]
        usados.add(id(w))
        antes = dist(e["jogos"], pubs, pts, (j["m"], j["v"]))
        velho = (j["gm"], j["gv"])
        j["gm"], j["gv"] = w["gm"], w["gv"]
        if dist(e["jogos"], pubs, pts, (j["m"], j["v"])) < antes:
            j["obs"].append(f"placar da matriz da Wikipédia, que fecha com as tabelas; a RSSSF dá {velho[0]}-{velho[1]}")
            j["fonte"] = "RSSSF + Wikipédia (matriz)"
            j["autores"] = None   # (os autores da RSSSF são do placar dela)
            trocas.append(f"{j['m']} x {j['v']} ({j['data']}): fica {w['gm']}-{w['gv']} (matriz da Wikipédia), que fecha com as "
                          f"tabelas; a RSSSF dá {velho[0]}-{velho[1]}")
        else:
            j["gm"], j["gv"] = velho
            ocorr.append(f"placar diferente na matriz da Wikipédia — {j['m']} x {j['v']} ({j['data']}): RSSSF {velho[0]}-{velho[1]}, "
                         f"matriz {w['gm']}-{w['gv']} (fica a RSSSF, que fecha melhor com as tabelas)")
    ocorr.extend(trocas)
    # jogos que só a matriz tem (quando a fase tem menos jogos que as tabelas contam)
    n_esp = sum(pub_wiki(x, pts)[0] for x in e["tb"]["ativos"]) // 2
    sobra = [w for w in mz if id(w) not in usados]
    if sobra and len(e["jogos"]) < n_esp:
        for w in sobra[:n_esp - len(e["jogos"])]:
            inv = next((j for j in e["jogos"] if (j["m"], j["v"]) == (w["v"], w["m"]) and
                        sum(1 for k in e["jogos"] if (k["m"], k["v"]) == (w["v"], w["m"])) > 1), None)
            j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "fase": e["fase"],
                 "grupo": e["grupo"], "rodada": None, "data": None, "perna": None, "especial": None, "replay": False,
                 "fonte": "Wikipédia (matriz)", "pen": w["pen"], "campo": None, "autores": None, "nota": None,
                 "obs": ["jogo que a RSSSF não tem: placar da matriz da Wikipédia, sem data"]}
            e["jogos"].append(j)
            ocorr.append(f"{w['m']} x {w['v']}: a RSSSF não tem o jogo; entra {w['gm']}-{w['gv']} pela matriz da Wikipédia, sem "
                         f"data" + (f" (a RSSSF tem o par {inv['m']} x {inv['v']} duas vezes)" if inv else ""))
    elif sobra:
        for w in sobra[:10]:
            ocorr.append(f"jogo da matriz da Wikipédia sem par na RSSSF (a fase já tem os {n_esp} jogos): {w['m']} {w['gm']}-{w['gv']} "
                         f"{w['v']}")
    if trocas and dist(e["jogos"], pubs, pts) >= d0:   # a trava: as trocas não melhoram a fase inteira
        for j, (gm, gv, obs, fonte) in foto:
            j["gm"], j["gv"], j["obs"], j["fonte"] = gm, gv, obs, fonte
        for x in trocas:
            ocorr.remove(x)
        ocorr.append("as trocas pela matriz da Wikipédia não melhoram a conferência da fase inteira: ficam os placares da RSSSF")
    e["mz_usada"] = True


def rot(e: dict) -> str:
    return e["fase"] + (f" · {e['grupo']}" if e["grupo"] else "")


def resolver_abandonados(t: str, e: dict, pts, ocorr: list[str]) -> None:
    """Jogo abandonado (RSSSF "abd", "abandoned at 1-0 in 89'"): vale o placar da hora quando as tabelas o contam assim;
    senão fica sem placar (n/p)."""
    for j in [j for j in e["jogos"] if j["especial"] == "abd"]:
        if not e.get("tb") and not e.get("rs"):
            continue
        pubs = ([{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}] if e.get("tb") else []) + \
               ([{x["clube"]: pub_rs(x)[:6] for x in e["rs"]}] if e.get("rs") else [])
        com = dist(e["jogos"], pubs, pts, (j["m"], j["v"]))
        g = (j["gm"], j["gv"])
        j["gm"] = j["gv"] = None
        sem = dist(e["jogos"], pubs, pts, (j["m"], j["v"]))
        if com <= sem:
            j["gm"], j["gv"] = g
            j["especial"] = None
            j["obs"].append(f"abandonado com {g[0]}-{g[1]}; o placar da hora ficou (as tabelas contam o jogo assim)")
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): abandonado com {g[0]}-{g[1]}; as tabelas contam esse placar")
        else:
            j["especial"] = "n/p"
            j["obs"].append(f"abandonado com {g[0]}-{g[1]}; fora das tabelas (sem placar)")
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): abandonado com {g[0]}-{g[1]} e fora das tabelas: fica sem placar")


def liga_matriz(t: str, W: dict, etapas: list[dict], pts, ocorr: list[str]) -> list[dict]:
    """1987/88 a 1991/92: os jogos da matriz da Wikipédia (sem datas). O placar em itálico de 1991/92 é o W.O. dado
    depois da saída dos bósnios; a célula "–" é o jogo anulado (não entra)."""
    e = next(e for e in etapas if e.get("tb"))
    js = []
    for b in W["blocos"]:
        if not b["clubes"] <= e["clubes"]:
            ocorr.append(f"matriz da Wikipédia com outros clubes, fora do pacote: {sorted(b['clubes'] - e['clubes'])}")
            continue
        for w in b["jogos"]:
            j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "fase": e["fase"],
                 "grupo": None, "rodada": None, "data": None, "perna": None, "especial": None, "replay": False,
                 "fonte": "Wikipédia (matriz)", "pen": w["pen"], "campo": None, "autores": None, "nota": None, "obs": []}
            if w["nota"]:
                j["obs"].append(f"nota da matriz da Wikipédia: {w['nota']}")
            if w["italico"] or re.search(r"(?i)annull|void", w["nota"] or ""):
                # (1991/92: os jogos do Željezničar no 2º turno, anulados; em itálico na matriz)
                j["obs"].insert(0, f"jogo anulado ({w['gm']}-{w['gv']} em campo); fora das tabelas")
                j["gm"] = j["gv"] = None
                j["especial"] = "n/p"
            elif re.search(r"(?i)award", w["nota"] or ""):
                j["especial"] = "awd"
            js.append(j)
    anul = sum(1 for j in js if j["especial"] == "n/p")
    if anul:
        ocorr.append(f"{anul} jogos anulados pela matriz da Wikipédia (em itálico; n/p, sem placar, o de campo na observação)")
    if t in PENALTIS:
        atribuir_penaltis(t, e, js, ocorr)
    return js


def atribuir_penaltis(t: str, e: dict, js: list[dict], ocorr: list[str]) -> None:
    """O empate sem os pênaltis na matriz: o vencedor pela contagem da tabela da Wikipédia (PKwin e PKloss), quando só um
    dos dois ainda tem disputa vencida a dar e o outro, perdida."""
    pk = {x["clube"]: x["pk"] or (0, 0) for x in e["tb"]["ativos"]}
    win = {c: (v[0] or 0) for c, v in pk.items()}
    loss = {c: (v[1] or 0) for c, v in pk.items()}
    for j in js:
        if j["gm"] is not None and j["gm"] == j["gv"] and j["pen"]:
            venc, perd = (j["m"], j["v"]) if j["pen"][0] > j["pen"][1] else (j["v"], j["m"])
            win[venc] = win.get(venc, 0) - 1
            loss[perd] = loss.get(perd, 0) - 1
    # o vencedor dos pênaltis da matriz que a tabela desmente: o que já tem disputa vencida a mais contra o que tem a menos
    for j in js:
        if not (j["gm"] is not None and j["gm"] == j["gv"] and j["pen"]):
            continue
        venc, perd = (j["m"], j["v"]) if j["pen"][0] > j["pen"][1] else (j["v"], j["m"])
        if win.get(venc, 0) < 0 and win.get(perd, 0) > 0 and loss.get(perd, 0) < 0 and loss.get(venc, 0) > 0:
            j["pen_venc"] = perd
            j["obs"].append(f"pênaltis {j['pen'][0]}-{j['pen'][1]} na matriz da Wikipédia, mas a contagem de disputas da tabela "
                            f"dela (e da RSSSF) dá a vitória ao {perd}: fica o {perd}")
            ocorr.append(f"{j['m']} x {j['v']}: a matriz dá os pênaltis ao {venc} ({j['pen'][0]}-{j['pen'][1]}), mas as tabelas "
                         f"dão a disputa ao {perd}: fica o {perd}")
            win[venc] += 1; loss[perd] += 1; win[perd] -= 1; loss[venc] -= 1
    sem = [j for j in js if j["gm"] is not None and j["gm"] == j["gv"] and not j["pen"]]
    mudou = True
    while mudou:
        mudou = False
        for j in list(sem):
            a_, b_ = j["m"], j["v"]
            pa = win.get(a_, 0) > 0 and loss.get(b_, 0) > 0
            pb = win.get(b_, 0) > 0 and loss.get(a_, 0) > 0
            if pa == pb:
                continue
            venc, perd = (a_, b_) if pa else (b_, a_)
            j["pen_venc"] = venc
            j["obs"].append(f"empate; {venc} venceu nos pênaltis (pela contagem de disputas vencidas e perdidas da tabela da "
                            f"Wikipédia; o placar dos pênaltis não está nas fontes)")
            win[venc] -= 1
            loss[perd] -= 1
            sem.remove(j)
            mudou = True
    n_ok = sum(1 for j in js if j.get("pen_venc"))
    if n_ok or sem:
        ocorr.append(f"{n_ok + len(sem)} empates sem os pênaltis na matriz da Wikipédia: {n_ok} com o vencedor pela contagem "
                     f"da tabela" + (f", {len(sem)} sem decidir (ex.: {sem[0]['m']} x {sem[0]['v']})" if sem else ""))


def datas_1992(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """joeg92.html: "(22- 9-91) Partizan Beograd      - Crvenz Zvezda Beograd   2-2 (3-4 pen)": a data, pelo par e pelo
    placar (só os jogos da Crvena zvezda e do Partizan, e nem todos com a data)."""
    txt = texto_rs(t)
    if not txt:
        return
    n = 0
    vistos = Nomes(t)
    for j in jogos:
        vistos.add(j["m"], j["nm"])
        vistos.add(j["v"], j["nv"])
    for m in re.finditer(r"^\((\s*\d+)-\s*(\d+)-(\d+)\)\s+(\S.*?\S)\s+-\s+(\S.*?\S)\s+(\d+)-(\d+)", txt, re.M):
        d, mes, a = int(m.group(1)), int(m.group(2)), int(m.group(3))
        nm = m.group(4).replace("Crvenz", "Crvena")
        nv = m.group(5).replace("Crvenz", "Crvena")
        cm, cv = vistos(nm), vistos(nv)
        cand = [j for j in jogos if (j["m"], j["v"], j["gm"], j["gv"]) == (cm, cv, int(m.group(6)), int(m.group(7)))]
        if len(cand) == 1 and not cand[0]["data"]:
            cand[0]["data"] = f"19{a:02d}-{mes:02d}-{d:02d}"
            cand[0]["fonte"] = "Wikipédia (matriz) + RSSSF"
            n += 1
    ocorr.append(f"{n} datas pelos resultados parciais da RSSSF (joeg92.html: só jogos da Crvena zvezda e do Partizan)")


def montar(t: str, ocorr: list[str], nomes: dict, tab: dict, camp_rs: dict, seguinte: dict) -> tuple:
    pts = pontos(t)
    W = ler_wiki(t)
    txt = texto_rs(t)
    R = rsssf_yug.ler(txt, t) if txt and t not in SO_MATRIZ else {"jogos": [], "tabelas": [], "byes": [], "sorteios": [],
                                                                      "anulados": [], "fora": [], "sem_ler": []}
    if t in SO_MATRIZ:   # a tabela final da RSSSF (joeghist.html), para conferir
        R["tabelas"] = rsssf_tabelas_finais(txt, t)
    nomes_t = Nomes(t)
    etapas = etapas_da(t, R, W, nomes_t, pts, ocorr)
    if t in SO_MATRIZ:
        jogos = liga_matriz(t, W, etapas, pts, ocorr)
    else:
        if not etapas:   # mata-mata: os nomes da RSSSF pelo cadastro
            pass
        jogos = jogos_rs(t, R, nomes_t, etapas, ocorr)
    for s in R["sem_ler"]:
        ocorr.append(f"linha da RSSSF que o leitor não entendeu: {s!r}")
    for e in etapas:
        e["jogos"] = [j for j in jogos if j["fase"] == e["fase"] and (j["grupo"] == e["grupo"] or e["grupo"] is None)
                      and {j["m"], j["v"]} <= e["clubes"]]
    # matriz da Wikipédia (só nas fases com a tabela dela)
    for e in etapas:
        if t not in SO_MATRIZ:
            n_antes = len(e["jogos"])
            conferir_matriz(t, e, W, pts, ocorr[t] if isinstance(ocorr, dict) else ocorr)
            for j in e["jogos"][n_antes:]:
                jogos.append(j)
        resolver_abandonados(t, e, pts, ocorr)
    if t == "1991/92":
        datas_1992(t, jogos, ocorr)
    return pts, W, R, etapas, jogos


def rsssf_tabelas_finais(txt: str, t: str) -> list[dict]:
    """1987/88 a 1991/92: a tabela final do joeghist.html da RSSSF (as páginas de 1987/88 e 1988/89 não existem): "1.
    C.Zvezda Beograd 34 17 11 6 66 39 45"; desde 1988/89 com os pênaltis entre parênteses: "18 6 (5) 10" (6 empates, 5
    vencidos nos pênaltis) e, em 1991/92, "23 4 (1) 5" (4 vencidos e 1 perdido): o que fecha com os pontos."""
    hist = rsssf_yug.texto(DADOS / "rsssf" / "joeghist.html")
    ks = [m.start() for m in re.finditer(rf"(?m)^{re.escape(t)} \S", hist)]
    if not ks:
        return []
    linhas = []
    for l in hist[ks[-1]:].split("\n")[1:]:
        m = re.match(r"^\s*(\d+)\.\s*(\S.*?)(?:\s*\((-\d+)\))?\s+(\d+)\s+(\d+)\s+(\d+)(?:\s*\((\d+)\))?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", l)
        if m:
            pos, nome, aj, j, v, e1, e2, d, gp, gc, p = m.groups()
            v, e1, p = int(v), int(e1), int(p)
            e = e1
            if e2 is not None and 2 * v + e1 + (int(aj) if aj else 0) == p:   # 1991/92: vencidos (perdidos)
                e = e1 + int(e2)
            linhas.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": v, "empates": e,
                           "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": p,
                           "ajuste": int(aj) if aj else 0, "resto": l[m.end():].strip()})
        elif linhas and l.strip():
            break
    return [{"fase": "Liga", "grupo": None, "linhas": linhas}] if linhas else []


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel = []
    clubes_de: dict[str, set] = {}
    montados = {}
    for t in TEMPORADAS:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        montados[t] = montar(t, ocorr[t], nomes, tab, camp_rs, {})
        clubes_de[t] = {c for e in montados[t][3] for c in e["clubes"]} | {c for j in montados[t][4] for c in (j["m"], j["v"])}
    # a temporada seguinte da última (1991/92): a 1ª do srb-1 (1992/93)
    seg_srb = set()
    if SRB_SEGUINTE.exists():
        import csv
        with open(SRB_SEGUINTE, encoding="utf-8") as f:
            seg_srb = {x["clube"] for x in csv.DictReader(f) if x["temporada"] == "1992/93"}
    for t in TEMPORADAS:
        pts, W, R, etapas, jogos = montados[t]
        linhas_rel.append(fechar(t, pts, W, R, etapas, jogos, ocorr[t], nomes, tab, camp_rs, clubes_de, seg_srb))
    # D-03 (item 6 do parecer da revisão de 26/12/2026; epocas.py): os nomes de época pelos nomes que a Wikipédia (as
    # tabelas e a matriz) e, sem ela, a RSSSF dão ao clube em cada temporada; o EPOCAS estava vazio. Na temporada com mais
    # de um nome na mesma fonte, vale o 1º na ordem alfabética (a escolha é fixa entre uma rodada e outra)
    nome_tabela = defaultdict(dict)
    for c_, por_nome in nomes.items():
        for fonte_ in ("wikipedia", "rsssf"):
            for k_, ts_ in sorted(por_nome.items()):
                if k_.startswith(fonte_ + ":"):
                    for t_ in ts_:
                        nome_tabela[c_].setdefault(t_, k_.split(":", 1)[1])
    _ordem_t = {t_: i_ for i_, t_ in enumerate(TEMPORADAS)}
    EPOCAS.update(epocas.epocas(dict(nome_tabela), exibicao=clubes.exibicao,
                                cidades=lambda c_: [clubes.CLUBES[c_][0]] if c_ in clubes.CLUBES else [],
                                ordem=lambda t_: _ordem_t.get(t_, len(_ordem_t)), ignorar=EPOCAS_IGNORAR))
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = PAISES
    tab["artilheiros"] = artilheiros(ocorr, tab)
    faltou = (set(CHAVE_WIKI) - CHAVE_USADA) | (set(PLACAR_RSSSF) - PLACAR_USADO)
    if faltou:
        raise SystemExit(f"CHAVE_WIKI sem o jogo no pacote: {sorted(faltou)}")
    for k_ in sorted(CHAVE_WIKI):   # a conferência com as chaves da Wikipédia, na temporada do relatório
        ocorr[k_[0]].append(f"placar diferente na chave da Wikipédia — {k_[2]} x {k_[3]} ({k_[1]}): {CHAVE_WIKI[k_]}")
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab)


PROXIMA_LIGA = {t: LIGA[i + 1] for i, t in enumerate(LIGA[:-1])}
PROXIMA_LIGA.update({"1936/37": "1937/38", "1937/38": "1938/39", "1938/39": "1939/40"})


def fechar(t, pts, W, R, etapas, jogos, ocorr, nomes, tab, camp_rs, clubes_de, seg_srb) -> tuple:
    """Conferência das tabelas, classificação final, partidas, gols, fases e a edição."""
    conferidas = divergentes = 0
    publicados = {}
    crit = criterio_de(t)
    for e in etapas:
        e.setdefault("jogos", [])
        calc = calcular(e["jogos"], pts)
        fontes = []
        if e.get("tb"):
            fontes.append(("Wikipédia", url_wiki(t), e["tb"]["ativos"], lambda x: pub_wiki(x, pts)))
        if e["rs"]:
            fontes.append(("RSSSF", "https://www.rsssf.org/tablesj/joeghist.html" if t in SO_MATRIZ else rsssf_url(t), e["rs"], pub_rs))
        erros = {}
        for fonte, url, linhas, f_pub in fontes:
            erro = []
            for x in linhas:
                c = calc.get(x["clube"])
                pub = f_pub(x)
                aj = (x.get("ajuste") or 0) + (x.get("bonus") or 0 if fonte == "Wikipédia" else 0)
                meu = (c[:6] + [c[6] + c[7] + (x.get("ajuste") or 0)]) if c else None
                if fonte == "Wikipédia":
                    meu = (c[:6] + [c[6] + c[7] + (x.get("ajuste") or 0)]) if c else None
                if pub != meu:
                    erro.append((x["clube"], pub, meu))
                tab["tabelas_publicadas"].append({
                    "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                    "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1], "empates": pub[2],
                    "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5], "pontos": pub[6], "fonte": url})
                nomes[x["clube"]][f"{'wikipedia' if fonte == 'Wikipédia' else 'rsssf'}:{x['nome']}"].add(t)
            erros[fonte] = erro
            if not e["jogos"]:
                continue
            if erro:
                divergentes += 1
            else:
                conferidas += 1
        for fonte, erro in erros.items():
            outra = [f_ for f_ in erros if f_ != fonte]
            for c, pub, meu in erro[:8]:
                fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                ocorr.append(f"tabela ({rot(e)}) da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                             + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
        # os números publicados quando os jogos não fecham e as duas tabelas concordam (ou só há uma)
        linhas_pub = e["tb"]["ativos"] if e.get("tb") else e["rs"]
        for x in linhas_pub:
            pub = pub_wiki(x, pts)[:6] if e.get("tb") else pub_rs(x)[:6]
            y = next((y for y in e["rs"] if y["clube"] == x["clube"]), None) if e.get("tb") else None
            c_ = calc.get(x["clube"])
            if e["jogos"] and (y is None or pub_rs(y)[:6] == pub) and (c_ is None or c_[:6] != pub):
                publicados[(e["fase"], e["grupo"], x["clube"])] = pub
        n_esp = sum((pub_wiki(x, pts) if e.get("tb") else pub_rs(x))[0] for x in linhas_pub) // 2
        n_j = sum(1 for j in e["jogos"] if j["especial"] != "n/p" and j["gm"] is not None)
        if e["jogos"] and n_j != n_esp:
            ocorr.append(f"{n_j} jogos na fase {rot(e)} para {len(linhas_pub)} clubes (as tabelas contam {n_esp})")
        # critério: o que reproduz a ordem publicada
        ordem_tb = [x["clube"] for x in linhas_pub]
        aj = {x["clube"]: x.get("ajuste") or 0 for x in linhas_pub}
        if e["jogos"]:
            calc_tb = {c: calc[c] for c in ordem_tb}
            tent = {cr: ordenar(calc_tb, aj, cr) for cr in ("media", "saldo")}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            e["criterio"] = crit if crit in ok else (ok[0] if ok else crit)
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[crit]) if c != d]
                ocorr.append(f"o critério calculado não reproduz a ordem publicada ({rot(e)}): {len(d_)} posições (ex.: {d_[:2]})")
        else:
            e["criterio"] = crit
    if publicados:
        ocorr.append(f"os jogos não fecham com as tabelas publicadas em {len(publicados)} linhas: a classificação final fica "
                     f"com os números publicados (observação na linha)")

    # ---- classificação final (D-02 e D-74 A)
    com_tabela = [e for e in etapas if e["jogos"] or e.get("tb")]
    final = max(com_tabela, key=lambda e: (ORDEM_FASES.get(e["fase"], 0), len(e["clubes"])), default=None)
    mata = [j for j in jogos if j["fase"] in MATA]
    ultima_mata = bool(mata) and (final is None or ORDEM_FASES[max((j["fase"] for j in mata), key=ORDEM_FASES.get)]
                                  > ORDEM_FASES[final["fase"]])
    campeao_rs = camp_rs.get(t)
    campeao_lista = CAMPEAO_NOME_RS.get(campeao_rs) or (clubes.esd(campeao_rs, t) if campeao_rs else None)
    ordem, numeros, obs_linha, fonte_ordem = [], {}, defaultdict(list), ""
    ajuste_final: dict[str, int] = {}
    oficial_pts: dict[str, int] = {}
    if not ultima_mata and final is not None:
        # liga, ou fases com a fase final em pontos: a ordem da tabela publicada da fase final; os pontos com o ajuste
        grupos_finais = [e for e in etapas if e["fase"] == final["fase"]]
        grupos_finais.sort(key=lambda e: min(x["posicao"] for x in (e["tb"]["ativos"] if e.get("tb") else e["rs"])))
        for e in grupos_finais:
            lin = e["tb"]["ativos"] if e.get("tb") else e["rs"]
            calc = calcular(e["jogos"], pts)
            ord_e = [x["clube"] for x in lin]
            if t in SEM_PUNICAO:
                ord_e = ordenar({c: calc[c] for c in ord_e}, {}, e["criterio"])
            for x in lin:
                c = x["clube"]
                numeros[c] = calc[c] if c in calc else [0] * 8
                ajuste_final[c] = 0 if t in SEM_PUNICAO else (x.get("ajuste") or 0)
                if t in PENALTIS and e.get("tb"):   # os pontos oficiais (o ponto dos pênaltis pela tabela)
                    oficial_pts[c] = pub_wiki(x, pts)[6]
                if (e["fase"], e["grupo"], c) in publicados:
                    q = publicados[(e["fase"], e["grupo"], c)]
                    jj = calc.get(c, [0] * 8)
                    obs_linha[c].append(f"números da tabela publicada; os jogos somam {jj[0]} jogos, {jj[1]}-{jj[2]}-{jj[3]} e "
                                        f"{jj[4]}-{jj[5]} gols")
                    bonus = x.get("bonus", 0) if e.get("tb") else 0
                    numeros[c] = q + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], bonus]
                if e.get("tb") and (x["nota"] or x["hth"]) and t not in SEM_PUNICAO:
                    try:
                        n_ = notas_wiki.traduzir(x["nota"] or x["hth"])
                        if n_:
                            obs_linha[c].append(n_)
                    except KeyError as k:
                        ocorr.append(f"nota da tabela sem tradução: {k}")
            ordem += ord_e
        fonte_ordem = ("Wikipédia (ordem oficial)" if final.get("tb") else "RSSSF (ordem da tabela)")
        if len(etapas) > 1 or any(j["fase"] != final["fase"] for j in jogos):
            fonte_ordem += "; os eliminados antes, pela fase alcançada (D-02), com os números dessa fase (D-74 A)"
    # os eliminados antes da fase final (ou todos, no mata-mata): pela fase alcançada, depois pelos pontos
    resto = sorted(({c for j in jogos for c in (j["m"], j["v"])} | {c for e in etapas for c in e["clubes"]}) - set(ordem))
    if resto:
        prof = defaultdict(lambda: -1)
        for j in jogos:
            for c in (j["m"], j["v"]):
                prof[c] = max(prof[c], ORDEM_FASES.get(j["fase"], 0))
        for e in etapas:
            for c in e["clubes"]:
                prof[c] = max(prof[c], ORDEM_FASES.get(e["fase"], 0))
        if ultima_mata:
            calc_all = calcular(jogos, pts)
            finais = [j for j in jogos if j["fase"] == "Final" and j["gm"] is not None]
            finalistas = {c for j in finais for c in (j["m"], j["v"])}
            campeao_ = campeao_lista if campeao_lista in finalistas else None
            if campeao_ is None:
                raise SystemExit(f"{t}: o campeão da lista da RSSSF ({campeao_rs}) não está na final lida ({sorted(finalistas)})")
            vice_ = next(iter(finalistas - {campeao_}))
            for c in resto:
                numeros[c] = calc_all[c]
            pos_grupo = {x["clube"]: x["posicao"] for e in etapas for x in e["rs"]}
            ordem += sorted(resto, key=lambda c: (c != campeao_, c != vice_, -prof[c], -calc_all[c][6],
                                                   -(calc_all[c][4] - calc_all[c][5]), -calc_all[c][4], pos_grupo.get(c, 99), c))
            fonte_ordem = "RSSSF (mata-mata: o campeão, o vice, depois a fase alcançada e a campanha; D-02)"
        else:
            # D-74 A: os números da fase em que o clube caiu (o grupo; a qualificação)
            def numeros_de(c):
                fs = [e for e in etapas if c in e["clubes"] and e["jogos"]]
                if fs:
                    e = max(fs, key=lambda e: ORDEM_FASES.get(e["fase"], 0))
                    return calcular(e["jogos"], pts)[c], e
                js_ = [j for j in jogos if c in (j["m"], j["v"])]
                return calcular(js_, pts)[c], None
            info = {c: numeros_de(c) for c in resto}
            pos_e = {(e["fase"], e["grupo"], x["clube"]): x["posicao"] for e in etapas for x in e["rs"]}
            for c in resto:
                numeros[c] = info[c][0]
                e_ = info[c][1]
                obs_linha[c].append(f"eliminado na fase {rot(e_) if e_ else (max((j['fase'] for j in jogos if c in (j['m'], j['v'])), key=ORDEM_FASES.get))}"
                                    f"; os números são os dela")
            def chave_resto(c):
                e_ = info[c][1]
                pos_ = pos_e.get((e_["fase"], e_["grupo"], c), 99) if e_ else 99
                q = info[c][0]
                return (-prof[c], pos_, -(q[6] + q[7]), -(q[4] - q[5]), -q[4], c)
            ordem += sorted(resto, key=chave_resto)
    # ---- campeão, rebaixados
    campeao = ordem[0] if ordem else None
    if t in CAMPEAO_OFICIAL:
        c_of, motivo = CAMPEAO_OFICIAL[t]
        if campeao != c_of:
            raise SystemExit(f"{t}: o 1º da classificação ({campeao}) não é o campeão oficial ({c_of})")
        ocorr.append(f"campeão oficial: {c_of} ({motivo})")
    if campeao_lista != campeao:
        ocorr.append(f"campeão diferente na lista de campeões da RSSSF: {campeao_rs} (classificação: {campeao})")
    rebaixados = set()
    prox = PROXIMA_LIGA.get(t)
    da_liga = set(ordem) if ano_inicio(t) >= 1946 or t in PROXIMA_LIGA else set()
    if t == "1991/92":
        seguinte = seg_srb
    else:
        seguinte = clubes_de.get(prox) if prox else None
    if seguinte:
        for c in ordem:
            if c in da_liga and c not in seguinte:
                if (t, c) in NAO_REBAIXADOS:
                    ocorr.append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    obs_linha[c].append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
                else:
                    rebaixados.add(c)
    elif t == "1939/40":   # a última antes da guerra: a marca "Relegated" da RSSSF
        rebaixados = {x["clube"] for e in etapas for x in e["rs"] if re.search(r"(?i)\brelegated\b", x.get("resto", ""))}
    marca = {x["clube"] for e in etapas for x in e["rs"] if re.search(r"(?i)^relegated\b|\s{2,}relegated\b", " " + x.get("resto", ""))}
    marca |= {x["clube"] for e in etapas if e.get("tb") for x in e["tb"]["ativos"]
              if {s.strip() for s in (x["status"] or "").split(",")} & {"R", "REL"} or x["resultado"] in ("R", "REL")}
    if seguinte and marca and marca != rebaixados:
        ocorr.append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca das tabelas "
                     f"({', '.join(sorted(marca))})")
    # ---- classificação final
    if t in D247:   # (D-247)
        ordem = ordem_d247(t, ordem, numeros, jogos, ocorr)
    for pos, c in enumerate(ordem, 1):
        jj, v_, e_, d_, gp, gc, p, b = numeros.get(c, [0] * 8)
        aj = ajuste_final.get(c, 0)
        if c in oficial_pts and oficial_pts[c] != p + b + aj:
            obs_linha[c].append(f"pontos da tabela publicada ({oficial_pts[c]}): o vencedor dos pênaltis de algum empate não "
                                f"está nas fontes ou não fecha (os jogos dão {p + b + aj})")
            b = oficial_pts[c] - p - aj
        tab["classificacao_final"].append({
            "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": jj, "vitorias": v_, "empates": e_,
            "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + b + aj, "ajuste_pontos": aj + b,
            "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
            "fonte": fonte_ordem, "observacao": "; ".join(obs_linha.get(c, [])) or None})
    # ---- partidas e gols
    if all(j["data"] for j in jogos) and jogos:
        jogos.sort(key=lambda j: (j["data"], ORDEM_FASES.get(j["fase"], 50), j["rodada"] or 0, j["m"]))
    else:
        jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["rodada"] or 99, j["data"] or "9999",
                                  j["m"], j["v"]))
    gols_ano = autor_ano = 0
    rot_id = t.replace("/", "-")
    for i, j in enumerate(jogos, 1):
        pid = f"{rot_id}-{i:04d}"
        fonte_j = j["fonte"]
        for lado in ("m", "v"):
            nomes[j[lado]][f"{'rsssf' if fonte_j.startswith('RSSSF') else 'wikipedia'}:{j['n' + lado]}"].add(t)
        obs = list(j["obs"])
        if j.get("perna") and not j.get("replay"):
            obs.insert(0, f"{j['perna']}º jogo")
        if j.get("replay") and j["fase"] in MATA | {"Qualificação", "Qualificação adicional"}:
            obs.insert(0, "jogo de desempate (RSSSF)")
        if j.get("pen"):
            obs.append(f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 1 ponto e o perdedor nenhum)")
        k_chave = (t, j["data"], clubes.exibicao(j["m"]), clubes.exibicao(j["v"]))
        if k_chave in CHAVE_WIKI:
            obs.append(CHAVE_WIKI[k_chave])
            CHAVE_USADA.add(k_chave)
        if j["fonte"] == "Wikipédia (matriz)" and not j["data"]:
            pass
        tab["partidas"].append({
            "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
            "hora": None, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
            "gols_mandante": j["gm"], "gols_visitante": j["gv"],
            "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
            "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
            "resultado_especial": j["especial"], "estadio": None, "cidade": None, "publico": None, "fonte": fonte_j,
            "fonte_id": None, "gols_texto": None, "observacao": "; ".join(obs) or None, "arbitro": None,
            "_derrota_dois": False})
        gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
        au = j.get("autores")
        if au and j["gm"] is not None and (len(au[0]), len(au[1])) == (j["gm"], j["gv"]):
            for c, lista in zip((j["m"], j["v"]), au):
                for nome, tipo in lista:
                    tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome or None, "minuto": None,
                                        "acrescimo": None, "tipo": tipo, "fonte": "RSSSF"})
            autor_ano += j["gm"] + j["gv"]
    # ---- classificação rodada a rodada (a liga com todas as rodadas)
    liga_js = [j for j in jogos if j["fase"] == "Liga"]
    if liga_js and all(j["rodada"] for j in liga_js) and len(etapas) == 1:
        e0 = etapas[0]
        aj0 = {} if t in SEM_PUNICAO else {x["clube"]: x.get("ajuste") or 0 for x in (e0["tb"]["ativos"] if e0.get("tb") else e0["rs"])}
        pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
        for r in sorted({j["rodada"] for j in liga_js}):
            ate = [j for j in liga_js if j["rodada"] <= r]
            parcial = calcular(ate, pts)
            for pos, c in enumerate(ordenar(parcial, aj0, e0.get("criterio", crit)), 1):
                jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                tab["classificacao_rodada"].append({
                    "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos, "pontos": p + b + aj0.get(c, 0),
                    "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_, "gols_pro": gp, "gols_contra": gc,
                    "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
    # ---- fases
    crit_txt = {"saldo": "pontos, saldo de gols", "media": "pontos, média de gols (goal average)"}
    fases_ed = {}
    for f in sorted({j["fase"] for j in jogos} | {e["fase"] for e in etapas}, key=lambda f: ORDEM_FASES.get(f, 50)):
        es = [e for e in etapas if e["fase"] == f]
        if f in MATA or (not es and f in ("Qualificação", "Qualificação adicional", "Desempate")):
            iv = any(j.get("perna") for j in jogos if j["fase"] == f)
            fases_ed[f] = {"tipo": "mata_mata", "num_grupos": None, "formato_serie": "ida_volta" if iv else "jogo_unico",
                           "criterio": "soma dos placares; empate, jogo de desempate" if iv else "jogo único; empate, novo jogo"}
        elif es and (len(es) > 1 or es[0]["grupo"]):
            fases_ed[f] = {"tipo": "grupos", "num_grupos": len(es), "formato_serie": "pontos_corridos",
                           "criterio": crit_txt[es[0].get("criterio", crit)]}
        else:
            fases_ed[f] = {"tipo": "liga", "num_grupos": None, "formato_serie": "pontos_corridos",
                           "criterio": crit_txt[(es[0] if es else {}).get("criterio", crit)]}
    for k, f in enumerate(fases_ed, 1):
        tab["fases"].append({"temporada": t, "ordem": k, "fase": f, **fases_ed[f]})
    # ---- edição
    punicao = {} if t in SEM_PUNICAO else {c: a for c, a in ajuste_final.items() if a}
    obs_ed = [x for x in (
        "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items()) and
        "punições: " + "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items()),
        CAMPEAO_OFICIAL.get(t, ("", ""))[1],
        OBS_EDICAO.get(t, ""),
        "empate decidido nos pênaltis: 1 ponto para o vencedor da disputa e nenhum para o perdedor (em ajuste_pontos)"
        if t in PENALTIS else "",
    ) if x]
    tab["edicoes"].append({
        "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
        "num_clubes": len(ordem), "pontos_vitoria": 2, "pontos_empate": 0 if t in PENALTIS else None,
        "pontos_derrota": None, "formato": FORMATO.get(t) or formato_de(t, etapas, jogos),
        "campeao": clubes.exibicao(campeao) if campeao else None,
        "vice": clubes.exibicao(ordem[1]) if len(ordem) > 1 else None, "co_campeao": None,
        "fontes": "Wikipédia + RSSSF" if t in SO_MATRIZ else ("RSSSF + Wikipédia" if W["tbs"] or W["blocos"] else "RSSSF"),
        "observacao": "; ".join(obs_ed) or None, "oficial": None})
    tab["conferencia"].append({"temporada": t, "jogos": len(jogos),
                               "jogos_esperados": (sum((pub_wiki(x, pts) if etapas[0].get("tb") else pub_rs(x))[0]
                                                       for x in (etapas[0]["tb"]["ativos"] if etapas[0].get("tb") else etapas[0]["rs"])) // 2
                                                   if len(etapas) == 1 and all(j["fase"] == etapas[0]["fase"] for j in jogos) else None),
                               "tabelas_conferidas": conferidas, "tabelas_divergentes": divergentes, "gols": gols_ano,
                               "gols_com_autor": autor_ano,
                               "observacao": f"campeão {clubes.exibicao(campeao) if campeao else '—'}; lista da RSSSF: {campeao_rs or '—'}"})
    print(f"{t}: {len(jogos)} jogos ({sum(1 for j in jogos if j['data'])} com data), {len(ordem)} clubes, tabelas {conferidas} ok / "
          f"{divergentes} div, autores {autor_ano}/{gols_ano}, campeão {campeao}", flush=True)
    return (t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, clubes.exibicao(campeao) if campeao else "—",
            "; ".join(f"{c} {v:+d}" for c, v in punicao.items()))


FORMATO: dict[str, str] = {
    "1945": "mata-mata em jogo único em Belgrado (3 a 9/09/1945) entre as seleções das seis repúblicas, da província da "
            "Vojvodina e do Exército Iugoslavo, com a disputa do 3º lugar",
    "1945/46": "grupo final da Sérvia (6 clubes, turno único); a fase nacional nunca foi jogada",
    "1952": "primeira fase em dois grupos de 6 (turno e returno); segunda fase em três grupos de 4 (o 1º grupo decide o "
            "título, o 3º o rebaixamento)",
}
OBS_EDICAO: dict[str, str] = {
    "1945": ("torneio das seleções das seis repúblicas, da Vojvodina e do Exército; campeã a Sérvia (RSSSF, joegchamp.html, "
             "nota [1]); a RSSSF não o conta nos 62 títulos \"tradicionais\""),
    "1945/46": ("só o grupo final sérvio, sem os clubes da Vojvodina; a decisão nacional nunca foi jogada. A federação sérvia "
                "reconheceu o título da Crvena zvezda em maio de 2019, e o recurso do Partizan foi rejeitado em fevereiro de "
                "2020 (RSSSF, joegchamp.html, nota [2]); a RSSSF não o conta nos 62 títulos e a Wikipédia não o lista"),
    "1934/35": "grupos em 1934 (com uma pausa pela morte do rei Alexandre) e a fase final de 10 clubes em 1935 (RSSSF)",
    "1936": ("mata-mata depois do torneio de 1935/36, abandonado em 15/12/1935 depois dos grupos (fora do escopo); Hajduk e "
             "Concordia desistiram nas oitavas para jogar o Opozicioni Kup e perderam por W.O. (RSSSF)"),
    "1991/92": ("sem os clubes croatas e o esloveno, que saíram antes da temporada; com a guerra na Bósnia, os jogos do "
                "Željezničar no 2º turno foram anulados (n/p, o placar de campo na observação), e os últimos jogos de "
                "Sarajevo, Sloboda e Velež deram 3-0 aos adversários (RSSSF, joeg92.html; Wikipédia); a RSSSF põe o título na "
                "lista da Iugoslávia \"remanescente\" (joegchamp.html, nota [5]) e a Wikipédia na Yugoslav First League"),
}


def formato_de(t: str, etapas: list[dict], jogos: list[dict]) -> str:
    fs = sorted({j["fase"] for j in jogos} | {e["fase"] for e in etapas}, key=lambda f: ORDEM_FASES.get(f, 50))
    if fs == ["Liga"]:
        return "pontos corridos (turno e returno)"
    partes = []
    for f in fs:
        es = [e for e in etapas if e["fase"] == f]
        if f in MATA:
            iv = any(j.get("perna") for j in jogos if j["fase"] == f)
            partes.append(f"{f.lower()} ({'ida e volta' if iv else 'jogo único'})")
        elif len(es) > 1:
            partes.append(f"{f.lower()} ({len(es)} grupos)")
        elif es:
            partes.append(f"{f.lower()} ({len(es[0]['clubes'])} clubes, pontos corridos)")
        else:
            partes.append(f.lower())
    return "; ".join(partes)


# ------------------------------------------------------------------ artilheiros
# clube do artilheiro com o nome curto de dois clubes da temporada: o da lista "Title by club" do joegtops.html
TOPS_CLUBE = {("1934/35", "Hajduk"): "Hajduk Split"}
# nome da lista de artilheiros que não está nas tabelas: "Šeljezničar" (erro de digitação do Željezničar), "Dinamo V" (o
# Dinamo Vinkovci, hoje Cibalia)
TOPS_NOME = {"Šeljezničar": "Željezničar Sarajevo", "Dinamo V": "Cibalia"}
TOPS_ROTULO = {"1930/31": "1931", "1931/32": "1932", "1932/33": "1933", "1935/36": "1936"}



# D-247 (Guilherme, 26/12/2026): a D-02 (ordem pela fase alcançada) com grupos de tamanhos diferentes: entre os que pararam
# na mesma fase de grupos, a ordem é pontos por jogo, depois saldo por jogo e gols pró por jogo (ordem.ordenar_d247); até
# 26/12 era a posição no grupo e os pontos crus. temporada -> a fase de grupos
D247: dict[str, str] = {"1934/35": "Fase de grupos"}


def ordem_d247(t: str, ordem_: list[str], numeros: dict, jogos: list[dict], oc: list[str]) -> list[str]:
    """Reordena, nos lugares que eles já ocupam, os clubes que só jogaram a fase D247[t] (os eliminados nela)."""
    fases_de = defaultdict(set)
    for j in jogos:
        for c in (j["m"], j["v"]):
            fases_de[c].add(j["fase"])
    bloco = [c for c in ordem_ if fases_de.get(c) == {D247[t]} and c in numeros]
    linhas = [{"clube": c, "jogos": numeros[c][0], "pontos": numeros[c][6], "gols_pro": numeros[c][4],
               "gols_contra": numeros[c][5]} for c in bloco]
    novo = iter(x["clube"] for x in ordem_comum.ordenar_d247(linhas))
    res = [next(novo) if c in set(bloco) else c for c in ordem_]
    if res != ordem_:
        oc.append(f"D-247: os {len(bloco)} eliminados na {D247[t].lower()} (grupos de tamanhos diferentes) na ordem dos pontos "
                  f"por jogo, do saldo por jogo e dos gols pró por jogo")
    return res

def artilheiros(ocorr, tab) -> list[dict]:
    """joegtops.html: "1928    Ljubo Benčić        Hajduk S        8"; os empates nas linhas seguintes, sem o ano. Os
    rótulos de 1931 a 1933 e de 1936 vêm com o ano anterior ("1930/31" = 1931)."""
    txt = rsssf_yug.texto(DADOS / "rsssf" / "joegtops.html")
    txt = txt[:txt.find("Since 1992")] if "Since 1992" in txt else txt
    clubes_t = defaultdict(set)
    for x in tab["classificacao_final"]:
        clubes_t[x["temporada"]].add(x["clube"])
    res, t = [], None
    for l in txt.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)?\s+(\S.*?)\s{2,}(\S.*?)\s+(\d+)\s*(?:\*\d+)?\s*$", l)   # ("*2": nota)
        if not m:
            if re.match(r"^\S", l):
                t = None
            continue
        if m.group(1):
            t = TOPS_ROTULO.get(m.group(1), m.group(1))
            t = t if t in TEMPORADAS else None
        if t is None:
            continue
        jogador, clube_txt = m.group(2).strip(), m.group(3).strip()
        nm = Nomes(t)
        for c in clubes_t[t]:
            nm.add(c, c)
        um = re.split(r"\s*/\s*|,\s*", clube_txt)[0]
        try:
            c = TOPS_CLUBE.get((t, um)) or TOPS_NOME.get(um) or nm(um)
        except SystemExit:
            c = None
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {jogador} ({clube_txt})")
        res.append({"temporada": t, "jogador": jogador, "clube": clubes.exibicao(c) if c else None, "gols": int(m.group(4)),
                    "fonte": "RSSSF (tablesj/joegtops.html)"})
    return res


# ------------------------------------------------------------------ relatório
def relatorio(linhas, ocorr, tab) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    autores = sum(1 for _ in tab["gols"])
    out = [
        "# Campeonato Iugoslavo — coleta de dados", "",
        "Gerado por `python coleta/yug-1/importar.py`. Pacote em `data/coleta/yug-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1923 a 1991/92 (escopo A e identidade 1, Guilherme, 22/12/2026): os 62 títulos "
        "\"tradicionais\" da lista de campeões da RSSSF (1923 a 1990/91, sem o 1945, que ela não conta), o torneio das "
        "seleções de 1945 (campeã: a Sérvia), o grupo final sérvio de 1945/46 (Crvena zvezda; título reconhecido pela "
        "federação sérvia em 2019) e o 1991/92 (sem os croatas e o esloveno; a srb-1 começa em 1992/93). No entreguerras, "
        "todas as fases nacionais da RSSSF (qualificação, grupos, fase final, mata-mata), sem as ligas regionais. Ficam de "
        "fora o 1934 (cancelado), o torneio de 1935/36 (abandonado em 15/12/1935, antes do mata-mata de 1936), 1940/41 a "
        "1944/45, as copas, o Opozicioni Kup e as barragens.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({autores} com autor), "
        f"{len(tab['clubes'])} clubes.", "",
        "**Fontes:**",
        "- RSSSF: a página de cada temporada (tabless/shs23.html, tablesj/joeg24.html a joeg87.html), jogo a jogo, com a "
        "rodada, a data e (1927 a 1979/80) os autores dos gols, e as tabelas (leitor `coleta/yug-1/rsssf_yug.py`: o formato "
        "de Terzić até 1979/80 e o de Bešir de 1980/81 a 1986/87); joeg90 a joeg92 (só as tabelas; 1991/92 com resultados "
        "parciais); a lista de campeões (joegchamp.html) e a de artilheiros (joegtops.html);",
        "- Wikipédia (en): a tabela e a matriz de resultados de cada temporada (a liga desde 1946/47 e a fase final do "
        "entreguerras; base dos jogos de 1987/88 a 1991/92, sem datas, com os pênaltis de 1988/89 a 1991/92) e os links "
        "dos clubes (identidade).",
        "- O ogol (\"liga-jugoslava\") só mostra o vencedor de cada edição, sem jogos; a ESPN e o football-data não têm a "
        "liga.", "",
        "**Regras:** cada tabela publicada (a da Wikipédia e a da RSSSF, casadas pelo nome e pelos números) é comparada com "
        "a tabela calculada dos jogos. Placar da RSSSF diferente da matriz da Wikipédia: fica o da matriz só quando fecha "
        "melhor com as tabelas, e as trocas só ficam se melhoram a fase inteira (trava do isr-1). Rebaixado = clube da liga "
        "que não está na temporada seguinte, depois de buscar o motivo (D-18). Pontos: 2 por vitória e 1 por empate; de "
        "1988/89 a 1991/92, o empate vale 0 e o vencedor dos pênaltis ganha 1. Desempate: média de gols até 1963/64 e saldo "
        "desde 1964/65 (RSSSF). Temporadas com fases: a ordem pela fase alcançada (D-02), com os números da última fase e os "
        "eliminados antes pelos da fase em que caíram (D-74 A).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in linhas:
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in linhas:
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_yug.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026 (`data/coleta/yug-1/wikipedia/"
        "_redirecionamentos.json`): BSK, Metalac e OFK Beograd; Pobeda (1946/47) e Vardar; Građanski Niš e Radnički Niš; "
        "Sloga Novi Sad e Vojvodina. Građanski Zagreb e HAŠK separados do Dinamo Zagreb. As chaves dos clubes que já estão "
        "noutros cadastros (srb, cro, svn) são as de lá.",
        "- Nas páginas da RSSSF, os nomes com a cidade pelo cadastro (`ALIAS`) e os nomes curtos das rodadas entre os clubes "
        "da temporada (`Nomes` no importador).",
        "- As seleções do torneio de 1945 (Srbija, Hrvatska, ..., Jugoslovenska armija) ficam com o país YUG.",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas e rodadas de 1987/88 a 1991/92:** só a matriz da Wikipédia (a RSSSF não tem as páginas de 1987/88 e "
        "1988/89, e as de 1989/90 a 1991/92 só têm a tabela); em 1991/92, as datas parciais da RSSSF.",
        "- **Autores dos gols:** só os da RSSSF, de 1927 a 1979/80 (e o torneio de 1945), quando o número de autores fecha "
        "com o placar; de 1980/81 a 1991/92, nenhum. Sem minutos, cartões, público e árbitros.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
