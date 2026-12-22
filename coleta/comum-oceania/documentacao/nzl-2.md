# Ligas Regionais da Nova Zelândia (`nzl-2`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/nzl-2/pacote/`, do código `coleta/nzl-2/` e do relatório `docs/coleta/nzl-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 23, de 1970 a 1992; 0 sem jogos.
- **Jogos:** 6904 (6895 com placar); **gols:** 21469; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 121; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 6 edições; **tabelas publicadas guardadas para conferência:** 863 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** 2º nível da Nova Zelândia, que nunca teve 2ª divisão nacional: abaixo da National Soccer League (1970-1992) jogavam em paralelo as ligas das três regiões, a Northern, a Central e a Southern League, que aqui são os grupos de uma edição por temporada. O campeão da edição é o vencedor do playoff de acesso entre os campeões regionais (1970-1975); nos outros anos não houve decisão nacional e a edição fica sem campeão, com o campeão de cada liga no 1º lugar do grupo. Jogos e tabelas do Ultimate NZ Soccer; os playoffs, da RSSSF. Por enquanto, 1970-1992.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Ligas regionais da Nova Zelândia, o 2º nível (nzl-2): não houve 2ª divisão nacional; abaixo da liga nacional jogavam
em paralelo as ligas das três regiões (Northern, Central e Southern League). Grava o pacote em data/coleta/nzl-2/pacote/
e o relatório em docs/coleta/nzl-2.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: uma edição por temporada, com as ligas
regionais como grupos da 1ª fase; campeão só onde houve decisão nacional (o playoff de acesso de 1970 a 1975), e nos
outros anos a edição fica sem campeão (D-31), com o campeão de cada liga no 1º lugar do grupo e na observação. Em
partes, um commit cada: parte 1 = 1970-1992 (as 3 ligas, enquanto houve a National Soccer League); depois 1993-2003,
2004/05-2020/21 e 2021-2026, a decidir.

Parte 1 (1970-1992):
- a divisão de cima de cada liga regional: Northern League (Premier League em 1970, Div One de 1971 a 1983 e Premier de
  1984 em diante), Central League (Div One até 1991, Premier em 1992) e Southern League (Div One; zonas Norte e Sul em
  1974 e de 1980 a 1986, com final de ida e volta ou playoff de 4 entre elas);
- Northern League 1983: classificatória de 14 em turno único, depois os 6 primeiros em turno e returno (grupo A, que dá
  o título) e os outros 8 em turno único, com os jogos da classificatória entre eles somados (grupo B): a matriz do B
  repete o jogo da classificatória, e é por ela que se sabe o mando desses jogos;
- o playoff de acesso à National Soccer League (1970-1975): os campeões regionais e, de 1971 em diante, o último da NSL,
  pela RSSSF (nz70 a nz75); o vencedor é o campeão da edição. De 1976 em diante os campeões subiam direto ou por playoff
  sem os jogos na fonte (1983-1985, 1991): a edição fica sem campeão, com o que se sabe na observação;
- fontes: Ultimate NZ Soccer (ultimatenzsoccer.com, de Jeremy Ruane: matriz de resultados e tabela de cada liga e ano,
  as notas de rodapé, as finais da Southern League e o quadro de honra de cada liga) e RSSSF (os playoffs nacionais);
- clubes: os nomes da nzl-copa e da nzl-1 (coleta/nzl-copa/clubes_copa.py); o "Courier Rangers" da Northern League é o
  clube de Auckland (Otahuhu), não o Christchurch Rangers (que jogava a Southern League no mesmo ano); quando a matriz e
  a tabela dão nomes diferentes ao mesmo time, vale o da tabela ("Whangarei" x "Whangarei City", 1972-1973).

Uso: python coleta/nzl-2/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 6.
- **Edições com alguma tabela divergente** (17; motivo no relatório, na edição): 1970, 1971, 1973, 1974, 1976, 1978, 1979, 1980, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1990, 1991.
- **Edições sem tabela para conferir** (0): nenhuma.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 10 | 1619 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 4173 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 3 | 1112 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1970: 28 clubes
- 1971: 31 clubes
- 1972: 30 clubes
- 1973: 32 clubes
- 1974: 37 clubes
- 1975: 31 clubes
- 1976 a 1979: 30 clubes
- 1980: 41 clubes
- 1981: 44 clubes
- 1982 a 1983: 46 clubes
- 1984: 42 clubes
- 1985 a 1986: 44 clubes
- 1987: 34 clubes
- 1988 a 1990: 36 clubes
- 1991 a 1992: 34 clubes

