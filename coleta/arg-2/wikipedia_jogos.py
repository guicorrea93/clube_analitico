"""Jogos da Wikipédia em espanhol (data/coleta/arg-2/wikipedia/es_<chave>.txt) das temporadas da Primera Nacional que a
RSSSF ainda não traz (ARG2-013: 2026, D-30): cópia do leitor da arg-3 (coleta/arg-3/wikipedia_jogos.py, que é cópia do da
bol-2: listas "Local / Resultado / Visitante", moldes {{Partido}}, fase pelo título mais fundo, fase_de). As duas ruedas são a
fase regular; o "Torneo reducido" (o 2º acesso) e as fases dentro dele ganham o prefixo "Reducido", como na RSSSF
(ler_rsssf). Diferença da cópia: o título de nível 2 "Final" (a final do título entre os 1ºs das zonas, fora do reducido)
vale a fase "Final", como na arg-2 de 2025.

Desde 24/12/2026 (item 5 do parecer da revisão de 23/12) este arquivo só configura o leitor comum
(coleta/comum-sulamerica/wikipedia_jogos_sul.py): as fases, os torneios e o que a cópia tinha de próprio vão
como parâmetros do Leitor; jogos, _fase, fase_de, grupo_de, _limpa, _celulas e _conhecida continuam aqui para
quem já os importava (wiki_tabelas, ler_rsssf).

Uso: jogos(chave) -> list[Jogo]; python coleta/arg-2/wikipedia_jogos.py <chave> ... (resumo)
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
import wikipedia_jogos_sul as _wjs  # noqa: E402
from rsssf_sul import Jogo  # noqa: E402,F401

PASTA = AQUI.parent.parent / "data" / "coleta" / "arg-2" / "wikipedia"
MESES = _wjs.MESES
_SCORE = _wjs._SCORE
_SIGLA = _wjs._SIGLA
_FORA = r"goleador|referencia|enlaces|bibliograf|fuentes|notas|datos de los clubes|equipos participantes|localizaci|" \
        r"clasificaci[oó]n$|tabla|bonificaci|desarrollo|antecedentes|sistema|hitos|clubes inscritos|estad[ií]sticas|" \
        r"campe[oó]n|p[uú]blico|asistencia|reclasificaci"

# título de seção -> fase do pacote ("" = fase de pontos corridos; None = título que não muda a fase)
PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
FORA_ESCOPO = "__fora__"   # séries com clubes da 3ª divisão (Segunda B): fora do escopo, como os playoffs da arg-2
ANO = 0   # (o ano da página em leitura; não usado na arg-3)
FASES = [
    (r"promoci[oó]n y permanencia|^permanencia$", FORA_ESCOPO),
    (r"torneo reducido|^reducido", "Reducido"),
    (r"primera rueda|segunda rueda|^resultados$|fase regular|^torneo$|todos contra todos", ""),
    (r"^primera fase", "Reducido: 1ª fase"), (r"^segunda fase", "Reducido: 2ª fase"),
    (r"octavos", "Reducido: oitavas de final"), (r"cuartos", "Reducido: quartas de final"),
    (r"^semifinal", "Reducido: semifinal"), (r"^final(es)?$", "Reducido: final"),
    (r"desempate", "Desempate do título"),
]
_TORNEIOS = ("Apertura", "Clausura")

CHAVEAMENTO: set[str] = set()   # (bol-2: 2026; na arg-3 as listas têm todos os jogos)

_L = _wjs.Leitor("arg-2", PASTA, FASES, _TORNEIOS, modo="fase_de", fora=_FORA, matriz_diag=True, ano_fim=True, cab_visita=True, bol2=True, final_nivel2=True, chaveamento=CHAVEAMENTO)


def _fase(titulo: str) -> str | None:
    _L.ano = ANO
    return _L._fase(titulo)


def fase_de(tit: dict[int, str]) -> str:
    _L.ano = ANO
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
    global ANO
    ANO = int(chave[:4])
    _L.pasta = PASTA   # (quem troca o PASTA do módulo continua valendo)
    return _L.jogos(chave)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        js = jogos(a)
        print(a, len(js), "jogos", dict(Counter((j.fase, j.grupo) for j in js)))
