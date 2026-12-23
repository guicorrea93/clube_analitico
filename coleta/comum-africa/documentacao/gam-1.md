# Campeonato Gambiano (`gam-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/gam-1/pacote/`, do código `coleta/gam-1/` e do relatório `docs/coleta/gam-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 60, de 1965/66 a 2025/26; 32 sem jogos.
- **Jogos:** 3604 (3526 com placar); **gols:** 6314; **gols com autor:** 527 (8%); **cartões:** 0.
- **Clubes:** 43; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 58 edições; **tabelas publicadas guardadas para conferência:** 304 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional da Gâmbia (GFA League First Division, GFF League First Division) de 1965/66 a 2025/26, como a lista de campeões da RSSSF: 57 campeões e 1988/89, 1990/91 e 2019/20 sem campeão. A era colonial (1940 a 1964/65) e 1989/90 (não disputado) ficam de fora. De 1965/66 a 1993/94 só o campeão; jogos de 1997/98 em diante (incompletos até 2002/03 e em 2006).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Gâmbia (gam-1): de 1965/66 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (GFA League First Division, GFF League
First Division), como a lista da RSSSF (tablesg/gambchamp.html, "Championships (57; since independence only)"): 60
edições, 57 com campeão e 3 sem campeão (1988/89 e 1990/91, não terminadas; 2019/20, abandonada pela Covid-19 e anulada).
Decisões do Guilherme (23/12, opção A em todas):
- a era colonial (1940 a 1964/65, 13 títulos entre colchetes na lista) fica de fora; começa em 1965/66;
- 1988/89 ("not finished") e 1990/91 ("not completed") entram sem campeão, sem tabela nem jogos; 1989/90 ("not held")
  fica de fora;
- 2019/20 entra sem campeão, com os 98 jogos e a "Table at abandonment";
- rótulos da lista gambchamp: 1994/95, 1995/96, 2000/01, 2001/02 e 2010 (as páginas dizem 1995, 1996, 2001, 2002 e
  2009/10);
- o play-off de acesso e rebaixamento contra a 2ª divisão (2021/22 a 2025/26) fica de fora;
- Gambia Ports Authority é um clube só, com os 6 títulos (o de antes de 1988/89 e o refeito do Falcons FC em 1996);
- os anos com jogos parciais (1997/98 a 2002/03 e 2005 a 2007; na coleta, 2005 e 2007 vieram com os 90 jogos, alguns
  só com o vencedor, e só 2006 ficou incompleto) entram com os jogos conhecidos ("bt"/"lt" como vitória
  sem placar), como "jogos incompletos", e a tabela da página como classificação; sem tabela final, a tabela parcial
  (com a data dela).
Ficam de fora as copas, a supercopa, a 2ª e a 3ª divisões, as ligas regionais e a 2026/27 (em andamento).

