# Campeonato Bissau-Guineense (1ª divisão) — coleta de dados

Gerado por `python coleta/gnb-1/importar.py`. Pacote em `data/coleta/gnb-1/pacote/`.

**Edições:** 50, de 1974/75 a 2025/26, como a lista de campeões da RSSSF (`gbischamp.html`, "Championships (45; since independence)"): 45 com campeão. Rótulos como as páginas da RSSSF (mistos: duas metades de 1974/75 a 1991/92, de 2002/03 a 2011/12 e de 2016/17 em diante; ano civil em 1993, de 1995 a 1998, 2000, 2002 e de 2013 a 2016). Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A):** a era colonial (1960 a 1972) fica de fora; 1977/78 entra sem campeão (anulada em 24/07/1978) e 1978/79 com o Benfica campeão, como as páginas da RSSSF e a Wikipédia fr (a en e a pt trocam os dois anos); 2011/12 (anulada depois da 1ª rodada) entra sem campeão, com os 5 jogos; 1998 entra só com o campeão dado pela federação (Sporting); 1995 entra sem campeão, com os jogos e o topo da tabela da interrupção; 1996 é uma edição só (os três grupos e o playoff do título); os jogos dos clubes excluídos saem da tabela, como a RSSSF.

**Sem campeão:** 1977/78 (anulada), 1995 (cancelada), 2011/12 (anulada), 2016 e 2019/20 (abandonadas).

