"""Copa de la Superliga (arg-copa-superliga): a copa da liga da Superliga Argentina, 2019 e 2020 (fase 4 do plano único,
letra b). Competição à parte pela D-195 B (Guilherme, 23/12/2026; recomendação da revisão): um troféu, uma competição, como
nas supercopas (opção B de 23/12). Até 24/12 as duas edições estavam na arg-copa-liga (escopo A de 23/12), que agora tem
só a Copa de la Liga Profesional (2020-2024): a Liga Profesional e as duas Wikipédias contam a Copa de la Liga desde 2020
("cuya primera edición tomó el nombre de Copa Diego Armando Maradona"), e a Copa de la Superliga tem páginas próprias
(https://es.wikipedia.org/wiki/Copa_de_la_Superliga_2019 ; https://en.wikipedia.org/wiki/2019_Copa_de_la_Superliga).

Edições:
- 2019: mata-mata desde a 1ª fase (ida e volta até as semifinais; final em jogo único em Córdoba): Tigre campeão;
- 2020: dois grupos, abandonada em março de 2020 pela pandemia depois da 1ª rodada: sem campeão (D-31: sem vice nem
  pódio).

Fontes (o importador comum das copas: coleta/comum-sulamerica/copa_rsssf.py), as mesmas de antes: a seção da copa nas
páginas do ano da arg-1 (RSSSF arg2019 e arg2020, em data/coleta/arg-1/rsssf/, só leitura), sem a tabela "não oficial" do
começo da seção; campeão conferido com a Wikipédia em espanhol ("Copa de la Superliga 2019"). Os jogos são os mesmos que a
arg-copa-liga tinha (49 e 12).

Uso: python coleta/arg-copa-superliga/importar.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "arg-1"))
import autores  # noqa: E402  (o da arg-1)
import ler_rsssf  # noqa: E402  (o da arg-1: páginas em data/coleta/arg-1/rsssf)
from clubes_arg import CLUBES, clube  # noqa: E402
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402

SLUG = "arg-copa-superliga"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
linhas = ler_rsssf.linhas

PRI, OIT, QUA, SEM, FIN = "Primeira fase", "Oitavas de final", "Quartas de final", "Semifinal", "Final"
# ordem geral das fases (a última é a final); os títulos da página de 2019 estão em F_2019
FASES = [(r"^NUNCA$", f) for f in (PRI, OIT, QUA, SEM)]
FASES.append((r"^Final:?$", FIN))
F_2019 = [(r"^Primera fase", PRI), (r"^Octavos de final", OIT), (r"^Cuartos de final", QUA), (r"^Semifinales", SEM),
          (r"^Final:", FIN)]


def _trecho(pagina: str, inicio: str, ate: str, depois: int = 0) -> tuple[str, int, int]:
    """(página, 1ª linha que começa com `inicio`, linha que começa com `ate`), procurando a partir da linha `depois`."""
    ls = linhas(pagina)
    ini = next(i for i in range(depois, len(ls)) if ls[i].strip().startswith(inicio))
    fim = next(i for i in range(ini + 1, len(ls)) if ls[i].strip().startswith(ate))
    return pagina, ini, fim


EDICOES = [
    EdicaoCopa("2019", 2019, 2019, "Copa de la Superliga 2019", [_trecho("arg2019", "Primera fase - First phase", "Non official table",
                                                                       depois=1040)],
               fases=F_2019, fase_padrao=PRI,
               obs="mata-mata desde a 1ª fase (10 confrontos; os outros 6 clubes entraram nas oitavas); ida e volta até as "
                   "semifinais, final em jogo único em Córdoba"),
    EdicaoCopa("2020", 2020, 2020, "Copa de la Superliga 2020", [_trecho("arg2020", "Group A:", "2021 Conmebol cups")],
               regioes=[(r"^Group A:", "A"), (r"^Group B:", "B")], fase_padrao=PRI,
               obs="abandonada em março de 2020 pela pandemia, depois da 1ª rodada; sem campeão"),
]

COMPETICAO = {
    "slug": SLUG, "nome": "Copa da Superliga Argentina", "nome_curto": "Copa da Superliga", "tipo": "copa", "nivel": None,
    "pais": "ARG", "pais_nome": "Argentina", "regiao": None, "confederacao": "CONMEBOL",
    "rotulo_painel": "Copa da Superliga Argentina", "menu_painel": "Argentina · Copa da Superliga",
    "do_painel": "da Copa da Superliga Argentina", "o_painel": "a Copa da Superliga Argentina",
    "observacao": "Copa da liga da Superliga Argentina, com os clubes da 1ª divisão: 2019 (mata-mata, Tigre campeão) e 2020 "
                  "(dois grupos, abandonada na 1ª rodada pela pandemia, sem campeão). A sucessora é a Copa de la Liga "
                  "Profesional (2020-2024), uma competição à parte (um troféu, uma competição)."}

# Wikipédia em espanhol, "Copa de la Superliga 2019" (e o palmarés da "Copa de la Liga Profesional", que não a conta)
CAMPEOES_WIKI = {"2019": "Tigre"}

NOTA_ESCOPO = ("**Escopo (D-195 B, decisão do Guilherme de 23/12/2026; muda o escopo A de 23/12):** competição nova, separada "
               "da `arg-copa-liga`, onde estas duas edições estavam como \"2019\" e \"2020 Superliga\" (a edição de 2020 "
               "aqui se chama \"2020\"). Os jogos, os clubes e o campeão não mudam; só o pacote e o id das partidas "
               "(\"2020-superliga-NNNN\" virou \"2020-NNNN\").")

COPA = Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=linhas, clube=clube, clubes=CLUBES,
            autores=autores, campeoes_wiki=CAMPEOES_WIKI, fonte_pagina="https://www.rsssf.org/tablesa/{pagina}.html",
            # "[Apr 12, Fri]": o dia da semana fica (o leitor comum acerta o ano por ele), como na arg-copa-liga
            trocas=[(r"^\[(\w{3} \d{1,2}),? ((?:Mo|Tu|We|Th|Fr|Sa|Su)\w*)\]\s*$", r"[\1, \2]"),
                    # "El Gigante Julio César Villagra, Córdoba X" (sem a vírgula antes da letra da província): o estádio e a
                    # cidade ficavam na observação (resto do ARGCL-005)
                    (r"(Villagra, Córdoba) X\s*$", r"\1, X")])


def local_15_de_abril(copa_rsssf_mod) -> None:
    """Resto do ARGCL-005 (25/12/2026), o mesmo contorno da arg-copa-liga: "15 de Abril, Santa Fe, S" (o estádio do Unión)
    ficava na observação porque o _local comum (copa_rsssf.py) não aceita número no nome do estádio; só essa nota exata
    vira estádio e cidade."""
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
