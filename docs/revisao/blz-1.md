# Revisão: Campeonato Belizenho (`blz-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo BLZ1. Revisei o pacote do commit 56be6d25 (23/12, "Coleta CONCACAF: pendências da
revisão (reconferência de 15/12 e adendos de 16/12)").

Achados com prefixo `BLZ1`: 15 no total.
- Abertos: 12, sendo 1 alto, 6 médios e 5 baixos.
- `nao-e-erro`: 3.

**A blz-1 não está no banco nem no site.** A competição não existe no `db/futebol.db`, e
https://clubeanalitico.pages.dev/dados/blz-1.js devolve a página inicial. Nada desta revisão está no ar. O teste de carga numa cópia
do banco, que já apaguei, deu "55 edições, 2908 jogos, 63 clubes novos -> OK", com dois avisos: 14 clubes sem cidade e 1 confronto
com dois jogos no mesmo dia (2003, já explicado pela coleta).

**Resumo.** Os títulos e os jogos estão certos:
- **campeões e vices:** batem com a Wikipédia en em todas as edições que ela tem. São os 26 títulos e os 26 vices da Premier League
  of Belize (2012 a 2025/26) e os 20 campeões da BPFL (1991-92 a 2010-11);
- **jogos:** batem 408 dos 414 jogos casados com as páginas de temporada da en.

Os problemas estão em outros pontos:
- **rebaixados:** faltam 3, em 2001/02 e 2003;
- **identidade de clubes:** há três pares que duas fontes ligam e a coleta separou: La Victoria e Nizhee Corozal, os dois Benque e
  Toledo Ambassadors e Freedom Fighters;
- **Super League of Belize:** é uma liga paralela (2006 a 2011), e o código a chama de "2ª divisão";
- **artilheiros:** são de uma fonte só (D-75).

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs:
  - 55 edições, 4 delas sem jogos;
  - 2.908 jogos (2.860 com placar) e 8.729 gols, 2.098 deles com autor;
  - 63 clubes, 404 linhas de classificação e 4 rebaixados.
- Gols: nenhum jogo tem mais autores que gols (`revisao/BLZ1/clubes_e_gols.py`, saída `.txt`). Há dois autores com lixo no nome
  (**BLZ1-010**, baixa).
- Varredura do pacote (`revisao/BLZ1/varredura_pacote.py`, saída `varredura.txt`). Os avisos que deu:
  - jogos de 2010 Apertura, 2013 Apertura e 2014 Apertura com data fora dos anos da edição: o `ano_fim` está errado (**BLZ1-011**,
    baixa);
  - clube com 2 jogos no mesmo dia: 1999/00 (Belmopan) e 2003 (Jacintoville e San Pedro Sea Hawks) são as datas da página, já
    explicadas;
  - "Final com jogos demais" em 2018 Clausura: é a final anulada e a final que vale, na mesma fase, como a coleta explicou. As fases
    estão certas: o Verdes 3-0 BDF da semifinal foi anulado, o jogo de 16/05 refeito, e a final BDF x Belmopan vale;
  - "pontos fora de ordem" em 2005/06 e 2009 Clausura: é a fase alcançada (D-02).

## A. Edições, escopo e títulos
- **Ligas e escopo.** Não há ano com duas ligas no escopo ao mesmo tempo. As datas dos jogos mostram que as edições seguidas não se
  sobrepõem:
  - 2005/06 (setembro a janeiro), 2006 (fevereiro a junho), 2006/07 (agosto a novembro) e 2007 (fevereiro a junho);
  - de 2002/03 a 2004 a BPFL dissidente entra e o torneio "A" da federação fica fora, como no escopo A;
  - o "2006" da BPFL é "2006/07", que é o rótulo que a en também usa ("2006–07: FC Belize");
  - o Opening de AAAA/AA+1 é "AAAA Apertura" e o Closing é "AA+1 Clausura", e a sequência bate com a en, temporada por temporada;
  - 2021 Apertura e 2022 Clausura são o FFB Top League, campeão Verdes e vice Altitude nas tabelas da en.
