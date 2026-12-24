# Campeonato Sul-Sudanês (1ª divisão) — coleta de dados

Gerado por `python coleta/ssd-1/importar.py`. Pacote em `data/coleta/ssd-1/pacote/`.

**Edições:** 10, de 2013 a 2025/26, como a lista de campeões da RSSSF (`zsoedhonours.html`, "Number of Titles (10)"): todas com campeão. Temporadas: ano civil de 2013 a 2025 (a de 2025 foi de dezembro de 2024 a maio de 2025) e 2025/26 em duas metades. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Decisões do Guilherme (24/12, opção A em todas):** o torneio de 2011/12 (Al-Salam, "unofficial" para a RSSSF) fica de fora; 2020 (cancelado pela Covid-19 antes da fase nacional) fica de fora, como as edições canceladas sem jogo; de 2013 a 2024 entra só a fase nacional entre os campeões regionais, sem as ligas regionais; 2024 entra com o El-Merriekh (Bentiu) campeão e os 24 jogos; a Premier League de dezembro de 2024 a maio de 2025 é a "2025" (RSSSF); 2013, 2014 e 2015 entram com os jogos que houver; o jogo extra de 19/10/2018 fica de fora; os clubes de Abyei ficam com o país SSD.

**Fora do pacote:** 2011/12, 2012 (só as ligas regionais e a copa), 2016 (cancelada antes de começar), 2020, 2021 e 2022 (sem campeonato nacional), a 2026/27 (em andamento), as ligas regionais, o "South Sudan Tournament 2013" (agosto e setembro), a South Sudan Cup, a Super Cup, a Independence Cup, a MTN Cup e a National League de 2026 (a 2ª divisão).

**Fontes:** RSSSF (lista de campeões e vices; as páginas de temporada: de 2013 a 2015 só parte dos jogos, de 2017 em diante o torneio inteiro); ogol (Campeonato Sudão do Sul: os jogos de 2017, 2019 e 2023 e as finais de 2015 e 2018, para conferir data e placar); Wikipédia (a lista de campeões do artigo fr, 2ª fonte do campeão; as do en e do pt; a tabela do artigo en de 2024-25, 3ª fonte).

