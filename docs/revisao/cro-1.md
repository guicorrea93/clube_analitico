# Revisão: Campeonato Croata (`cro-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo CRO1. Achados com prefixo `CRO1` (18: 2 altos, 6 médios, 5 baixos,
5 `nao-e-erro`). Pacote do commit 7d7f3b5f (15/12), sem mudança depois. A cro-1 não está no site; está no banco e no painel
LOCAIS (refeitos em 16/12, `painel/dados/cro-1.js` fora do git), que batem com o pacote.

**Resumo.** O arquivo oficial da liga (hnl.hr, fonte nova) confirma os 35 campeões e vices, os 55 rebaixados e 7.001 dos
7.010 placares. Os erros estão nas temporadas com fases de 1995/96 a 1998/99 (fases somadas com pontos de uma só, D-74), em
4 desempates (a liga usa o confronto direto; o pacote, o saldo da Wikipédia en) e em poucos jogos: 2 placares, 2 mandos, 17
datas, 12 rodadas e a data pendente de 1995/96, que a hnl.hr resolve. Nada disso está no ar.

## Pacote (números da ficha)
- 35 edições, 7.010 jogos, 18.487 gols, 41 clubes, 35 temporadas com artilheiro: conferem com os CSVs do pacote e com o banco
  local (`revisao/CRO1/pacote_banco_painel.py`).
- Varredura adaptada ao pacote (`revisao/CRO1/varredura_pacote.py`, saída `varredura.txt`): sem clube contra ele mesmo, jogo
  repetido, data fora da temporada, campeão fora do 1º, posição repetida, V+E+D ≠ J ou pontos ≠ V·pv+E+ajuste. Avisos: os 8
  "2 jogos no mesmo dia" de 28/04/1996 (CRO1-007), "pontos fora de ordem" entre o 6º e o 7º das temporadas com grupos (normal:
  grupo do título acima do de rebaixamento) e o "mesmo mando repetido" dos anos de 3 e 4 turnos. O equilíbrio de mando por
  par (`mando.py`) não acusa nada.
- País CRO (Croácia, UEFA): certo.

