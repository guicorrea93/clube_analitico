# Plano de correção — coleta CONCACAF

> **Reconferência de 10/12/2026:** este plano foi reconferido no pacote. O que falta, em ordem (regressões e
> código comum antes de voltar a coletar), está em `docs/revisao/recado-rc5-2026-12-10.md`, seção "Agente CONCACAF".
> Achados novos: RC5-055 a RC5-071. A nota de cada id está no fim de `o_que_a_fonte_diz` do `achados.csv` ("RECONF 10/12: ...").

Para: agente de coleta CONCACAF. Revisão de 03/12/2026 (4ª rodada, grupos CCA, CCB e CCC).
Competições: México (`mex-1`), Estados Unidos (`usa-1`), Canadá (`can-1`), Costa Rica (`crc-1`), Honduras (`hon-1`),
Guatemala (`gua-1`), El Salvador (`slv-1`), Panamá (`pan-1`), Jamaica (`jam-1`), Curaçao (`cuw-1`), Haiti (`hai-1`),
Trinidad e Tobago (`tri-1`) e Suriname (`sur-1`).


## Numeração das decisões

Este plano cita as decisões pelo id provisório do revisor. A numeração final (respostas do Guilherme) está em
`docs/revisao/decisoes-guilherme.md`:

| Id do revisor | Decisão |
|---|---|
| D-CCA-1 | D-65 |
| D-CCA-2 | D-29 |
| D-CCA-3 | D-65 |
| D-CCA-4 | D-33 |
| D-CCA-5 | D-32 |
| D-CCC-01 | D-41 |
| D-CCC-02 | D-42 |
| HON1-004 | D-65 |
| SLV1-001 | D-43 |
| SLV1-009 | D-29 |

## Como usar

1. Só comece quando o Guilherme mandar corrigir. A exceção é "ANTES DA PRÓXIMA COLETA": os revisores pedem parar antes
   da `nca-1` para fazer esses consertos (são erros do leitor comum que voltam em toda liga nova).
2. Corrija na ordem: "ANTES DA PRÓXIMA COLETA", "ERRADO NO AR", depois cada competição de cima para baixo.
3. Cada linha é um resumo. A correção completa de cada id está no `docs/revisao/achados.csv`, coluna
   `o_que_a_fonte_diz`, depois de "SUGESTÃO:".
4. "espera decisão ...": o Guilherme ainda não respondeu. As decisões novas (D-26 em diante) estão sendo montadas em
   `docs/revisao/decisoes-guilherme.md`; o texto de cada uma está em `revisao/rodada4/decisoes_CCA.md`, `_CCB.md` (ids
   SLV1-001, SLV1-009, HON1-004) e `_CCC.md`. "pela D-02", "pela D-03": decisões já respondidas em 22/11.
5. Identifique jogos por competição + data + clubes, nunca pelo `partida_id`.
6. Depois de cada liga: `python coleta/<slug>/importar.py`, `python coleta/comum-concacaf/testar_carga.py <slug> <scratch>`,
   `python coleta/comum-concacaf/documentar.py`.
7. No fim: escreva os ids corrigidos em `docs/coleta/pedidos-concacaf.md` e rode as varreduras
   `python -I revisao/tela/varredura.py` e `python -I revisao/tela/datas_repetidas.py` (copie e troque a lista de
   competições). Para conferir: `revisao/CCC/datas_ano_errado.csv`, `datas_mata_mata_herdadas.csv` e
   `revisao/CCA/playoffs_espn.py` devem zerar. O agente 1 recarrega o banco e publica.

## ANTES DA PRÓXIMA COLETA (`nca-1`)