Temporadas (como a lista da RSSSF): duas metades de 1965/66 a 2003/04; ano civil de 2005 a 2014; duas metades de 2014/15
a 2019/20; 2021 (ano civil), 2021/22, 2023 (ano civil) e duas metades de 2023/24 a 2025/26. 2014 e 2014/15, 2021 e
2021/22, 2023 e 2023/24 são temporadas diferentes.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (gamb95 ... gamb99, gamb00 ... gamb09, gamb3-2010,
gamb2011 ... gamb2026). De 1965/66 a 1993/94 a lista só dá o campeão (as poucas páginas desses anos trazem participantes,
a copa ou a 2ª divisão). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª
divisão ("GFA League Division I", "GFA League First Division 2014"); linha final None: a copa ou outra competição
(FIM_PADRAO, FIM_SEMPRE). O ogol ("Campeonato da Gâmbia") só tem jogos nos anos recentes: 2ª fonte (data e placar),
casado em outras_fontes.
```

**Edições:** 60, de 1965/66 a 2025/26, como a lista de campeões da RSSSF (`gambchamp.html`, "Championships (57; since independence only)"): 57 com campeão e 3 sem campeão (1988/89 e 1990/91, não terminadas; 2019/20, abandonada pela Covid-19 e anulada). Temporadas como a lista: duas metades de 1965/66 a 2003/04, ano civil de 2005 a 2014, duas metades de 2014/15 a 2019/20, 2021 (ano civil), 2021/22, 2023 (ano civil) e duas metades de 2023/24 a 2025/26. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1965/66 a 1993/94 só o campeão; 1994/95 e 2012 só a tabela; 1995/96 e 1996/97 só os participantes; de 1997/98 a 2002/03 e em 2006 parte dos jogos; a temporada inteira em 2003/04, 2005, 2007 e de 2008 em diante, com alguns jogos só com o vencedor até 2007); ogol (Campeonato da Gâmbia: os jogos dos anos recentes, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão, e as tabelas dos artigos de temporada de 2003/04 a 2009, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas; nomes genéricos com a cidade. Regras em `coleta/gam-1/clubes_gam.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); sem ela, a classificação incompleta da página. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp"; jogo sem resultado na página ("---", "ppd") fica de fora.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (39): 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2006, 2012.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 107 | 58% | 0% | 84% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 773 | 98% | 0% | 100% | 0% | 0% | 0% | 19% | 0.0 |
| 2010s | 11 | 1337 | 100% | 0% | 100% | 0% | 0% | 0% | 9% | 0.0 |
| 2020s | 6 | 1387 | 100% | 0% | 100% | 0% | 0% | 0% | 3% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1965/66 a 1987/88: 1 clubes
- 1988/89 a 1990/91: 0 clubes
- 1991/92 a 1993/94: 1 clubes
- 1994/95 a 2007: 10 clubes
- 2008 a 2017/18: 12 clubes
- 2018/19 a 2021: 14 clubes
- 2021/22 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1965/66 a 2025/26: 3

**Nome oficial:**

- 1965/66 a 2017/18: GFA League First Division
- 2018/19 a 2025/26: GFF League First Division

**Formato** (fases na ordem, do edicoes.csv):

- 1965/66 a 1987/88: sem jogos (só o campeão)
- 1988/89 a 1990/91: temporada não terminada
- 1991/92 a 1993/94: sem jogos (só o campeão)
- 1994/95: sem jogos (só a tabela final)
- 1995/96 a 1996/97: sem jogos (só o campeão e os participantes)
- 1997/98: jogos incompletos (só a rodada 10, um jogo adiado e um da rodada final)
- 1998/99: jogos incompletos (só as rodadas 1 a 9 e dois jogos de maio)
- 1999/00: jogos incompletos (só os resultados que a página traz)
- 2000/01: jogos incompletos (vários só com o vencedor ou sem resultado)
- 2001/02 a 2002/03: jogos incompletos (só os resultados que a página traz)
- 2003/04 a 2005: pontos corridos
- 2006: jogos incompletos (81 dos 90; alguns só com o vencedor)
- 2007 a 2011: pontos corridos
- 2012: sem jogos (só a tabela final)
- 2013 a 2018/19: pontos corridos
- 2019/20: temporada não terminada
- 2021 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 32 edições
- lista de campeões da RSSSF: 26 edições

**Observações das edições:**

