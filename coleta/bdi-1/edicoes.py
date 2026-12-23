"""Edições do campeonato nacional do Burundi (bdi-1): de 1963 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (1/7/1962), como a lista da RSSSF
(tablesb/buruchamp.html, "Number of Titles (61)"): 62 edições, 61 com campeão. Decisões do Guilherme (23/12, opção A):
- 1973 e 1993 ("no championship" na RSSSF) ficam de fora; 2003 (liga interrompida no fim de agosto por conflito entre a
  federação e os clubes, "abandoned") entra sem campeão, com os 7 jogos que a página traz;
- de 2005 a 2007 entra só a fase nacional (2005: a final; 2006: semifinais e final; 2007: grupos, semifinais e final),
  como no precedente de Cabo Verde; a liga de Bujumbura e a do Interior ficam na observação;
- em 2001 e 2004 a edição é a liga de Bujumbura (o vencedor dela é o campeão que a RSSSF conta); o "Championnat
  National pour équipes de l'Intérieur" de 2001 (Muyinga) fica de fora, como competição paralela;
- os rótulos seguem os títulos das páginas da RSSSF: ano civil de 1963 a 2010 e duas metades de 2010/11 a 2025/26 (o
  2010, de 24/12/2009 a junho de 2010, e o 2010/11 são edições distintas, como na RSSSF); a 2026/27 (em andamento) fica
  de fora;
- Maniema e Maniema Fantastique são um clube só (7 títulos), como a RSSSF; TP Bata (1971) é o Vital'ô e LLB Académic é
  o LLB S4A;
- o vice vem da RSSSF onde houver (tabelas de 2010 em diante, a nota [*2] da lista e os topos de tabela de antes), com
  uma fonte só antes de 2017/18 (nenhuma Wikipédia traz vice).
Ficam de fora a copa, a supercopa, a Ligue B e as divisões de baixo, os torneios de reconciliação e as copas de 2004.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (buru97 ... buru09, buru2010 ... buru2026; de 1963 a
1996 não há página: só o campeão). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do
título "Ligue A" (2010 em diante); linha final None: a Ligue B, a copa ou outra competição (FIM_SEMPRE). O ogol ("Liga do
Burundi") tem os jogos de 2017/18 em diante e 5 jogos de 1999: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bdi-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: a copa, a Ligue B ou outra competição (as notas
# "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Coupe|Ligue B|Second Level|Division|Tournoi|Lower Levels)\b|"
              r"list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1963", "2010", "2010/11"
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


_LISTA = ([str(a) for a in range(1963, 2011) if a not in (1973, 1993)]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(2010, 2026)])
_PAG = {str(a): f"buru{a % 100:02d}" for a in range(1997, 2010)}
_PAG["2010"] = "buru2010"
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"buru{a + 1}" for a in range(2010, 2026)})
# rótulo da lista de campeões da RSSSF (o ano do fim) -> rótulo da edição: 2011 é a 2010/11 ... 2026 é a 2025/26
ROTULO_LISTA: dict[str, str] = {str(a + 1): f"{a}/{(a + 1) % 100:02d}" for a in range(2010, 2026)}


def _nome(a: int) -> str:
    return "Ligue A" if a >= 2008 else "Championnat National"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "") if a0 >= 2010 else ""
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ trechos de 1997 a 2009
# a 1ª divisão de cada página (linhas da página), sem a copa, a Ligue B e as divisões de baixo
_TRECHOS = {
    "1997": [("buru97", 12, 27)],    # "Premier Division": os resultados conhecidos
    "1998": [("buru98", 12, 21)],    # "Premier Division (possibly playoff section)": 2 jogos
    "1999": [("buru99", 12, 36)],    # "Premier Division": semifinais e final
    "2003": [("buru03", 19, 43)],    # "Championnat National de 1ère Division (Ligue A)": rodadas 1 e 11
    # (a liga de Bujumbura, "presumably identical to national championship": os jogos de abril sob "Championnat National"
    # e sob "Championnat de la Fédération de Football de Bujumbura"; os "Reconciliation Matches" ficam de fora)
    "2004": [("buru04", 31, 57)],
    "2005": [("buru05", 13, 23)],    # "Championnat National": a final da fase nacional
    "2006": [("buru06", 55, 76)],    # "National Championship 2006": semifinais e final
    "2007": [("buru07", 133, 194)],  # "National Championship Playoff": grupos, semifinais e final
    "2008": [("buru08", 12, 248)],   # "Championnat National de la Ligue A"
    "2009": [("buru09", 13, 218)],   # "Championnat National de la Ligue (Primus Ligue)"
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr

# classificação incompleta da página (só a ordem, às vezes jogos e pontos)
_POR["1998"].parcial = ("buru98", 21, 25)    # "Table": os 3 primeiros, sem números
_POR["2000"].parcial = ("buru00", 12, 17)    # "Top of Final Table": os 3 primeiros
_POR["2001"].parcial = ("buru01", 15, 21)    # "Top of Final Table": os 4 primeiros, com os pontos
_POR["2004"].parcial = ("buru04", 57, 62)    # "Final Ranking (Jul 11)": os 4 primeiros
_POR["2008"].parcial = ("buru08", 240, 246)  # "Top Final Table": os 2 primeiros com a campanha e o 3º e o 4º
_POR["2009"].parcial = ("buru09", 165, 182)  # "Reported Table (rd 22)": a última tabela da página (26 rodadas)

# anos com só parte dos jogos
for _t in ("1997", "1998", "1999", "2004", "2005", "2006", "2007", "2008", "2009"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2003"].incompleta = "jogos incompletos: só as rodadas 1 e 11, que a página traz"
_POR["2003"].cancelada = ("liga interrompida no fim de agosto por um conflito entre a federação e os presidentes dos "
                          "clubes (\"league interrupted towards the end of August\"), sem campeão (\"abandoned\")")

for _x in EDICOES:
    if _x.ano_inicio <= 1996:
        _x.obs = "a RSSSF não tem página da temporada: só o campeão da lista"
for _t in ("1970", "1972", "1974", "1978", "1982", "1989", "1991"):
    _POR[_t].obs = ("a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] (\"Vital'ô finished "
                    "second\")")
_POR["1977"].obs = ("a RSSSF não tem página da temporada: só o campeão da lista; o Vital'ô foi desclassificado (\"Vital'ô "
                    "were disqualified due to 'affaire Tchambala'\")")
_POR["1997"].obs = "a página só traz seis resultados de junho e o campeão (Maniema)"
_POR["1998"].obs = ("a página só traz dois jogos de novembro (\"possibly playoff section\") e a ordem dos três primeiros "
                    "(Vital'ô, Inter Star e Elite)")
_POR["1999"].obs = ("a página só traz a fase final (semifinais em ida e volta e a final); o jogo do 3º lugar (Maniema x "
                    "Inter Star) não foi jogado: o Inter Star não apareceu, em protesto contra a semifinal")
_POR["2000"].obs = ("a página só traz os três primeiros (Vital'ô, Atlético Olympique e Arabica) e os outros participantes: "
                    "Chanic, Inter Star, Elite, Etoile Filante, Maniema/Fantastique Express, Muzinga e Prince Louis")
_POR["2001"].obs = ("a liga de Bujumbura (9 clubes, \"apparently restricted to (environs of) Bujumbura\"), da qual a "
                    "página só traz os quatro primeiros, com os pontos; o \"Championnat National pour équipes de "
                    "l'Intérieur\" (Muyinga FC campeão, 1-0 sobre o Delta Star na final) fica de fora, como competição "
                    "paralela")
_POR["2002"].obs = ("a página só traz o campeão (\"Apparently Muzinga won the league title\"): o campeonato foi adiado por "
                    "um conflito entre a federação e 8 clubes, e \"some sort of competition may have been carried out "
                    "at the end of the year\"")
_POR["2003"].obs = ("liga de 12 clubes de Bujumbura; o campeonato do Interior (16 clubes) não está na página; a 2ª "
                    "divisão repete o FC Touba 2-0 Lorenzia da 1ª rodada")
_POR["2004"].obs = ("a liga de Bujumbura (\"presumably identical to national championship\"): a página só traz cinco "
                    "jogos de abril e os quatro primeiros da classificação final (11/7); os \"Reconciliation Matches\" "
                    "de março ficam de fora")
_POR["2005"].obs = ("fase nacional entre os quatro primeiros da liga de Bujumbura e quatro clubes do Interior, da qual a "
                    "página só traz a final; a liga de Bujumbura (Ligue A, 8 clubes, com alguns jogos e o líder em maio, "
                    "Prince Louis) fica de fora")
_POR["2006"].obs = ("fase nacional entre o campeão e o vice de Bujumbura (Vital'ô e Prince Louis) e das províncias "
                    "(Freedom e Zèbres): a página traz as semifinais de ida e a final, e só o confronto das de volta; a "
                    "liga de Bujumbura (Ligue A, com o Vital'ô em 1º, 26 pontos, em 29/10) fica de fora")
_POR["2007"].obs = ("fase nacional entre os quatro primeiros do grupo de Bujumbura e do Interior (2 grupos de 4, "
                    "semifinais e final); os grupos de Bujumbura (Vital'ô 1º, 34 pontos em 14 jogos) e do Interior "
                    "(Wazee 1º, 25 pontos em 12 jogos) ficam de fora; as tabelas dos grupos da fase nacional não "
                    "trazem os gols")
_POR["2008"].obs = ("liga de 16 clubes e 30 rodadas: a página traz parte dos jogos, a tabela depois da 28ª rodada (só os "
                    "pontos, do 4º em diante; Santos rebaixado) e os quatro primeiros da final (Inter Star 76 pontos, "
                    "Vital'ô 75, Flamingo e Atlético Olympique)")
_POR["2009"].obs = ("liga de 14 clubes e 26 rodadas: a página traz parte dos jogos até a 24ª rodada e o campeão "
                    "(Vital'ô); a classificação é a tabela depois da 22ª rodada (\"Reported Table (rd 22)\"), a última "
                    "da página")
_POR["2013/14"].obs = ("um jogo não foi disputado (\"remaining match not played\"): Les Guêpiers du Lac (o Bujumbura City) x "
                        "Inter Star, que fica no pacote como não jogado")

# pontos: as tabelas de 2001 em diante fecham com 3 por vitória (2001: 38 pontos em 16 jogos; 2005 a 2007: 13 em 5, 16 em
# 7, 34 em 14); antes não há tabela com números, e vale a regra das ligas vizinhas (Ruanda: 2 pontos até 1993)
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