Leitor comum `coleta/comum-concacaf/rsssf_concacaf.py` (reimportar as 13 ligas e comparar os totais, plano de coleta 2.3):
1. **Data na linha de título e rodada no mata-mata** — `ler()` / `_linha_de_data()`: toda linha que não é jogo e tem data
   entre colchetes ("Final [Nov 21, BMO Field]", "First Leg [Dec 14]", "Moved Match(es) [data]", "[Oct 25, Stadion
   Ergilio Hato]") atualiza a data; zerar a rodada ao entrar no mata-mata. Cerca de 1.800 jogos. Resolve: HON1-001,
   CRC1-008, GUA1-005, SLV1-005, PAN1-004, USA1-005, USA1-006, MEX1-005, CAN1-005, JAM1-007, HAI1-002, CUW1-004. Depois,
   casar de novo a ESPN (CRC1-009).
2. **Ano da data** — `ler().fixa_data`: ano pelo mês em relação ao mês de início da temporada, nunca além de `ano_fim`
   (hoje `ano < ano_fim + 1`); não contar a virada duas vezes; recusar dia inexistente. Cerca de 2.200 jogos. Resolve:
   JAM1-006, CUW1-003, HAI1-001, TRI1-009, SUR1-004, CRC1-007, PAN1-003.
3. **Linha de tabela fora do padrão** — `_LINHA_TAB` / `linha_tabela()` e `linhas()` de cada liga: posição sem ponto
   ("9 Guadalupe"), nome com número ("Vancouver 86ers", "York 9 FC", "Sporting 89", "1976 FC Phoenix", "Vibe CT 105"),
   cidade com "?" ou vírgula ("(Kingston?)", "(Kintjan, Willemstad)"), "8. SV". Resolve: CAN1-001, CAN1-002, CRC1-006,
   SLV1-003, PAN1-001, TRI1-001, TRI1-005, CUW1-001, JAM1-001, SUR1-002.
4. **Conferência nova** (`importar.py` de cada liga ou `testar_carga.py`): todo clube com jogo na fase de liga tem de
   estar na classificação; toda linha "N.Nome ..." de tabela não lida aparece no relatório. Teria pego o item 3.
5. **"vice" só com campeão** — `situacao()` do `mex-1`, copiada em gua, hon, pan, slv, jam, cuw, hai e sur. Resolve:
   MEX1-001, CUW1-002.
6. **Classificação final do ano inteiro** — `classificacao()` (lógica copiada do `mex-1`): tabela acumulada ou soma de
   todos os jogos, ordem por fase alcançada (D-02), vice = finalista. Resolve: CRC1-001, CRC1-002, GUA1-001, GUA1-002,
   SLV1-004, TRI1-002, TRI1-003, TRI1-007, JAM1-002, JAM1-003, CUW1-005, SUR1-003.
7. **Rebaixado pela tabela acumulada do ano**, sem pegar "Relegation Playoff" — `situacao()`. Resolve: HON1-003,
   CRC1-012, GUA1-007, SLV1-006, PAN1-005.
8. **Fim do trecho da edição** — `edicoes.py` (FIM_PADRAO): cortar em "Super Copa", "UNCAF", "Copa Tower", "Jackie
   Bell", "Tier 2", "Segunda Division", "Third Level", "Wedstrijd van het Jaar". Resolve: HON1-002, PAN1-002, MEX1-003,
   JAM1-005, TRI1-006, CRC1-003, CRC1-005, SUR1-006.
9. **Guardar os calendários do ogol** em `data/cache/ogol-<slug>/` (os escudos saem deles; hoje 0% a 4% nas ligas do
   Caribe). Resolve: CL4-035.

## ERRADO NO AR (altos já visíveis no site)