- 1965/66: a RSSSF só traz o campeão
- 1966/67: a RSSSF só traz o campeão
- 1967/68: a RSSSF só traz o campeão (Adonis, o antigo Arrance) e os 8 participantes, sem classificação: Real (o antigo Benson and Hedges), Young Lions, Wallidan, Black Stars, Freezens, Starlight, Mansa Musa e Adonis
- 1968/69: a RSSSF só traz o campeão
- 1969/70: a RSSSF só traz o campeão
- 1970/71: a RSSSF só traz o campeão
- 1971/72: a RSSSF só traz o campeão
- 1972/73: a RSSSF só traz o campeão
- 1973/74: a RSSSF só traz o campeão
- 1974/75: a RSSSF só traz o campeão (Real, invicto) e os 11 participantes, sem classificação: Phantoms, Augustinians, Police, Kwame (Serekunda), Starlight, Adonis, Real, GPA, Wallidan, Eben e Benfica
- 1975/76: a RSSSF só traz o campeão (Wallidan) e os 6 participantes, sem classificação: Police, Kwame, Starlight, Real, GPA e Wallidan (Benfica, Phantoms, Eben, Augustinians e Adonis caíram em 1974/75)
- 1976/77: a RSSSF só traz o campeão
- 1977/78: a RSSSF só traz o campeão
- 1978/79: a RSSSF só traz o campeão (Wallidan) e mais dois participantes: Young Africans (promovido em 1978) e Real de Banjul (rebaixado no fim da temporada)
- 1979/80: a RSSSF só traz o campeão
- 1980/81: a RSSSF só traz o campeão
- 1981/82: a RSSSF só traz o campeão
- 1982/83: a RSSSF só traz o campeão
- 1983/84: a RSSSF só traz o campeão
- 1984/85: a RSSSF só traz o campeão
- 1985/86: a RSSSF só traz o campeão
- 1986/87: a RSSSF só traz o campeão
- 1987/88: a RSSSF só traz o campeão
- 1988/89: temporada não terminada ("not finished"; a página: "League not completed because of financial problems"); Starlight, Roots e Young Africans desistiram; a RSSSF não traz tabela nem jogos
- 1990/91: temporada não terminada ("not completed" na lista da RSSSF; a Wikipédia: "Not finished"); a RSSSF não tem página da temporada: nenhum dado além da lista
- 1991/92: a RSSSF só traz o campeão
- 1992/93: a RSSSF só traz o campeão
- 1993/94: a RSSSF só traz o campeão
- 1994/95: a página ("Gambia 1995") só traz a tabela final, sem jogos; ela mesma avisa que os pontos de dois clubes não fecham ("Flamenins were given with 23, Hawks with 24 points"; as contas dão 24 e 25)
- 1995/96: a página ("Gambia 1996") só traz os participantes, com o campeão (Hawks) e os rebaixados
- 1996/97: a página só traz os participantes, com o campeão (Real de Banjul) e os rebaixados
- 1997/98: a página só traz os participantes, um jogo adiado (16/04), a rodada 10 e um jogo da rodada final (03/06); o topo da tabela de 19/04 (Mass Sosseh 22 pontos, Real e Hawks) fica de fora; campeão: Real ("an appeal against that was rejected"); rebaixados: Flamenins e Saraba
- 1998/99: "the source for Gambia disappeared during March 1999; since then only fragmented info is available": a classificação é a tabela depois da 9ª rodada (de 18; sem os gols de alguns jogos); no fim, "Ports Authority leads with 38 points ahead of Wallidan and Real" e "Championship finished; relegated: Mass Sosseh and NPE"
- 1999/00: a página só traz o topo da tabela final (Real 35 pontos, Hawks 34, Wallidan 30, sem os gols); do 4º ao 10º, a ordem da tabela de 07/06 (14 rodadas de 18); rebaixados: Flamenins e Armed Forces; os "Missing Matches (home/away unknown)" entram com o mando da página, que não é conhecido
- 2000/01: a página ("Gambia 2001") traz a tabela final sem os gols
- 2001/02: a página ("Gambia 2002") só traz parte das rodadas; a tabela final só tem o 1º ao 3º (Wallidan, Real e Hawks, sem os gols) e o 8º ao 10º (Flamenins; Starlight e Latdior rebaixados); do 4º ao 7º, a ordem da tabela depois da 11ª rodada (só os pontos)
- 2002/03: a página só traz parte dos jogos; a classificação é a tabela da 14ª rodada (01/05, de 18; só os pontos); "Champions: Armed Forces", Sait Matty vice ("runners-up"); rebaixados: GAMTEL e Flamemins
- 2005: a tabela final não tem os gols de alguns jogos ("w/o some goals"; o saldo real entre colchetes); seis jogos só com o vencedor ("bt"/"lt")
- 2006: a tabela da página ("Table (w/o some goals)") é a dos jogos conhecidos, com 15 a 18 jogos por clube (o GPA campeão com 17); os outros jogos aparecem sem resultado ("---") ou nem aparecem
- 2007: a tabela final não tem os gols de 12 jogos ("missing goals from 12 matches"); Sea View e Steve Biko, 9º e 10º, ficaram na 1ª divisão ("on Feb 9, 2008, it was decided to extend the top level to 12 clubs")
- 2012: a página só traz a tabela final da 1ª divisão, sem jogos
- 2019/20: temporada abandonada pela Covid-19 ("abandoned on May 21 due to Covid-19; season declared null and void")

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Wallidan: 16
- Real de Banjul: 15
- Gambia Ports Authority: 6
- Augustinians: 3
- Banjul Hawks: 3
- Gambia Armed Forces: 3
- Adonis: 2
- Brikama United: 2
- Gamtel: 2
- White Phantoms: 1
- Starlight Banjul: 1
- Steve Biko: 1
- Fortune de Farato: 1
- Medina United Academy: 1
- Sem campeão: 1988/89, 1990/91, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1965/66 | Augustinians | — |
| 1966/67 | Augustinians | — |
| 1967/68 | Adonis | — |
| 1968/69 | White Phantoms | — |
| 1969/70 | Wallidan | — |
| 1970/71 | Wallidan | — |
| 1971/72 | Real de Banjul | — |
| 1972/73 | Adonis | — |
| 1973/74 | Real de Banjul | — |
| 1974/75 | Real de Banjul | — |
| 1975/76 | Wallidan | — |
| 1976/77 | Wallidan | — |
| 1977/78 | Real de Banjul | — |
| 1978/79 | Wallidan | — |
| 1979/80 | Starlight Banjul | — |
| 1980/81 | Wallidan | — |
| 1981/82 | Wallidan | — |
| 1982/83 | Real de Banjul | — |
| 1983/84 | Gambia Ports Authority | — |
| 1984/85 | Wallidan | — |
| 1985/86 | Gambia Ports Authority | — |
| 1986/87 | Augustinians | — |
| 1987/88 | Wallidan | — |
| 1988/89 | — | — |
| 1990/91 | — | — |
| 1991/92 | Wallidan | — |
| 1992/93 | Banjul Hawks | — |
| 1993/94 | Real de Banjul | — |
| 1994/95 | Wallidan | Gambia Armed Forces |
| 1995/96 | Banjul Hawks | — |
| 1996/97 | Real de Banjul | — |
| 1997/98 | Real de Banjul | — |
| 1998/99 | Gambia Ports Authority | — |
| 1999/00 | Real de Banjul | Banjul Hawks |
| 2000/01 | Wallidan | Steve Biko |
| 2001/02 | Wallidan | Real de Banjul |
| 2002/03 | Gambia Armed Forces | Africell |
| 2003/04 | Wallidan | Banjul Hawks |
| 2005 | Wallidan | Gamtel |
| 2006 | Gambia Ports Authority | Gamtel |
| 2007 | Real de Banjul | Gamtel |
| 2008 | Wallidan | Samger |
| 2009 | Gambia Armed Forces | Steve Biko |
| 2010 | Gambia Ports Authority | Wallidan |
| 2011 | Brikama United | Real de Banjul |
| 2012 | Real de Banjul | Gambia Armed Forces |
| 2013 | Steve Biko | Real de Banjul |
| 2014 | Real de Banjul | Gamtel |
| 2014/15 | Gamtel | Real de Banjul |
| 2015/16 | Gambia Ports Authority | Brikama United |
| 2016/17 | Gambia Armed Forces | Marimoo |
| 2017/18 | Gamtel | Real de Banjul |
| 2018/19 | Brikama United | Real de Banjul |
| 2019/20 | — | — |
| 2021 | Fortune de Farato | Elite United de Banjul |
| 2021/22 | Banjul Hawks | Real de Banjul |
| 2023 | Real de Banjul | Falcons de Abuko |
| 2023/24 | Real de Banjul | Falcons de Abuko |
| 2024/25 | Real de Banjul | Fortune de Farato |
| 2025/26 | Medina United Academy | Fortune de Farato |