- **Super League of Belize** (**BLZ1-008**, baixa, decisão BLZ1-D1): foi uma liga não filiada à federação, de 2006 a 2011, que se
  fundiu com a BPFL para criar a Premier League of Belize.
  - Em 2011 ela foi completa (Placencia Assassin campeão, 68 jogos), enquanto a BPFL ficou com 4 clubes e foi abandonada;
  - o código a chama de "2ª divisão";
  - a RSSSF não a conta. A recomendação é deixá-la fora e só trocar o texto.
- **Campeões e vices** (**BLZ1-013**, `nao-e-erro`):
  - Wikipédia en, Premier League of Belize: os 26 campeões e os 26 vices de 2012 a 2025/26 são iguais, e o 2019/20 Closing está
    abandonado nas duas;
  - Wikipédia en, Belize Premier Football League: os 20 campeões de 1991-92 a 2010-11 são iguais na sequência;
  - **BLZ1-009** (baixa): a en tem um título só, "1991–92", ligado à temporada de 1991, onde o pacote, seguindo a RSSSF, tem dois
    títulos do La Victoria (1991, contra o Cemcol Milpros, e 1991/92, contra o Yabra). Fica a RSSSF, porque são duas finais
    diferentes, mas é preciso conferir no Amandala;
  - o 2026 Apertura (Verdes 1-1 e 3-1 Napoles, pela RSSSF de 21/12) não tem 2ª fonte. A busca achou só a pré-temporada e a liga
    feminina;
  - 2011 e 2020 Clausura estão abandonados, sem campeão e sem vice (D-31), como a RSSSF e a en.

## B. Classificação
- Tabelas da fase regular contra as páginas de temporada da en (`revisao/BLZ1/wiki_temporadas.py`, saída `.txt`). Bateram 76 de 83
  linhas:
  - em 2010 Apertura, as 5 diferenças são só os 3 gols dos W.O. contra o San Pedro Sea Dogs, que desistiu: a en conta o W.O. sem
    gols, e a RSSSF e o pacote com 3-0;
  - em 2014 Clausura, 2 linhas diferem em 1 gol (Belmopan e FC Belize), sem 3ª fonte.
- As 4 tabelas que a coleta deu como divergentes (1998/99, 2000/01, 2003 e 2005/06) têm explicação na ficha. Não há fonte nova para
  esses anos.
- **BLZ1-001** (alta): em 2003, o Jacintoville United caiu e não está marcado. A nota está na página da temporada seguinte (belize04a:
  "Jacintoville United (Punta Gorda) Relegated 2003").
- **BLZ1-002** (média): em 2001/02, o Lazio e o Acros perderam o "Relegation Tournament", a liga foi reduzida a 8 clubes e "San
  Pedro qualified for 1st level 2002/03". A página não escreve "relegated" para os dois.
- Os outros rebaixados (Southern United em 1998/99, Juventud Benqueña e San Pedro Dolphins em 2000/01 e Jacintoville em 2001/02)
  conferem com as linhas "Relegated". A liga é de franquias: as outras saídas de clubes são desistências, sem rebaixamento.

## C. Jogos
- Contra a Wikipédia en, nas páginas de temporada 2010–11, 2013–14, 2016–17, 2018–19, 2021–22 e 2022–23 (**BLZ1-014**,
  `nao-e-erro`), há 414 jogos casados pela matriz de resultados:
  - 408 são iguais;
  - 2 são de 2023 Clausura. O pacote tem o jogo abandonado ou não jogado e o jogo refeito, e a tabela da en fecha com o pacote;
  - **BLZ1-007** (média): os outros 4 são dois pares com o mando trocado, Freedom Fighters x FC Belize em 2016 Apertura e Police x
    Belmopan em 2017 Clausura. As tabelas ficam iguais, e não há 3ª fonte.
- Por década:
  - anos 2010 e 2020: 414 jogos com 2ª fonte;
  - antes de 2010: sem 2ª fonte de jogos. A en não tem resultados da BPFL antiga.

## D. Artilheiros
- **BLZ1-006** (média, D-75): os 3 artilheiros do pacote vêm da contagem dos gols com autor (2003, 2007 e 2007/08). As outras fontes
  não batem com a contagem:
  - em 2007/08, a página belize08 dá "Topscorer: 16 Jeromy James", e a contagem dá 17;
  - a en dá 2007–08 Daniel Jimenez 19, 2006–07 Deon McCaulay 19 e 2003–04 Kenton Galvez 11.

  Nenhuma edição tem duas fontes que se conferem.