- MEX1-001 (`mex-1`): 1930/31 e Clausura 2020 sem campeão, com vice (Real Club España, León).
- USA1-001 (`usa-1`): 1926/27, vice certo Boston Wonder Workers (57 pts, sem ajuste).
- USA1-002 (`usa-1`): clubes fora da tabela ou com o turno errado na ASL (1921/22 a 1928/29).
- CAN1-001 (`can-1`): Vancouver 86ers fora da tabela de 1987 a 1992 (campeão de 1988 a 1991).
- CAN1-002 (`can-1`): 2019 e 2020 sem o York9.
- CRC1-001 (`crc-1`): 1999/00 a 2003/04 com a tabela de um torneio só.
- CRC1-002 (`crc-1`): 2000/01 com as tabelas de grupo do Clausura.
- CRC1-003 (`crc-1`): 1995/96 com 21 clubes (9 da Segunda División).
- CRC1-004 (`crc-1`): 1932, vice certo Orión.
- GUA1-001 (`gua-1`): 23 edições com o vice = 2º da fase regular (pela D-02: o finalista).
- GUA1-002 (`gua-1`): vices antigos pela fase regular (1957/58 a 1990).
- SLV1-002 (`slv-1`): 1987/88, vice certo FAS.
- JAM1-001 (`jam-1`): 1998/99 sem o Olympic Gardens.
- JAM1-002 (`jam-1`): o 3º não sai da disputa do 3º lugar (pela D-02).
- JAM1-003 (`jam-1`): 1997/98 com tabela "calculada" de parte dos jogos.
- CUW1-001 (`cuw-1`): S.U.B.T. fora da tabela em 12 edições.
- CUW1-002 (`cuw-1`): 2023/24 abandonado com pódio de 3 clubes.
- TRI1-001 (`tri-1`): W Connection fora da tabela em 7 edições; vices 2004, 2006 e 2008.
- TRI1-002 (`tri-1`): 2004 e 2006-2009 sem a tabela agregada; vice 2007 Joe Public.
- TRI1-003 (`tri-1`): 1999 com a tabela do meio da temporada; vice Joe Public.
- TRI1-004 (`tri-1`): 1908, vice certo Casuals (sem o "+10").
- TRI1-005 (`tri-1`): 1976 FC Phoenix fora da tabela de 2023/24 a 2025/26.
- SUR1-001 (`sur-1`): 1966, vice Robinhood; certo Leo Victor (confirmar).
- SUR1-002 (`sur-1`): 1999/00 sem Moengotapoe e De Rest; 2025/26 sem o Transvaal.
- HAI1-003 (`hai-1`): falta o Clôture 2025/26 (Violette); confirmar numa 2ª fonte antes.

Esperam decisão (o site mostra a versão atual): SLV1-001 (Clausura 2020), TRI1-008 (1982 e 1983).
Só no banco (a tela não mostra "rebaixado"): HON1-003, CRC1-012, GUA1-007, SLV1-006, PAN1-005.

## Trinidad e Tobago (`tri-1`) — 11 ids

### `coleta/tri-1/ler_rsssf.py` (`linhas()`, CONSERTA_TEXTO)
- TRI1-001 (alta): ler "Vibe CT 105 W Connection"; vices 2004, 2006, 2008.
- TRI1-005 (alta): "1976 FC Phoenix" nas linhas de tabela (2023/24 a 2025/26).
- TRI1-004 (alta): 1908, "19- ?"; 2º Casuals, sem ajuste.

### `coleta/tri-1/importar.py` (`classificacao()`)
- TRI1-002 (alta): tabela agregada (fase regular + Big Six/Super Six); vice 2007 Joe Public.
- TRI1-003 (alta): 1999 Final Table; vice Joe Public.
- TRI1-007 (média): 1998 com 12 posições; vice Caledonia AIA.

### `coleta/tri-1/edicoes.py`
- TRI1-006 (média): 2023, fim do trecho em "Tier 2".
- TRI1-010 (baixa): 81 edições sem vice, pela lista da Wikipédia.
- TRI1-011 (baixa): nome "TT Premier Football League" desde 2023.
- TRI1-008 (alta, espera decisão D-CCC-01): campeão de 1982 e 1983.

### `coleta/comum-concacaf/rsssf_concacaf.py`
- TRI1-009 (média): ano da data (item 2 de "ANTES"); 2010/11 inteira um ano à frente.

## Curaçao (`cuw-1`) — 5 ids