**Fora do pacote:** a era colonial, 1999 e 2001 (sem competição), 2026/27 (em andamento), a Taça Nacional, a Supertaça, a 2ª e a 3ª divisões, os campeonatos provinciais e os torneios.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada, com jogos e tabelas; muitos anos só com parte dos jogos); ogol (Liga Guiné-Bissau: os jogos de 2014/15 em diante, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; as tabelas de cinco artigos de temporada, 3ª fonte; os artilheiros com duas fontes).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente, com a cidade; os que mudaram de nome são um só, pelas notas da lista de participantes das páginas. Regras em `coleta/gnb-1/clubes_gnb.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória nos anos antigos). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1974/75 | 13 | 98 (98) | 320 | 0 | 0 / 0 | Os Balantas de Mansôa | jogos incompletos (só os resultados que a página traz) |
| 1975/76 | 14 | 175 (175) | 549 | 0 | 1 / 0 | UDIB | pontos corridos |
| 1976/77 | 16 | 210 (210) | 659 | 0 | 0 / 0 | Benfica de Bissau | jogos incompletos (só os resultados que a página traz) |
| 1977/78 | 16 | 234 (234) | 681 | 0 | 0 / 1 | — | temporada não terminada |
| 1978/79 | 16 | 209 (209) | 539 | 0 | 0 / 0 | Benfica de Bissau | jogos incompletos (só os resultados que a página traz) |
| 1979/80 | 16 | 242 (244) | 617 | 0 | 0 / 1 | Benfica de Bissau | pontos corridos |
| 1980/81 | 14 | 157 (157) | 355 | 0 | 0 / 0 | Benfica de Bissau | jogos incompletos (só os resultados que a página traz) |
| 1981/82 | 16 | 245 (245) | 683 | 0 | 0 / 1 | Benfica de Bissau | pontos corridos |
| 1982/83 | 16 | 255 (255) | 716 | 0 | 0 / 1 | Sporting da Guiné-Bissau | pontos corridos |
| 1983/84 | 16 | 195 (195) | 558 | 1 | 0 / 0 | Sporting da Guiné-Bissau | jogos incompletos (só os resultados que a página traz) |
| 1984/85 | 16 | 225 (225) | 692 | 0 | 0 / 0 | UDIB | jogos incompletos (só os resultados que a página traz) |
| 1985/86 | 16 | 260 (260) | 747 | 0 | 0 / 1 | Sporting da Guiné-Bissau | pontos corridos |
| 1986/87 | 16 | 69 (69) | 205 | 5 | 0 / 0 | Sporting de Bafatá | jogos incompletos (só os resultados que a página traz) |
| 1987/88 | 10 | 89 (89) | 161 | 0 | 0 / 1 | Benfica de Bissau | pontos corridos |
| 1988/89 | 1 | 54 (54) | 153 | 0 | 0 / 0 | Benfica de Bissau | jogos incompletos (só os resultados que a página traz) |
| 1989/90 | 12 | 97 (97) | 233 | 0 | 0 / 0 | Benfica de Bissau | jogos incompletos (só os resultados que a página traz) |
| 1990/91 | 2 | 8 (8) | 22 | 0 | 0 / 0 | Sporting da Guiné-Bissau | jogos incompletos (só os resultados que a página traz) |
| 1991/92 | 12 | 71 (71) | 181 | 0 | 0 / 0 | Sporting da Guiné-Bissau | jogos incompletos (só os resultados que a página traz) |
| 1993 | 5 | 145 (145) | 355 | 0 | 0 / 0 | Portos de Bissau | jogos incompletos (só os resultados que a página traz) |
| 1993/94 | 14 | 139 (139) | 329 | 0 | 0 / 0 | Sporting da Guiné-Bissau | jogos incompletos (só os resultados que a página traz) |
| 1995 | 6 | 49 (49) | 152 | 0 | 0 / 0 | — | temporada não terminada (jogos incompletos (só os resultados que a página traz)) |
| 1996 | 24 | 124 (124) | 440 | 0 | 0 / 0 | ADR Mansabá | jogos incompletos (só os resultados que a página traz) |
| 1997 | 2 | 10 (10) | 11 | 0 | 0 / 0 | Sporting da Guiné-Bissau | jogos incompletos (só os resultados que a página traz) |
| 1998 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sporting da Guiné-Bissau | sem jogos (só o campeão) |
| 2000 | 10 | 87 (87) | 214 | 0 | 0 / 1 | Sporting da Guiné-Bissau | pontos corridos |
| 2002 | 10 | 90 (90) | 250 | 0 | 1 / 0 | Sporting da Guiné-Bissau | pontos corridos |
| 2002/03 | 12 | 132 (132) | 401 | 0 | 1 / 0 | UDIB | pontos corridos |
| 2003/04 | 12 | 110 (110) | 227 | 0 | 1 / 0 | Sporting da Guiné-Bissau | pontos corridos |
| 2004/05 | 12 | 131 (131) | 307 | 3 | 1 / 0 | Sporting da Guiné-Bissau | pontos corridos |
| 2005/06 | 12 | 133 (133) | 280 | 39 | 1 / 0 | Os Balantas de Mansôa | pontos corridos |
| 2006/07 | 2 | 46 (46) | 87 | 1 | 0 / 0 | Sporting da Guiné-Bissau | jogos incompletos (só os resultados que a página traz) |
| 2007/08 | 4 | 8 (8) | 12 | 0 | 0 / 0 | Sporting de Bafatá | jogos incompletos (só os resultados que a página traz) |
| 2008/09 | 1 | 2 (2) | 8 | 0 | 0 / 0 | Os Balantas de Mansôa | jogos incompletos (só os resultados que a página traz) |
| 2009/10 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Benfica de Bissau | sem jogos (só o campeão e o vice) |
| 2010/11 | 10 | 57 (57) | 83 | 1 | 0 / 0 | Atlético de Bissorã | jogos incompletos (só os resultados que a página traz) |
| 2011/12 | 10 | 5 (5) | 16 | 0 | 1 / 0 | — | temporada não terminada |
| 2013 | 10 | 90 (90) | 170 | 0 | 1 / 0 | Os Balantas de Mansôa | pontos corridos |
| 2014 | 10 | 90 (90) | 183 | 0 | 1 / 0 | Nuno Tristão de Bula | pontos corridos |
| 2015 | 14 | 177 (177) | 428 | 0 | 1 / 0 | Benfica de Bissau | pontos corridos |
| 2016 | 14 | 49 (49) | 108 | 0 | 1 / 0 | — | temporada não terminada |
| 2016/17 | 14 | 183 (183) | 427 | 0 | 1 / 0 | Benfica de Bissau | pontos corridos |
| 2017/18 | 14 | 159 (159) | 340 | 0 | 1 / 0 | Benfica de Bissau | pontos corridos |
| 2018/19 | 14 | 183 (183) | 366 | 0 | 1 / 0 | UDIB | pontos corridos |
| 2019/20 | 14 | 92 (92) | 190 | 0 | 1 / 0 | — | temporada não terminada |
| 2020/21 | 14 | 85 (85) | 160 | 1 | 2 / 0 | Sporting da Guiné-Bissau | 2 grupos + mata-mata |
| 2021/22 | 16 | 240 (240) | 506 | 0 | 0 / 1 | Benfica de Bissau | pontos corridos |
| 2022/23 | 16 | 241 (241) | 549 | 0 | 1 / 0 | FC Canchungo | pontos corridos |
| 2023/24 | 16 | 240 (240) | 489 | 0 | 1 / 0 | Benfica de Bissau | pontos corridos |
| 2024/25 | 16 | 240 (240) | 533 | 0 | 1 / 0 | Benfica de Bissau | pontos corridos |
| 2025/26 | 16 | 241 (241) | 533 | 0 | 1 / 0 | FC Canchungo | pontos corridos |

## Conferência e correções, edição a edição

### 1974/75

- jogos incompletos (só os resultados que a página traz)
- a página traz 98 dos 156 jogos; a classificação é a tabela final da página
- W.O./pontos para o visitante — FC Canchungo Sporting de Bafatá (s/d): awarded; Canchungo dns
- W.O./pontos para o visitante — Estrela Negra de Bolama Ajuda Sport Clube (1975-06-29): awarded; Bombeiros dns

### 1975/76

- abandonado/suspenso, sem valer — Estrela Negra de Bolama UDIB (1976-04-17): 2-3 abd 59'
- decidido fora de campo — Sporting de Bafatá Atlético de Bissorã (1976-04-25): awarded 3-0; Bissorã dns
- não jogado — Estrela Negra de Bolama Os Balantas de Mansôa (1976-05-16): Balantas dns
- não jogado — FC Tombali Os Balantas de Mansôa (1976-05-23): Balantas dns

### 1976/77

- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos (rodadas com "-" no lugar do placar); a classificação é a tabela final
- corrigido — Mavegro FC x FC Quínara (1977-05-21): abandonado com 2-2 aos 45' pelo Buba e dado ao Ténis Clube ("2-2 45' abd Buba; awarded"), sem placar dado na página
- W.O./pontos para o visitante — Atlético de Bissorã Mavegro FC (1977-03-06): awarded; Bissorã dns
- W.O./pontos para o mandante — FC Tombali FC Canchungo (s/d): awarded; Canchungo dns
- W.O./pontos para o visitante — Sporting de Bafatá Ajuda Sport Clube (1977-05-01): awarded; Sporting Bafatá dns
- não jogado — FC Tombali Benfica de Bissau (1977-05-15): Benfica Bissau dns
- não jogado — Estrela Negra de Bolama Desportivo de Farim (1977-05-15): Farim dns
- W.O./pontos para o mandante — Estrela Negra de Bolama Desportivo de Farim (1977-06-01): awarded; Desp. Farim dns
- W.O./pontos para o mandante — Mavegro FC FC Quínara (1977-05-21): 2-2 45' abd Buba; awarded
- W.O./pontos para o mandante — FC Tombali Mavegro FC (1977-05-29): awarded; Ténis Clube dns
- não jogado — Atlético de Bissorã Sporting da Guiné-Bissau (1977-05-29): Sporting Bissau dns due trafic acident
- W.O./pontos para o mandante — Estrela Negra de Bolama Sporting de Bafatá (1977-07-10): awarded; Sporting Bafatá dns

### 1977/78

- Campeão: a lista da RSSSF ("1978 - not awarded") e a página da temporada (a anulação de 24/07) deixam a 1977/78 sem campeão; a Wikipédia en e a pt dão o "1978" ao Benfica e o "1979" como "title not given", o contrário da RSSSF (decisão do Guilherme, opção A: fica a RSSSF, com a Wikipédia fr).
- Divergências que ficam (sem terceira fonte): a página dá só o vencedor em 15 jogos ("bt", "lt") e só o empate em 4 ("drw"), sem os gols; daí vêm as diferenças de gols de todas as linhas (68 gols a menos na soma dos jogos). Vitórias, empates e derrotas fecham, menos no Estrela Negra de Bissau e nos Balantas: a tabela tem uma vitória do Estrela Negra onde a página tem empate (o 2-2 de 20/05 entre os dois fecha com a tabela se tiver sido vitória do Estrela Negra).
- anulada em 24/07/1978 pelo Conselho Superior dos Desportos (a lista da RSSSF: "not awarded due to conflict between Benfica and FFGB")
- a tabela é a da anulação ("Superior Sports Council, in the meeting of Jul 24 decided annul the championship"), com o Benfica de Bissau em 1º no desempate com a UDIB
- tabela publicada x jogos — gbis78:51: Benfica de Bissau tabela [29, 19, 8, 2, 69, 26] jogos [29, 19, 8, 2, 61, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: UDIB tabela [29, 19, 8, 2, 65, 23] jogos [29, 19, 8, 2, 59, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: FC Tombali tabela [29, 16, 5, 8, 62, 41] jogos [29, 16, 5, 8, 62, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Estrela Negra de Bissau tabela [29, 14, 7, 8, 56, 35] jogos [29, 13, 8, 8, 47, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Sporting da Guiné-Bissau tabela [29, 13, 6, 10, 63, 48] jogos [29, 13, 6, 10, 54, 45] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Sporting de Bafatá tabela [29, 11, 9, 9, 41, 43] jogos [29, 11, 9, 9, 41, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Os Balantas de Mansôa tabela [29, 11, 8, 10, 40, 38] jogos [29, 11, 9, 9, 40, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Desportivo de Gabú tabela [29, 10, 9, 10, 52, 52] jogos [29, 10, 9, 10, 43, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Mavegro FC tabela [28, 11, 5, 12, 48, 51] jogos [28, 11, 5, 12, 42, 45] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Nuno Tristão de Bula tabela [29, 11, 5, 13, 42, 48] jogos [29, 11, 5, 13, 40, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: FC Canchungo tabela [29, 10, 7, 12, 28, 36] jogos [29, 10, 7, 12, 21, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Estrela Negra de Bolama tabela [29, 10, 5, 14, 51, 65] jogos [29, 10, 5, 14, 51, 59] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: FC Quínara tabela [29, 10, 4, 15, 36, 62] jogos [29, 10, 4, 15, 32, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Atlético de Bissorã tabela [29, 7, 4, 18, 26, 45] jogos [29, 7, 4, 18, 25, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Ajuda Sport Clube tabela [29, 5, 5, 19, 47, 78] jogos [29, 5, 5, 19, 42, 70] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis78:51: Desportivo de Farim tabela [28, 4, 5, 19, 23, 58] jogos [28, 4, 5, 19, 21, 54] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: UDIB 4-2 Estrela Negra de Bolama (1978-06-15, gbis78:436); com 10-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- tabela gbis78:359 fora da conferência: tabela do meio do campeonato (20 a 23 jogos por clube): não é a final
- abandonado/suspenso, sem valer — Estrela Negra de Bissau Estrela Negra de Bolama (1977-11-06): 2-1 abd 60' due poor light
- decidido fora de campo — FC Tombali Ajuda Sport Clube (1977-12-30): awarded 3-0; Ajuda SC dns
- não jogado — FC Canchungo Sporting de Bafatá (1978-03-05): police dns
- W.O./pontos para o visitante — Ajuda Sport Clube Benfica de Bissau (1978-03-22): lt
- W.O./pontos para o mandante — FC Canchungo Sporting de Bafatá (s/d): bt
- decidido fora de campo — FC Tombali Desportivo de Farim (1978-03-12): awarded 3-0; Desp. Farim dns
- W.O./pontos para o mandante — Mavegro FC Estrela Negra de Bolama (s/d): bt
- W.O./pontos para o visitante — Ajuda Sport Clube UDIB (s/d): lt
- W.O./pontos para o mandante — Sporting da Guiné-Bissau FC Canchungo (s/d): bt
- W.O./pontos para o visitante — FC Quínara UDIB (1978-03-26): lt
- W.O./pontos para o visitante — FC Canchungo Benfica de Bissau (1978-03-26): lt
- W.O./pontos para o mandante — Nuno Tristão de Bula Estrela Negra de Bolama (1978-03-26): bt
- W.O./pontos para o mandante — Ajuda Sport Clube Desportivo de Gabú (1978-03-26): bt
- W.O./pontos para o mandante — Os Balantas de Mansôa Desportivo de Farim (1978-03-26): bt
- W.O./pontos para o mandante — Estrela Negra de Bissau Atlético de Bissorã (1978-03-26): bt
- W.O./pontos para o visitante — Sporting de Bafatá Sporting da Guiné-Bissau (1978-03-26): lt
- decidido fora de campo — FC Tombali Nuno Tristão de Bula (1978-04-09): awarded 3-0; Bula dns
- W.O./pontos para o visitante — FC Quínara Desportivo de Gabú (1978-04-09): lt
- W.O./pontos para o mandante — FC Canchungo Desportivo de Farim (1978-04-09): bt
- W.O./pontos para o mandante — Sporting da Guiné-Bissau Estrela Negra de Bissau (s/d): bt
- decidido fora de campo — Estrela Negra de Bolama Os Balantas de Mansôa (1978-04-16): awarded 3-0; Balantas dns
- decidido fora de campo — Estrela Negra de Bissau FC Tombali (1978-04-16): awarded 3-0; FC Tombali dns
- decidido fora de campo — Nuno Tristão de Bula FC Quínara (1978-05-07): awarded 3-0; Buba dns
- decidido fora de campo — FC Quínara FC Tombali (1978-05-14): awarded 0-3; Buba dns
- decidido fora de campo — FC Tombali FC Canchungo (1978-05-21): awarded 3-0; FC Canchungo dns
- decidido fora de campo — FC Tombali Atlético de Bissorã (1978-06-04): awarded 3-0; Bissorã dns
- decidido fora de campo — Desportivo de Gabú Desportivo de Farim (1978-06-04): awarded 3-0; Farim dns
- não jogado — FC Tombali Benfica de Bissau (1978-06-18): Benfica Bissau dns
- decidido fora de campo — Estrela Negra de Bolama Desportivo de Farim (1978-06-18): awarded 3-0; Farim dns

### 1978/79

- Campeão: o Benfica de Bissau, como a lista e a página da RSSSF ("champions" na tabela final) e a Wikipédia fr; a Wikipédia en e a pt dão esta temporada como "title not given" (trocam 1978 e 1979).
- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos; a classificação é a tabela final
- abandonado/suspenso, sem valer — Sporting da Guiné-Bissau FC Canchungo (1978-10-14): 2-2 abd 73' due no electric light
- decidido fora de campo — FC Tombali Mavegro FC (1978-10-15): awarded 3-0; Ténis Clube dns
- não jogado — Benfica de Bissau FC Tombali (1978-10-22): rained off
- não jogado — UDIB Sporting de Bafatá (1978-10-22): rained off
- decidido fora de campo — FC Tombali FC Canchungo (1978-10-29): awarded 3-0; FC Canchungo dns
- W.O./pontos para o mandante — Sporting de Bafatá Desportivo de Gabú (1978-10-29): bt; 2-1 or 2-0
- W.O./pontos para o visitante — Benfica de Bissau Estrela Negra de Bissau (1978-11-04): lt; data entre 04/11/1978 e 05/11/1978 (a página dá só o intervalo)
- W.O./pontos para o visitante — Mavegro FC Desportivo de Gabú (s/d): lt
- W.O./pontos para o mandante — FC Quínara Mavegro FC (s/d): bt
- decidido fora de campo — Nuno Tristão de Bula FC Quínara (1979-02-04): awarded 3-0; FC Quínara dns
- decidido fora de campo — Atlético de Bissorã FC Tombali (1979-02-04): awarded 3-0; FC Tombali dns
- decidido fora de campo — Desportivo de Gabú FC Quínara (1979-02-18): awarded 3-0; FC Quínara dns
- decidido fora de campo — Estrela Negra de Bissau FC Tombali (1979-02-18): awarded 3-0; FC Tombali dns
- W.O./pontos para o visitante — Mavegro FC Estrela Negra de Bissau (1979-03-24): lt; data entre 24/03/1979 e 25/03/1979 (a página dá só o intervalo)
- W.O./pontos para o visitante — UDIB Sporting da Guiné-Bissau (1979-03-24): lt; data entre 24/03/1979 e 25/03/1979 (a página dá só o intervalo)
- W.O./pontos para o mandante — Desportivo de Gabú Sporting de Bafatá (1979-03-24): bt; data entre 24/03/1979 e 25/03/1979 (a página dá só o intervalo)
- W.O./pontos para o mandante — Os Balantas de Mansôa Atlético de Bissorã (1979-03-24): bt; data entre 24/03/1979 e 25/03/1979 (a página dá só o intervalo)
- W.O./pontos para o mandante — FC Quínara Ajuda Sport Clube (1979-03-24): bt; data entre 24/03/1979 e 25/03/1979 (a página dá só o intervalo)
- W.O./pontos para o mandante — Atlético de Bissorã Mavegro FC (1979-04-01): bt
- W.O./pontos para o mandante — Estrela Negra de Bissau Benfica de Bissau (1979-04-01): bt
- W.O./pontos para o mandante — Estrela Negra de Bolama FC Canchungo (1979-04-01): bt
- W.O./pontos para o mandante — FC Tombali Nuno Tristão de Bula (1979-04-01): bt
- W.O./pontos para o mandante — Desportivo de Farim UDIB (1979-04-01): bt
- W.O./pontos para o mandante — Ajuda Sport Clube Os Balantas de Mansôa (1979-04-01): bt
- W.O./pontos para o mandante — Benfica de Bissau Mavegro FC (1979-04-07): bt; data entre 07/04/1979 e 08/04/1979 (a página dá só o intervalo)
- W.O./pontos para o visitante — FC Quínara Sporting da Guiné-Bissau (1979-04-07): lt; data entre 07/04/1979 e 08/04/1979 (a página dá só o intervalo)
- W.O./pontos para o mandante — Nuno Tristão de Bula Estrela Negra de Bolama (1979-04-07): bt; data entre 07/04/1979 e 08/04/1979 (a página dá só o intervalo)
- W.O./pontos para o visitante — UDIB FC Tombali (1979-04-07): lt; data entre 07/04/1979 e 08/04/1979 (a página dá só o intervalo)
- W.O./pontos para o visitante — Desportivo de Gabú Desportivo de Farim (1979-04-07): lt; data entre 07/04/1979 e 08/04/1979 (a página dá só o intervalo)
- W.O./pontos para o mandante — Ajuda Sport Clube Atlético de Bissorã (1979-04-07): bt; data entre 07/04/1979 e 08/04/1979 (a página dá só o intervalo)
- decidido fora de campo — Desportivo de Gabú Estrela Negra de Bolama (1979-04-22): awarded 3-0; EN Bolama dns
- decidido fora de campo — FC Tombali Os Balantas de Mansôa (1979-04-29): awarded 0-3; FC Tombali dns
- decidido fora de campo — Os Balantas de Mansôa Estrela Negra de Bolama (1979-05-06): awarded 3-0; EN Bolama dns
- decidido fora de campo — FC Tombali Desportivo de Farim (1979-05-27): awarded 3-0; Desp. Farim dns
- decidido fora de campo — FC Quínara Nuno Tristão de Bula (1979-06-03): awarded 3-0; Bula FC dns
- decidido fora de campo — Desportivo de Farim Estrela Negra de Bolama (1979-06-03): awarded 3-0; EN Bolama dns
- decidido fora de campo — FC Tombali Atlético de Bissorã (1979-06-03): awarded 3-0; Atlético Bissorã dns
- abandonado/suspenso, sem valer — Nuno Tristão de Bula Os Balantas de Mansôa (1979-06-10): 1-1 due rain
- abandonado/suspenso, sem valer — Desportivo de Gabú Atlético de Bissorã (1979-06-10): 0-0 due rain
- abandonado/suspenso, sem valer — Mavegro FC Sporting da Guiné-Bissau (1979-06-10): 0-2 45' due rain
- não jogado — Estrela Negra de Bissau Desportivo de Farim (1979-06-10): rained off
- não jogado — Estrela Negra de Bissau Desportivo de Farim (1979-06-13): rained off
- decidido fora de campo — FC Quínara Desportivo de Gabú (1979-06-16): awarded 3-0; Desp. Gabú dns
- decidido fora de campo — Desportivo de Farim Mavegro FC (1979-06-16): awarded 3-0; Ténis Clube dns
- decidido fora de campo — Atlético de Bissorã Estrela Negra de Bolama (1979-06-16): awarded 3-0; EN Bolama dns

### 1979/80

- Divergências que ficam (sem terceira fonte): faltam na página dois jogos que a tabela conta (Os Balantas de Mansôa x Ajuda Sport Clube, abandonado aos 70', e FC Quínara x FC Tombali, sem árbitros: "-" no lugar do placar); o Sporting de Bafatá x Benfica de Bissau foi dado ao Benfica sem placar; o resto são diferenças de gols, e o Mavegro tem na tabela uma derrota a mais e uma vitória a menos (com 6 gols de diferença) que os jogos da página.
- tabela publicada x jogos — gbis80:52: Benfica de Bissau tabela [30, 19, 8, 3, 52, 23] jogos [30, 19, 8, 3, 51, 22] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: UDIB tabela [30, 21, 4, 5, 52, 16] jogos [30, 21, 4, 5, 53, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: Ajuda Sport Clube tabela [30, 16, 7, 7, 52, 29] jogos [29, 16, 7, 6, 55, 28] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gbis80:52: Sporting da Guiné-Bissau tabela [30, 13, 12, 5, 42, 29] jogos [30, 13, 12, 5, 42, 28] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: Estrela Negra de Bissau tabela [30, 15, 5, 10, 50, 30] jogos [30, 15, 5, 10, 49, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: FC Tombali tabela [30, 12, 8, 10, 38, 28] jogos [29, 11, 8, 10, 37, 32] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gbis80:52: FC Canchungo tabela [30, 12, 6, 12, 31, 37] jogos [30, 12, 6, 12, 31, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: FC Quínara tabela [30, 13, 4, 13, 38, 36] jogos [29, 12, 4, 13, 31, 35] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gbis80:52: Nuno Tristão de Bula tabela [30, 10, 10, 10, 44, 40] jogos [30, 10, 10, 10, 42, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: Desportivo de Farim tabela [30, 11, 4, 15, 33, 42] jogos [30, 11, 4, 15, 32, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: Mavegro FC tabela [30, 8, 9, 13, 31, 36] jogos [30, 9, 9, 12, 37, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: Estrela Negra de Bolama tabela [30, 8, 8, 14, 43, 54] jogos [30, 8, 8, 14, 42, 52] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: Desportivo de Gabú tabela [30, 8, 7, 15, 33, 54] jogos [30, 8, 7, 15, 34, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: Os Balantas de Mansôa tabela [30, 6, 10, 14, 37, 54] jogos [29, 7, 9, 13, 36, 51] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gbis80:52: Sporting de Bafatá tabela [30, 6, 7, 17, 19, 48] jogos [30, 6, 7, 17, 19, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis80:52: Atlético de Bissorã tabela [30, 4, 4, 22, 26, 73] jogos [30, 4, 4, 22, 26, 72] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- corrigido — Sporting de Bafatá x Benfica de Bissau (1980-05-21): vitória dada ao Benfica de Bissau ("0-0 (?) awarded to Benfica Bissau"), sem placar dado na página
- corrigido — Benfica de Bissau x Sporting da Guiné-Bissau (1980-05-03): abandonado aos 88' e o resultado revogado ("result stood; later revoked"); vale a repetição de 11/06 (1-0)
- corrigido — Estrela Negra de Bissau x Desportivo de Gabú (1980-05-04): a página escreve duas vezes o mesmo jogo na 24ª rodada ("EN Bissau 0-1 Desp. Gabú", linhas 393 e 398): fica um
- tabela gbis80:429 fora da conferência: tabela de 18/05 (26 jogos por clube, de 30): não é a final
- decidido fora de campo — Estrela Negra de Bissau Os Balantas de Mansôa (1979-10-20): awarded 3-0; Balantas dns
- abandonado/suspenso, sem valer — Nuno Tristão de Bula Ajuda Sport Clube (1979-12-09): 0-1 abd due poor visibility
- não jogado — FC Canchungo Estrela Negra de Bissau (1979-12-09): referees dns
- decidido fora de campo — FC Tombali Mavegro FC (1980-01-13): awarded 3-0; Ténis Clube dns
- decidido fora de campo — FC Canchungo FC Tombali (1980-01-20): awarded 3-0; FC Tombali dns
- decidido fora de campo — Desportivo de Farim FC Quínara (1980-04-23): awarded 3-0; FC Quínara dns
- decidido fora de campo — FC Quínara Sporting de Bafatá (1980-04-06): awarded 3-0; Sporting Bafatá dns
- decidido fora de campo — Mavegro FC Desportivo de Gabú (1980-04-06): awarded 3-0; Desp. Gabú dns
- decidido fora de campo — FC Tombali Nuno Tristão de Bula (1980-04-13): awarded 3-0; Bula FC dns
- W.O./pontos para o visitante — Sporting de Bafatá Benfica de Bissau (1980-05-21): 0-0 (?) awarded to Benfica Bissau
- decidido fora de campo — Estrela Negra de Bolama Sporting de Bafatá (1980-04-20): awarded 3-0; Sporting Bafatá dns
- decidido fora de campo — Atlético de Bissorã Desportivo de Farim (1980-04-20): awarded 3-0; Desp. Farim dns
- anulado — Benfica de Bissau 2-1 Sporting da Guiné-Bissau (1980-05-03): abd 88'; result stood; later revoked
- decidido fora de campo — FC Quínara Ajuda Sport Clube (1980-05-04): awarded 3-0; Ajuda SC dns
- decidido fora de campo — FC Tombali Atlético de Bissorã (1980-05-11): awarded 3-0; Atlético Bissorã dns
- decidido fora de campo — FC Quínara Nuno Tristão de Bula (1980-05-18): awarded 3-0; Bula FC dns
- decidido fora de campo — Desportivo de Gabú FC Quínara (1980-05-25): awarded 3-0; FC Quínara dns
- decidido fora de campo — Os Balantas de Mansôa Estrela Negra de Bolama (1980-05-25): awarded 3-0; EN Bolama dns
- decidido fora de campo — FC Tombali FC Canchungo (1980-05-25): awarded 3-0; FC Canchungo dns
- decidido fora de campo — Estrela Negra de Bolama Nuno Tristão de Bula (1980-05-31): awarded 3-0; Bula FC dns; data entre 31/05/1980 e 01/06/1980 (a página dá só o intervalo)
- decidido fora de campo — Estrela Negra de Bissau FC Tombali (1980-05-31): awarded 3-0; FC Tombali dns; data entre 31/05/1980 e 01/06/1980 (a página dá só o intervalo)
- decidido fora de campo — FC Quínara Estrela Negra de Bolama (1980-06-07): awarded 3-0; EN Bolama dns; data entre 07/06/1980 e 08/06/1980 (a página dá só o intervalo)
- decidido fora de campo — FC Tombali Desportivo de Farim (1980-06-07): awarded 3-0; Desp. Farim dns; data entre 07/06/1980 e 08/06/1980 (a página dá só o intervalo)
- não jogado — UDIB Sporting de Bafatá (1980-06-07): rained off; data entre 07/06/1980 e 08/06/1980 (a página dá só o intervalo)
- decidido fora de campo — Atlético de Bissorã FC Quínara (1980-06-15): awarded 3-0; FC Quínara dns
- decidido fora de campo — Desportivo de Farim Sporting da Guiné-Bissau (1980-06-15): awarded 3-0; Sporting Bissau dns
- decidido fora de campo — Sporting de Bafatá FC Tombali (1980-06-15): awarded 3-0; FC Tombali dns

### 1980/81

- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos; a classificação é a tabela final
- decidido fora de campo — FC Tombali Ajuda Sport Clube (1980-10-25): awarded 3-0; Ajuda SC dns; data entre 25/10/1980 e 26/10/1980 (a página dá só o intervalo)
- decidido fora de campo — Os Balantas de Mansôa FC Tombali (1980-11-01): awarded 3-0; FC Tombali dns; data entre 01/11/1980 e 02/11/1980 (a página dá só o intervalo)
- decidido fora de campo — Estrela Negra de Bolama FC Tombali (1980-12-21): awarded 3-0; FC Tombali dns
- decidido fora de campo — FC Tombali FC Canchungo (1981-02-22): awarded 3-0; FC Canchungo dns
- decidido fora de campo — UDIB FC Tombali (1981-02-28): awarded 3-0; FC Tombali dns; data entre 28/02/1981 e 01/03/1981 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Mavegro FC Estrela Negra de Bolama (1981-03-08): 1-0 abd
- decidido fora de campo — FC Tombali Nuno Tristão de Bula (1981-04-11): awarded 3-0; Bula FC dns; data entre 11/04/1981 e 12/04/1981 (a página dá só o intervalo)
- decidido fora de campo — Os Balantas de Mansôa Estrela Negra de Bolama (1981-05-24): awarded 3-0; EN Bolama dns
- decidido fora de campo — Nuno Tristão de Bula FC Quínara (1981-05-31): awarded 3-0; FC Quínara dns
- decidido fora de campo — Estrela Negra de Bolama Desportivo de Farim (1981-05-31): awarded 3-0; Desp. Farim dns
- decidido fora de campo — Desportivo de Gabú FC Canchungo (1981-05-31): awarded 3-0; FC Canchungo dns

### 1981/82

- A tabela conta 0-3 contra os dois clubes no jogo dado como derrota aos dois (Atlético de Bissorã x FC Quínara, "0-3 awarded; both teams dns"); o pacote o guarda sem placar (resultado especial "awd"), e por isso cada um dos dois fica com 3 gols contra a menos na soma dos jogos.
- Divergências que ficam (sem terceira fonte): as outras linhas só diferem nos gols, de 1 a 3 por clube, com vitórias, empates e derrotas iguais; a soma dos gols pró e contra da tabela não fecha com a dos jogos em nenhum placar só.
- tabela publicada x jogos — gbis82:52: UDIB tabela [30, 19, 9, 2, 60, 19] jogos [30, 19, 9, 2, 60, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: Sporting da Guiné-Bissau tabela [30, 17, 9, 4, 64, 32] jogos [30, 17, 9, 4, 62, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: Sporting de Bafatá tabela [30, 18, 6, 6, 63, 28] jogos [30, 18, 6, 6, 63, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: Ajuda Sport Clube tabela [29, 15, 8, 6, 47, 33] jogos [29, 15, 8, 6, 45, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: Estrela Negra de Bissau tabela [30, 14, 9, 7, 44, 29] jogos [30, 14, 9, 7, 44, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: Mavegro FC tabela [30, 9, 10, 11, 38, 39] jogos [30, 9, 10, 11, 38, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: Desportivo de Farim tabela [30, 9, 7, 14, 29, 43] jogos [30, 9, 7, 14, 28, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: Desportivo de Gabú tabela [29, 7, 9, 13, 47, 47] jogos [29, 7, 9, 13, 46, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: FC Canchungo tabela [30, 10, 3, 17, 33, 47] jogos [30, 10, 3, 17, 34, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: FC Quínara tabela [30, 9, 5, 16, 39, 64] jogos [30, 9, 5, 16, 39, 60] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: FC Tombali tabela [30, 8, 4, 18, 29, 59] jogos [30, 8, 4, 18, 28, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: Estrela Negra de Bolama tabela [30, 5, 6, 19, 31, 63] jogos [30, 5, 6, 19, 33, 65] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis82:52: Atlético de Bissorã tabela [30, 5, 3, 22, 25, 69] jogos [30, 5, 3, 22, 24, 66] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: FC Canchungo 3-0 Desportivo de Farim (1982-06-26, gbis82:430); com 2-1 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- decidido fora de campo — FC Tombali Estrela Negra de Bissau (1981-11-01): awarded 3-0; EN Bissau dns
- não jogado — Estrela Negra de Bissau Desportivo de Gabú (1981-11-09): referees dns
- não jogado — Atlético de Bissorã Estrela Negra de Bissau (1981-11-15): referees dns
- decidido fora de campo — FC Tombali FC Canchungo (1981-11-15): awarded 3-0; FC Canchungo dns
- não jogado — Estrela Negra de Bolama Os Balantas de Mansôa (1981-12-20): Balantas dns
- decidido fora de campo — FC Quínara Desportivo de Farim (1981-12-26): awarded 3-0; Desp. Farim dns; data entre 26/12/1981 e 27/12/1981 (a página dá só o intervalo)
- decidido fora de campo — Nuno Tristão de Bula FC Tombali (1981-12-26): awarded 3-0; FC Tombali dns; data entre 26/12/1981 e 27/12/1981 (a página dá só o intervalo)
- decidido fora de campo — Sporting de Bafatá FC Quínara (1982-02-27): awarded 3-0; FC Quínara dns; data entre 27/02/1982 e 28/02/1982 (a página dá só o intervalo)
- não jogado — Nuno Tristão de Bula Atlético de Bissorã (1982-03-06): referees dns; data entre 06/03/1982 e 07/03/1982 (a página dá só o intervalo)
- decidido fora de campo — Nuno Tristão de Bula Atlético de Bissorã (1982-03-17): awarded 3-0; Atlético Bissorã dns
- decidido fora de campo — Os Balantas de Mansôa FC Tombali (1982-03-21): awarded 3-0; FC Tombali dns
- decidido fora de campo — FC Quínara Atlético de Bissorã (1982-03-21): awarded 3-0; Atlético Bissorã dns
- decidido fora de campo — Os Balantas de Mansôa Desportivo de Gabú (1982-03-27): awarded 3-0; Desp. Gabú dns
- decidido fora de campo — Desportivo de Farim Nuno Tristão de Bula (1982-03-27): awarded 3-0; Bula FC dns
- não jogado — FC Canchungo UDIB (1982-04-14): referees dns
- decidido fora de campo — FC Canchungo FC Tombali (1982-04-11): awarded 3-0; FC Tombali dns
- decidido fora de campo — FC Quínara Os Balantas de Mansôa (1982-04-18): awarded 3-0; Balantas dns
- decidido fora de campo — Atlético de Bissorã Estrela Negra de Bolama (1982-04-18): awarded 3-0; EN Bolama dns
- decidido fora de campo — Desportivo de Farim FC Tombali (1982-04-25): awarded 3-0; FC Tombali dns
- decidido fora de campo — FC Canchungo FC Quínara (1982-05-09): awarded 3-0; FC Quínara dns
- decidido fora de campo — UDIB FC Tombali (1982-05-09): awarded 3-0; FC Tombali dns
- decidido fora de campo — Nuno Tristão de Bula Estrela Negra de Bolama (1982-05-29): awarded 3-0; EN Bolama dns; data entre 29/05/1982 e 30/05/1982 (a página dá só o intervalo)
- decidido fora de campo — FC Tombali Atlético de Bissorã (1982-06-05): awarded 3-0; Atlético Bissorã dns; data entre 05/06/1982 e 06/06/1982 (a página dá só o intervalo)
- decidido fora de campo — Desportivo de Gabú Nuno Tristão de Bula (1982-06-05): awarded 0-3; originally 3-0; Desp. Gabú fielded ineligible player; decision taken on Jul 3; data entre 05/06/1982 e 06/06/1982 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Ajuda Sport Clube UDIB (1982-06-12): 3-1 abd; result stood; Jul 3 revoked; data entre 12/06/1982 e 13/06/1982 (a página dá só o intervalo)
- decidido fora de campo — Atlético de Bissorã Desportivo de Gabú (1982-06-12): awarded 3-0; Desp. Gabú dns; data entre 12/06/1982 e 13/06/1982 (a página dá só o intervalo)
- decidido fora de campo — Desportivo de Farim Estrela Negra de Bolama (1982-06-19): awarded 3-0; EN Bolama dns; data entre 19/06/1982 e 20/06/1982 (a página dá só o intervalo)
- decidido fora de campo — FC Canchungo Desportivo de Farim (1982-06-26): awarded 3-0; Desp. Farim dns; data entre 26/06/1982 e 27/06/1982 (a página dá só o intervalo)
- decidido fora de campo — Ajuda Sport Clube FC Tombali (1982-06-26): awarded 3-0; FC Tombali dns; data entre 26/06/1982 e 27/06/1982 (a página dá só o intervalo)
- decidido fora de campo — FC Quínara Desportivo de Gabú (1982-06-26): awarded 3-0; Desp. Gabú dns; data entre 26/06/1982 e 27/06/1982 (a página dá só o intervalo)
- decidido fora de campo — Desportivo de Farim Mavegro FC (1982-07-14): awarded 3-0; Ténis Clube dns
- decidido fora de campo — FC Tombali Os Balantas de Mansôa (1982-07-14): awarded 3-0; Balantas dns
- decidido fora de campo — Atlético de Bissorã FC Quínara (1982-07-14): awarded 0-3 against both; both teams dns
- decidido fora de campo — UDIB Estrela Negra de Bolama (1982-07-15): awarded 3-0; EN Bolama dns

### 1982/83

- A tabela conta 0-3 contra os dois clubes no jogo dado como derrota aos dois (Desportivo de Gabú x FC Tombali, "0-3 awarded; both teams dns"); o pacote o guarda sem placar (resultado especial "awd"), e por isso cada um dos dois fica com 3 gols contra a menos na soma dos jogos.
- tabela publicada x jogos — gbis83:52: Desportivo de Gabú tabela [30, 12, 4, 14, 39, 45] jogos [30, 12, 4, 14, 39, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis83:52: FC Tombali tabela [30, 5, 2, 23, 31, 77] jogos [30, 5, 2, 23, 31, 74] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- não jogado — Benfica de Bissau Mavegro FC (1982-10-16): rained off
- não jogado — Desportivo de Farim FC Tombali (1982-10-17): FC Tombali dns
- decidido fora de campo — FC Canchungo Nuno Tristão de Bula (1982-10-17): awarded 3-0; originally 1-1; Bula FC fielded ineligible player
- não jogado — FC Tombali Sporting da Guiné-Bissau (1982-10-24): Sporting Bissau dns
- não jogado — Mavegro FC Ajuda Sport Clube (1982-10-30): Ajuda SC did not present the players cards
- decidido fora de campo — Desportivo de Gabú UDIB (1982-11-10): awarded 0-3; originally 1-1; Desp. Gabú fielded ineligible player
- decidido fora de campo — Mavegro FC FC Quínara (1982-11-14): awarded 3-0; FC Quínara dns
- não jogado — FC Tombali Benfica de Bissau (1982-11-21): Benfica Bissau dns
- não jogado — FC Tombali Mavegro FC (1982-11-28): Ténis Clube dns
- decidido fora de campo — FC Tombali Mavegro FC (1983-01-12): awarded 3-0; Ténis Clube dns
- não jogado — FC Tombali FC Canchungo (1983-01-05): FC Canchungo dns
- decidido fora de campo — Nuno Tristão de Bula FC Quínara (1983-01-05): awarded 3-0; FC Quínara dns
- não jogado — Os Balantas de Mansôa Benfica de Bissau (1983-01-15): Balantas dns
- não jogado — Desportivo de Farim FC Quínara (1983-01-16): FC Quínara dns
- decidido fora de campo — Desportivo de Farim FC Quínara (1983-02-02): awarded 3-0; FC Quínara dns
- não jogado — Desportivo de Gabú Estrela Negra de Bolama (1983-01-30): EN Bolama dns
- não jogado — Desportivo de Gabú Estrela Negra de Bolama (1983-02-09): EN Bolama dns
- decidido fora de campo — Desportivo de Gabú Estrela Negra de Bolama (1983-03-30): awarded 3-0; EN Bolama dns
- decidido fora de campo — Mavegro FC Atlético de Bissorã (1983-03-06): awarded 3-0; Atlético Bissorã dns
- decidido fora de campo — Benfica de Bissau FC Tombali (1983-03-16): awarded 3-0; FC Tombali dns
- não jogado — Mavegro FC FC Tombali (1983-03-12): FC Tombali dns
- decidido fora de campo — Atlético de Bissorã Ajuda Sport Clube (1983-03-13): awarded 3-0; Ajuda SC dns
- decidido fora de campo — Nuno Tristão de Bula 1-3 Os Balantas de Mansôa (1983-03-13): awarded 3-0; originally 1-3; Balantas fielded ineligible player
- não jogado — FC Canchungo Atlético de Bissorã (1983-05-22): referees dns
- não jogado — FC Quínara FC Tombali (1983-05-22): referees dns
- não jogado — FC Canchungo Atlético de Bissorã (1983-06-08): Atlético Bissorã dns
- decidido fora de campo — FC Quínara FC Tombali (1983-06-08): awarded 3-0; FC Tombali dns
- decidido fora de campo — FC Canchungo Atlético de Bissorã (1983-06-22): awarded 3-0; Atlético Bissorã dns
- decidido fora de campo — FC Tombali Atlético de Bissorã (1983-05-29): awarded 3-0; Atlético Bissorã dns
- não jogado — Desportivo de Gabú FC Quínara (1983-05-29): FC Quínara dns
- decidido fora de campo — Desportivo de Farim Mavegro FC (1983-05-29): awarded 3-0; Ténis Clube dns
- decidido fora de campo — Desportivo de Gabú FC Quínara (1983-06-22): awarded 3-0; FC Quínara dns
- decidido fora de campo — FC Canchungo FC Tombali (1983-06-05): awarded 3-0; FC Tombali dns
- decidido fora de campo — Atlético de Bissorã Desportivo de Gabú (1983-06-05): awarded 3-0; Desp. Gabú dns
- decidido fora de campo — FC Quínara Nuno Tristão de Bula (1983-06-05): awarded 3-0; Bula FC dns
- decidido fora de campo — Desportivo de Gabú FC Tombali (1983-06-12): awarded 0-3 against both; both teams dns
- decidido fora de campo — Nuno Tristão de Bula Atlético de Bissorã (1983-06-12): awarded 0-3; Bula FC dns
- decidido fora de campo — Desportivo de Gabú FC Canchungo (1983-06-19): awarded 3-0; FC Canchungo dns
- decidido fora de campo — FC Tombali Nuno Tristão de Bula (1983-06-19): awarded 3-0; Bula FC dns
- decidido fora de campo — FC Quínara Desportivo de Farim (1983-06-19): awarded 3-0; Desp. Farim dns
- decidido fora de campo — Atlético de Bissorã Estrela Negra de Bolama (1983-06-20): awarded 3-0; EN Bolama dns
- decidido fora de campo — Sporting de Bafatá Ajuda Sport Clube (1983-06-26): awarded 3-0; Ajuda SC dns
- decidido fora de campo — Nuno Tristão de Bula Desportivo de Gabú (1983-06-26): awarded 0-3; Bula FC dns
- decidido fora de campo — Os Balantas de Mansôa Mavegro FC (1983-06-26): awarded 3-0; Ténis Clube dns
- abandonado/suspenso, sem valer — FC Canchungo Benfica de Bissau (1983-06-26): 0-2 abd 52'; to replay

### 1983/84

- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos; a classificação é a tabela final
- decidido fora de campo — Nuno Tristão de Bula Mavegro FC (1983-11-06): awarded 3-0; originally 2-0; Ténis Clube fielded ineligible player
- decidido fora de campo — Sporting da Guiné-Bissau Estrela Negra de Bolama (1983-11-26): awarded 3-0; originally 2-0;
- decidido fora de campo — Estrela Negra de Bolama FC Canchungo (1983-12-04): awarded 0-3; originally 3-0;
- não jogado — FC Tombali Ajuda Sport Clube (1984-04-28): Ajuda SC dns; data entre 28/04/1984 e 29/04/1984 (a página dá só o intervalo)
- decidido fora de campo — FC Tombali Ajuda Sport Clube (1984-04-28): awarded 3-0; Ajuda SC dns; data entre 28/04/1984 e 29/04/1984 (a página dá só o intervalo)
- não jogado — Sporting da Guiné-Bissau Desportivo de Farim (1984-05-02): no electric light
- não jogado — Benfica de Bissau FC Tombali (1984-05-02): no electric light
- decidido fora de campo — FC Tombali Desportivo de Gabú (1984-05-13): awarded 3-0; Desp. Gabú dns
- decidido fora de campo — Benfica de Bissau Estrela Negra de Bolama (1984-05-24): awarded 3-0; EN Bolama dns
- decidido fora de campo — Desportivo de Farim FC Tombali (1984-05-27): awarded 3-0; FC Tombali dns
- não jogado — Ajuda Sport Clube FC Quínara (1984-06-02): no electric light
- não jogado — UDIB Desportivo de Farim (1984-06-03): no electric light
- não jogado — Desportivo de Farim Nuno Tristão de Bula (1984-06-06): Bula FC dns
- decidido fora de campo — Atlético de Bissorã FC Quínara (1984-06-10): awarded 3-0; FC Quínara dns
- decidido fora de campo — Nuno Tristão de Bula Estrela Negra de Bolama (1984-06-10): awarded 3-0; EN Bolama dns
- decidido fora de campo — Estrela Negra de Bolama Desportivo de Gabú (1984-06-24): awarded 3-0; Desp. Gabú dns

### 1984/85

- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos; a classificação é a tabela final
- decidido fora de campo — FC Tombali Os Balantas de Mansôa (1984-10-28): awarded 3-0; Balantas dns
- decidido fora de campo — Sporting de Bafatá FC Tombali (1984-11-03): awarded 3-0; FC Tombali dns; data entre 03/11/1984 e 04/11/1984 (a página dá só o intervalo)
- decidido fora de campo — FC Tombali Desportivo de Gabú (1984-11-18): awarded 3-0; Desp. Gabú dns
- decidido fora de campo — FC Quínara Nuno Tristão de Bula (1984-11-25): awarded 3-0; Bula FC dns
- decidido fora de campo — FC Tombali Nuno Tristão de Bula (1985-03-03): awarded 3-0; Bula FC dns
- decidido fora de campo — Estrela Negra de Bolama Nuno Tristão de Bula (1985-04-20): awarded 3-0; Bula FC dns
- não jogado — Estrela Negra de Bissau Desportivo de Gabú (1985-05-03): referees dns
- não jogado — Mavegro FC FC Tombali (1985-05-06): FC Tombali dns
- não jogado — Desportivo de Farim Estrela Negra de Bolama (1985-05-14): Desp. Farim dns; played in Mansôa
- não jogado — Desportivo de Gabú Ajuda Sport Clube (1985-05-15): Ajuda SC dns
- não jogado — Atlético de Bissorã Estrela Negra de Bissau (1985-05-15): referees dns
- decidido fora de campo — Desportivo de Gabú Ajuda Sport Clube (1985-06-05): awarded 3-0; Ajuda SC dns
- decidido fora de campo — Desportivo de Farim Estrela Negra de Bolama (1985-06-05): awarded 3-0; EN Bolama dns
- decidido fora de campo — FC Tombali Estrela Negra de Bolama (1985-06-02): awarded 3-0; EN Bolama dns
- decidido fora de campo — Benfica de Bissau Atlético de Bissorã (1985-06-08): awarded 3-0; Atlético Bissorã dns; data entre 08/06/1985 e 09/06/1985 (a página dá só o intervalo)
- decidido fora de campo — FC Quínara Desportivo de Gabú (1985-06-08): awarded 3-0; Desp. Gabú dns; data entre 08/06/1985 e 09/06/1985 (a página dá só o intervalo)
- decidido fora de campo — Estrela Negra de Bolama FC Canchungo (1985-06-08): awarded 0-3; no ball; data entre 08/06/1985 e 09/06/1985 (a página dá só o intervalo)
- decidido fora de campo — Atlético de Bissorã FC Quínara (1985-06-16): awarded 3-0; FC Quínara dns
- decidido fora de campo — Desportivo de Gabú Estrela Negra de Bolama (1985-06-16): awarded 3-0; EN Bolama dns
- decidido fora de campo — Estrela Negra de Bolama Atlético de Bissorã (1985-06-22): awarded 3-0; Atlético Bissorã dns
- decidido fora de campo — Nuno Tristão de Bula Desportivo de Gabú (1985-06-23): awarded 3-0; Desp. Gabú dns
- decidido fora de campo — Estrela Negra de Bissau Estrela Negra de Bolama (1985-08-03): awarded 3-0; EN Bolama dns; data entre 03/08/1985 e 04/08/1985 (a página dá só o intervalo)
- decidido fora de campo — Ajuda Sport Clube FC Quínara (1985-08-03): awarded 0-3; Ajuda SC dns; data entre 03/08/1985 e 04/08/1985 (a página dá só o intervalo)
- decidido fora de campo — FC Tombali Desportivo de Farim (1985-08-03): awarded 3-0; Desp. Farim dns; data entre 03/08/1985 e 04/08/1985 (a página dá só o intervalo)

### 1985/86

- A tabela conta 0-3 contra os dois clubes no jogo dado como derrota aos dois (FC Canchungo x Estrela Negra de Bolama, "0-3 awarded; both teams dns", e FC Tombali x Desportivo de Farim, "0-3 awarded to both"); o pacote o guarda sem placar (resultado especial "awd"), e por isso cada um dos dois fica com 3 gols contra a menos na soma dos jogos.
- A tabela dá 3 gols pró a mais ao Nuno Tristão de Bula (44, os jogos somam 41) sem gols contra a mais em outro clube: a soma dos gols pró da tabela passa a dos gols contra (erro da tabela; os "prováveis jogos da diferença" acima não se confirmam).
- tabela publicada x jogos — gbis86:54: Estrela Negra de Bolama tabela [25, 9, 8, 8, 37, 47] jogos [25, 9, 8, 8, 37, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis86:54: Nuno Tristão de Bula tabela [29, 11, 4, 14, 44, 56] jogos [29, 11, 4, 14, 41, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis86:54: Desportivo de Farim tabela [28, 8, 7, 13, 38, 56] jogos [28, 8, 7, 13, 38, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis86:54: FC Tombali tabela [26, 8, 3, 15, 38, 57] jogos [26, 8, 3, 15, 38, 54] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis86:54: FC Canchungo tabela [30, 2, 3, 25, 19, 68] jogos [30, 2, 3, 25, 19, 65] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: Nuno Tristão de Bula 3-0 Estrela Negra de Bolama (1986-05-25, gbis86:577); com 6-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Desportivo de Farim 1-2 Nuno Tristão de Bula (1986-02-23, gbis86:296); com 1-5 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Nuno Tristão de Bula 6-2 FC Tombali (1985-12-22, gbis86:259); com 9-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Nuno Tristão de Bula 1-0 FC Canchungo (1985-11-24, gbis86:187); com 4-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: FC Canchungo 0-1 Nuno Tristão de Bula (1986-04-20, gbis86:479); com 0-4 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- tabela gbis86:395 fora da conferência: tabela do meio do campeonato (16 a 19 jogos por clube): não é a final
- tabela gbis86:542 fora da conferência: tabela do meio do campeonato (21 a 26 jogos por clube): não é a final
- decidido fora de campo — FC Quínara FC Tombali (1985-10-05): awarded 0-3; originally 1-2; FC Quínara fielded ineligible player
- decidido fora de campo — Desportivo de Gabú Mavegro FC (1985-10-06): awarded 3-0; originally 2-1; Ténis Clube fielded ineligible player
- decidido fora de campo — FC Canchungo Estrela Negra de Bolama (1985-10-06): awarded 0-3 against both; both teams dns
- decidido fora de campo — Os Balantas de Mansôa Estrela Negra de Bissau (1985-10-06): awarded 0-3; Balantas dns
- decidido fora de campo — Nuno Tristão de Bula Sporting da Guiné-Bissau (1985-10-06): awarded 0-7; originally 1-7; Bula FC fielded ineligible player
- decidido fora de campo — Sporting de Bafatá 1-0 UDIB (1985-10-06): awarded 3-0; originally 1-0; UDIB fielded ineligible player
- decidido fora de campo — Benfica de Bissau Atlético de Bissorã (1985-10-06): awarded 3-0; Atlético Bissorã dns
- decidido fora de campo — Estrela Negra de Bissau FC Canchungo (1985-10-12): awarded 3-0; FC Canchungo dns
- decidido fora de campo — FC Tombali Desportivo de Farim (1985-11-17): awarded 0-3 against both to both; Desp. Farim dns and Tombali FC fielded ineligible player
- decidido fora de campo — FC Tombali Atlético de Bissorã (1985-11-30): awarded 3-0; Atlético Bissorã dns
- decidido fora de campo — Os Balantas de Mansôa FC Tombali (1986-02-16): awarded 3-0; FC Tombali dns
- não jogado — Estrela Negra de Bolama Os Balantas de Mansôa (1986-02-22): Balantas and referees dns
- não jogado — Estrela Negra de Bolama Os Balantas de Mansôa (1986-04-02): Balantas dns
- não jogado — Estrela Negra de Bolama Os Balantas de Mansôa (1986-04-16): Balantas dns
- não jogado — Estrela Negra de Bolama Os Balantas de Mansôa (1986-04-23): Balantas dns
- não jogado — FC Tombali FC Quínara (1986-03-01): FC Quínara dns
- não jogado — Estrela Negra de Bolama FC Canchungo (1986-03-01): FC Canchungo dns
- não jogado — Estrela Negra de Bolama FC Canchungo (1986-03-12): FC Canchungo dns
- decidido fora de campo — FC Tombali Mavegro FC (1986-03-15): awarded 3-0; Ténis Clube dns
- não jogado — Estrela Negra de Bolama Desportivo de Gabú (1986-03-15): Desp. Gabú dns
- não jogado — Estrela Negra de Bolama Desportivo de Gabú (1986-05-07): Desp. Gabú dns
- não jogado — FC Quínara Desportivo de Farim (1986-03-22): Desp. Farim dns
- não jogado — FC Quínara Desportivo de Farim (1986-04-02): Desp. Farim dns
- não jogado — FC Quínara Desportivo de Farim (1986-04-16): Desp. Farim dns
- não jogado — Sporting de Bafatá Estrela Negra de Bolama (1986-04-06): EN Bolama dns
- não jogado — FC Tombali Estrela Negra de Bissau (1986-04-06): EN Bissau dns
- não jogado — FC Quínara Atlético de Bissorã (1986-04-06): Atlético Bissorã dns
- não jogado — FC Tombali Estrela Negra de Bissau (1986-04-16): EN Bissau dns
- não jogado — FC Tombali Estrela Negra de Bissau (1986-04-23): EN Bissau dns
- não jogado — FC Quínara Atlético de Bissorã (1986-05-07): Atlético Bissorã dns
- não jogado — FC Tombali Estrela Negra de Bissau (1986-05-07): EN Bissau dns
- não jogado — Sporting de Bafatá Estrela Negra de Bolama (1986-05-14): EN Bolama dns
- não jogado — Desportivo de Farim FC Tombali (1986-04-13): FC Tombali dns
- não jogado — Nuno Tristão de Bula Os Balantas de Mansôa (1986-04-13): Balantas dns
- não jogado — Sporting de Bafatá Ajuda Sport Clube (1986-04-13): Ajuda SC dns
- não jogado — Estrela Negra de Bolama Desportivo de Farim (1986-04-19): Desp. Farim dns
- não jogado — Sporting da Guiné-Bissau FC Tombali (1986-04-19): FC Tombali dns
- não jogado — Os Balantas de Mansôa Ajuda Sport Clube (1986-04-20): Ajuda SC dns
- não jogado — Os Balantas de Mansôa Ajuda Sport Clube (1986-05-14): Ajuda SC dns
- não jogado — Atlético de Bissorã FC Tombali (1986-04-27): FC Tombali dns
- não jogado — Nuno Tristão de Bula FC Quínara (1986-04-27): FC Quínara dns
- não jogado — Nuno Tristão de Bula FC Quínara (1986-05-14): FC Quínara dns
- não jogado — FC Tombali UDIB (1986-05-04): UDIB dns
- não jogado — Estrela Negra de Bolama Atlético de Bissorã (1986-05-04): Atlético Bissorã dns
- decidido fora de campo — Os Balantas de Mansôa FC Quínara (1986-05-11): awarded 3-0; FC Quínara dns
- decidido fora de campo — FC Quínara FC Canchungo (1986-05-18): awarded 3-0; FC Canchungo dns
- decidido fora de campo — Desportivo de Gabú Os Balantas de Mansôa (1986-05-18): awarded 3-0; Balantas dns
- decidido fora de campo — FC Tombali Nuno Tristão de Bula (1986-05-18): awarded 3-0; Bula FC dns
- decidido fora de campo — Nuno Tristão de Bula Estrela Negra de Bolama (1986-05-25): awarded 3-0; EN Bolama dns
- decidido fora de campo — Ajuda Sport Clube FC Tombali (1986-05-26): awarded 3-0; FC Tombali dns
- decidido fora de campo — Desportivo de Gabú FC Quínara (1986-06-22): awarded 3-0; FC Quínara dns
- decidido fora de campo — FC Tombali Os Balantas de Mansôa (1986-06-22): awarded 3-0; Balantas dns
- decidido fora de campo — Estrela Negra de Bolama Ajuda Sport Clube (1986-06-22): awarded 3-0; Ajuda SC dns
- decidido fora de campo — Desportivo de Farim Benfica de Bissau (1986-06-22): awarded 0-3; bad pitch
- decidido fora de campo — FC Quínara Mavegro FC (1986-06-28): awarded 3-0; Ténis Clube dns
- decidido fora de campo — UDIB Atlético de Bissorã (1986-06-28): awarded 3-0; Atlético Bissorã dns
- decidido fora de campo — Os Balantas de Mansôa Estrela Negra de Bolama (1986-06-29): awarded 3-0; EN Bolama dns
- decidido fora de campo — FC Canchungo FC Tombali (1986-06-29): awarded 3-0; FC Tombali dns

### 1986/87

- jogos incompletos (só os resultados que a página traz)
- dois grupos de 8 (as tabelas finais dos grupos) e a final entre os vencedores (Sporting de Bafatá 3-2 Benfica de Bissau, na prorrogação); a página traz parte dos jogos dos grupos
- corrigido — Sporting de Bafatá x Benfica de Bissau (1987-05-16): final decidida na prorrogação: 1-1 nos 90 minutos e 3-2 no fim ("[3-2 aet]"); fica o placar final
- tabela gbis87:151 fora da conferência: tabela do grupo A depois da 7ª rodada: não é a final
- tabela gbis87:163 fora da conferência: tabela do grupo B depois da 7ª rodada: não é a final
- tabela gbis87:244 fora da conferência: tabela do grupo A depois da 12ª rodada: não é a final
- tabela gbis87:256 fora da conferência: tabela do grupo B depois da 12ª rodada: não é a final
- não jogado — Estrela Negra de Bolama Estrela Negra de Bissau (1986-11-08): EN Bissau dns; data entre 08/11/1986 e 09/11/1986 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Sporting da Guiné-Bissau Sporting de Bafatá (1987-04-05): 0-0 abd due to fire at power plant
- W.O./pontos para o mandante — UDIB Estrela Negra de Bolama (1987-04-25): bt
- W.O./pontos para o mandante — FC Tombali Atlético de Bissorã (1987-04-25): bt
- W.O./pontos para o visitante — Ajuda Sport Clube Sporting da Guiné-Bissau (1987-04-26): lt
- W.O./pontos para o visitante — Nuno Tristão de Bula Desportivo de Farim (1987-04-26): lt

### 1987/88

- Divergências que ficam (sem terceira fonte): a página dá só o vencedor em 32 jogos ("bt", "lt") e só o empate em 5 ("drw"), sem os gols ("Table (w/o some goals)"); vitórias, empates e derrotas de todos os clubes fecham com a tabela, e só os gols ficam diferentes.
- tabela publicada x jogos — gbis88:43: Benfica de Bissau tabela [18, 12, 4, 2, 48, 13] jogos [18, 12, 4, 2, 29, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis88:43: UDIB tabela [18, 12, 4, 2, 36, 9] jogos [18, 12, 4, 2, 23, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis88:43: Sporting de Bafatá tabela [18, 11, 4, 3, 39, 19] jogos [18, 11, 4, 3, 22, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis88:43: Desportivo de Gabú tabela [18, 8, 4, 6, 19, 23] jogos [18, 8, 4, 6, 7, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis88:43: Estrela Negra de Bissau tabela [17, 8, 2, 7, 29, 24] jogos [17, 8, 2, 7, 13, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis88:43: Sporting da Guiné-Bissau tabela [18, 8, 1, 9, 29, 25] jogos [18, 8, 1, 9, 15, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis88:43: FC Tombali tabela [18, 6, 4, 8, 26, 35] jogos [18, 6, 4, 8, 21, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis88:43: Nuno Tristão de Bula tabela [18, 2, 5, 11, 11, 27] jogos [18, 2, 5, 11, 9, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis88:43: Desportivo de Farim tabela [18, 3, 3, 12, 19, 50] jogos [18, 3, 3, 12, 15, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis88:43: Atlético de Bissorã tabela [17, 3, 1, 13, 13, 37] jogos [17, 3, 1, 13, 7, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela gbis88:198 fora da conferência: tabela do meio do campeonato (12 e 13 jogos por clube, de 18): não é a final
- W.O./pontos para o mandante — Estrela Negra de Bissau Sporting da Guiné-Bissau (s/d): bt
- W.O./pontos para o mandante — UDIB Nuno Tristão de Bula (s/d): bt
- W.O./pontos para o mandante — Atlético de Bissorã FC Tombali (s/d): bt
- W.O./pontos para o visitante — Desportivo de Farim Benfica de Bissau (s/d): lt
- W.O./pontos para o mandante — Desportivo de Gabú Sporting de Bafatá (s/d): bt
- W.O./pontos para o visitante — FC Tombali UDIB (s/d): lt
- W.O./pontos para o mandante — Sporting de Bafatá Desportivo de Farim (s/d): bt
- W.O./pontos para o mandante — Desportivo de Gabú Desportivo de Farim (s/d): bt
- W.O./pontos para o visitante — Sporting da Guiné-Bissau Benfica de Bissau (s/d): lt
- W.O./pontos para o visitante — Estrela Negra de Bissau Sporting de Bafatá (s/d): lt
- W.O./pontos para o mandante — UDIB Desportivo de Farim (s/d): bt
- W.O./pontos para o mandante — Desportivo de Gabú Atlético de Bissorã (s/d): bt
- W.O./pontos para o visitante — Desportivo de Gabú FC Tombali (s/d): lt
- W.O./pontos para o mandante — Benfica de Bissau Nuno Tristão de Bula (s/d): bt
- W.O./pontos para o mandante — Desportivo de Farim Estrela Negra de Bissau (s/d): bt
- W.O./pontos para o visitante — Atlético de Bissorã UDIB (s/d): lt
- W.O./pontos para o visitante — FC Tombali Benfica de Bissau (s/d): lt
- W.O./pontos para o visitante — Nuno Tristão de Bula Sporting de Bafatá (s/d): lt
- W.O./pontos para o mandante — Sporting da Guiné-Bissau Desportivo de Farim (s/d): bt
- W.O./pontos para o mandante — Estrela Negra de Bissau Atlético de Bissorã (s/d): bt
- W.O./pontos para o mandante — UDIB Desportivo de Gabú (s/d): bt
- decidido fora de campo — FC Tombali Atlético de Bissorã (1988-03-05): awarded 3-0; abd when Tombali scores 3rd goal; data entre 05/03/1988 e 06/03/1988 (a página dá só o intervalo)
- W.O./pontos para o visitante — Nuno Tristão de Bula Sporting da Guiné-Bissau (1988-03-19): lt; data entre 19/03/1988 e 20/03/1988 (a página dá só o intervalo)
- W.O./pontos para o visitante — FC Tombali Estrela Negra de Bissau (1988-03-19): lt; data entre 19/03/1988 e 20/03/1988 (a página dá só o intervalo)
- W.O./pontos para o mandante — Benfica de Bissau UDIB (1988-03-19): bt; data entre 19/03/1988 e 20/03/1988 (a página dá só o intervalo)
- W.O./pontos para o mandante — Sporting de Bafatá Atlético de Bissorã (1988-03-19): bt; data entre 19/03/1988 e 20/03/1988 (a página dá só o intervalo)
- W.O./pontos para o visitante — Desportivo de Farim Desportivo de Gabú (1988-03-19): lt; data entre 19/03/1988 e 20/03/1988 (a página dá só o intervalo)
- W.O./pontos para o mandante — Desportivo de Gabú Nuno Tristão de Bula (s/d): bt
- W.O./pontos para o mandante — Sporting da Guiné-Bissau FC Tombali (s/d): bt
- W.O./pontos para o visitante — Atlético de Bissorã Desportivo de Farim (s/d): lt
- decidido fora de campo — FC Tombali Nuno Tristão de Bula (s/d): awarded 3-0; Bula FC dns
- W.O./pontos para o mandante — Benfica de Bissau Sporting da Guiné-Bissau (s/d): bt
- W.O./pontos para o mandante — Sporting de Bafatá Estrela Negra de Bissau (s/d): bt
- W.O./pontos para o mandante — Atlético de Bissorã Desportivo de Gabú (s/d): bt
- decidido fora de campo — Nuno Tristão de Bula 1-1 Benfica de Bissau (1988-05-29): awarded 0-3; originally 1-1; Bula FC fielded ineligible player

### 1988/89

- jogos incompletos (só os resultados que a página traz)
- a página só traz parte dos jogos e o campeão (Benfica de Bissau); a última tabela completa é a da 20ª rodada (só os pontos); o FC Tombali, o FC Quínara e o Atlético de Bissorã foram desclassificados ("did not accept rules of the Guinea Bissau Federation") e caíram com o Estrela Negra de Bolama
- W.O./pontos para o mandante — Nuno Tristão de Bula Mavegro FC (1988-12-30): bt
- W.O./pontos para o visitante — Estrela Negra de Bissau Estrela Negra de Bolama (1989-02-11): lt; data entre 11/02/1989 e 12/02/1989 (a página dá só o intervalo)
- decidido fora de campo — FC Tombali Ajuda Sport Clube (1989-04-09): awarded 0-3; federative decision
- decidido fora de campo — Mavegro FC Atlético de Bissorã (1989-04-09): awarded 3-0; federative decision
- decidido fora de campo — FC Quínara Nuno Tristão de Bula (1989-04-09): awarded 0-3; federative decision
- W.O./pontos para o mandante — Benfica de Bissau Desportivo de Farim (1989-04-30): bt
- decidido fora de campo — Mavegro FC Sporting de Bafatá (1989-07-03): awarded 3-0; Sporting Bafatá dns

### 1989/90

- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos; a classificação é a tabela final
- W.O./pontos para o visitante — Nuno Tristão de Bula Sporting da Guiné-Bissau (s/d): lt
- W.O./pontos para o mandante — Desportivo de Farim Os Balantas de Mansôa (s/d): bt
- abandonado/suspenso, sem valer — Sporting de Bafatá Nuno Tristão de Bula (1989-10-29): 1-0 abd 45' due poor light; to replay
- W.O./pontos para o visitante — Os Balantas de Mansôa Sporting da Guiné-Bissau (1989-11-04): lt
- W.O./pontos para o mandante — Desportivo de Farim Ajuda Sport Clube (1989-11-11): bt
- W.O./pontos para o visitante — Benfica de Bissau Mavegro FC (1989-11-18): lt
- W.O./pontos para o visitante — Mavegro FC Nuno Tristão de Bula (1989-11-25): lt; data entre 25/11/1989 e 26/11/1989 (a página dá só o intervalo)
- não jogado — Benfica de Bissau Estrela Negra de Bissau (1990-03-10): referee boycott matches of EN Bissau; data entre 10/03/1990 e 11/03/1990 (a página dá só o intervalo)
- não jogado — Estrela Negra de Bissau Nuno Tristão de Bula (1990-03-16): referee boycott matches of EN Bissau
- decidido fora de campo — UDIB Nuno Tristão de Bula (1990-03-25): awarded 3-0; 1-1 abd 83'
- não jogado — Desportivo de Farim Estrela Negra de Bissau (1990-03-25): referee boycott matches of EN Bissau
- não jogado — Estrela Negra de Bissau Os Balantas de Mansôa (1990-03-31): referee boycott matches of EN Bissau
- não jogado — Desportivo de Gabú Sporting de Bafatá (1990-06-16): referees dns
- não jogado — Nuno Tristão de Bula Os Balantas de Mansôa (1990-06-16)

### 1990/91

- jogos incompletos (só os resultados que a página traz)
- a página só traz duas rodadas (a 19ª e a 22ª) e os dois primeiros da tabela final (Sporting da Guiné-Bissau e Benfica de Bissau), sem os gols

### 1991/92

- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos; a classificação é a tabela final da página, só com jogos e pontos
- W.O./pontos para o mandante — Sporting da Guiné-Bissau Agril (1991-10-23): bt
- W.O./pontos para o mandante — UDIB Portos de Bissau (1991-10-23): bt
- W.O./pontos para o visitante — Estrela Negra de Bolama Benfica de Bissau (1991-10-23): lt
- W.O./pontos para o mandante — ADR Mansabá Estrela Negra de Bolama (s/d): bt
- W.O./pontos para o visitante — Agril Portos de Bissau (s/d): lt
- W.O./pontos para o mandante — Estrela Negra de Bissau Benfica de Bissau (s/d): bt
- W.O./pontos para o mandante — Mavegro FC Blofib (s/d): bt
- W.O./pontos para o mandante — Sporting da Guiné-Bissau Desportivo de Gabú (s/d): bt
- W.O./pontos para o mandante — Sporting da Guiné-Bissau Blofib (1992-03-11): bt

### 1993

- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos e, da tabela final, só os três primeiros (Portos de Bissau, Sporting da Guiné-Bissau e Desportivo de Gabú), o 16º (Atlético de Bissorã) e o FC Tombali, desclassificado depois de dois W.O.; o Quínara, promovido, não jogou
- W.O./pontos para o mandante — Portos de Bissau Os Balantas de Mansôa (1993-03-01): bt
- W.O./pontos para o mandante — ADR Mansabá UDIB (1993-03-10): bt
- W.O./pontos para o mandante — Desportivo de Farim Sporting de Bafatá (1993-03-10): bt
- W.O./pontos para o mandante — Desportivo de Gabú Ajuda Sport Clube (1993-03-10): bt
- W.O./pontos para o mandante — Mavegro FC Estrela Negra de Bissau (1993-03-10): bt
- W.O./pontos para o visitante — Estrela Negra de Bolama Benfica de Bissau (1993-03-28): lt
- W.O./pontos para o visitante — Sporting de Bafatá Ajuda Sport Clube (1993-03-28): lt
- W.O./pontos para o mandante — UDIB Atlético de Bissorã (1993-03-28): bt
- W.O./pontos para o visitante — Estrela Negra de Bissau Sporting da Guiné-Bissau (1993-03-28): lt
- W.O./pontos para o mandante — Mavegro FC Desportivo de Farim (1993-03-28): bt
- decidido fora de campo — Portos de Bissau FC Tombali (1993-06-20): awarded 2-0; Tombali dns
- W.O./pontos para o mandante — Portos de Bissau Benfica de Bissau (1993-07-11): bt
- W.O./pontos para o visitante — Mavegro FC Sporting da Guiné-Bissau (1993-07-11): lt
- decidido fora de campo — FC Tombali Desportivo de Gabú (1993-07-11): awarded 0-2; Tombali dns; Tombali disqualified because that was second dns

### 1993/94

- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos; a classificação é a tabela final; o Ajuda Sport Clube foi desclassificado em 08/05/1994 ("did not show for 2 championship games and 1 cup game")
- jogos do Ajuda Sport Clube anulados: desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Ajuda Sport Clube 1-1 Estrela Negra de Bolama (1993-11-07): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- decidido fora de campo — Benfica de Bissau Mavegro FC (1993-11-07): awarded 0-3; Benfica dns
- anulado — Ajuda Sport Clube 1-2 Desportivo de Farim (1993-11-14): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Ajuda Sport Clube 1-3 Sporting de Bafatá (1993-12-12): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Nuno Tristão de Bula 5-1 Ajuda Sport Clube (1993-12-19): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Desportivo de Gabú 4-1 Ajuda Sport Clube (1993-12-29): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Ajuda Sport Clube 2-0 Estrela Negra de Bissau (1994-01-16): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — UDIB 0-0 Ajuda Sport Clube (1994-01-23): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — FC Canchungo 1-0 Ajuda Sport Clube (1994-01-30): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Sporting da Guiné-Bissau 2-0 Ajuda Sport Clube (1994-02-06): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Mavegro FC 0-0 Ajuda Sport Clube (1994-02-13): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Benfica de Bissau 3-0 Ajuda Sport Clube (1994-02-20): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Ajuda Sport Clube 2-3 Nuno Tristão de Bula (1994-03-13): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — ADR Mansabá 1-0 Ajuda Sport Clube (1994-03-16): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Ajuda Sport Clube Desportivo de Gabú (1994-03-27): 0-0, abd 45' due insecurity; desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- anulado — Estrela Negra de Bissau 2-1 Ajuda Sport Clube (1994-04-10): desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- abandonado/suspenso, sem valer — Portos de Bissau Benfica de Bissau (1994-04-17): 0-0, abd 90' due Benfica refuses a pen
- anulado — Ajuda Sport Clube UDIB (1994-04-17): awarded 0-3; Ajuda Sport dns; desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- decidido fora de campo — Nuno Tristão de Bula Sporting de Bafatá (1994-04-17): awarded 3-0; Sp. Bafatá dns
- anulado — Ajuda Sport Clube FC Canchungo (1994-04-24): awarded 0-3; Ajuda Sport dns; desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa (a tabela final o põe com 0 jogos)
- abandonado/suspenso, sem valer — Sporting da Guiné-Bissau Nuno Tristão de Bula (1994-04-24): 1-0, abd 83' due insecurity

### 1995

- cancelada pela FFGB em 20/05/1995 depois de 17 das 26 rodadas, por falta de dinheiro e pela briga entre o Benfica e a federação ("not awarded")
- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos de 17 rodadas, a tabela completa depois da 6ª rodada e só os seis primeiros depois da 17ª (a classificação da interrupção, decisão do Guilherme)
- decidido fora de campo — Prabis Nuno Tristão de Bula (1995-02-05): awarded 3-0; Bula dns
- decidido fora de campo — Ingoré Benfica de Bissau (1995-04-09): awarded 3-0; Benfica dns
- decidido fora de campo — Benfica de Bissau UDIB (1995-05-07): awarded 0-3; Benfica dns

### 1996

- jogos incompletos (só os resultados que a página traz)
- os 24 clubes da federação em três grupos de 8 (as tabelas oficiais da FFGB de 23/05, com alguns jogos não disputados) e o playoff do título entre os vencedores, sem placares na página ("Mansabá won championship. Benfica was 2nd and Mavegro was 3rd")
- decidido fora de campo — Mavegro FC Tite (1996-02-17): awarded 3-0; Tite dns
- decidido fora de campo — Desportivo de Farim Estrela Negra de Bolama (1996-02-17): awarded 3-0; EN Bolama dns
- abandonado/suspenso, sem valer — FC Quínara Nuno Tristão de Bula (1996-02-17): due referee s insecurity
- decidido fora de campo — FC Quínara Estrela Negra de Bolama (1996-02-28): awarded 3-0; EN Bolama dns
- decidido fora de campo — Estrela Negra de Bolama Contuboel (1996-03-04): awarded 3-0; Contuboel dns
- decidido fora de campo — Ingoré Tite (1996-03-09): awarded 3-0; Tite dns
- decidido fora de campo — ADR Mansabá Estrela Negra de Bolama (1996-03-09): awarded 3-0; EN Bolama dns
- decidido fora de campo — Estrela Negra de Bolama Nuno Tristão de Bula (1996-03-14): awarded 3-0; Bula dns
- decidido fora de campo — Portos de Bissau Contuboel (1996-04-14): awarded 3-0; Contuboel dns
- decidido fora de campo — Benfica de Bissau Prabis (1996-04-28): awarded 0-3; Benfica had not player s alternative equipment
- decidido fora de campo — FC Tombali Ajuda Sport Clube (1996-04-28): awarded 3-0; Ajuda dns
- decidido fora de campo — Jagudis FC Canchungo (1996-05-01): awarded 0-3; Jagudis dns
- decidido fora de campo — Nuno Tristão de Bula Estrela Negra de Bolama (1996-05-01): awarded 3-0; EN Bolama dns

### 1997

- jogos incompletos (só os resultados que a página traz)
- a página só traz as duas primeiras rodadas, a tabela depois delas e o campeão (Sporting da Guiné-Bissau) e o vice (Portos de Bissau)
- W.O./pontos para o mandante — Sporting da Guiné-Bissau Portos de Bissau (1996-11-09): bt
- W.O./pontos para o visitante — UDIB Benfica de Bissau (1996-11-09): lt
- decidido fora de campo — Estrela Negra de Bissau ADR Mansabá (1996-11-09): awarded 0-3; EN Bissau dns
- W.O./pontos para o visitante — Prabis Mavegro FC (1996-11-09): lt
- W.O./pontos para o mandante — Ajuda Sport Clube Ingoré (1996-11-09): bt

### 1998

- o campeonato foi abandonado pela guerra civil, e a federação deu o título ao Sporting ("the 1998 competition was abandoned due to civil war; the FA awarded the championship to Sporting"); a RSSSF não tem página da temporada

### 2000

- A tabela ("w/o goals round 16") dá 28 gols pró ao Sporting da Guiné-Bissau, e os jogos somam 26; a soma dos gols pró da tabela (216) passa a dos gols contra (214): erro da tabela, ou gols dos jogos sem placar (a página dá só o vencedor em 4 jogos e só o empate em 1).
- tabela publicada x jogos — gbis00:22: Sporting da Guiné-Bissau tabela [18, 11, 5, 2, 28, 12] jogos [18, 11, 5, 2, 26, 12] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- corrigido — Flamengo de Pefine x Desportivo de Farim (2000-05-28): não jogado e dado ao Desportivo de Farim por 3-0 ("3-0; Awarded to Farim"); a tabela conta a vitória
- corrigido — Mavegro FC x ADR Mansabá (2000-06-14): dado ao Mavegro por 3-0 (jogador irregular do Mansabá; em campo, 1-2); a tabela conta a vitória do Mavegro
- decidido fora de campo — Flamengo de Pefine Desportivo de Farim (2000-05-28): *; 3-0; Awarded to Farim *] not played because Flamengo (from a town in the outskirts of Bissau) did not
- decidido fora de campo — Mavegro FC ADR Mansabá (2000-06-14): awarded 3-0; Mansabá player inelegible; initially, 1-2
- W.O./pontos para o visitante — Os Balantas de Mansôa Portos de Bissau (2000-06-21): lt
- W.O./pontos para o visitante — UDIB Sporting da Guiné-Bissau (2000-06-21): lt
- W.O./pontos para o visitante — FC Cuntum Benfica de Bissau (2000-06-21): lt
- W.O./pontos para o mandante — ADR Mansabá Desportivo de Farim (2000-06-21): bt

### 2002

- sem ocorrências

### 2002/03

- sem ocorrências

### 2003/04

- corrigido — Benfica de Bissau x Mavegro FC (2003-12-27): a nota "annulled after exclusion" na coluna da direita é a continuação da do jogo de cima (UDIB x Sporting, dado ao Sporting e anulado), não deste; o jogo valeu (a tabela final o conta)
- corrigido — Nuno Tristão de Bula x FC Canchungo (2004-01-04): a nota "annulled after exclusion" na coluna da direita é a continuação da do jogo de cima (UDIB x Benfica, dado ao Benfica e anulado), não deste; o jogo valeu (a tabela final o conta)
- corrigido — Atlético de Bissorã x FC Canchungo (2004-05-01): a nota "annulled after exclusion" na coluna da direita é a continuação da do jogo de cima (Estrela Negra de Bolama x Bijagós, dado ao Estrela Negra e anulado), não deste; o jogo valeu (a tabela final o conta)
- jogos do UDIB anulados: excluída e rebaixada depois de dois W.O. seguidos ("annulled after exclusion UDIB"; a tabela final não conta os jogos dela)
- jogos do Bijagós FC anulados: excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — UDIB Sporting da Guiné-Bissau (2003-12-27): awarded 0-3; UDIB dns; annulled after exclusion UDIB; excluída e rebaixada depois de dois W.O. seguidos ("annulled after exclusion UDIB"; a tabela final não conta os jogos dela)
- anulado — Bijagós FC 0-1 Flamengo de Pefine (2003-12-27): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Sporting de Bafatá Bijagós FC (2004-01-03): awarded 3-0; Bijagós dns; annulled after exlusion Bijagós; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — UDIB Benfica de Bissau (2004-01-04): awarded 0-3; UDIB dns; annulled after exclusion UDIB; excluída e rebaixada depois de dois W.O. seguidos ("annulled after exclusion UDIB"; a tabela final não conta os jogos dela)
- anulado — Bijagós FC 0-0 Mavegro FC (2004-01-10): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Atlético de Bissorã UDIB (2004-01-10): excluída e rebaixada depois de dois W.O. seguidos ("annulled after exclusion UDIB"; a tabela final não conta os jogos dela)
- anulado — Bijagós FC 2-3 Estrela Negra de Bolama (2004-01-24): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Bijagós FC 1-2 FC Canchungo (2004-01-31): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Nuno Tristão de Bula 2-1 Bijagós FC (2004-02-07): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Bijagós FC 0-1 Sporting da Guiné-Bissau (2004-02-14): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Benfica de Bissau 1-0 Bijagós FC (2004-02-21): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Bijagós FC 1-1 Atlético de Bissorã (2004-02-28): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Os Balantas de Mansôa 4-0 Bijagós FC (2004-03-06): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Flamengo de Pefine 2-0 Bijagós FC (2004-03-13): annulled; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- decidido fora de campo — Estrela Negra de Bolama Sporting da Guiné-Bissau (2004-03-21): awarded 0-3; EN Bolama dns
- anulado — Bijagós FC Sporting de Bafatá (s/d): excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Mavegro FC Bijagós FC (2004-04-17): awarded 3-0; Bijagós dns; annulled after exclusion Bijagós; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- decidido fora de campo — Sporting da Guiné-Bissau Os Balantas de Mansôa (2004-05-01): awarded 3-0; originally 0-1; Balantas forgot players cards
- anulado — Estrela Negra de Bolama Bijagós FC (2004-05-01): awarded 3-0; Bijagós dns; annulled after exclusion Bijagós; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — FC Canchungo Bijagós FC (2004-05-08): awarded 3-0; Bijagós dns; annulled after exclusion Bijagós; excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Bijagós FC Nuno Tristão de Bula (2004-05-15): excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)
- anulado — Sporting da Guiné-Bissau Bijagós FC (2004-05-22): excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, "[annulled]"; a tabela final não os conta)

### 2004/05

- decidido fora de campo — Sporting da Guiné-Bissau Sporting de Bafatá (2005-02-12): awarded 0-3; both teams with same colours!
- não jogado — Os Balantas de Mansôa Atlético de Bissorã (2005-04-02): police dns
- não jogado — Estrela Negra de Bolama Sporting de Bafatá (2005-04-16): referees arrived later and Sp. Bafatá didn t want to play
- decidido fora de campo — Atlético de Bissorã Os Arados de Nhacra (2005-05-07): awarded 3-0; Nhacra dns
- decidido fora de campo — Os Arados de Nhacra Os Balantas de Mansôa (2005-05-14): awarded 0-3; Nhacra dns
- decidido fora de campo — Benfica de Bissau Os Arados de Nhacra (2005-05-21): awarded 3-0; Nhacra dns

### 2005/06

- corrigido — Estrela Negra de Bolama x Flamengo de Pefine (2006-03-26): não jogado e dado ao Estrela Negra de Bolama por 3-0 (o Flamengo não apareceu); a tabela conta a vitória
- corrigido — FC Canchungo x Mavegro FC (2006-05-31): a vitória dada ao Mavegro (0-3) foi revogada ("later revoked"): vale o 0-0 de campo, como na tabela
- W.O./pontos para o mandante — ADR Mansabá Flamengo de Pefine (2006-01-22): bt
- W.O./pontos para o mandante — Desportivo de Farim Atlético de Bissorã (2006-01-22): bt
- W.O./pontos para o visitante — FC Canchungo Sporting da Guiné-Bissau (2006-01-22): lt
- W.O./pontos para o mandante — Desportivo de Gabú Estrela Negra de Bolama (2006-01-22): bt
- decidido fora de campo — Estrela Negra de Bolama Flamengo de Pefine (2006-03-26): awarded 3-0; Flamengo dns
- decidido fora de campo — Os Balantas de Mansôa Sporting da Guiné-Bissau (2006-04-22): awarded 3-0; Sp. Bissau fielded ineligible players Emeri Gomes and Manuel Fernandes; originally 1-2; Rachid Forbs 85; Mama 50, Ansu 57
- decidido fora de campo — Sporting da Guiné-Bissau Estrela Negra de Bolama (2006-05-06): awarded 0-3; Sp. Bissau fielded ineligible players Emeri Gomes and Manuel Fernandes; originally 1-0
- decidido fora de campo — Os Balantas de Mansôa ADR Mansabá (2006-05-27): awarded 3-0; Mansabá abd after Balantas scored 2nd goal; originally 2-1
- decidido fora de campo — FC Canchungo Benfica de Bissau (2006-06-07): awarded 3-0; Benfica fielded ineligible player; originally 0-1
- abandonado/suspenso, sem valer — Desportivo de Farim Portos de Bissau (2006-06-14): 1-0 abd 45' rained off; 2nd half to be played on Jun 17

### 2006/07

- jogos incompletos (só os resultados que a página traz)
- a página traz parte dos jogos e, da tabela final, só os dois primeiros, com os pontos
- decidido fora de campo — Nuno Tristão de Bula FC Canchungo (2006-12-29): awarded 3-0; Cantchungo dns
- decidido fora de campo — ADR Mansabá Sporting da Guiné-Bissau (2006-12-30): awarded 0-3; Mansabá dns
- decidido fora de campo — Estrela Negra de Bolama Mavegro FC (2007-05-06): awarded 3-0; Mavegro dns
- W.O./pontos para o visitante — UDIB Sporting da Guiné-Bissau (s/d): lt

### 2007/08

- jogos incompletos (só os resultados que a página traz)
- a página só traz a 1ª rodada e dois jogos da 22ª, e os quatro primeiros da tabela final, com os pontos

### 2008/09

- jogos incompletos (só os resultados que a página traz)
- a página só traz dois jogos e o campeão (Os Balantas de Mansôa, 36 pontos em 18 jogos); a última tabela completa é a da 14ª rodada
- corrigido — Os Balantas de Mansôa x FC Canchungo (2009-05-17): abandonado aos 60' e dado aos Balantas por 3-0 (o FC Canchungo ainda perdeu 3 pontos)
- decidido fora de campo — Os Balantas de Mansôa FC Canchungo (2009-05-17): abd 60'; awarded 3-0 to Balantas; FC Canchungo deducted 3 points

### 2009/10

- a página só traz o campeão (Benfica de Bissau), o vice (FC Canchungo) e os rebaixados

### 2010/11

- jogos incompletos (só os resultados que a página traz)
- a página traz poucos placares (a maioria das rodadas com "-"); a classificação é a tabela final, só com jogos e pontos; o FC Canchungo foi desclassificado ("Canchungo abd at 72'; Canchungo disqualified") e os jogos dele saíram da tabela
- jogos do FC Canchungo anulados: desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- W.O./pontos para o mandante — FC Cuntum Sporting da Guiné-Bissau (s/d): bt
- anulado — FC Canchungo 1-1 Mavegro FC (s/d): desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- W.O./pontos para o mandante — Portos de Bissau Mavegro FC (2011-02-05): bt; data entre 05/02/2011 e 06/02/2011 (a página dá só o intervalo)
- anulado — FC Cuntum 3-1 FC Canchungo (2011-02-12): data entre 12/02/2011 e 13/02/2011 (a página dá só o intervalo); desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- anulado — FC Canchungo Atlético de Bissorã (s/d): bt; desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- anulado — FC Canchungo 2-1 Benfica de Bissau (2011-03-12): data entre 12/03/2011 e 13/03/2011 (a página dá só o intervalo); desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- anulado — FC Canchungo 1-1 Portos de Bissau (2011-03-19): data entre 19/03/2011 e 20/03/2011 (a página dá só o intervalo); desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- anulado — Sporting da Guiné-Bissau 1-1 FC Canchungo (2011-04-02): data entre 02/04/2011 e 03/04/2011 (a página dá só o intervalo); desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- anulado — Sporting de Bafatá 2-0 FC Canchungo (2011-04-09): data entre 09/04/2011 e 10/04/2011 (a página dá só o intervalo); desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- anulado — FC Canchungo 0-3 Os Balantas de Mansôa (2011-04-21): desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- W.O./pontos para o visitante — Binar FC Os Balantas de Mansôa (2011-05-08): lt
- W.O./pontos para o mandante — Sporting de Bafatá FC Cuntum (2011-05-08): bt
- anulado — Mavegro FC FC Canchungo (2011-05-08): desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- W.O./pontos para o visitante — Sporting da Guiné-Bissau Benfica de Bissau (2011-05-15): lt
- anulado — Binar FC FC Canchungo (2011-05-15): desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- W.O./pontos para o mandante — Benfica de Bissau Sporting de Bafatá (2011-05-22): bt
- anulado — Atlético de Bissorã FC Canchungo (2011-05-28): Canchungo abd at 72'; Canchungo disqualified; desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos
- anulado — Benfica de Bissau FC Canchungo (2011-06-04): Canchungo disqualified; desclassificado ("Canchungo abd at 72'; Canchungo disqualified"); a tabela final o põe como "DISQUALIFIED" e os outros com 16 jogos

### 2011/12

- anulada depois da 1ª rodada ("Championship annulled"; a lista da RSSSF: "no competition due to financial problems")

### 2013

- sem ocorrências

### 2014

- o play-off de acesso (a UDIB e o Mavegro, 9º e 10º, contra o Desportivo de Mansabá e os Tigres de Fronteira, da 2ª divisão) fica de fora: a UDIB ficou e o Mavegro caiu ("Tigres promoted, Mavegro relegated"); cinco jogos não foram disputados (17 jogos por clube)
- decidido fora de campo — Os Balantas de Mansôa Sporting da Guiné-Bissau (2014-03-29): awarded 0-3; originally 1-1, Balantas fielded 3 ineligible players
- não jogado — UDIB Benfica de Bissau (s/d)
- não jogado — Sporting da Guiné-Bissau Sporting de Bafatá (s/d)
- não jogado — Estrela Negra de Bissau Nuno Tristão de Bula (s/d)
- não jogado — FC Cuntum Mavegro FC (s/d)
- não jogado — Os Balantas de Mansôa Portos de Bissau (s/d)

### 2015

- O ogol tem cinco jogos da 26ª rodada (02/08/2015, todos 0-0: FC Cuntum x Tigres de Fronteira, Lagartos de Bambadinca x UDIB, Portos de Bissau x Sporting de Bafatá, FC Canchungo x Estrela Negra de Bolama e Bijagós FC x Estrela Negra de Bissau) que a RSSSF dá como não disputados ("-" no lugar do placar; a tabela final dá 25 jogos a esses clubes): ficam de fora. O ogol põe às vezes a data prevista da rodada, semanas antes da data da RSSSF ("data diferente no ogol"): fica a da RSSSF.
- ogol: 177 jogos casados (edição 142788 do ogol, 182 jogos)
- data diferente no ogol — Sporting da Guiné-Bissau x Bijagós FC: RSSSF 2015-03-29, ogol 2015-03-25; fica a da RSSSF
- data diferente no ogol — Portos de Bissau x Estrela Negra de Bolama: RSSSF 2015-04-13, ogol 2015-04-08; fica a da RSSSF
- data diferente no ogol — Sporting da Guiné-Bissau x Estrela Negra de Bissau: RSSSF 2015-04-14, ogol 2015-04-08; fica a da RSSSF
- data diferente no ogol — Tigres de Fronteira x Benfica de Bissau: RSSSF 2015-05-06, ogol 2015-05-02; fica a da RSSSF
- data diferente no ogol — Estrela Negra de Bolama x Estrela Negra de Bissau: RSSSF 2015-05-09, ogol 2015-05-02; fica a da RSSSF
- data diferente no ogol — Estrela Negra de Bissau x Sporting de Bafatá: RSSSF 2015-05-13, ogol 2015-05-09; fica a da RSSSF
- data diferente no ogol — Sporting da Guiné-Bissau x Nuno Tristão de Bula: RSSSF 2015-06-04, ogol 2015-05-27; fica a da RSSSF
- data diferente no ogol — Portos de Bissau x Tigres de Fronteira: RSSSF 2015-06-04, ogol 2015-05-27; fica a da RSSSF
- data diferente no ogol — FC Cuntum x Estrela Negra de Bolama: RSSSF 2015-06-04, ogol 2015-05-27; fica a da RSSSF
- data diferente no ogol — Sporting de Bafatá x FC Cuntum: RSSSF 2015-06-06, ogol 2015-05-31; fica a da RSSSF
- data diferente no ogol — Estrela Negra de Bolama x Lagartos de Bambadinca: RSSSF 2015-06-07, ogol 2015-05-31; fica a da RSSSF
- data diferente no ogol — Bijagós FC x Portos de Bissau: RSSSF 2015-06-07, ogol 2015-05-31; fica a da RSSSF
- data diferente no ogol — Lagartos de Bambadinca x Bijagós FC: RSSSF 2015-07-01, ogol 2015-06-26; fica a da RSSSF
- data diferente no ogol — Estrela Negra de Bolama x Os Balantas de Mansôa: RSSSF 2015-02-25, ogol 2015-02-14; fica a da RSSSF
- data diferente no ogol — Tigres de Fronteira x UDIB: RSSSF 2015-05-27, ogol 2015-05-16; fica a da RSSSF
- decidido fora de campo — Tigres de Fronteira FC Canchungo (2015-05-31): awarded 0-3; originally 0-0
- decidido fora de campo — Lagartos de Bambadinca Sporting de Bafatá (2015-06-11): awarded 0-3; abandoned at 1-2 in 80'
- decidido fora de campo — Portos de Bissau Os Balantas de Mansôa (2015-07-18): awarded 3-0; match not played due to jersey clash

### 2016

- abandonada depois de 7 rodadas: suspensa e cancelada em 06/05/2016 por falta de dinheiro (a lista da RSSSF: "abandoned")

### 2016/17

- ogol: 182 jogos casados (edição 142787 do ogol, 182 jogos)
- data diferente no ogol — Sporting de Bafatá x Benfica de Bissau: RSSSF 2016-12-14, ogol 2016-11-26; fica a da RSSSF
- data diferente no ogol — Sporting da Guiné-Bissau x Os Balantas de Mansôa: RSSSF 2016-12-14, ogol 2016-11-26; fica a da RSSSF
- data diferente no ogol — Lagartos de Bambadinca x Sporting da Guiné-Bissau: RSSSF 2016-12-21, ogol 2016-12-03; fica a da RSSSF
- data diferente no ogol — Benfica de Bissau x FC Cuntum: RSSSF 2016-12-21, ogol 2016-12-03; fica a da RSSSF
- data diferente no ogol — Mavegro FC x Estrela de Cantanhez: RSSSF 2017-06-06, ogol 2017-05-06; fica a da RSSSF
- data diferente no ogol — Nuno Tristão de Bula x Sporting de Bafatá: RSSSF 2017-05-26, ogol 2017-05-13; fica a da RSSSF
- data diferente no ogol — FC Cuntum x Tigres de Fronteira: RSSSF 2017-06-08, ogol 2017-05-13; fica a da RSSSF
- decidido fora de campo — Sporting da Guiné-Bissau Sporting de Bafatá (2017-02-04): awarded 0-3; originally 0-0, Sporting GB fielded ineligible player
- decidido fora de campo — Estrela de Cantanhez Sporting da Guiné-Bissau (2017-02-11): awarded 3-0; originally 0-3, Sporting GB fielded ineligible player
- decidido fora de campo — Sporting da Guiné-Bissau Mavegro FC (2017-02-17): awarded 0-3; originally 0-0, Sporting GB fielded ineligible player
- não jogado — Nuno Tristão de Bula Estrela de Cantanhez (2017-02-18): Estrela dns following car accident
- decidido fora de campo — FC Canchungo Sporting da Guiné-Bissau (2017-02-25): awarded 3-0; originally 2-0, Sporting GB fielded ineligible player
- decidido fora de campo — Sporting da Guiné-Bissau Benfica de Bissau (2017-03-04): awarded 0-3; originally 1-1, Sporting GB fielded ineligible player
- decidido fora de campo — Sporting da Guiné-Bissau Estrela de Cantanhez (2017-05-16): awarded 3-0, Estrela dns
- decidido fora de campo — Mavegro FC Lagartos de Bambadinca (2017-06-22): awarded 0-3; police dns

### 2017/18

- ogol: 156 jogos casados (edição 125214 do ogol, 156 jogos)
- data diferente no ogol — Flamengo de Pefine x Portos de Bissau: RSSSF 2018-01-10, ogol 2018-01-06; fica a da RSSSF
- data diferente no ogol — Benfica de Bissau x FC Pelundo: RSSSF 2018-03-07, ogol 2018-02-10; fica a da RSSSF
- data diferente no ogol — Os Balantas de Mansôa x Benfica de Bissau: RSSSF 2018-03-14, ogol 2018-02-17; fica a da RSSSF
- data diferente no ogol — FC Pelundo x UDIB: RSSSF 2018-05-09, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — Portos de Bissau x Benfica de Bissau: RSSSF 2018-05-09, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Nuno Tristão de Bula x Flamengo de Pefine: RSSSF 2018-05-10, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — UDIB x Os Balantas de Mansôa: RSSSF 2018-05-30, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Sporting de Bafatá x UDIB: RSSSF 2018-06-06, ogol 2018-05-19; fica a da RSSSF
- não jogado — FC Sonaco Flamengo de Pefine (2017-11-25): Sonaco dns
- decidido fora de campo — Sporting de Bafatá FC Pelundo (2017-11-25): awarded 3-0, Pelundo dns
- decidido fora de campo — UDIB Desportivo de Farim (2017-11-25): awarded 3-0, Farim dns
- decidido fora de campo — Lagartos de Bambadinca Os Balantas de Mansôa (2017-11-25): awarded 3-0, Balantas dns
- decidido fora de campo — Os Balantas de Mansôa Sporting de Bafatá (2017-12-16): awarded 3-0, Bafatá dns
- não jogado — FC Sonaco Lagartos de Bambadinca (2017-12-16): FC Sonaco dns
- não jogado — Sporting de Bafatá FC Sonaco (2017-12-20): FC Sonaco disqualified
- decidido fora de campo — FC Canchungo Sporting da Guiné-Bissau (2018-02-03): awarded 0-3; abandoned at 0-0 in 68' due to attack on referee
- decidido fora de campo — Sporting de Bafatá FC Cuntum (2018-02-03): awarded 0-3; originally 1-0, Bafatá fielded ineligible player
- decidido fora de campo — Sporting de Bafatá Os Balantas de Mansôa (2018-03-24): awarded 0-3; abandoned at 2-0 in 81'

### 2018/19

- ogol: 182 jogos casados (edição 135657 do ogol, 182 jogos)
- data diferente no ogol — FC Cuntum x Desportivo de Farim: RSSSF 2019-02-13, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Flamengo de Pefine x Atlético de Bissorã: RSSSF 2019-03-19, ogol 2019-03-23; fica a da RSSSF
- data diferente no ogol — Flamengo de Pefine x UDIB: RSSSF 2019-06-01, ogol 2019-06-10; fica a da RSSSF
- data diferente no ogol — Desportivo de Farim x Os Balantas de Mansôa: RSSSF 2019-06-01, ogol 2019-06-10; fica a da RSSSF
- data diferente no ogol — Sporting de Bafatá x Lagartos de Bambadinca: RSSSF 2019-06-01, ogol 2019-06-10; fica a da RSSSF
- data diferente no ogol — Portos de Bissau x Sporting da Guiné-Bissau: RSSSF 2019-06-02, ogol 2019-06-10; fica a da RSSSF
- data diferente no ogol — Nuno Tristão de Bula x Atlético de Bissorã: RSSSF 2019-06-02, ogol 2019-06-10; fica a da RSSSF
- data diferente no ogol — FC Pelundo x FC Cuntum: RSSSF 2019-06-02, ogol 2019-06-10; fica a da RSSSF
- data diferente no ogol — Benfica de Bissau x Desportivo de Gabú: RSSSF 2019-06-03, ogol 2019-06-10; fica a da RSSSF
- data diferente no ogol — Flamengo de Pefine x Os Balantas de Mansôa: RSSSF 2019-06-19, ogol 2019-06-15; fica a da RSSSF
- abandonado/suspenso, sem valer — Lagartos de Bambadinca Sporting de Bafatá (2019-02-23): abandoned at 1-0 in 72'; award of 0-5 revoked Apr 1
- decidido fora de campo — Lagartos de Bambadinca Sporting de Bafatá (2019-04-10): remaining 18'; at Mansôa; awarded 3-0, Bafatá dns; jogo repetido (o primeiro foi suspenso)

### 2019/20

- suspensa em 19/03/2020 depois de 13 das 26 rodadas e abandonada pela Covid-19 (a lista da RSSSF: "abandoned")
- não jogado — UDIB Sporting de Bafatá (2019-12-07): due to musical concert on the ground
- decidido fora de campo — FC Canchungo Nuno Tristão de Bula (2020-01-19): awarded 3-0; abandoned at 1-1 in 86' due to crowd trouble

### 2020/21

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Portos de Bissau x Sporting da Guiné-Bissau, 09/04/2021); fica o mando da RSSSF.
- ogol: 84 jogos casados (edição 156738 do ogol, 85 jogos)

### 2021/22

- A tabela conta 0-3 contra os dois clubes no jogo dado como derrota aos dois (Os Balantas de Mansôa x Massaf SC de Cacine, "awarded 0-3 against both"); o pacote o guarda sem placar (resultado especial "awd"), e por isso cada um dos dois fica com 3 gols contra a menos na soma dos jogos.
- ogol: 240 jogos casados (edição 175336 do ogol, 240 jogos)
- tabela publicada x jogos — gbis2022:54: Os Balantas de Mansôa tabela [30, 12, 8, 10, 26, 29] jogos [30, 12, 8, 10, 26, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gbis2022:54: Massaf SC de Cacine tabela [30, 10, 6, 14, 28, 37] jogos [30, 10, 6, 14, 28, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- decidido fora de campo — Sporting da Guiné-Bissau UDIB (2022-02-05): awarded 3-0; UDIB dns
- decidido fora de campo — FC Pelundo Os Arados de Nhacra (2022-02-05): awarded 3-0; Os Arados dns
- decidido fora de campo — FC Canchungo FC Sonaco (2022-02-05): awarded 3-0 Sonaco dns
- decidido fora de campo — Os Balantas de Mansôa Massaf SC de Cacine (2022-02-05): awarded 0-3 against both
- decidido fora de campo — Portos de Bissau Benfica de Bissau (2022-02-06): awarded 0-3; Portos dns
- decidido fora de campo — Massaf SC de Cacine Flamengo de Pefine (2022-04-10): awarded 0-3; police dns
- decidido fora de campo — Massaf SC de Cacine FC Pelundo (2022-05-08): awarded 0-3, Massaf dns
- decidido fora de campo — Massaf SC de Cacine Atlético de Bissorã (2022-06-11): awarded 3-0, Bissorã dns
- decidido fora de campo — Sporting de Bafatá Sporting da Guiné-Bissau (2022-06-11): awarded 3-0, Sporting GB dns

### 2022/23

- ogol: 240 jogos casados (edição 184213 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — FC Cuntum UDIB (2023-01-28): abandoned at 0-1 after 21' due to power cut
- decidido fora de campo — Sporting de Bafatá Massaf SC de Cacine (2023-02-25): awarded 0-3; originally 0-0, Sporting de Bafatá fielded ineligible player
- decidido fora de campo — Desportivo de Gabú Binar FC (2023-06-17): awarded 3-0, Binar dns
- decidido fora de campo — Flamengo de Pefine Benfica de Bissau (2023-06-17): awarded 3-0; originally 0-2, Benfica fielded ineligible player (Alanna Bangura)

### 2023/24

- decidido fora de campo — Binar FC FC Canchungo (2023-12-15): awarded 0-3; police dns; played in Bissau
- decidido fora de campo — Flamengo de Pefine FC Cuntum (2023-12-16): awarded 0-3; originally 2-1, Flamengo fielded ineligible player
- decidido fora de campo — Sporting da Guiné-Bissau Sporting de Bafatá (2024-05-31): awarded 3-0; not played due to colour clash jerseys

### 2024/25

- decidido fora de campo — Os Arados de Nhacra FC Sonaco (2024-12-08): awarded 3-0; at Mansôa, Sonaco dns
- decidido fora de campo — Háfia FC de Bafatá FC Sonaco (2025-05-03): awarded 3-0, Sonaco forfeited
- decidido fora de campo — Háfia FC de Bafatá FC Cuntum (2025-05-18): awarded 0-3; originally 1-0, Háfia fielded ineligible player

### 2025/26

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 3 jogos (Portos de Bissau x Sporting da Guiné-Bissau, Massaf SC de Cacine x Desportivo de Gabú e FC Cuntum x FC Canchungo); fica o mando da RSSSF.
- ogol: 238 jogos casados (edição 207880 do ogol, 241 jogos)
- data diferente no ogol — FC Cumura x Flamengo de Pefine: RSSSF 2026-07-23, ogol 2026-07-16; fica a da RSSSF
- data diferente no ogol — Os Balantas de Mansôa x FC Cuntum: RSSSF 2026-07-30, ogol 2026-07-25; fica a da RSSSF
- data diferente no ogol — Benfica de Bissau x Cupelum FC: RSSSF 2026-08-02, ogol 2026-07-25; fica a da RSSSF
- data diferente no ogol — FC Cumura x FC Canchungo: RSSSF 2026-08-02, ogol 2026-07-25; fica a da RSSSF
- data diferente no ogol — Massaf SC de Cacine x FC Pelundo: RSSSF 2026-07-31, ogol 2026-07-25; fica a da RSSSF
- data diferente no ogol — Os Arados de Nhacra x Tigres de Fronteira: RSSSF 2026-07-30, ogol 2026-07-25; fica a da RSSSF
- data diferente no ogol — Portos de Bissau x Desportivo de Gabú: RSSSF 2026-08-01, ogol 2026-07-25; fica a da RSSSF
- data diferente no ogol — Sporting da Guiné-Bissau x Flamengo de Pefine: RSSSF 2026-07-30, ogol 2026-07-25; fica a da RSSSF
- data diferente no ogol — UDIB x Háfia FC de Bafatá: RSSSF 2026-07-31, ogol 2026-07-25; fica a da RSSSF
- decidido fora de campo — Portos de Bissau Tigres de Fronteira (2026-01-31): awarded 3-0; Tigre did not have player licenses
- decidido fora de campo — Massaf SC de Cacine Tigres de Fronteira (2026-02-21): awarded 3-0; FC Tigre dns
- decidido fora de campo — FC Cumura Os Arados de Nhacra (2026-02-21): awarded 3-0; abandoned at 2-1 in 31' due to assault on the referee
- não jogado — Os Balantas de Mansôa Massaf SC de Cacine (2026-07-11): Massaf dns
- decidido fora de campo — Os Arados de Nhacra Tigres de Fronteira (2026-07-30): awarded 3-0, Tigre dns

