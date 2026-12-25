"""Edições do 3º nível paraguaio (par-3): a Primera B da região de Assunção, 1939-2026 (escopo A, ok do Guilherme em
22/12/2026), uma edição por título da lista da RSSSF (para3champ.html, até 2025; 2026 pela Wikipédia):
- Tercera División (1939-1951) e Segunda de Ascenso (1952-1996; a RSSSF chama a época toda de "Segunda de Ascenso"): só o
  campeão (lista da RSSSF) e o vice (lista do artigo "Primera División B Metropolitana (Paraguay)" da Wikipédia em
  espanhol), mais os jogos do fim de 1964 (RSSSF);
- Primera de Ascenso (1997-2007) e Primera División B (2008-2026). Não houve torneio em 1945-1947; o de 1954 não terminou;
  o de 2020 foi cancelado (pandemia).
O torneio do interior (Copa de Campeones da UFI, 1998-2007; Primera B Nacional, 2011-2026) fica de fora (escopo A).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção do 3º nível das páginas anuais da par-1
  (data/coleta/par-1/rsssf/, só leitura): 1964 (os jogos finais), 2000 (parcial), 2002-2003 (semifinais e final), 2004-2010;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/par-3/wikipedia/es_<chave>.txt): tabelas de 2005-2026 e
  jogos de 2012 e 2015-2026; nas edições com trechos, só as fases de wiki_fases;
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "par-3"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_PAR1 = RAIZ / "data" / "coleta" / "par-1" / "rsssf"
PASTA_URU1 = PASTA_PAR1   # (nome usado pelo leitor copiado da uru-2)
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Fourth Level|Fourth|Segunda Divisi[oó]n\b|Segunda de Ascenso\b|Primera Divisi[oó]n C\b|"
              r"Promotion/Relegation Playoffs? 2nd/3rd|U\.?F\.?I\b|UNION DEL F|Uni[oó]n del F[uú]tbol Interior|Campeonato U\.F\.I|"
              r"Third Level \(provincial\)|Third Level \d{4} \(provincial\)|About this document|list of|\d{4}\.?$)")


@dataclass
class Edicao:
    temporada: str                      # "1939", "2013"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # campeão como na lista ("" = o da RSSSF pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)
    wiki: str | None = None
    wiki_fases: set[str] | None = None
    renomeia: dict[str, str] = field(default_factory=dict)   # fase lida -> fase do pacote, só nesta edição
    wiki_jogos: str | None = None       # página dos jogos, quando não é a da temporada (o anexo)
    hist: str = ""
    ogol: int | None = None
    espn: tuple[str, str] | None = None
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    ranking: tuple[str, int, int] | None = None
    vice: str = ""                      # vice da lista da Wikipédia
    so_campeao: bool = False            # sem jogos nem tabela: só o campeão (e o vice)
    so_tabelas: bool = False            # só as tabelas: edição sem jogos
    etapa: str | None = None            # (não usado na par-3)
    classif_tabela: bool = False        # jogos parciais: a classificação é a tabela final publicada (com todos os clubes)
    parcial: str = ""                   # edição com só parte dos jogos: o que falta (entra no relatório e na observação)

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª e na 2ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return self.so_tabelas or self.so_campeao or (not self.trechos and self.wiki is None)


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


_SO = "só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela"
_NAO = {1945, 1946, 1947, 1954, 2020}


def _nome(a: int) -> str:
    if a <= 1951:
        return f"Tercera División {a}"
    if a <= 1996:
        return f"Segunda de Ascenso {a}"
    if a <= 2007:
        return f"Primera de Ascenso {a}"
    return f"Primera División B {a}"


EDICOES: list[Edicao] = []
for _a in range(1939, 2000):
    if _a in _NAO:
        continue
    EDICOES.append(_e(str(_a), _a, _a, [], _nome(_a), so_campeao=True, obs=_SO))
_POR = {e.temporada: e for e in EDICOES}
_POR["1964"].so_campeao, _POR["1964"].trechos = False, [("para64", 409, 450)]
_POR["1964"].fases = [(r"^Serie A Playoff", "Desempate da vaga"), (r"^Playoff Championship 3rd Level", "Final")]
_POR["1964"].parcial = ("só o desempate da Serie A e a final (RSSSF): as duas séries têm só a tabela de pontos, sem os "
                        "jogos")
# PAR3-008: em 1964 há jogos (o desempate e a final): a observação de "nenhuma fonte tem os jogos" não vale
_POR["1964"].obs = "campeão pela lista da RSSSF e vice pela lista da Wikipédia em espanhol"
_RSSSF = {2000: ("para00", 792, 830), 2002: ("para02", 1059, 1091), 2003: ("para03", 1051, 1086),
          2004: ("para04", 934, 1235), 2005: ("para05", 971, 1385), 2006: ("para06", 1122, 1449),
          2007: ("para07", 1069, 1405), 2008: ("para08", 1070, 1330), 2009: ("para09", 1234, 1489),
          2010: ("para2010", 1269, 1465)}
for _a in range(2000, 2011):
    _tr = [_RSSSF[_a]] if _a in _RSSSF else []
    EDICOES.append(_e(str(_a), _a, _a, _tr, _nome(_a), wiki=str(_a) if _a >= 2005 else None, wiki_fases=set()))
for _a in [*range(2011, 2020), *range(2021, 2027)]:
    EDICOES.append(_e(str(_a), _a, _a, [], _nome(_a), wiki=str(_a)))
_POR = {e.temporada: e for e in EDICOES}
_POR["2001"].so_campeao = True
_POR["2004"].ranking = ("para04", 1209, 1228)
_POR["2004"].parcial = ("167 de 210 jogos: a RSSSF pula as rodadas 4 a 9 e dá o Sportivo Ameliano x Deportivo Recoleta da "
                        "rodada 19 sem placar (\"bt\"); a classificação é a ordem da \"Final Standing\" da RSSSF (só os pontos)")
_POR["2001"].obs = ("só o campeão e o vice: a RSSSF dá só os pontos do Apertura e do Clausura (sem jogos) e nenhuma outra "
                    "fonte tem os jogos")
_POR["2000"].parcial = "só 18 jogos da fase regular (rodadas 1, 3 e duas sem número); a rodada 2 falta na RSSSF"
_POR["2002"].parcial = "só as semifinais (RSSSF): a final não tem placar (\"beat\") e a fase regular não tem jogos"
_POR["2003"].parcial = "só as semifinais e a final (RSSSF): a fase regular não tem jogos"
# 2011 e 2014: a tabela da Wikipédia só tem os jogos e os pontos (sem vitórias e gols) e a página não tem os jogos (2014: só
# os dois do repechaje contra o Ovetense, que ficam de fora com ela)
# PAR3-006 (23/12/2026): a classificação é a dessa tabela (posição, jogos e pontos; os outros números em branco), com os
# rebaixados da ficha ("descendidos"), como a "Final Standing" de 2004
for _a, _o in (("2011", "classificação pela tabela da Wikipédia em espanhol, que só tem os jogos e os pontos; nenhuma fonte "
                        "tem os jogos"),
               ("2014", "classificação pela tabela da Wikipédia em espanhol, que só tem os jogos e os pontos; a página só tem "
                        "os jogos do repechaje contra o vice da Primera B Nacional (Ovetense), que ficam de fora")):
    _POR[_a].so_campeao, _POR[_a].wiki, _POR[_a].obs = True, None, _o
_POR["2012"].renomeia = {"Clasificación": "Desempate do rebaixamento"}   # 12 de Octubre SD x 1° de Marzo (empate no último lugar)
_POR["2015"].renomeia = {"Clasificación": "Desempate do 2º lugar"}   # "Desempate por el subcampeonato" (Martín Ledesma x Yegros)
_POR["2012"].classif_tabela = _POR["2013"].classif_tabela = True
_POR["2012"].parcial = ("só as rodadas 1 a 4 e 22 da fase regular (30 de 132 jogos; a página não tem as outras), o desempate do "
                        "último lugar e o repechaje; a classificação é a tabela final da página")
_POR["2013"].parcial = ("só o repechaje contra o vice da Primera B Nacional (Ovetense): a fase regular não tem jogos em fonte "
                        "nenhuma; a classificação é a tabela final da Wikipédia em espanhol")
# 2026 terminou; a lista da RSSSF vai até 2025: campeão pela Wikipédia em espanhol (ficha e artigo geral)
_POR["2026"].campeao_rsssf = "12 de Octubre (Itauguá)"
_POR["2026"].obs = "campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2025)"
assert len(EDICOES) == 83, len(EDICOES)
