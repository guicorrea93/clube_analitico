"""Edições do campeonato nacional da Gâmbia (gam-1): de 1965/66 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (GFA League First Division, GFF League
First Division), como a lista da RSSSF (tablesg/gambchamp.html, "Championships (57; since independence only)"): 60
edições, 57 com campeão e 3 sem campeão (1988/89 e 1990/91, não terminadas; 2019/20, abandonada pela Covid-19 e anulada).
Decisões do Guilherme (23/12, opção A em todas):
- a era colonial (1940 a 1964/65, 13 títulos entre colchetes na lista) fica de fora; começa em 1965/66;
- 1988/89 ("not finished") e 1990/91 ("not completed") entram sem campeão, sem tabela nem jogos; 1989/90 ("not held")
  fica de fora;
- 2019/20 entra sem campeão, com os 98 jogos e a "Table at abandonment";
- rótulos da lista gambchamp: 1994/95, 1995/96, 2000/01, 2001/02 e 2010 (as páginas dizem 1995, 1996, 2001, 2002 e
  2009/10);
- o play-off de acesso e rebaixamento contra a 2ª divisão (2021/22 a 2025/26) fica de fora;
- Gambia Ports Authority é um clube só, com os 6 títulos (o de antes de 1988/89 e o refeito do Falcons FC em 1996);
- os anos com jogos parciais (1997/98 a 2002/03 e 2005 a 2007; na coleta, 2005 e 2007 vieram com os 90 jogos, alguns
  só com o vencedor, e só 2006 ficou incompleto) entram com os jogos conhecidos ("bt"/"lt" como vitória
  sem placar), como "jogos incompletos", e a tabela da página como classificação; sem tabela final, a tabela parcial
  (com a data dela).
Ficam de fora as copas, a supercopa, a 2ª e a 3ª divisões, as ligas regionais e a 2026/27 (em andamento).

Temporadas (como a lista da RSSSF): duas metades de 1965/66 a 2003/04; ano civil de 2005 a 2014; duas metades de 2014/15
a 2019/20; 2021 (ano civil), 2021/22, 2023 (ano civil) e duas metades de 2023/24 a 2025/26. 2014 e 2014/15, 2021 e
2021/22, 2023 e 2023/24 são temporadas diferentes.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (gamb95 ... gamb99, gamb00 ... gamb09, gamb3-2010,
gamb2011 ... gamb2026). De 1965/66 a 1993/94 a lista só dá o campeão (as poucas páginas desses anos trazem participantes,
a copa ou a 2ª divisão). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª
divisão ("GFA League Division I", "GFA League First Division 2014"); linha final None: a copa ou outra competição
(FIM_PADRAO, FIM_SEMPRE). O ogol ("Campeonato da Gâmbia") só tem jogos nos anos recentes: 2ª fonte (data e placar),
casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "gam-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Trophy|Second Level|Second Division|Division Two|Third|"
              r"Regional|Tournament|Tourney|Nawettan)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1965/66", "2005", "2025/26"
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
    matriz: str | None = None                                     # (não usado)
    # classificação incompleta da página: (página, linha inicial, linha final) ou uma lista delas (a primeira dá as
    # posições que traz; as que faltam vêm das outras, na ordem delas)
    parcial: tuple[str, int, int] | list[tuple[str, int, int]] | None = None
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


_LISTA = ([f"{a}/{(a + 1) % 100:02d}" for a in range(1965, 2004) if a != 1989]
          + [str(a) for a in range(2005, 2015)]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(2014, 2020)]
          + ["2021", "2021/22", "2023", "2023/24", "2024/25", "2025/26"])
# página de cada temporada (de 1965/66 a 1993/94 a coleta só usa a lista de campeões)
_PAG = {f"{a}/{(a + 1) % 100:02d}": f"gamb{(a + 1) % 100:02d}" for a in range(1997, 2004)}
_PAG.update({str(a): f"gamb{a % 100:02d}" for a in range(2005, 2010)})
_PAG.update({"2010": "gamb3-2010"})
_PAG.update({str(a): f"gamb{a}" for a in range(2011, 2015)})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"gamb{a + 1}" for a in range(2014, 2020)})
_PAG.update({"2021": "gamb2021", "2021/22": "gamb2022", "2023": "gamb2023", "2023/24": "gamb2024",
             "2024/25": "gamb2025", "2025/26": "gamb2026"})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    return "GFF League First Division" if t >= "2018" and t != "2010" else "GFA League First Division"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ 1965/66 a 1993/94
for _x in EDICOES:
    if _x.ano_inicio <= 1993:
        _x.obs = "a RSSSF só traz o campeão"
_POR["1967/68"].obs = ("a RSSSF só traz o campeão (Adonis, o antigo Arrance) e os 8 participantes, sem classificação: Real "
                       "(o antigo Benson and Hedges), Young Lions, Wallidan, Black Stars, Freezens, Starlight, Mansa Musa e "
                       "Adonis")
_POR["1974/75"].obs = ("a RSSSF só traz o campeão (Real, invicto) e os 11 participantes, sem classificação: Phantoms, "
                       "Augustinians, Police, Kwame (Serekunda), Starlight, Adonis, Real, GPA, Wallidan, Eben e Benfica")
_POR["1975/76"].obs = ("a RSSSF só traz o campeão (Wallidan) e os 6 participantes, sem classificação: Police, Kwame, "
                       "Starlight, Real, GPA e Wallidan (Benfica, Phantoms, Eben, Augustinians e Adonis caíram em 1974/75)")
_POR["1978/79"].obs = ("a RSSSF só traz o campeão (Wallidan) e mais dois participantes: Young Africans (promovido em 1978) e "
                       "Real de Banjul (rebaixado no fim da temporada)")
_POR["1988/89"].cancelada = ("temporada não terminada (\"not finished\"; a página: \"League not completed because of "
                             "financial problems\"); Starlight, Roots e Young Africans desistiram")
_POR["1988/89"].obs = "a RSSSF não traz tabela nem jogos"
_POR["1990/91"].cancelada = "temporada não terminada (\"not completed\" na lista da RSSSF; a Wikipédia: \"Not finished\")"
_POR["1990/91"].obs = "a RSSSF não tem página da temporada: nenhum dado além da lista"

# ------------------------------------------------------------------------------------------------ 1994/95 a 2002/03
# 1994/95 (página "Gambia 1995"): só a tabela final da Division One
_POR["1994/95"].tabelas = [("gamb95", 0, None)]
_POR["1994/95"].obs = ("a página (\"Gambia 1995\") só traz a tabela final, sem jogos; ela mesma avisa que os pontos de dois "
                       "clubes não fecham (\"Flamenins were given with 23, Hawks with 24 points\"; as contas dão 24 e 25)")
# 1995/96 e 1996/97: só os participantes, com o campeão e os rebaixados
_POR["1995/96"].parcial = ("gamb96", 15, 27)
_POR["1995/96"].obs = "a página (\"Gambia 1996\") só traz os participantes, com o campeão (Hawks) e os rebaixados"
_POR["1996/97"].parcial = ("gamb97", 15, 27)
_POR["1996/97"].obs = "a página só traz os participantes, com o campeão (Real de Banjul) e os rebaixados"
# 1997/98: um jogo adiado, a rodada 10 e um jogo da rodada final; os participantes da página
_POR["1997/98"].trechos = [("gamb98", 28, 52)]
_POR["1997/98"].parcial = ("gamb98", 14, 26)
_POR["1997/98"].incompleta = "jogos incompletos (só a rodada 10, um jogo adiado e um da rodada final)"
_POR["1997/98"].obs = ("a página só traz os participantes, um jogo adiado (16/04), a rodada 10 e um jogo da rodada final "
                       "(03/06); o topo da tabela de 19/04 (Mass Sosseh 22 pontos, Real e Hawks) fica de fora; campeão: "
                       "Real (\"an appeal against that was rejected\"); rebaixados: Flamenins e Saraba")
# 1998/99: as rodadas 1 a 9 e dois jogos de maio; a tabela depois da 9ª rodada é a classificação
_POR["1998/99"].trechos = [("gamb99", 0, 143)]
_POR["1998/99"].parcial = ("gamb99", 16, 26)
_POR["1998/99"].incompleta = "jogos incompletos (só as rodadas 1 a 9 e dois jogos de maio)"
_POR["1998/99"].obs = ("\"the source for Gambia disappeared during March 1999; since then only fragmented info is "
                       "available\": a classificação é a tabela depois da 9ª rodada (de 18; sem os gols de alguns jogos); no "
                       "fim, \"Ports Authority leads with 38 points ahead of Wallidan and Real\" e \"Championship finished; "
                       "relegated: Mass Sosseh and NPE\"")
# 1999/00: as rodadas 1 a 5, 7, 9 e 12, os jogos de rodada desconhecida e os "Missing Matches" (mando desconhecido); o
# topo final (os três primeiros, sem os gols) e a tabela de 07/06 para os outros
_POR["1999/00"].trechos = [("gamb00", 0, 144)]
_POR["1999/00"].parcial = [("gamb00", 137, 140), ("gamb00", 16, 26)]
_POR["1999/00"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1999/00"].obs = ("a página só traz o topo da tabela final (Real 35 pontos, Hawks 34, Wallidan 30, sem os gols); do 4º "
                       "ao 10º, a ordem da tabela de 07/06 (14 rodadas de 18); rebaixados: Flamenins e Armed Forces; os "
                       "\"Missing Matches (home/away unknown)\" entram com o mando da página, que não é conhecido")
# 2000/01 (página "Gambia 2001"): a tabela final sem os gols e os jogos (vários sem placar, "bt"/"lt", ou sem resultado)
_POR["2000/01"].trechos = [("gamb01", 11, 197)]
_POR["2000/01"].parcial = ("gamb01", 14, 24)
_POR["2000/01"].incompleta = "jogos incompletos (vários só com o vencedor ou sem resultado)"
_POR["2000/01"].obs = "a página (\"Gambia 2001\") traz a tabela final sem os gols"
# 2001/02 (página "Gambia 2002"): poucos jogos; a tabela final só com o 1º ao 3º e o 8º ao 10º; do 4º ao 7º, a tabela
# depois da 11ª rodada (só os pontos)
_POR["2001/02"].trechos = [("gamb02", 0, 114)]
_POR["2001/02"].parcial = [("gamb02", 103, 110), ("gamb02", 57, 67)]
_POR["2001/02"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2001/02"].obs = ("a página (\"Gambia 2002\") só traz parte das rodadas; a tabela final só tem o 1º ao 3º (Wallidan, "
                       "Real e Hawks, sem os gols) e o 8º ao 10º (Flamenins; Starlight e Latdior rebaixados); do 4º ao 7º, a "
                       "ordem da tabela depois da 11ª rodada (só os pontos)")
# 2002/03: a classificação é a tabela da 14ª rodada (só os pontos); a página diz o campeão, o vice e os rebaixados
_POR["2002/03"].trechos = [("gamb03", 0, 211)]
_POR["2002/03"].parcial = ("gamb03", 18, 29)
_POR["2002/03"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2002/03"].obs = ("a página só traz parte dos jogos; a classificação é a tabela da 14ª rodada (01/05, de 18; só os "
                       "pontos); \"Champions: Armed Forces\", Sait Matty vice (\"runners-up\"); rebaixados: GAMTEL e "
                       "Flamemins")

# ------------------------------------------------------------------------------------------------ 2003/04 em diante
# 2005 e 2007: os 90 jogos, alguns só com o vencedor ("bt"/"lt"); as tabelas finais não contam os gols deles e fecham com
# a soma dos jogos (o vencedor sem placar conta como vitória sem gols). 2006: só 81 dos 90 jogos, e a tabela da página é a
# dos jogos conhecidos (15 a 18 por clube)
_POR["2006"].incompleta = "jogos incompletos (81 dos 90; alguns só com o vencedor)"
_POR["2005"].obs = ("a tabela final não tem os gols de alguns jogos (\"w/o some goals\"; o saldo real entre colchetes); "
                    "seis jogos só com o vencedor (\"bt\"/\"lt\")")
_POR["2006"].obs = ("a tabela da página (\"Table (w/o some goals)\") é a dos jogos conhecidos, com 15 a 18 jogos por clube (o "
                    "GPA campeão com 17); os outros jogos aparecem sem resultado (\"---\") ou nem aparecem")
_POR["2007"].obs = ("a tabela final não tem os gols de 12 jogos (\"missing goals from 12 matches\"); Sea View e Steve Biko, "
                    "9º e 10º, ficaram na 1ª divisão (\"on Feb 9, 2008, it was decided to extend the top level to 12 "
                    "clubs\")")
# 2012: só a tabela final
_POR["2012"].tabelas, _POR["2012"].trechos = _POR["2012"].trechos, []
_POR["2012"].obs = "a página só traz a tabela final da 1ª divisão, sem jogos"
_POR["2019/20"].cancelada = ("temporada abandonada pela Covid-19 (\"abandoned on May 21 due to Covid-19; season declared "
                             "null and void\")")


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula tudo em duas metades: a 2021 da RSSSF é a "2020/21" e a 2023 a "2022/23"
_OGOL_ROTULO = {"2021": "2020/21", "2023": "2022/23"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
