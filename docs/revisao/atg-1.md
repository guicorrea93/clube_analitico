# Revisão: Campeonato Antiguano (`atg-1`)

Data: 16/12/2026 (1ª revisão). Revisor: grupo ATG1. São 25 achados com o prefixo `ATG1`: 1 alto, 10 médios, 9 baixos abertos e 5
`nao-e-erro`. Revisei o pacote do commit a73b43a4 (16/12, "Coleta CONCACAF: Campeonato Antiguano (atg-1), 53 edições"). O banco
local já tem a carga e é igual ao pacote: 53 edições, 2.328 jogos, 308 linhas de classificação e 1.360 gols com autor. **A atg-1
não está no site**: https://clubeanalitico.pages.dev/dados/atg-1.js devolve a página inicial, e não há `painel/dados/atg-1.js`.
Nada desta revisão está no ar.

**Resumo.** Os títulos e os placares estão certos:
- os 49 campeões que a Wikipédia en lista batem com o pacote. Os de 1961, 1962 e 1967 só a RSSSF dá;
- campeão e vice de 2007/08 a 2025/26 batem com a soma dos jogos do ogol, que a coleta baixou e só usou para os escudos;
- 1.524 de 1.558 placares iguais ao ogol;
- 87 de 92 linhas iguais às tabelas da Wikipédia en.

Os problemas estão em cinco pontos:
- **rebaixados.** Faltam 10, em 1997/98, 1998/99, 1999/00, 2002/03 e 2022/23 (**ATG1-001**, alto). É o defeito do CUB1-002 herdado;
- **identidade de clubes.** A própria RSSSF diz "Celtics (formerly Goldsmitty and Smitty)" e "Villa Lions were renamed Aston
  Villa". O pacote separa esses clubes;
- **jogos.** Ficaram de fora os 15 empates "drw" e dois W.O. A nota de várias linhas trocou observações e 3 datas (GUY1-003
  herdado). A 2011/12 está sem jogos, e o ogol tem os 90;
- **classificações.** A de 1997/98 tem 4 linhas, e a de 1999/00 tem os números dos 4 primeiros incompletos;
- **artilheiros.** Faltam 7 artilheiros com duas fontes.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 53 edições (27 sem jogos), 2.328 jogos (2.262 com placar), 7.663 gols, 1.360 com autor,
  48 clubes, 0 artilheiros e 53 rebaixados. Em nenhum jogo os autores somam mais que o placar (`revisao/ATG1/clubes_e_gols.py`).
- Pacote x banco (`revisao/ATG1/pacote_banco_site.py`, saída `.txt`): iguais em edições, campeão e vice, jogos (contando fase e
  grupo), classificação e gols. O país novo, ATG (CONCACAF), está no banco. Não há painel nem site para comparar.
- Varredura de tela adaptada ao pacote (`revisao/ATG1/varredura_pacote.py`, cópia do PUR1; saída `varredura.txt`). Não achou clube
  contra ele mesmo, jogo repetido nem campeão fora do 1º lugar. Os avisos:
  - 27 edições só com o campeão ou só com a tabela: esperado;
  - 1997/98 e 1998/99 com clubes que jogaram e estão fora da tabela (**ATG1-004**);
  - "pontos fora de ordem" em 1999/00: é a fase alcançada (D-02), está certo;
  - "Final com 4 jogos" em 1999/00: duas finais abandonadas e duas jogadas, está certo;
  - 3 clubes com 2 jogos no mesmo dia em 04/01/2002, do intervalo "[Jan 4-7]" (**ATG1-013**);
  - 260 pares com o mesmo mando repetido. O ogol também repete, porque os jogos são em campo neutro (abaixo, C).
- Textos da ficha (**ATG1-017**, baixa):
  - "No banco: ainda não";
  - "menos jogos que o esperado", quando são jogos a mais (DOM1-015);
  - "2 pontos por vitória até 1989/90", e o relatório diz 3;
  - só 1999/00 com fases;
  - 2019/20 "sem tabela".

## A. Edições e títulos
- As 53 edições são os 52 títulos da lista da RSSSF (`antigchamp.html`) e o 2019/20, abandonado (escopo A aprovado em 16/12). Ficam
  fora 1968 ("not awarded"), os anos "not known", 2020/21 e 2021/22 ("not held") e 2026/27 (em andamento).
