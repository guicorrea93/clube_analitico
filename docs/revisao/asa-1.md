# Revisão: Campeonato Samoano-Americano (`asa-1`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo ASA1. Achados com prefixo `ASA1`: 12 no total, sendo 1 alto, 2 médios e 3 baixos
abertos e 6 `nao-e-erro`. Revisei o pacote do commit d31a6580 (23/12, "pontas pequenas", que só mudou a observação de 2012; a
carga é do 5bcde1eb, 15/12). **A asa-1 está no banco e no site** (publicada em 16/12, antes da revisão): banco e site são iguais
ao pacote em edições, 958 jogos, 212 linhas de classificação e 9 gols com autor. A única diferença é a observação de 2012, que
ainda é a de antes do d31a6580 (ASA1-006).

**Resumo.** Os títulos e os jogos estão certos:
- os 29 campeões batem com a Wikipédia de (lista) e com os 23 artigos de temporada da Wikipédia en que têm o campeão. Mas as
  duas copiam a RSSSF;
- fonte nova: a **plataforma de resultados da federação** (Comet, no site da Fiji FA) tem 2021 a 2025. Em 2021-2024, 383 de
  385 placares são iguais. Os 110 jogos de 2025, que o pacote não tem, fecham com a tabela da RSSSF (ASA1-002);
- a saída do Vaitogi e do Kiwi em 2012 está certa: a federação diz "replaced", sem rebaixamento (ASA1-007).

Os problemas:
- **no ar (alto):** o site mostra 1997, 2000 e 2005 com o ano de início. Aparecem "1996" e "2004" no Pódio e duas edições
  "1999" no seletor (ASA1-001);
- **2000:** o título dividido ficou "sem campeão". A D-07 manda gravar os dois campeões (pergunta ASA1-D1);
- **detalhes:** algumas datas diferentes da plataforma (ASA1-003). Em 2023 a plataforma tem outro formato (ASA1-004).

## Pacote, banco e site
- Números da ficha conferidos com os CSVs: 30 edições (10 sem jogos), 958 jogos, 5.481 gols, 9 com autor, 39 clubes, 2
  rebaixados (2013), nenhum artilheiro e nenhum cartão.