### `coleta/cuw-1/ler_rsssf.py` e `importar.py`
- CUW1-001 (alta): S.U.B.T. em 12 edições ("(Kintjan, Willemstad)").
- CUW1-002 (alta): 2023/24, tabela inteira sem campeão nem vice, com nota.
- CUW1-005 (média, pela D-02): 1980, 1993 e 1994 com semifinalistas e a tabela.

### `coleta/comum-concacaf/rsssf_concacaf.py`
- CUW1-003 (média): ano da data (item 2 de "ANTES").
- CUW1-004 (média): data com estádio no colchete (item 1 de "ANTES"); finais de 2015, 2017, 2025/26.

## Jamaica (`jam-1`) — 10 ids

### `coleta/jam-1/ler_rsssf.py`, `importar.py` e `edicoes.py`
- JAM1-001 (alta): Olympic Gardens 1998/99 ("(Kingston?)").
- JAM1-002 (alta, pela D-02): pódio pela disputa do 3º lugar (6 edições).
- JAM1-003 (alta, pela D-02): 1997/98, tabela publicada do 5º ao 14º; Waterside fora.
- JAM1-004 (média): 1997/98, liga em "Primeira fase"; playoff lido uma vez.
- JAM1-005 (média): 2000/01, cortar a Jackie Bell.
- JAM1-008 (baixa): "Final de turno" com nome de desempate.
- JAM1-011 (baixa): ordem das fases de 2000/01 e 2004/05.
- JAM1-009 (baixa): 2011/12, jogos pelo ogol.

### `coleta/comum-concacaf/rsssf_concacaf.py`
- JAM1-006 (média): ano da data (item 2 de "ANTES"); lista `revisao/CCC/datas_ano_errado.csv`.
- JAM1-007 (média): data do mata-mata (item 1 de "ANTES").

## Suriname (`sur-1`) — 5 ids

### `coleta/sur-1/importar.py`, `ler_rsssf.py` e `edicoes.py`
- SUR1-001 (alta): 1966, não renumerar a "Top Final Table"; vice Leo Victor (2ª fonte).
- SUR1-002 (alta): Moengotapoe e De Rest (1999/00); Transvaal (2025/26, 8-6-10).
- SUR1-003 (média, pela D-02): 1963/64, 1973/74, 1975/76 com a tabela completa.
- SUR1-006 (média): tirar os "Wedstrijd van het Jaar"; final 1977/78 em 22 e 29/03/1979.

### `coleta/comum-concacaf/rsssf_concacaf.py`
- SUR1-004 (média): ano da data (item 2 de "ANTES").

Clubes (`coleta/comum-concacaf` e `data/coleta/sur-1/pacote/clubes.csv`):
- CL4-006 (baixa): "Nautico" vira "Nautico de Paramaribo".

## Haiti (`hai-1`) — 5 ids

### `coleta/hai-1/edicoes.py`
- HAI1-003 (alta): Clôture 2025/26 (Violette), depois de confirmar numa 2ª fonte.
- HAI1-001 (média): ano da data (item 2) e Troisième phase de 2005/06 em 2006.

### `coleta/comum-concacaf/rsssf_concacaf.py`
- HAI1-002 (média): data do mata-mata (item 1 de "ANTES").

### `coleta/hai-1/clubes_hai.py` e `explicacoes.py`
- HAI1-005 (baixa): Victory de Jacmel (2013-2014), se confirmado.
- HAI1-004 (baixa, espera decisão D-CCC-02): campeão de 1996.

## Costa Rica (`crc-1`) — 14 ids

### `coleta/crc-1/importar.py` (`classificacao()`, `situacao()`)
- CRC1-001 (alta): tabela acumulada em 1999/00 a 2003/04.
- CRC1-002 (alta): 2000/01 com todos os jogos.
- CRC1-004 (alta): 1932, vice Orión; tabela na ordem publicada.
- CRC1-012 (alta, só banco): rebaixado pela Aggregate Table.

