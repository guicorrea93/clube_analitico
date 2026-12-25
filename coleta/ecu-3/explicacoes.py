"""Correções e explicações da coleta do 3º nível equatoriano (ecu-3, Segunda Categoría), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # ECU3-022 (D-36, 24/12/2026): o jogo da 8ª rodada do Grupo Sul 1 sem placar na página ("JVC FC  -  Abuelos FC"); as
    # tabelas dão 9 jogos aos dois: não jogado. Entra na aba Jogos, fora dos totais
    "2010": [{"mandante": "JVC FC", "visitante": "Abuelos FC", "gm": None, "gv": None, "esp": "n/p", "grupo": "Sul 1",
              "fonte_id": "rsssf:ecua2010:1950", "data": None,
              "obs": "não jogado: a página dá o jogo sem placar e as tabelas dão 9 jogos aos dois clubes"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # ECU3-008 (24/12/2026): no Grupo B (Imbabura - Sucumbíos) a 4ª rodada só pode ser Valle del Chota x Deportivo Otavalo
    # (os outros dois jogam entre si); a tabela da página dá ao Otavalo 5 jogos e 3-4 e ao Deportivo Cotopaxi (Grupo A) 6
    ("ecua07", 1329): ("Deportivo Cotopaxi", "Deportivo Otavalo",
                       "ECU3-008: erro de digitação da página; o adversário do Valle del Chota na 4ª rodada do Grupo B é o "
                       "Deportivo Otavalo (pela rodada e pela tabela do grupo)"),
    # ECU3-009: o Grupo 3D é Tecni Club, LDU de Cuenca, UTP de Loja e Saragoza; na 5ª rodada sobra a LDU de Cuenca (a tabela
    # dá a ela 6 jogos, 5-1-0, 22-4)
    ("ecua06", 1475): ("LDU de Loja", "LDU de Cuenca",
                       "ECU3-009: erro de digitação da página; o adversário da UTP de Loja na 5ª rodada do Grupo 3D é a LDU "
                       "de Cuenca (pela rodada e pela tabela do grupo; a LDU de Loja jogava a Serie B)"),
    # ECU3-012: os "Known results" das Zonas 3 e 4 de 2003 não têm data: herdavam o "[Nov 8]"/"[Nov 9]" do playoff da zona
    # de cima
    ("ecua03", 1198): ("Known results:", "[dates?]", "ECU3-012: resultados sem data na página (não herdam a data de cima)"),
    ("ecua03", 1229): ("Known results:", "[dates?]", "ECU3-012: resultados sem data na página (não herdam a data de cima)"),
    # ECU3-022: os playoffs de zona de 2004 ("lt", vencedor sem placar) não têm data: herdavam a da 1ª rodada do grupo
    ("ecua04", 1342): ("Zonal Playoff", "[dates?]", "ECU3-022: playoff de zona sem data na página"),
    ("ecua04", 1372): ("Zonal Playoff", "[dates?]", "ECU3-022: playoff de zona sem data na página"),
    ("ecua04", 1427): ("Zonal Playoff", "[dates?]", "ECU3-022: playoff de zona sem data na página"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_W = "a tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol (a página não diz qual jogo)"
EXPLICACOES: dict[str, list[str]] = {
    "2002": ["Os grupos dos Zonales só têm os pontos na RSSSF (sem os jogos): entram a segunda fase (três chaves de ida e "
             "volta) e o grupo final."],
    "1971": ["D-203 B (ECU3-018, 24/12/2026): edição com aviso, sem contar título (coluna \"oficial\" = \"não\"): a "
             "própria lista da RSSSF diz \"between 1968 and 1974 only provincial tournaments to determine the promoted "
             "teams were played\", e a Wikipédia es (Historial) também; os nomes da lista são os ascendidos dos torneios "
             "provinciais."],
    "2003": ["Os Zonales só têm alguns resultados (\"Known results\") e as tabelas sem números; os playoffs de zona trazem "
             "a volta sem placar em duas zonas (Cumandá x Tungurahua, Huaquillas x LDU de Loja): fica só a ida.",
             "ECU3-012 (24/12/2026): os \"Known results\" das Zonas 3 e 4 ficam sem data (a página não dá; antes herdavam "
             "08 e 09/11/2003 do playoff da zona de cima)."],
    "2004": ["Os Zonales só têm alguns resultados (só o grupo 4E completo, com tabela).",
             "ECU3-022 (24/12/2026): os três playoffs de zona vêm sem placar, só com o vencedor (\"Atl. Universitario lt "
             "Tungurahua SC\"; Municipal Cañar x Huaquillas; Panamá x Esmeraldas Petrolero): entram como \"Quartas de "
             "final\" (o playoff de zona), sem data e sem placar, com o vencedor (Tungurahua, Huaquillas e Esmeraldas "
             "Petrolero) e a nota de placar desconhecido."],
    "2006": ["Zona 1: a tabela da RSSSF não bate com os jogos da página em um resultado de UT Equinoccial x Deportivo Otavalo "
             "(e 1 gol do Sociedad Deportivo Santo Domingo); a página não diz qual. Ficam os jogos.",
             "ECU3-009 (24/12/2026): UTP de Loja 0-2 LDU de Cuenca na 5ª rodada do Grupo 3D (a página escreve \"LDU de "
             "Loja\", que jogava a Serie B).",
             "ECU3-020 (24/12/2026): o \"Relegated\" do Segundo Hoyos Jácome (Grupo 4F) é a queda na associação provincial, "
             "por não comparecer à 6ª rodada (\"relegated from their district division\"): não é queda desta liga."],
    "2007": ["As tabelas da RSSSF vêm sem o ponto depois da posição (\"1 Independ. José Terán\"); o leitor as lê, e as das "
             "zonas entram na conferência (ECU3-013, 24/12/2026).",
             "ECU3-008 (24/12/2026): Valle del Chota 1-1 Deportivo Otavalo na 4ª rodada do Grupo B (a página escreve "
             "\"Deportivo Cotopaxi\", que é do Grupo A e jogou no mesmo dia com o Ramón Barba Naranjo).",
             "ECU3-019: a LDU de Cuenca, 3ª, também subiu à Serie B de 2008 (Wikipédia es: ascendidos Independiente José "
             "Terán, Grecia e LDU de Cuenca)."],
    "2010": ["Falta na página da RSSSF o jogo Gremio x Venecia da 6ª rodada (a linha vem cortada: \"necia\"); as tabelas "
             "dão 9 jogos aos dois."],
    "2011": ["A página da Wikipédia tem os quadros de resultados dos Zonales e dos hexagonais vazios: entram só os dois jogos "
             "da final e as tabelas.",
             "ECU3-014 (24/12/2026): classificação pela D-02 com os números das tabelas publicadas (jogos incompletos no "
             "pacote): campeão e vice da final; depois os outros dos dois hexagonais, pela posição neles; depois os "
             "eliminados nos Zonales, pela tabela da zona. As tabelas entram no tabelas_publicadas.csv."],
    "2012": [f"Alianza de Guano, Sporting Bolívar, 3 de Julio, Alianza del Pailón e Anaconda: {_W}."],
    "2014": [f"Zonas 1 e 2 (Anaconda, Brasilia, Deportivo Sarayaku, Los Ases, New Star): {_W}.",
             "ECU3-006 (24/12/2026): o \"Brasilia\" da Zona 2 é o Club Deportivo Brasilia (bandeira de Cotopaxi), não o de "
             "Quinindé: \"Brasilia (Cotopaxi)\".",
             "Hexagonal: Anaconda 3-1 Fuerza Amarilla (fecha 7) — a nota da página diz que o Anaconda perdeu os pontos; a "
             "tabela tira o jogo dos dois (derrota sem gols para os dois clubes). Fica o placar de campo, com a divergência "
             "nos dois clubes."],
    "2015": [f"Cruz del Vado e Deportivo Sucúa: {_W}."],
    "2013": ["ECU3-023 (24/12/2026): o \"1.° de Mayo\" de 2013 e 2018 (Club Social, Cultural y Deportivo Primero de Mayo, com a "
             "bandeira de Bolívar) é outro clube que o Primero de Mayo de Yantzaza de 2020-2025: \"Primero de Mayo (Bolívar)\"."],
    "2018": ["ECU3-023: o \"Primero de Mayo\" de 2018 é o de Bolívar (\"Primero de Mayo (Bolívar)\"); ECU3-003 e ECU3-004: o "
             "\"América\" é o de Ambato e o \"Rocafuerte\" o de Esmeraldas (artigo linkado)."],
    "2023": ["ECU3-005 (24/12/2026): o \"Politécnico\" de 2023, 2025 e 2026 é o Politécnico de Manabí (artigo linkado e "
             "bandeira de Manabí), não o Politécnico de Quito."],
    "2024": ["O \"La Cantera\" de 2024 com a bandeira de Imbabura (La Cantera Fútbol Club) é outro clube que o La Cantera de "
             "Pastaza (2023-2025, o \"La Cantera\" da Copa Ecuador): \"La Cantera (Imbabura)\"; o \"La Cantera de Pastaza\" "
             "do mesmo ano é o \"La Cantera\" (antes eram dois cadastros)."],
    "2025": ["ECU3-002 (24/12/2026): dois Patria: o Club Sport Patria (Guayaquil; com o Anaconda nos 32 avos) e o Club Social, "
             "Cultural y Deportivo Patria (Los Ríos; com o Aviced): \"Patria (Los Ríos)\"."],
    "2026": ["ECU3-002: o Patria campeão é o Club Sport Patria (grupo A, segunda fase e fase final, 22 jogos); o do grupo C é o "
             "de Los Ríos (\"Patria (Los Ríos)\", 10 jogos). ECU3-007: o \"Deportivo Santo Domingo\" do grupo C é o Club "
             "Deportivo Santo Domingo (o mesmo de 2021-2025), não a Sociedad Deportivo Santo Domingo, que joga a Serie B."],
}
