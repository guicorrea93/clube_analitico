"""Supercopas argentinas (fase 4 do plano único, letra b; opção B, decisão de 23/12/2026: uma competição por troféu, como a
AFA e a Liga Profissional contam os títulos). Configuração comum das quatro, cada uma importada pelo seu importar.py:

- arg-supercopa: Supercopa Argentina (campeão da liga x campeão da Copa Argentina), 2012-2019 e 2022-2025;
- arg-trofeo-campeones: Trofeo de Campeones (entre os campeões da Liga Profissional), 2019-2026; a de 2020 (semifinal
  jogada em 2023, final nunca jogada; "desierto" na Wikipédia) sem campeão; a de 2026 pela Wikipédia;
- arg-supercopa-internacional: Supercopa Internacional (o campeão do Trofeo de Campeones x o 1º da tabela geral), 2022-2025;
- arg-copa-campeonato: Copa Campeonato de Primera División 2013/14 (os campeões do Inicial e do Final), jogo único.

Fontes (o importador comum das copas: coleta/comum-sulamerica/copa_rsssf.py): a seção de cada troféu nas páginas do ano da
arg-1 (RSSSF, data/coleta/arg-1/rsssf/, só leitura). A edição tem o ano do troféu; o jogo, a data em que foi jogado (muitas
foram jogadas no ano seguinte ou depois): anos_leitura. Campeão conferido com a Wikipédia em espanhol (palmarés de cada
troféu).

Uso: python coleta/<slug>/importar.py   (ou python coleta/arg-supercopa/supercopas.py <slug>)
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

linhas = ler_rsssf.linhas
SEM, FIN = "Semifinal", "Final"
FASES = [(r"^Semifinal:?$", SEM), (r"^Final:?$", FIN)]

# título de seção que encerra o trecho de um troféu (o próximo assunto da página) ou a escalação depois do jogo
_FIM = re.compile(r"(?i)line-?ups|\bgot the\b|^(Second|AFA |LPF |Primera |Copa |"
                  r"Campeonato |Supercopa |Trofeo |Torneo )|^(Club Atl[ée]tico|CA) [\w. ]+:\s*$")


def _trecho(pagina: str, titulo: str, depois: int = 40) -> tuple[str, int, int]:
    """(página, linha do título do troféu, fim do trecho): do título à próxima seção ou à escalação. O título é procurado
    depois da linha `depois` (o índice do topo da página repete os títulos)."""
    ls = linhas(pagina)
    ini = next(i for i in range(depois, len(ls)) if titulo in ls[i])
    fim = next((i for i in range(ini + 1, min(ini + 25, len(ls))) if _FIM.search(ls[i].strip())), min(ini + 25, len(ls)))
    return pagina, ini, fim


def _data(m: re.Match) -> str:
    """"[2018 Mar 14, Wed]", "[May 2, 2019, Thu]", "[Wed, 5 Mar 2025]", "[Jan 31, 2014]" -> "[Mar 14]" (o ano vem da
    edição, anos_leitura)."""
    s = m.group(1)
    if mm := re.search(r"\b(\d{1,2}) ([A-Z][a-z]{2})\b", s):
        return f"[{mm.group(2)} {mm.group(1)}]"
    mm = re.search(r"\b([A-Z][a-z]{2}) (\d{1,2})\b", s)
    return f"[{mm.group(1)} {mm.group(2)}]" if mm else m.group(0)


_TROCAS = [(r"^\s*\[([^\]]*\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b[^\]]*)\]\s*$", _data),
           (r"^\s*20\d\d\s*$", "")]   # "2021" sozinho antes da data (Supercopa 2019, jogada em 2021)


def _ed(slug: str, temporada: str, nome: str, pagina: str, titulo: str, ano_jogo: int, depois: int = 40, **kw) -> EdicaoCopa:
    ano = int(temporada[:4])
    return EdicaoCopa(temporada, ano, max(ano, ano_jogo), nome, [_trecho(pagina, titulo, depois)], fase_padrao=FIN,
                      anos_leitura=(ano_jogo, ano_jogo), **kw)


def _wiki_2026() -> list:
    """Trofeo de Campeones 2026 (River Plate 4-0 Belgrano, 19/12/2026): a página da RSSSF de 2026 ainda não o tem; vem da
    página da edição na Wikipédia em espanhol (data/coleta/arg-trofeo-campeones/wikipedia/es_2026.txt, modelo {{Partido}})."""
    import rsssf_sul
    t = (RAIZ / "data" / "coleta" / "arg-trofeo-campeones" / "wikipedia" / "es_2026.txt").read_text(encoding="utf-8")
    campo = lambda c: re.search(rf"^\|{c}\s*=\s*(.*)$", t, re.M).group(1)
    limpa = lambda s: re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", re.sub(r"'''", "", s)).strip()
    gm, gv = map(int, re.match(r"(\d+):(\d+)", limpa(campo("resultado"))).groups())
    gols = ", ".join(f"{limpa(n)} {m}" for n, m in re.findall(r"(\[\[[^\]]+\]\])\s*\{\{gol\|(\d+)\}\}", campo("goleslocal")))
    j = rsssf_sul.Jogo(0, limpa(campo("local")), limpa(campo("visita")), gm, gv, data="2026-12-19", fase=FIN,
                       local="Estadio Mario Alberto Kempes, Córdoba", gols_texto=gols, texto="wiki-es_2026:0")
    return [j]


# local dos jogos que a RSSSF escreve sem a cidade ou cortado (resto do ARGSC-002 e ARGCC-002, 25/12/2026): estádio e cidade
# pela página de cada edição na Wikipédia em espanhol (a mesma do achado), no formato "Estádio, Cidade, letra da província"
# que o importador comum já separa nas colunas
_LOCAL = {
    "2012": [(r"\[pso, at Bicentenario Cat\]", "[pso, Bicentenario Ciudad de Catamarca, Catamarca, K]")],
    "Funes": [(r"\[at Provincial Juan Gilberto Funes\]", "[Provincial Juan Gilberto Funes, La Punta, D]")],   # 2013 e Copa Campeonato
    "2014": [(r"\[San Juan del Bicentenario\]", "[San Juan del Bicentenario, San Juan, J]")],
    "2016": [(r"\[Único Ciudad de La Plata\]", "[Único Ciudad de La Plata, La Plata, B]")],
}

_SA = "Supercopa Argentina"
_TC = "Trofeo de Campeones"
_SI = "Supercopa Internacional"
_JOGO_DEPOIS = "jogada em {}"
EDICOES = {
    "arg-supercopa": [
        _ed("arg-supercopa", "2012", f"{_SA} 2012", "arg2012", "Supercopa Argentina 2012", 2012, depois=100,
            trocas=_LOCAL["2012"]),
        _ed("arg-supercopa", "2013", f"{_SA} 2013", "arg2013", "Supercopa Argentina", 2014, depois=1000,
            obs=_JOGO_DEPOIS.format("janeiro de 2014"), trocas=_LOCAL["Funes"]),
        _ed("arg-supercopa", "2014", f"{_SA} 2014", "arg2014", "Supercopa Argentina 2014", 2015, depois=1000,
            obs=_JOGO_DEPOIS.format("abril de 2015") + "; o River Plate como vencedor da Copa Campeonato 2014",
            trocas=_LOCAL["2014"]),
        _ed("arg-supercopa", "2015", f"{_SA} 2015", "arg2015a", "Supercopa Argentina 2015", 2016,
            obs=_JOGO_DEPOIS.format("fevereiro de 2016") + "; o Boca Juniors ganhou a liga e a Copa Argentina: o vice da "
                "liga (San Lorenzo) jogou"),
        _ed("arg-supercopa", "2016", f"{_SA} 2016", "arg2016", "Supercopa Argentina 2016", 2017,
            obs=_JOGO_DEPOIS.format("fevereiro de 2017"), trocas=_LOCAL["2016"]),
        _ed("arg-supercopa", "2017", f"{_SA} 2017", "arg2017", "Supercopa Argentina 2017", 2018,
            obs=_JOGO_DEPOIS.format("março de 2018")),
        _ed("arg-supercopa", "2018", f"{_SA} 2018", "arg2018", "Supercopa Argentina 2017/2018", 2019,
            obs=_JOGO_DEPOIS.format("maio de 2019")),
        _ed("arg-supercopa", "2019", f"{_SA} 2019", "arg2019", "Supercopa Argentina 2019", 2021, depois=1000,
            obs=_JOGO_DEPOIS.format("março de 2021") + " (a de 2020 e a de 2021 não foram disputadas)"),
        _ed("arg-supercopa", "2022", f"{_SA} 2022", "arg2022", "Supercopa Argentina 2022", 2023,
            obs=_JOGO_DEPOIS.format("março de 2023")),
        _ed("arg-supercopa", "2023", f"{_SA} 2023", "arg2023", "Supercopa Argentina 2023", 2024,
            obs=_JOGO_DEPOIS.format("março de 2024")),
        _ed("arg-supercopa", "2024", f"{_SA} 2024", "arg2024", "Supercopa Argentina 2024", 2025,
            obs=_JOGO_DEPOIS.format("setembro de 2025")),
        _ed("arg-supercopa", "2025", f"{_SA} 2025", "arg2025", "Supercopa Argentina 2025", 2026,
            obs=_JOGO_DEPOIS.format("novembro de 2026") + "; o Estudiantes como campeão do Trofeo de Campeones 2025"),
    ],
    "arg-trofeo-campeones": [
        _ed("arg-trofeo-campeones", "2019", f"{_TC} 2019", "arg2019", "Trofeo de Campeones 2019", 2019, depois=1000),
        _ed("arg-trofeo-campeones", "2020", f"{_TC} 2020", "arg2020", "Trofeo de Campeones 2020", 2023, fases=FASES,
            # ARGTC-001: 3 participantes; o Boca, sem jogo, entra no num_clubes pelo importar.py do troféu
            obs="3 clubes: o Boca Juniors (campeão da Superliga 2019/20 e da Copa de la Liga 2020) já estava na final, à "
                "espera do vencedor da semifinal Banfield x River Plate, jogada em fevereiro de 2023; a final (Boca Juniors "
                "x River Plate) nunca foi jogada: sem campeão (RSSSF arg2020, \"Final: TBD\"; Wikipédia em espanhol, "
                "\"Trofeo de Campeones de la Liga Profesional 2020\")"),
        _ed("arg-trofeo-campeones", "2021", f"{_TC} 2021", "arg2021", "Trofeo de Campeones 2021", 2021),
        _ed("arg-trofeo-campeones", "2022", f"{_TC} 2022", "arg2022", "Trofeo de Campeones de Superliga 2022", 2022,
            fases=FASES, obs="semifinal e final"),
        _ed("arg-trofeo-campeones", "2023", f"{_TC} 2023", "arg2023", "Trofeo de Campeones 2023", 2023),
        _ed("arg-trofeo-campeones", "2024", f"{_TC} 2024", "arg2024", "Trofeo de Campeones 2024", 2024),
        _ed("arg-trofeo-campeones", "2025", f"{_TC} 2025", "arg2025", "Trofeo de Campeones 2025", 2025,
            obs="entre os campeões do Apertura e do Clausura de 2025"),
        EdicaoCopa("2026", 2026, 2026, f"{_TC} 2026", [], fase_padrao=FIN, extras=_wiki_2026,
                   obs="entre os campeões do Apertura (Belgrano) e do Clausura (River Plate) de 2026; da Wikipédia em espanhol "
                       "(a página da RSSSF de 2026 ainda não tem o troféu): River Plate 4-0 Belgrano, 19/12/2026, em Córdoba"),
    ],
    "arg-supercopa-internacional": [
        _ed("arg-supercopa-internacional", "2022", f"{_SI} 2022", "arg2022", "Supercopa Internacional 2022", 2023,
            obs=_JOGO_DEPOIS.format("janeiro de 2023, em Al Ain (Emirados Árabes)")),
        _ed("arg-supercopa-internacional", "2023", f"{_SI} 2023", "arg2023", "Supercopa Internacional 2023", 2025,
            obs=_JOGO_DEPOIS.format("março de 2025, no Paraguai") + "; o River Plate foi o 1º da tabela geral e campeão do "
                "Trofeo de Campeones: o 2º da tabela (Talleres) jogou"),
        _ed("arg-supercopa-internacional", "2024", f"{_SI} 2024", "arg2024", "Supercopa Internacional 2024", 2025,
            obs=_JOGO_DEPOIS.format("julho de 2025")),
        _ed("arg-supercopa-internacional", "2025", f"{_SI} 2025", "arg2025", "Supercopa Internacional 2025", 2026,
            obs=_JOGO_DEPOIS.format("setembro de 2026")),
    ],
    "arg-copa-campeonato": [
        # ARGCC-001 (revisão de 23/12/2026): a edição é "2014", o ano do troféu (regra das supercopas; Wikipédia es "Copa
        # Campeonato (trofeo)" e en "Copa Campeonato", palmarés), não a temporada 2013/14 que ela fechou
        _ed("arg-copa-campeonato", "2014", "Copa Campeonato de Primera División 2014", "arg2014",
            "Copa Campeonato de Primera Divisi", 2014, depois=100, trocas=_LOCAL["Funes"],
            obs="jogo único, em 24/05/2014, entre os campeões do Torneo Inicial (San Lorenzo) e do Torneo Final (River "
                "Plate) da temporada 2013/14"),
    ],
}

_COMUM = {"tipo": "copa", "nivel": None, "pais": "ARG", "pais_nome": "Argentina", "regiao": None, "confederacao": "CONMEBOL"}
COMPETICAO = {
    "arg-supercopa": {
        "nome": "Supercopa Argentina", "nome_curto": "Supercopa Argentina", "rotulo_painel": "Supercopa Argentina",
        "menu_painel": "Argentina · Supercopa", "do_painel": "da Supercopa Argentina", "o_painel": "a Supercopa Argentina",
        "observacao": "Jogo único entre o campeão da liga e o campeão da Copa Argentina, desde 2012 (2020 e 2021 sem "
                      "disputa). Muitas edições foram jogadas no ano seguinte (a de 2019, em 2021)."},
    "arg-trofeo-campeones": {
        "nome": "Trofeo de Campeones", "nome_curto": "Trofeo de Campeones", "rotulo_painel": "Trofeo de Campeones",
        "menu_painel": "Argentina · Trofeo de Campeones", "do_painel": "do Trofeo de Campeones", "o_painel": "o Trofeo de Campeones",
        "observacao": "Supercopa da Liga Profissional entre os campeões da temporada (liga e copa da liga; em 2025 e 2026, "
                      "Apertura e Clausura), desde 2019. A de 2020 ficou sem campeão (a final nunca foi jogada)."},
    "arg-supercopa-internacional": {
        "nome": "Supercopa Internacional", "nome_curto": "Supercopa Internacional", "rotulo_painel": "Supercopa Internacional",
        "menu_painel": "Argentina · Supercopa Internacional", "do_painel": "da Supercopa Internacional",
        "o_painel": "a Supercopa Internacional",
        "observacao": "Supercopa da Liga Profissional entre o campeão do Trofeo de Campeones e o 1º da tabela geral, desde 2022, "
                      "às vezes jogada fora da Argentina (Emirados Árabes, Paraguai)."},
    "arg-copa-campeonato": {
        "nome": "Copa Campeonato de Primera División", "nome_curto": "Copa Campeonato", "rotulo_painel": "Copa Campeonato",
        "menu_painel": "Argentina · Copa Campeonato", "do_painel": "da Copa Campeonato", "o_painel": "a Copa Campeonato",
        "observacao": "Jogo único de 2014 entre os campeões do Torneo Inicial e do Torneo Final de 2013/14 (River Plate campeão)."},
}

# Wikipédia em espanhol (palmarés de cada troféu)
CAMPEOES_WIKI = {
    "arg-supercopa": {"2012": "Arsenal", "2013": "Vélez Sarsfield", "2014": "Huracán", "2015": "San Lorenzo", "2016": "Lanús",
                      "2017": "River Plate", "2018": "Boca Juniors", "2019": "River Plate", "2022": "Boca Juniors",
                      "2023": "River Plate", "2024": "Vélez Sarsfield", "2025": "Estudiantes"},
    "arg-trofeo-campeones": {"2019": "Racing Club", "2021": "River Plate", "2022": "Racing Club", "2023": "River Plate",
                             "2024": "Estudiantes", "2025": "Estudiantes", "2026": "River Plate"},
    "arg-supercopa-internacional": {"2022": "Racing Club", "2023": "Talleres", "2024": "Vélez Sarsfield", "2025": "Rosario Central"},
    "arg-copa-campeonato": {"2014": "River Plate"},
}


def copa(slug: str) -> Copa:
    return Copa(slug=slug, competicao={"slug": slug, **COMPETICAO[slug], **_COMUM}, edicoes=EDICOES[slug], fases=FASES,
                linhas=linhas, clube=clube, clubes=CLUBES, autores=autores, campeoes_wiki=CAMPEOES_WIKI[slug],
                fonte_pagina="https://www.rsssf.org/tablesa/{pagina}.html", trocas=_TROCAS)


def rodar(slug: str) -> None:
    importar(copa(slug), RAIZ / "docs" / "coleta" / f"{slug}.md")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for s in sys.argv[1:] or list(EDICOES):
        rodar(s)
