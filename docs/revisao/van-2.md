# Revisão: Liga de Port Vila, 2º nível de Vanuatu (`van-2`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo VAN2. Achados com prefixo `VAN2`: 9 no total, sendo 2 médios, 2 baixos
abertos e 5 `nao-e-erro`. Revisei o pacote do commit 0c2fd677 (23/12, "Coleta Oceania: fase 3, sete segundas divisões").
**A van-2 não está no banco local nem no site**: https://clubeanalitico.pages.dev/dados/van-2.js devolve a página inicial, e
não há `painel/dados/van-2.js`. Nada desta revisão está no ar. O teste de carga deu "van-2: 17 edições, 1011 jogos, 10 clubes
novos -> OK".

**Resumo.** Os títulos e os jogos estão certos:
- campeões e vices batem com a Wikipédia en em 16 de 16 edições, e os campeões com o ogol em 9 de 10;
- há uma fonte nova, que a coleta não baixou: o ogol da liga de Port Vila ("Liga Vanuatu", 1748). Nele, 841 de 845 placares
  são iguais ao pacote;
- o Siaraga de Port Vila e o de Luganville são mesmo dois clubes: em 2020/21, os dois jogaram cada um a sua liga.

Os problemas estão em quatro pontos:
- **um rebaixado que falta:** o Seveners United, em 2012/13 (decisão VAN2-D1);
- **uma edição sem jogos que o ogol cobre:** 2011/12;
- **a ordem de dois clubes em 2022/23**;
- **o "bt/lt" gravado como W.O.**

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 17 edições (1 sem jogos), 1.011 jogos, 3.201 gols (107 com autor), 20 clubes,
  24 rebaixados em 14 edições e 1 ajuste de pontos (Ifira Black Bird, -1 em 2018/19).
- Os autores nunca passam do placar (107 gols conferidos).
- Varredura de tela adaptada ao pacote (`revisao/VAN2/varredura_pacote.py`, saída `varredura.txt`). Não achou clube contra
  ele mesmo, jogo repetido na mesma data, clube com 2 jogos no dia, campeão fora do 1º lugar nem posição repetida. Os
  avisos que deu:
  - "mesmo mando repetido" (60 casos): a página não dá o mando, os jogos são em Port Vila e o ogol tem a mesma ordem. Não é
    erro;
  - 2011/12 sem jogos: **VAN2-002**;
  - 2022/23, "pontos fora de ordem": **VAN2-003**.

## A. Edições e títulos
- **VAN2-006** (`nao-e-erro`), campeões e vices:
  - Wikipédia en ("Port Vila Football League", que cita a RSSSF e o Soccerway): 16 de 16 campeões e 16 de 16 vices iguais,
    de 2009/10 a 2024/25;
  - ogol (lista de edições da 1748): 9 de 10 vencedores iguais. Em 2019/20 o ogol dá o ABM Galaxy, que ganhou o Top-4.
  A lista "trocada" da Wikipédia que a coleta viu é a de antes de 2009 (Tafea em todos os anos), fora do escopo.
- 2017/18, título no saldo (item 7 do recado): o ogol também dá o 0-3 do Erakor x Shepherds. O Tupuji Imere fica campeão
  com +11, contra +10 do Erakor (**VAN2-008**).
- **VAN2-009** (`nao-e-erro`, banco-painel), coerência com a van-1. Os mesmos clubes estão nas duas no mesmo ano, e é o
  esperado: a van-1 é o nacional dos classificados das ligas regionais. Os classificados conferem nas 6 edições em que a
  página diz quantos foram (5, 5, 5, 3, 4 e 4). Nomes e cidades são iguais aos da van-1. O painel não deve ler isso como
  acesso ou rebaixamento.

## B. Classificação
- Os pontos fecham com V/E/D em todas as linhas. As tabelas publicadas fecham com os jogos, como a coleta diz.
- **VAN2-001** (media), 2012/13. O Seveners United (7º) caiu sem marca: em 2013/14 joga a Fes Divisen, a 2ª de Port Vila.
  A página de 2012/13 não diz "Relegated". Decisão VAN2-D1.
- **VAN2-007** (`nao-e-erro`), reforma de 2024 (item 7 do recado). Os 7º a 11º vão para a Premier League e o Penama cai: é o
  que diz a nota da RSSSF vanuatu2024 ("the top-6 will enter the new Super League while the remaining clubs (apart from
  Penama) enter the second level Premier League").
