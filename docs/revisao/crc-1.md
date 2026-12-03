# Revisão: Campeonato Costarriquenho (`crc-1`)

4ª rodada, grupo CCB, 03/12/2026. Achados em `SCRATCH/achados_CCB.csv` (ids `CRC1-*`); scripts em `revisao/CCB/`.

**Resumo.** Campeões das 123 edições certos e placares iguais ao transfermarkt (488 de 488), mas a classificação final está errada no ar em
1995/96 (9 clubes da 2ª divisão), 1999/00 a 2003/04 (tabela de um torneio só) e o vice de 1932. Os 3 avisos do painel são erros do pacote.
15 achados: 5 altos, 6 médios, 4 baixos.

## A. Edições e títulos
- Campeão e vice contra a Wikipédia es (Campeones por año e Campeonatos cortos, 126 linhas): **campeão 123 de 123; vice 122 de 123**.
- **CRC1-004 (alta, no ar):** 1932 vice La Libertad (4º da tabela) puxado para o 2º; a tabela da RSSSF e a Wikipédia es dão Orión.
- 1954, 1956 sem edição e 1961 com duas: como a decisão de 24/11. Ordem Clausura/Apertura no painel certa.
- **CRC1-013 (baixa):** 2007/08 a 2016/17 eram Invierno/Verano, não Apertura/Clausura.

## B. Classificação
- **CRC1-001 (alta, no ar):** 1999/00, 2001/02 e 2002/03 com a tabela do Apertura e 2003/04 com a do Clausura (22 de 44 jogos); a página tem a
  "Aggregate Table". O campeão é puxado para o 1º acima de quem tem mais pontos (2001/02, 2003/04).
- **CRC1-002 (alta, no ar; aviso do painel 2000/01):** classificação = grupos do Clausura (10 jogos), sem Limonense e Pérez Zeledón. ERRO DO PACOTE.
- **CRC1-003 (alta, no ar):** 1995/96 com 21 clubes; 13º a 21º são da Segunda División.
- **CRC1-006 (média; aviso 2025 Apertura e 2026 Clausura):** Guadalupe fora porque a linha da RSSSF não tem ponto depois da posição. ERRO DO PACOTE.
- **CRC1-005 (média; aviso 1998/99):** Ciudad Colón e Tournón vêm de uma final da 3ª divisão. ERRO DO PACOTE.
- **CRC1-010 (média):** 1971 a 1979 e 1992/93 só com campeão e vice, mas as páginas cos71-cos79 têm a "Aggregate Table".
- **CRC1-012 (alta, só no banco):** rebaixados dos torneios curtos não marcados (ex.: Carmelita 2018/19).
- Fontes: RSSSF cos00-cos04, cos01, cos96, cos99, cos2026, cos7x; https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Costa_Rica

## C. Jogos
- Placares: transfermarkt (CRPD) Invierno 2008, Apertura 2013, 2016 e 2023 — **488 de 488 iguais** (datas ±1 dia). ESPN: 4.275 casados, 31
  diferentes (a ESPN erra onde há 3ª fonte, menos os casamentos errados do CRC1-009).
- **CRC1-007 (média):** 132 jogos do Clausura 1999/00 com ano 2001 e 91 do Clausura 2003/04 com ano 2005.
- **CRC1-008 (média):** 267 jogos de mata-mata com data herdada (ex.: final de 2023 Apertura em 2023-12-10; a RSSSF diz 14 e 17/12).
- **CRC1-009 (média):** ESPN casada com jogos de outro torneio nas fases finais de 2010 Apertura e 2011 Apertura (datas de jan-ago/2011).
- **CRC1-011 (baixa):** a "grande final" fica na fase "Final" junto com a final do mata-mata (2018, 2021, 2024 Apertura: 3 clubes).
- Anos 1990: sem fonte independente jogo a jogo (transfermarkt começa em 2008). **Fonte nova:** o transfermarkt tem a fase regular do
  Invierno 2010 (95 jogos), que falta no pacote (edições "jogos incompletos").

## D. Gols e artilheiros
- 2.951 gols com autor; artilheiro só em 2005/06. **CRC1-014 (baixa):** 3 autores com minuto no nome. A Wikipédia es traz o "Máximo
  goleador" de todas as temporadas (fonte para preencher os artilheiros).

## E. Clubes e escudos
- 65 clubes; nomes únicos (Santos de Guápiles, Sporting de San José, Uruguay de Coronado). Municipal Puntarenas e Puntarenas FC separados (regra).
- Escudos: folha `SCRATCH/CCB/folha_crc-1_1.png` — os 19 que existem estão certos. **CRC1-015 (baixa):** 40 de 59 sem escudo (Santos de Guápiles, Orión...).

## F. Painel
- Telas: Classificação 1995/96 (21 clubes, CRC1-003), Classificação 2002/03 (Apertura, CRC1-001), Jogos 2023 Apertura. Sem erro de JavaScript.

## Perguntas ao Guilherme
- Nenhuma (o vice de 1932 tem tabela e Wikipédia a favor de Orión).
