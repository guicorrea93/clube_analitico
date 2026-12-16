"""Correções e explicações da coleta da 2ª divisão peruana (per-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
_DATA_CIDADE = "linha com a data e a cidade antes do jogo (\"Dec 20   Lima   A - B   4-1\"): vai para o formato do leitor"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("peru98", 916): ("Dec 20   Lima     Deportivo Municipal - Hijos de Yurimaguas    4-1  [aet]",
                      "Deportivo Municipal   4-1   Hijos de Yurimaguas  [aet]", _DATA_CIDADE),
    ("peru98", 921): ("Dec 19  Lima      Deportivo Zúñiga - Virgen de Chapi           3-3  [aet, 5-6 pen]",
                      "Deportivo Zúñiga   3-3   Virgen de Chapi  [aet, 5-6 pen]", _DATA_CIDADE),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_TAB = ("as linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página "
        "(ou de um jogo que falta nela); sem outra fonte com os jogos")
EXPLICACOES: dict[str, list[str]] = {
    "1929": ["A lista da RSSSF dá o Sportivo Uruguay (División Intermedia); a Wikipédia em espanhol dá o Lawn Tennis (\"Primera "
             "División B\"): fica a RSSSF."],
    "1936": ["A lista da RSSSF dá o Telmo Carbajo; a Wikipédia em espanhol dá o Deportivo Municipal: fica a RSSSF."],
    "1940": ["A lista da RSSSF dá o Telmo Carbajo; a Wikipédia em espanhol dá dois campeões (Santiago Barranco, de Lima, e "
             "Telmo Carbajo, do Callao): fica a RSSSF."],
    "1949 I": ["A lista da RSSSF dá dois campeões, Ciclista Lima e Jorge Chávez (a Wikipédia em espanhol dá só o Jorge "
               "Chávez): uma edição por campeão (decisão do Guilherme, 16/12/2026)."],
    "1983": ["Segunda División \"experimental\": só a tabela final da RSSSF."],
    "1984 Intermedia": ["A Intermedia de 1984 (\"Intermedia A Metropolitano\") está na lista da Región IX da RSSSF; a "
                        "Wikipédia em espanhol dá o campeão (Asociación Deportiva San Agustín) como da 2ª divisão."],
    "1986 I": ["A lista da RSSSF dá dois campeões, Deportivo AELU e Internazionale Cantolao (a Wikipédia em espanhol dá só o "
               "Internazionale San Borja): uma edição por campeão."],
    "1987 I": ["A lista da RSSSF dá dois campeões, Deportivo AELU e Guardia Republicana (a Wikipédia em espanhol dá só o "
               "AELU): uma edição por campeão."],
    "1998": ["O playoff da promoção (Deportivo Municipal 4-1 Hijos de Yurimaguas) e o do rebaixamento (Deportivo Zúñiga x "
             "Virgen de Chapi) vêm com a data e a cidade antes do jogo: as linhas foram reescritas no formato do leitor."],
    "2006": ["A \"Liga Distrital de Arequipa\" da página (linha 1298 em diante, a base da Copa Perú) fica de fora."],
    "2009": ["A \"Liga Superior del Departamento de Arequipa\" e a \"Liga Distrital de Callao\" da página (linha 1421 em "
             "diante) ficam de fora."],
    "2012": ["Os jogos do Hijos de Acosvinchos decididos fora de campo contam na tabela da RSSSF de outro jeito (os gols do "
             "W.O.). " + _TAB[0].upper() + _TAB[1:] + "."],
    "2020": ["A \"Liga Distrital de Arequipa\" da página (linha 1137 em diante) fica de fora."],
}
EXPLICACOES["1949 II"] = EXPLICACOES["1949 I"]
EXPLICACOES["1986 II"] = EXPLICACOES["1986 I"]
EXPLICACOES["1987 II"] = EXPLICACOES["1987 I"]
for _t in ("2000", "2001", "2008", "2011", "2013", "2017", "2019", "2021", "2024", "2025", "2026"):
    EXPLICACOES.setdefault(_t, []).append(_TAB[0].upper() + _TAB[1:] + ".")
