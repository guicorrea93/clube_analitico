# Revisão: Campeonato Dominicano (`dom-1`)

Data: 16/12/2026 (1ª revisão). Revisor: grupo DOM1. Achados com prefixo `DOM1` (24: 3 altos, 8 médios, 7 baixos abertos e 6
`nao-e-erro`). Pacote do commit da9789de (16/12); a dom-1 não está no site; o banco local já tem a carga (igual ao pacote:
1.623 jogos, 188 linhas de classificação, 397 gols com autor).

**Resumo.** Os jogos da LDF (2015 a 2025/26) estão muito bons: 1.014 casados com o transfermarkt (fonte nova) sem nenhum placar
diferente, e os 11 campeões, vices e finais iguais à Wikipédia espanhola; os erros ali são 12 mandos e 4 datas herdados da RSSSF, a
D-02 que não vale em 2019 (o 3º muda) e uma punição perdida. O problema grande é de identidade: o Jarabacoa FC (fundado em 2017) está
junto com o Don Bosco Jarabacoa da Liga Mayor, e leva o título de 2005 e dois vices que não são dele; Bancredicard = Barcelona
Atlético e "La Romana" de 2005-2007 pedem decisão. Nada está no ar.

## Pacote (números da ficha)
- 48 edições, 1.623 jogos (1.605 com placar), 4.405 gols, 397 com autor, 45 clubes, 0 artilheiros, 0 rebaixados: conferem com os CSVs.
  Autores: em nenhum jogo a soma passa do placar (`revisao/DOM1/clubes_e_gols.py`).
- Varredura de tela adaptada ao pacote (`revisao/DOM1/varredura_pacote.py`, cópia da do HUN1; saída `revisao/DOM1/varredura.txt`):
  sem clube contra ele mesmo, jogo repetido, 2 jogos no mesmo dia, campeão fora do 1º ou posição repetida. Avisos: 29 edições só com
  o campeão e 2005/2006 com clubes fora da classificação (esperados); "mesmo mando duas vezes" em 2007, 2010, 2011/12 e 2024 (turnos
  triplos e quádruplos, normal) e em 2016, 2018, 2023 e 2024, onde revelou os mandos trocados da RSSSF (DOM1-008); 2012/13 (San
  Cristóbal x O&M) e 2014 (Pantoja x O&M) também, sem 2ª fonte para resolver; "pódio x final" em 2019 (a Final do Clausura não é a
  Gran Final: certo); "pontos fora de ordem" em 2020 e 2022 (fase alcançada: certo); 2023 3º lugar em 03/03/2024 (certo, DOM1-024).
- A ficha (seção 3) chama de "menos jogos que o esperado" cinco edições que têm jogos a mais, e no commit da9789de descreve o
  `baixar_rsssf.py` como "da Nicarágua" (a cópia de trabalho da coleta já conserta, sem commit) (DOM1-015, baixa).

## A. Edições e títulos
- 48 edições = lista da RSSSF (`domrepchamp.html`), escopo A aprovado em 16/12 (registrado no COMECE-AQUI da coleta).
- Campeões contra a Wikipédia es: LDF 11 de 11 (campeão, vice e placar das finais, "Campeones de la LDF"); Liga Mayor 9 de 9 e
  Nacional 1970-2000/01 26 de 26 ("Títulos por equipo" da Primera División es); 2005 (Jarabacoa) pela en (DOM1-021, `nao-e-erro`).
  A es não conta os Nacionais de 2005 e 2006 como títulos (o escopo aprovado conta: não reabro).
- **DOM1-010** (media) 2001/02 e 2004/05 sem vice; a es dá Moca FC nas duas.
- **DOM1-012** (baixa) 1975 e 1984: a própria lista da RSSSF diz que o Moca foi "3rd in 1975" e a en dá "Unknown"; a contagem de 13
  títulos (es, RSSSF) inclui os dois: manter com nota.
- **DOM1-007** (media) 2006 (Torneo Nacional por províncias): o vice "San Cristóbal" (seleção provincial) está no clube San Cristóbal FC;
  a en dá o título de 2006 ao Domingo Savio (La Vega).

