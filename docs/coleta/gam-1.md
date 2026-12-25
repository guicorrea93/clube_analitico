# Campeonato Gambiano (1ª divisão) — coleta de dados

Gerado por `python coleta/gam-1/importar.py`. Pacote em `data/coleta/gam-1/pacote/`.

**Edições:** 60, de 1965/66 a 2025/26, como a lista de campeões da RSSSF (`gambchamp.html`, "Championships (57; since independence only)"): 57 com campeão e 3 sem campeão (1988/89 e 1990/91, não terminadas; 2019/20, abandonada pela Covid-19 e anulada). Temporadas como a lista: duas metades de 1965/66 a 2003/04, ano civil de 2005 a 2014, duas metades de 2014/15 a 2019/20, 2021 (ano civil), 2021/22, 2023 (ano civil) e duas metades de 2023/24 a 2025/26. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A em todas):** a era colonial (1940 a 1964/65) fica de fora; 1988/89 e 1990/91 entram sem campeão, sem dados; 2019/20 entra sem campeão, com os 98 jogos e a tabela da interrupção; rótulos da lista (1994/95, 1995/96, 2000/01, 2001/02 e 2010, onde as páginas dizem 1995, 1996, 2001, 2002 e 2009/10); o play-off de acesso e rebaixamento contra a 2ª divisão (2021/22 a 2025/26) fica de fora; Gambia Ports Authority é um clube só (os 6 títulos); os anos com jogos parciais entram com os jogos conhecidos e a tabela da página (sem tabela final, a tabela parcial, com a data dela).

