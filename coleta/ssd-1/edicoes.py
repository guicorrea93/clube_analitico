"""Edições do campeonato do Sudão do Sul (ssd-1): de 2013 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (9/7/2011), como a lista da RSSSF
(tablesz/zsoedhonours.html, "Number of Titles (10)"): 10 edições, todas com campeão. Até 2024, a fase nacional entre os
campeões regionais ("Championship Tournament" em 2013, "Premier League" em 2014 e 2015, "Champions League" de 2017 a 2019,
"South Sudan National League" em 2023 e 2024); de 2025 em diante, a South Sudan Premier League (14 clubes em pontos
corridos), e a National League vira a 2ª divisão.
Decisões do Guilherme (24/12, opção A em todas):
- o torneio de 2011/12 (Al-Salam, Wau), "unofficial" para a RSSSF, fica de fora;
- 2020 (Champions League cancelada pela Covid-19 antes da fase nacional, sem jogo) fica de fora, como 2016 (cancelada
  antes de começar) e 2012, 2021 e 2022 (sem campeonato nacional); a 2026/27 está em andamento;
- de 2013 a 2024 entra só a fase nacional; as ligas regionais (Juba, Wau, Torit...) ficam de fora (como na cpv-1);
- 2024 entra com o El-Merriekh (Bentiu) campeão e os 24 jogos (a Wikipédia en diz "not held");
- a Premier League de dezembro de 2024 a maio de 2025 tem o rótulo "2025" (RSSSF), e a seguinte "2025/26";
- 2013, 2014 e 2015 entram com o campeão e os jogos que houver ("jogos incompletos");
- o jogo extra de 19/10/2018 (Merikh 3-0 Al-Gadesia, depois do grupo A-A) fica de fora (explicacoes.CORRIGE);
- os clubes de Abyei (área disputada com o Sudão) ficam com o país SSD.

Temporadas: ano civil de 2013 a 2025 (a de 2025 foi de 23/12/2024 a 31/05/2025: ano_inicio 2024, como a "1996" da
sle-1); 2025/26 em duas metades.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (zsoed2013 ... zsoed2026; o número é o ano em que a
temporada termina: zsoed2023 = "South Sudan 2022/23", com a National League de maio de 2023). trechos: [(página, linha
inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão (ler_rsssf.secao); linha final None: a copa
ou outra competição (ler_rsssf.FIM_SEMPRE). O ogol ("Campeonato Sudão do Sul") tem os jogos de 2017, 2019 e 2023 e as
finais de 2015 e 2018: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "ssd-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Tournament|Regional Leagues|National League \d{4})\b|"
              r"list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "2013", "2025", "2025/26"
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


# (temporada, ano de início, ano de fim, página da RSSSF, nome oficial)
_LISTA: list[tuple[str, int, int, str, str]] = [
    ("2013", 2013, 2013, "zsoed2013", "Championship Tournament"),
    ("2014", 2014, 2014, "zsoed2014", "Premier League"),
    ("2015", 2015, 2015, "zsoed2015", "Premier League"),
    ("2017", 2017, 2017, "zsoed2017", "Champions League"),
    ("2018", 2018, 2018, "zsoed2018", "Champions League"),
    ("2019", 2019, 2019, "zsoed2019", "Champions League"),
    ("2023", 2023, 2023, "zsoed2023", "South Sudan National League"),
    ("2024", 2024, 2024, "zsoed2024", "South Sudan National League"),
    ("2025", 2024, 2025, "zsoed2025", "South Sudan Premier League"),
    ("2025/26", 2025, 2026, "zsoed2026", "South Sudan Premier League"),
]
_PAG = {t: pg for t, _, _, pg, _ in _LISTA}
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}

EDICOES: list[Edicao] = [Edicao(t, a0, a1, [(pg, 0, None)], nome) for t, a0, a1, pg, nome in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# --------------------------------------------------------------------------------------------- edições com pouca coisa
# a página traz uns poucos resultados (jogos sem placar, " - ", ficam de fora)
for _t in ("2013", "2014", "2015"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2013"].obs = ("torneio de novembro em Juba e Wau entre campeões das províncias (\"reportedly 11 participants\"; a "
                    "página conhece 10); a página só traz 9 jogos, 6 com placar, e as notas \"Olympic FC (Bentiu) "
                    "qualified for next round\" e \"Atlabara FC (Juba) won tournament\", sem tabela nem final; o \"South "
                    "Sudan Tournament 2013\" de agosto e setembro (a vaga na Copa das Confederações) fica de fora")
_POR["2014"].obs = ("10 clubes em 2 zonas (Juba e Wau) e a fase final de 4 em Wau; a página traz 19 jogos com placar, 3 só "
                    "com o vencedor (\"bt\") e 4 sem resultado, sem tabela")
_POR["2015"].obs = ("12 clubes em 2 zonas, em mata-mata de 19 a 31/12; a página só traz o placar da final (Atlabara 3-1 "
                    "Al-Ghazala); as rodadas anteriores vêm sem resultado")
_POR["2018"].obs = ("10 campeões regionais: o grupo A (em Juba) partido em dois grupos de três, com um desempate no A-B e a "
                    "final do grupo A; o grupo B em Rumbek; a final em Juba. A final (Merikh 1-1 Hilal, 5-6 nos pênaltis) "
                    "foi dada ao Merikh por 2-0 em 24/10 (jogador sem registro), e o resultado de campo voltou a valer em "
                    "30/10")
# 2018: os grupos A1 e A2 ("Group A-A" e "Group A-B" na página: ler_rsssf.linhas), o desempate do A2 (Young Stars e
# Lizira empatados em tudo) e a final do grupo A (o vencedor foi à final contra o vencedor do grupo B)
_POR["2018"].fases = [(r"^Group A2 Playoff\b", "Desempate do grupo A2"), (r"^Group A Final\b", "Final do grupo A"),
                      (r"^Group (A1|A2|B)\s*$", "")]
_POR["2019"].obs = ("14 inscritos (12 jogaram: o Olympic de Bentiu não entrou e o Villa United de Yambio não chegou a Juba), "
                    "3 grupos e o triangular final em Wau")
_POR["2023"].obs = ("13 campeões regionais inscritos (10 jogaram), 3 grupos e o triangular final em Juba, em maio de 2023 "
                    "(página zsoed2023, \"South Sudan 2022/23\")")
_POR["2024"].obs = ("12 campeões regionais, 3 grupos e o triangular final em Wau, em maio de 2024; os três primeiros de cada "
                    "grupo (e o Nile City, melhor 4º) foram para a Premier League de 2025")
_POR["2025"].obs = ("a primeira South Sudan Premier League, de 23/12/2024 a 31/05/2025, toda em Juba (página zsoed2025, "
                    "\"South Sudan 2024/25\"); rótulo \"2025\" como na RSSSF (a Wikipédia en diz \"2024–25\")")
_POR["2025/26"].obs = "14 clubes, de 14/09/2025 a 17/05/2026, todos os jogos em Juba"


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula em duas metades, um ano antes da RSSSF (o "2012/13" é a 2013); o "2025/26" do ogol (208255, vencedor
# Jamus, 0 jogos) é a 2025 da RSSSF; faltam a 2024 e a 2025/26 de verdade
_OGOL_ROTULO = {"2013": "2012/13", "2014": "2013/14", "2015": "2014/15", "2017": "2016/17", "2018": "2017/18",
                "2019": "2018/19", "2023": "2022/23", "2025": "2025/26"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, ""))


_liga_ogol()