## A. Edições e títulos
- 35 edições = lista da RSSSF (escopo aprovado em 09/12). Campeão e vice das 35 iguais à lista oficial
  (https://hnl.hr/povijest/pobjednici/) e às 35 tabelas oficiais (CRO1-014, `nao-e-erro`). Títulos: Dinamo 26, Hajduk 6,
  Rijeka 2, NK Zagreb 1.

## B. Classificação
- Amostra: as 35 tabelas finais contra a hnl.hr, posição a posição (`revisao/CRO1/comparar_tabelas.txt`): 28 idênticas.
- **CRO1-001** (alta) 1995/96, 1997/98, 1998/99: J a GC somam as duas fases (32 ou 36 jogos) e os pontos são os do grupo final,
  com ajuste de -8 a -42; no painel local, "26 (-42)" como punição. A liga publica a tabela do grupo (10 ou 14 jogos, com o
  bônus ou a metade dos pontos da fase regular): D-74 A. Posições e pontos já estão certos.
- **CRO1-002** (alta) desempates: 2005/06 (9º/10º NK Zagreb x Cibalia), 2009/10 (5º/6º Karlovac x Osijek), 2010/11 (12º/13º NK
  Zagreb x Šibenik), 2011/12 (5º/6º NK Zagreb x Cibalia): o pacote usa o saldo (Wikipédia en, RSSSF); a hnl.hr e a Wikipédia hr,
  o confronto direto. A liga não segue uma regra só nas 48 igualdades (`desempate.txt`): usar a ordem publicada.
- **CRO1-012** (baixa) 2011/12 Varaždin com 30 jogos (RSSSF); a tabela oficial dá 24 (pergunta D1).
- 2000/01 a 2005/06 (grupos somando os pontos) e os anos de 3 turnos ("završni dio"): iguais à oficial.
- Rebaixados: os 55 iguais à Wikipédia hr ("degradirani"), com o motivo (CRO1-015, `nao-e-erro`). 1996/97: 11º a 13º perderam
  a qualificação, 14º a 16º diretos. Sem rebaixado em 1992, 1992/93, 1995/96 (ampliação), 2000/01 e 2008/09: certo.
- Punições: as 5 do pacote batem; 2024/25 Šibenik -2 foi devolvida no recurso (CRO1-016, `nao-e-erro`).
- Avisos da ficha (2006/07, 2010/11, 2011/12 com uma tabela divergente): explicações conferidas; a hnl.hr fecha com o pacote
  em 2006/07 e 2010/11; 2011/12 é o CRO1-012.

## C. Jogos
- hnl.hr, todos os 7.010 jogos (`revisao/CRO1/comparar_hnl.txt`): 7.001 placares iguais; os 9 restantes são 4 erros do pacote
  (CRO1-003, 004) e 5 casamentos falsos por jogos interrompidos e repetidos (2017/18, 2019/20: CRO1-018, `nao-e-erro`).
  Datas da hnl.hr até 2014/15 são muitas vezes a data da rodada: não servem para jogo adiado.
- transfermarkt 2004/05 a 2025/26, 4.236 jogos (`comparar_tm.txt`): 4.200 datas iguais; 4 placares diferentes, erro dele.
- **CRO1-003** (media) 1992/93 Cibalia x Varaždin: 2-1 e 2-2 no pacote; oficial 2-2 e 1-2.
- **CRO1-004** (media) 1995/96 Dinamo x Cibalia: mando nominal da RSSSF; a liga dá Dinamo 3-0 em casa e Cibalia 2-2 em casa
  (pergunta D2).
- **CRO1-005** (media) 2009/10 Lokomotiva x Varaždin: a correção pela matriz trocou o placar em vez do mando; os dois jogos
  ficaram com a data e a rodada um do outro (regra HUN1-007).
- **CRO1-006** (media) 17 datas do ogol contra transfermarkt + hnl.hr (2005/06 a 2025/26).
- **CRO1-007** (media) 1995/96: a rodada 8 do play-off da liga A foi em 24/04/1996 (hnl.hr; hr: 23/04), não em 28/04. Fecha a
  pendência da coleta.
- **CRO1-008** (baixa) 12 jogos com a rodada trocada pelo par (2016/17, 2023/24, 2024/25, 2025/26; `rodadas.txt`); nas outras
  6.178 bate.
- Correções da coleta (seção 7), amostra de 10: 8 confirmadas pela hnl.hr (2014/15 Slaven x Osijek 2-0, 2016/17 Dinamo x
  Rijeka 5-2, 2017/18 Cibalia x Istra 1-4, os mandos de 2008/09, 2017/18 e 2018/19, 2015/16 data de Lokomotiva x Hajduk,
  W.O. de 2013/14, 2014/15 e 1995/96); erradas: 2009/10 (CRO1-005) e o mando de 1995/96 (CRO1-004). Data errada no jogo
  corrigido de 2017/18 (CRO1-006).
- Não deu: datas de jogos adiados antes de 2004/05 (só ogol e RSSSF têm a data do jogo; hnl.hr e hr dão a da rodada). Ex.:
  1995/96 2ª rodada, ogol 18/08 e hnl.hr/hr 20/08.

## D. Artilheiros
- 35 temporadas contra a Wikipédia en (caixa "league topscorer") e a hr: 33 iguais. **CRO1-009** (media) 2012/13 Benko 18
  (en, hr e transfermarkt), não 19. **CRO1-010** (baixa) 1997/98 Baturina 18 (RSSSF) ou 19 (en): falta 3ª fonte.
  **CRO1-011** (baixa) nomes sem acento ("Tomo Sokota", "Mario Mandzukic"...). Sem autores de gols (limite de fonte).

## E. Clubes
- Linhagens conferidas pelos nomes de cada fonte e pela hnl.hr: Dinamo (HAŠK Građanski, Croatia), Inter Zaprešić (Inker),
  Varaždin (Varteks), Zadar (Zadarkomerc), Istra 1961 (Pula 1856, Pula Staro Češko), Suhopolje (Mladost 127, renomeado em
  2001). Separados, com prova da Wikipédia en: Istra x Istra 1961, Čakovec x Međimurje, Vukovar '91 x Vukovar 1991, Varaždin
  x Varaždin (2012) (CRO1-017, `nao-e-erro`, D-29 a). Radnik Velika Gorica x Gorica (2009): separados, como na Wikipédia;
  sem fonte que ligue os dois.
- Nomes: nenhum colide com outro pacote; no banco local só os da própria cro-1.
- Escudos: não estão no pacote (vêm do ogol); vistos só nos prints do painel local, sem nada estranho.

## F. Painel
- O site ainda não tem a cro-1. Telas do painel LOCAL (prints em SCRATCH/RC6/CRO1/: História, Pódio, Classificação 1995/96 e
  2009/10): o CRO1-001 aparece ("26 (-42)") e **CRO1-013** (baixa): "7.010 jogos em 34 edições com jogos" (são 35; 1992 e
  1992/93 têm o mesmo ano no painel).

## Perguntas ao Guilherme
1. **CRO1-D1** 2011/12: Varaždin (excluído) com 30 jogos e a tabela oficial (24 j) na observação (rec.), ou os 24 jogos da
   tabela oficial?
2. **CRO1-D2** 1995/96 Dinamo x Cibalia: mando da liga (hnl.hr: Dinamo 3-0 em casa, Cibalia 2-2 em casa) com o mando nominal
   na observação (rec.), ou o mando nominal da RSSSF, como está?

Detalhes e provas: entregas do grupo CRO1 (achados, fontes, decisões e plano) e `revisao/CRO1/`.

## Fontes
- hnl.hr: https://hnl.hr/povijest/rezultati-i-poretci/?sid=<1 a 35> ; https://hnl.hr/povijest/pobjednici/
- Wikipédia croata: https://hr.wikipedia.org/wiki/1._HNL_1997./98. (e as outras temporadas; desde 2022/23 "HNL 2022./23.")
- transfermarkt: https://www.transfermarkt.com/1-hnl/gesamtspielplan/wettbewerb/KR1/saison_id/<ano> (2004 a 2025)
- Wikipédia en (artilheiros e clubes): páginas já baixadas pela coleta em `data/coleta/cro-1/wikipedia/`;
  https://en.wikipedia.org/wiki/NK_Istra_1961 , https://en.wikipedia.org/wiki/NK_%C4%8Cakovec
