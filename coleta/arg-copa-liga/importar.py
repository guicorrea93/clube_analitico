"""Copa da liga argentina (arg-copa-liga): a Copa de la Superliga (2019 e 2020) e a Copa de la Liga Profesional (2020 a
2024), as copas da liga da 1ª divisão (fase 4 do plano único, letra b; escopo A, ok do Guilherme em 23/12/2026): 7
edições, a de 2020 da Superliga abandonada na 1ª rodada (pandemia), sem campeão. 2025 não teve copa da liga (o Apertura e o
Clausura estão na arg-1).

Fontes (o importador comum das copas: coleta/comum-sulamerica/copa_rsssf.py):
- RSSSF: a seção da copa da liga nas páginas do ano da arg-1 (arg2019 a arg2024, em data/coleta/arg-1/rsssf/, só leitura),
  sem a tabela "não oficial" do começo de cada seção (a soma de todas as fases);
- campeão conferido com a Wikipédia em espanhol ("Copa de la Liga Profesional", palmarés).

Formato de cada edição:
- 2019: mata-mata desde a 1ª fase (ida e volta até as semifinais; final em jogo único);
- 2020 (Superliga): dois grupos, só a 1ª rodada jogada;
- 2020 (Diego Maradona): fase de classificação em seis zonas; fase do campeão (dois grupos) e final; fase de
  complementação (dois grupos) e a final dela, que valia vaga na decisão por uma vaga na Sul-Americana (o jogo dessa
  decisão, contra o Banfield, fica de fora: é outra disputa);
- 2021 a 2024: dois grupos (os jogos das duas zonas vêm juntos em cada rodada: o grupo sai das tabelas da página),
  quartas, semifinais e final em jogo único.

Uso: python coleta/arg-copa-liga/importar.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "arg-1"))
import autores  # noqa: E402  (o da arg-1)
import ler_rsssf  # noqa: E402  (o da arg-1: páginas em data/coleta/arg-1/rsssf)
from clubes_arg import CLUBES, clube  # noqa: E402
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402

SLUG = "arg-copa-liga"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
linhas = ler_rsssf.linhas

PRI, COM, FCO, OIT, QUA, FFI, SEM, FIN = ("Primeira fase", "Fase de complementação", "Final de complementação",
                                          "Oitavas de final", "Quartas de final", "Fase do campeão", "Semifinal", "Final")
# ordem geral das fases (a última é a final); os títulos de cada página estão nas listas por edição, abaixo. A fase de
# complementação (os clubes que não foram à fase do campeão, 2020) e a final dela ficam abaixo do mata-mata do título.
# ("Fase do campeão", não "Fase final": o leitor comum volta à fase de grupos quando um "Grupo A" vem depois da "Fase final")
FASES = [(r"^NUNCA$", f) for f in (PRI, COM, FCO, OIT, QUA, FFI, SEM)]
FASES.append((r"^Final:?$", FIN))
F_2019 = [(r"^Primera fase", PRI), (r"^Octavos de final", OIT), (r"^Cuartos de final", QUA), (r"^Semifinales", SEM),
          (r"^Final:", FIN)]
F_2020 = [(r"^Fase Clasificaci", PRI), (r"^Fase Campe", FFI), (r"^Final Campe", FIN), (r"^Fase Complementaci", COM),
          (r"^Final Complementaci", FCO)]
F_GRUPOS = [(r"^Primera fase", PRI), (r"^(Cuartos de final|Quarter-?finals)", QUA), (r"^(Semifinales|Semi-?finals)", SEM),
            (r"^Final:", FIN)]


def _trecho(pagina: str, inicio: str, ate: str, depois: int = 0) -> tuple[str, int, int]:
    """(página, 1ª linha que começa com `inicio`, linha que começa com `ate`), procurando a partir da linha `depois`."""
    ls = linhas(pagina)
    ini = next(i for i in range(depois, len(ls)) if ls[i].strip().startswith(inicio))
    fim = next(i for i in range(ini + 1, len(ls)) if ls[i].strip().startswith(ate))
    return pagina, ini, fim


def _grupos(pagina: str, ini: int, fim: int, ano: int) -> dict[str, str]:
    """Clube -> grupo pelas tabelas "Table - Group A" / "Table Group B" do trecho (as zonas jogam juntas em cada rodada)."""
    saida, grupo = {}, None
    for l in linhas(pagina)[ini:fim]:
        s = l.strip()
        if m := re.match(r"^Table\s*-?\s*Group ([AB])\b", s):
            grupo = m.group(1)
            continue
        if not s:
            grupo = None
            continue
        if grupo and (m := re.match(r"^\d+\.\s*(.+?)\s{2,}\d+\s", s)):
            c = clube(m.group(1), ano)
            if c:
                saida[c] = grupo
    return saida


def _ed_grupos(ano: int, nome: str, pagina: str, secao: int, inicio: str, ate: str) -> EdicaoCopa:
    """Edição de grupos e mata-mata; `secao`: a linha do título da copa na página (o trecho começa depois dela)."""
    assert "Copa" in linhas(pagina)[secao], (pagina, secao, linhas(pagina)[secao])
    t = _trecho(pagina, inicio, ate, depois=secao)
    return EdicaoCopa(str(ano), ano, ano, nome, [t], fases=F_GRUPOS, fase_padrao=PRI,
                      grupos_clubes={PRI: _grupos(*t, ano)},
                      obs="dois grupos; o jogo interzonal de cada rodada (o clássico entre clubes de zonas diferentes) fica "
                          "sem grupo; as tabelas dos grupos da página fecham com os jogos")


_Z = [(rf"^Zona {n} - Group {n}", str(n)) for n in range(1, 7)] + [(r"^Grupo A - Group A", "A"), (r"^Grupo B - Group B", "B")]
EDICOES = [
    EdicaoCopa("2019", 2019, 2019, "Copa de la Superliga 2019", [_trecho("arg2019", "Primera fase - First phase", "Non official table",
                                                                       depois=1040)],
               fases=F_2019, fase_padrao=PRI,
               obs="mata-mata desde a 1ª fase (10 confrontos; os outros 6 clubes entraram nas oitavas); ida e volta até as "
                   "semifinais, final em jogo único em Córdoba"),
    EdicaoCopa("2020 Superliga", 2020, 2020, "Copa de la Superliga 2020", [_trecho("arg2020", "Group A:", "2021 Conmebol cups")],
               regioes=[(r"^Group A:", "A"), (r"^Group B:", "B")], fase_padrao=PRI,
               obs="abandonada em março de 2020 pela pandemia, depois da 1ª rodada; sem campeão"),
    EdicaoCopa("2020", 2020, 2021, "Copa de la Liga Profesional 2020 (Copa Diego Armando Maradona)",
               [_trecho("arg2020", "Fase Clasificación", "Clasificación a la Conmebol Sudamericana")],
               fases=F_2020, regioes=_Z, fim_regiao=r"^(Final |Fase )", fase_padrao=PRI,
               obs="de novembro de 2020 a janeiro de 2021: seis zonas; a fase do campeão (dois grupos) e a final; a fase de "
                   "complementação (dois grupos) e a final dela; a decisão da vaga na Sul-Americana (Banfield x Vélez "
                   "Sarsfield, março de 2021) fica de fora; as tabelas da página fecham com os jogos"),
    _ed_grupos(2021, "Copa de la Liga Profesional 2021", "arg2021", 34, "Primera fase de zonas", "CA Colón qualified"),
    _ed_grupos(2022, "Copa de la Liga Profesional 2022", "arg2022", 39, "Round 1:", "First level: Torneo de la Liga"),
    _ed_grupos(2023, "Copa de la Liga Profesional 2023", "arg2023", 667, "Round 1:", "Tabla General de Posiciones"),
    _ed_grupos(2024, "Copa de la Liga Profesional 2024", "arg2024", 39, "Primera fase de zonas", "Torneo de la Liga Profesional"),
]

COMPETICAO = {
    "slug": SLUG, "nome": "Copa da Liga Argentina", "nome_curto": "Copa da Liga", "tipo": "copa", "nivel": None,
    "pais": "ARG", "pais_nome": "Argentina", "regiao": None, "confederacao": "CONMEBOL",
    "rotulo_painel": "Copa da Liga Argentina", "menu_painel": "Argentina · Copa da Liga", "do_painel": "da Copa da Liga Argentina",
    "o_painel": "a Copa da Liga Argentina",
    "observacao": "Copas da liga da 1ª divisão argentina: a Copa de la Superliga (2019; a de 2020, abandonada na 1ª rodada pela "
                  "pandemia, sem campeão) e a Copa de la Liga Profesional (2020, \"Diego Armando Maradona\", a 2024). Os "
                  "clubes da 1ª divisão em grupos e mata-mata."}

# Wikipédia em espanhol, "Copa de la Liga Profesional" e "Copa de la Superliga" (palmarés)
CAMPEOES_WIKI = {"2019": "Tigre", "2020": "Boca Juniors", "2021": "Colón", "2022": "Boca Juniors", "2023": "Rosario Central",
                 "2024": "Estudiantes"}

COPA = Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=linhas, clube=clube, clubes=CLUBES,
            autores=autores, campeoes_wiki=CAMPEOES_WIKI, fonte_pagina="https://www.rsssf.org/tablesa/{pagina}.html",
            # "[Apr 12, Fri]" -> "[Apr 12, Fri]" (o dia da semana fica: o leitor comum acerta o ano por ele; ARGCL-001)
            trocas=[(r"^\[(\w{3} \d{1,2}),? ((?:Mo|Tu|We|Th|Fr|Sa|Su)\w*)\]\s*$", r"[\1, \2]")])

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    importar(COPA, RELATORIO)