**Pontos por vitória:**

- 1970 a 1983: 2
- 1984 a 1992: 3

**Nome oficial:**

- 1970 a 1992: Ligas regionais <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1970: ligas regionais (Northern 8, Central 10, Southern 10 clubes) + playoff de acesso à NSL (3 clubes)
- 1971: ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (4 clubes)
- 1972: ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (ida e volta e desempate)
- 1973: ligas regionais (Northern 11, Central 10, Southern 10 clubes) + playoff de acesso à NSL (4 clubes)
- 1974: ligas regionais (Northern 10, Central 10, Southern Norte 8, Southern Sul 8 clubes) + playoff da Southern League (4 clubes) + playoff de acesso à NSL (4 clubes)
- 1975: ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (4 clubes)
- 1976 a 1979: ligas regionais (Northern 10, Central 10, Southern 10 clubes)
- 1980: ligas regionais (Northern 11, Central 10, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta)
- 1981: ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta)
- 1982: ligas regionais (Northern 12, Central 12, Southern Norte 12, Southern Sul 10 clubes) + final da Southern League (ida e volta)
- 1983: ligas regionais (Northern 14, Central 12, Southern Norte 10, Southern Sul 10 clubes) + 2ª fase da Northern League (grupos A e B) + final da Southern League (ida e volta)
- 1984: ligas regionais (Northern 10, Central 12, Southern Norte 10, Southern Sul 10 clubes) + playoff da Southern League (4 clubes)
- 1985 a 1986: ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta)
- 1987: ligas regionais (Northern 14, Central 12, Southern 8 clubes)
- 1988 a 1990: ligas regionais (Northern 14, Central 12, Southern 10 clubes)
- 1991 a 1992: ligas regionais (Northern 12, Central 12, Southern 10 clubes)

**Fases e grupos de cada edição com mais de uma fase:**

