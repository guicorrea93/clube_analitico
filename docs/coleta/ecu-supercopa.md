# Supercopa de Ecuador (ecu-supercopa)

Gerado por coleta/comum-sulamerica/copa_rsssf.py (configuração em coleta/ecu-supercopa/importar.py).

| Temporada | Jogos | Fases | Campeão | Vice | Wikipédia | Gols com autor |
|---|---|---|---|---|---|---|
| 2020 | 1 | Final | LDU de Quito | Delfín | Liga de Quito | 2 de 2 |
| 2021 | 5 | Fase preliminar, Semifinal, Final | LDU de Quito | Barcelona de Guayaquil | Liga de Quito | 18 de 18 |
| 2023 | 1 | Final | Independiente del Valle | Aucas | Independiente del Valle | 3 de 3 |
| 2025 | 1 | Final | LDU de Quito | El Nacional | Liga de Quito | 0 de 0 |
| 2026 | 1 | Final | Independiente del Valle | Universidad Católica de Quito | Independiente del Valle | 3 de 3 |

**Sobre a competição:** Supercopa oficial da FEF, desde 2020: jogo único em campo neutro entre o campeão da Serie A e o da Copa Ecuador (se o mesmo clube ganha as duas, entra o vice da Copa Ecuador), empate decidido nos pênaltis. Em 2021, sem Copa Ecuador 2020 (cancelada na pandemia), torneio de 6 clubes em mata-mata. 2022 e 2024 não disputadas ("Torneo no disputado" na Wikipédia em espanhol; sem a Copa Ecuador 2021 e a 2023). A Supercopa Ecuatoriana de 1969 (Copa de Campeones) não está aqui: a FEF não a conta como edição. Jogos pela Wikipédia em espanhol (a RSSSF não tem a Supercopa moderna), conferidos com a ESPN e a Wikipédia em inglês.

**Observações por edição:**

- 2020: 1ª edição: Delfín (campeão da Serie A 2019) x LDU de Quito (campeã da Copa Ecuador 2018-19), 1/2/2020, no Christian Benítez (Guayaquil), 1-1 e 5-4 nos pênaltis para a LDU; mando da Wikipédia em espanhol (a ESPN dá a LDU como mandante; campo neutro)
- 2021: torneio de 6 clubes em jogo único (fase preliminar, semifinais e final), porque a Copa Ecuador 2020 foi cancelada na pandemia: Barcelona (campeão da Serie A 2020) e LDU de Quito (campeã da Supercopa 2020) direto nas semifinais; Delfín (vice da Supercopa 2020), Independiente del Valle e Emelec (2ºs da 1ª e da 2ª fase da Serie A 2020) e 9 de Octubre (campeão da Serie B 2020) na preliminar. Marcado para fevereiro (com 4 clubes), adiado por casos de covid e jogado de 19 a 26/6/2021, com portões fechados; final no Estadio Banco Guayaquil (Amaguaña, Quito)
- 2023: Aucas (campeão da Serie A 2022) x Independiente del Valle (campeão da Copa Ecuador 2022), 11/2/2023, em Latacunga; mando da Wikipédia em espanhol (a ESPN e a Wikipédia em inglês dão o Independiente del Valle como mandante; campo neutro)
- 2025: El Nacional (campeão da Copa Ecuador 2024) x LDU de Quito (campeã da Serie A 2024), 1/2/2025, em Quito, 0-0 e 5-4 nos pênaltis para a LDU
- 2026: Universidad Católica de Quito (campeã da Copa Ecuador 2025) x Independiente del Valle (campeão da Serie A 2025), 13/5/2026, em Quito, fora do padrão de fevereiro; fonte única (a ESPN não tem o jogo; a ficha da Wikipédia em espanhol não dá o público)

**Regras do pacote:** W.O. com o placar dado e `resultado_especial` "wo"; pênaltis nos campos de pênaltis (o jogo fica empatado); campeão = vencedor da final (agregado, depois pênaltis), conferido com a Wikipédia; classificação calculada (fase alcançada, pontos, vitórias, saldo, gols pró); artilheiros pela contagem dos gols com autor quando ao menos 95% dos gols têm autor. Sem cartões. Hora, estádio, cidade e público da ficha {{Partidos}} da Wikipédia em espanhol (gravados por coleta/ecu-supercopa/importar.py depois do importador comum); 2021 sem público (portões fechados) e 2026 sem público na fonte.

## Conferência com a 2ª fonte

Gerada por coleta/ecu-supercopa/importar.py. ESPN (liga ecu.supercopa, data/coleta/ecu-supercopa/espn/; jogos encerrados): 8 de 9 jogos achados (mesmos clubes, data até 1 dia, hora local UTC-5). Wikipédia em inglês ("<ano> Supercopa Ecuador", data/coleta/ecu-supercopa/wikipedia/en_<ano>.txt): 9 de 9 (mesma data e clubes). Os placares batem; as diferenças:

- 2020-0001 (2020-02-01 Delfín x LDU de Quito): a ESPN dá o mando invertido (Liga de Quito mandante)
- 2023-0001 (2023-02-11 Aucas x Independiente del Valle): a ESPN dá o mando invertido (Independiente del Valle mandante)
- 2023-0001: minutos dos gols (com acréscimo) na ESPN [(('Independiente del Valle', 10), 1), (('Independiente del Valle', 75), 1), (('Independiente del Valle', 94), 1)], no pacote [(('Independiente del Valle', 10), 1), (('Independiente del Valle', 75), 1), (('Independiente del Valle', 93), 1)]
- 2023-0001 (2023-02-11 Aucas x Independiente del Valle): a Wikipédia em inglês dá o mando invertido
- 2026-0001 (2026-05-13 Universidad Católica de Quito x Independiente del Valle): não está na ESPN

A ESPN também traz os 2 jogos de fevereiro de 2021 adiados (LDU x Independiente del Valle, Emelec x 9 de Octubre, "postponed"): não foram jogados (o torneio foi refeito em junho com 6 clubes) e ficam fora. A ESPN dá a cidade Quito para os 2 jogos no Christian Benítez (Guayaquil) e público 0 em todos: por isso não é a fonte do pacote.
