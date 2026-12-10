# Plano de correção — coleta América do Sul

> **Reconferência de 10/12/2026:** este plano foi reconferido no pacote. O que falta, em ordem (regressões e
> código comum antes de voltar a coletar), está em `docs/revisao/recado-rc5-2026-12-10.md`, seção "Agente 4 (coleta América do Sul)".
> Achados novos: RC5-xxx (e PAR2/HUN1 nas coletas América do Sul e Europa). A nota de cada id está no fim de
> `o_que_a_fonte_diz` do `achados.csv` ("RECONF 10/12: ..."). Ids que esta lista dá como abertos podem já estar
> corrigidos: vale a coluna `situacao` do `achados.csv`.

Para: agente de coleta América do Sul (agente 4). Revisão de 03/12/2026 (4ª rodada: reconferência RC4, clubes CL4,
painel PN4 e grupos SAA, SAB e SAC). Substitui o plano de 22/11.
Competições com id aberto: Argentino (`arg-1`), Uruguaio (`uru-1`), Chileno (`chi-1`), Colombiano (`col-1`), Paraguaio
(`par-1`), Peruano (`per-1`), Equatoriano (`ecu-1`), Boliviano (`bol-1`), Venezuelano (`ven-1`), as 2ªs divisões
(`arg-2`, `col-2`, `ecu-2`, `uru-2`) e as copas (`arg-copa`, `chi-copa`, `col-copa`, `ecu-copa`, `par-copa`, `uru-copa`,
`ven-copa`).


## Numeração das decisões

Este plano cita as decisões pelo id provisório do revisor. A numeração final (respostas do Guilherme) está em
`docs/revisao/decisoes-guilherme.md`:

| Id do revisor | Decisão |
|---|---|
| CHICOPA-001 | D-52 |
| D-26 (SAB) | D-26 |
| D-27 (SAB) | D-48 |
| D-28 (SAB) | D-49 |
| D-30 (SAB) | D-29 |
| D-31 (SAB) | D-50 |
| D-SAA-01 | D-54 |
| D-SAA-02 | D-55 |
| D-SAA-03 | D-47 |
| VENCOPA-002 | D-57 |

## Como usar

1. Só comece quando o Guilherme mandar corrigir. A exceção é "ANTES DA PRÓXIMA COLETA": os revisores pedem parar antes
   da `par-2` para fazer os itens 1 e 2 (são defeitos que vão se repetir).
2. Corrija na ordem: "ANTES DA PRÓXIMA COLETA", "ERRADO NO AR", depois cada competição de cima para baixo.
3. Cada linha é um resumo. A correção completa de cada id está no `docs/revisao/achados.csv`, coluna
   `o_que_a_fonte_diz`, depois de "SUGESTÃO:" (e "COMPLEMENTO"). Nos ids antigos (AR, QU, UY, CH, CO, PY, PE, EC), a nota
   da reconferência de 03/12 diz o que falta (`revisao/rodada4/reconferencia_RC4.csv` e
   `docs/revisao/reconferencia-2026-12-03.md`).
4. "espera decisão ...": o Guilherme ainda não respondeu. As decisões novas (D-26 em diante) estão sendo montadas em
   `docs/revisao/decisoes-guilherme.md`; o texto de cada uma está em `revisao/rodada4/decisoes_SAA.md` (D-SAA-01 a 03),
   `_SAB.md` (numeradas D-26 a D-32 pelo revisor: aqui "SAB D-26"...) e `_SAC.md` (CHICOPA-001, VENCOPA-002,
   COLCOPA-003). "pela D-02", "pela D-18", "pela D-22": decisões já respondidas em 22/11.
5. Identifique jogos por competição + data + clubes, nunca pelo `partida_id`.
6. Depois de cada liga: `python coleta/<slug>/importar.py`, `conferir.py`,
   `python coleta/comum-sulamerica/testar_carga.py <slug> <scratch>`, `documentar.py`. Os scripts da revisão devem zerar
   no que foi corrigido: `revisao/SAB/datas_ano_errado.py`, `duas_divisoes.py`, `sobe_desce.py`.
