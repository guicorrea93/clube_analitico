"""Jogos da Wikipédia em espanhol (data/coleta/par-3/wikipedia/es_<chave>.txt): cópia do leitor da par-2 (que veio da ecu-2 e da col-1),
com o que as páginas da División Intermedia pedem: rodada em "Jornada N" (além de "Fecha N"), data na coluna "Día", placar
dentro de link externo ("[https://... 2 - 2]", 2022-2025) e matriz com as siglas sem link no cabeçalho («12O», 2011: a
sigla de cada coluna é o clube da linha na mesma posição).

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

Uso: jogos(chave) -> list[Jogo]; python coleta/col-1/wikipedia_jogos.py <chave> ... (resumo)
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
import wikipedia_jogos_sul as _wjs  # noqa: E402
from rsssf_sul import Jogo  # noqa: E402,F401

PASTA = AQUI.parent.parent / "data" / "coleta" / "par-3" / "wikipedia"
MESES = _wjs.MESES
_SCORE = _wjs._SCORE
_SIGLA = _wjs._SIGLA
_FORA = r"goleador|referencia|enlaces|bibliograf|fuentes|notas|datos de los clubes|equipos participantes|localizaci|" \
        r"clasificaci[oó]n$|tabla|bonificaci|desarrollo|antecedentes|sistema|hitos|clubes inscritos|estad[ií]sticas|" \
        r"campe[oó]n|p[uú]blico|asistencia|reclasificaci"

# título de seção -> fase do pacote ("" = fase de pontos corridos)
PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
FASES = [
    (r"repechaje por el subcampeonato", "Desempate do acesso"),   # par-2 (2018): antes de "campeonato$" (fase regular)
    (r"todos contra todos|^resultados|primera vuelta|segunda vuelta|^rueda \d|fase regular|campeonato$|^torneo$|^posiciones|^fixture|"
     r"nonagonales|fase de grupos|primera fase", ""),
    (r"^primera etapa", "Primera etapa"), (r"^segunda etapa", "Segunda etapa"), (r"^[uú]nica etapa", ""),
    (r"^torneo apertura|^apertura", "Apertura"), (r"^torneo finalizaci[oó]n|^finalizaci[oó]n", "Finalización"),
    (r"serie de promoci[oó]n|promoci[oó]n", PROMOCAO),
    (r"permanencia", "Desempate do rebaixamento"),   # par-2 (2016): "Repechaje por la permanencia"
    (r"repechaje", "Desempate do acesso"),   # par-2 (2018): "Repechaje por el subcampeonato" (o 2º lugar sobe)
    (r"segundo lugar|subcampe", "Desempate do 2º lugar"), (r"gran final 2021", "Desempate do título (final extra)"),
    (r"^fase final", "Fase final"),   # 2011: mata-mata de cada torneio (quartas e semifinais juntas)
    (r"octavos", "Oitavas de final"), (r"cuartos", "Quartas de final"), (r"^semifinal", "Semifinal"),
    (r"cuadrangulares semifinales|cuadrangulares$", "Quadrangulares semifinais"), (r"cuadrangular final", "Quadrangular final"),
    (r"hexagonal", "Hexagonal final"), (r"octogonal", "Octogonal final"), (r"pentagonal", "Pentagonais"),
    (r"triangular", "Triangulares"), (r"desempate", "Desempate do título"), (r"^final|gran final", "Final"),
]
_TORNEIOS = ("Apertura", "Finalización", "Primera etapa", "Segunda etapa")

_L = _wjs.Leitor("par-3", PASTA, FASES, _TORNEIOS, modo="col2", fora=_FORA, limpa_rsplit=False, limpa_auf=True, limpa_link='par2', jornada=True, coluna_dia=True, siglas_ordem=True, partidos_na_linha=True, tpl_encadeado=True, tpl_campo_sem_barra=True, col2_desempate=True)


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


def jogos(chave: str) -> list[Jogo]:
    _L.pasta = PASTA   # (quem troca o PASTA do módulo continua valendo)
    return _L.jogos(chave)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        js = jogos(a)
        print(a, len(js), "jogos", dict(Counter((j.fase, j.grupo) for j in js)))
