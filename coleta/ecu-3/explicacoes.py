"""Correções e explicações da coleta do 3º nível equatoriano (ecu-3, Segunda Categoría), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_W = "a tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol (a página não diz qual jogo)"
EXPLICACOES: dict[str, list[str]] = {
    "2002": ["Os grupos dos Zonales só têm os pontos na RSSSF (sem os jogos): entram a segunda fase (três chaves de ida e "
             "volta) e o grupo final."],
    "2003": ["Os Zonales só têm alguns resultados (\"Known results\") e as tabelas sem números; os playoffs de zona trazem "
             "a volta sem placar em duas zonas (Cumandá x Tungurahua, Huaquillas x LDU de Loja): fica só a ida."],
    "2004": ["Os Zonales só têm alguns resultados (só o grupo 4E completo, com tabela); os playoffs de zona vêm sem placar "
             "(\"Atl. Universitario lt Tungurahua SC\"): ficam de fora."],
    "2006": ["Zona 1: a tabela da RSSSF não bate com os jogos da página em um resultado de UT Equinoccial x Deportivo Otavalo "
             "(e 1 gol do Sociedad Deportivo Santo Domingo); a página não diz qual. Ficam os jogos."],
    "2007": ["As tabelas da RSSSF vêm sem o ponto depois da posição (\"1 Independ. José Terán\") e não entram na conferência; "
             "os jogos fecham com elas na leitura à vista."],
    "2010": ["Falta na página da RSSSF o jogo Gremio x Venecia da 6ª rodada (a linha vem cortada: \"necia\"); as tabelas "
             "dão 9 jogos aos dois."],
    "2011": ["A página da Wikipédia tem os quadros de resultados dos Zonales e dos hexagonais vazios: entram só os dois jogos "
             "da final e as tabelas."],
    "2012": [f"Alianza de Guano, Sporting Bolívar, 3 de Julio, Alianza del Pailón e Anaconda: {_W}."],
    "2014": [f"Zonas 1 e 2 (Anaconda, Brasilia, Deportivo Sarayaku, Los Ases, New Star): {_W}.",
             "Hexagonal: Anaconda 3-1 Fuerza Amarilla (fecha 7) — a nota da página diz que o Anaconda perdeu os pontos; a "
             "tabela tira o jogo dos dois (derrota sem gols para os dois clubes). Fica o placar de campo, com a divergência "
             "nos dois clubes."],
    "2015": [f"Cruz del Vado e Deportivo Sucúa: {_W}."],
}