7. No fim: escreva os ids corrigidos em `docs/coleta/pedidos-sulamerica.md` e rode as varreduras
   `python -I revisao/tela/varredura.py` e `python -I revisao/tela/datas_repetidas.py` (copie e troque a lista de
   competições). O agente 1 recarrega o banco e publica.

## ANTES DA PRÓXIMA COLETA (`par-2`)

1. **Leitor comum de datas** — `coleta/comum-sulamerica/rsssf_sul.py` (reimportar as ligas e comparar os pacotes, plano
   de coleta 2.3):
   - `_DATA` / `achar_data`: mês por extenso com mais de 5 letras ("August 13"), `[A-Za-z]{3,9}` conferido com `_mes`.
     Resolve: BOL1-007 (400 jogos; também 93 linhas da `arg-1`, 29 da `arg-2` e 4 da `chi-1`).
   - `_DATA_TITULO`: colchete que fecha na linha seguinte ("First Leg [May 6, Estadio...;") e "[Mmm d, <estádio>]".
     Resolve: VEN1-003, URU2-003.
   - `ler().fixa_data`: ano escrito numa data vale só para a linha; virada de ano uma vez, nunca além de `ano_fim`.
     Resolve: ARG2-004 (2.000 jogos). Depois rodar `datas_ano_errado.py` em todas as ligas (a `arg-1` tem 328 jogos
     fora da temporada: ver se é o mesmo defeito).
   - Data do título só na própria rodada (`coleta/col-1/wikipedia_jogos.py`): RC4-003.
2. **Classificação final pela D-02** — `classificacao()` de cada liga: soma de todos os jogos da temporada; ordem:
   campeão, vice, última fase de liga, fase alcançada; não descartar a tabela acumulada. Resolve: VEN1-002, BOL1-009,
   BOL1-001, VEN1-001, ARG2-007, ECU2-001, URU2-001, RC4-021, RC4-022, RC4-023 e o que falta de CO-002, EC-001, EC-003.
3. **Vice** — o vice da lista não é posto em 2º por cima da tabela da página (VEN1-005); sem campeão, sem vice
   (ARG2-010). O lado do painel é o RC4-019 (agente 1).
4. **Copas** — `coleta/comum-sulamerica/copa_rsssf.py`: vencedor da "Disputa do 3º lugar" em 3º (PARCOPA-001); não
   herdar a data do título para fase sem data (CHICOPA-002, VENCOPA-001); listar jogos com placar diferente da ESPN
   (ARGCOPA-003).
5. **Casamento com a ESPN** — exigir ao menos um lado reconhecido e data a até 3 dias (`outras_fontes.py`): ARG2-009,
   BOL1-008.
6. **Nomes de clube** — conferir contra o banco antes do commit (plano 2.2: cidade primeiro): ARG2-002, ARG2-003.

## ERRADO NO AR (altos já visíveis no site)

Argentino (`arg-1`):
- AR-005: 2008/09 Apertura, ordem dos empatados (Arsenal 6º; Godoy, Banfield e Argentinos).
- AR-010: 1912 Asociación, 64 jogos de Alumni, Estudiantes, GEBA e Porteño continuam.
- AR-012: 1895, tabela sem os W.O. (Lomas 2º com 10 pts abaixo do Flores).
- AR-013: 1896, Belgrano x Lomas Athletic repetido (22 jogos, eram 20).

Uruguaio (`uru-1`):
- UY-006: 2003 e 2008/09 ainda com a tabela de um torneio.

Chileno (`chi-1`):
- CH-005: 1969 e 1970 sem os bônus do Nacional.
- CH-007: 1985, os 2 jogos errados (falta 3ª fonte).
- CH-009: 1997 Apertura com a tabela anual (junto com RC4-021).

Colombiano (`col-1`):
- CO-001: 1989 sem campeão, com vice no site (falta o painel: RC4-025).
- CO-002: ordem dentro dos quadrangulares (pela D-02).
- CO-004: 1966 com 350 de 364 jogos.
- CO-006: faltam jogos em 1986 e 1988 (1988 é regressão: RC4-002).

Paraguaio (`par-1`):
- PY-003: 1919, 1925 e 1944 com tabela cortada.
- PY-004: 1989 sem a tabela final de 12 clubes.