- Pacote x banco x site (`revisao/ASA1/pacote_banco_site.py`, saída `.txt`): são iguais, salvo a observação de 2012. O
  `painel/dados/asa-1.js` local é igual ao do site (https://clubeanalitico.pages.dev/dados/asa-1.js).
- Varredura de tela adaptada ao pacote (`revisao/ASA1/varredura_pacote.py`, cópia da LCA1; saída `varredura.txt`). Nenhum
  clube contra ele mesmo, jogo repetido na mesma data nem clube com 2 jogos no dia. Os avisos são os esperados:
  - edições só com o campeão, e 1997, 2000, 2011 e 2025 sem tabela ou sem jogos;
  - "pontos fora de ordem" em 2007, 2010, 2011, 2016-2018 e 2023: é a fase alcançada (D-02) ou o clube excluído;
  - "mesmo mando duas vezes" em 2012 e 2015: a liga joga num campo só (Pago Park), e o mando é a ordem da página.

## A. Edições e títulos
- As 30 edições são as da lista da RSSSF (amsamoachamp) dentro do escopo de 15/12.
- Campeões contra 2ª fonte (**ASA1-009**, `nao-e-erro`):
  - Wikipédia de: 29 de 29 iguais, com 2000 "geteilt";
  - Wikipédia en, artigos de temporada (1981-2023): 23 de 23 com campeão no infobox;
  - plataforma da federação: o 1º e o 2º de 2023 e de 2025 batem.
  De 1976 a 2005 não há fonte independente da RSSSF.
- O que a coleta pediu para olhar:
  - **2003, Manumea** (**ASA1-008**, `nao-e-erro`): é clube da Samoa Americana. A RSSSF das copas da Oceania de 2005
    (oceacup02) põe o "Manumea (AmS)" na preliminar do Campeonato de Clubes da OFC, contra o Auckland City, e a OFC o
    retirou. Isso apoia o título "assumed";
  - **1976, Tafuna Jets**: não há 2ª fonte; fica a observação;
  - **2000** (**ASA1-005**, médio, decisão ASA1-D1): título dividido. A D-07 e a própria coleta (sam-1 1981, fij-copa 1997)
    usam co_campeao;
  - **2016**: a ordem do grupo inferior sem números é a da RSSSF.
- **ASA1-001** (alto, NO AR): as edições 1997, 2000 e 2005 têm temporada "1997" com ano_inicio 1996, e assim por diante. O
  painel usa o ano de início: o Pódio dá o título de 1997 ao Pago Eagles como "1996" e o de 2005 ao PanSa como "2004". O
  seletor mostra duas edições "1999" (a 1999 do Konica Machine e a 2000 sem campeão). Prints em
  `SCRATCH/RC6/ASA1/podio.png` e `res2000.png`.
- Vices: 20. Com 2ª fonte: 2021-2025, pela plataforma (os jogos batem, e a tabela sai igual). Os de 2002-2019 só têm a RSSSF, mais a Wikipédia en, que a copia.

## B. Classificação e rebaixados
- Tabelas contra a Wikipédia en (`revisao/ASA1/wiki_tabelas.py`, saída `.txt`; **ASA1-010**, `nao-e-erro`): 147 de 168
  linhas iguais em V, E, D, GP e GC (2008-2023). As 21 diferentes têm explicação:
  - 2012: Pago Youth B 23-49 na Wikipédia. A RSSSF dá 23-47 e fecha (246 gols pró e contra);
  - 2014: 3 linhas zeradas de quem desistiu;
  - 2015: a tabela da Wikipédia é parcial;
  - 2023: a Wikipédia copia a tabela de 20 jogos da plataforma (ASA1-004).
- 2025: a soma dos 108 jogos da plataforma é igual à tabela da RSSSF em 8 clubes. Os 2 jogos que o script não lê fecham os
  outros 3 (`revisao/ASA1/plataforma_tabela_2025.txt`).
- Rebaixados (**ASA1-007**, `nao-e-erro`):
  - só 2013 tem "Relegated" nas páginas (Black Roses, no playoff, e Pago Youth B), e os dois estão marcados;
  - 2012: o 7º e o 8º iam ao playoff, sem resultado. A federação (ffas.as, 09/08/2013) diz que o FC SKBC e o Taputimu "have
    replaced Vaitogi United and Kiwi Soccers in Division 1", sem dizer que caíram. O pacote segue a fonte, e a observação de
    d31a6580 explica;
  - 2014: só a promoção do Ilaoa & To'omata (Divisão 2). Ninguém marcado, certo.
- D-02: a ordem por fase alcançada está certa em 2007, 2010, 2011, 2018 (mata-mata) e 2016, 2019 e 2023 (grupos). Em 2019 e
  2023 os grupos somam a fase regular.

## C. Jogos e datas
- Fonte nova: plataforma da FFAS (`revisao/ASA1/plataforma.py`, saídas `plataforma_<ano>.txt`; **ASA1-011**, `nao-e-erro`):
  - 2021: 90 de 90 placares iguais;
  - 2022: 108 de 110. Os dois diferentes são de 05/11: Ilaoa 3-1 PanSa e Pago Youth 4-1 Utulei na plataforma, 2-1 e 4-0 na
    RSSSF. A tabela da RSSSF fecha com os dela;
  - 2023: os 75 jogos do pacote estão na plataforma com o mesmo placar;
  - 2024: 110 de 110.
  Os mandos invertidos (64) não contam: a liga joga num campo só.
- **ASA1-002** (médio): 2025 está sem jogos, e a plataforma tem os 110. Recomendo importar (D-78/D-139).
- **ASA1-003** (baixo): datas diferentes da plataforma:
  - 2021: Tafuna x Black Roses (16/12 na RSSSF, 16/10 na plataforma) e PanSa x Black Roses (07/12 e 06/12);
  - 2023: dois jogos da rodada 3 (26/08 e 19/08) e a rodada 11 (RSSSF "[Oct 9?]", plataforma 10/10);
  - 2024: Lion Heart x PanSa (02/09 e 31/08).
- **ASA1-004** (baixo): em 2023 a plataforma faz da 2ª metade um returno de todos contra todos (20 jogos por clube). Mas ela
  repete placares em datas diferentes e vai até 09/12. Fica a RSSSF, com nota.
- Por década, contra 2ª fonte: os anos 1990 e 2000 só têm a RSSSF (o ogol da coleta tem 2009). Os anos 2010 têm o ogol da
  coleta. Os anos 2020 têm 385 jogos na plataforma.

## D. Artilheiros
- A RSSSF não dá artilheiros da liga. A Wikipédia de 2023 dá Gun Chul Kang (5), uma fonte só: nada entra pela D-75
  (**ASA1-012**, `nao-e-erro`).
- Autores: só o mata-mata de 2018 (9 gols), como a página.

## E. Clubes
- 39 clubes. Nenhum colide com clube de outro país no banco ou nos outros pacotes (`revisao/KIR1/homonimos.py asa-1`).
- Os homônimos já tratados estão certos: "Konica (Samoa Americana)" e o Kiwi Soccers, que não é o Kiwi de Samoa. Os times B
  estão à parte. O Pago Youth A é o Pago Youth.
- Escudos: o site mostra escudos da maioria dos clubes.

## F. Painel
- Prints do site: Pódio e Resumo de 2000. O alto está no ar (ASA1-001). A observação de 2012 está desatualizada no banco e no
  site (ASA1-006, baixo, banco-painel: falta a recarga já pedida).

## Perguntas ao Guilherme
1. **ASA1-D1** Samoa Americana 2000, título dividido entre PanSa e Wild Wild West: dois campeões, pela D-07, ou sem campeão?
   (rec.: A, co_campeao; ASA1-005)

Detalhes e provas: `SCRATCH/RC6/achados_ASA1.csv`, `SCRATCH/RC6/decisoes_ASA1.md` e `revisao/ASA1/`.

## Fontes
- RSSSF (base da coleta): amsamoachamp e amsamoa<ano> (cópias em `data/coleta/asa-1/rsssf/`). Fonte nova:
  https://www.rsssf.org/tableso/oceacup02.html.
- Plataforma da federação (nova): https://www.fijifootball.com.fj/competition-list/ffas-national-league-senior-men-2021-1577197266/
  (e 2022-2248993317, 2023-2696840117, 2024-2709462704, 2025-2724890557). A tabela não vem no HTML, só os jogos. Cache em
  `data/cache/revisao/ASA1/`.
- Federação: https://www.ffas.as/archives-891 (09/08/2013).
- Wikipédia: https://de.wikipedia.org/wiki/FFAS_Senior_League ; https://en.wikipedia.org/wiki/<ano>_FFAS_Senior_League e
  <ano>_ASFA_Soccer_League.
