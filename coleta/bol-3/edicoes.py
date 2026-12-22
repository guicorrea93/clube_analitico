"""Edições do 3º nível boliviano (bol-3): a Copa Bolivia (escopo A, aprovado pelo Guilherme em 22/12/2026), 5 edições de
2012 a 2016, uma por título da lista da RSSSF (bolcuphist.html, seção "Copa Bolivia" de 2012-2016, na pasta da bol-1).

A Copa Bolivia foi o 3º nível nacional na época da Nacional B (2º nível de 2011/12 a 2015/16): os vices das 9 ligas
departamentais (e, em alguns anos, o vice do Torneo Nacional Interprovincial e os 3ºs de La Paz e Santa Cruz), em grupos
numa sede e mata-mata; os primeiros sobem à Nacional B. Ficam de fora o Torneo Nacional Interprovincial (2011-2019, rota
paralela dos clubes de província) e as ligas departamentais (Primera A), que podem virar competições à parte; e a "Copa
Bolivia" de 1976-2002 da mesma página (copa da liga da 1ª divisão, depois Copa Aerosur).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da Copa Bolivia das páginas anuais da bol-1
  (data/coleta/bol-1/rsssf/, só leitura), 2013 a 2016;
- wiki: chave da página da Wikipédia em espanhol "Copa Bolivia <ano>" (data/coleta/bol-3/wikipedia/es_<chave>.txt): os
  jogos de 2012 (a RSSSF não tem a Copa Bolivia de 2012) e a ficha (campeão, vice) de todas.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bol-3"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_BOL1 = RAIZ / "data" / "coleta" / "bol-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = r"^(Third Level|Tercera Divisi|Primera A|list of|About this document)"


@dataclass
class Edicao:
    temporada: str                      # "1989", "2011/12", "2016/17", "2026"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está em bolcuphist.html ("" = o da lista pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # chave da página da Wikipédia em espanhol (jogos)
    wiki_fases: set[str] | str | None = None   # com trechos: fases que vêm da Wikipédia ("*": todas as que ela tem)
    hist: str = ""                      # (não usado)
    ogol: int | None = None             # (não usado)
    espn: tuple[str, str] | None = None  # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)   # trechos lidos só pelas tabelas
    ranking: tuple[str, int, int] | None = None   # (não usado)
    torneio: str = ""                   # (não usado)
    chave_wiki: str = ""                # página da Wikipédia da ficha (campeão, vice, artilheiro)

    @property
    def pontos_vitoria(self) -> int:
        return 3

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


_CB = "Copa Bolivia"
# seção da Copa Bolivia nas páginas anuais da bol-1 (do título "Copa Bolivia <ano>" ao fim da página)
_TRECHOS = {2013: ("bol2013", 1056, None), 2014: ("bol2014", 919, None), 2015: ("bol2015", 916, None),
            2016: ("bol2016", 970, None)}


def _ed(ano: int, **kw) -> Edicao:
    t = _TRECHOS.get(ano)
    kw.setdefault("wiki", None if t else str(ano))
    return Edicao(str(ano), ano, ano, [t] if t else [], f"{_CB} {ano}", chave_wiki=str(ano), **kw)


EDICOES: list[Edicao] = [
    _ed(2012),   # a RSSSF não tem a Copa Bolivia de 2012: tudo da Wikipédia
    _ed(2013),   # a RSSSF tem todos os jogos
    # 2014 e 2015: a RSSSF só tem as tabelas dos grupos (e, em 2014, o 3º lugar e a final): os grupos vêm da Wikipédia
    _ed(2014, wiki="2014", wiki_fases={""}),
    _ed(2015, wiki="2015", wiki_fases={""}),   # sem 3º lugar e sem final (canceladas)
    _ed(2016),   # só as tabelas dos grupos; sem 3º lugar e sem final (canceladas)
]
assert len(EDICOES) == 5, len(EDICOES)