Equatoriano (`ecu-1`):
- EC-001: 1988, LDU de Quito em 6º (junto com RC4-023).
- EC-003: 2012, 3º e 4º trocados.

Boliviano (`bol-1`):
- BOL1-001: 1994 com só o Grupo A da 1ª fase.
- BOL1-009: classificação de uma fase em 1990, 1991, 1993, 2002, 2010 Ap. e 2024.

Venezuelano (`ven-1`):
- VEN1-001: 2021, Hexagonal B dentro da "Final".
- VEN1-002: tabela de um torneio nas temporadas com Apertura e Clausura (~25).
- VEN1-005: 1966, vice certo Portugués.

2ªs divisões:
- ARG2-002 (`arg-2`): jogos do Talleres de Remedios de Escalada (2024, 2025) no Talleres de Córdoba.
- ARG2-003 (`arg-2`): jogos do Unión de Mar del Plata (2015) no Unión de Santa Fe.
- ARG2-007 (`arg-2`): 1969, 1970 e 2004/05 a 2006/07 com a tabela de uma fase.
- ECU2-001 (`ecu-2`): tabela de uma etapa em 2000, 2014-2018, 2021-2024.
- ECU2-002 (`ecu-2`): 2018, vice certo América de Quito.
- URU2-001 (`uru-2`): vice = clube do playoff do 3º acesso (2009/10 a 2025).

Copas:
- PARCOPA-001 (`par-copa`): 3º e 4º de 2023 e 2024 trocados.

Esperam decisão (o site mostra a versão atual): ARG2-001 (SAB D-26), COL2-001 (SAB D-27), ECU2-003 (SAB D-30),
BOL1-002 e BOL1-005 (D-SAA-01, D-SAA-02), CHICOPA-001, VENCOPA-002.
Só no banco (a tela não mostra "rebaixado"): CH-010, CO-007, EC-004, PE-003.

## Colombiano (`col-1`) — 14 ids

### `coleta/col-1/importar.py` e `explicacoes.py`
- CO-002 (alta, pela D-02): dentro dos quadrangulares, ordem da tabela da última fase (2002 Ap e outras).
- CO-007 (alta, só banco, pela D-18): 2021 Finalización, Huila e Quindío rebaixados; nota do Pereira 1996/97.
- CO-016 (média): bônus das fases finais (1983-1988, 1992-1994, 1998) fora de `ajuste_pontos`.
- CO-015 (média): faltam 1974 Cali e os outros da lista (3ª fonte).
- CO-022 (baixa): 268 divergências só com "a página não diz qual".
- CO-001 (alta): vice certo em 100 de 101; falta 1989 no painel (RC4-025, agente 1).

### `coleta/col-1/wikipedia_jogos.py`
- RC4-002 (média): voltar os 118 jogos (1988 Finalización, Copa de la Paz 1984): descartar a matriz só quando repete.
- RC4-003 (média): data do título só na própria rodada (1956, 1964, 1975, 1979).
- CO-006 (alta): 1986 (tabelas Apertura + Clausura) e 1988 (sai com o RC4-002).
- CO-004 (alta): 1966, os 14 jogos que faltam.
- CO-019 (baixa): 1986 `num_clubes` 14 (junto com o CO-006).
- CO-012 (média): grupos A/B dos quadrangulares de 1989 e 1995/96.
- CO-020 (baixa): datas das rodadas que faltam (1952-1955, 1958-1959...).
- CL4-026 (média): 1971 "Santa Fe x Santa Fe" (rodada 23): achar o adversário.

## Chileno (`chi-1`) — 13 ids

### `coleta/chi-1/importar.py` (`classificacao()`)
- CH-009 (alta): 1997 Apertura com a tabela do Apertura + desempate (sai com RC4-021).
- RC4-021 (média): 1997 Apertura sem a tabela anual; rebaixados só no Clausura.
- RC4-022 (média, pela D-02): 3º/4º = semifinalistas (2011 Ap, 2009 Cl, 2011 Cl).
- CH-005 (alta): 1969 e 1970 com os bônus do Metropolitano/Provincial.
- CH-007 (alta): 1985, os 2 jogos (3ª fonte).
- CH-010 (alta, só banco): 53 quedas de 1955-1996 pelas linhas "RELEGATED:" da chilehist.
- CH-015 (média): punições nas calculadas (2003 Cl, 2004 Cl).