## B. Classificação
- Amostra: as 26 tabelas da LDF na Wikipédia es (fase regular, liguilla e acumulada, 2015-2025/26) contra a soma dos jogos do pacote
  (`revisao/DOM1/comparar_eswiki.txt`): 17 iguais; 8 com erro da Wikipédia (2021 e 2022: tabela que não fecha, o transfermarkt bate
  com o pacote; 2023 sem o 3º lugar; 2024 e 2025/26 gols da acumulada) e 1 real (Moca 2019). Liga Mayor 2007-2014 e Nacional
  2005-2006: só a RSSSF tem tabela (a coleta conferiu com ela; sem 3ª fonte).
- D-02 conferida em todas as edições com fases: 2014, 2015-2018, 2020-2025/26 certas (semifinalistas, liguilla, 3º lugar de 2023).
- **DOM1-002** (alta) 2019: as fases "Semifinal/Final do Apertura/Clausura" não estão no `NIVEL_FASE` e a ordem do 3º ao 11º ficou só
  por pontos: o Atlético San Cristóbal (finalista do Clausura) deveria ser 3º, e o Atlántico (semifinalista) está abaixo da O&M. A
  nca-1 tem o mesmo `NIVEL_FASE` e as mesmas fases em 12 temporadas (2005/06-2016/17): conferir quando for revisada (em 2012/13 a
  ordem não muda).
- **DOM1-003** (media) 2019: Moca -1 ponto no Clausura ("[-1]", "1 point deducted for incidents at semifinal Apertura") perdido na soma.
- **DOM1-004** (alta) 2025/26: o Atlético San Cristóbal, excluído pela FIFA e rebaixado à LDF Expansión (RSSSF, Wikipédia en), sem a
  marca de rebaixado (não aparece na tela).
- **DOM1-013** (baixa) 2020: só a tabela da Zona Sur guardada; os da Zona Norte com a fonte "calculada" (números certos).
- **DOM1-014** (baixa) tabelas da liguilla (2018, 2021-2025/26) gravadas como "Primeira fase".
- Rebaixados: a LDF não tem rebaixamento até 2025/26; a Liga Mayor não tem prova de queda nas páginas. **Código comum:** os defeitos
  abertos de `rebaixados_do_ano()` (RC5-107 a 110, 114) e de `d02()` (RC5-111, 113) não aparecem na dom-1: a frase negada "bottom-2
  theoretically relegated ... should that be created" (2015, 2016) não marcou ninguém e não há fase "Desempate" (DOM1-023,
  `nao-e-erro`). Avisos do painel: não há (a dom-1 não está no site).

## C. Jogos
- Transfermarkt (fonte nova; DOM1 = fase regular, DO1P = liguilla, DOMP = playoff), LDF 2015-2025/26 sem 2019 (`revisao/DOM1/comparar_tm.txt`):
  1.014 jogos casados, **0 placares diferentes**, 12 mandos trocados; datas iguais em 770 e +1 dia em 229 (fuso do transfermarkt).
- Wikipédia es (jogos com data e estádio em 2015-2017 e 2023-2025/26): 686 casados, 668 iguais; as diferenças de placar e data são dela
  (o transfermarkt fica com o pacote nas 6 de placar e nas de data de 2023).
- Por década: anos 2000 (2005-2009) e 2010-2014 sem 2ª fonte de jogos (só a RSSSF; soccerway virou app e não abre); anos 2010 e 2020
  da LDF conferidos inteiros (amostra = tudo).
- **DOM1-008** (media) 12 mandos trocados pela RSSSF (2015, 2016, 2018, 2023, 2024), 11 com duas provas (transfermarkt + Wikipédia es
  ou mando repetido na página); lista e chaves em `revisao/DOM1/casos.txt`.
- **DOM1-009** (media) "{Sep 16]", "{Sep 18]" (2018) e "{May 5]" (2024) na RSSSF: um jogo sem data e três com a data de cima.
- Finais e pênaltis (2015, 2017, 2019) iguais à es; W.O. e jogos dados (2025/26, 5 de 3-0 contra o Atlético San Cristóbal) iguais ao
  transfermarkt; os "bt" (2005, 2007) e "drw" (2007) como a ficha diz.

## D. Artilheiros
- **DOM1-011** (media) o pacote não tem artilheiro (o `TOPS` está vazio); a Wikipédia es tem os 11 da LDF e a en 7 da Liga Mayor (lista
  no achado). Autores de gols: 397, só onde a RSSSF dá (limite da fonte).