### `coleta/crc-1/edicoes.py` e `ler_rsssf.py`
- CRC1-003 (alta): 1995/96, cortar a Segunda División.
- CRC1-005 (média): 1998/99, tirar os 2 jogos da 3ª divisão.
- CRC1-010 (média): Aggregate Table de 1971-1979; 1992/93 com a 1ª fase.
- CRC1-011 (baixa): fase "Grande final".
- CRC1-013 (baixa, pela D-03): Invierno/Verano de 2007/08 a 2016/17.

### `coleta/comum-concacaf/rsssf_concacaf.py` e `coleta/crc-1/outras_fontes.py`
- CRC1-008 (média): data do mata-mata (item 1).
- CRC1-007 (média): ano da data em 1999/00 e 2003/04 (item 2).
- CRC1-006 (média): "9 Guadalupe" sem ponto (item 3).
- CRC1-009 (média): casar a ESPN de novo, data a até 3 dias.

### `coleta/crc-1/autores.py`
- CRC1-014 (baixa): minuto e "peb" fora do nome.

## Guatemala (`gua-1`) — 9 ids

### `coleta/gua-1/importar.py`
- GUA1-001 (alta, pela D-02): vice = finalista; ordem por fase alcançada (23 edições).
- GUA1-002 (alta): vices antigos pela fase final (Wikipédia es).
- GUA1-007 (alta, só banco): rebaixado pela Tabla Anual.
- GUA1-009 (baixa): `num_clubes` = clubes da 1ª divisão.

### `coleta/gua-1/ler_rsssf.py`, `clubes_gua.py`, `autores.py`
- GUA1-003 (média): 1998/99, repescagem como "Desempate do rebaixamento".
- GUA1-004 (média): Fundazúcar = Azucareros (1996/97).
- GUA1-006 (baixa): 1997/98, "Fase final" (liga), não "Final".
- GUA1-008 (baixa): autores com a codificação certa (Fernández, Tránsito Montepeque).

### `coleta/comum-concacaf/rsssf_concacaf.py`
- GUA1-005 (média): data do mata-mata (item 1).

## El Salvador (`slv-1`) — 10 ids

### `coleta/slv-1/edicoes.py`, `explicacoes.py`, `importar.py`
- SLV1-002 (alta): 1987/88 vice FAS.
- SLV1-006 (alta, só banco): rebaixado pela Tabla Anual.
- SLV1-004 (média): 2020 Apertura e 2021 Clausura com todas as fases.
- SLV1-001 (alta, espera decisão SLV1-001 de `decisoes_CCB.md`): Clausura 2020 sem campeão?

### `coleta/comum-concacaf/rsssf_concacaf.py`
- SLV1-005 (média): data do mata-mata (item 1).
- SLV1-003 (média): Independiente de San Vicente (nome com número, item 3).

### `coleta/slv-1/ler_rsssf.py`, `autores.py`, `clubes_slv.py`
- SLV1-008 (baixa): grupo "A"/"B", não "Grupo A".
- SLV1-007 (baixa): estádio e notas fora dos autores.
- SLV1-010 (baixa): "Ferrocarril de Santa Ana".
- SLV1-009 (baixa, espera decisão SLV1-009 de `decisoes_CCB.md`): Hércules de 2025 separado.

## Honduras (`hon-1`) — 6 ids

### `coleta/hon-1/importar.py` e `edicoes.py`
- HON1-003 (alta, só banco): rebaixados pela Aggregate Table (56 edições sem).
- HON1-002 (média): tirar os jogos da Super Copa (1996/97, 1998 Clausura).
- HON1-005 (baixa): 1974, 3 pontos por vitória e pênaltis em `ajuste_pontos`.

### `coleta/comum-concacaf/rsssf_concacaf.py`
- HON1-001 (média): data do mata-mata (item 1); 319 jogos.

### `coleta/hon-1/autores.py` e `clubes_hon.py`
- HON1-006 (baixa): autores com lixo e letras perdidas.
- HON1-004 (média, espera decisão HON1-004 de `decisoes_CCB.md`): Progreso = Honduras Progreso.

## Panamá (`pan-1`) — 8 ids