### `coleta/chi-1/ler_rsssf.py`, `explicacoes.py` e importar
- CH-012 (média): finais de ida e volta na mesma data em 11 edições (2003-2007).
- CH-014 (média): 1988 Naval 1-1 O'Higgins, conferir a data.
- CH-013 (média): reabrir as outras divergências de 1990-1995 com o transfermarkt.
- CH-018 (média, pela D-17 d): artilheiros de 2013/14 a 2020; 1968 e 1998.
- CH-028 (baixa): datas de 1959, 1967, 1969 e 1970 pelo ogol já baixado.
- PN4-016 (baixa): região "Metropolitana de Santiago" em todos.

## Argentino (`arg-1`) — 10 ids

### `coleta/arg-1/importar.py` e `explicacoes.py`
- AR-013 (alta): 1896, tirar o 2º Belgrano x Lomas Athletic de 17/08.
- AR-010 (alta): 1912 Asociación, tirar os jogos dos 4 clubes que saíram.
- AR-012 (alta): 1895, W.O. com lado na soma (Lomas 13 pts em 10 j).
- AR-005 (alta, pela D-19): 2008/09 Apertura, ordem dos empatados.
- AR-020 (média): falta 1965 (Racing com o 2-2 contado).
- QU-004 (média): 1989/90 Newell's 1-2 Boca "suspenso aos 89'": awd ou nota.
- QU-005 (baixa): 3 datas do Boca sem 3ª fonte: só anotar.

### `coleta/arg-1/ler_rsssf.py` e `edicoes.py`
- AR-023 (média): faltam 1990/91 (final) e 1920 Asociación (13 jogos do Boca).
- AR-025 (média): fases de desempate que faltam (lista na nota da reconferência).

### banco
- AR-034 (baixa): pacote limpo; o banco guarda os nomes antigos: sai com a recarga limpa (RC4-020, agente 1).

## Boliviano (`bol-1`) — 12 ids

### `coleta/comum-sulamerica/rsssf_sul.py`
- BOL1-007 (média): mês por extenso (item 1 de "ANTES").

### `coleta/bol-1/edicoes.py`, `importar.py` (`classificacao()`)
- BOL1-001 (alta, pela D-02): 1994, fases "Final do Apertura" e "Desempate do rebaixamento"; ordem do playoff.
- BOL1-009 (alta, pela D-02): soma da edição em 1990, 1991, 1993, 2002, 2010 Ap., 2024.
- BOL1-008 (média): "2011 Adecuación", "2017 Clausura" e "2017 Apertura (Adecuación)"; refazer a ESPN.

### `coleta/bol-1/wikipedia_jogos.py` (FASES) e `explicacoes.py`
- BOL1-003 (média): 1983, "Desempate do 2º lugar" e "Desempate do rebaixamento".
- BOL1-004 (média): finais de 1987, 1989, 1991, 1992 e 1995 com o nome certo.
- BOL1-002 (alta, espera decisão D-SAA-01): 1982, fases "Final" e "Desempate do vice"; o vice espera.
- BOL1-010 (média, espera decisão D-SAA-01): critério do vice de 1977-1999.
- BOL1-005 (alta, espera decisão D-SAA-02): vice de 1968 Litoral.
- BOL1-006 (média, espera decisão D-SAA-02): vice de 1963.
- BOL1-012 (baixa): artilheiro de 2010 Ap. (3ª fonte) e "Abdiel Arroyo".
- BOL1-013 (baixa): 63 placares diferentes da ESPN (3ª fonte).

## Venezuelano (`ven-1`) — 10 ids

### `coleta/ven-1/edicoes.py` e `importar.py`
- VEN1-001 (alta): 2021, fase "Hexagonal B"; Hexagonal A em 1-6, B em 7-11.
- VEN1-002 (alta, pela D-02): soma da edição nas temporadas com Apertura e Clausura.
- VEN1-005 (alta): 1966 vice Portugués; tirar 1966 de EXPLICACOES.
- VEN1-012 (média): 1966 Litoral com 15 pts (CONSERTA_TEXTO venez66).
- VEN1-004 (média): "Final do Apertura", "Final do Clausura" e "Final" (2016-2019, 2024, 2025).
- VEN1-006 (média, espera decisão D-SAA-03): Adecuación 2015.

