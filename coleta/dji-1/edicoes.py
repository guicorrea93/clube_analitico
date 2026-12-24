"""Edições do campeonato do Djibuti (dji-1): de 1987 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a 1ª divisão (Championnat National de 1ère Division, hoje Djibouti Premier League)
como a lista da RSSSF (tablesd/djichamp.html, "Number of Known Titles (36; since 1987)"): 36 edições, todas com campeão.
Decisões do Guilherme (24/12, opção A em todas):
- os campeões de 1996/97 (FAD), 1997/98 (CDE) e 1999/00 (AS Boreh) seguem a RSSSF e a Wikipédia en (a fr e a pt dão
  outros; a RSSSF diz seguir a federação desde 1996/97);
- CDE (CDE-Colas, CDE/Arta, Arta/SIHD) e AS Arta/Solar7 são um clube só; FNS, FNP e Police Nationale também; o FC Arta
  (FC Arta/SIHD, desde 2024/25) é outro clube;
- a Super Ligue de 2017, 2018 e 2019 (pós-temporada entre os 5 primeiros) fica de fora;
- 2024/25: o jogo combinado FC Arta x Garde Côtes (1-2 em campo) entra como derrota para os dois, como a tabela final;
- rótulos da RSSSF: "1996" em ano civil e depois "1996/97", sempre em duas metades.
Ficam de fora 1989, 1990, 1992 e 1993 (não disputados), a 2026/27 (em andamento), as copas, a supercopa e a 2ª e a 3ª
divisões.

Temporadas: ano civil em 1987, 1988, 1991, 1994, 1995 e 1996; duas metades de 1996/97 a 2025/26.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (dji87, dji88, dji91, dji01 ... dji09, dji2010 ...
dji2026; de 1994 a 1999/00 não há página: só o campeão da lista). trechos: [(página, linha inicial, linha final)];
linha inicial 0: logo depois do título da 1ª divisão ("Championnat National de 1ère Division", "Championship",
"Championnat national de la 1ère division"); linha final None: a copa ou outra competição (FIM_PADRAO). Os anos antigos
trazem só parte dos jogos (incompleta) e uma classificação incompleta (parcial: as linhas da página com o campeão, o topo
da tabela, "Runners-up", "finished 2nd" e os participantes sem posição). participantes: linhas da página com os outros
clubes da edição (tabela parcial ou lista de jogos sem resultado), que entram na classificação sem posição. O ogol
("Liga Jibuti") tem os jogos de 2013/14 e de 2017/18 a 2025/26: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "dji-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas, a Super Ligue, as outras divisões (as
# notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Coupe|Cup|Super Ligue|Supercoupe|Division 2|Division 3|Second Level|"
              r"Third Level|Second Division|Third Division|Tournoi)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1987", "1996/97", "2025/26"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None                                       # (o ogol não é a base de nenhuma edição)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    participantes: list[tuple[str, int, int]] = field(default_factory=list)
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # edição do ogol (2ª fonte: data e placar)
    ogol_fases: dict[str, tuple[str, str]] = field(default_factory=dict)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None


_LISTA = ["1987", "1988", "1991", "1994", "1995", "1996"] + [f"{a}/{(a + 1) % 100:02d}" for a in range(1996, 2026)]
# páginas de temporada da RSSSF (de 1994 a 1999/00 não há página)
_PAG = {"1987": "dji87", "1988": "dji88", "1991": "dji91"}
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"dji{(a + 1) % 100:02d}" for a in range(2000, 2009)})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"dji{a + 1}" for a in range(2009, 2026)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    # (só as páginas de 2000/01 em diante têm jogos; as de 1987, 1988 e 1991 vão por parcial/tabelas, abaixo)
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg and a0 >= 2000 else [], "Championnat National de 1ère Division")


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------- 1987 a 1999/00
# 1987: "Champions: AS Merill  19 points" e "Other Participants included:" (AS Port, STID, CDE)
_POR["1987"].parcial = ("dji87", 13, 19)
_POR["1987"].obs = "a página só traz o campeão (AS Merill, 19 pontos) e três outros participantes (AS Port, STID e CDE)"
_POR["1988"].obs = "a página só traz o campeão (CDE), a final da copa e a da supercopa"
# 1991: a tabela final (7 clubes), sem jogos
_POR["1991"].tabelas = [("dji91", 0, None)]
_POR["1991"].obs = ("a página só traz a tabela final, sem jogos; o AS Port jogou uma rodada a menos (\"why AS Port played "
                    "one round less, or rather all the other teams played one extra round is unknown\")")
for _t in ("1994", "1995", "1996", "1996/97", "1997/98", "1998/99", "1999/00"):
    _POR[_t].obs = "a RSSSF não tem página da temporada: só o campeão da lista"

# ------------------------------------------------------------------------------------------- 2000/01 a 2010/11
# anos com só parte dos jogos (a página traz uns poucos resultados, muitos jogos listados sem placar)
for _t in ("2000/01", "2001/02", "2002/03", "2003/04", "2004/05", "2005/06", "2006/07", "2007/08", "2010/11"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
# 2000/01: dois jogos do returno ("Known results 2nd half season"), o topo da tabela final (1º, 2º e 5º, com jogos e
# pontos) e os outros participantes ("Other participants (10 in total)")
_POR["2000/01"].trechos = [("dji01", 12, 18)]
_POR["2000/01"].parcial = ("dji01", 19, 36)
_POR["2000/01"].obs = ("a página só traz dois jogos do returno, o 1º, o 2º e o 5º da tabela final (Force Nationale de "
                       "Police, CDE e Gendarmerie Nationale) e os outros participantes, sem posição")
# 2001/02: os participantes do topo da página; os jogos de "Known results"; as tabelas do meio da temporada só com os
# pontos (a última, depois da 16ª rodada: "1. AS Boreh 37 pts [Champions], 2. AS Ali-Sabieh 29, 3. Kartileh 29, 4.
# Gendarmerie 26") não viram classificação
_POR["2001/02"].trechos = [("dji02", 24, 113)]
_POR["2001/02"].parcial = ("dji02", 12, 23)
_POR["2001/02"].obs = ("a página só traz alguns jogos, os participantes e tabelas do meio da temporada só com os pontos; a "
                       "última, depois da 16ª rodada (de 18), tem o AS Boreh campeão com 37 pontos, o AS Ali Sabieh e o "
                       "Kartileh com 29 e a Gendarmerie com 26: fica só o campeão, os outros sem posição")
# 2002/03: a tabela final com as 10 posições, os números só do 1º ao 3º
_POR["2002/03"].parcial = ("dji03", 16, 29)
_POR["2002/03"].obs = ("a classificação é a tabela final da página, com as 10 posições; jogos, vitórias, empates e "
                       "derrotas só do 1º e do 2º, os pontos só do 1º ao 3º, sem os gols")
# 2003/04: só o campeão da tabela final ("Top Final Table (May 23): 1. Gendarmerie Nationale 34 pts"); os outros clubes
# da tabela de 31/03 (depois da 13ª rodada) entram sem posição
_POR["2003/04"].parcial = ("dji04", 101, 104)
_POR["2003/04"].participantes = [("dji04", 76, 86)]
_POR["2003/04"].obs = ("a página só traz alguns jogos, a tabela de 31/03 (só pontos) e o campeão da tabela final "
                       "(Gendarmerie Nationale, 34 pontos); os outros clubes entram sem posição")
# 2004/05: o campeão da lista (CDE); a tabela do topo depois da 17ª rodada (CDE e Poste com 36) não é a final; os
# participantes saem dos jogos listados sem placar ("Kartileh  -  Police")
_POR["2004/05"].participantes = [("dji05", 16, 132)]
_POR["2004/05"].obs = ("a página só traz alguns jogos (a maioria listada sem placar) e o topo da tabela depois da 17ª rodada "
                       "(CDE e Poste de Djibouti com 36 pontos; o CDE foi campeão): fica só o campeão, os outros sem posição")
# 2005/06: as tabelas do meio da temporada (a de 13/04, depois da 10ª rodada, com os pontos dos 10 clubes) não viram
# classificação: o campeão da lista e os outros sem posição
_POR["2005/06"].participantes = [("dji06", 100, 113)]
_POR["2005/06"].obs = ("a página só traz alguns jogos e tabelas do meio da temporada (a última, de 13/04, depois da 10ª "
                       "rodada): fica só o campeão (SID), os outros sem posição")
# 2006/07: "Champions: CDE/Colas" e "Runners-up: Société immobilière de Djibouti (SID)", e um jogo
_POR["2006/07"].parcial = ("dji07", 21, 24)
_POR["2006/07"].obs = "a página só traz um jogo, o campeão (CDE/Colas) e o vice (SID)"
# 2007/08: três jogos e "Champions: SID; Kartileh FC (aka Sheraton Hôtel (?)) finished 2nd; CDE/Colas finished 4th."
_POR["2007/08"].parcial = ("dji08", 20, 23)
_POR["2007/08"].obs = ("a página só traz três jogos, o campeão (SID), o 2º (Kartileh FC, \"aka Sheraton Hôtel (?)\") e o 4º "
                       "(CDE/Colas)")
# 2008/09: "Top Final Table": o 1º, o 2º (com os gols, "55-21 after 18 rounds") e o 5º; sem jogos
_POR["2008/09"].trechos = []
_POR["2008/09"].parcial = ("dji09", 17, 23)
_POR["2008/09"].obs = ("a página só traz o 1º (AS Ali Sabieh), o 2º (Guelleh Batal, gols 55-21) e o 5º (Kartileh DjibSat) "
                       "da tabela final, sem jogos (\"10 participants\")")
# 2009/10: "Top Final (?) Table": o 1º, o 2º e o 3º, depois de 17 rodadas; sem jogos
_POR["2009/10"].trechos = []
_POR["2009/10"].parcial = ("dji2010", 21, 26)
_POR["2009/10"].obs = ("a página só traz o topo da tabela (\"Top Final (?) Table\"), com o AS Port em 1º e o AS Ali Sabieh e "
                       "a Guelleh Batal com 32 pontos em 17 jogos, sem jogos")
# 2010/11: a tabela final completa e dois jogos
_POR["2010/11"].obs = "a página só traz a tabela final e dois jogos (os do AS Port com o Djibouti Télécom)"

# ------------------------------------------------------------------------------------------- 2011/12 em diante
_POR["2019/20"].obs = ("parada depois da 12ª rodada (14/03/2020) e retomada em 29/07/2020 (Covid-19): as rodadas 13 a 18 "
                       "foram de 29/07 a 05/09/2020; os 90 jogos foram disputados")
_POR["2022/23"].obs = ("a Police Nationale desistiu antes de começar (\"withdrew\"): 9 clubes, 72 jogos; Dikhil x SDC Group "
                       "(2-0 em campo) foi dado 0-3")
_POR["2024/25"].obs = ("FC Arta x Garde Côtes (rodada 17, 1-2 em campo) foi dado como derrota para os dois (jogo combinado; "
                       "decisão da Commission d'Appel de 22/05) e o Garde Côtes perdeu 3 pontos: o título foi para o AS Ali "
                       "Sabieh")
_POR["2025/26"].obs = ("três jogos dados 0-3 por não comparecimento (\"dns\") e 3 pontos a menos para o AS Arta/Solar7 e para "
                       "a Garde Républicaine")

# 2 pontos por vitória até 1991 (a tabela de 1991 fecha com 2); 3 desde 2000/01 (as tabelas e os pontos das páginas
# fecham com 3); de 1994 a 1999/00 não há tabela (fica 3, como nos anos seguintes)
for _x in EDICOES:
    if _x.ano_fim <= 1991:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula tudo em duas metades: o ano civil da RSSSF é a temporada que termina nele ("1987" é a 1986/87 do ogol,
# "1996" a 1995/96)
def _rotulo_ogol(t: str) -> str:
    return t if "/" in t else f"{int(t) - 1}/{t[-2:]}"


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_rotulo_ogol(e.temporada))


_liga_ogol()
