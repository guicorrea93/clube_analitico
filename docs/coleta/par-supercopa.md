# Supercopa Paraguay (par-supercopa)

Gerado por coleta/comum-sulamerica/copa_rsssf.py (configuração em coleta/par-supercopa/importar.py).

| Temporada | Jogos | Fases | Campeão | Vice | Wikipédia | Gols com autor |
|---|---|---|---|---|---|---|
| 2021 | 1 | Final | Olimpia | Cerro Porteño | Olimpia | 4 de 4 |
| 2022 | 1 | Final | Sportivo Ameliano | Olimpia | Sportivo Ameliano | 1 de 1 |
| 2023 | 0 |  | Libertad | — | Libertad | 0 de 0 |
| 2024 | 1 | Final | Libertad | Olimpia | Libertad | 3 de 3 |
| 2025 | 1 | Final | Cerro Porteño | General Caballero JLM | Cerro Porteño | 7 de 7 |

**Sobre a competição:** Jogo único da APF, em campo neutro (Defensores del Chaco), entre o campeão da Primera División com mais pontos na tabela acumulada e o campeão da Copa Paraguay, desde 2021 (a de 2020 não houve: a Copa Paraguay foi cancelada). Em 2023 o Libertad ganhou tudo e levou o título sem jogo. Fonte: só a Wikipédia em espanhol (a RSSSF não tem a Supercopa). A edição de 2026 (Olimpia x Sol de América, janeiro de 2027) entra quando for jogada.

**Observações por edição:**

- 2021: 1ª edição: Olimpia (campeão da Copa Paraguay 2021) x Cerro Porteño (campeão com mais pontos na tabela acumulada de 2021), 12/12/2021 no Defensores del Chaco; dados do jogo único na Wikipédia em espanhol (a RSSSF não tem a Supercopa); único com público (33.570)
- 2022: jogada em janeiro de 2023 (25/01): Sportivo Ameliano (campeão da Copa Paraguay 2022) x Olimpia (tabela acumulada); dados do jogo único na Wikipédia em espanhol (a RSSSF não tem a Supercopa)
- 2023: sem jogo: o Libertad ganhou o Apertura, o Clausura e a Copa Paraguay de 2023 e levou o título sem jogar (Wikipédia em espanhol; ABC Color, 05/12/2023); campeão pela fonte, sem vice
- 2024: jogada em janeiro de 2025 (22/01): Libertad (campeão da Copa Paraguay 2024) x Olimpia (tabela acumulada); dados do jogo único na Wikipédia em espanhol (a RSSSF não tem a Supercopa)
- 2025: 06/12/2025: Cerro Porteño (tabela acumulada) x General Caballero JLM (campeão da Copa Paraguay 2025, o 1º clube do interior na Supercopa); dados do jogo único na Wikipédia em espanhol (a RSSSF não tem a Supercopa)

**Regras do pacote:** W.O. com o placar dado e `resultado_especial` "wo"; pênaltis nos campos de pênaltis (o jogo fica empatado); campeão = vencedor da final (agregado, depois pênaltis), conferido com a Wikipédia; classificação calculada (fase alcançada, pontos, vitórias, saldo, gols pró); artilheiros pela contagem dos gols com autor quando ao menos 95% dos gols têm autor. Sem cartões; público e estádio só nos jogos ligados à ESPN (a RSSSF não traz).

**Fonte desta competição:** só a Wikipédia em espanhol (página de cada edição e a página-mãe "Supercopa de Paraguay", em data/coleta/par-supercopa/wikipedia/). Por isso, ao contrário da regra acima, a hora, o estádio e a cidade de cada jogo vêm da página da edição (e o público, só em 2021: 33.570; nas outras a página deixa vazio). O importador comum rotula a fonte como RSSSF nos gols, artilheiros e clubes: o coleta/par-supercopa/importar.py acerta para a Wikipédia depois. A RSSSF (para2021 a para2026) e a ESPN não têm estes jogos; não há terceira fonte de jogos conferida.