- 1970: Ligas regionais (grupos, 3 grupos); Playoff de acesso (liga)
- 1971: Ligas regionais (grupos, 3 grupos); Playoff de acesso (liga)
- 1972: Ligas regionais (grupos, 3 grupos); Playoff de acesso (mata_mata, ida_volta)
- 1973: Ligas regionais (grupos, 3 grupos); Playoff de acesso (liga)
- 1974: Ligas regionais (grupos, 4 grupos); Southern League: decisão (grupos, 1 grupos); Playoff de acesso (liga)
- 1975: Ligas regionais (grupos, 3 grupos); Playoff de acesso (liga)
- 1980: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1981: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1982: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1983: Ligas regionais (grupos, 4 grupos); Northern League: 2ª fase (grupos, 2 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1984: Ligas regionais (grupos, 4 grupos); Southern League: decisão (grupos, 1 grupos)
- 1985: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1986: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 6 edições

**Observações das edições:**

- 1970: campeões regionais: Northern League Mount Albert, Central League Waterside, Southern League Christchurch Technical; o playoff de acesso foi entre os três campeões regionais; o da Southern League foi o Caversham, 2º, no lugar do campeão; a RSSSF chama o Mount Albert de "Mt Albert-Ponsonby" (a fusão com o Ponsonby, feita para a NSL de 1971)
- 1971: campeões regionais: Northern League Takapuna, Central League Waterside, Southern League New Brighton; o último da NSL (Western Suburbs) jogou o playoff de acesso com os três campeões regionais e caiu
- 1972: campeões regionais: Northern League Hamilton AFC, Central League Wellington United, Southern League Invercargill City; a RSSSF tem só o playoff entre o Hamilton (Northern) e o Wellington Diamond United (Central), com o jogo-desempate em Wanganui; o campeão da Southern League (Invercargill City) não aparece nele
- 1973: campeões regionais: Northern League North Shore United, Central League Waterside, Southern League Christchurch Rangers; o último da NSL (Caversham) jogou o playoff de acesso com os três campeões regionais e caiu
- 1974: campeões regionais: Northern League Eden, Central League Porirua United, Southern League Caversham; o campeão da Southern League saiu de um playoff entre os dois primeiros de cada zona; o último da NSL (Wellington Diamond United) jogou o playoff de acesso e caiu
- 1975: campeões regionais: Northern League Manurewa, Central League Wellington United, Southern League Christchurch Rangers; o último da NSL (Wellington City) jogou o playoff de acesso e caiu
- 1976: campeões regionais: Northern League Hamilton AFC, Central League Nelson United, Southern League Dunedin City; sem playoff: os três campeões regionais (Hamilton, Nelson United e Dunedin City) subiram direto para a NSL de 1977, que passou a 12 clubes (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1977: campeões regionais: Northern League Courier Rangers, Central League Waterside, Southern League Woolston Working Mens Club; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1978: campeões regionais: Northern League Manurewa, Central League Manawatu United, Southern League Dunedin City; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1979: campeões regionais: Northern League Hamilton AFC, Central League Gisborne City, Southern League Christchurch Rangers; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1980: campeões regionais: Northern League Takapuna, Central League Miramar Rangers, Southern League Woolston Working Mens Club; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1981: campeões regionais: Northern League East Coast Bays, Central League Napier City Rovers, Southern League Invercargill Thistle; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1982: campeões regionais: Northern League Papatoetoe, Central League Nelson United, Southern League Dunedin Technical; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1983: campeões regionais: Northern League Auckland University, Central League Stop Out, Southern League Christchurch Rangers; houve playoff de acesso, sem os jogos na fonte: a Auckland University subiu; Stop Out e Christchurch Rangers não (RSSSF); 2 pontos por vitória, salvo Southern League Norte, Southern League Sul (3); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1984: campeões regionais: Northern League Hamilton AFC, Central League Stop Out, Southern League Christchurch Rangers; houve playoff de acesso, sem os jogos na fonte: Stop Out e Christchurch Rangers não subiram (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1985: campeões regionais: Northern League Takapuna, Central League Manawatu United, Southern League Christchurch Rangers; houve playoff de acesso, sem os jogos na fonte, ganho pela University, último da NSL, que ficou nela; Takapuna e Christchurch Rangers não subiram (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1986: campeões regionais: Northern League Mount Maunganui, Central League Napier City Rovers, Southern League Caversham; o Mount Maunganui (Northern) e o Napier City Rovers (Central) subiram para a NSL de 1987, que passou a 14 clubes, com o Hutt Valley United, time de vários clubes (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1987: campeões regionais: Northern League Waikato United, Central League Waterside, Southern League Dunedin City B; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1988: campeões regionais: Northern League Takapuna, Central League Waterside Karori, Southern League Christchurch United B; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1989: campeões regionais: Northern League Mount Roskill, Central League New Plymouth Old Boys, Southern League Burndale United; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1990: campeões regionais: Northern League Mt Albert-Ponsonby, Central League Petone, Southern League Burndale United; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1991: campeões regionais: Northern League Papatoetoe, Central League Wellington Olympic, Southern League Dunedin City; o Papatoetoe (Northern) subiu depois de um playoff, sem o placar na fonte, contra o Wellington Olympic (Central); o Dunedin City (Southern) não jogou, pelo custo das viagens (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1992: campeões regionais: Northern League Oratia United, Central League Wanganui East Athletic, Southern League Roslyn-Wakari; a NSL acabou: as ligas regionais de 1993 viraram a 1ª fase da Superclub Competition (nzl-1); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Wellington United: 2
- Mount Albert: 1
- New Brighton: 1
- North Shore United: 1
- Caversham: 1
- Sem campeão: 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1970 | Mount Albert | Caversham |
| 1971 | New Brighton | Takapuna |
| 1972 | Wellington United | Hamilton AFC |
| 1973 | North Shore United | Caversham |
| 1974 | Caversham | Wellington United |
| 1975 | Wellington United | Wellington City |
| 1976 | — | — |
| 1977 | — | — |
| 1978 | — | — |
| 1979 | — | — |
| 1980 | — | — |
| 1981 | — | — |
| 1982 | — | — |
| 1983 | — | — |
| 1984 | — | — |
| 1985 | — | — |
| 1986 | — | — |
| 1987 | — | — |
| 1988 | — | — |
| 1989 | — | — |
| 1990 | — | — |
| 1991 | — | — |
| 1992 | — | — |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nzl-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/nzl-2/clubes_nzl2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes das ligas regionais da Nova Zelândia (nzl-2): cada grafia do Ultimate NZ Soccer e da RSSSF vira
um clube, com os nomes da nzl-copa e da nzl-1 (coleta/nzl-copa/clubes_copa.py, que já cobre o Ultimate NZ Soccer de 1965
em diante; o nome que nenhuma regra resolve vira um clube automático, limpo).

Decisões:
- times reserva: o clube que joga a National Soccer League (nzl-1) no mesmo ano tem nas ligas regionais o time B, um
  clube à parte ("Dunedin City B", "Christchurch United B", "Wellington United B", "Miramar Rangers B"...): o Ultimate NZ
  Soccer escreve só o nome do clube; a RSSSF escreve o "B" (conferido em todos os casos, nz80 a nz92). O último da NSL
  que joga o playoff de acesso (1971, 1973-1975) é o time principal;
- "Courier Rangers" (Northern League, 1970-1981) é o clube de Auckland (Otahuhu; "Courier Rangers [aka Otahuhu
  Courier]" na RSSSF de 1979), não o Christchurch Rangers, que jogava a Southern League nos mesmos anos. A nzl-1 (NSL de
  1978-1979) e a nzl-copa juntam os dois: a corrigir lá quando o Guilherme mandar; aqui, o time da NSL de 1978-1979 conta
  como o Courier Rangers para a regra do time B;
- "Wellington D.U." da RSSSF = Wellington United (o Wellington Diamond United, como na nzl-1);
- o "Mt Albert-Ponsonby" do playoff de 1970 na RSSSF é o Mount Albert, campeão da Northern League de 1970 (a fusão com o
  Ponsonby é da NSL de 1971); de 1973 em diante o Mt Albert-Ponsonby é o clube da fusão;
- "Manukau CIty" (erro de digitação) = Manukau City.

Uso: clube(nome, ano, fonte) -> nome de exibição; fonte "unzs" (ligas regionais), "rsssf" (playoff nacional) ou "honra"
(quadro de honra, só para conferir: não entra em nomes_fonte).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Parte 1 de 4 (1970-1992): as três ligas regionais (Northern, Central e Southern League) como grupos de uma edição por ano; campeão só de 1970 a 1975 (o playoff de acesso à NSL, pela RSSSF); os outros anos sem campeão (D-31).
- Próximas partes, a decidir com o Guilherme: 1993-2003 (as ligas regionais ao lado da Superclub e da Summer League; o 2º nível é discutível), 2004/05-2020/21 (as ligas amadoras abaixo da liga de franquias) e 2021-2026.
- Sem os jogos: Central League 1978-1979, Southern League 1970-1979 (salvo o playoff de 1974) e a zona Sul de 1984 (só a tabela); o playoff de acesso de 1983-1985 e 1991 (sem os jogos na fonte).
- O "Courier Rangers" (Auckland) está junto com o Christchurch Rangers na nzl-1 (NSL 1978-1979) e na nzl-copa: a corrigir lá quando o Guilherme mandar. A nzl-2 separa os dois.

## 10. Arquivos e comandos

Código em `coleta/nzl-2/`:

| Arquivo | O que faz |
|---|---|
| `baixar_unzs.py` | Baixa as páginas das ligas regionais (o 2º nível) do Ultimate New Zealand Soccer (ultimatenzsoccer.com, de Jeremy |
| `clubes_nzl2.py` | Identidade dos clubes das ligas regionais da Nova Zelândia (nzl-2): cada grafia do Ultimate NZ Soccer e da RSSSF vira |
| `importar.py` | Ligas regionais da Nova Zelândia, o 2º nível (nzl-2): não houve 2ª divisão nacional; abaixo da liga nacional jogavam |
| `unzs.py` | Leitor das páginas de ano das ligas regionais do Ultimate New Zealand Soccer (data/coleta/nzl-2/unzs/<Região>_<ano>.htm, |

- Fontes baixadas: `data/coleta/nzl-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/nzl-2/pacote/`; relatório: `docs/coleta/nzl-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nzl-2/baixar_unzs.py
python coleta/nzl-2/importar.py
python coleta/nzl-2/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py nzl-2 <scratchpad>
python coleta/comum-oceania/documentar.py
```

