"""Jogos da Wikipédia em espanhol (data/coleta/ecu-3/wikipedia/es_<chave>.txt, "Segunda Categoría de Ecuador <ano>", só a
etapa nacional): cópia do leitor da ecu-2 (da col-1). ecu-3: as zonas de 2012-2019 ("Zona 1", com ou sem "Grupo A") são a 1ª
fase (o grupo vai em ler_rsssf); o título de nível 2 "Etapa nacional" / "Fase nacional" / "Fases finales" (2020-2026) sai e
as fases vêm do nível 3; os mata-matas de 2020-2025 vêm em tabela de chaves ("Local en la ida | Global | Local en la vuelta |
Ida | Vuelta"), dois jogos por chave.

As páginas não têm modelo único; o leitor aceita os dois formatos que aparecem:
- lista: tabela com colunas "Local / Resultado / Visitante" (às vezes "Equipo Local"), com "Fecha N" no título da tabela
  ou da seção (a data da rodada vem no título da seção: "Fecha 3 — 18 de febrero de 1962");
- matriz: tabela de confrontos, com as siglas dos clubes no cabeçalho ("[[América de Cali|AME]]") e o mandante na linha.
Numa mesma seção com lista e matriz, fica a lista (a matriz repete os jogos).

A fase vem do título de seção de nível 2 ("Torneo Apertura", "Cuadrangulares semifinales", "Hexagonal final"), o grupo do
título "Grupo A". Placar com o do tribunal entre parênteses ("2 - 2 (0-1)") vale o do tribunal (awd), com o de campo na nota.
Devolve rsssf_sul.Jogo com texto "wiki-es_<chave>:<linha>".

Desde 24/12/2026 (item 5 do parecer da revisão de 23/12) este arquivo só configura o leitor comum
(coleta/comum-sulamerica/wikipedia_jogos_sul.py): as fases, os torneios e o que a cópia tinha de próprio vão
como parâmetros do Leitor; jogos, _fase, fase_de, grupo_de, _limpa, _celulas e _conhecida continuam aqui para
quem já os importava (wiki_tabelas, ler_rsssf).

Uso: jogos(chave) -> list[Jogo]; python coleta/ecu-3/wikipedia_jogos.py <chave> ... (resumo)
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
import wikipedia_jogos_sul as _wjs  # noqa: E402
from rsssf_sul import Jogo  # noqa: E402,F401

PASTA = AQUI.parent.parent / "data" / "coleta" / "ecu-3" / "wikipedia"
MESES = _wjs.MESES
_SCORE = _wjs._SCORE
_SIGLA = _wjs._SIGLA
_FORA = r"goleador|referencia|enlaces|bibliograf|fuentes|notas|datos de los clubes|equipos participantes|localizaci|" \
        r"clasificaci[oó]n$|tabla|bonificaci|desarrollo|antecedentes|sistema|hitos|clubes inscritos|estad[ií]sticas|" \
        r"campe[oó]n|p[uú]blico|asistencia|reclasificaci|equipos clasificados|cuadro|mejor segundo|promedios|evoluci"

# título de seção -> fase do pacote ("" = fase de pontos corridos)
PROMOCAO = "Desempate da promoção (contra a 2ª divisão)"
FASES = [
    # ecu-3 (antes das gerais): 2026 "Fase de grupos" / "Fase de clasificación" / "Fase final"; mata-matas de 2020-2025
    (r"^fase de grupos", ""), (r"^fase de clasificaci[oó]n", "Segunda fase"),
    (r"^primera ronda|treintaidosavos", "Trinta e dois avos de final"), (r"dieciseisavos", "Dezesseis avos de final"),
    (r"todos contra todos|^resultados|primera vuelta|segunda vuelta|fase regular|campeonato$|^torneo$|^posiciones|^fixture|"
     r"nonagonales|fase de grupos|primera fase", ""),
    (r"^primera etapa", "Primera etapa"), (r"^segunda etapa", "Segunda etapa"), (r"^[uú]nica etapa", ""),
    (r"^torneo apertura|^apertura", "Apertura"), (r"^torneo finalizaci[oó]n|^finalizaci[oó]n", "Finalización"),
    (r"serie de promoci[oó]n|promoci[oó]n", PROMOCAO), (r"repechaje", "Desempate do acesso"),
    (r"segundo lugar|subcampe", "Desempate do 2º lugar"), (r"gran final 2021", "Desempate do título (final extra)"),
    (r"^fase final", "Fase final"),   # 2011: mata-mata de cada torneio (quartas e semifinais juntas)
    (r"octavos", "Oitavas de final"), (r"cuartos", "Quartas de final"), (r"^semifinal", "Semifinal"),
    (r"cuadrangulares semifinales|cuadrangulares$", "Quadrangulares semifinais"), (r"cuadrangular final", "Quadrangular final"),
    (r"hexagonal", "Hexagonal final"), (r"octogonal", "Octogonal final"), (r"pentagonal", "Pentagonais"),
    (r"triangular", "Triangulares"), (r"desempate", "Desempate do título"), (r"^final|gran final", "Final"),
]
_TORNEIOS = ("Apertura", "Finalización", "Primera etapa", "Segunda etapa")

NACIONAL = r"^(etapa nacional|fase nacional|fases finales)$"

# Identidade pelo artigo linkado (item 5 do parecer de 23/12/2026; ECU3-003 e ECU3-004): o nome curto da página junta
# clubes diferentes; o artigo diz qual é. O nome de destino é um que o clube() do clubes_ecu3.py resolve para ele mesmo no ano
# (parte de identidade de 24/12/2026: cadastros e regras novas no clubes_ecu3.py).
PELO_LINK = {
    "América Sporting Club": "América de Ambato",     # 2017 e 2018: "América" com a bandeira de Tungurahua (não o de Quito)
    "Rocafuerte Sporting Club": "Rocafuerte SC",      # 2013 e 2018: o de Esmeraldas (o Rocafuerte FC é o de Guayaquil)
    # ECU3-002: dois Patria em 2025 e 2026: o Club Sport Patria (Guayaquil, campeão de 2026) e o de Los Ríos (grupo C de 2026)
    "Club Social, Cultural y Deportivo Patria": "Patria (Los Ríos)",
    "Club Deportivo Brasilia": "Brasilia (Cotopaxi)",                   # ECU3-006: 2014, bandeira de Cotopaxi
    "Club Deportivo Politécnico de Manabí": "Politécnico de Manabí",    # ECU3-005: 2023, 2025, 2026 (não o de Quito)
    "Club Deportivo Santo Domingo": "Deportivo Santo Domingo",          # ECU3-007: 2026 (não a Sociedad Deportivo)
    "La Cantera Fútbol Club": "La Cantera (Imbabura)",                  # 2024, bandeira de Imbabura
    "La Cantera de Pastaza": "La Cantera",                              # 2023-2025 (o "La Cantera" da Copa Ecuador)
    # ECU3-023: o "Primero de Mayo" de 2013 e 2018 é o de Bolívar (bandeira); o de 2020-2025 é o de Yantzaza
    "Club Social, Cultural y Deportivo Primero de Mayo": "Primero de Mayo (Bolívar)",
}

_L = _wjs.Leitor("ecu-3", PASTA, FASES, _TORNEIOS, modo="col2", fora=_FORA, limpa_rsplit=False, limpa_auf=True, limpa_link='ecu3',
                 chaves_ecu3=True, sobe=NACIONAL, pelo_link=PELO_LINK)


def _fase(titulo: str) -> str | None:
    return _L._fase(titulo)


def fase_de(tit: dict[int, str]) -> str:
    return _L.fase_de(tit)


def grupo_de(tit: dict[int, str]) -> str:
    return _L.grupo_de(tit)


def _conhecida(titulo: str) -> bool:
    return _L._conhecida(titulo)


def _limpa(c: str) -> str:
    return _L._limpa(c)


def _alvo(c: str) -> str | None:
    return _L._alvo(c)


def _celulas(linha: str) -> list[str]:
    return _L._celulas(linha)


def sobe(tit: dict[int, str]) -> dict[int, str]:
    """ecu-3: sob "Etapa nacional" / "Fase nacional" / "Fases finales" (nível 2), os títulos sobem um nível."""
    return _L.sobe_tit(tit)


def jogos(chave: str) -> list[Jogo]:
    _L.pasta = PASTA   # (quem troca o PASTA do módulo continua valendo)
    return _L.jogos(chave)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        js = jogos(a)
        print(a, len(js), "jogos", dict(Counter((j.fase, j.grupo) for j in js)))
