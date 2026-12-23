# Supercopa de Venezuela (ven-supercopa)

Gerado por coleta/comum-sulamerica/copa_rsssf.py (configuração em coleta/ven-supercopa/importar.py).

| Temporada | Jogos | Fases | Campeão | Vice | Wikipédia | Gols com autor |
|---|---|---|---|---|---|---|
| 2025 | 1 | Final | Deportivo La Guaira | Deportivo Táchira | Deportivo La Guaira | 2 de 2 |
| 2026 | 0 |  | Universidad Central | — | Universidad Central | 0 de 0 |

**Sobre a competição:** Jogo único entre o campeão da Liga FUTVE e o campeão da Copa Venezuela da temporada anterior, desde 2025, abrindo a temporada. Em 2026 a Universidad Central, campeã das duas, levou o título sem jogo. A Copa de Campeones de 1965 (Valencia campeão), que a Wikipédia em espanhol trata como antecedente, não entra. A RSSSF não tem a competição: o jogo vem da Wikipédia.

**Observações por edição:**

- 2025: 1ª edição: Deportivo Táchira (campeão da Liga FUTVE 2024) x Deportivo La Guaira (campeão da Copa Venezuela 2024), 22/03/2025, no Polideportivo de Pueblo Nuevo (San Cristóbal); 1-1 após a prorrogação e 1-4 nos pênaltis. Jogo da Wikipédia em espanhol (página da edição), conferido com a em inglês; a RSSSF não tem a edição
- 2026: sem jogo: a Universidad Central ganhou a Liga FUTVE 2025 e a Copa Venezuela 2025 e recebeu o título sem final (Wikipédia em espanhol: "No se disputó final por ser campeón absoluto"; em inglês: "Match cancelled"; ref. Liga FUTVE, 30/05/2026); sem vice

**Regras do pacote:** W.O. com o placar dado e `resultado_especial` "wo"; pênaltis nos campos de pênaltis (o jogo fica empatado); campeão = vencedor da final (agregado, depois pênaltis), conferido com a Wikipédia; classificação calculada (fase alcançada, pontos, vitórias, saldo, gols pró); artilheiros pela contagem dos gols com autor quando ao menos 95% dos gols têm autor. Sem cartões; público e estádio só nos jogos ligados à ESPN (a RSSSF não traz).

**Ajuste do pacote (coleta/ven-supercopa/importar.py, depois do importador comum):** nada vem da RSSSF, então as fontes dos gols, dos artilheiros, dos nomes dos clubes e das edições ficam "Wikipédia (es)" (o importador comum grava "RSSSF"); o jogo de 2025 ganha a hora (17:45, horário de Venezuela), o estádio (Polideportivo de Pueblo Nuevo), a cidade (San Cristóbal) e o árbitro (Yender Herrera) da ficha da Wikipédia em espanhol (a em inglês dá o mesmo estádio, cidade e árbitro), e a edição de 2026, sem jogo, fica com o formato "só o campeão (título automático, sem jogo)" (o importador comum põe "mata-mata").