### `coleta/comum-sulamerica/rsssf_sul.py`
- VEN1-003 (média): colchete que fecha na linha seguinte (item 1); 1999/00 em 2000.

### `coleta/ven-1/explicacoes.py`, `ler_rsssf.py`, importar
- VEN1-010 (baixa): 8 W.O. do Aragua FC sem a data de 1973-11-02.
- VEN1-009 (baixa): 1986 Marítimo x Estudiantes, anotar.
- VEN1-007 (baixa): 4 artilheiros, 3ª fonte.

## Argentino 2ª divisão (`arg-2`) — 15 ids

### `coleta/arg-2/clubes_arg2.py`
- ARG2-002 (alta): "CA Talleres" 2024-2025 = Talleres de Remedios de Escalada.
- ARG2-003 (alta): clube novo "Unión de Mar del Plata" (2015).
- ARG2-014 (baixa, espera decisão SAB D-31): Banfield Athletic 1899-1900 (só se mudar).

### `coleta/arg-2/importar.py` e `edicoes.py`
- ARG2-007 (alta, pela D-02): todos os jogos em 1969, 1970, 2004/05 a 2006/07.
- ARG2-006 (média): 1970, "Grupo do rebaixamento" (28 jogos).
- ARG2-010 (baixa): 1948 sem vice.
- ARG2-013 (baixa, pela D-01): Primera Nacional 2026.
- ARG2-001 (alta, espera decisão SAB D-26): campeão de 1970 (rec. Ferro).
- ARG2-011 (média, espera decisão SAB D-28): 2014 sem campeão?

### `coleta/comum-sulamerica/rsssf_sul.py` e `coleta/arg-2/explicacoes.py`
- ARG2-004 (média): `fixa_data` (item 1) e arg2-27 "[Jan 8, 1932]".
- ARG2-017 (média): 1996/97, rodada interzonal lida uma vez (32 jogos a mais).
- ARG2-008 (média): Reducido 2024, 2 jogos repetidos.
- ARG2-005 (média): 1939, tirar o "[R]" do Talleres (RE).
- ARG2-012 (média): 25 placares, só com 3ª fonte.

### `coleta/arg-2/outras_fontes.py`
- ARG2-009 (média): `casar()` exige um lado reconhecido; limpar os 7 jogos.

## Equatoriano (`ecu-1`) — 6 ids

### `coleta/ecu-1/importar.py` e `ler_rsssf.py`
- EC-001 (alta, pela D-02): falta 1988 (sai com o RC4-023).
- RC4-023 (média, pela D-02): 1988, LDU de Quito 3º, Barcelona 4º.
- EC-003 (alta): 2012, LDU de Loja 3º, LDU de Quito 4º; fases "Disputa".
- EC-004 (alta, só banco, pela D-18): falta 2005 Ap. Deportivo Quevedo; nota de 1970-1981.
- EC-015 (média, pela D-20 c): 2025 El Nacional x Delfín como W.O. 0-3.
- EC-017 (baixa): 1988, LDU de Portoviejo com 2 jogos em 20/04.

## Equatoriano 2ª divisão (`ecu-2`) — 7 ids

### `coleta/ecu-2/importar.py`, `wiki_tabelas.py`, `edicoes.py`, `clubes_ecu2.py`
- ECU2-001 (alta, pela D-02): tabela acumulada em 2000, 2014-2018, 2021-2024.
- ECU2-002 (alta): 2018 vice América de Quito (sai com o ECU2-001).
- ECU2-004 (média): vices de 30 edições pela RSSSF (ecua2champ) e es.
- ECU2-005 (média): 2009 Azogues x Imbabura, só com 3ª fonte.
- ECU2-006 (baixa): cidades de 15 clubes.
- ECU2-007 (baixa, pela D-01): Serie B 2026.
- ECU2-003 (alta, espera decisão SAB D-30): 1988, "9 de Octubre de Manta".