**Rebaixados marcados na classificação:** 63 em 30 edições (só onde a tabela publicada marca a queda); quem mais caiu: Samger (6), Flamenins (4), Africell (4), Interior de Serrekunda (4), Gambia Armed Forces (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2003/04: Africell -2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/gam-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **gamb04 · 27:** «18  2  5 10  14-32» → «18  2  5 11  14-32»: erro de digitação: 2+5+10 não dá 18 jogos; a soma dos jogos da página e a tabela da Wikipédia dão 11 derrotas
- **gamb04 · 243:** «18  2  5 10  14-32» → «18  2  5 11  14-32»: erro de digitação: 2+5+10 não dá 18 jogos; a soma dos jogos da página e a tabela da Wikipédia dão 11 derrotas

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2000/01 · gamb01:43:** [vitoria = v] vitória dada ao Gamtel ("awarded to Gamtel as SL Gunners used ineligible player"), sem placar
- **2007 · gamb07:214:** [vitoria = m] vitória dada ao Real de Banjul ("awarded to Real; originally 1-1"); a tabela final conta a vitória sem os gols

### Tabelas da página que não são da edição (`TABELAS_FORA`, 7)

- **1998/99 · gamb99:16:** tabela depois da 9ª rodada (de 18): não é a final (é a classificação incompleta)
- **1998/99 · gamb99:100:** tabela depois da 9ª rodada (de 18), repetida: não é a final
- **1999/00 · gamb00:16:** tabela de 07/06 (14 rodadas de 18): não é a final (dá do 4º ao 10º da classificação)
- **1999/00 · gamb00:111:** tabela de 07/06 (14 rodadas de 18), repetida: não é a final
- **2000/01 · gamb01:131:** tabela depois da 13ª rodada (de 18): não é a final
- **2002/03 · gamb03:146:** tabela calculada pela RSSSF com os jogos conhecidos ("based on known results"): não é a final
- **2007 · gamb07:162:** tabela depois da 11ª rodada (de 18): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 26)

