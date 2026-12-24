"""Edições do campeonato de Maurício (mri-1): de 1935 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional (First Division, Super League, Premier League, Barclays
League) desde 1935, como a lista da RSSSF (tablesm/maurichamp.html, "Number of Titles (81 of which 1 shared)") e as
Wikipédias en, fr e pt, que dão os mesmos campeões ano a ano: 82 edições, 80 com campeão (81 títulos: 1957 dividido) e
2019/20 e 2020/21 sem campeão.
Decisões do Guilherme (24/12, opção A em todas):
- a era colonial entra (desde 1935: é a mesma liga, e a RSSSF e as Wikipédias contam esses títulos);
- 1957 entra com o título dividido entre o FC Dodo e os Faucons;
- 1970 ("no competition (other source: FC Dodo)") fica de fora, como os outros anos sem competição (1940, 1941, 1943,
  1952, 1956, 1960 e 1969);
- os rótulos são os da lista: "2001" (a temporada de nov/2000 a set/2001) e "2024" (fev a jun/2024);
- 2019/20 e 2020/21 (abandonadas pela Covid-19 e anuladas) entram sem campeão, com os jogos e a tabela da interrupção;
- 2000 (marcada e nunca jogada) e 2021/22 ("not held") ficam de fora; a 2026/27 (em andamento) também;
- identidade dos clubes na reorganização de 2000 pela RSSSF (ver clubes_mri.py);
- as seleções de base que jogaram a liga (o Maurice Espoir, sub-21, de 1993/94 a 2003/04; o CTNFB sub-19 em 2010)
  entram como clubes;
- 2007/08: os jogos do Olympique de Moka (desistiu em 31/01/2008) ficam anulados, fora da tabela;
- a RSSSF é a base dos jogos em todas as edições; o ogol (Campeonato das Maurícias) confere data e placar onde tem.
Ficam de fora as copas, a 2ª divisão, o campeonato de Rodrigues, as ligas regionais e os play-offs de acesso entre
clubes da 1ª e da 2ª divisão (1997/98, 2004/05, 2005/06 e 2014/15), como na moz-1.

Temporadas: ano civil de 1935 a 1976; duas metades de 1976/77 a 1998/99; 2001, 2002 e 2003 (ano civil; a 2001 vai de
novembro de 2000 a setembro de 2001); duas metades de 2003/04 a 2008/09; 2010 e 2011 (ano civil); duas metades de
2011/12 a 2022/23; 2024 (ano civil); 2024/25 e 2025/26.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (mauri83 ... mauri99, mauri01 ... mauri09, mauri2010 ...
mauri2026). De 1935 a 1981/82 não há página: só o campeão da lista. trechos: [(página, linha inicial, linha final)];
linha inicial 0: logo depois do título da 1ª divisão ("Premier League 2016/17", "Barclays League 2010"); linha final
None: as copas ou outra competição (FIM_PADRAO / ler_rsssf.FIM_SEMPRE). O ogol tem os jogos de 2016/17 em diante (menos
a 2019/20): 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "mri-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Shield|Second Level|Division 1|Division 2|Division One|"
              r"Rodrigues|Regional|Tournament)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1935", "1976/77", "2001", "2025/26"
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


# anos sem competição na lista ("no competition"; a 1970 com a nota "other source: FC Dodo" fica de fora, decisão do
# Guilherme) e a 2000 (marcada e nunca jogada)
_SEM = {1940, 1941, 1943, 1952, 1956, 1960, 1969, 1970}
_LISTA = ([str(a) for a in range(1935, 1977) if a not in _SEM]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(1976, 1999)]
          + ["2001", "2002", "2003"] + [f"{a}/{(a + 1) % 100:02d}" for a in range(2003, 2009)]
          + ["2010", "2011"] + [f"{a}/{(a + 1) % 100:02d}" for a in range(2011, 2021)]
          + ["2022/23", "2024", "2024/25", "2025/26"])
_PAG = {"1982/83": "mauri83", "1985/86": "mauri86", "1988/89": "mauri89", "1990/91": "mauri91", "1992/93": "mauri93",
        "1993/94": "mauri94", "1994/95": "mauri95", "1995/96": "mauri96", "1996/97": "mauri97", "1997/98": "mauri98",
        "1998/99": "mauri99", "2001": "mauri01", "2002": "mauri02", "2003": "mauri03"}
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"mauri{(a + 1) % 100:02d}" for a in range(2003, 2009)})
_PAG.update({"2010": "mauri2010", "2011": "mauri2011"})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"mauri{a + 1}" for a in range(2011, 2021)})
_PAG.update({"2022/23": "mauri2023", "2024": "mauri2024", "2024/25": "mauri2025", "2025/26": "mauri2026"})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a = int(t[:4])
    return ("First Division" if a < 1994 else "Super League" if a < 1995 else "Premier League" if a < 1997
            else "Super League" if a < 1999 else "Premier League" if a < 2007 or 2013 <= a else "Barclays League")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ edições sem jogos
# só a tabela final (a página não traz jogos)
for _t in ("1988/89", "1990/91", "1992/93", "1994/95", "1995/96", "1996/97", "2011", "2011/12"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
# 1982/83: só a ordem e os pontos ("1.Fire Brigade  23")
_POR["1982/83"].trechos = []
_POR["1982/83"].parcial = ("mauri83", 15, 23)
_POR["1982/83"].obs = ("a RSSSF só traz a ordem e os pontos da tabela final (\"assuming all clubs played 14 matches, 3 "
                       "points are 'missing' from the above ranking\")")
# 1985/86 e 1993/94: só o campeão e o jogo da última rodada (o jogo entra; a classificação é só o campeão e o vice)
_POR["1985/86"].trechos = [("mauri86", 15, 18)]
_POR["1985/86"].incompleta = "jogos incompletos (só o jogo da última rodada)"
_POR["1985/86"].obs = ("turno único; a página só traz o campeão (\"Cadets Club (by 1 point ahead of Fire Brigade)\") e o "
                       "jogo da última rodada")
_POR["1993/94"].trechos = [("mauri94", 11, 15)]
_POR["1993/94"].incompleta = "jogos incompletos (só o jogo decisivo)"
_POR["1993/94"].obs = "a página só traz o campeão e o jogo decisivo (Fire Brigade 3-1 Maurice Espoir, 8 de maio)"
_POR["1994/95"].obs = ("a página só traz a tabela final da \"WORLD Super League\"; os pontos não fecham com as vitórias e "
                       "os empates em nenhum sistema (o campeão tem 54 pontos com 12 vitórias e 2 empates): a "
                       "classificação fica com os pontos da página")
# 1997/98: a 1ª fase só com as rodadas 1 a 7 ("Rounds 8-14 missing") e a tabela sem vitórias, empates e gols; depois a
# Super League dos 4 primeiros (completa); o play-off do rebaixamento (o Faucon, 8º, contra o Young Eagles, da 2ª
# divisão) fica de fora, como o acesso
_POR["1997/98"].trechos = [("mauri98", 13, 89), ("mauri98", 98, 120)]
_POR["1997/98"].parcial = ("mauri98", 17, 25)
_POR["1997/98"].incompleta = "jogos incompletos (a 1ª fase só com as rodadas 1 a 7 de 14)"
_POR["1997/98"].obs = ("a 1ª fase (\"Miko\" Super League) só traz as rodadas 1 a 7 de 14 e a tabela com os jogos e os "
                       "pontos; os 4 primeiros jogaram a Super League (a classificação de cima); o play-off do "
                       "rebaixamento (Faucon x Young Eagles, da 2ª divisão) fica de fora, como o acesso: o Faucon ficou "
                       "na 1ª divisão")
# 2001: a temporada de 2000 (marcada para março, com a 1ª rodada sem placar) não começou; a liga foi de novembro de 2000 a
# setembro de 2001 (o trecho começa no "Round 1" de novembro e vai até as duas tabelas)
_POR["2001"].trechos = [("mauri01", 122, 360)]
_POR["2001"].ano_inicio = 2000
_POR["2001"].obs = ("a temporada de 2000 (marcada para março) foi adiada e jogada de novembro de 2000 a setembro de 2001; "
                    "a RSSSF dá duas tabelas, a dos resultados conhecidos e a divulgada (\"Reported Table\"), que é a "
                    "classificação; o Maurice Espoir (seleção sub-21) não foi rebaixado")
# 2004/05 e 2005/06: o play-off de acesso e rebaixamento (os últimos da 1ª fase com clubes da 2ª divisão) fica de fora
_POR["2004/05"].trechos = [("mauri05", 0, 287)]
_POR["2004/05"].obs = ("os 4 últimos da fase preliminar jogaram um play-off com 4 clubes da 2ª divisão (fora, como o "
                       "acesso): o Arsenal Wanderers e o Grand Port United ficaram, o Sodnac Quatre-Bornes United e o AS "
                       "Rivière du Rempart caíram")
_POR["2005/06"].trechos = [("mauri06", 0, 288)]
_POR["2005/06"].obs = ("o Arsenal Wanderers, 12º da fase preliminar, caiu; os 9º, 10º e 11º jogaram um play-off com 3 "
                       "clubes da 2ª divisão e o 8º da Super League (Faucon Flacq) um mata-mata com o 4º desse play-off "
                       "(fora, como o acesso): todos ficaram na 1ª divisão")
_POR["2014/15"].trechos = [("mauri2015", 0, 338)]
_POR["2014/15"].obs = "o play-off de acesso e rebaixamento fica de fora (\"all clubs remain at former level\")"
# 2007/08: o Olympique de Moka desistiu em 31/01/2008 e teve os resultados anulados (explicacoes.ANULA_CLUBE)
# temporadas anuladas pela Covid-19
_POR["2019/20"].cancelada = ("temporada suspensa em 19/03/2020 pela pandemia de Covid-19, abandonada em 06/04 e anulada; "
                             "a classificação é a tabela da interrupção")
_POR["2020/21"].cancelada = ("temporada suspensa em 08/03/2021 pela pandemia de Covid-19, abandonada e declarada nula em "
                             "15/07 (sem campeão, sem acesso e sem rebaixamento); a classificação é a tabela da interrupção")
_POR["2010"].obs = ("ano civil; o CTNFB sub-19 (\"CTNFB -19 ans\", a seleção de base do Centre technique national "
                    "François-Blaquart) jogou a liga")

# pontos por vitória: 2 até 1993/94 (as tabelas de 1982/83 a 1992/93 fecham com 2); 3 de 1994/95 em diante (as de
# 1995/96 e 1996/97 fecham com 3)
for _x in EDICOES:
    if _x.ano_fim <= 1994:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_temp = {x["temporada"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_temp.get(e.temporada)


_liga_ogol()
