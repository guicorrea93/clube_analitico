"""Copa da liga argentina (arg-copa-liga): a Copa de la Liga Profesional (2020 a 2024), a copa da liga da 1ª divisão
(fase 4 do plano único, letra b; escopo A, ok do Guilherme em 23/12/2026): 5 edições. 2025 não teve copa da liga (o
Apertura e o Clausura estão na arg-1).

D-195 B (Guilherme, 23/12/2026; muda o escopo A de 23/12): a Copa de la Superliga (2019, Tigre; 2020, abandonada na 1ª
rodada pela pandemia, sem campeão), que entrava aqui com 2 edições, é uma competição à parte, arg-copa-superliga
(coleta/arg-copa-superliga/importar.py): um troféu, uma competição, como a Liga Profesional e as duas Wikipédias contam (a
lista de campeões da Copa de la Liga começa em 2020). Os jogos não mudam; só trocam de pacote.

Fontes (o importador comum das copas: coleta/comum-sulamerica/copa_rsssf.py):
- RSSSF: a seção da copa da liga nas páginas do ano da arg-1 (arg2020 a arg2024, em data/coleta/arg-1/rsssf/, só leitura),
  sem a tabela "não oficial" do começo de cada seção (a soma de todas as fases);
- campeão conferido com a Wikipédia em espanhol ("Copa de la Liga Profesional", palmarés).

Formato de cada edição:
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


def _ed_grupos(ano: int, nome: str, pagina: str, secao: int, inicio: str, ate: str, trocas: list | None = None,
               obs: str = "") -> EdicaoCopa:
    """Edição de grupos e mata-mata; `secao`: a linha do título da copa na página (o trecho começa depois dela)."""
    assert "Copa" in linhas(pagina)[secao], (pagina, secao, linhas(pagina)[secao])
    t = _trecho(pagina, inicio, ate, depois=secao)
    return EdicaoCopa(str(ano), ano, ano, nome, [t], fases=F_GRUPOS, fase_padrao=PRI,
                      grupos_clubes={PRI: _grupos(*t, ano)}, trocas=trocas or [],
                      obs="dois grupos; o jogo interzonal de cada rodada (o clássico entre clubes de zonas diferentes) fica "
                          "sem grupo; as tabelas dos grupos da página fecham com os jogos" + (f"; {obs}" if obs else ""))


# 2021 (revisão de 23/12/2026), correções da linha da RSSSF (arg2021), com a fonte na observação do jogo (a nota vai antes
# do local, separada por vírgula, para o estádio e a cidade continuarem nas colunas):
# - ARGCL-004: Arsenal 0-0 Platense e Racing Club 1-0 Argentinos Juniors (6ª rodada) foram em 22/03/2021 (segunda-feira),
#   às 19h e às 21h15, pela ESPN (arg.copa_lpf) e pela Wikipédia em espanhol (Fecha 6, Zona A); a RSSSF põe os dois sob
#   "[Mar 21, Sun]". A data vai no começo da linha ("Mar 22  Arsenal FC ..."), que o leitor comum lê como data do jogo;
# - ARGCL-006: Atlético Tucumán 1-1 Huracán (3ª rodada, 01/03/2021) foi suspenso aos 72 min com 1-1 e o restante foi jogado
#   em 24/03/2021, sem gols (RSSSF; ESPN: 1-1 no fim); a nota em inglês da página vira nota em português.
_DATA_22_03 = ("data 22/03/2021 pela ESPN e pela Wikipédia em espanhol (a RSSSF põe o jogo no domingo 21/03 com os outros "
               "da rodada)")
_TROCAS_2021 = [
    (r"^(Arsenal FC\s+0- 0\s+CA Platense\s+)(Julio Humberto Grondona, Sarandí, B)\s*$", rf"Mar 22  \g<1>{_DATA_22_03}, \2"),
    (r"^(Racing Club\s+1- 0\s+AA Argentinos Juniors\s+)(Presidente Perón, Avellaneda, B)\s*$", rf"Mar 22  \g<1>{_DATA_22_03}, \2"),
    (r"^(Club Atlético Tucumán\s+1- 1\s+CA Huracán\s+)abandoned at 1-1 in 72m, remaining time on Mar 24, ",
     r"\g<1>suspenso aos 72 min com 1-1; o restante foi jogado em 24/03/2021 sem gols, "),
]
# 2024: Estudiantes 1-0 Boca Juniors (11ª rodada) começou em 17/03/2024, foi suspenso aos 27 min com 0-0 e os 63 min
# restantes foram jogados em 12/04/2024 (RSSSF arg2024, linhas 288 e 296; o jogo fica na data em que acabou, como a página
# o põe); a nota em inglês vira nota em português (como o ARGCL-006)
_TROCAS_2024 = [
    (r"^(Club Estudiantes de La Plata\s+1- 0\s+CA Boca Juniors\s+)remaining 63m, see 17 Mar, ",
     r"\g<1>suspenso aos 27 min com 0-0 em 17/03/2024; os 63 min restantes foram jogados em 12/04/2024, "),
]
_OBS_2021 = ("Arsenal 0-0 Platense e Racing Club 1-0 Argentinos Juniors (6ª rodada) em 22/03/2021, pela ESPN e pela Wikipédia "
             "em espanhol (a RSSSF dá 21/03); Atlético Tucumán 1-1 Huracán (3ª rodada) suspenso aos 72 min e completado em "
             "24/03/2021, sem gols")


_Z = [(rf"^Zona {n} - Group {n}", str(n)) for n in range(1, 7)] + [(r"^Grupo A - Group A", "A"), (r"^Grupo B - Group B", "B")]
EDICOES = [
    # (a Copa de la Superliga 2019 e 2020 saiu daqui: D-195 B, competição arg-copa-superliga)
    EdicaoCopa("2020", 2020, 2021, "Copa de la Liga Profesional 2020 (Copa Diego Armando Maradona)",
               [_trecho("arg2020", "Fase Clasificación", "Clasificación a la Conmebol Sudamericana")],
               fases=F_2020, regioes=_Z, fim_regiao=r"^(Final |Fase )", fase_padrao=PRI,
               obs="de novembro de 2020 a janeiro de 2021: seis zonas; a fase do campeão (dois grupos) e a final; a fase de "
                   "complementação (dois grupos) e a final dela; a decisão da vaga na Sul-Americana (Banfield x Vélez "
                   "Sarsfield, março de 2021) fica de fora; as tabelas da página fecham com os jogos"),
    _ed_grupos(2021, "Copa de la Liga Profesional 2021", "arg2021", 34, "Primera fase de zonas", "CA Colón qualified",
               trocas=_TROCAS_2021, obs=_OBS_2021),
    _ed_grupos(2022, "Copa de la Liga Profesional 2022", "arg2022", 39, "Round 1:", "First level: Torneo de la Liga"),
    _ed_grupos(2023, "Copa de la Liga Profesional 2023", "arg2023", 667, "Round 1:", "Tabla General de Posiciones"),
    _ed_grupos(2024, "Copa de la Liga Profesional 2024", "arg2024", 39, "Primera fase de zonas", "Torneo de la Liga Profesional",
               trocas=_TROCAS_2024),
]

COMPETICAO = {
    "slug": SLUG, "nome": "Copa da Liga Argentina", "nome_curto": "Copa da Liga", "tipo": "copa", "nivel": None,
    "pais": "ARG", "pais_nome": "Argentina", "regiao": None, "confederacao": "CONMEBOL",
    "rotulo_painel": "Copa da Liga Argentina", "menu_painel": "Argentina · Copa da Liga", "do_painel": "da Copa da Liga Argentina",
    "o_painel": "a Copa da Liga Argentina",
    "observacao": "Copa da liga da 1ª divisão argentina: a Copa de la Liga Profesional, de 2020 (\"Diego Armando Maradona\") "
                  "a 2024. Os clubes da 1ª divisão em grupos e mata-mata. A antecessora, a Copa de la Superliga (2019 e "
                  "2020), é uma competição à parte (um troféu, uma competição)."}

# Wikipédia em espanhol, "Copa de la Liga Profesional" (palmarés)
CAMPEOES_WIKI = {"2020": "Boca Juniors", "2021": "Colón", "2022": "Boca Juniors", "2023": "Rosario Central",
                 "2024": "Estudiantes"}

# escopo (D-195), no fim do relatório docs/coleta/arg-copa-liga.md
NOTA_ESCOPO = ("**Escopo (D-195 B, decisão do Guilherme de 23/12/2026; muda o escopo A de 23/12):** a Copa de la Superliga "
               "(2019, Tigre campeão; 2020, abandonada na 1ª rodada, sem campeão) saiu deste pacote e é a competição "
               "`arg-copa-superliga` (relatório `docs/coleta/arg-copa-superliga.md`): um troféu, uma competição, como as "
               "supercopas (opção B de 23/12). Ficam aqui as 5 edições da Copa de la Liga Profesional (2020-2024); os jogos "
               "das duas edições que saíram (49 de 2019 e 12 de 2020) vão para o pacote novo, sem mudança.")

COPA = Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=linhas, clube=clube, clubes=CLUBES,
            autores=autores, campeoes_wiki=CAMPEOES_WIKI, fonte_pagina="https://www.rsssf.org/tablesa/{pagina}.html",
            # "[Apr 12, Fri]" -> "[Apr 12, Fri]" (o dia da semana fica: o leitor comum acerta o ano por ele; ARGCL-001)
            trocas=[(r"^\[(\w{3} \d{1,2}),? ((?:Mo|Tu|We|Th|Fr|Sa|Su)\w*)\]\s*$", r"[\1, \2]"),
                    # "Julio César Villagra, Córdoba X" (sem a vírgula antes da letra da província): o estádio e a cidade
                    # ficavam na observação (resto do ARGCL-005; 14 jogos)
                    (r"(Villagra, Córdoba) X\s*$", r"\1, X")])


def local_15_de_abril(copa_rsssf_mod) -> None:
    """Resto do ARGCL-005 (25/12/2026): "15 de Abril, Santa Fe, S" (o estádio do Unión) ficava na observação porque o
    _local comum (copa_rsssf.py) não aceita número no nome do estádio. Contorno na competição, sem mexer no código comum:
    só essa nota exata vira estádio e cidade (pedido ao código comum no relatório: aceitar "NN de <Mês>" no estádio)."""
    comum = copa_rsssf_mod._local
    if getattr(comum, "abril", False):
        return

    def _local(nota: str):
        if m := re.fullmatch(r"\s*\(?(15 de Abril), (Santa Fe), S\)?\s*", nota or ""):
            return "", m.group(1), m.group(2), False, False
        return comum(nota)
    _local.abril = True
    copa_rsssf_mod._local = _local


if __name__ == "__main__":
    import copa_rsssf
    local_15_de_abril(copa_rsssf)
    sys.stdout.reconfigure(encoding="utf-8")
    importar(COPA, RELATORIO)
    RELATORIO.write_text(RELATORIO.read_text(encoding="utf-8") + "\n" + NOTA_ESCOPO + "\n", encoding="utf-8")
