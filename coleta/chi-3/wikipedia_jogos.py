"""Jogos da Wikipédia em espanhol (data/coleta/chi-3/wikipedia/es_<chave>.txt): cópia do leitor da chi-2 (que veio da ven-2; 3º nível chileno: "Local / Resultado / Visita", data sem ano em temporada de dois
anos) com as fases da 2ª divisão venezuelana (torneio no prefixo: "Apertura: Final"; fase pelo título mais fundo, fase_de; séries com a
3ª divisão fora, FORA_ESCOPO) e a matriz de siglas sem link com a diagonal ("X" ou célula pintada).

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

Uso: jogos(chave) -> list[Jogo]; python coleta/chi-3/wikipedia_jogos.py <chave> ... (resumo)
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
import wikipedia_jogos_sul as _wjs  # noqa: E402
from rsssf_sul import Jogo  # noqa: E402,F401

PASTA = AQUI.parent.parent / "data" / "coleta" / "chi-3" / "wikipedia"
MESES = _wjs.MESES
_SCORE = _wjs._SCORE
_SIGLA = _wjs._SIGLA
_FORA = r"goleador|referencia|enlaces|bibliograf|fuentes|notas|datos de los clubes|equipos participantes|localizaci|" \
        r"clasificaci[oó]n$|tabla|bonificaci|desarrollo|antecedentes|sistema|hitos|clubes inscritos|estad[ií]sticas|" \
        r"campe[oó]n|p[uú]blico|asistencia|reclasificaci"

# título de seção -> fase do pacote ("" = fase de pontos corridos; None = título que não muda a fase)
PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
FORA_ESCOPO = "__fora__"   # séries com clubes da 3ª divisão (Segunda B): fora do escopo, como os playoffs da arg-2
FASES = [
    # 2012/13-2015: "Serie/Torneo de Promoción y Permanencia" (os últimos da 2ª com os primeiros da Segunda B) e a
    # "Permanencia" de 2015 (playoff com a Segunda B): saem
    (r"promoci[oó]n y permanencia|^permanencia$", FORA_ESCOPO),
    (r"fase por la permanencia", "Grupo do rebaixamento"),   # 2017: só clubes da 2ª divisão
    # CHI3-003, CHI3-004, CHI3-005, CHI3-011 (25/12/2026): as fases das páginas da Tercera (1983-1996) e da Segunda
    # Profesional: a liguilla do acesso (o título) é a fase final; as liguillas do descenso, o grupo do rebaixamento; o
    # "Partido por el descenso" (1984, 1985), o desempate do rebaixamento; a "Promoción" de 2026 (os 4ºs das zonas pela 7ª vaga
    # da liguilla do acesso), o desempate da vaga; "Segunda fase" e "Tercera fase" (1990-1996) antes da liguilla
    (r"^liguillas? (final )?del? ascenso", "Fase final"),
    (r"liguillas? (final )?(del? )?descenso", "Grupo do rebaixamento"),
    (r"^partido por el descenso$", "Desempate do rebaixamento"), (r"^promoci[oó]n$", "Desempate da vaga"),
    (r"^fase 1$", ""), (r"^segunda fase$", "Segunda fase"), (r"^tercera fase$", "Terceira fase"),
    # (o "campeonato$" de baixo fazia da "Final por el campeonato" de 1984 e 1985 Clausura a fase de pontos corridos)
    (r"^final por el campeonato$", "Final"),
    (r"todos contra todos|^resultados$|primera vuelta|segunda vuelta|fase regular|campeonato$|^torneo$|fase de grupos|"
     r"primera fase|^clasificatorio", ""),
    (r"^torneo apertura|^apertura", "Apertura"), (r"^torneo clausura|^clausura", "Clausura"),
    (r"serie de ascenso|fase ascenso", "Fase final"), (r"cuadrangular", "Quadrangulares finais"),
    (r"hexagonal", "Hexagonal final"),
    (r"eliminatoria de ascenso|play-?offs?( de ascenso)?$|fase eliminatoria|^fase final$", "Mata-mata"),
    (r"ronda preliminar|repechaje", "Fase preliminar"),
    (r"octavos", "Oitavas de final"), (r"cuartos", "Quartas de final"), (r"^semifinal", "Semifinal"),
    (r"^serie final", "Fase final"),   # 2010/11: quadrangular final, de pontos corridos
    (r"^final", "Final"),
]
_TORNEIOS = ("Apertura", "Clausura")

# (deixado pela parte 1b do parecer de 23/12/2026) 2017 Transición, final pelo acesso: os pênaltis da volta foram anulados
# pela ANFP (o árbitro não aplicou a regra nova) e mandados repetir em 27/12/2017, em La Serena; o Vallenar não compareceu e
# o Melipilla subiu (es_2017-T, "Repetición de lanzamientos penales" e as notas). A linha da repetição não tem placar: fica
# a nota na volta
NOTAS = {"wiki-es_2017-T:1935": "pênaltis anulados pela ANFP e mandados repetir em 27/12/2017 (La Serena); o Deportes Vallenar "
                                "não compareceu e o Deportes Melipilla ficou com o acesso (Wikipédia em espanhol)"}

_L = _wjs.Leitor("chi-3", PASTA, FASES, _TORNEIOS, modo="fase_de", fora=_FORA, matriz_diag=True, ano_fim=True, cab_visita=True, sem_comentarios=True, notas=NOTAS)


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
