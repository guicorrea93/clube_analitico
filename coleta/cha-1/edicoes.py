"""Edições do campeonato nacional do Chade (cha-1): de 1961/62 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões): o campeonato nacional
(Championnat National, LINAFOOT, Championnat National Intégral), como a lista da RSSSF (tablest/tsjachamp.html, "Number of
Titles (32 known)"): 34 edições, 32 com campeão e 2 sem campeão (2016 e 2017, abandonadas). Decisões do Guilherme:
- 2010, 2011, 2012 e 2014 (só os campeões da liga de N'Djaména, que a Wikipédia en conta como nacionais) ficam de fora:
  a RSSSF diz "not held" e cita o campeão do Chari-Baguirmi entre parênteses; a liga de N'Djaména é regional;
- 2001/02 e 2002/03 (campeão desconhecido) e 2003/04 (não disputado; a Wikipédia en e o ogol dão o Renaissance) ficam de
  fora; também os outros anos "unknown" (1962/63, 1963/64, 1966/67 a 1970/71, 1973/74 a 1977/78, 1986/87) e os não
  disputados (1978 a 1986, 2021, 2024 e 2025);
- 2016 e 2017 entram sem campeão, com o que a RSSSF põe sob o "Championnat National": em 2016 a 1ª fase da Zona de
  N'Djaména (a LINAFOOT foi suspensa por falta de dinheiro); em 2017 a fase de zonas e a fase final até o abandono;
- os títulos antigos (1961/62 a 2000/01), que a RSSSF diz serem talvez da liga de N'Djaména, entram como a lista os dá,
  só com o campeão;
- rótulos como a lista da RSSSF: duas metades até 2000/01, ano civil de 2005 a 2008, 2009/10, 2013, 2014/15 (a LINAFOOT
  2015, jogada em 2015), ano civil de 2016 a 2023 (a página tsja2020 se chama "Chad 2019/20" e a tsja2023 "Chad 2022/23",
  mas a lista diz 2020 e 2023) e 2025/26;
- 2019: as datas da RSSSF (9 a 25 de junho); o ogol tem o mesmo dia em outubro;
- 2014/15: o campeão, os 14 resultados conhecidos e a classificação final só com os pontos;
- clubes homônimos de cidades diferentes ficam separados, com a cidade no nome (clubes_cha.py);
- de 2018 a 2023, a RSSSF é a base dos jogos e o ogol a conferência.
A 2026/27 (em andamento) fica de fora. Não há era colonial (independência em 11/08/1960). As ligas regionais (a de
N'Djaména ou do Chari-Baguirmi, as zonas das "Regional Leagues"), as copas e a 2ª divisão ficam de fora.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (tsja05, tsja06, tsja08, tsja09, tsja2013, tsja2014,
tsja2016 a tsja2020, tsja2022, tsja2023 e tsja2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0:
logo depois do título da fase nacional ("Championnat National Intégral 2018", "Championnat National 2025/26"; o último
dos 40 primeiros, porque o topo repete os títulos num índice); linha final None: a copa, a supercopa, as ligas regionais ou
a navegação do fim da página (ler_rsssf.FIM_SEMPRE). O ogol ("Campeonato do Chade") tem os jogos de 2013 (a final) e de
2018 a 2023: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "cha-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Supercoupe|Super Coupe|Tournoi|Regional Leagues|"
              r"Première Division|Deuxième Division)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1961/62", "2005", "2025/26"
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


# os anos com campeão conhecido da lista da RSSSF, mais 2016 e 2017 (abandonados)
_LISTA = (["1961/62", "1964/65", "1965/66", "1971/72", "1972/73"]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(1987, 2001)]
          + ["2005", "2006", "2007", "2008", "2009/10", "2013", "2014/15", "2016", "2017", "2018", "2019", "2020", "2022",
             "2023", "2025/26"])
# página da RSSSF de cada edição com jogos (as outras só têm o campeão da lista)
_PAG = {"2009/10": "tsja09", "2013": "tsja2013", "2014/15": "tsja2014", "2016": "tsja2016", "2017": "tsja2017",
        "2018": "tsja2018", "2019": "tsja2019", "2020": "tsja2020", "2022": "tsja2022", "2023": "tsja2023",
        "2025/26": "tsja2026"}
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a = int(t[:4])
    return ("Championnat National" if a < 2014 else "Ligue Nationale de Football (LINAFOOT)" if a < 2016 else
            "Championnat National (LINAFOOT)" if a < 2018 else "Championnat National Intégral" if a < 2024 else
            "Championnat National")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    return Edicao(t, a0, a1, [(_PAG[t], 0, None)] if t in _PAG else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------- só o campeão (1961/62 a 2008)
for _t in ("1961/62", "1964/65", "1965/66", "1971/72", "1972/73"):
    _POR[_t].obs = ("a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos \"presumably refer to "
                    "winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league\" "
                    "(decisão do Guilherme: entram como a lista os dá)")
for _a in range(1987, 2001):
    _POR[f"{_a}/{(_a + 1) % 100:02d}"].obs = ("a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz "
                                              "que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão "
                                              "do Guilherme: entram como a lista os dá)")
_POR["1987/88"].obs += ("; a nota [*1] da lista cita uma notícia de que o Elect-Sport ganhou a final da Ligue de Chari "
                        "Baguirmi contra o Renaissance (1-0, 30/07/1988)")
_POR["2005"].obs = ("a página da RSSSF (tsja05) só traz o campeão nacional (\"National champions: Renaissance FC "
                    "(N'Djaména)\") e o jogo da Zona 6 (Sarh) do inter-regiões, que classifica para a fase nacional")
_POR["2006"].obs = ("a página da RSSSF (tsja06) só traz o campeão nacional (\"National champions: Renaissance FC "
                    "(N'Djaména)\") e os jogos da Zona 6 (Sarh) do inter-regiões")
_POR["2007"].obs = "a RSSSF só traz o campeão (não há página da temporada: a tsja07 dá 404)"
_POR["2008"].obs = ("a página da RSSSF (tsja08) só traz os 13 classificados das ligas regionais e o campeão "
                    "(\"National Championship [Nov 20 - Dec 1] Champions: Elect Sport (N'Djamena)\"), sem jogos")

# ------------------------------------------------------------------------------------------- jogos (2009/10 em diante)
_TRECHOS = {
    "2009/10": [("tsja09", 20, 32)],     # "National Championship": 1 jogo da 1ª rodada e a final (sem a liga de N'Djaména)
    "2013": [("tsja2013", 24, 35)],      # "Championnat National": só a final (sem a Coupe Nationale)
    "2014/15": [("tsja2014", 48, 87)],   # os resultados conhecidos (sem o "Top of Table" e a "Final Ranking")
    "2016": [("tsja2016", 29, 91)],      # a 1ª fase, Zona de N'Djaména (a fase final não foi jogada)
    "2017": [("tsja2017", 27, 269)],     # a fase de zonas e a fase final até o abandono
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr
_POR["2009/10"].incompleta = "jogos incompletos (só um jogo da 1ª rodada e a final)"
_POR["2009/10"].obs = ("a página da RSSSF (tsja09, \"National Championship\") só traz um jogo da 1ª rodada (ASLAD de "
                       "Moundou 5-2 AS Mairie de Moussoro, 27/12/2009) e a final (Gazelle 3-1 Renaissance d'Abéché, "
                       "03/01/2010)")
_POR["2013"].incompleta = "jogos incompletos (só a final)"
_POR["2013"].obs = ("a página da RSSSF só traz a final (Foullah Edifice 1-0 AS Clando de Bébédjia, 24/11) de um torneio "
                    "de 12 clubes jogado de 17 a 24/11 em N'Djaména; o Elect-Sport d'Abéché foi um dos outros "
                    "participantes")
_POR["2014/15"].incompleta = "jogos incompletos (só 14 resultados conhecidos e a classificação final só com os pontos)"
_POR["2014/15"].parcial = ("tsja2014", 93, 107)   # "Final Ranking": a posição e os pontos
_POR["2014/15"].obs = ("a LINAFOOT 2015, 1ª edição com 12 clubes (de 07/02/2015; parada por falta de dinheiro e retomada "
                       "em agosto): a página só traz 14 resultados (quase todos do Renaissance de N'Djaména) e a "
                       "classificação final só com os pontos (Gazelle 54); \"later, the federation decided to inscribe Ascot "
                       "and Renaissance for the African club competition following a controversy over a Gazelle player with "
                       "contracts with two clubs\" (a Wikipédia en diz que o AS CotonTchad chegou a ser proclamado campeão e "
                       "depois o título voltou ao Gazelle); fica o Gazelle da lista")
_POR["2016"].cancelada = ("LINAFOOT 2016 suspensa por falta de dinheiro (\"competition suspended for financial reasons\") "
                          "depois da 1ª fase da Zona de N'Djaména, sem a fase final; sem campeão (a lista da RSSSF: "
                          "\"abandoned\")")
_POR["2016"].obs = ("só a Zona de N'Djaména da 1ª fase tem jogos (15 e 1 não jogado; o Gazelle em 1º); a tabela da "
                    "página é a classificação")
_POR["2017"].cancelada = ("Championnat National 2016/17 abandonado na fase final (\"tournament apparently abandoned\"); sem "
                          "campeão (a lista da RSSSF: \"abandoned\")")
_POR["2017"].obs = ("a fase de zonas (Zona 1, N'Djaména, completa; Zonas 2 e 3 com poucos jogos) e a fase final de 11 "
                    "clubes até o abandono, com a tabela dos resultados conhecidos (AS CotonTchad de N'Djaména em 1º); "
                    "o Gazelle foi excluído no início da fase final; os 11 da fase final jogaram o campeonato de 2018 com "
                    "o Gazelle")
_POR["2018"].obs = "dois grupos de 6, semifinais, disputa do 3º lugar e final (15/09 a 07/10/2018)"
_POR["2019"].obs = ("dois grupos de 6 e a final (09 a 25/06/2019, as datas da RSSSF; o ogol tem os mesmos dias em "
                    "outubro, decisão do Guilherme: ficam as da RSSSF)")
_POR["2020"].obs = ("dois grupos de 6 e a final (27/09 a 08/10/2020, todos os jogos em N'Djaména; a página da RSSSF se "
                    "chama \"Chad 2019/20\", a lista diz 2020); o Foullah Edifice perdeu todos os jogos por W.O. (um "
                    "jogador com duas licenças); dois jogos da 5ª rodada do grupo B sem resultado")
_POR["2022"].obs = "dois grupos de 6 e a final (03 a 17/07/2022, todos os jogos em N'Djaména)"
_POR["2023"].obs = ("dois grupos de 6 e a final (12 a 23/07/2023; a página da RSSSF se chama \"Chad 2022/23\", a lista "
                    "diz 2023)")
_POR["2025/26"].obs = ("liga nacional de 12 clubes em pontos corridos (13/12/2025 a 06/06/2026), \"which replaced the "
                       "championship playoff of 2025\"; o Foullah Edifice de Moussoro foi ao play-off do rebaixamento "
                       "(resultado não publicado) e o Scorpion caiu")


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula pelo ano do fim ("1962" é a 1961/62); não tem a 2014/15 nem a 2025/26
def _rotulo_ogol(t: str) -> str:
    return str(int(t[:2] + t[-2:]) if "/" in t else int(t))


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        if e.temporada not in ("2014/15", "2025/26"):
            e.ogol_id = por_nome.get(_rotulo_ogol(e.temporada))


_liga_ogol()