- Campeões contra a Wikipédia en (https://en.wikipedia.org/wiki/Antigua_and_Barbuda_Premier_Division):
  - 49 de 49 iguais. A en começa em 1969, e o 1961 (Atomic), o 1962 (Arsenal) e o 1967 (Pan Am Jets) só têm a RSSSF (`antig61`);
  - a contagem de títulos também bate (Empire 13, Parham 6, Bassa 5, SAP 4...).
- Vices de 2007/08 a 2025/26: 18 de 18 iguais ao 2º da soma dos jogos do ogol, e os de 2010/11 a 2019/20 também iguais ao 2º das
  tabelas da en. Os de 1974/75 a 2006/07 só a RSSSF tem.
- 2019/20: sem campeão nem vice (D-31), como a nota "no champions declared, no clubs relegated". A classificação é a "Table at
  abandonment", 10 de 10 linhas iguais (**ATG1-021**, `nao-e-erro`).
- **ATG1-010** (media): a RSSSF dá dados das edições só com o campeão que o pacote não tem:
  - o vice de 1983 é o Empire, "losing out to Lion Hill Spliff on goal difference";
  - o 3º de 1984/85 é o Tryum;
  - os rebaixados de 1983/84 (Empire: "first relegated in 1984"), 1985/86 e 1994/95 (Tryum, nas duas).

## B. Classificação
- Wikipédia en (Sports table das páginas de temporada) contra o pacote (`revisao/ATG1/wiki_tabelas.py`, saída `.txt`): 87 de 92
  linhas iguais em 2010/11, 2011/12, 2014/15 a 2019/20 e 2025/26 (**ATG1-023**, `nao-e-erro`). De 2022/23 a 2024/25 a en não tem
  página.
- D-02 e D-74:
  - 1999/00: a ordem pela fase alcançada está certa;
  - 2022/23 a 2024/25: a classificação é a "Overall Final Table" da página, que soma a fase regular e a fase final, como manda a
    D-74 A;
  - a fase final, em grupos, ficou dentro da "Fase única", sem grupo (**ATG1-012**, baixa).
- Ajustes de pontos: os 3 conferem com a página. O Parham e o English Harbour perderam 3 em 2004/05, e o Liberta 6 em 2022/23.
- **ATG1-001** (alta): faltam 10 rebaixados, e os 53 marcados batem com a página.
  - 1997/98: Swamp e Hoppers ("Relegated" na tabela). Os dois nem estão na classificação;
  - 1998/99: Attackers e Glanvilles ("Relegated: Attackers, Glanvilles");
  - 1999/00: o Liberta ("[Bassa and Liberta relegated"). O Bassa voltou pela "Qualifying Playoff 2000";
  - 2002/03: Freemansville, Villa Lions, Liberta e Lion Hill. A liga passou de 10 para 8 clubes, e a página só marca com a linha;
  - 2022/23: o Liberta, 16º. A página diz "the bottom-2 are relegated".

  É o defeito do CUB1-002/LBY1-001: a marca só vem do "Relegated" na linha da tabela. Não herdou o de `rebaixados_do_ano()`:
  nenhum marcado joga a 1ª no ano seguinte.
- **ATG1-004** (media): a classificação de 1997/98 tem só 4 linhas. A página dá:
  - o English Harbour com 18 jogos e 29 pontos;
  - o Swamp, 9º (18 J, 17 pts), e o Hoppers, 10º (16 J, 8 pts), os dois rebaixados.

  A de 1998/99 precisa das linhas dos 2 rebaixados.
- **ATG1-005** (media): em 1999/00 os 4 da 2ª fase somam os jogos do pacote, sem os "drw" e o W.O. do Parham. Pelas tabelas da
  página, os números certos são:
  - Empire: 18 J, 14-4-0, 46 pts (hoje 17 J e 45 pts);
  - English Harbour: 18 J, 8-4-6, 28 pts (hoje 16 J e 26);
  - Jennings: 16 J, 21 pts (hoje 15 J e 20);
  - Parham: 16 J, 5-5-6, 20 pts (hoje 14 J e 16).

  A ordem não muda.
- **ATG1-019** (baixa, ATG1-D4): em 2000/01 a página anula a queda do Police e do Lion Hill, mas os dois não jogam 2001/02.
  Recomendação: sem a marca, com a contradição na observação.
- **ATG1-014** (baixa): em 1997/98 a linha "Parham Ppd English Harbour" virou o nome do grupo da tabela publicada.
- **Código comum (ATG1-025, `nao-e-erro`).** Não herdou estes defeitos em caso concreto:
  - `rebaixados_do_ano()`: as frases negadas de 2000/01 e "all clubs remain at former level" não marcaram;
  - `d02()`: não há fase "Desempate";
  - NIVEL_FASE;
  - "Finale";
  - mata-mata lido como liga.

  Herdou: a marca de rebaixado só pela linha (ATG1-001), a nota de várias linhas (ATG1-008), os empates "drw" fora (ATG1-006) e o
  intervalo de datas (ATG1-013).

## C. Jogos
- Fonte nova: o ogol, do cache da coleta (`data/cache/ogol-atg-1/`, 17 temporadas, de 2007/08 a 2025/26). O script é
  `revisao/ATG1/comparar_ogol.py`, com a saída `.txt` e a versão `_7dias.txt`, e `ogol_tabelas.py` soma as tabelas.
  - 1.558 jogos casados e 1.524 placares iguais (**ATG1-022**, `nao-e-erro`). As 34 diferenças:
    - 3 W.O. ou decisões de tribunal, em que o ogol dá o placar de campo;
    - 19 em 2024/25: a soma do ogol não fecha com nenhum dos 14 clubes, e o TNT Sports (fonte nova) dá os 6 jogos da rodada 20 iguais
      ao pacote;
    - 9 em 2022/23 e 2023/24: a tabela da RSSSF fecha com o pacote;
    - 2 Old Road x Parham (2012/13 e 2014/15), só no ogol; em 2014/15 a tabela da en fica com a RSSSF;
    - o SAP x Urlings de 2014/15 (**ATG1-020**, baixa): o ogol e a tabela da en dão 3-2, e a RSSSF 4-2.
  - Mandos: há 70 trocados. O ogol também repete pares (40 em 2007/08), e a en de 2011-12 diz "All games are played at the Antigua
    Recreation Ground": o mando é nominal.
  - Datas: o ogol erra o dia nas temporadas antigas (em 2009/10, todas com -1) e não serve para data. De 2019/20 em diante, 478 de
    620 iguais e 134 com +1 dia (jogo noturno).
- Por década:
  - anos 1990 (107 jogos, 1997/98 a 1999/00) e 2000 a 2006/07 (cerca de 600 jogos): sem 2ª fonte. Só a RSSSF tem, e o ogol começa em
    2007/08;
  - 2007/08 a 2009/10: 255 jogos conferidos no ogol;
  - anos 2010 (2010/11 a 2019/20, sem 2011/12): 767;
  - anos 2020: 540.

  No total, 1.562 jogos distintos. Os 6 do TNT também estão no ogol.
- **ATG1-009** (media, ATG1-D3): a 2011/12 está só com a tabela. O ogol tem os 90 jogos, e a soma bate com a tabela da RSSSF em 7
  dos 10 clubes (os outros 3 diferem em 1 gol). A recomendação é importar, como na D-78.
- **ATG1-006** (media): ficaram fora 15 empates "drw": 7 em 1999/00, 5 em 2000/01, 1 em 2001/02 e 2 em 2002/03. O recado só cita
  1999/00 e 2002/03. As vitórias "bt"/"lt" entram como W.O. com o vencedor; os empates deveriam entrar do mesmo jeito.
- **ATG1-007** (media): dois W.O. do Parham sobre o Liberta estão sem placar e sem vencedor:
  - 1998/99, que a página dá como "awarded 2-0 to Parham";
  - 1999/00, em que a tabela do grupo conta a vitória.
- **ATG1-008** (media), nota de várias linhas (GUY1-003 herdado):
  - 5 jogos com a nota do jogo de cima;
  - 8 notas cortadas;
  - em 2014/15 a linha "[Jan 25]" virou nota, e Ottos Rangers x Old Road, Hoppers x Urlings e SAP x Parham ficaram com 24/01. O
    ogol dá 25/01.
- **ATG1-013** (baixa): os intervalos de datas "[Nov 26-30]" (1997/98) e "[Jan 4-7]" (2001/02) ficaram com o 1º dia. Em 1997/98, 12
  jogos foram para a "rodada 12".

## D. Artilheiros
- **ATG1-011** (media): o pacote não tem artilheiros. A página da RSSSF e a Wikipédia en se conferem (D-75) em 7 temporadas:
  - 2000/01: Whyte, 21;
  - 2001/02: Whyte, 26;
  - 2002/03: Rackley Thomas, 20;
  - 2004/05: Peter Byers, 18;
  - 2006/07: Ranjae Christian, 15;
  - 2008/09: Stefan Smith, 17;
  - 2024/25: Raheem Deterville, 19.

  Outras 9 temporadas só a en tem.
- Autores de gols: 1.360, onde a RSSSF dá (2003/04 a 2010/11, menos 2006/07).

## E. Clubes
- Os 48 nomes só colidem com eles mesmos no banco. Os homônimos levam o país: Aston Villa, Police e West Ham (Antígua).
- Identidades certas (**ATG1-024**, `nao-e-erro`), pela D-29 a e pelo caso Pas Hamedan:
  - Parham FC = J and J Construction (RSSSF e en);
  - Pan Am Jets = Arsenal (troca de nome);
  - Liberta FC dos anos 1980 separado do Liberta Black Hawks (RSSSF [*7]; a en diz "founded in 1991");
  - Goldsmitty = Smitty (antig2011);
  - Jennings Grenades = Grenades, separado do Jennings United, porque os dois jogam no mesmo ano. O "Grenades FC" do ogol em 2008/09
    é o Jennings United, erro do ogol;
  - Rolce Jets, La Valbonne Antejets e Benjies Freeman's Village (1974/75) separados, porque não há prova.
- Achados de identidade com prova (média, cada um com uma decisão):
  - **ATG1-002** (ATG1-D1): Celtics = Smitty. A antig2012 diz "Promoted: Celtics (formerly Goldsmitty and Smitty)", e o ogol chama
    o clube de "Goldsmitty Celtic". O recado da coleta diz o contrário: que a RSSSF não liga os dois;
  - **ATG1-003** (ATG1-D2): Villa Lions = Aston Villa. A antig2017 diz "Villa Lions were renamed Aston Villa", e a en diz "Football
    Club Aston Villa or Villa Lions", fundado em 1968, com os títulos de 1983-84 e 1985-86. O Aston Villa de 1974/75 está ligado ao
    de 2018/19 sem prova (parte b).
- Baixos:
  - **ATG1-015**: faltam os nomes de época "Arsenal" (1962) e "J and J Construction" (1989/90), e a lista da RSSSF está rotulada
    como "wikipedia" no clubes.csv;
  - **ATG1-016**: faltam cidades: Swamp (Old Road), West Ham (Point) e Aston Villa (St. John's).
- Escudos e bandeira (**ATG1-018**, baixa, banco-painel): falta a bandeira, e o banco tem 0 escudos. Os 29 que já estão em
  `data/escudos/` foram conferidos na folha de contato (`revisao/ATG1/folha_escudos.py`) e parecem certos.

## F. Painel
- Não se aplica: a atg-1 não está no site. Pela regra de 16/12, ela só entra depois do alto ATG1-001. Os textos da ficha estão no
  ATG1-017.

## Perguntas ao Guilherme
1. **ATG1-D1:** juntar o Celtics (2012/13) ao Smitty/Goldsmitty? (rec.: A, juntar; ATG1-002)
2. **ATG1-D2:** a) juntar o Villa Lions ao Aston Villa (Antígua)? b) o Aston Villa de 1974/75 fica no mesmo clube? (rec.: a) A;
   b) A, com a dúvida na observação; ATG1-003)
