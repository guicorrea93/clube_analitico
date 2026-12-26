# Revisão: Campeonato Armênio (`arm-1`)

Data: 25/12/2026 (primeira revisão). Revisor: grupo ARM1. Achados com prefixo `ARM1` (15: 1 alto, 6 médios, 5 baixos,
3 `nao-e-erro`). Pacote do commit 3890fc58 ("Coleta Europa: hora local nas 58 ligas (PE-T1)"). A arm-1 não está no banco
local nem no site (https://clubeanalitico.pages.dev/dados/arm-1.js devolve a página inicial).

**Resumo.** Os 34 campeões, os vices e os 3ºs batem com a Wikipédia russa (fonte nova). A classificação bate com as tabelas
publicadas em 343 de 345 linhas; a diferença é um placar de 2011 que o transfermarkt resolve. Os problemas estão na identidade
dos clubes (o Pyunik de dois períodos, refundados no mesmo artigo da en), nos 26 W.O. da matriz gravados como jogo normal, em
três artilheiros com o nome do irmão e nos rebaixados de 1995, em que as fontes se dividem. Nada disso está no ar.

## Pacote (números da ficha)
- 35 edições, 4.772 jogos, 14.619 gols, 44 clubes, 35 temporadas com artilheiro: conferem com os CSVs.
- Varredura adaptada ao pacote (`revisao/ARM1/varredura_pacote.py`, saída `varredura.txt`): sem clube contra ele mesmo, jogo
  repetido, 2 jogos no mesmo dia, data fora da temporada, campeão fora do 1º, V+E+D ≠ J ou pontos ≠ V·pv+E+ajuste. Avisos:
  "pontos fora de ordem" em 1992, 1998 e 2005 (grupos finais, normal) e o "mesmo mando repetido" dos anos de 4 turnos.
- País ARM; Lernayin Artsakh e Yerazank com a observação de Nagorno-Karabakh, como o escopo aprovado.

## A. Edições e títulos
- 35 edições = escopo A (22/12). Campeões, vices e 3ºs das 35 iguais à tabela de medalhistas da Wikipédia ru, com os nomes
  de época (АОСС = Pyunik, Бананц = Urartu, Цемент = Araks Ararat); 1992 dividido (Shirak e Homenetmen) e 1995 sem campeão
  ("неофициальный") também (ARM1-013, `nao-e-erro`).

## B. Classificação e rebaixados
- **Pacote x tabelas publicadas** que ele mesmo guarda (en e RSSSF; `revisao/ARM1/classif_x_publicada.txt`): 343 de 345
  linhas iguais a uma delas. As 2 que faltam: **ARM1-005** (media) 2011 Shirak 1-0 Gandzasar (02/10) é 3-0 no transfermarkt;
  com ele, Gandzasar 31-18 e Shirak 27-42, como as três tabelas.
- **Wikipédia ru** (fonte nova; 35 páginas de temporada, `revisao/ARM1/comparar_ru.py`, casando as linhas pelos números):
  333 de 349 linhas casadas, 322 na mesma posição. As outras: 1995 (a ru numera o grupo 2 de 1 a 6), 1995/96 (Tsement 4º e
  Ararat 5º na ru; o pacote segue a en e a RSSSF) e erros da ru em 2001 e 2006 (ARM1-015, `nao-e-erro`).
- Rebaixados contra a cor da ru: iguais, fora os casos que o pacote já trata pela D-18 (desistência, exclusão, dissolução:
  BKMA 1996/97, Lernayin Artsakh 2005, FC Yerevan 2019/20, Lori 2020/21) e os que caíram em campo e ficaram (2018/19 Ararat,
  2023/24 BKMA, 2024/25 Gandzasar, 2025/26 Shirak, que estão na temporada seguinte). Em 2004 a 2008 não houve queda.
- **ARM1-004** (media) 1995: Yerazank e Banants (Urartu) rebaixados pela RSSSF; a ru e o klisf dizem que os dois mantiveram
  os lugares (o Yerazank desistiu e o Kotayk-2, ex-Banants, virou o FC Yerevan). Pergunta ARM1-D3.
- Punição: 2017/18 Shirak -12, certa. 1998 e 2005 (grupos finais com confronto direto): números das tabelas publicadas,
  iguais na en, na RSSSF e na ru. A 1ª fase de 1998 não fecha em nenhuma fonte (en/RSSSF 198 gols, ru 221, pacote 218):
  limite de fonte (ver ARM1-011).

## C. Jogos
- **Transfermarkt** (fonte nova; 2007 a 2025/26; `revisao/ARM1/comparar_tm.py`, saída `comparar_tm.txt`): 2.329 jogos
  casados; 3 placares diferentes (ARM1-005; os outros dois, 2008 Gandzasar 3-0 Shirak e 2013/14 Ararat 5-0 Alashkert, são
  erro do transfermarkt: as tabelas fecham com o pacote). Datas: 2.280 de 2.311 iguais, 25 com 1 dia, 6 diferentes
  (**ARM1-009**, baixa, 2011 Pyunik x Impuls 14/10, não 18/09; **ARM1-010**, baixa, os outros 5 sem 3ª fonte). 2007 só com
  24 jogos no transfermarkt.
- **Matriz da Wikipédia ru** (fonte nova; 1993 a 2002, as que o leitor abre; `comparar_ru_matriz.py`): 1.170 jogos, 1.107
  iguais, 36 W.O. ("+:-" contra o 3-0 do pacote) e 27 diferentes, todos em 1995, 1997, 1998 e 1999, os anos em que a coleta
  já registra conflito entre a matriz en e a RSSSF (**ARM1-011**, baixa: em 1997 e 1998 a ru tem o mando trocado em 3 pares).
  1993, 1994 e 2000 a 2002: 100% (fora 2 erros de digitação da ru). A matriz de 4 turnos (2007 a 2011) não foi lida.
- **ARM1-006** (media) 26 jogos com a nota "Match awarded." da matriz gravados como jogo normal, sem `awd` (1992 10, 1993 8,
  1994 6, 1996/97 2). O mesmo acontece em geo-1 (21), bul-1 (18), alb-1 (7), kaz-1 (4), isr-1 (3) e kvx-1 (2).
- Anulados e W.O. de clubes que saíram (1999 Karabakh, 2001 Kilikia, 2005 Lernayin Artsakh, 2015/16 Ulisses, 2019/20 FC
  Yerevan, 2020/21 Gandzasar e Lori, 2021/22 Sevan, 2024/25 West Armenia): coerentes com as tabelas da RSSSF e da ru. 2008: o
  jogo-desempate (Pyunik 2-1 Ararat) está na fase "Desempate".

## D. Artilheiros
- 35 temporadas contra a ru (caixa ou tabela da temporada; `artilheiros_ru.txt`): 30 iguais. **ARM1-007** (media) 1998, 2000
  e 2003: é Ara Hakobyan, não o irmão Aram (ru e o artigo en de Ara: "45 goals (2003)"). **ARM1-008** (baixa) 2023/24 e
  2025/26 com número diferente (D-75). Sem autores de gols no pacote (limite de fonte).

## E. Clubes
- Continuidade com a urs-1: "Ararat Yerevan" com a mesma chave; Ararat-Armenia (2017) à parte; Shirak sem refundação; o
  Lernagorts-Ararat de 2004 e 2005 no Lernagorts Kapan (ARM1-014, `nao-e-erro`). Nenhum nome colide com o banco nem com
  outro pacote (`revisao/ARM1/nome_unico.py`).
- **ARM1-001** (alta) o Pyunik junta o de 1992-1998 e o de 2001 em diante (16 títulos); a RSSSF e a ru dizem que o de
  1992-1998 virou o Kilikia em 1999 e que o de 2001 foi recriado com o time do Armenicum. A "decisão do Guilherme de 22/12" que
  o código cita não está registrada. Pergunta ARM1-D1.
- **ARM1-002** (media) o Kilikia de 1992 (dissolvido em 1994, "revived in 1997") junto do Kilikia de 1999 a 2010;
  **ARM1-003** (media) Lori, Impuls, BKMA e Araks dissolvidos e revividos anos depois, num cadastro só. Pergunta ARM1-D2.
- **ARM1-012** (baixa) nenhum nome de época (D-03): Homenetmen, Banants, Tsement, Artsakh, Dinamo-2000, Karabakh, KanAZ...
- Escudos: não conferidos (o pacote não tem; virão do ogol, desde 2007).

## F. Painel
- Não se aplica (a arm-1 não está no banco nem no site).

## Perguntas ao Guilherme
1. **ARM1-D1** Pyunik de 1992-1998 e o de 2001 em diante: um clube só, como a federação (rec.), ou o de 1992-1998 com o
   Kilikia (D-29 a)?
2. **ARM1-D2** Clubes dissolvidos e revividos no mesmo artigo (Kilikia 1992, Lori, Impuls, BKMA, Araks): separar pela D-29 a 2
   (rec.) ou como está?
3. **ARM1-D3** 1995: Yerazank e Banants rebaixados como na RSSSF (rec., com nota) ou ninguém caiu, como a ru e o klisf?

Detalhes e provas: `achados_ARM1.csv` e `decisoes_ARM1.md` (entregas do grupo) e `revisao/ARM1/`.

## Fontes
- Wikipédia ru: https://ru.wikipedia.org/wiki/Чемпионат_Армении_по_футболу e as páginas "Чемпионат Армении по футболу <ano>"
- transfermarkt: https://www.transfermarkt.com/premier-league/gesamtspielplan/wettbewerb/ARM1/saison_id/<ano>
- klisf (arquivo): https://web.archive.org/web/20100828231327/http://www.klisf.info/tourns/arm/1995/10.htm
- Wikipédia en (artigos de clube): FC_Pyunik, Kilikia_FC, Lori_FC, Impuls_FC, FC_BKMA_Yerevan, Araks_Ararat_FC, Ara_Hakobyan
- RSSSF (páginas já baixadas pela coleta): https://www.rsssf.org/tablesa/arme95.html , arme98, arme2011, armetops