## E. Clubes
- Nomes: os 45 só colidem com eles mesmos no banco local (carga da dom-1); nenhum homônimo de outro pacote; homônimos com país
  (Sporting, Santos, San Cristóbal FC, Atlético San Cristóbal) certos. País novo DOM, CONCACAF: certo; falta a bandeira (pedido da coleta).
- As identidades da "opção A" não têm registro em `decisoes-guilherme.md` (só no COMECE-AQUI da coleta). Julgadas pela D-29 a:
  - **DOM1-019** (`nao-e-erro`) Don Bosco (Moca) = Moca FC: a Wikipédia es (Moca FC) conta os 13 títulos com os do Don Bosco e conta a
    fundação pelo Centro Juvenil Don Bosco de Moca.
  - **DOM1-020** (`nao-e-erro`) Pantoja (CD/Deportivo/Atlético) e Barcelona FC = Barcelona Atlético juntos; San Cristóbal FC x Atlético
    San Cristóbal (fundado em 2015), Domingo Savio x Atlético Vega Real (2014), Puerto Plata x Atlántico (2015), Bayaguana x Inter RD
    separados: certos.
  - **DOM1-001** (alta) Jarabacoa FC (2017) juntado com o Don Bosco/SDB Jarabacoa (1986): a en que a coleta citou diz "Not to be
    confused with Jarabacoa FC". O título de 2005 e os vices de 2012/13 e 2014 são do Don Bosco Jarabacoa.
  - **DOM1-005** (media) Bancredicard = Barcelona Atlético (CBA): a es conta que o Bancredicard FC (1989) virou Club Barcelona Atlético
    em 2004.
  - **DOM1-006** (media) "La Romana" de 2005-2007 no Delfines del Este (fundado em 2014); a RSSSF só liga o Romana FC de 2014.
  - **DOM1-016** (baixa) Baninter = SDB Jarabacoa? (só a es); **DOM1-017** (baixa) Salcedo (2005) = Salcedo FC (1992)? (só a data).
- Escudos: o pacote não tem; **DOM1-018** (baixa) o nome do ogol "Don Bosco" ligado ao Jarabacoa FC pode trazer o escudo do outro clube.

## F. Painel
- Não se aplica (a dom-1 não está no site). Textos do pacote: DOM1-015 (ficha).

## Perguntas ao Guilherme
1. **DOM1-D1** Jarabacoa FC (LDF, 2018+) separado do Don Bosco Jarabacoa (Liga Mayor 2005-2014; campeão 2005, vice 2012/13 e 2014)?
   (rec.: separar; DOM1-001)
2. **DOM1-D2** Bancredicard (1991, 1992, 1994) = Barcelona Atlético / CBA, com o nome de época? (rec.: juntar; DOM1-005)
3. **DOM1-D3** "La Romana" de 2005-2007 fora do Delfines del Este (fica só o Romana FC de 2014)? (rec.: separar; DOM1-006)
4. **DOM1-D4** 2006 por províncias: todas as equipes com o nome da página, sem ligar a clube (o vice deixa de ser o San Cristóbal FC)?
   (rec.: sim; DOM1-007)
5. **DOM1-D5** Baninter = SDB Jarabacoa? (rec.: separado até 2ª fonte; DOM1-016). **DOM1-D6** Salcedo (2005) = Salcedo FC? (rec.:
   separado; DOM1-017).

Detalhes, opções e provas: entregas do grupo DOM1 (achados, fontes, decisões e plano) e `revisao/DOM1/`.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tablesd/domrepchamp.html e domrep<ano>.html (páginas já baixadas pela coleta).
- transfermarkt: https://www.transfermarkt.com/liga-dominicana-de-futbol/gesamtspielplan/wettbewerb/DOM1/saison_id/<ano-1> (DO1P, DOMP).
- Wikipédia es: https://es.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol_<ano> ; https://es.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol ;
  https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Rep%C3%BAblica_Dominicana ; páginas dos clubes (Moca_FC, Jarabacoa_FC,
  CBA_Santo_Domingo_F%C3%BAtbol_Club, Delfines_del_Este_FC, Club_Atl%C3%A9tico_Pantoja, Atl%C3%A9tico_Vega_Real).
- Wikipédia en: https://en.wikipedia.org/wiki/Don_Bosco_Jarabacoa_FC ; https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Republica_Dominicana ;
  https://en.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol
