# Copa da Liga Boliviana (bol-copa-liga)

Gerado por coleta/comum-sulamerica/copa_rsssf.py (configuração em coleta/bol-copa-liga/importar.py).

| Temporada | Jogos | Fases | Campeão | Vice | Wikipédia | Gols com autor |
|---|---|---|---|---|---|---|
| 2023 | 94 | Fase de grupos, Quartas de final, Semifinal, Final | Bolívar | Jorge Wilstermann | Bolívar | 242 de 246 |
| 2025 | 134 | Fase de grupos, Repescagem, Quartas de final, Semifinal, Final | Nacional Potosí | Bolívar | Nacional Potosí | 461 de 461 |
| 2026 | 78 | Fase de grupos, Quartas de final, Semifinal, Final | Always Ready | Real Potosí | Always Ready | 50 de 267 |

**Sobre a competição:** Copa de la División Profesional (Copa DivPro; "Copa Tigo" em 2023, "Copa Paceña" em 2025 e 2026), a copa da 1ª divisão boliviana organizada pela FBF dentro da temporada desde 2023 (2024 sem edição): só os clubes da 1ª divisão, fase de grupos e mata-mata; o campeão vai à Libertadores e o vice à Sul-Americana. A Wikipédia em espanhol a trata como a "Copa Bolivia"; fica como copa da liga (como a RSSSF), e a Bolívia continua sem copa nacional (decisão de 24/11/2026).

**Observações por edição:**

- 2023: 17 clubes em 3 grupos (A e C com 6, B com 5), em ida e volta dentro do grupo, com uma folga por rodada; os 3 primeiros dos grupos A e C e os 2 primeiros do B às quartas; quartas, semifinal e final em ida e volta. A RSSSF e a Wikipédia em espanhol batem no campeão, no vice e nos 94 jogos (a Wikipédia chama esta edição de "III" porque conta a Copa Liga de 1979, que fica para as copas antigas). Duas datas da RSSSF trocadas pela da Wikipédia e da ESPN, que concordam: Nacional Potosí x Universitario de Vinto 19/03 (RSSSF 13/03) e Libertad Gran Mamoré x Royal Pari 16/08 (RSSSF 15/08)
- 2025: 16 clubes em 4 grupos de 4, 14 jogos por clube (os 6 do grupo, em ida e volta, e 8 contra clubes de outros grupos, que ficam sem grupo); o 1º de cada grupo às quartas, o 2º e o 3º à repescagem ("Playoff Round", ida e volta); quartas, semifinal e final em ida e volta. A RSSSF e a Wikipédia em espanhol ("Copa Bolivia 2025") batem no campeão, no vice e nos 134 jogos
- 2026: 16 clubes em 4 grupos de 4, 8 jogos por clube (os 6 do grupo, em ida e volta, e 2 contra clubes de outros grupos, que ficam sem grupo); os 2 primeiros de cada grupo às quartas; quartas, semifinal e final em ida e volta. Os 78 jogos são da Wikipédia em espanhol ("Copa de la División Profesional 2026": as tabelas Fixture e os {{Partido}} do mata-mata, com os autores dos gols só do mata-mata): a página da RSSSF de 2026 só tem 10 dos 64 jogos da fase de grupos; dela vêm só as tabelas finais dos grupos (cópia de 23/12/2026, atualizada em 19/12/2026). Os 10 jogos de grupo e os 14 do mata-mata que a RSSSF tem batem em placar e mando; uma data diverge: Always Ready x The Strongest, ida das quartas, 21/10 na Wikipédia (vale; sem 3ª fonte) e 22/10 na RSSSF. As tabelas da RSSSF fecham com os jogos, menos os pontos do Nacional Potosí (16 na tabela; 5 vitórias e 2 empates dão 17, como na Wikipédia); as da Wikipédia têm 3 erros de gols (San Antonio Bulo Bulo, ABB e Blooming) que a RSSSF não tem. Os autores dos gols do mata-mata vêm da Wikipédia (o gols.csv do importador comum marca a fonte como RSSSF)

**Regras do pacote:** W.O. com o placar dado e `resultado_especial` "wo"; pênaltis nos campos de pênaltis (o jogo fica empatado); campeão = vencedor da final (agregado, depois pênaltis), conferido com a Wikipédia; classificação calculada (fase alcançada, pontos, vitórias, saldo, gols pró); artilheiros pela contagem dos gols com autor quando ao menos 95% dos gols têm autor. Sem cartões; público e estádio só nos jogos ligados à ESPN (a RSSSF não traz).
