"""Edições do 3º nível uruguaio (uru-3): o 3º nível de cada época, de 1913 a 2026 (escopo A, ok do Guilherme em 16/12/2026),
uma edição por título das listas da RSSSF (na pasta data/coleta/uru-3/rsssf/):

- División Extra (1913-1941; uruexchamp.html): o 3º nível até 1941 (depois, o 4º). 1925 e 1929 sem torneio.
- Divisional Intermedia (1942-1971; uru3champ.html), abaixo da Primera "B". 1948 não terminou (greve).
- Segunda División Amateur e sucessoras (1972-2026; uru3champ.html): Primera C, Liga Metropolitana Amateur, Segunda
  Divisional (B) Amateur, Primera Divisional Amateur (2021) e Tercera Divisional (2022 em diante). Calendário europeu de
  2007/08 a 2015/16: a lista põe o ano do fim (2010 = 2009/10); 2007 é a temporada 2007/08.
Ficam de fora os campeonatos do interior (OFI, amadores, outra organização) e a Divisional D e as Extras de 1942 em diante
(4º nível). Antes de 1994 só há o campeão; 1994 só com as tabelas.

Fontes dos jogos por edição: trechos [(página da RSSSF, linha inicial, linha final)]: as páginas do 3º nível de 1999 a
2008/09 (uru3-*, nesta coleta) e a seção do 3º nível das páginas anuais da uru-1 (data/coleta/uru-1/rsssf/, só leitura) em
1996-1998 e de 2009/10 em diante; tabelas: trechos lidos só pelas tabelas (1994).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "uru-3"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_URU1 = RAIZ / "data" / "coleta" / "uru-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final); vale depois do primeiro jogo
FIM_PADRAO = (r"^(Divisional D\b|Divisi[oó]n Extra|OFI \d{4}|Futbol del Interior|F[uú]tbol del Interior|"
              r"overview of regional|Copa AUF|About this document|list of|"
              r"\d{4}(/\d{2})? \((1st|2nd|3rd|ofi|OFI)|\d{4}(/\d{2})?\.$)")


@dataclass
class Edicao:
    temporada: str                      # "1913", "1972", "2009/10", "2026"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # campeão como na lista da RSSSF ("" = sem campeão)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # chave da página da Wikipédia em espanhol (não usado na uru-3 por ora)
    wiki_fases: set[str] | None = None  # (não usado)
    hist: str = ""                      # (não usado)
    ogol: int | None = None             # (não usado)
    espn: tuple[str, str] | None = None  # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)   # trechos lidos só pelas tabelas
    ranking: tuple[str, int, int] | None = None   # (não usado)
    vice: str = ""                      # (as listas da RSSSF não têm vice)
    so_campeao: bool = False            # edição sem jogos nem tabela: só o campeão
    so_tabelas: bool = False            # só as tabelas (1994): edição sem jogos

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return self.so_tabelas or (not self.trechos and self.wiki is None)


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


_SO = "só o campeão (lista da RSSSF)"
EDICOES: list[Edicao] = []
# División Extra, 1913-1941 (uruexchamp.html)
_EXTRA = {1913: "Independencia", 1914: "Charley", 1915: "Worcester", 1916: "Liverpool", 1917: "Miramar", 1918: "Fénix",
          1919: "Lito", 1920: "Colón", 1921: "Bella Vista", 1922: "Capurro", 1923: "Belgrano", 1924: "Washington",
          1926: "Tiro Federal", 1927: "Tiro Federal", 1928: "Oriental", 1930: "Maroñas", 1931: "Deportivo Juventud",
          1932: "Última Hora", 1933: "La Luz", 1934: "Artigas", 1935: "Bolton Wanderers", 1936: "Uruguay Montevideo",
          1937: "Miramar", 1938: "Artigas", 1939: "San Carlos", 1940: "Rosarino Central", 1941: "Olivol"}
# D-146 A (decisão do Guilherme de 16/12/2026, valendo como o ok da regra de 25/12, dado em 26/12; URU3-020): 1913 Defensor
# (Wikipédia es, Tercera categoría: "Primera edición de la Tercera Extra", citando elarea, 2022), com a nota da RSSSF
_EXTRA[1913] = "Defensor"
# D-145 A (decisão do Guilherme de 16/12/2026, ok em 26/12; URU3-021): de 1932 a 1935 o 3º nível é a Divisional Intermedia da
# Liga Uruguaya de Football Amateur (a uru-2 já usa a Primera División da Liga Amateur como 2º nível); a División Extra da AUF
# desses anos (Última Hora, La Luz, Artigas, Bolton Wanderers, uruexchamp.html) fica fora (4º nível de fato)
_LUFA = {1932: "Wilson", 1933: "Montevideo Olimpia", 1934: "Maroñas", 1935: "Miramar"}
_EXTRA.update(_LUFA)
_OBS_EXTRA = {
    1913: "só o campeão (Wikipédia es, Tercera categoría de fútbol en Uruguay; decisão D-146 A do Guilherme): a RSSSF "
          "(uruexchamp.html) dá o Independencia, que é também o campeão da 2ª divisão (uru-2) de 1913",
    **{_a: "só o campeão (Wikipédia es, Tercera categoría de fútbol en Uruguay: \"Divisional Intermedia (Liga Amateur)\", "
           "segunda categoría de la estructura amateur; decisão D-145 A do Guilherme): a División Extra da AUF deste ano "
           f"(campeão {_x} pela RSSSF, uruexchamp.html) fica fora"
       for _a, _x in {1932: "Última Hora", 1933: "La Luz", 1934: "Artigas", 1935: "Bolton Wanderers"}.items()},
}
for _a, _c in _EXTRA.items():
    EDICOES.append(_e(str(_a), _a, _a, [], f"Divisional Intermedia (Liga Amateur) {_a}" if _a in _LUFA else f"División Extra {_a}",
                      campeao_rsssf=_c, so_campeao=True,
                      obs=_OBS_EXTRA.get(_a) or (_SO + (" (uruexchamp.html; 1925 e 1929 sem torneio)" if _a in (1924, 1926, 1928, 1930) else ""))))
# Divisional Intermedia, 1942-1971 (uru3champ.html)
_INTER = {1942: "C:A: Fénix", 1943: "Danubio F.C.", 1944: "Olivol F.C.", 1945: "Bahía F.C.", 1946: "Club Canillitas del Uruguay",
          1947: "C.A. Artigas", 1948: "", 1949: "C:A: Fénix", 1950: "Uruguay Montevideo F.C.", 1951: "C.S. Cerrito",
          1952: "Mar de Fondo F.C.", 1953: "Club Canillitas del Uruguay", 1954: "Colón F.C.", 1955: "Uruguay Montevideo F.C.",
          1956: "C.A. Progreso", 1957: "Uruguay Montevideo F.C.", 1958: "Mar de Fondo F.C.", 1959: "C.A. Bella Vista",
          1960: "Club Social y Deportivo Huracán Buceo", 1961: "Mar de Fondo F.C.", 1962: "La Luz F.C.", 1963: "C.A. Progreso",
          1964: "C.A. Platense", 1965: "Uruguay Montevideo F.C.", 1966: "C.A. Rentistas",
          1967: "Club Social y Deportivo Huracán Buceo", 1968: "C.A. Alto Perú", 1969: "Mar de Fondo F.C.", 1970: "C.S. Cerrito",
          1971: "Misiones F.C."}
for _a, _c in _INTER.items():
    EDICOES.append(_e(str(_a), _a, _a, [], f"Divisional Intermedia {_a}", campeao_rsssf=_c, so_campeao=True,
                      obs="campeonato não terminou (greve), sem campeão" if _a == 1948 else _SO))
# Segunda División Amateur e sucessoras, 1972-2026 (uru3champ.html)
_AMAT = {1972: "Salus F.C.", 1973: "Club Social y Deportivo Villa Española", 1974: "Misiones F.C.", 1975: "C.A. Progreso",
         1976: "La Luz F.C.", 1977: "Salus F.C.", 1978: "C.A. Progreso", 1979: "Universidad Mayor F.C.",
         1980: "Club Social y Deportivo Villa Española", 1981: "C.A. Platense", 1982: "C.S. Cerrito",
         1983: "Huracán F.C. (Paso de la Arena, Montevideo)", 1984: "C.A. Villa Teresa", 1985: "C.S. Italiano",
         1986: "Club Social y Deportivo El Tanque Sisley", 1987: "Club Social y Deportivo Villa Española", 1988: "Colón F.C.",
         1989: "C.A. Basañez", 1990: "Huracán F.C. (Paso de la Arena, Montevideo)", 1991: "C:A: Fénix", 1992: "La Luz F.C.",
         1993: "Uruguay Montevideo F.C.", 1994: "C.A. Platense", 1995: "C.A. Juventud (Las Piedras, Canelones)",
         1996: "Club Social y Deportivo Villa Española", 1997: "Club Social y Deportivo El Tanque Sisley", 1998: "C.S. Cerrito",
         1999: "C.A. Villa Teresa", 2000: "Colón F.C.", 2001: "La Luz Tacurú F.C. (former La Luz)",
         2002: "Uruguay Montevideo F.C.", 2003: "La Luz Tacurú F.C.", 2004: "Club Oriental de Fútbol", 2005: "C.A. Platense",
         2006: "C.A. Boston River", 2007: "Club Oriental de Fútbol", 2009: "Club Oriental de Fútbol", 2010: "Huracán F.C.",
         2011: "C.A. Villa Teresa", 2012: "C.A. Torque", 2013: "Canadian S.C.", 2014: "Club Social y Deportivo Villa Española",
         2015: "Club Oriental de Fútbol", 2016: "C.S. Cerrito", 2017: "Albion F.C.", 2018: "C.A. Bella Vista",
         2019: "Rocha F.C.", 2020: "Uruguay Montevideo F.C.", 2021: "C.S. Miramar Misiones", 2022: "Tacuarembó F.C.",
         2023: "Colón F.C.", 2024: "C.A. Artigas", 2025: "Paysandú F.C.", 2026: "C.A. Bella Vista"}
# (página, linha inicial, linha final) da seção do 3º nível; None: até o FIM_PADRAO
_TRECHOS = {1996: ("uru96", 725, 812), 1997: ("uru97", 678, 826), 1998: ("uru98", 1070, 1289),
            **{_a: (f"uru3-{_a % 100:02d}", 0, None) for _a in range(1999, 2007)},
            2007: ("uru3-08", 0, None), 2009: ("uru3-09", 0, None),
            2010: ("uru2010", 1429, None), 2011: ("uru2011", 1279, None), 2012: ("uru2012", 1312, None),
            2013: ("uru2013", 1326, None), 2014: ("uru2014", 1392, None), 2015: ("uru2015", 1467, None),
            2016: ("uru2016", 1346, None), 2017: ("uru2017", 1736, None), 2018: ("uru2018", 1569, None),
            2019: ("uru2019", 1506, None), 2020: ("uru2020", 1638, None), 2021: ("uru2021", 1357, None),
            2022: ("uru2022", 1708, None), 2023: ("uru2023", 1904, None), 2024: ("uru2024", 1821, None),
            2025: ("uru2025", 1813, None), 2026: ("uru2026", 1944, None)}
_NOMES = [(1972, "Segunda División Amateur"), (1994, "Primera C"), (1996, "División de Aficionados"),
          (1997, "Liga Metropolitana Amateur"), (2009, "Segunda Divisional B Amateur"), (2010, "Segunda Divisional Amateur"),
          (2012, "Segunda División B Amateur"), (2021, "Primera Divisional Amateur"), (2022, "Tercera Divisional")]
for _a, _c in _AMAT.items():
    if _a == 2007:   # URU3-017 (parte 3b, 25/12/2026): o campeonato de 2007 (Apertura e Clausura de 2007; jogos de agosto a
        # dezembro de 2007; uru3-08: "championship 2007"; Wikipédia es: 2007); antes era a edição "2007/08"
        _t, _ini, _fim = "2007", 2007, 2007
    elif 2009 <= _a <= 2016:
        _t, _ini, _fim = f"{_a - 1}/{_a % 100:02d}", _a - 1, _a
    else:
        _t, _ini, _fim = str(_a), _a, _a
    _nome = next(n for a0, n in reversed(_NOMES) if a0 <= _a)
    _tr = [_TRECHOS[_a]] if _a in _TRECHOS else []
    _tab = [("uru94", 517, 545)] if _a == 1994 else []
    EDICOES.append(_e(_t, _ini, _fim, _tr, f"{_nome} {_t}", campeao_rsssf=_c, tabelas=_tab, so_tabelas=bool(_tab),
                      so_campeao=not _tr and not _tab,
                      obs="" if _tr else "só as tabelas (página anual da uru-1)" if _tab else _SO))
# 2026: Torneo Inicial (séries e mata-mata) e Torneo Final (turno único) na mesma temporada. O mata-mata do Torneo Inicial
# só decide o vencedor do torneio (vaga no Segundo Ascenso): fica com o prefixo do torneio e nível 0 no importar (parte 3b,
# 25/12/2026; antes "Semifinal" e "Final", que a regra do 3º acesso deixava no nível 0)
EDICOES[-1].fases = [(r"^Torneo Inicial Semifinals", "Torneo Inicial: Semifinal"), (r"^Torneo Inicial Final", "Torneo Inicial: Final"),
                     (r"^Torneo Final$", "Fase final"), (r"^Segundo Ascenso$", "Desempate do acesso")]
# URU3-005 e RC5-416 (D-260, ok do Guilherme em 29/12/2026): a página de 22/12/2026 traz a última rodada do Torneo Final e o
# Segundo Ascenso (13/12, Bella Italia 2-0 Deutscher FK, "Sportivo Bella Italia promoted"): o desempate do acesso fica fora da
# campanha e da ordem (plano 2.2); o vice é o 2º do Torneo Final
EDICOES[-1].obs = ("vice Sportivo Bella Italia (decisão do Guilherme de 29/12/2026, D-260): 2º do Torneo Final (35 pontos) e "
                   "vencedor do Segundo Ascenso (2-0 no Deutscher FK, em 13/12, promovido); CD Colonia em 3º (34 pontos); "
                   "RSSSF uru2026, versão de 22/12/2026; a Wikipédia em espanhol também dá o Bella Italia como vice")
assert EDICOES[-1].temporada == "2026"
_POR_T = {e.temporada: e for e in EDICOES}
# URU3-006 (parte 3b): o playoff de março de 1999 (Villa Teresa x El Tanque Sisley, a vaga que sobrou na 2ª divisão de 1999)
# vem numa frase, sem título; é a promoção contra a 2ª divisão (fora da campanha e da classificação; antes caía na liguilla)
_POR_T["1998"].fases = [(r"^in 1999, therefore an additional playoff", "Desempate da promoção (contra a 2ª divisão)")]
# URU3-016 (parte 3b): o vice fica o da fonte base (RSSSF), com a divergência da Wikipédia em espanhol na observação
_POR_T["1996"].obs = ("vice El Tanque Sisley pela RSSSF (a 2ª fase da página tem só 2 rodadas; El Tanque Sisley e Salus com 4 "
                      "pontos); a Wikipédia em espanhol (Primera División Amateur, Ediciones disputadas) dá o Salus como vice "
                      "e o El Tanque Sisley em 3º")
_POR_T["2012/13"].obs = ("a RSSSF (uru2013) só traz a Liguilla Final, com 4 clubes (Canadian, Basáñez, Oriental e Uruguay "
                         "Montevideo); a Wikipédia em espanhol diz que o Canadian ganhou a semifinal do Uruguay Montevideo nos "
                         "pênaltis e dá o Uruguay Montevideo como vice; fica o vice da Liguilla da RSSSF (Basáñez)")