**Fora do pacote:** a era colonial, 1989/90 ("not held"), a 2026/27 (em andamento), a copa (GFA Cup, GFF Cup), a supercopa, a 2ª e a 3ª divisões, as ligas regionais e o play-off de acesso e rebaixamento.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1965/66 a 1993/94 só o campeão; 1994/95 e 2012 só a tabela; 1995/96 e 1996/97 só os participantes; de 1997/98 a 2002/03 e em 2006 parte dos jogos; a temporada inteira em 2003/04, 2005, 2007 e de 2008 em diante, com alguns jogos só com o vencedor até 2007); ogol (Campeonato da Gâmbia: os jogos dos anos recentes, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão, e as tabelas dos artigos de temporada de 2003/04 a 2009, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas; nomes genéricos com a cidade. Regras em `coleta/gam-1/clubes_gam.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); sem ela, a classificação incompleta da página. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp"; jogo sem resultado na página ("---", "ppd") fica de fora.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1965/66 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Augustinians | sem jogos (só o campeão) |
| 1966/67 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Augustinians | sem jogos (só o campeão) |
| 1967/68 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Adonis | sem jogos (só o campeão) |
| 1968/69 | 1 | 0 (0) | 0 | 0 | 0 / 0 | White Phantoms | sem jogos (só o campeão) |
| 1969/70 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1970/71 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1971/72 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Real de Banjul | sem jogos (só o campeão) |
| 1972/73 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Adonis | sem jogos (só o campeão) |
| 1973/74 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Real de Banjul | sem jogos (só o campeão) |
| 1974/75 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Real de Banjul | sem jogos (só o campeão) |
| 1975/76 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1976/77 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1977/78 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Real de Banjul | sem jogos (só o campeão) |
| 1978/79 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1979/80 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Starlight Banjul | sem jogos (só o campeão) |
| 1980/81 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1981/82 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1982/83 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Real de Banjul | sem jogos (só o campeão) |
| 1983/84 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Gambia Ports Authority | sem jogos (só o campeão) |
| 1984/85 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1985/86 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Gambia Ports Authority | sem jogos (só o campeão) |
| 1986/87 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Augustinians | sem jogos (só o campeão) |
| 1987/88 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1991/92 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só o campeão) |
| 1992/93 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Banjul Hawks | sem jogos (só o campeão) |
| 1993/94 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Real de Banjul | sem jogos (só o campeão) |
| 1994/95 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Wallidan | sem jogos (só a tabela final) |
| 1995/96 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Banjul Hawks | sem jogos (só o campeão e os participantes) |
| 1996/97 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Real de Banjul | sem jogos (só o campeão e os participantes) |
| 1997/98 | 10 | 6 (6) | 10 | 0 | 0 / 0 | Real de Banjul | jogos incompletos (só a rodada 10, um jogo adiado e um da rodada final) |
| 1998/99 | 10 | 46 (46) | 102 | 0 | 0 / 0 | Gambia Ports Authority | jogos incompletos (só as rodadas 1 a 9 e dois jogos de maio) |
| 1999/00 | 10 | 55 (55) | 79 | 0 | 0 / 0 | Real de Banjul | jogos incompletos (só os resultados que a página traz) |
| 2000/01 | 10 | 80 (80) | 117 | 0 | 0 / 0 | Wallidan | jogos incompletos (vários só com o vencedor ou sem resultado) |
| 2001/02 | 10 | 23 (23) | 43 | 0 | 0 / 0 | Wallidan | jogos incompletos (só os resultados que a página traz) |
| 2002/03 | 10 | 55 (55) | 109 | 0 | 0 / 0 | Gambia Armed Forces | jogos incompletos (só os resultados que a página traz) |
| 2003/04 | 10 | 90 (90) | 210 | 0 | 1 / 0 | Wallidan | pontos corridos |
| 2005 | 10 | 90 (90) | 143 | 0 | 1 / 0 | Wallidan | pontos corridos |
| 2006 | 10 | 81 (81) | 107 | 0 | 0 / 0 | Gambia Ports Authority | jogos incompletos (81 dos 90; alguns só com o vencedor) |
| 2007 | 10 | 90 (90) | 140 | 18 | 1 / 0 | Real de Banjul | pontos corridos |
| 2008 | 12 | 132 (132) | 186 | 99 | 1 / 0 | Wallidan | pontos corridos |
| 2009 | 12 | 132 (132) | 228 | 126 | 1 / 0 | Gambia Armed Forces | pontos corridos |
| 2010 | 12 | 132 (132) | 208 | 107 | 1 / 0 | Gambia Ports Authority | pontos corridos |
| 2011 | 12 | 132 (132) | 187 | 49 | 1 / 0 | Brikama United | pontos corridos |
| 2012 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Real de Banjul | sem jogos (só a tabela final) |
| 2013 | 12 | 132 (132) | 210 | 9 | 1 / 0 | Steve Biko | pontos corridos |
| 2014 | 12 | 132 (132) | 255 | 3 | 1 / 0 | Real de Banjul | pontos corridos |
| 2014/15 | 12 | 132 (132) | 219 | 0 | 1 / 0 | Gamtel | pontos corridos |
| 2015/16 | 12 | 132 (132) | 224 | 16 | 1 / 0 | Gambia Ports Authority | pontos corridos |
| 2016/17 | 12 | 132 (132) | 249 | 0 | 1 / 0 | Gambia Armed Forces | pontos corridos |
| 2017/18 | 12 | 133 (133) | 237 | 5 | 1 / 0 | Gamtel | pontos corridos |
| 2018/19 | 14 | 182 (182) | 269 | 5 | 1 / 0 | Brikama United | pontos corridos |
| 2019/20 | 14 | 98 (98) | 153 | 0 | 1 / 0 | — | temporada não terminada |
| 2021 | 14 | 182 (182) | 358 | 6 | 1 / 0 | Fortune de Farato | pontos corridos |
| 2021/22 | 16 | 245 (245) | 443 | 52 | 1 / 0 | Banjul Hawks | pontos corridos |
| 2023 | 16 | 240 (240) | 460 | 32 | 1 / 0 | Real de Banjul | pontos corridos |
| 2023/24 | 16 | 240 (240) | 462 | 0 | 1 / 0 | Real de Banjul | pontos corridos |
| 2024/25 | 16 | 240 (240) | 450 | 0 | 1 / 0 | Real de Banjul | pontos corridos |
| 2025/26 | 16 | 240 (240) | 456 | 0 | 1 / 0 | Medina United Academy | pontos corridos |

## Conferência e correções, edição a edição

### 1965/66

- a RSSSF só traz o campeão

### 1966/67

- a RSSSF só traz o campeão

### 1967/68

- a RSSSF só traz o campeão (Adonis, o antigo Arrance) e os 8 participantes, sem classificação: Real (o antigo Benson and Hedges), Young Lions, Wallidan, Black Stars, Freezens, Starlight, Mansa Musa e Adonis

### 1968/69

- a RSSSF só traz o campeão

### 1969/70

- a RSSSF só traz o campeão

### 1970/71

- a RSSSF só traz o campeão

### 1971/72

- a RSSSF só traz o campeão

### 1972/73

- a RSSSF só traz o campeão

### 1973/74

- a RSSSF só traz o campeão

### 1974/75

- a RSSSF só traz o campeão (Real, invicto) e os 11 participantes, sem classificação: Phantoms, Augustinians, Police, Kwame (Serekunda), Starlight, Adonis, Real, GPA, Wallidan, Eben e Benfica

### 1975/76

- a RSSSF só traz o campeão (Wallidan) e os 6 participantes, sem classificação: Police, Kwame, Starlight, Real, GPA e Wallidan (Benfica, Phantoms, Eben, Augustinians e Adonis caíram em 1974/75)

### 1976/77

- a RSSSF só traz o campeão

### 1977/78

- a RSSSF só traz o campeão

### 1978/79

- a RSSSF só traz o campeão (Wallidan) e mais dois participantes: Young Africans (promovido em 1978) e Real de Banjul (rebaixado no fim da temporada)

### 1979/80

- a RSSSF só traz o campeão

### 1980/81

- a RSSSF só traz o campeão

### 1981/82

- a RSSSF só traz o campeão

### 1982/83

- a RSSSF só traz o campeão

### 1983/84

- a RSSSF só traz o campeão

### 1984/85

- a RSSSF só traz o campeão

### 1985/86

- a RSSSF só traz o campeão

### 1986/87

- a RSSSF só traz o campeão

### 1987/88

- a RSSSF só traz o campeão

### 1988/89

- temporada não terminada ("not finished"; a página: "League not completed because of financial problems"); Starlight, Roots e Young Africans desistiram
- a RSSSF não traz tabela nem jogos

### 1990/91

- temporada não terminada ("not completed" na lista da RSSSF; a Wikipédia: "Not finished")
- a RSSSF não tem página da temporada: nenhum dado além da lista

### 1991/92

- a RSSSF só traz o campeão

### 1992/93

- a RSSSF só traz o campeão

### 1993/94

- a RSSSF só traz o campeão

### 1994/95

- a página ("Gambia 1995") só traz a tabela final, sem jogos; ela mesma avisa que os pontos de dois clubes não fecham ("Flamenins were given with 23, Hawks with 24 points"; as contas dão 24 e 25)

### 1995/96

- A classificação traz o campeão (Hawks) em 1º e os outros participantes na ordem da página, sem posição; os rebaixados (Flamenins e Saraba) pela marca "(relegated)" da página.
- a página ("Gambia 1996") só traz os participantes, com o campeão (Hawks) e os rebaixados

### 1996/97

- A classificação traz o campeão (Real de Banjul) em 1º e os outros participantes na ordem da página, sem posição; os rebaixados (Armed Forces e Augustinians) pela marca "(relegated)" da página.
- a página só traz os participantes, com o campeão (Real de Banjul) e os rebaixados

### 1997/98

- A classificação traz o campeão (Real) em 1º e os outros participantes na ordem da página, sem posição; os rebaixados pela nota da página (SITUACAO_FIXA). O jogo da rodada final "Mass Sosseh --- Wallidan" fica de fora (sem resultado).
- jogos incompletos (só a rodada 10, um jogo adiado e um da rodada final)
- a página só traz os participantes, um jogo adiado (16/04), a rodada 10 e um jogo da rodada final (03/06); o topo da tabela de 19/04 (Mass Sosseh 22 pontos, Real e Hawks) fica de fora; campeão: Real ("an appeal against that was rejected"); rebaixados: Flamenins e Saraba

### 1998/99

- A classificação é a tabela depois da 9ª rodada: as posições valem, os números (9 jogos) ficam na observação; os rebaixados pela nota da página (SITUACAO_FIXA). Sem vice: a página só diz "ahead of Wallidan and Real". Os jogos da 4ª rodada "[inferred]" (inferidos pela RSSSF) e o "Wallidan 3-0 Steve Biko [originally reported 1-4; awarded?]" entram como a página dá. Os jogos de 23/05 ("Wallidan - Ports Authority" e outros, sem resultado) ficam de fora.
- jogos incompletos (só as rodadas 1 a 9 e dois jogos de maio)
- "the source for Gambia disappeared during March 1999; since then only fragmented info is available": a classificação é a tabela depois da 9ª rodada (de 18; sem os gols de alguns jogos); no fim, "Ports Authority leads with 38 points ahead of Wallidan and Real" e "Championship finished; relegated: Mass Sosseh and NPE"
- tabela gamb99:16 fora da conferência: tabela depois da 9ª rodada (de 18): não é a final (é a classificação incompleta)
- tabela gamb99:100 fora da conferência: tabela depois da 9ª rodada (de 18), repetida: não é a final
- W.O./pontos para o visitante — Mass Sosseh Starlight Banjul (1998-12-30): lt; by 1 goal; data entre 30/12/1998 e 03/01/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Gambia Armed Forces Starlight Banjul (1999-01-13): bt; by 1 goal; data entre 13/01/1999 e 17/01/1999 (a página dá só o intervalo)

### 1999/00

- Classificação: o 1º ao 3º pelo topo da tabela final (Real 35, Hawks 34, Wallidan 30, com jogos, vitórias, empates e derrotas, sem os gols); do 4º ao 10º, as posições da tabela de 07/06 (os números dela ficam na observação). Os "Missing Matches (home/away unknown)" e as rodadas 7 e 9 trazem muitos jogos só com o vencedor ("bt"/"lt") ou só "drw"; os "Missing Matches" entram com o mando da página, que a própria página diz não saber.
- jogos incompletos (só os resultados que a página traz)
- a página só traz o topo da tabela final (Real 35 pontos, Hawks 34, Wallidan 30, sem os gols); do 4º ao 10º, a ordem da tabela de 07/06 (14 rodadas de 18); rebaixados: Flamenins e Armed Forces; os "Missing Matches (home/away unknown)" entram com o mando da página, que não é conhecido
- tabela gamb00:16 fora da conferência: tabela de 07/06 (14 rodadas de 18): não é a final (dá do 4º ao 10º da classificação)
- tabela gamb00:111 fora da conferência: tabela de 07/06 (14 rodadas de 18), repetida: não é a final
- W.O./pontos para o mandante — Banjul Hawks Gambia Armed Forces (s/d): bt
- W.O./pontos para o mandante — Gambia Ports Authority Africell (s/d): bt
- W.O./pontos para o visitante — Gambia Ports Authority Starlight Banjul (s/d): lt; all inferred
- W.O./pontos para o visitante — Bakau United Starlight Banjul (s/d): lt; all inferred
- W.O./pontos para o mandante — Banjul Hawks Flamenins (s/d): bt; all inferred
- W.O./pontos para o mandante — Banjul Hawks Wallidan (s/d): bt; all inferred
- W.O./pontos para o visitante — Gambia Armed Forces Africell (s/d): lt; all inferred
- W.O./pontos para o mandante — Steve Biko Gambia Armed Forces (s/d): bt; all inferred
- W.O./pontos para o mandante — Real de Banjul Africell (s/d): bt; all inferred
- W.O./pontos para o mandante — Gambia Ports Authority Bakau United (2000-02-28): bt
- W.O./pontos para o visitante — Steve Biko Banjul Hawks (s/d): lt
- W.O./pontos para o mandante — Gambia Ports Authority Gambia Armed Forces (s/d): bt
- W.O./pontos para o mandante — Wallidan Real de Banjul (s/d): bt; drw?
- W.O./pontos para o mandante — Bakau United Gambia Armed Forces (s/d): bt
- W.O./pontos para o mandante — Wallidan Africell (s/d): bt
- W.O./pontos para o visitante — Flamenins Steve Biko (s/d): lt

### 2000/01

- A classificação é a tabela final da página, sem os gols (jogos, vitórias, empates, derrotas e pontos). Os jogos com "---" ou "-" (sem resultado) ficam de fora; o SL Gunners x Gamtel da 3ª rodada é vitória dada ao Gamtel (CORRIGE).
- jogos incompletos (vários só com o vencedor ou sem resultado)
- a página ("Gambia 2001") traz a tabela final sem os gols
- corrigido — Starlight Banjul x Gamtel (2001-02-04): vitória dada ao Gamtel ("awarded to Gamtel as SL Gunners used ineligible player"), sem placar
- tabela gamb01:131 fora da conferência: tabela depois da 13ª rodada (de 18): não é a final
- W.O./pontos para o visitante — Starlight Banjul Gamtel (2001-02-04): awarded to Gamtel as SL Gunners used ineligible player
- W.O./pontos para o mandante — Steve Biko Africell (s/d): bt
- W.O./pontos para o mandante — Starlight Banjul Kaira Silo (s/d): bt
- W.O./pontos para o mandante — Real de Banjul Gamtel (s/d): bt
- W.O./pontos para o mandante — Wallidan Bakau United (s/d): bt
- W.O./pontos para o mandante — Banjul Hawks Gambia Ports Authority (s/d): bt
- W.O./pontos para o mandante — Banjul Hawks Bakau United (2001-02-25): bt
- W.O./pontos para o mandante — Wallidan Gamtel (2001-03-31): bt
- W.O./pontos para o mandante — Gambia Ports Authority Steve Biko (2001-04-04): bt
- W.O./pontos para o mandante — Banjul Hawks Africell (s/d): bt
- W.O./pontos para o visitante — Wallidan Gambia Ports Authority (s/d): lt
- W.O./pontos para o visitante — Africell Gamtel (s/d): lt
- W.O./pontos para o visitante — Kaira Silo Wallidan (2001-05-05): lt
- W.O./pontos para o visitante — Gambia Ports Authority Bakau United (2001-05-05): lt

### 2001/02

- Classificação: o 1º ao 3º (com jogos, vitórias, empates, derrotas e pontos) e o 8º ao 10º (só os jogos) pela tabela final da página; do 4º ao 7º, a ordem da tabela depois da 11ª rodada (Bakau United 17 pontos, GAMTEL 15, GPA 15, Steve Biko 13), que fica na observação.
- jogos incompletos (só os resultados que a página traz)
- a página ("Gambia 2002") só traz parte das rodadas; a tabela final só tem o 1º ao 3º (Wallidan, Real e Hawks, sem os gols) e o 8º ao 10º (Flamenins; Starlight e Latdior rebaixados); do 4º ao 7º, a ordem da tabela depois da 11ª rodada (só os pontos)

### 2002/03

- A classificação é a tabela da 14ª rodada (só os pontos, na observação); o vice (Sait Matty) e os rebaixados (GAMTEL e Flamemins) pelas notas da página (VICE_PAGINA, SITUACAO_FIXA): na tabela da 14ª rodada o GAMTEL estava em 8º, acima da linha do rebaixamento.
- jogos incompletos (só os resultados que a página traz)
- a página só traz parte dos jogos; a classificação é a tabela da 14ª rodada (01/05, de 18; só os pontos); "Champions: Armed Forces", Sait Matty vice ("runners-up"); rebaixados: GAMTEL e Flamemins
- tabela gamb03:146 fora da conferência: tabela calculada pela RSSSF com os jogos conhecidos ("based on known results"): não é a final

### 2003/04

- A linha do Starlight na tabela final ("18  2  5 10", que não soma 18) foi consertada para 11 derrotas, como a soma dos jogos da página e a tabela da Wikipédia (CONSERTA_TEXTO).

### 2005

- A tabela final ("w/o some goals") fecha com a soma dos jogos: os seis jogos só com o vencedor contam como vitória sem gols; o saldo real entre colchetes da página fica de fora.
- a tabela final não tem os gols de alguns jogos ("w/o some goals"; o saldo real entre colchetes); seis jogos só com o vencedor ("bt"/"lt")
- W.O./pontos para o visitante — Kaira Silo Real de Banjul (2005-04-17): lt
- W.O./pontos para o mandante — Gambia Ports Authority Bakau United (2005-04-24): bt
- W.O./pontos para o visitante — Kaira Silo Gambia Armed Forces (2005-06-18): lt
- W.O./pontos para o mandante — Gamtel Gambia Ports Authority (2005-06-25): bt
- W.O./pontos para o mandante — Real de Banjul Bakau United (2005-07-01): bt
- W.O./pontos para o visitante — Kaira Silo Steve Biko (2005-07-03): lt

### 2006

- A tabela da página fecha com a soma dos 81 jogos conhecidos (é a tabela deles, não a final completa); é a classificação, com o GPA campeão.
- jogos incompletos (81 dos 90; alguns só com o vencedor)
- a tabela da página ("Table (w/o some goals)") é a dos jogos conhecidos, com 15 a 18 jogos por clube (o GPA campeão com 17); os outros jogos aparecem sem resultado ("---") ou nem aparecem
- W.O./pontos para o mandante — Bakau United Wallidan (2006-02-15): bt
- W.O./pontos para o mandante — Interior de Serrekunda Samger (2006-02-15): bt
- W.O./pontos para o mandante — Gamtel Real de Banjul (2006-02-15): bt
- W.O./pontos para o visitante — Gambia Armed Forces Steve Biko (2006-02-16): lt
- W.O./pontos para o visitante — Samger Gambia Ports Authority (2006-02-18): lt
- W.O./pontos para o visitante — Interior de Serrekunda Bakau United (2006-02-19): lt
- W.O./pontos para o mandante — Gamtel Samger (2006-03-25): bt
- W.O./pontos para o mandante — Gambia Ports Authority Interior de Serrekunda (2006-03-25): bt
- W.O./pontos para o mandante — Steve Biko Gambia Armed Forces (s/d): bt

### 2007

- A tabela final fecha com a soma dos jogos depois do CORRIGE do Real x Wallidan da 16ª rodada (vitória dada ao Real, sem os gols); os nove jogos só com o vencedor ("bt"/"lt", alguns "by 1 goal?") contam sem gols, como a tabela ("missing goals from 12 matches").
- a tabela final não tem os gols de 12 jogos ("missing goals from 12 matches"); Sea View e Steve Biko, 9º e 10º, ficaram na 1ª divisão ("on Feb 9, 2008, it was decided to extend the top level to 12 clubs")
- corrigido — Real de Banjul x Wallidan (2007-06-09): vitória dada ao Real de Banjul ("awarded to Real; originally 1-1"); a tabela final conta a vitória sem os gols
- tabela gamb07:162 fora da conferência: tabela depois da 11ª rodada (de 18): não é a final
- W.O./pontos para o visitante — Sea View Wallidan (2007-05-31): lt; by 1 goal?
- W.O./pontos para o visitante — Steve Biko Wallidan (2007-06-03): lt; by 1 goal?
- W.O./pontos para o mandante — Real de Banjul Banjul Hawks (2007-06-03): bt; by 1 goal?
- W.O./pontos para o visitante — Sea View Gamtel (2007-06-03): lt; by 1 goal?
- W.O./pontos para o visitante — Sea View Bakau United (2007-06-07): lt; by 2 goals?
- W.O./pontos para o mandante — Steve Biko Real de Banjul (2007-06-07): bt; by 1 goal?
- W.O./pontos para o mandante — Gamtel Gambia Armed Forces (2007-06-09): bt; by 1 goal
- W.O./pontos para o mandante — Real de Banjul Wallidan (2007-06-09): awarded to Real; originally 1-1
- W.O./pontos para o visitante — Bakau United Africell (2007-06-10): lt; by 2 goals?

### 2008

- sem ocorrências

### 2009

- O Sait Matty virou Africell em 08/04/2009 ("on Apr 8 Africell-Sait Matty FC changed name to Africell FC"): os jogos com os dois nomes são do mesmo clube (o Africell da tabela final).

### 2010

- decidido fora de campo — Wallidan Interior de Serrekunda (2010-05-13): awarded 0-2, both teams appeared in blue jerseys but Interior had the right to choose; Wallidan have appealed the decision

### 2011

- sem ocorrências

### 2012

- a página só traz a tabela final da 1ª divisão, sem jogos

### 2013

- sem ocorrências

### 2014

- decidido fora de campo — Wallidan Bakau United (2014-01-19): awarded 2-0; originally 0-1, Bakau United fielded ineligible player
- decidido fora de campo — Real de Banjul Brikama United (2014-02-11): awarded 0-2; originally 3-0, Real fielded ineligible player
- decidido fora de campo — Samger Steve Biko (2014-03-18): awarded 0-2, Samger dns
- decidido fora de campo — Bakau United Real de Banjul (2014-03-20): awarded 2-0, originally 0-2, Real fielded ineligible player
- decidido fora de campo — Steve Biko Gamtel (2014-04-09): awarded 0-2; abandoned at 0-0 in 65', Biko player attacked referee
- decidido fora de campo — Brikama United Steve Biko (2014-06-18): awarded 0-2; abandoned at 1-0 in 85' due to pitch invasion

### 2014/15

- sem ocorrências

### 2015/16

- sem ocorrências

### 2016/17

- Samger 0-1 GPA: a página anota "possibly later awarded to Samger"; fica o 0-1, que fecha com a tabela final.

### 2017/18

- Bombada x Brikama United: abandonado em 25/11/2017 com 0-2 e repetido em 15/02/2018 (1-2, "[replay]"); o ogol põe o 1-2 da repetição na data do abandonado.
- ogol: 132 jogos casados (edição 125151 do ogol, 132 jogos)
- data diferente no ogol — Marimoo x Gambia Armed Forces: RSSSF 2017-12-13, ogol 2017-12-09; fica a da RSSSF
- data diferente no ogol — Marimoo x Steve Biko: RSSSF 2018-01-10, ogol 2018-01-06; fica a da RSSSF
- data diferente no ogol — Gambia Armed Forces x Brikama United: RSSSF 2018-02-03, ogol 2018-01-30; fica a da RSSSF
- data diferente no ogol — Tallinding United x Bombada: RSSSF 2018-02-04, ogol 2018-01-30; fica a da RSSSF
- data diferente no ogol — Steve Biko x Gamtel: RSSSF 2018-02-04, ogol 2018-01-30; fica a da RSSSF
- data diferente no ogol — Bombada x Brikama United: RSSSF 2018-02-15, ogol 2017-11-25; fica a da RSSSF
- data diferente no ogol — Gamtel x Tallinding United: RSSSF 2018-02-11, ogol 2017-12-16; fica a da RSSSF
- data diferente no ogol — Banjul Hawks x Gambia Armed Forces: RSSSF 2018-02-17, ogol 2017-12-16; fica a da RSSSF
- data diferente no ogol — Bombada x Gambia Armed Forces: RSSSF 2018-02-28, ogol 2018-02-07; fica a da RSSSF
- decidido fora de campo — Brikama United Fortune de Farato (2017-11-19): awarded 0-2 to Fortune; originally 1-1
- abandonado/suspenso, sem valer — Bombada Brikama United (2017-11-25): abandoned at 0-2 after 65' due to poor visibility; Bombada were left with 10 players after receiving a red card; the GFF ruled the match should be replayed

### 2018/19

- ogol: 182 jogos casados (edição 135655 do ogol, 182 jogos)
- data diferente no ogol — Gambia Armed Forces x Tallinding United: RSSSF 2019-04-16, ogol 2019-04-20; fica a da RSSSF
- data diferente no ogol — Real de Banjul x Brikama United: RSSSF 2019-05-26, ogol 2019-05-22; fica a da RSSSF
- data diferente no ogol — PSV Wellingara x Bakau Katchikally Milan: RSSSF 2019-05-26, ogol 2019-05-22; fica a da RSSSF
- data diferente no ogol — Gambia Armed Forces x PSV Wellingara: RSSSF 2019-01-05, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Banjul Hawks x Gamtel: RSSSF 2019-01-05, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Wallidan x Gamtel: RSSSF 2019-01-08, ogol 2018-12-01; fica a da RSSSF
- data diferente no ogol — Marimoo x Gambia Armed Forces: RSSSF 2019-01-08, ogol 2018-12-01; fica a da RSSSF
- data diferente no ogol — Tallinding United x Banjul Hawks: RSSSF 2019-04-26, ogol 2019-03-12; fica a da RSSSF
- data diferente no ogol — Gambia Armed Forces x Banjul United: RSSSF 2019-05-29, ogol 2019-05-16; fica a da RSSSF

### 2019/20

- temporada abandonada pela Covid-19 ("abandoned on May 21 due to Covid-19; season declared null and void")

### 2021

- ogol: 182 jogos casados (edição 150134 do ogol, 182 jogos)
- decidido fora de campo — Marimoo Gambia Armed Forces (2021-01-16): awarded 3-0, originally 0-2

### 2021/22

- O play-off de acesso e rebaixamento (o 14º, GAMTEL, com clubes da 2ª divisão) fica de fora (decisão do Guilherme); o GAMTEL ganhou e ficou ("all remain at former level").
- O ogol tem "Steve Biko 1-0 Gambia Ports Auth" em 02/02/2022, que não casa: a RSSSF dá "Gambia Ports Authority 0-1 Steve Biko" em 25/01 (o mesmo jogo com o mando trocado e outra data); fica a RSSSF.
- O ogol chama o Elite United de "Sporting Real FC" (os 19 jogos batem em data e placar).
- ogol: 239 jogos casados (edição 162597 do ogol, 240 jogos)
- placar diferente no ogol — Steve Biko x Samger (2022-01-30): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- abandonado/suspenso, sem valer — Brikama United Gambia Armed Forces (2022-01-25): abandoned at 0-0 in 30' due to light failure
- abandonado/suspenso, sem valer — Gambia Ports Authority Gamtel (2022-02-07): abandoned at 0-0 at half-time due to power cut
- decidido fora de campo — Real de Banjul Gambia Ports Authority (2022-03-27): awarded 2-0; originally 0-0, GPA used ineligible player
- abandonado/suspenso, sem valer — Steve Biko Banjul United (2022-04-15): abandoned at 0-0 in 64' due to power cut
- abandonado/suspenso, sem valer — Steve Biko Falcons de Abuko (2022-05-20): abandoned at 1-0 in 86' due to power cut
- decidido fora de campo — Gamtel Team Rhino (2022-06-14): awarded 0-2; originally 2-0
- abandonado/suspenso, sem valer — Gambia Ports Authority Team Rhino (2022-07-21): abandoned at 0-0 in 66' due to power cut

### 2023

- O play-off de acesso e rebaixamento fica de fora; o GAMTEL, 14º, perdeu e caiu ("Bombada promoted, GAMTEL relegated": SITUACAO_FIXA).
- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Brikama United x Greater Tomorrow, 1-1 em 24/04); fica o mando da RSSSF.
- O ogol põe sete jogos da rodada de 23 e 24/05 em 24 a 26/04, e o Waa Banjul x Marimoo de 26/04 em 24/05: casados pelo par de clubes e pelo placar (3º passo do outras_fontes); ficam as datas da RSSSF. Os dois placares diferentes no ogol (Fortune x Samger, Greater Tomorrow x Hawks) não mudam nada: a tabela da RSSSF fecha com os placares dela.
- ogol: 239 jogos casados (edição 174009 do ogol, 240 jogos)
- placar diferente no ogol — Fortune de Farato x Samger (2023-04-18): RSSSF 2-1, ogol 0-1; fica o da RSSSF
- data diferente no ogol — Gamtel x Banjul United: RSSSF 2023-06-08, ogol 2023-06-04; fica a da RSSSF
- placar diferente no ogol — Greater Tomorrow x Banjul Hawks (2023-06-24): RSSSF 2-1, ogol 1-1; fica o da RSSSF
- data diferente no ogol — Greater Tomorrow x Banjul Hawks: RSSSF 2023-06-24, ogol 2023-06-17; fica a da RSSSF
- data diferente no ogol — Wallidan x Banjul Hawks: RSSSF 2023-05-23, ogol 2023-04-24; fica a da RSSSF
- data diferente no ogol — Greater Tomorrow x Banjul United: RSSSF 2023-05-23, ogol 2023-04-24; fica a da RSSSF
- data diferente no ogol — PSV Wellingara x Brikama United: RSSSF 2023-05-23, ogol 2023-04-24; fica a da RSSSF
- data diferente no ogol — Real de Banjul x Team Rhino: RSSSF 2023-05-24, ogol 2023-04-24; fica a da RSSSF
- data diferente no ogol — Samger x Falcons de Abuko: RSSSF 2023-05-23, ogol 2023-04-25; fica a da RSSSF
- data diferente no ogol — Fortune de Farato x Waa Banjul: RSSSF 2023-05-24, ogol 2023-04-26; fica a da RSSSF
- data diferente no ogol — Marimoo x Gambia Armed Forces: RSSSF 2023-05-24, ogol 2023-04-26; fica a da RSSSF
- data diferente no ogol — Waa Banjul x Marimoo: RSSSF 2023-04-26, ogol 2023-05-24; fica a da RSSSF
- decidido fora de campo — Wallidan Gamtel (2023-01-11): awarded 0-2; originally 1-1, Wallidan fielded ineligible player

### 2023/24

- O play-off de acesso e rebaixamento fica de fora; o Wallidan, 14º, perdeu e caiu ("Wallidan relegated": SITUACAO_FIXA).
- Dois placares diferentes no ogol (Steve Biko x Marimoo, 0-0 na RSSSF e 0-4 no ogol; BST Galaxy x Bombada, 1-0 e 1-1): fica a RSSSF, que fecha com a tabela.
- ogol: 240 jogos casados (edição 181381 do ogol, 240 jogos)
- placar diferente no ogol — Steve Biko x Marimoo (2024-02-16): RSSSF 0-0, ogol 0-4; fica o da RSSSF
- placar diferente no ogol — BST Galaxy x Bombada (2024-05-09): RSSSF 1-0, ogol 1-1; fica o da RSSSF

### 2024/25

- O play-off de acesso e rebaixamento fica de fora; o Gambia Armed Forces, 14º, perdeu e caiu ("Gambia Armed Forces relegated": SITUACAO_FIXA).
- ogol: 240 jogos casados (edição 193273 do ogol, 240 jogos)
- data diferente no ogol — Fortune de Farato x Steve Biko: RSSSF 2025-06-03, ogol 2025-05-09; fica a da RSSSF
- data diferente no ogol — Greater Tomorrow x Team Rhino: RSSSF 2025-06-10, ogol 2025-05-09; fica a da RSSSF
- data diferente no ogol — Fortune de Farato x Banjul United: RSSSF 2025-07-11, ogol 2025-06-25; fica a da RSSSF
- decidido fora de campo — Team Rhino BST Galaxy (2024-12-13): awarded 3-0; originally 1-3, Galaxy used ineligible player
- decidido fora de campo — Fortune de Farato Team Rhino (2025-01-06): awarded 0-3; originally 1-0, Fortune used ineligible player

### 2025/26

- O Today Makes Tomorrow, 14º, foi para o play-off de rebaixamento ("Relegation Playoff"), que a página não traz: fica sem situação.
- O ogol põe três jogos de 05/02/2026 em 05/01: casados pelo par de clubes e pelo placar; ficam as datas da RSSSF. BST Galaxy x Bombada (22/06): RSSSF 4-1, ogol 0-0; fica a RSSSF, que fecha com a tabela.
- ogol: 240 jogos casados (edição 211298 do ogol, 240 jogos)
- placar diferente no ogol — BST Galaxy x Bombada (2026-06-22): RSSSF 4-1, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Fortune de Farato x Bombada: RSSSF 2026-02-05, ogol 2026-01-05; fica a da RSSSF
- data diferente no ogol — Real de Banjul x Gambian Dutch Lions: RSSSF 2026-02-05, ogol 2026-01-05; fica a da RSSSF
- data diferente no ogol — Medina United Academy x Samger: RSSSF 2026-02-05, ogol 2026-01-05; fica a da RSSSF