## Paraguaio (`par-1`) — 5 ids

### `coleta/par-1/importar.py` e `explicacoes.py`
- PY-003 (alta): 1919, 1925 e 1944 inteiras ("?.Olimpia", "4 Nacional" sem ponto).
- PY-004 (alta): 1989 com a Final Table de 12 clubes (J e pontos).
- PY-009 (média): datas que faltam (desempate do 2015 Clausura e outras).
- PY-025 (baixa): uma grafia por estádio.
- PY-015 (baixa): pacote certo; o banco não atualizou a cidade: sai com a recarga limpa (RC4-020, agente 1).

## Uruguaio (`uru-1`) — 6 ids

- UY-006 (alta): `importar.py`, 2003 e 2008/09 pela Aggregate Table.
- UY-014 (média): datas das finais de 1994, 1996 e 2017.
- UY-016 (baixa): placares de 1933-1959 sem 3ª fonte: anotar em EXPLICACOES.
- UY-003 (média) e UY-008 (baixa, pela D-22): pacote certo (sem vice em 1948 e 1947); falta o painel (RC4-019).
- UY-023 (baixa): nome antigo no banco: sai com a recarga limpa (RC4-020).

## Uruguaio 2ª divisão (`uru-2`) — 5 ids

- URU2-001 (alta, pela D-02 e D-22): `importar.py`, vice = 2º da tabela anual (2009/10-2025).
- URU2-002 (baixa): `edicoes.py`, 28 vices pela lista es.
- URU2-003 (baixa): data "[Mmm d, <texto>]" (item 1).
- URU2-004 (baixa): `explicacoes.py`, 2018 Cerro Largo x Tacuarembó em 06/10.
- URU2-005 (média): 3 jogos, só com 3ª fonte.

## Peruano (`per-1`) — 9 ids

### `coleta/per-1/importar.py`, `edicoes.py`, `explicacoes.py`
- PE-003 (alta, só banco): 1979, voltar a marca do León de Huánuco.
- PE-011 (média): 1987, "Final do Regional" como liga de 6; tirar Universitario x Huaral.
- PE-012 (média): 1988, tirar os 4 jogos de 16/10 da "Fase final".
- RC4-010 (baixa): "Fase final do Regional" (1987, 1988).
- PE-009 (média): 2015 Final do Clausura e as outras datas que faltam.
- PE-017 (média): 1975 e 1999 sem 3ª fonte: anotar.
- PE-018 (média): 2022, ajustes de Alianza, Ayacucho e Vallejo pela es.
- PE-019 (média, pela D-06): pontos de 1912-1917 pela RSSSF.
- PE-023 (baixa): observação de 1912-1921 ("já há tabela").

## Colombiano 2ª divisão (`col-2`) — 4 ids

- COL2-004 (baixa): `wikipedia_jogos.py`, texto do link depois do "|"; cidades de 4 clubes.
- COL2-003 (baixa, pela D-01): 2026-I e 2026-II.
- COL2-001 (alta, espera decisão SAB D-27): 2025-I e 2025-II.
- COL2-002 (média, espera decisão SAB D-29): vice de 2002.

## Copas — 21 ids

### `coleta/comum-sulamerica/copa_rsssf.py` (as 7 copas)
- PARCOPA-001 (alta): vencedor da disputa do 3º lugar em 3º (par-copa 2023, 2024; reconferir chi-copa 1958 e 1959).
- CHICOPA-002 (média): não herdar a data do título (146 jogos).
- VENCOPA-001 (média): idem (164 jogos); data da Wikipédia es onde houver.
- ARGCOPA-003 (baixa): listar os jogos com placar diferente da ESPN.

### `coleta/chi-copa/importar.py`
- CHICOPA-003 (média): pênaltis de 2012/13 e os outros desempates.
- CHICOPA-005 (baixa): ordem das fases de 2012/13.
- CHICOPA-004 (baixa): anotar a divergência dos pênaltis da final de 1994.
- CHICOPA-001 (alta, espera decisão CHICOPA-001): 1983 = Copa Polla Gol?