- **VAN2-003** (baixa), 2022/23. A página põe o Erakor (26 pontos) à frente do Mauriki (27). Os jogos dão os mesmos pontos.
- As outras saídas da liga batem com as marcas, e a do Amicale em 2018/19 é a desistência anotada (`revisao/VAN2/sobe_desce.txt`).

## C. Jogos
- Fonte nova: o **ogol**, "Liga Vanuatu" 1748 (`revisao/VAN2/ogol_calendarios.py`, `comparar_ogol.py`; saída
  `comparar_ogol.txt`). Ele tem 13 edições de 2010/11 a 2022/23; 2009/10 não tem jogos.
  - **Placares:** 845 jogos casados, 841 iguais (**VAN2-008**, `nao-e-erro`). O único placar realmente diferente é o
    Amicale 4-2 Shepherds de 2016, que o ogol dá 4-1. A tabela fecha com o 4-2, então ele fica;
  - **Datas:** 544 iguais, 240 com 1 dia de diferença e 61 diferentes. Nas diferentes, o ogol usa a data da rodada ou erra o
    ano;
  - **Temporadas de dois anos civis** (item 7 do recado): 2019/20, 2021/22 e 2022/23 têm o ano certo, rodada a rodada.
- **VAN2-002** (media), 2011/12. O ogol tem os 56 jogos. A soma deles dá a tabela da RSSSF em 6 dos 8 clubes; nos outros 2,
  a diferença é de 1 gol, no mesmo jogo (`ogol_2011_12_tabela.txt`). Importar os jogos, como na D-139.
- **VAN2-004** (baixa), "bt/lt" gravado como W.O. (o CIV1-014): 3 jogos em 2009/10 e 1 em 2018/19. Este último o ogol dá
  0-1.
- Por década:
  - anos 2000 (os 27 jogos de 2009/10): sem 2ª fonte;
  - anos 2010: 533 jogos casados com o ogol;
  - anos 2020: 312 jogos casados com o ogol. Os de 2024 a 2025/26 não estão no ogol.

## D. Artilheiros
- Não há artilheiros no pacote, e está certo pela D-75. A Wikipédia dá os de 2013/14 e de 2019/20 a 2024/25 (Kensi Tangis e
  outros), mas a RSSSF não tem nenhum: é uma fonte só. Os autores de gols só existem onde a RSSSF os dá.

## E. Clubes
- **VAN2-005** (`nao-e-erro`): o Siaraga Port Vila é mesmo outro clube, e não o Siaraga de Luganville (item 7 do recado).
  - RSSSF vanuatu2021: o Siaraga FC joga a Premia Divisen de Port Vila (10º, rebaixado) e a Luganville Premier League
    (5º) na mesma temporada;
  - vanuatu2013: o Siaraga joga o Port Vila Shield e é o entrante da LFA no nacional.
  O ogol junta os dois numa equipe só (id 98035, Port Vila). O escudo de lá não deve ir para os dois sem conferir.
- Os 10 clubes novos não colidem com nenhum nome do banco, nem sem acento.
- Atenção para outras ligas: a Luganville Premier League tem um "Tafea FC" e um "Seveners FC" (vanuatu2021, linhas 644-645),
  que não são os de Port Vila. Isso importa se um dia a liga de Luganville entrar.

## F. Painel
- Não se aplica: a van-2 não está no banco nem no site.

## O que não deu para conferir
- 2009/10: 27 dos 55 jogos, sem 2ª fonte. O ogol não tem a edição.
- As edições de 2024 a 2025/26: não estão no ogol, e a Wikipédia só tem os campeões.
- Escudos: a van-2 não está no banco.

## Perguntas ao Guilherme
1. **VAN2-D1** 2012/13: o Seveners United, que jogou a 2ª de Port Vila em 2013/14, conta como rebaixado? (rec.: A, marcar
   com a observação; VAN2-001)

Detalhes, opções e provas: as entregas do grupo VAN2 (achados e decisões) e a pasta `revisao/VAN2/`.

## Fontes
- RSSSF, a base da coleta: https://www.rsssf.org/tablesv/vanuatu09.html, vanuatu2011.html a vanuatu2026.html e vanuatu06.html
  (cópias em `data/coleta/van-1/rsssf/`).
- ogol, a fonte nova:
  - lista de edições: https://www.ogol.com.br/competicao/liga-vanuatu/1748/edicoes ;
  - calendários: https://www.ogol.com.br/edicao/-/<id>/calendario ;
  - equipe: https://www.ogol.com.br/equipe/-/98035.
  O cache está em `data/cache/revisao/VAN2/`.
- Wikipédia en: https://en.wikipedia.org/wiki/Port_Vila_Football_League