- **1995/96:** A classificação traz o campeão (Hawks) em 1º e os outros participantes na ordem da página, sem posição; os rebaixados (Flamenins e Saraba) pela marca "(relegated)" da página.
- **1996/97:** A classificação traz o campeão (Real de Banjul) em 1º e os outros participantes na ordem da página, sem posição; os rebaixados (Armed Forces e Augustinians) pela marca "(relegated)" da página.
- **1997/98:** A classificação traz o campeão (Real) em 1º e os outros participantes na ordem da página, sem posição; os rebaixados pela nota da página (SITUACAO_FIXA). O jogo da rodada final "Mass Sosseh --- Wallidan" fica de fora (sem resultado).
- **1998/99:** A classificação é a tabela depois da 9ª rodada: as posições valem, os números (9 jogos) ficam na observação; os rebaixados pela nota da página (SITUACAO_FIXA). Sem vice: a página só diz "ahead of Wallidan and Real". Os jogos da 4ª rodada "[inferred]" (inferidos pela RSSSF) e o "Wallidan 3-0 Steve Biko [originally reported 1-4; awarded?]" entram como a página dá. Os jogos de 23/05 ("Wallidan - Ports Authority" e outros, sem resultado) ficam de fora.
- **1999/00:** Classificação: o 1º ao 3º pelo topo da tabela final (Real 35, Hawks 34, Wallidan 30, com jogos, vitórias, empates e derrotas, sem os gols); do 4º ao 10º, as posições da tabela de 07/06 (os números dela ficam na observação). Os "Missing Matches (home/away unknown)" e as rodadas 7 e 9 trazem muitos jogos só com o vencedor ("bt"/"lt") ou só "drw"; os "Missing Matches" entram com o mando da página, que a própria página diz não saber.
- **2000/01:** A classificação é a tabela final da página, sem os gols (jogos, vitórias, empates, derrotas e pontos). Os jogos com "---" ou "-" (sem resultado) ficam de fora; o SL Gunners x Gamtel da 3ª rodada é vitória dada ao Gamtel (CORRIGE).
- **2001/02:** Classificação: o 1º ao 3º (com jogos, vitórias, empates, derrotas e pontos) e o 8º ao 10º (só os jogos) pela tabela final da página; do 4º ao 7º, a ordem da tabela depois da 11ª rodada (Bakau United 17 pontos, GAMTEL 15, GPA 15, Steve Biko 13), que fica na observação.
- **2002/03:** A classificação é a tabela da 14ª rodada (só os pontos, na observação); o vice (Sait Matty) e os rebaixados (GAMTEL e Flamemins) pelas notas da página (VICE_PAGINA, SITUACAO_FIXA): na tabela da 14ª rodada o GAMTEL estava em 8º, acima da linha do rebaixamento.
- **2003/04:** A linha do Starlight na tabela final ("18  2  5 10", que não soma 18) foi consertada para 11 derrotas, como a soma dos jogos da página e a tabela da Wikipédia (CONSERTA_TEXTO).
- **2005:** A tabela final ("w/o some goals") fecha com a soma dos jogos: os seis jogos só com o vencedor contam como vitória sem gols; o saldo real entre colchetes da página fica de fora.
- **2006:** A tabela da página fecha com a soma dos 81 jogos conhecidos (é a tabela deles, não a final completa); é a classificação, com o GPA campeão.
- **2007:** A tabela final fecha com a soma dos jogos depois do CORRIGE do Real x Wallidan da 16ª rodada (vitória dada ao Real, sem os gols); os nove jogos só com o vencedor ("bt"/"lt", alguns "by 1 goal?") contam sem gols, como a tabela ("missing goals from 12 matches").
- **2009:** O Sait Matty virou Africell em 08/04/2009 ("on Apr 8 Africell-Sait Matty FC changed name to Africell FC"): os jogos com os dois nomes são do mesmo clube (o Africell da tabela final).
- **2021/22:** O play-off de acesso e rebaixamento (o 14º, GAMTEL, com clubes da 2ª divisão) fica de fora (decisão do Guilherme); o GAMTEL ganhou e ficou ("all remain at former level").
- **2021/22:** O ogol tem "Steve Biko 1-0 Gambia Ports Auth" em 02/02/2022, que não casa: a RSSSF dá "Gambia Ports Authority 0-1 Steve Biko" em 25/01 (o mesmo jogo com o mando trocado e outra data); fica a RSSSF.
- **2021/22:** O ogol chama o Elite United de "Sporting Real FC" (os 19 jogos batem em data e placar).
- **2017/18:** Bombada x Brikama United: abandonado em 25/11/2017 com 0-2 e repetido em 15/02/2018 (1-2, "[replay]"); o ogol põe o 1-2 da repetição na data do abandonado.
- **2023:** O play-off de acesso e rebaixamento fica de fora; o GAMTEL, 14º, perdeu e caiu ("Bombada promoted, GAMTEL relegated": SITUACAO_FIXA).
- **2023:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Brikama United x Greater Tomorrow, 1-1 em 24/04); fica o mando da RSSSF.
- **2023:** O ogol põe sete jogos da rodada de 23 e 24/05 em 24 a 26/04, e o Waa Banjul x Marimoo de 26/04 em 24/05: casados pelo par de clubes e pelo placar (3º passo do outras_fontes); ficam as datas da RSSSF. Os dois placares diferentes no ogol (Fortune x Samger, Greater Tomorrow x Hawks) não mudam nada: a tabela da RSSSF fecha com os placares dela.
- **2024/25:** O play-off de acesso e rebaixamento fica de fora; o Gambia Armed Forces, 14º, perdeu e caiu ("Gambia Armed Forces relegated": SITUACAO_FIXA).
- **2025/26:** O Today Makes Tomorrow, 14º, foi para o play-off de rebaixamento ("Relegation Playoff"), que a página não traz: fica sem situação.
- **2025/26:** O ogol põe três jogos de 05/02/2026 em 05/01: casados pelo par de clubes e pelo placar; ficam as datas da RSSSF. BST Galaxy x Bombada (22/06): RSSSF 4-1, ogol 0-0; fica a RSSSF, que fecha com a tabela.
- **2023/24:** O play-off de acesso e rebaixamento fica de fora; o Wallidan, 14º, perdeu e caiu ("Wallidan relegated": SITUACAO_FIXA).
- **2023/24:** Dois placares diferentes no ogol (Steve Biko x Marimoo, 0-0 na RSSSF e 0-4 no ogol; BST Galaxy x Bombada, 1-0 e 1-1): fica a RSSSF, que fecha com a tabela.
- **2016/17:** Samger 0-1 GPA: a página anota "possibly later awarded to Samger"; fica o 0-1, que fecha com a tabela final.

