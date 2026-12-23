"""Edições do campeonato nacional de Ruanda (rwa-1): de 1969 a 2025/26, os anos com campeão conhecido da lista da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
(Championnat National de 1ère Division, Primus National Football League, Turbo King, Azam Rwanda Premier League, Rwanda
Premier League), como a lista de campeões da RSSSF (tablesr/rwanchamp.html, "Number of (Known) Titles": 47): 47 edições,
todas com campeão. Decisões do Guilherme (23/12, opção A em todas):
- 2025/26: os jogos do Al-Hilal e do Al-Merreikh (Omdurman, convidados do Sudão) entram e a tabela fica como a página
  (o Al-Hilal em 1º, sem situação de campeão); o campeão é o APR, 2º (FORA_DO_TITULO no importar.py);
- 1989/90 (o Kiyovu, 2-1 na final contra o Panthères Noires) entra como edição separada da de 1989, sem jogos;
- 1968 (o "Tournoi National (status unclear)") fica de fora: a edição começa em 1969;
- 2020/21: só a temporada refeita (grupos e os dois play-offs de turno único); os 16 jogos de dezembro de 2020, antes
  do abandono, ficam de fora;
- 2019/20: abandonada em 22/05/2020 com a tabela da rodada 23 dada como final (APR campeão); os 4 jogos da rodada 24
  (14/03, anulados) ficam de fora;
- os anos só com o campeão (1969 a 1999) entram sem jogos; 1980, 2000 e 2001 com o topo da tabela (parcial);
- 2005: vale a "Reported Final Table" (a oficial), com os 151 jogos conhecidos.
Ficam de fora a era colonial (1945 a 1959), os anos de campeão desconhecido (1960 a 1968, 1970, 1972 a 1974, 1976 a
1979), 1982 e 1990-91 ("not held"), 1994 (o genocídio; a lista emenda na 1994/95), a 2026/27 (em andamento), as copas
(Amahoro Cup / Coupe de la Paix, Supercopa e torneios) e a 2ª e a 3ª divisões.

Temporadas: os rótulos da lista. Ano civil em 1969, 1971, 1975, 1980, 1981, 1983 a 1989, 1992, 1993 e 1996 a 2006; duas
metades em 1989/90, 1994/95 e de 2006/07 a 2025/26. O nome do arquivo da página usa o ano do fim (rwan2010 é a 2009/10).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (rwan01 ... rwan09, rwan2010 ... rwan2026). trechos:
[(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Championnat National de
1ère Division", "Azam Rwanda Premier League", "Rwanda Premier League"); linha final None: a copa ou outra competição
(FIM_PADRAO). O ogol ("Liga Ruanda") tem os jogos de 2014/15 e de 2017/18 a 2025/26: 2ª fonte (data e placar), casado
em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "rwa-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Second Level|Tournoi|Tournament)\b|"
              r"Championnat National de [23]|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1969", "1989/90", "2025/26"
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


_LISTA = (["1969", "1971", "1975", "1980", "1981"] + [str(a) for a in range(1983, 1990)] + ["1989/90", "1992", "1993",
          "1994/95"] + [str(a) for a in range(1996, 2007)] + [f"{a}/{(a + 1) % 100:02d}" for a in range(2006, 2026)])
# página da temporada (o nome usa o ano do fim); de 1969 a 1999 só 1975 e 1980 têm página, e só com texto ou o topo
_PAG = {"1980": "rwan80"}
_PAG.update({str(a): f"rwan{a % 100:02d}" for a in range(2000, 2007)})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"rwan{(a + 1) % 100:02d}" for a in range(2006, 2009)})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"rwan{a + 1}" for a in range(2009, 2026)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a1 = int(t[:2] + t[-2:]) if "/" in t else int(t)
    return ("Championnat National de 1ère Division" if a1 < 2005 else "Primus National Football League" if a1 < 2014
            else "Turbo King National Football League" if a1 < 2016 else "Azam Rwanda Premier League" if a1 < 2021
            else "Rwanda Premier League")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ 1969 a 2005
# anos só com a classificação incompleta da página (só o topo, às vezes jogos e pontos), sem jogos
_POR["1980"].trechos = []
_POR["1980"].parcial = ("rwan80", 14, 17)      # "Final Table": os 3 primeiros (jogos e pontos), "three more teams played"
_POR["1980"].obs = "a página só traz os três primeiros da tabela final (jogos e pontos): \"three more teams played\""
_POR["2000"].trechos = []
_POR["2000"].parcial = ("rwan00", 14, 18)      # "Top Final Table": os 4 primeiros (jogos e pontos)
_POR["2000"].obs = ("a página só traz os quatro primeiros da tabela final (jogos e pontos): \"Apparently there were 12 "
                    "teams in the league\"")
# 2001: um jogo ("[Aug] Flash Gitarama 0-2 APR") e o topo da tabela final (só os pontos)
_POR["2001"].parcial = ("rwan01", 17, 22)
_POR["2001"].incompleta = "jogos incompletos (só o resultado que a página traz)"
_POR["2001"].obs = ("a página só traz um jogo (Flash x APR, em agosto) e o topo da tabela final (o 1º ao 4º e o 8º, só "
                    "os pontos dos três primeiros); \"9 clubs participated\"")
# 2002: os jogos de três rodadas (22, 25 e 26) e o topo da tabela final; a tabela da rodada 22 (pontos e saldo) não é a
# final
_POR["2002"].parcial = ("rwan02", 57, 62)
_POR["2002"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2002"].obs = ("a página só traz os jogos das rodadas 22, 25 e 26 (incompletas) e o topo da tabela final (o "
                    "Rayon Sports campeão com 61 pontos, o APR com 60, o Kiyovu 3º e o Les Citadins 6º); rebaixados: "
                    "Ntaruka e Umutara")
# 2003: a 1ª fase (turno único de 14 clubes; tabela do meio sem os gols) e os play-offs: o do título (Poule A, a tabela
# completa) e o do rebaixamento (Poule B, só o saldo e os pontos); três jogos conhecidos
_POR["2003"].parcial = ("rwan03", 61, 80)
_POR["2003"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2003"].obs = ("1ª fase em turno único (14 clubes) e dois play-offs: o do título (os 6 primeiros) e o do "
                    "rebaixamento (os 8 últimos); a classificação é a das duas poules (a do rebaixamento só com o saldo "
                    "e os pontos); a página só traz três jogos da 1ª fase")
# 2004: a tabela final com as colunas incompletas e parte dos jogos
_POR["2004"].parcial = ("rwan04", 18, 33)
_POR["2004"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2004"].obs = ("a página só traz parte dos jogos e a tabela final com as colunas incompletas (vitórias, empates e "
                    "derrotas só dos três primeiros; o saldo de alguns)")
# 2005: 151 dos 182 jogos; duas tabelas na página: a "based on known results" (a soma dos jogos conhecidos, sem alguns
# gols) e a "Reported Final Table" (a oficial, que vale: decisão do Guilherme, 23/12)
_POR["2005"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2005"].obs = ("a página traz 151 dos 182 jogos e duas tabelas: a da soma dos jogos conhecidos (\"based on known "
                    "results\", sem alguns gols) e a \"Reported Final Table\", que é a classificação (decisão do "
                    "Guilherme, 23/12)")

# ------------------------------------------------------------------------------------------------ 2006 em diante
# 2011/12: a página só traz a tabela final, sem jogos
_POR["2011/12"].tabelas, _POR["2011/12"].trechos = _POR["2011/12"].trechos, []
_POR["2011/12"].obs = ("a página só traz a tabela final (13 clubes), sem jogos; o Isonga FC (a seleção sub-20) entrou "
                       "durante a temporada; o Nyanza FC caiu (\"apparently because of move Rayon Sports to Nyanza\")")
_POR["2019/20"].obs = ("temporada abandonada em 22/05/2020 por causa da Covid-19, com a tabela depois da 23ª rodada dada "
                       "como final (\"standings after round 23 considered final\"), APR campeão; os 4 jogos da 24ª "
                       "rodada (14/03/2020, depois anulados) ficam de fora (decisão do Guilherme, 23/12)")
_POR["2020/21"].trechos = [("rwan2021", 111, None)]   # a temporada refeita ("Rearranged Season")
_POR["2020/21"].obs = ("a temporada começada em novembro de 2020 foi parada em 12/12 pela Covid-19 e abandonada (os 16 "
                       "jogos ficam de fora: decisão do Guilherme, 23/12); a temporada refeita em maio e junho de 2021 teve "
                       "4 grupos de 4 clubes e dois play-offs de turno único (o do título e o do rebaixamento)")
_POR["2025/26"].obs = ("o Al-Hilal e o Al-Merreikh (Omdurman, Sudão) entraram como convidados depois da 7ª rodada e "
                       "jogaram fora da tabela de rodadas; o Al-Hilal terminou em 1º (\"league champions\"), mas o título "
                       "nacional é do APR, 2º (decisão da federação; decisão do Guilherme, 23/12)")

# 2 pontos por vitória até 1993 (a tabela de 1980 fecha com 2: 15 pontos em 10 jogos); 3 de 1994/95 em diante (a de 2000
# fecha com 3: 52 pontos em 22 jogos); de 1981 a 1993 a página não traz tabela, e vale a mesma regra
for _x in EDICOES:
    if _x.ano_fim <= 1993:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula pelo ano do fim, em duas metades; de 2006/07 em diante os rótulos são os da RSSSF (baixar_ogol.temporada)


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_temp = {x["temporada"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_temp.get(e.temporada)


_liga_ogol()
