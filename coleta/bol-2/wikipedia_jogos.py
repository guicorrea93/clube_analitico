"""Jogos da Wikipédia em espanhol da 2ª divisão boliviana (data/coleta/bol-2/wikipedia/es_<chave>.txt; BOL2-023: o texto abaixo é o
da cópia de origem): cópia do leitor da ven-2, que veio da chi-2 (2ª divisão chilena: "Local / Resultado / Visita", data sem ano em
temporada de dois anos) com as fases da 2ª divisão venezuelana (torneio no prefixo: "Apertura: Final"; fase pelo título mais fundo, fase_de; séries com a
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

Uso: jogos(chave) -> list[Jogo]; python coleta/bol-2/wikipedia_jogos.py <chave> ... (resumo)
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
import wikipedia_jogos_sul as _wjs  # noqa: E402
from rsssf_sul import Jogo  # noqa: E402,F401

PASTA = AQUI.parent.parent / "data" / "coleta" / "bol-2" / "wikipedia"
MESES = _wjs.MESES
_SCORE = _wjs._SCORE
_SIGLA = _wjs._SIGLA
_FORA = r"goleador|referencia|enlaces|bibliograf|fuentes|notas|datos de los clubes|equipos participantes|localizaci|" \
        r"clasificaci[oó]n$|tabla|bonificaci|desarrollo|antecedentes|sistema|hitos|clubes inscritos|estad[ií]sticas|" \
        r"campe[oó]n|p[uú]blico|asistencia|reclasificaci"

# título de seção -> fase do pacote ("" = fase de pontos corridos; None = título que não muda a fase)
PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
FORA_ESCOPO = "__fora__"   # séries com clubes da 3ª divisão (Segunda B): fora do escopo, como os playoffs da arg-2
# bol-2: de 2020 em diante a Copa Simón Bolívar tem três etapas: a departamental ("Primera fase", "Fase regional", "Fase
# Preliminar", com o "Cuadrangular Final" de cada departamento em 2026), a "Segunda fase" (mata-mata em 2020 e 2021; grupos
# depois: "Fase de grupos" em 2022 e 2023, "Fase nacional", "Fase Grupal") e a final ("Tercera fase", "Fase(s) final(es)").
# Até 2019, "Fase de grupos" é a 1ª etapa. ANO: o ano da página em leitura (jogos() e wiki_tabelas.tabelas() o põem)
ANO = 0
FASES = [
    (r"promoci[oó]n y permanencia|^permanencia$", FORA_ESCOPO),
    (r"definici[oó]n del campeonato", "Desempate do título"),   # 2011/12 (antes de "campeonato$")
    (r"ascenso y descenso|ascenso indirecto|^promoci[oó]n$", PROMOCAO),
    (r"fase preliminar\s*•\s*cuadrangular", "Quadrangular departamental"),
    (r"^segunda fase|^fase nacional|fase grupal", "Segunda fase"),
    (r"^tercera fase", "Terceira fase"),
    (r"todos contra todos|^resultados$|primera vuelta|segunda vuelta|fase regular|campeonato$|^torneo$|fase de grupos|"
     r"primera fase|^clasificatorio|fase regional|fase preliminar", ""),
    (r"cuadrangular", "Quadrangulares finais"),
    (r"hexagonal", "Hexagonal final"),
    (r"^fase eliminatoria$|^fases? finale?s?$", "Mata-mata"),
    (r"octavos", "Oitavas de final"), (r"cuartos", "Quartas de final"), (r"^semifinal", "Semifinal"),
    (r"^final(es)?$", "Final"),
]
_TORNEIOS = ("Apertura", "Clausura")

CHAVEAMENTO = {"2026"}
# BOL2-009 (25/12/2026): a página de 2024 escreve a data das quartas, semifinais e final sem o ano ("{{fecha|1|12|}}"): vale o
# ano da temporada (data_molde_sem_ano, como na per-3)

_L = _wjs.Leitor("bol-2", PASTA, FASES, _TORNEIOS, modo="fase_de", fora=_FORA, matriz_diag=True, ano_fim=True, cab_visita=True, bol2=True, fase_grupos_2020=True, chaveamento=CHAVEAMENTO, data_molde_sem_ano=True)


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
