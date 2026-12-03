# Decisões para o Guilherme — grupo CCA (usa-1, mex-1, can-1), 03/12/2026

### D-CCA-1 Toronto Metros-Croatia (1971-78) e Toronto Blizzard (1979-84), da NASL, são o mesmo clube? (USA1-012)
- Opções: A) juntar num cadastro ("Toronto Blizzard", com o nome de época na nota); B) deixar separados.
- Prova: Wikipédia en "Toronto Blizzard (1971–1984)" (uma franquia, fundada em 1971, apelidos Metros, Metros-Croatia e Blizzard, sempre em Toronto): https://en.wikipedia.org/wiki/Toronto_Blizzard_(1971%E2%80%931984) ; a própria regra da coleta (renomeação na mesma cidade = mesmo clube), em coleta/usa-1/clubes_usa.py.
- Recomendação: A. Mesma franquia, mesma cidade; a coleta separou por engano (a docstring diz que "mudou de cidade", e não mudou). Fica 1 título (1976) e 2 vices (1983, 1984) para o mesmo clube.

### D-CCA-2 Atlante e Necaxa mudaram de cidade (Cancún 2007-2020; Aguascalientes desde 2003): continuam o mesmo clube? (MEX1-011)
- Opções: A) manter um clube só (como estão), registrando a exceção à regra do plano ("mudança de cidade gera outro clube"); B) separar pela regra do plano (Atlante de Cancún, Necaxa de Aguascalientes).
- Prova: Wikipédia es "Atlante Fútbol Club" e "Club Necaxa" (mesma história, mesmos títulos); a liga e a imprensa contam os títulos juntos (Atlante 3 de liga, Necaxa 3 de liga).
- Recomendação: A. Ninguém trata como clubes diferentes; a regra do plano foi pensada para compra de vaga/franquia (como Morelia → Mazatlán, que a coleta já separou). Ajustar só a cidade de exibição.

### D-CCA-3 Nomes de época na ASL (USA1-013)
- Opções: A) exibir "New York Giants (1923)" (1923-1930) e "New York Nationals" (1927-1932, campeão de 1931 como New York Giants); B) deixar "New York Soccer Club" e "New York Giants" (último nome de cada um).
- Prova: RSSSF asli (1930: "the New York Giants became the New York Soccer Club. The New York Nationals were renamed the New York Giants"); Wikipédia en, lista de clubes da ASL.
- Recomendação: A (ou nome de época na tabela, se o painel ganhar isso). Hoje o "New York Giants" das tabelas de 1927-1929 é outro clube, e o Giants de verdade aparece com um nome que ele só usou em 1930.

### D-CCA-4 Artilheiro da MLS: só a fase regular ou com os playoffs? (USA1-010)
- Opções: A) fase regular (é a Chuteira de Ouro, a lista oficial); B) todos os jogos, como hoje.
- Prova: https://en.wikipedia.org/wiki/MLS_Golden_Boot (Messi 29 em 2025; o painel mostra 34).
- Recomendação: A. Bate com a lista oficial e com o que o torcedor conhece; hoje só 7 de 22 anos batem.

### D-CCA-5 Critério único de classificação nos torneios curtos do México (MEX1-006)
- Opções: A) tabela da fase regular com campeão e vice em cima (como de 2011 Apertura em diante e como a MLS); B) calculada por fase alcançada (com os jogos da liguilla), como até o Clausura 2011.
- Prova: docs/coleta/mex-1.md (coluna Classificação muda em 2011 Apertura).
- Recomendação: A. É a tabela que a liga publica; o 3º do Pódio passa a ser o melhor da fase regular em todos os anos.