### `coleta/ven-copa/importar.py`
- CL4-025 (média): "UCV Aragua" e "UA Aragua" com cadastros próprios.
- VENCOPA-003 (baixa): tabela publicada nas 7 edições "só tabela".
- VENCOPA-002 (alta, espera decisão VENCOPA-002): vice de 1971.

### `coleta/col-copa/importar.py` e `clubes_copa.py`
- COLCOPA-001 (média): 5 placares (2014-2018).
- COLCOPA-002 (média): pênaltis de 2008; conferir 2021.
- COLCOPA-004 (baixa): volta da final de 2017 em 08/11.
- COLCOPA-003 (média, espera decisão COLCOPA-003): Depor FC = Atlético FC de Cali.

### `coleta/ecu-copa/`, `par-copa/`, `arg-copa/`, `uru-copa/`
- ECUCOPA-001 (média): 2018/19, abril a novembro em 2019.
- ECUCOPA-002 (média): Liga de Cuenca = LDU de Cuenca.
- PARCOPA-003 (média): Atlético 3 de Febrero = 3 de Febrero.
- PARCOPA-002 (baixa): regex "Third Place (Playoff|Match)".
- ARGCOPA-001 (média): 3 placares (2013/14, 2018/19, 2022).
- URUCOPA-001 (baixa): 2 placares de 2025, 3ª fonte.

## Causas comuns

- **Classificação de um torneio só / sem a D-02**: VEN1-002 é o principal; BOL1-009, BOL1-001, VEN1-001, ARG2-007,
  ECU2-001, ECU2-002, URU2-001, RC4-021, RC4-022, RC4-023, CO-002, EC-001, EC-003, CH-009, UY-006.
- **Datas do leitor comum**: ARG2-004 é o principal (ano); BOL1-007 (mês por extenso), VEN1-003 e URU2-003 (colchete),
  RC4-003 (título da rodada). Restos antigos: AR-023, PE-009, CH-012, UY-014, PY-009.
- **Data herdada nas copas**: CHICOPA-002 é o principal; VENCOPA-001, COLCOPA-004.
- **Vice/pódio em edição sem campeão**: o pacote já está certo em UY-003, UY-008 e CO-001; falta o painel (RC4-019 e
  RC4-025, agente 1). Mesma família: ARG2-010 (pacote) e ARGCOPA-002 (painel).
- **Recarga que não apaga** (agente 1, RC4-020): AR-034, UY-023, PY-015 fecham quando o banco for refeito do zero.
- **Pênaltis e desempates que faltam**: CHICOPA-003 é o principal; COLCOPA-002.
- **Fases com nome errado**: BOL1-004 é o principal; BOL1-002, BOL1-003, VEN1-004, PE-011, PE-012, RC4-010,
  PARCOPA-002, CHICOPA-005.
- **Clubes juntados ou trocados**: ARG2-002 e ARG2-003 (principais); CL4-025, CL4-026, ARG2-009 (ESPN), COLCOPA-003,
  ECUCOPA-002, PARCOPA-003.
- **Rebaixados só no banco**: CH-010 é o principal; CO-007, EC-004, PE-003.
- **Edições de 2026 (D-01)**: ARG2-013, COL2-003, ECU2-007.

## Fontes novas a usar

Detalhes em `docs/revisao/fontes.md` e em `revisao/rodada4/fontes_SAA.md`, `_SAB.md`, `_SAC.md` e `_CL4.md`.
- Wikipédia es: páginas de temporada da Bolívia, da Venezuela e das 2ªs divisões; "Historial" das ligas; páginas de
  edição das copas (cache em `data/cache/revisao/SAC/`).
- RSSSF: páginas de temporada (não só a lista de campeões): ecua2champ, chilehist ("RELEGATED"), "Final Table" antigas.
- ESPN (já baixada pelas coletas): datas e placares (casar com data a até 3 dias).
- BDFA (bdfa.com.ar) e jornais (El Gráfico, Clarín): 3ª opinião de placar na Argentina.
- Transfermarkt (gesamtspielplan): 3ª opinião de data e placar.
- AUF (auf.org.uy): Uruguai e Copa AUF.

Cobre 137 de 137 ids abertos de `coleta-sulamerica` no `achados.csv` (03/12/2026).