### Identidade dos clubes

Regras em `coleta/gam-1/clubes_gam.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Gâmbia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Real de Banjul", "Gambia Ports Authority",
  "Gambia Armed Forces"); nomes genéricos levam a cidade ("Banjul Hawks", "Starlight Banjul", "Young Africans de
  Banjul", o Young Africans da tan-1 é outro; "Fortune de Farato", "Falcons de Abuko", "Elite United de Banjul", "NPE de
  Sukuta", "Interior de Serrekunda").
- Um clube só, pela lista de títulos da RSSSF (gambchamp.html) e pelas notas das páginas:
  - Gambia Ports Authority = GPA = Ports = Ports Authority: a nota [+] da lista ("around 1988/89, the club ceased to exist
    ... in 1996(?), Falcons FC ... were transformed to GPA FC") conta os 6 títulos juntos (decisão do Guilherme,
    23/12/2026); o Falcons FC (Abuko) da 1ª divisão de 2021/22 em diante é outro clube;
  - Adonis = Arrance ("called Arrance until 1967"; 1967/68: "Adonis FC (changed name from Arrance FC)");
  - Real de Banjul = Real = Benson and Hedges (1967/68: "Real FC (formerly Benson and Hedges)");
  - Starlight Banjul = Starlight Gunners = SL Gunners = Starlight/Gunners;
  - Africell = Sait Matty (2009: "on Apr 8 Africell-Sait Matty FC changed name to Africell FC"; o nome de exibição é o
    último);
  - Banjul Hawks = Hawks; Gambia Armed Forces = Armed Forces = GAF; Samger = Cherno Samba Academy ("Cherno Samba Academy
    (SAMGER FC)", 2006); Sea View = Seaview; Bakau Katchikally Milan = BK Milan; Today Makes Tomorrow = TMT; Medina United
    Academy = Medina United Football Academy; Flamenins = Flamemins (a grafia das páginas de 2002 e 2003);
    White Phantoms = Phantoms (1974/75); NPE de Sukuta = Sukuta Tigers ("Sukuta Tigers (promoted) [aka NPE Sukuta]",
    1997/98); Latdior = SK Jaiteh ("Latdior FC (Bakau) [aka SK Jaiteh FC]", 1999/00).
- Separados (sem nota que os ligue): o Mass Sosseh e o Joggifans de 1994/95 (os dois estão na tabela; a nota da página,
  "Bombada FC, Joggifans FC changed its name to Mass Sosseh FC", ela mesma diz "appears to make little sense") e o Bombada
  de Brikama de 2014/15 em diante.
- Nomes do ogol: "Gambia Ports Auth", "Dutch Lions" (o Gambian Dutch Lions) e "Sporting Real FC" (o Elite United de
  2021/22: os 19 jogos que o ogol tem batem em data e placar com os do Elite United na RSSSF).
- Os parênteses com a cidade ("Wallidan (Banjul)", "Steve Biko (Bakau)", "Fortune (Farato)") saem; o Wallidan aparece
  como "(Bakau)" de 2018/19 em diante, é o mesmo clube.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial, 1989/90 ("not held"), a 2026/27 (em andamento), a copa (GFA Cup, GFF Cup), a supercopa, a 2ª e a 3ª divisões, as ligas regionais e o play-off de acesso e rebaixamento.
- **Edições sem jogos** (32): 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 2012.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1965/66 a 1993/94 só com o campeão da lista da RSSSF (as páginas de 1967/68, 1974/75, 1975/76 e 1978/79 só listam participantes); 1988/89 e 1990/91 sem nenhum dado; 1994/95 e 2012 só com a tabela final; 1995/96 e 1996/97 só com os participantes. De 1997/98 a 2002/03 e em 2006 só parte dos jogos, com a classificação incompleta; em 1998/99, 1999/00, 2001/02 e 2002/03 parte das posições vem de uma tabela do meio da temporada. Fonte que resolveria: o arquivo da Gambia Football Federation ou a imprensa de Banjul (The Point, Foroyaa, Daily Observer).
- Decisões do Guilherme (23/12, opção A em todas): a era colonial (1940 a 1964/65) fica fora; 1988/89 e 1990/91 entram sem campeão e sem dados; 1989/90 fica fora; 2019/20 entra sem campeão, com os 98 jogos e a tabela da interrupção; os rótulos são os da lista (1994/95, 1995/96, 2000/01, 2001/02 e 2010); o play-off de acesso e rebaixamento (2021/22 a 2025/26) fica fora; o GPA é um clube só.
- 54 jogos só com o vencedor ("bt"/"lt") de 1998/99 a 2007; os "Missing Matches" de 1999/00 entram com o mando que a própria página diz não saber; em 2025/26 falta o resultado do play-off do rebaixamento (Today Makes Tomorrow, 14º). O ogol dá outro placar em 6 jogos e datas um mês antes em 2023 e 2025/26: fica a RSSSF, que fecha com as tabelas.
- Artilheiros: nenhum com duas fontes (COD1-009). A Wikipédia en dá 8 anos; a RSSSF só o nome em 2001/02 (Pa Amadou Gai, sem os gols). Autores dos gols em parte dos jogos de 2007 a 2023; cartões, nenhum.
- Identidade a conferir: Africell = Sait Matty ("changed name" em 08/04/2009; o nome de exibição é o último); GPA como um clube só (o de 1973 e o refeito do Falcons FC em 1996); Real de Banjul = Benson and Hedges; Adonis = Arrance; Starlight Banjul = Starlight Gunners; Samger = Cherno Samba Academy. Separados: o Mass Sosseh e o Joggifans (1994/95), e o Falcons de Abuko e o GPA. O ogol chama o Elite United de 2021/22 de "Sporting Real FC".

## 10. Arquivos e comandos

Código em `coleta/gam-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato da Gâmbia no ogol ("Campeonato da Gâmbia") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Gâmbia para data/coleta/gam-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Gâmbia, em inglês ("GFF League First Division"; "GFA |
| `clubes_gam.py` | Identidade dos clubes da Gâmbia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato da Gâmbia: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Gâmbia (gam-1): de 1965/66 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional da Gâmbia, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Gâmbia e grava o pacote em data/coleta/gam-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato da Gâmbia: trechos das páginas da RSSSF (data/coleta/gam-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (2ª fonte do campeonato da Gâmbia; copiado de coleta/tog-1/outras_fontes.py, com |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/gam-1/wikipedia/en_<temporada>.txt: 2003/04, |

- Fontes baixadas: `data/coleta/gam-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-gam-1/`.
- Pacote: `data/coleta/gam-1/pacote/`; relatório: `docs/coleta/gam-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/gam-1/baixar_ogol.py
python coleta/gam-1/baixar_rsssf.py
python coleta/gam-1/baixar_wikipedia.py
python coleta/gam-1/importar.py
python coleta/gam-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py gam-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