### `coleta/pan-1/importar.py` e `edicoes.py`
- PAN1-005 (alta, só banco): rebaixados pela tabela acumulada.
- PAN1-002 (média): 1998/99, tirar o jogo da UNCAF; final em 1999-02-07.
- PAN1-007 (baixa): sem artilheiro na LINFUNA 1994/95 e 1995/96.

### `coleta/comum-concacaf/rsssf_concacaf.py`
- PAN1-004 (média): data do mata-mata (item 1).
- PAN1-001 (média): Sporting San Miguelito (nome com número, item 3).

### `coleta/pan-1/explicacoes.py` e `autores.py`
- PAN1-003 (baixa): 2023-04-31 vira 2023-03-31.
- PAN1-008 (baixa): 4 mandos trocados; conferir no ogol.
- PAN1-006 (baixa): autores com lixo.

## México (`mex-1`) — 10 ids

### `coleta/mex-1/importar.py`
- MEX1-001 (alta): "vice" só com campeão (item 5 de "ANTES").
- MEX1-007 (baixa): "Paulinho" nas 3 edições.
- MEX1-006 (baixa, espera decisão D-CCA-5): critério único nos torneios curtos.

### `coleta/comum-concacaf/rsssf_concacaf.py` e leitor da `mexhist`
- MEX1-002 (média): colunas GAVG e DIF pelo cabeçalho (1961/62 Guadalajara 41 pts e outras).
- MEX1-005 (média): data do mata-mata (item 1).

### `coleta/mex-1/edicoes.py` e `ler_rsssf.py` (FASES)
- MEX1-003 (média): Liga Mexicana 1920/21 e 1921/22, cortar na "Copa Tower".
- MEX1-004 (média): "Desempate do rebaixamento" (14 edições); 1972/73.

### `coleta/mex-1/autores.py`, `explicacoes.py`, `clubes_mex.py`
- MEX1-008 (baixa): "(1p" fora do nome do autor.
- MEX1-010 (baixa): 3 jogos de 1902/03 pela página mex1903.
- MEX1-011 (baixa, espera decisão D-CCA-2): Atlante e Necaxa (cidade de cada época).

## Estados Unidos (`usa-1`) — 15 ids

### `coleta/usa-1/ler_rsssf.py` (`tabelas_texto()`), `importar.py` e `explicacoes.py`
- USA1-001 (alta): 1926/27 vice Boston; manter a ordem publicada da ASL.
- USA1-002 (alta): linhas com J ≠ V+E+D aceitas; conferir as 14 edições da ASL.
- USA1-003 (média): "ajustes" inventados (Fall River 1923/24 = 44 pts).
- USA1-008 (média): tabelas de 1999 e 2002 (formatos SOW/SOL e ETW/ETL).
- USA1-004 (média): 1996, mando invertido em 160 jogos.
- USA1-009 (média): 2004, os 2 jogos que faltam.
- USA1-014 (baixa): Detroit 1968, gols 48-65.

### `coleta/usa-1/ler_rsssf.py` (FASES)
- USA1-007 (média): MLS Cup como "Final" (2001, 2002, 2010).
- USA1-016 (baixa): fases de 1996 e play-in de 2020.

### `coleta/comum-concacaf/rsssf_concacaf.py`
- USA1-005 (média): data dos playoffs (item 1).
- USA1-006 (média): "Moved Match(es) [data]" (item 1).

### `coleta/usa-1/importar.py`, `autores.py`, `clubes_usa.py`
- USA1-011 (média): assistência fora do nome do autor (1996).
- USA1-010 (média, espera decisão D-CCA-4): artilheiro só da fase regular.
- USA1-012 (média, espera decisão D-CCA-1): Toronto Metros-Croatia = Toronto Blizzard.
- USA1-013 (baixa, espera decisão D-CCA-3): nomes de época na ASL.

## Canadá (`can-1`) — 7 ids

### leitor de tabelas (`coleta/can-1/ler_rsssf.py`, `clubes_can.py`)
- CAN1-001 (alta): "Vancouver 86ers" (item 3).
- CAN1-002 (alta): "York 9 FC" (item 3).