**Clubes:** o nome da lista de campeões da RSSSF ou o mais usado pelas páginas, com a cidade quando o nome se repete; as grafias de cada clube são uma só (Salam/Salaam, Merikh/Merriekh, Malakia/Al-Malakia). Regras em `coleta/ssd-1/clubes_ssd.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); com grupos e fase final, o triangular final dá as primeiras posições e os outros vêm pela posição no grupo. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; jogo sem resultado na página (" - ") e a folga ("bye") ficam de fora.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 2013 | 10 | 6 (6) | 12 | 0 | 0 / 0 | Atlabara | jogos incompletos (só os resultados que a página traz) |
| 2014 | 10 | 22 (22) | 66 | 0 | 0 / 0 | Al-Malakia de Juba | jogos incompletos (só os resultados que a página traz) |
| 2015 | 2 | 1 (1) | 4 | 4 | 0 / 0 | Atlabara | jogos incompletos (só os resultados que a página traz) |
| 2017 | 10 | 21 (21) | 64 | 3 | 2 / 0 | Al-Salam de Wau | 2 grupos + mata-mata |
| 2018 | 10 | 14 (14) | 39 | 0 | 3 / 0 | Al-Hilal de Wau | 3 grupos + desempate + mata-mata |
| 2019 | 12 | 21 (21) | 48 | 0 | 4 / 0 | Atlabara | 3 grupos + fase final |
| 2023 | 10 | 18 (18) | 70 | 0 | 4 / 0 | Salaam de Bor | 3 grupos + fase final |
| 2024 | 12 | 24 (24) | 66 | 0 | 4 / 0 | El-Merriekh de Bentiu | 3 grupos + fase final |
| 2025 | 14 | 182 (182) | 663 | 0 | 1 / 0 | Jamus | pontos corridos |
| 2025/26 | 14 | 184 (184) | 649 | 0 | 1 / 0 | El-Merriekh de Bentiu | pontos corridos |

## Conferência e correções, edição a edição

### 2013

- O ogol tem a edição como "2012/13" (vencedor Atlabara), sem jogos.
- jogos incompletos (só os resultados que a página traz)
- torneio de novembro em Juba e Wau entre campeões das províncias ("reportedly 11 participants"; a página conhece 10); a página só traz 9 jogos, 6 com placar, e as notas "Olympic FC (Bentiu) qualified for next round" e "Atlabara FC (Juba) won tournament", sem tabela nem final; o "South Sudan Tournament 2013" de agosto e setembro (a vaga na Copa das Confederações) fica de fora

### 2014

- O ogol tem a edição como "2013/14" (vencedor Al-Malakia), sem jogos.
- jogos incompletos (só os resultados que a página traz)
- 10 clubes em 2 zonas (Juba e Wau) e a fase final de 4 em Wau; a página traz 19 jogos com placar, 3 só com o vencedor ("bt") e 4 sem resultado, sem tabela
- a lista da Wikipédia pt diz que não houve campeonato (RSSSF: Al-Malakia de Juba)
- W.O./pontos para o mandante — Al-Malakia de Juba Volcano de Torit (2014-11-14): bt
- W.O./pontos para o mandante — Al-Malakia de Juba Tiger de Kuajok (2014-11-22): bt
- W.O./pontos para o mandante — Black Eagle de Wau Villa United de Yambio (2014-11-22): bt

### 2015

- Final Atlabara x Al-Ghazala: a RSSSF dá 3-1, na página (com os autores: Peter Osman 2 e Khamis; Natalie Michael) e na lista de campeões; o ogol e o texto do artigo da Wikipédia fr ("en remportant la finale du championnat 1-0 contre le Al Ghazala FC") dão 1-0. Fica a RSSSF (sem terceira fonte).
- jogos incompletos (só os resultados que a página traz)
- 12 clubes em 2 zonas, em mata-mata de 19 a 31/12; a página só traz o placar da final (Atlabara 3-1 Al-Ghazala); as rodadas anteriores vêm sem resultado
- ogol: 1 jogos casados (edição 94285 do ogol, 1 jogos)
- placar diferente no ogol — Atlabara x Al-Ghazala (2015-12-31): RSSSF 3-1, ogol 1-0; fica o da RSSSF

### 2017

- Final (26/11): a ordem dos gols da página é Alex Lomoro (0-1), Salah Abubakhar de pênalti (1-1, antes do intervalo) e Sammy Abuhrajfai aos 73' (2-1); os placares parciais saíram da linha dos autores (CONSERTA_TEXTO).
- Kuch x Tahrir de Yambio (16/11): a página dá 1-3 e anota "also reported 1-2"; a tabela do grupo A fecha com o 1-3, que fica.
- O ogol chama o Al-Merikh de Abyei de "Abyei City", com o código do Abyei City de 2019; a RSSSF dá "Merikh FC (Abyeil)", e os dois ficam separados (sem nota da RSSSF que os ligue).
- ogol: 21 jogos casados (edição 120668 do ogol, 21 jogos)

### 2018

- Final Al-Merikh de Juba x Al-Hilal de Wau (23/10): 1-1 e 5-6 nos pênaltis na RSSSF (e 6-5 na lista de campeões, do lado do Al-Hilal); o ogol dá 6-7 nos pênaltis. Fica a RSSSF.
- Os grupos "A-A" e "A-B" da página viram A1 e A2 (o leitor comum só aceita grupo de uma ou duas letras); o desempate do A2 (Young Stars de Torit 4-2 Lizira Super Star, empatados em tudo) e a final do grupo A (Al-Merikh de Juba 2-2 Young Stars, 4-1 nos pênaltis) são fases à parte.
- A tabela do grupo A1 é a da página ("Table (missing result Oct 17)": Nile City x Al-Gadesia não tem resultado); a do grupo B não tem os gols de Salam de Kuajok x Zalan ("lt", 16/10).
- 10 campeões regionais: o grupo A (em Juba) partido em dois grupos de três, com um desempate no A-B e a final do grupo A; o grupo B em Rumbek; a final em Juba. A final (Merikh 1-1 Hilal, 5-6 nos pênaltis) foi dada ao Merikh por 2-0 em 24/10 (jogador sem registro), e o resultado de campo voltou a valer em 30/10
- ogol: 1 jogos casados (edição 130084 do ogol, 1 jogos)
- corrigido — Al-Merikh de Juba x Al-Gadesia (2018-10-19): jogo extra de 19/10 depois do grupo A1 (Merikh 3-0 Al-Gadesia), que a RSSSF não sabe se foi oficial ou treino: fica de fora (decisão do Guilherme, 24/12); a tabela do grupo não o conta
- W.O./pontos para o visitante — Salam de Kuajok Zalan (2018-10-16): lt

### 2019

- O ogol tem Tiger de Kuajok 0-0 Aweil United em 30/05, que a RSSSF dá sem resultado (" - "); a tabela do grupo B da RSSSF não conta o jogo (Tiger e Aweil United com 3 jogos), e ele fica de fora (o ogol põe 0-0 em jogos sem resultado, como na com-1).
- O ogol chama o Aweil United de "Aweil Star", com o código do Aweil Star de 2017; a RSSSF diz "Aweil United FC (Aweil) [aka 22 Brothers FC]", e o Aweil United fica separado do Aweil Star.
- 14 inscritos (12 jogaram: o Olympic de Bentiu não entrou e o Villa United de Yambio não chegou a Juba), 3 grupos e o triangular final em Wau
- ogol: 21 jogos casados (edição 160590 do ogol, 22 jogos)

### 2023

- 13 campeões regionais inscritos (10 jogaram), 3 grupos e o triangular final em Juba, em maio de 2023 (página zsoed2023, "South Sudan 2022/23")
- ogol: 18 jogos casados (edição 184197 do ogol, 18 jogos)

### 2024

- O ogol não tem a edição. A lista do artigo en "South Sudan National League" pula de 2023 para "2024/25 (Not held)"; a RSSSF (com os 24 jogos) e a Wikipédia fr dão o El-Merriekh de Bentiu (decisão do Guilherme, 24/12: a edição entra).
- 12 campeões regionais, 3 grupos e o triangular final em Wau, em maio de 2024; os três primeiros de cada grupo (e o Nile City, melhor 4º) foram para a Premier League de 2025
- a lista da Wikipédia en não tem esta edição (RSSSF: El-Merriekh de Bentiu)

### 2025

- O ogol tem a edição como "2025/26" (208255, vencedor Jamus), sem jogos; não tem a 2024 nem a 2025/26 de verdade. A tabela do artigo en "2024–25 South Sudan Premier League" (que cita a RSSSF) é igual à da RSSSF.
- a primeira South Sudan Premier League, de 23/12/2024 a 31/05/2025, toda em Juba (página zsoed2025, "South Sudan 2024/25"); rótulo "2025" como na RSSSF (a Wikipédia en diz "2024–25")

### 2025/26

- A lista do artigo en "South Sudan National League" dá o "Super Stare FC Bor" em 2025/26: é a National League de 2026, hoje a 2ª divisão (a RSSSF dá o Super Star de Bor subindo para a Premier League); na 1ª divisão, a RSSSF, o en "South Sudan Premier League" e o fr dão o El-Merriekh de Bentiu. A tabela do artigo en da temporada parou em 11/03/2026 (20 rodadas) e não é usada.
- Bentiu City x Kator (05/10): 3-5 em campo, dado 2-0 ao Bentiu City (o Kator escalou 6 estrangeiros); Koryom 0-3 Jamus (03/12): abandonado no 1º tempo com o Koryom com 6 jogadores, o placar valeu; Lion Hunters x Kator (18/03): abandonado pela chuva a 0-0 e jogado de novo em 19/03 (0-0).
- 14 clubes, de 14/09/2025 a 17/05/2026, todos os jogos em Juba
- corrigido — Atlabara x Kator (2026-01-23): jogo de 23/01 dado 2-0 ao Atlabara em 25/02, decisão anulada em 14/05 e jogo repetido em 16/05 ("award annulled May 14; replayed May 16"): vale a repetição
- corrigido — Bentiu City x Holy Family (2026-01-24): o "annulled May 14; replayed May 16" à direita da linha é o fim da nota do jogo de cima (Atlabara x Kator): este jogo vale
- decidido fora de campo — Bentiu City 3-5 Kator (2025-10-05): awarded 2-0; originally 3-5, Kator fielded 6 foreign players
- anulado — Atlabara 1-2 Kator (2026-01-23): original score 1-2; awarded 2-0 to Atlabara on Feb 25; award annulled May 14; replayed May 16
- abandonado/suspenso, sem valer — Lion Hunters Kator (2026-03-18): abandoned at 0-0 in 27' due to heavy rain

