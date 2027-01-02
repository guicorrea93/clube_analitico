### SA19-D1 per-1 1931-1934 (D-267): o bônus fracionário da liga de reservas fica na observação ou o banco passa a aceitar fração?

- **Hoje (02/01/2027):** no pacote 29166d9b6 (commit do recado 76d1f5d49), a ordem de 1931 a 1934 segue a Final Table
  da RSSSF com o bônus: 3º Alianza Frigorífico em 1931 e Ciclista Lima em 1933, como manda a D-267. O bônus (+6,75;
  +5,50...) está só na observação de cada clube, com o total oficial ("31,75 pontos na tabela oficial"). `pontos` é o
  PT da página, e o `ajuste_pontos` só leva as deduções inteiras (1931 Universitario e Ciclista Lima -1; 1934 Circolo
  -5). A D-267 dizia "como ajuste de pontos e nota", mas o banco guarda pontos e ajuste como inteiros
  (`futebol/carregar_pacotes.py`, `num()` faz `int()`). É o mesmo caso do CO-016 (col-1, bônus das fases finais, aberto
  com o agente 1 desde 10/12).
- **Opção A:** aceitar como está: ordem e pódio pela tabela oficial, o bônus na observação, `pontos` = PT da página. A
  D-267 fica aplicada. O bônus só vira número quando o agente 1 aceitar fração, junto com o CO-016.
- **Opção B:** pedir agora ao agente 1 que o esquema e o carregador aceitem fração em `ajuste_pontos` (e em `pontos`),
  para gravar o bônus na per-1 e na col-1. A mudança mexe no banco inteiro e no painel; a per-1 espera por ela.
- **Prova:** pacote 29166d9b6, `data/coleta/per-1/pacote/classificacao_final.csv` (1931-1934); RSSSF
  https://www.rsssf.org/tablesp/peru31.html e https://www.rsssf.org/tablesp/peru33.html ("Final Table" com PT + bonus =
  PTS; "Bonus points are the quarter part of the points of Reserve League teams"); CO-016 em docs/revisao/achados.csv.
- **Recomendação:** A. O que o site mostra (ordem, pódio, rebaixados) já está certo, e o valor do bônus está à vista na
  nota. A fração só aparece em poucas edições (per-1 1931-1934 e as fases finais da col-1), e isso não justifica mudar o esquema agora; o CO-016 fica como o lugar dessa mudança.
- **Ids:** RC5-476, D-267, CO-016.