3. **ATG1-D3:** importar os 90 jogos de 2011/12 do ogol, com a tabela da RSSSF como classificação? (rec.: A; ATG1-009)
4. **ATG1-D4:** 2000/01, Police e Lion Hill sem a marca de rebaixado, com a contradição na observação? (rec.: A; ATG1-019)

Detalhes, opções e provas: entregas do grupo ATG1 (achados e decisões) e `revisao/ATG1/`.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tablesa/antigchamp.html e antigAA/antigAAAA.html, nas páginas da coleta em
  `data/coleta/atg-1/rsssf/`.
- Wikipédia en: https://en.wikipedia.org/wiki/Antigua_and_Barbuda_Premier_Division ; as páginas de temporada de 2010-11 a 2025-26;
  https://en.wikipedia.org/wiki/F.C._Aston_Villa_(Antigua_and_Barbuda) ; https://en.wikipedia.org/wiki/Liberta_F.C. O cache está
  em `data/cache/revisao/ATG1/`.
- ogol, do cache da coleta: `data/cache/ogol-atg-1/*.json` (https://www.ogol.com.br/jogo/...).
- TNT Sports (fonte nova, só a rodada aberta na página): https://www.tntsports.co.uk/football/antigua-premier-league/2024-2025/calendar-result.shtml
- Sem uso:
  - Soccerway: tem a liga, mas a página é montada por script;
  - Antigua Observer: não achei as notícias dos jogos em dúvida.