### `coleta/can-1/explicacoes.py`
- CAN1-003 (média): Toronto Blizzard 1988 na tabela.
- CAN1-004 (média): tirar os ajustes inventados de 1987 e 1990.
- CAN1-007 (baixa): 4 datas de 2026 e playoffs de 2025.

### `coleta/comum-concacaf/rsssf_concacaf.py` e `coleta/can-1/importar.py`
- CAN1-005 (média): data dos playoffs (item 1).
- CAN1-006 (baixa): artilheiro da CPL pela lista.

## Todas as ligas do Caribe e Panamá

### `coleta/comum-concacaf/` (baixar_ogol)
- CL4-035 (baixa): guardar os calendários do ogol (hai, jam, pan, sur, tri, cuw, can) para os escudos.

## Causas comuns

- **Data herdada no mata-mata** (cerca de 1.800 jogos): HON1-001 é o principal; CRC1-008, GUA1-005, SLV1-005, PAN1-004,
  USA1-005, USA1-006, MEX1-005, CAN1-005, JAM1-007, HAI1-002 e CUW1-004 saem juntos; CRC1-009 vem depois.
- **Ano da data** (cerca de 2.200 jogos): JAM1-006 é o principal; CUW1-003, HAI1-001, TRI1-009, SUR1-004, CRC1-007,
  PAN1-003.
- **Clube que jogou e sumiu da tabela** (nome fora do padrão): TRI1-001 é o principal; TRI1-005, CUW1-001, JAM1-001,
  SUR1-002, CAN1-001, CAN1-002, CRC1-006, SLV1-003, PAN1-001. A conferência do item 4 evita os próximos.
- **Vice em edição sem campeão**: MEX1-001 é o principal (coleta); CUW1-002 igual. No painel é o RC4-018 (agente 1).
- **Classificação de um torneio só / vice da fase regular**: CRC1-001 é o principal; CRC1-002, GUA1-001, GUA1-002,
  SLV1-004, TRI1-002, TRI1-003, TRI1-007, JAM1-002, JAM1-003, CUW1-005, SUR1-003.
- **Rebaixados que faltam** (só banco): HON1-003 é o principal; CRC1-012, GUA1-007, SLV1-006, PAN1-005.
- **Outra competição dentro da edição**: CRC1-003 é o principal; HON1-002, PAN1-002, MEX1-003, JAM1-005, TRI1-006,
  CRC1-005, SUR1-006.
- **Autores com lixo**: HON1-006 é o principal; CRC1-014, GUA1-008, SLV1-007, PAN1-006, MEX1-008, USA1-011.
- **"Ajuste" inventado pela diferença da tabela**: USA1-003 é o principal; CAN1-004, TRI1-004, MEX1-002.
- **Escudos** (agente 1, fora deste plano): USA1-015, MEX1-009, HON1-007, CRC1-015, GUA1-010, SLV1-011; os do Caribe
  dependem do CL4-035.

## Fontes novas a usar

Detalhes em `docs/revisao/fontes.md` e em `revisao/rodada4/fontes_CCA.md`, `_CCB.md` e `_CCC.md`.
- transfermarkt (gesamtspielplan): datas, mandos e 3ª opinião de placar (MLS 1996-1998, Costa Rica, Panamá).
- Wikipédia es (páginas das ligas e temporadas): vices, rebaixados, Tabla Anual (México, América Central).
- Wikipédia en: ASL, NASL, CSL e CPL por temporada; listas de campeões e vices do Caribe; El Salvador e Panamá.
- Wikipédia fr (Haiti) e nl (Curaçao, Suriname).
- canpl.ca (CPL), El Gráfico (El Salvador), ogol (Jamaica 2008/09-2025/26).
- ESPN (já baixada pela coleta): datas dos playoffs de 2002 em diante.

Cobre 117 de 117 ids abertos de `coleta-concacaf` no `achados.csv` (03/12/2026).
