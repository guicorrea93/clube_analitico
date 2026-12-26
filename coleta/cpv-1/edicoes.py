"""Edições do campeonato nacional de Cabo Verde (cpv-1): de 1976 a 2026, como a lista de campeões da RSSSF depois da
independência (tablesk/kaapvchamp.html, "after independence") e a federação (fcf.cv/cn-senior-palmares).

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12/2026, opção A em todas as decisões): 45 edições, todas
com campeão.
- A era colonial (1952/53 a 1973/74, 16 títulos que a RSSSF chama de "official titles", só o campeão) fica de fora, como
  a federação ("A FCF reconhece apenas os palmarés a partir de 1976"); os títulos "unofficial" de 1938/39 a 1950 também.
- Só a fase nacional (o torneio entre os campeões das ilhas). Os campeonatos regionais das ilhas, a Taça Nacional, a
  Supertaça e os torneios ficam de fora.
- Rótulo em ano civil (1976 ... 2026): a fase nacional é jogada dentro de um ano (de abril a outubro), como a federação,
  o ogol, a Wikipédia en e a fr e as páginas da RSSSF até 2001; a lista da RSSSF usa duas metades ("1975/76" é a de
  1976).
- Ficam de fora: 1975, 1979, 1982 e 1986 (sem disputa); 1978 (a final nacional não foi jogada: "not awarded"); 2020 e
  2021 (canceladas sem jogos, Covid-19); 2026/27 (em andamento).
- De 1976 a 1998 a RSSSF tem só parte dos jogos (às vezes só a final): entra o que ela tem. Jogo sem placar ("---")
  fica de fora; "bt"/"lt" (só o vencedor) e "drw" (empate) entram sem placar.
- 1993: a 2ª mão da final (Boavista x Académica do Sal, 2-2) foi abandonada por invasão de campo: entra como abandonado;
  o título é da Académica do Sal.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (kaapv76 ... kaapv99, kaapv00 ... kaapv09, kaapv2010 ...
kaapv2026), recortada na seção "Campeonato Nacional" / "National Championship" (ler_rsssf.secao e FIM_SEMPRE: o fim é
o começo dos campeonatos das ilhas, da Taça ou de outro torneio). 1977 não tem página (404): a final vem da lista e da
federação (fcf.cv/1977/), como a ida da final de 1991 (explicacoes.EXTRAS). O ogol ("Liga Cabo Verde") tem os jogos de 2009 a 2026: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "cpv-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da fase nacional numa página de temporada (depois da primeira tabela ou jogo): a copa, os
# campeonatos das ilhas ou outro torneio (as notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Ta[çc]a|Supertaça|Super Ta[çc]a|Torneio|Tournament)\b|"
              r"list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1976", "2026"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, só nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None                                       # (o ogol não é a base de nenhuma edição)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None                                     # (não usado)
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


_FORA = {1975, 1978, 1979, 1982, 1986, 2020, 2021}
_LISTA = [str(a) for a in range(1976, 2027) if a not in _FORA]
# página da temporada (1977: não existe, 404)
_PAG = {str(a): f"kaapv{a % 100:02d}" for a in range(1976, 2010) if a not in _FORA | {1977}}
_PAG.update({str(a): f"kaapv{a}" for a in range(2010, 2027) if a not in _FORA})
# rótulo da lista de campeões da RSSSF -> rótulo da edição: "1975/76" é a de 1976 (o ano do fim); "1990/00" é erro de
# digitação de "1999/00" (a linha liga a kaapv00), a de 2000
ROTULO_LISTA: dict[str, str] = {f"{a - 1}/{a % 100:02d}": str(a) for a in range(1976, 2027)}
ROTULO_LISTA["1990/00"] = "2000"


def _nome(a: int) -> str:
    return "Campeonato Nacional"


def _edicao(t: str) -> Edicao:
    a0 = int(t)
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a0, [(pg, 0, None)] if pg else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ anos com só parte dos jogos
for _t in ("1976", "1980", "1981", "1983", "1984", "1985", "1987", "1988", "1989", "1990", "1991", "1992", "1993",
           "1994", "1995", "1996", "1997"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
# 1977: a final entra à mão (explicacoes.EXTRAS), pela lista e pela federação (pesquisa de 25/12/2026)
_POR["1977"].incompleta = "jogos incompletos (só a final)"
_POR["1977"].obs = ("a RSSSF não tem a página da temporada (kaapv77 dá 404): a final (CS Mindelense 2-0 Sporting da "
                    "Praia no Mindelo, Sporting 2-0 Mindelense na Praia, 4-3 nos pênaltis para o Mindelense) vem da lista "
                    "de campeões da RSSSF (\"2-0 0-2 [4-3 pen]\") e da federação (fcf.cv/1977/: o mando e a cidade), "
                    "sem data")
_POR["1980"].obs = "a página só traz a final (jogo único)"
_POR["1981"].obs = "a página só traz a final (ida e volta)"
_POR["1983"].obs = ("a página só traz as quartas de final da Académica Operária (o jogo abandonado e o replay), a "
                    "semifinal e a final")
_POR["1984"].obs = ("a 2ª mão da 1ª fase de Barreirense x Sporting da Praia vem sem resultado (\"-\") e fica de fora; os "
                    "outros três jogos da volta só com o vencedor (\"bt\", \"lt\")")
_POR["1985"].obs = "a página só traz um jogo de cada fase do Sporting da Praia (preliminar, quartas, semifinal e final)"
_POR["1987"].obs = "a página só traz uma semifinal (só o vencedor, \"bt\") e a final"
_POR["1988"].obs = ("as semifinais vêm sem resultado (\"--- ---\") e ficam de fora; a página traz as quartas de final do "
                    "Boavista e a final")
_POR["1989"].obs = ("a página só traz a semifinal (Académica do Mindelo x CS Mindelense); a final (Académica do Mindelo "
                    "x SC Santa Maria, \"bt\" na lista) fica de fora, sem o mando nem o placar")
_POR["1990"].obs = "a página só traz a final (ida e volta)"
_POR["1991"].obs = ("a página só traz a volta da final (1-0); a ida (Sporting da Praia 0-0 Desportivo Ribeira Brava, na "
                    "Praia, sem data) vem da lista da RSSSF (\"0-0 1-0\") e da federação (fcf.cv/1991/, o mando)")
_POR["1992"].obs = "a página só traz a final (ida e volta)"
_POR["1993"].obs = ("a página só traz uma semifinal e a final; a 2ª mão da final foi abandonada a 2-2 por invasão de "
                    "campo (\"match abandoned due to protests and pitch invasion after Zé di Letcha scored for 2-2\"): "
                    "entra como abandonada; o título é da Académica do Sal (RSSSF, federação, Wikipédia en, pt e fr)")
_POR["1994"].obs = ("a 3ª rodada da 1ª fase só tem dois resultados (\"Other known results\") e a tabela da página é a "
                    "depois da 2ª rodada")
_POR["1995"].obs = ("a tabela dos grupos não tem os gols da 1ª rodada (\"w/o goals rd 1\"); dois jogos da fase final vêm "
                    "sem resultado (\"---\") e ficam de fora")
_POR["1996"].obs = "três jogos da 2ª rodada da 1ª fase vêm sem resultado (\"---\") e ficam de fora"
_POR["1997"].obs = "a página só traz uma semifinal (ida e volta) e a final"

# "Académica" sozinha: a Académica Operária em 1999 e 2000 (as tabelas: "Académica [Boavista]"), a Académica do Sal em
# 2001 ("Académica (Sal)" na 1ª rodada)
for _t, _c in (("1999", "Académica Operária"), ("2000", "Académica Operária"), ("2001", "Académica do Sal")):
    _POR[_t].nomes["Académica"] = _c

# 2 pontos por vitória até 1996 (as tabelas de 1994 a 1996 fecham com 2; a de 1998, com 3); 1997 só tem mata-mata
for _x in EDICOES:
    if _x.ano_fim <= 1996:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula pelo ano civil, como o pacote
_OGOL_ROTULO: dict[str, str] = {}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
