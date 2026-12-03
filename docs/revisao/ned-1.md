# Revisão: Campeonato Holandês (`ned-1`)

Revisão de 03/12/2026 (4ª rodada, grupo EUA). Pacote, banco e site iguais (o `dados/ned-1.js` do site é idêntico ao local).

**Resumo.** Os 138 campeões batem com a Wikipédia en e o voetbalarchieven.nl, menos quatro títulos antigos que as fontes
contam de jeitos diferentes (1888/89, 1889/90, 1892/93 e 1896/97: decisão do Guilherme). Em 15 temporadas inteiras da
Eredivisie (4.152 jogos), todos os placares batem com o transfermarkt. Achados: 1 alto (os títulos antigos), 1 médio
(datas) e 5 baixos (datas sem terceira fonte, nomes de artilheiros, 1957/58, pódio sem campeão, escudos).

## A. Edições e títulos

- **Conferido:** campeão das 138 edições contra a lista da Wikipédia en (List of Dutch football champions, que cita o
  voetbalarchieven.nl) e a lista do voetbalarchieven.nl; títulos do Pódio por clube (Ajax 36, PSV 27, Feyenoord 16, HVV 10).
- **Resultado:** 134 iguais. Ficam para decidir 1888/89 (Concordia), 1889/90 (HFC), 1892/93 (HFC) e 1896/97 (RAP): a
  RSSSF, base da coleta, não dá campeão; a Wikipédia en e o voetbalarchieven dão (**NED1-001**, alto). A mesma fonte chama
  de "officieus" todos os títulos até 1897, e o pacote já conta 1890/91 a 1895/96, menos 1892/93.
- Edições sem campeão mostram vice e um "1º" dourado no pódio (2019/20 com o Ajax; vices do HVV em 1892/93 e 1896/97)
  (**NED1-002**, baixo).
- 1914/15 e 1939/40 (não oficiais na época, contados hoje): certos, como na Wikipédia en e no voetbalarchieven.
- Fontes: https://en.wikipedia.org/wiki/List_of_Dutch_football_champions ;
  https://www.voetbalarchieven.nl/overzichten/overzicht-kampioenen/ ; https://www.knvb.nl/competities/eredivisie/historie

## B. Classificação

- **Conferido:** as 15 temporadas do bloco C (todos os placares iguais ao transfermarkt, então a tabela calculada também);
  era antiga: fase final de 1922/23, 1923/24, 1930/31, 1948/49 e 1954/55 contra os jogos da Wikipédia en (74 jogos iguais;
  mesma linhagem da RSSSF); punição de 1922/23 (Willem II -2) confirmada na Wikipédia en; rebaixados das 70 temporadas da
  Eredivisie (lista no SCRATCH/EUA/rebaixados.txt), com 1991/92 conferida na Wikipédia nl.
- **Resultado:** ok. Exceção: 1957/58, o GVAV perdeu o desempate do rebaixamento e está em 16º, acima do Elinkwijk; a
  nota da coleta diz "DOS e Ajax empatados", mas foram DOS e SC Enschede (**NED1-006**, baixo).
- Fusões (GVAV x Groningen, SC Enschede x Twente, Rapid JC x Roda JC, Alkmaar '54 x AZ, BVV x Den Bosch): separadas, como
  pede a regra do plano (fusão = clube novo); o transfermarkt junta alguns (GVAV aparece como "fc-groningen"). Sem achado.
- **Avisos do painel:** nenhum para o `ned-1`.

## C. Jogos

- **Amostra:** 15 temporadas inteiras contra o transfermarkt (gesamtspielplan NL1): 1956/57, 1963/64, 1965/66, 1969/70,
  1975/76, 1979/80, 1984/85, 1988/89, 1993/94, 1997/98, 2001/02, 2004/05, 2013/14, 2022/23 e 2025/26 (4.152 jogos; pelo
  menos 300 por década desde os anos 1950).
- **Placar:** 4.151 iguais; o único diferente (SVV 1-3 Telstar, 1969/70) é erro do transfermarkt (as tabelas fecham com 1-3).
- **Datas:** dois erros (PSV x Telstar de 1969/70 com as datas trocadas; PEC Zwolle com 2 jogos em 13/02/1980)
  (**NED1-003**, médio). Em 1975/76, 1979/80, 1984/85 e 1993/94, de 56 a 120 jogos com 1 dia de diferença (sábado x
  domingo), linhagem contra linhagem, sem terceira fonte (**NED1-004**, baixo).
- **Varredura:** só o PEC Zwolle de 1980; "na classificação sem jogar" em 1890/91-1899/00 e 1914/15 é esperado (edições sem jogos).
- **Era antiga:** jogos sem data, como diz a ficha; os que existem batem com a Wikipédia en (mesma linhagem). Não achei fonte
  independente com os jogos (o voetbalarchieven carrega as temporadas por JavaScript).

## D. Gols e artilheiros

- **Conferido:** artilheiro de 69 temporadas da Eredivisie contra a Wikipédia en (coluna Top scorer).
- **Resultado:** gols iguais em todas (1991/92: a en diz 22, a nl confirma os 24 do banco). Nomes: só o sobrenome da
  RSSSF e grafias como "Cruĳff", "Van Nistelrooĳ", "Jøorgensen" (**NED1-005**, baixo).

## E. Clubes e escudos

- **Conferido:** os 93 clubes (nomes, país Holanda/UEFA, bandeira) e a folha de contato de todos os escudos
  (SCRATCH/EUA/folha_ned-1_1.png e _2.png).
- **Resultado:** nenhum nome igual a clube de outro país (há parecidos com nome distinto: "Ajax de Willemstad", "Sparta",
  "Go Ahead"). 34 clubes sem escudo, quase todos da era antiga (**NED1-007**, baixo). GVAV, Alkmaar '54 e Rapid JC com o
  escudo do sucessor: já está no CL4-033.

## F. Painel

- **Telas no site:** Pódio por clube, 1892/93 (Classificação) e 2019/20 (Resumo). Sem erro de tela; o problema é o pódio
  de edição sem campeão (NED1-002). Celular: pendência já conhecida (não refeita).

## Perguntas ao Guilherme

- **NED-A (NED1-001):** contar como títulos 1892/93 (HFC) e 1896/97 (RAP), e talvez 1888/89 (Concordia) e 1889/90 (HFC),
  como a Wikipédia en e o voetbalarchieven? Recomendação no SCRATCH/decisoes_EUA.md.
