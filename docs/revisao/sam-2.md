# Revisão: Segunda Divisão Samoana (`sam-2`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo SAM2. Achados com prefixo `SAM2`: 6 no total, sendo 1 baixo aberto e 5
`nao-e-erro`. Revisei o pacote do commit 0c2fd677 (23/12, "Coleta Oceania: fase 3, sete segundas divisões").
**A sam-2 não está no banco local nem no site**: https://clubeanalitico.pages.dev/dados/sam-2.js devolve a página inicial, e
não há `painel/dados/sam-2.js`. O teste de carga deu "sam-2: 13 edições, 288 jogos, 24 clubes novos -> OK".

**Resumo.** O pacote segue a RSSSF fielmente, e os pontos de dúvida do recado se resolvem:
- **2020:** o campeão já não vem só do jornal. O site da federação (footballsamoa.ws, 05/12/2020) dá os mesmos 4 primeiros
  e diz que o Lupe o le Soaga ganhou a Premier e a First Division. A leitura de time B está certa;
- **2016:** a tabela estranha é da própria fonte, que avisa do erro. Ela fica como está (D-44), e o título não muda o
  acesso;
- **2014/15:** a tabela tem 10 das 11 rodadas, mas o Vaiusu já não podia ser alcançado.
Há 2ª fonte do campeão em 4 edições: 2010/11, 2017, 2018 e 2020. O único defeito aberto são 6 clubes com 2 jogos no mesmo
dia em 2010/11, que vêm das datas da página.

## Pacote (números da ficha)
- Os números conferem: 13 edições, 288 jogos, 1.373 gols e 49 clubes (24 novos). Não há gols com autor, cartões nem
  artilheiros.
- Varredura (`revisao/SAM2/varredura_pacote.py`, saída `varredura.txt`):
  - "na classificação sem jogar" e "fase sem jogos" nas 10 edições sem jogos: é o esperado;
  - 2021, "num_clubes 12 x 9": a tabela revisada exclui o USP B, o Alamagoto e o Sogi B (decisão da coleta, d);
  - 2023 sem classificação: D-31;
  - **SAM2-005** (baixa): clube com 2 jogos no mesmo dia em 2010/11.

## A. Edições e títulos
- **SAM2-001** (`nao-e-erro`), 2020. A federação dá "1st Place: Lupe o le Soaga; 2nd USP; 3rd Lion of Judah; 4th Faleasi'u
  SC", e a foto diz "Champions for Premier Women's, Premier Men's and First Division – 2020". O principal ganhou a sam-1 de
  2020, então o da 2ª é o B. O artilheiro (Fredly Nipiko) agora tem 2 fontes, mas nenhuma dá o número de gols: fica na
  observação.
- **SAM2-002** (`nao-e-erro`), 2ª fonte nos sites da federação:
  - 2010/11: "Vaimoso SC won the SamoaTel First Division" (17/03/2011);
  - 2017: Lupe o le Soaga 1º, Sogi 2º e Moata'a 3º, com o Lupe também campeão da Premier (08/01/2018).
  As outras 8 edições com campeão (1984, 2001, 2004, 2012/13, 2014/15, 2016, 2021 e 2022) só têm a RSSSF. A Wikipédia e o
  ogol não têm a 2ª divisão de Samoa.
- 2023 sem campeão, com os dois grupos: D-31, como está.
- **SAM2-006** (`nao-e-erro`), coerência com a sam-1:
  - nenhum clube está nas duas na mesma temporada;
  - os 25 clubes em comum têm o nome e a cidade da sam-1;
  - quem sobe está na sam-1 do ano seguinte em todas as edições com acesso conhecido (`revisao/TGA2/entre_niveis_sam-2.txt`).

## B. Classificação
- **SAM2-003** (`nao-e-erro`), 2016. É a "Reported Final Table" da RSSSF, com o aviso da própria página: há 2 derrotas a mais
  que vitórias, o saldo do Vaitele-Uta B é absurdo e a soma dos empates também é ímpar. O Togafuafua leva o título no saldo
  (+30 x +15), e os dois sobem pelo playoff.
- **SAM2-004** (`nao-e-erro`), 2014/15. São 10 rodadas de 11, e o Vaiusu tem 28 pontos contra 23 do 2º.
- 2018: os 3 excluídos estão em 14º a 16º, com a nota. Os 16 clubes fecham com os 120 jogos.
- 2021: a classificação é a tabela revisada, e a original está na observação. A regra para os excluídos é diferente da
  asa-2 de 2015 (ver ASA2-004).

## C. Jogos
- Os jogos de 2004, 2010/11 e 2018 são todos da RSSSF, e a soma fecha com as tabelas. Não há 2ª fonte de jogos: a Wikipédia,
  o ogol e o Soccerway não têm a 2ª de Samoa. Nenhuma década tem amostra independente, e isso é limite da fonte.
- Os W.O. de 2004 ("no goals are awarded") são W.O. de verdade, de clubes que não compareceram. Estão certos.
- **SAM2-005** (baixa), 2010/11. O Fa'atoia United (01/09/2010 e 01/02/2011), o Kiwi B (18/09/2010), o Moata'a B (03/02/2011)
  e o Lupe ole Soaga (02/02 e 07/02/2011) têm 2 jogos no mesmo dia. São as datas da página. A sugestão é anotar como data
  duvidosa.

## D. Artilheiros
- Não há, e está certo: o de 2020 não tem o número de gols.

## E. Clubes
- One Way Wind = Moamoa Roosters: RSSSF samoa2016, "One Way Wind (Moamoa) were renamed Moamoa Roosters". "YVAM" = YWAM é erro
  de digitação.
- O Lion of Judah de 2020 é o da Premier de 2021. O "newly formed" da RSSSF de 2021 cabe num clube criado em 2020.
- O Marist Saint Joseph é novo, e não foi juntado a nenhum Marist: sem prova de continuidade, pelo caso Pas Hamedan.
- Os 24 clubes novos não colidem com nomes do banco, nem sem acento.

## F. Painel
- Não se aplica: não está no banco nem no site.

## O que não deu para conferir
- Os jogos das 10 edições sem jogos, os playoffs de acesso e as tabelas de 1984, 2001, 2012/13, 2017 e 2020: nenhuma fonte
  tem.
- A 2ª fonte do campeão em 8 edições.

## Perguntas ao Guilherme
Nenhuma.

## Fontes
- RSSSF, a base da coleta: https://www.rsssf.org/tabless/samoa2011.html, samoa2015.html, samoa2016.html, samoa2021.html etc.
  (cópias em `data/coleta/sam-2/rsssf/`).
- Federação, a fonte nova:
  - https://www.footballsamoa.ws/upolu-senior-league-a-success/ (2020);
  - https://www.footballsamoa.ws/faatoia-and-lupe-ole-soaga-dominate/ (2017);
  - https://www.footballsamoa.ws/archives-153/ (2010/11).
- Samoa Observer (o da coleta): https://www.samoaobserver.ws/category/sport/75329
