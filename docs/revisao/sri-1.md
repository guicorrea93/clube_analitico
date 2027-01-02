# Revisão: Campeonato Cingalês (`sri-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS27 (prefixo `SRI1`). Revisei o pacote **do commit abf832e9a** (30/12,
"sri-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show`. É o último commit do pacote no
origin/main. A liga não está no banco nem no site.

Achados com prefixo `SRI1`: 6 no total.
- 1 alto, 2 médios, 1 baixo aberto e 2 `nao-e-erro`.
- 1 pergunta ao Guilherme (SRI1-D1).

**Resumo.**
- **O que está certo:**
  - os 35 campeões e os 25 vices, contra a RSSSF e a Wikipédia en;
  - o rebaixamento, edição a edição, inclusive as duas reformas (2000/01 e 2018/19), exceto o Matara City de 2003;
  - as tabelas que a RSSSF publica inteiras fecham com os jogos;
  - os 10 artilheiros têm duas fontes.
- **Problemas:**
  - **SRI1-001 (alta):** 2003, Matara City sem a marca de rebaixado;
  - **SRI1-003 (media):** 2007, o 3º pela regra da D-268 sem isento (RC5-597);
  - **SRI1-002 (media):** 1997, o vice (pergunta SRI1-D1).
- **Pode subir pelo abf832e9a:** depois da SRI1-001. É uma linha do `explicacoes.py`.

## A. Edições e títulos
- **Campeões:** os 35 batem com a lista da RSSSF (srilankachamp) e com a da Wikipédia en.
- **Vices:** os 25 batem com as tabelas e as finais da RSSSF.
  - **SRI1-006 (`nao-e-erro`):** a lista da en dá o Ratnam como vice de 2013. A final foi Renown 0-1 SL Air Force
    (22/12/2013), e o artigo da temporada da en confirma. O pacote está certo.
- **SRI1-002 (media, pergunta SRI1-D1), 1997:** a página srilanka97 da RSSSF dá os playoffs da Bristol League: "Final
  [Mar 1] Saunders SC bt Renown SC".
  - O Renown viraria vice. Hoje a edição está só com o campeão.
  - Recomendo A (vice Renown), como a coleta.
- **Super League de 2026:** fora até acabar (decisão de 23/12). A RSSSF (atualizada em 11/08/2026) ainda só tem a fase
  de grupos. A escolha já está feita, e não há pergunta nova.

## B. Classificação, rebaixados e acessos
- **Rebaixados:** conferi edição a edição contra a página e a temporada seguinte (SRI1-005). Os cortes de temporada
  estão certos:
  - sem rebaixamento em 2006/07 ("Relegations not effective due to extension") e em 2014/15 ("eventually no clubs
    were relegated");
  - 2016/17 com 2 ("decided to relegate only two clubs instead of four").
- **Reformas da liga (o "para a revisão olhar"):** a marca está certa nas duas, como na D-113 e na D-290.
  - 2000/01: os 8 de baixo. A liga caiu de 22 para 16, e a srilanka02 põe os 8 na "Second Level 2001/02".
  - 2018/19: Matara, Solid, Java Lane, Pelicans e Saunders, que ficaram fora da Super League ("only the top-8, Air Force
    and New Young's remained"). Os 10 da Super League de 2021 confirmam.
- **SRI1-001 (alta), 2003, Matara City:**
  - a página dá "14.Matara SC ... Relegated" e não fala em rebaixamento anulado;
  - o Matara ficou na 1ª divisão de 2004/05 porque a liga foi de 15 para 16 e o Pettah United desistiu.
  - É o caso da D-269: fica rebaixado, com a nota. Não é o caso dos rebaixamentos anulados da BHR1-001, que saem sem
    marca.
  - A coleta tirou a marca ("readmitido").
- **Ordem (D-295, RC5-597), SRI1-003 (media), 2007:** os dois que perderam as semifinais ficaram pela 1ª fase: New
  Young's 3º (23) e Negombo 4º (22).
  - Pela campanha toda, com a semifinal (2-2 do Negombo nos pênaltis, 1-3 do New Young's), os dois ficam com 23 pontos
    em 11 jogos. O Negombo tem +13 e o New Young's +10: o Negombo é o 3º.
  - Não houve disputa do 3º.
  - Em 1988, 1989, 1997/98, 1998/99, 2008, 2009 e 2013 as duas regras dão a mesma ordem (`revisao/SRI1/ordem.py`).
- **Tabelas x jogos** (`revisao/PAK1/fecha_tabela.py`): 237 de 312 linhas fecham. As outras são das edições de jogos
  incompletos que a coleta explica: 1996, 1997/98, 1998/99, 2000/01, 2001/02, 2002, 2003, 2005/06 e 2011/12 (4 clubes,
  já fechado por falta de prova).

## C. Jogos e datas
- **Varredura:**
  - 44 "mesmo mando repetido" (2002 a 2013, a ordem da lista da RSSSF, como a coleta explica);
  - 7 "pontos fora de ordem", todos da fase alcançada ou do Super 8;
  - nenhum jogo repetido, nenhum clube com 2 jogos no dia, nenhuma data fora da temporada.
- **Jogos sem data:** os 46 jogos sem data e sem a nota do intervalo (1989, 1996, 2000/01, 2002) são listas da RSSSF sem
  data nenhuma. A D-228 não se aplica.
- **SRI1-004 (baixa):** 1989-0018 e 2003-0111 estão como "awd" com os gols vazios, e o vencedor (Saunders) só na
  observação.
  - O plano de coleta lê esse caso como "derrota para os dois".
  - Falta gravar o vencedor.
  - O mesmo acontece na pak-1 e em outras ligas: vai ao código comum.
- **Fonte independente para os placares:** não achei.
  - O transfermarkt tem as competições (SRL1, SR1L), mas não tem os jogos (5 ou 6 por temporada, só os do destaque).
  - O Soccerway só abre com JS.
  - Os placares ficam conferidos só pela coleta (RSSSF, ogol de 2010/11 em diante e a Wikipédia en).

## D. Autores e artilheiros
- Os 10 artilheiros têm duas fontes (RSSSF, Wikipédia en, Sunday Times).
  - Em 2016/17 a lista da en dá 11 gols ao Job Michael. O artigo da temporada e o Sunday Times dão 18, e fica 18.
- Sem artilheiro, e certo (uma fonte só): 2017/18 (Job Michael 19, só a en) e 2025/26 (não entra).

## E. Clubes
- Nenhum nome coincide com clube de outro país, no banco ou nos pacotes (os nomes com a cidade já resolvem).
- As identidades têm prova na RSSSF:
  - Defenders = Army;
  - Blue Eagles = Air Force;
  - Navy Sea Hawks = Navy;
  - Civil Security = Nandimithra.
- Os dois York SC (Colombo e Kandy) estão separados.

## Perguntas ao Guilherme
- **SRI1-D1:** 1997, o Renown é o vice? Recomendação A (sim, o perdedor da final). Detalhe em `decisoes_SRI1.md`, no
  scratchpad.

## Arquivos
- Scripts e saídas: `revisao/SRI1/`:
  - `ordem.py` e `datas.py`, que servem às 6 ligas do grupo;
  - `gera_csv_as27.py`, que grava os achados das 6 ligas;
  - `txt`, `baixar` e `varredura_pacote`.
- Cache: `data/cache/revisao/SRI1/` (RSSSF atual, transfermarkt).
