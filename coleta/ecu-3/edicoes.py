"""Edições do 3º nível equatoriano (ecu-3, Segunda Categoría; escopo A, ok do Guilherme em 22/12/2026): os anos em que a
Segunda Categoría foi o 3º nível, uma edição por título da lista da RSSSF (ecua2champ.html, parte "Segunda División (2nd or
3rd level)", com o vice): 1971-1972, 1974-1982 e 1989-2024; 2025 e 2026 pela ficha da Wikipédia em espanhol (a lista vai até
2024; D-30 em 2026). Nos outros anos (1967-1970, 1973, 1983-1988) ela foi o 2º nível e está na ecu-2.

Só a etapa nacional (os Zonales / "Zonal de Ascenso" / "Ascenso Nacional", com os campeões e vices provinciais, e as fases
finais): os campeonatos provinciais das associações (que as páginas trazem antes, 2004 e 2010 na RSSSF; as "fases
provinciais" da Wikipédia) ficam de fora.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção do 3º nível das páginas anuais da ecu-1
  (data/coleta/ecu-1/rsssf/, só leitura): 2002-2010;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/ecu-3/wikipedia/es_<chave>.txt, "Segunda Categoría de Ecuador
  <ano>"): a etapa nacional de 2011 a 2026.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "ecu-3"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_ECU1 = RAIZ / "data" / "coleta" / "ecu-1" / "rsssf"
PASTA_URU1 = PASTA_ECU1   # (nome usado pelo leitor copiado da uru-2)
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = r"^(About this document|list of|\d{4}\.?$)"


@dataclass
class Edicao:
    temporada: str                      # "1971", "2013"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # campeão como na lista
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)
    wiki: str | None = None
    wiki_fases: set[str] | None = None
    hist: str = ""
    ogol: int | None = None
    espn: tuple[str, str] | None = None
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    ranking: tuple[str, int, int] | None = None
    vice: str = ""                      # vice da lista da RSSSF (ou da ficha da Wikipédia em 2025 e 2026)
    so_campeao: bool = False            # sem jogos nem tabela: só o campeão (e o vice)
    so_tabelas: bool = False            # (não usado)
    etapa: str | None = None            # (não usado)
    # faixas de linhas com fase e/ou grupo próprios, aplicadas depois da leitura (como na arg-3): [(página, linha inicial,
    # linha final, fase ou None, grupo ou None)]
    zonas: list[tuple[str, int, int, str | None, str | None]] = field(default_factory=list)

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


# lista da RSSSF, parte do 3º nível ("o" entre dois nomes: a lista não sabe qual foi o vice: fica sem vice)
_LISTA = {1971: ("América de Ambato", "Guayaquil Sport"), 1972: ("Atlético Riobamba", ""),
          1974: ("Técnico Universitario", "Libertad de Ambato"), 1975: ("Macará", "U.D. Valdez"),
          1976: ("Everest", "América de Ambato"),
          # D-202 B (ECU3-015, ECU3-017, 24/12/2026): 1977 Milagro campeão e América de Ambato vice (Wikipédia es, com El
          # Comercio e El Telégrafo de 1977; a RSSSF dá o Deportivo Quevedo campeão e o Milagro vice); 1978-1982 com o vice
          # da es, que é sempre um dos dois nomes que a RSSSF dá ("Macará o Politécnico" etc.)
          1977: ("Milagro Sporting Club", "América de Ambato"),
          1978: ("Liga Deportiva Estudiantil (Guayaquil)", "Politécnico"), 1979: ("Macará", "Politécnico"),
          1980: ("Deportivo del Valle (Portoviejo)", "San Camilo"), 1981: ("Liga Deportiva Estudiantil (Guayaquil)", "Juventud Italiana"),
          1982: ("Milagro Sporting Club", "Politécnico"),
          1989: ("Centro Juvenil Deportivo", "LDU de Loja"), 1990: ("Green Cross", "Espoli"),
          1991: ("2 De Marzo (Atuntaqui)", "Santos F.C. (El Guabo)"), 1992: ("Audaz Octubrino", "9 de Octubre"),
          1993: ("Olmedo", "Panamá S.c."), 1994: ("Deportivo Quevedo", "Flamengo (Latacunga)"),
          1995: ("Imbabura S.C.", "Santa Rita (Vinces)"), 1996: ("Macará", "Esmeraldas Petrolero"),
          1997: ("Deportivo Quinindé", "Audaz Octubrino"), 1998: ("Universidad Católica", "Esmeraldas Petrolero"),
          1999: ("Deportivo Saquisili", "Santos F.C."), 2000: ("UD Juvenil (Quinindé)", "LDU de Loja"),
          2001: ("Manta Fútbol Club", "América de Quito"), 2002: ("Deportivo Quevedo", "LDU de Loja"),
          2003: ("LDU de Loja", "LDU de Portoviejo"), 2004: ("Tungurahua SC (Ambato)", "Esmeraldas Petrolero"),
          2005: ("Deportivo Azoguez", "Imbabura S.C."), 2006: ("CSCD Brasilia (Quininde)", "Municipal Cañar"),
          2007: ("Independiente José Terán (Sangolqui)", "Grecia"), 2008: ("Rocafuerte Fútbol Club", "Atlético Audaz"),
          2009: ("Universidad Técnica de Cotopaxi", "Club Deportivo River Plate (Guayaquil)"),
          2010: ("Valle del Chota", "Deportivo Quevedo"), 2011: ("Ferroviarios", "Mushuc Runa S.C."),
          2012: ("S.D. Aucas", "Municipal Cañar"), 2013: ("Delfín Sporting Club", "LDU de Portoviejo"),
          2014: ("Gualaceo S.C.", "Fuerza Amarilla S.C."), 2015: ("Clan Juvenil", "Colón Fútbol Club"),
          2016: ("América de Quito", "Santa Rita (Vinces)"), 2017: ("Club Deportivo Puerto Quito", "Orense S.C. (Machala)"),
          2018: ("Alianza Cotopaxi", "Duros del Balón"), 2019: ("Chacaritas S.C. (Pelileo)", "9 de Octubre"),
          2020: ("Guayaquil Sport", "Cumbayá F.C."), 2021: ("Libertad F.C.", "Imbabura S.C."),
          2022: ("Cuniburo F.C.", "Vargas Torres"), 2023: ("Leones del Norte", "San Antonio F.C."),
          2024: ("22 de Julio F.C.(Esmeraldas)", "Club Atlético Vinotinto"),
          2025: ("Liga de Portoviejo", ""), 2026: ("Patria", "")}
# notas das decisões D-202 B e D-203 B (24/12/2026), na observação da edição
_ES = "Wikipédia es (Historial de \"Segunda Categoría de Ecuador\") e en (List of champions)"
_NOTAS = {
    1971: "D-203 B: edição com aviso, sem contar título; entre 1968 e 1974 só houve torneios provinciais de ascenso (NB da "
          "lista da RSSSF; Wikipédia es): o campeão e o vice são os da lista da RSSSF",
    1977: "D-202 B: campeão e vice pela " + _ES + ", que cita El Comercio e El Telégrafo de 1977; a lista da RSSSF dá o "
          "Deportivo Quevedo campeão e o Milagro vice. O Deportivo Quevedo também subiu, como campeão provincial de Los Ríos",
    1975: "D-202 B: vice pela RSSSF; a " + _ES + " dá o Politécnico",
    1976: "D-202 B: vice pela RSSSF; a " + _ES + " dá a Universidad Técnica de Manabí",
    2000: "D-202 B: vice pela RSSSF; a " + _ES + " dá o Deportivo Otavalo",
    2001: "D-202 B: vice pela RSSSF; a " + _ES + " dá a LDU de Loja",
    1978: "D-202 B: vice pela " + _ES + "; a lista da RSSSF dá \"Macará o Politécnico\"",
    1979: "D-202 B: vice pela " + _ES + "; a lista da RSSSF dá \"Deportivo del Valle o Politécnico\"",
    1980: "D-202 B: vice pela " + _ES + "; a lista da RSSSF dá \"Milagro S.C. o San Camilo\"",
    1981: "D-202 B: vice pela " + _ES + "; a lista da RSSSF dá \"América de Ambato o Juventud Italiana\"",
    1982: "D-202 B: vice pela " + _ES + "; a lista da RSSSF dá \"Brasil o Politécnico\"",
    # ECU3-024: o campeão e o vice de 2018 não estão na Serie B de 2019
    2018: "a Wikipédia es diz que o Alianza Cotopaxi e o Duros del Balón subiram à Serie B de 2019 (El Comercio de "
          "15/12/2018), mas nenhum dos dois está na Serie B de 2019 (10 clubes, ecu-2): não jogaram a Serie B",
}
_NOTAS[1972] = _NOTAS[1974] = _NOTAS[1971]
# etapa nacional na RSSSF: (página, linha inicial, linha final)
_TRECHOS = {2002: ("ecua02", 864, 969), 2003: ("ecua03", 1141, 1308), 2004: ("ecua04", 1292, 1467),
            2005: ("ecua05", 1415, 1820), 2006: ("ecua06", 1245, 1648), 2007: ("ecua07", 1235, 1763),
            2008: ("ecua08", 1189, 1266), 2009: ("ecua09", 1262, 1885), 2010: ("ecua2010", 1725, 2174)}
# fase e grupo por faixa de linhas: "" = Zonales (1ª fase, um grupo por zona ou subgrupo); "Quartas de final" = o playoff de
# zona (2003-2006) e a segunda fase de mata-mata (2002, 2007, 2008), que dão as vagas do grupo final; "Fase final" = o
# cuadrangular / liguilla final. Grupo "" na 1ª fase de 2010 (rodadas juntas): o grupo sai das tabelas (conferir.py).
Q, F = "Quartas de final", "Fase final"
_ZONAS = {
    2002: [("ecua02", 920, 938, Q, ""), ("ecua02", 938, 969, F, "")],
    2003: [("ecua03", 1150, 1165, "", "Zona 1"), ("ecua03", 1165, 1187, "", "Zona 2"), ("ecua03", 1187, 1196, Q, "Zona 2"),
           ("ecua03", 1196, 1218, "", "Zona 3"), ("ecua03", 1218, 1227, Q, "Zona 3"), ("ecua03", 1227, 1249, "", "Zona 4"),
           ("ecua03", 1249, 1258, Q, "Zona 4"), ("ecua03", 1258, 1308, F, "")],
    2004: [("ecua04", 1297, 1316, "", "Zona 1"), ("ecua04", 1318, 1330, "", "Zona 2A"), ("ecua04", 1330, 1342, "", "Zona 2B"),
           ("ecua04", 1342, 1346, Q, "Zona 2"),   # ECU3-022: os playoffs de zona ("lt": vencedor sem placar)
           ("ecua04", 1348, 1360, "", "Zona 3C"), ("ecua04", 1360, 1372, "", "Zona 3D"), ("ecua04", 1372, 1376, Q, "Zona 3"),
           ("ecua04", 1378, 1415, "", "Zona 4E"), ("ecua04", 1415, 1427, "", "Zona 4F"), ("ecua04", 1427, 1431, Q, "Zona 4"),
           ("ecua04", 1431, 1467, F, "")],
    2005: [("ecua05", 1425, 1499, "", "Zona 1"), ("ecua05", 1501, 1539, "", "Zona 2A"), ("ecua05", 1539, 1577, "", "Zona 2B"),
           ("ecua05", 1577, 1586, Q, "Zona 2"), ("ecua05", 1588, 1630, "", "Zona 3C"), ("ecua05", 1630, 1669, "", "Zona 3D"),
           ("ecua05", 1669, 1678, Q, "Zona 3"), ("ecua05", 1680, 1718, "", "Zona 4E"), ("ecua05", 1718, 1757, "", "Zona 4F"),
           ("ecua05", 1757, 1766, Q, "Zona 4"), ("ecua05", 1766, 1820, F, "")],
    2006: [("ecua06", 1255, 1323, "", "Zona 1"), ("ecua06", 1325, 1363, "", "Zona 2A"), ("ecua06", 1363, 1401, "", "Zona 2B"),
           ("ecua06", 1401, 1411, Q, "Zona 2"), ("ecua06", 1413, 1451, "", "Zona 3C"), ("ecua06", 1451, 1492, "", "Zona 3D"),
           ("ecua06", 1492, 1502, Q, "Zona 3"), ("ecua06", 1504, 1545, "", "Zona 4E"), ("ecua06", 1545, 1586, "", "Zona 4F"),
           ("ecua06", 1586, 1597, Q, "Zona 4"), ("ecua06", 1597, 1648, F, "")],
    2007: [("ecua07", 1253, 1303, "", "Zona 1A"), ("ecua07", 1303, 1353, "", "Zona 1B"), ("ecua07", 1355, 1439, "", "Zona 2C"),
           ("ecua07", 1439, 1490, "", "Zona 2D"), ("ecua07", 1490, 1539, "", "Zona 3E"), ("ecua07", 1539, 1588, "", "Zona 3F"),
           ("ecua07", 1588, 1633, "", "Zona 4G"), ("ecua07", 1633, 1679, "", "Zona 4H"), ("ecua07", 1679, 1700, Q, ""),
           ("ecua07", 1700, 1763, F, "")],
    2008: [("ecua08", 1193, 1212, Q, ""), ("ecua08", 1212, 1266, F, "")],
    2009: [("ecua09", 1269, 1359, "", "Norte A"), ("ecua09", 1359, 1444, "", "Norte B"), ("ecua09", 1444, 1528, "", "Centro C"),
           ("ecua09", 1528, 1609, "", "Centro D"), ("ecua09", 1609, 1695, "", "Sul E"), ("ecua09", 1695, 1785, "", "Sul F"),
           ("ecua09", 1785, 1885, F, "")],
    2010: [("ecua2010", 1735, 1744, "", "Norte 1"), ("ecua2010", 1744, 1753, "", "Norte 2"), ("ecua2010", 1755, 1764, "", "Centro 1"),
           ("ecua2010", 1764, 1773, "", "Centro 2"), ("ecua2010", 1775, 1784, "", "Sul 1"), ("ecua2010", 1784, 1793, "", "Sul 2"),
           ("ecua2010", 1793, 2082, "", ""), ("ecua2010", 2082, 2174, F, "")],
}
EDICOES: list[Edicao] = []
for _a, (_c, _v) in _LISTA.items():
    _tr = [_TRECHOS[_a]] if _a in _TRECHOS else []
    _wk = str(_a) if _a >= 2011 else None
    _so = not _tr and _wk is None
    _obs = "só o campeão e o vice (lista da RSSSF)" if _so else ""
    if _a == 1972:
        _obs += "; sem vice (a lista não diz)"
    if _a in _NOTAS:
        _obs += "; " + _NOTAS[_a]
    if _a == 2004:
        _obs = "sem os campeonatos provinciais de Guayas e Pichincha que a página traz antes dos Zonales"
    if _a == 2010:
        _obs = "sem a Copa Credife (campeonatos provinciais) que a página traz antes do Zonal de Ascenso"
    if _a >= 2025:
        _obs = "campeão pela ficha da Wikipédia em espanhol (a lista da RSSSF vai até 2024)" + ("; D-30" if _a == 2026 else "")
    EDICOES.append(_e(str(_a), _a, _a, _tr, f"Segunda Categoría {_a}", campeao_rsssf=_c, vice=_v, wiki=_wk,
                      so_campeao=_so, obs=_obs.strip("; "), zonas=_ZONAS.get(_a, [])))