## E. Clubes
- Nenhum dos 63 nomes colide com clube do banco ou de outro pacote. Os homônimos já levam "(Belize)".
- **BLZ1-003** (média, decisão BLZ1-D2): La Victoria e Nizhee Corozal. A lista de fundações da RSSSF e o artigo da en dizem que o
  Nizhee Corozal foi "founded as La Victoria FC" em 1985.
- **BLZ1-004** (média, decisão BLZ1-D3): os dois Benque. A en liga o Benque Viejo United de 2005/06 ao Benque DC United de 2008, e o
  de 2022 em diante jogou com a licença do Police United.
- **BLZ1-005** (média, decisão BLZ1-D4): Toledo Ambassadors e Freedom Fighters.
  - A RSSSF escreve "possibly new name for Paradise Freedom Fighters", e na en "Toledo Ambassadors" redireciona para Valley Pride
    Freedom Fighters;
  - os anos se encaixam.
- **BLZ1-012** (baixa): a lista de fundações da RSSSF contradiz três identidades da coleta. Ficam as notas diretas das páginas de
  temporada:
  - "San Pedro Dolphins founded as San Pedro Turquoise";
  - "Corozal Victory founded as Sagitun";
  - "Kulture Yabra dissolved 2004", mas o clube aparece em 2005.
- Identidades certas (**BLZ1-015**, `nao-e-erro`):
  - Altitude separado do Placencia Assassins: a en diz que o Altitude FC, fundado em 2013, jogou 2018–19 com a franquia arrendada do
    Placencia;
  - Belmopan Bandits = Internacional FC = Belmopan FC: a en;
  - Verdes = Real Verdes = Hankook Verdes: a en e a RSSSF;
  - o Corozal FC dos anos 1990 fica como La Victoria, que é o que as notas de 1999/00 e 2001/02 dizem.

## F. Painel
- Não se aplica: a blz-1 não está no site. Pela regra de 16/12, ela só entra depois do BLZ1-001 e das decisões BLZ1-D2 a D4.

## Perguntas ao Guilherme
1. **BLZ1-D1** A Super League of Belize (2006 a 2011, não filiada à federação) entra? Recomendação: B, fica fora. Só se troca o texto
   "2ª divisão" (BLZ1-008).
2. **BLZ1-D2** O La Victoria é o Nizhee Corozal? Recomendação: A, juntar (BLZ1-003).
3. **BLZ1-D3** O Benque Viejo DC United de 2008 é o Benque Viejo United de 2005/06 e 2006? E o de 2022? Recomendação: A, juntar o de
   2008 com o de 2005/06 e manter o de 2022 separado (BLZ1-004).
4. **BLZ1-D4** O Toledo Ambassadors é o Freedom Fighters? Recomendação: A, juntar com nota (BLZ1-005).

Opções e provas: `SCRATCH/RC6/decisoes_BLZ1.md`.

## Fontes
- **RSSSF** (base da coleta, em `data/coleta/blz-1/rsssf/`): https://www.rsssf.org/tablesb/belizechamp.html e as páginas belize02,
  belize04a, belize08, belize91, belize2011 e belize2016. Fonte nova: https://www.rsssf.org/tablesb/belizefound.html.
- **Wikipédia en:**
  - ligas: https://en.wikipedia.org/wiki/Premier_League_of_Belize ; Belize_Premier_Football_League ; Super_League_of_Belize ;
    2011_Super_League_of_Belize;
  - temporadas: 2010–11_Belize_Premier_Football_League, 2013–14, 2016–17, 2018–19 e 2022–23_Premier_League_of_Belize, e
    2021–22_FFB_Top_League;
  - clubes: Nizhee_Corozal, Benque_D.C._United, Toledo_Ambassadors, Altitude_FC_(Belize), Belmopan_FC, Verdes_FC e
    Placencia_Assassins_FC.
- **Sem uso:**
  - a Wikipédia es (Liga Premier de Belice), que cita a RSSSF e só tem os títulos desde 2012 (ela não seria uma fonte independente);
  - o Amandala, que a busca não achou para os casos em dúvida.
- O cache está em `data/cache/revisao/BLZ1/`, e os scripts em `revisao/BLZ1/`: varredura_pacote, clubes_e_gols, wiki_temporadas e
  gera_csv.
