# Plano de correção — coleta Brasil

> **Reconferência de 10/12/2026:** este plano foi reconferido no pacote. O que falta, em ordem (regressões e
> código comum antes de voltar a coletar), está em `docs/revisao/recado-rc5-2026-12-10.md`, seção "Agente 2 (coleta Brasil)".
> Achados novos: RC5-xxx (e PAR2/HUN1 nas coletas América do Sul e Europa). A nota de cada id está no fim de
> `o_que_a_fonte_diz` do `achados.csv` ("RECONF 10/12: ..."). Ids que esta lista dá como abertos podem já estar
> corrigidos: vale a coluna `situacao` do `achados.csv`.

Para: agente 2 (coleta Brasil). Revisão de 03/12/2026 (4ª rodada: reconferência RC4, clubes CL4, painel PN4 e grupos
BRA, BRB e BRC). Substitui o plano de 22/11.
Competições com id aberto: Paulista (`bra-sp-1`), A2 (`bra-sp-2`), Série C, Copa do Brasil e os estaduais: Carioca
(`bra-rj-1`), Gaúcho (`bra-rs-1`), Paranaense (`bra-pr-1`), Mineiro (`bra-mg-1`), Catarinense (`bra-sc-1`), Goiano
(`bra-go-1`), Baiano (`bra-ba-1`), Pernambucano (`bra-pe-1`), Cearense (`bra-ce-1`), Alagoano (`bra-al-1`), Paraense
(`bra-pa-1`), Mato-Grossense (`bra-mt-1`) e Amazonense (`bra-am-1`). Série D: nada aberto.


## Numeração das decisões

Este plano cita as decisões pelo id provisório do revisor. A numeração final (respostas do Guilherme) está em
`docs/revisao/decisoes-guilherme.md`:

| Id do revisor | Decisão |
|---|---|
| D-26 (BRA) | D-27 |
| D-BRB-01 | D-56 |
| D-BRB-02 | D-56 |
| D-BRB-03 | D-56 |
| D-BRB-04 | D-63 |
| D-BRB-05 | D-63 |
| D-BRB-06 | D-60 |
| D-BRC-01 | D-56 |
| D-BRC-02 | D-63 |
| D-BRC-03 | D-59 |
| D-BRC-04 | D-56 |
| D-BRC-05 | D-58 |

## Como usar

1. Só comece quando o Guilherme mandar corrigir. A exceção é "ANTES DA PRÓXIMA COLETA": faça antes do Potiguar (os
   importadores dos estaduais são cópias uns dos outros, e os mesmos erros vão se repetir).
2. Corrija na ordem: "ANTES DA PRÓXIMA COLETA", "ERRADO NO AR", depois cada competição de cima para baixo.
3. Cada linha é um resumo. A correção completa de cada id está no `docs/revisao/achados.csv`, coluna
   `o_que_a_fonte_diz`, depois de "SUGESTÃO:". Nos ids antigos (SP, A2, QC, SC, CB, CL, RC4), a nota da reconferência de
   03/12 diz o que falta (`revisao/rodada4/reconferencia_RC4.csv` e `docs/revisao/reconferencia-2026-12-03.md`).
4. "espera decisão ...": o Guilherme ainda não respondeu. As decisões novas (D-26 em diante) estão sendo montadas em
   `docs/revisao/decisoes-guilherme.md`; o texto de cada uma está em `revisao/rodada4/decisoes_BRA.md` (numerada D-26
   pelo revisor: aqui "BRA D-26"), `_BRB.md` (D-BRB-01 a 06) e `_BRC.md` (D-BRC-01 a 05). Atenção: no `achados.csv`, os
   ids do grupo BRC citam números trocados (BRPA1-007 diz D-BRC-03, BRMT1-006 diz D-BRC-04, BRAL1-006 diz D-BRC-05); vale
   a numeração do `decisoes_BRC.md`, usada abaixo. "pela D-02", "pela D-07", "pela D-13", "pela D-15": decisões já
   respondidas em 22/11.
5. Identifique jogos por competição + data + clubes, nunca pelo `partida_id`.
6. Depois de cada bloco: `python coleta/<slug>/importar.py`, `python coleta/comum/testar_carga.py <slug> <scratch>`,
   `python coleta/comum/documentar.py` (e o `COMECE-AQUI.md` de `coleta/comum/` no mesmo commit).
7. No fim: escreva os ids corrigidos em `docs/coleta/pedidos.md` e rode as varreduras
   `python -I revisao/tela/varredura.py` e `python -I revisao/tela/datas_repetidas.py` (copie e troque a lista de
   competições). Para conferir com o Futebol Nacional: `revisao/BRA/fn_comparar.py` e `revisao/BRC/`. O agente 1
   recarrega o banco e publica.

## ANTES DA PRÓXIMA COLETA (Potiguar)

1. **Regra do vice e da ordem final** — `classificacao()` do `importar.py` de cada estadual (AL, AM, BA, CE, GO, MG, MT,
   PA, PE, PR, RJ, RS, SC; cópias do Carioca):
   - fase que não está em `ORDEM` recebe alcance 50 e joga o clube para 2º-5º: trocar por erro (BRARJ1-002);
   - "sem final de dois clubes, o vice segue a Wikipédia": usar a Wikipédia só quando a edição não tem tabela completa;
     conferir com `VICES_WIKI` e parar quando divergir;
   - fase final em triangular/hexagonal ordena pela tabela dela (D-02).
   Resolve: BRARJ1-001, BRARJ1-002, BRARJ1-003, BRARS1-002, BRAPR1-001, BRMT1-001, BRAM1-001, BRASC1-002, BRASC1-003.
2. **Situação "vice" na classificação** — `pacote.py`, `linhas_cf`: o vice de `VICES_MANUAIS` leva "vice"; os
   co-campeões, "campeao"; tirar "vice" do outro. Resolve: BRASC1-001, BRACE1-007, BRABA1-006, BRPA1-004 (o lado do
   painel é o BRMT1-004, agente 1).
3. **Rebaixados** — `pacote.py`, `rebaixados_rsssf`: a regex "relegat" pega "Relegation Stage/Group"; aceitar só
   "Relegated". Resolve: BRACE1-002, BRAGO1-001 (parte), BRAGO1-002, BRAPE1-003. Conferir com a mesma regra AL 1996,
   MT 2008, 2010, 2011, RS e MG.
4. **Datas do leitor** — `coleta/comum/rsssf.py`, `ler_data` (l. 297): virar o ano sempre que o mês volta de out-dez
   para jan-mar; página que abre em out-dez sem ano começa no ano anterior (BRPA1-002). E nos `rsssf_<uf>1.py`: ano de
   2 dígitos e `_seculo` (BRABA1-002, BRACE1-004, BRAPE1-004, BRAPR1-004), dia de 1 algarismo com espaço
   (BRMT1-002). Reimportar as coletas com temporada que começa no fim do ano e comparar os totais.
5. **Travas no `coleta/comum/testar_carga.py`** (ou `confere_nomes.py`): nome de clube só com dígitos; data fora da
   temporada (±1 ano); ano "0000" ou "0978". Teriam pego: BRAPE1-001, CL4-008, BRACE1-004, BRABA1-002, BRAPE1-004,
   BRARS1-006.
6. **Nomes de clube** — ler a fonte em UTF-8 (CL4-009); ler a cidade do cabeçalho de clubes de cada página da RSSSF e
   separar nome igual com cidade diferente (CL4-022); usar o nome que já existe no banco (CL4-012, CL4-007).
7. **Jogos em dobro RSSSF x ogol** — `juntar_ogol`: casar o mesmo confronto com o mesmo placar a até 3 dias (e a 1 ano,
   quando o ano veio errado). Mostram: BRPA1-003, BRAL1-002, BRMT1-003, BRAPE1-005, BRARS1-008, BRARJ1-007, BRAMG1-001.
8. **W.O. com placar 3-0 da tabela** — gols vazios e "awd" (D-15), salvo decisão D-BRC-03: BRAL1-006, BRMT1-008,
   BRPA1-009, BRARJ1-010.

## ERRADO NO AR (altos já visíveis no site)

- Carioca: BRARJ1-001 (15 vices errados), BRARJ1-002 (repescagem e Série B logo abaixo do campeão), BRARJ1-003 (ordem
  da fase final, pela D-02).
- Gaúcho: BRARS1-001 (campeão de 1933 "SÃO PAULO-RS" com nome quebrado; = CL4-009), BRARS1-003 (1986 e 1987 com a 2ª
  divisão; vice 1986), BRARS1-002 (vices de 1921, 1993 e 2013).
- Paranaense: BRAPR1-003 (1963 com 71 jogos em dobro; 1920), BRAPR1-008 (2014, Prudentópolis e Rio Branco em 3º e 4º),
  BRAPR1-001 (vices de 1923 e 1940).
- Catarinense: BRASC1-001 (vices de 1967, 1969, 2004), BRASC1-002 (1960), BRASC1-003 (1973), BRASC1-004 (1976).
- Goiano: BRAGO1-001 (1990, vice Mineiros; pódio errado).
- Baiano: BRABA1-001 (1991, vice Fluminense-BA).
- Alagoano: BRAL1-001 (1984 repete 1983), BRAL1-002 (2009 com 14-15 jogos em dobro), BRAL1-003 (2008, Penedense).
- Paraense: BRPA1-001 (1971 = jogos de 1970), BRPA1-003 (~27 jogos em dobro), BRPA1-004 (vices de 1908, 1924, 1971).
- Mato-Grossense: BRMT1-001 (vices de 1943-1953), BRMT1-003 (jogos em dobro em 2004, 2006 e 2011).
- Amazonense: BRAM1-001 (1996, vice Cliper).
- A2: A2-009 (acessos falsos de 1950, 1979, 2001, 2002; o site os mostra por causa do RC4-014).

Esperam decisão (o site mostra a versão atual): BRARS1-012 (BRA D-26), BRAGO1-003 (D-BRB-02).
Só no banco ou só data (a tela não mostra): BRACE1-002, BRAGO1-002, BRAPE1-003 (rebaixados); BRPA1-002, BRMT1-002
(datas).

## Carioca (`bra-rj-1`) — 23 ids

### `coleta/bra-rj-1/importar.py` (`classificacao`, `ORDEM`, `FORA_DO_ALCANCE`, `VICES_MANUAIS`)
- BRARJ1-001 (alta): vices pela lista (FN + Wikipédia pt); vice em 2º.
- BRARJ1-002 (alta): fase sem ORDEM = erro; repescagem e Série B fora da tabela.
- BRARJ1-003 (alta, pela D-02): 1955, 1972, 1974, 1975, 1983 pela tabela da fase final.
- BRARJ1-016 (média): vice 1933 AMEA, conferir com rj1933 e FN.

### `coleta/bra-rj-1/importar.py` (`juntar_ogol`, `completar_sem_ogol`, `wo_do_ogol`) e `rsssf_rj1.py`
- BRARJ1-006 (média): 1952, 1953, 1984, 1991, jogos sem data em dobro com o ogol.
- BRARJ1-007 (média): 28 jogos repetidos no mesmo dia (14 edições).
- BRARJ1-008 (média): 1996, 28 jogos sem par no FN (outro torneio?).
- BRARJ1-013 (média): 1991 "Bangu 2-0 Bangu" (= CL4-027).
- CL4-027 (média): o mesmo jogo; fecha junto.
- BRARJ1-011 (média): 1928, 10 W.O. sobre o Syrio e Libanez: provar ou tirar.
- BRARJ1-012 (média): jogos do FN de 1912 AFRJ, 1980 e 1995.
- BRARJ1-004 (média): fases de 2017-2020 (`_estagios`, `TURNOS`) e 2025-2026 (`fase_do_ogol`).
- BRARJ1-009 (média, pela D-13): 164 placares diferentes do FN, 3ª fonte.
- BRARJ1-010 (baixa, pela D-15): 1906, 3 W.O. com "awd" sem gols.
- BRARJ1-015 (baixa): fases em português e na ordem da data.
- PN4-012 (baixa): fases em inglês (sai com o BRARJ1-015).
- BRARJ1-019 (baixa): grupo vazio em fase única (não "Grupo C").

### `data/coleta/bra-rj-1/datas_corrigidas.csv`
- BRARJ1-005 (média): 2019-02-29 e as datas de 2019 e 2020.
- BRARJ1-014 (baixa): 2025 e 2026 pelo FN.

### `coleta/bra-rj-1/pacote.py` e `clubes_rj1.py`
- BRARJ1-017 (baixa): 4 artilheiros, anotar a divergência.
- BRARJ1-018 (baixa): "Petropolitano", cidades.
- CL4-010 (média): Carioca 1987-1992 no cadastro "AA Cabofriense".
- CL4-011 (média): "Barra" 1995 = "Barra FC" (Teresópolis).

## Gaúcho (`bra-rs-1`) — 16 ids

### `coleta/bra-rs-1/importar.py` (`NOME_CODIGO`, `VICES_MANUAIS`) e `data/coleta/comum/clubes_ogol.json`
- BRARS1-001 (alta): "São Paulo", "SÃO PAULO", "SC Sao Paulo" no código do São Paulo-RS.
- CL4-009 (alta): o mesmo (fecha junto).
- PN4-017 (média): o mesmo, mais o nome do "Osório(???)" de 1935 (fecha junto).
- BRARS1-002 (alta, pela D-02): vices de 1921, 1993 e 2013.
- BRARS1-010 (média): cadastros em dobro ("BRASfL/FAR" e outros) por GRAFIAS e NOME_ANO.
- BRARS1-011 (baixa): nomes da página como nome de exibição.
- CL4-018 (média): Botafogo de São Gabriel x Botafogo de Três de Maio.
- BRARS1-012 (alta, espera decisão BRA D-26): 1918 como edição não oficial?

### `coleta/bra-rs-1/rsssf_rs1.py`
- BRARS1-003 (alta): cortar "Second Level" em rs1986 e rs1987.
- BRARS1-004 (média): 1984, a 1ª fase de cada turno (Copa ACEG) conta?
- BRARS1-008 (média): 13 jogos em dobro (1995...).

### datas (`data/coleta/bra-rs-1/datas_corrigidas.csv`)
- BRARS1-005 (média): 2.773 jogos sem data, pelo FN.
- BRARS1-006 (média): "0000-00-00" (1997), "0978" (1978) e 1949.
- BRARS1-007 (média): 1977, 157 jogos 7 dias depois do FN.

### FN e pacote
- BRARS1-009 (média): jogos que faltam em 1962, 1968, 1970, 1978, 1996.
- BRARS1-013 (baixa): artilheiros (grafias Babalo e Ghizzoni).

## Paranaense (`bra-pr-1`) — 12 ids

### `coleta/bra-pr-1/rsssf_pr1.py`
- BRAPR1-003 (alta): `_POR_PAGINA`, 1963 (71 jogos em dobro) e 1920.
- BRAPR1-008 (alta): `A_PARTE` 2014 (Prudentópolis x Rio Branco).
- BRAPR1-004 (média): virada de ano (1957, 1960-1965, 1972); "3003"; "0000".
- BRAPR1-007 (média): 1966, 32 placares diferentes do FN (leitura da página).

### `coleta/bra-pr-1/importar.py`
- BRAPR1-001 (alta): VICES_MANUAIS 1923 e 1940 (Operário-PR).
- BRAPR1-009 (média): CAMA = Monte Alegre; América-Paraná = América-PR; Água Verde.
- CL4-013 (média): "Campo Mourão" e "SPORT CAMPO MOURÃO" num cadastro.
- CL4-019 (média): Bela Vista de Curitiba x Bela Vista do Paraíso.
- BRAPR1-006 (média): jogos que faltam (1924, 1955, 1980, 1996) pelo FN.
- BRAPR1-002 (média): vices de 1924 e 1926, 3ª fonte; até lá, nota.
- BRAPR1-005 (média): 2.425 jogos sem data (`datas_corrigidas.csv`, FN).
- BRAPR1-010 (média): artilheiros de 2015 em diante (FPF/FN).

## Catarinense (`bra-sc-1`) — 9 ids

### `coleta/bra-sc-1/importar.py`, `rsssf_sc1.py` e `pacote.py`
- BRASC1-004 (alta): 1976, final cancelada fora, nova final, vice Juventus.
- BRASC1-002 (alta): 1960 vice Marcílio Dias.
- BRASC1-003 (alta): 1973 vice Juventus de Rio do Sul.
- BRASC1-001 (alta): `linhas_cf` (item 2 de "ANTES"); 1967, 1969, 2004.
- BRASC1-006 (média): `_duas_colunas`, 37 pares com a mesma data.
- BRASC1-007 (média): fases de 1982 e 1991.
- BRASC1-009 (baixa): artilheiros de 1973 e 2001.
- BRASC1-005 (média, espera decisão D-BRB-05): Juventus de Rio do Sul x Porto União x Alto Vale.
- BRASC1-010 (média, espera decisão D-BRB-06): completar pelo FN (novo `baixar_fn.py`).

## Goiano (`bra-go-1`) — 12 ids

### `coleta/bra-go-1/rsssf_go1.py` e `pacote.py`
- BRAGO1-001 (alta): 1990, séries "May 9/12 A x-y B"; "Torneio de rebaixamento"; vice Mineiros.
- BRAGO1-002 (alta, só banco): 2000, + Aparecida e Vila Nova (item 3).
- BRAGO1-009 (baixa): artilheiros de 1953 e 1959.

### `coleta/bra-go-1/importar.py` e `clubes_go1.py`
- BRAGO1-007 (média): 1994, final repetida.
- BRAGO1-008 (média): 2007 Goiânia 0-2 Rioverdense.
- BRAGO1-005 (média): São Luís de Montes Belos num cadastro.
- BRAGO1-006 (baixa): nomes com barra e sigla ("Botafogo/BA").
- CL4-038 (baixa): "Botafogo de Buriti Alegre" (fecha com o BRAGO1-006).
- CL4-021 (média): Independente de 1948 x 1974.
- BRAGO1-003 (alta, espera decisão D-BRB-02): vice de 1958.
- BRAGO1-004 (baixa, espera decisão D-BRB-03): vice de 1985 (só nota).
- BRAGO1-010 (baixa, espera decisão D-BRB-06): 1945, 1990, 1995 pelo FN.

## Paraense (`bra-pa-1`) — 10 ids

### `coleta/comum/rsssf.py` e `coleta/bra-pa-1/importar.py`
- BRPA1-002 (alta, só data): virada de ano (item 4); 2003-2015.
- BRPA1-003 (alta): depois do BRPA1-002, tirar os ~27 jogos em dobro e os 2 ogol iguais de 2004.
- BRPA1-001 (alta): 1971 sem jogos, só o pódio (a página é de 1970).
- BRPA1-004 (alta): vice de 1908, 1924 e 1971 em 2º (item 2).
- BRPA1-005 (média): `rsssf_pa1.py`, fases de 2004-2015.
- BRPA1-006 (média): JOGOS_ANULADOS 1983 e 1975.
- BRPA1-008 (baixa): 1917 e 1938, jogos que faltam (FN).
- CL4-020 (média): Internacional de Belém x de Alenquer.
- BRPA1-007 (média, espera decisão D-BRC-01): vice de 1988.
- BRPA1-009 (média, espera decisão D-BRC-03): W.O. 3-0.

## Pernambucano (`bra-pe-1`) — 10 ids

### `coleta/bra-pe-1/clubes_pe1.py` e `importar.py`
- BRAPE1-001 (média): "16927" e "66985" em DE_OUTRAS_COLETAS (no ar).
- CL4-008 (média): o mesmo (fecha junto).
- BRAPE1-002 (média): NOME_CODIGO '18915' = "Ferroviário do Recife".
- CL4-007 (média): o mesmo (fecha junto; registro comum `clubes_ogol.json`).
- BRAPE1-005 (média): cópias de 2001, 2007, 2014.
- BRAPE1-006 (média): 3 placares (1976, 2014, 2024).
- BRAPE1-008 (baixa): "1º de Maio de Petrolina".

### `coleta/bra-pe-1/pacote.py`, `rsssf_pe1.py`
- BRAPE1-003 (alta, só banco): rebaixados de 2008 e 2021 (item 3).
- BRAPE1-004 (média): `_seculo`, ano de 2014, 2015, 2000, 2003; sem "0000".
- BRAPE1-007 (média, espera decisão D-BRB-06): 1984-1993 pelo FN.

## Cearense (`bra-ce-1`) — 10 ids

- BRACE1-002 (alta, só banco): `pacote.py`, rebaixados de 2016 e 2024 (item 3).
- BRACE1-003 (média): `importar.py` NOME_CODIGO, "EC Limoeiro".
- CL4-012 (média): o mesmo (fecha junto).
- BRACE1-004 (média): `rsssf_ce1.py`, 1928 com ano 2028.
- BRACE1-005 (média): 3 placares (2011, 2021, 2022).
- BRACE1-006 (média): repetidos de 1961 e 2020; datas de 1991 e 2018.
- BRACE1-007 (baixa): `linhas_cf`, 1992 (item 2).
- BRACE1-009 (baixa): 1982, "Grupo A", "Grupo B".
- BRACE1-001 (média, espera decisão D-BRB-01): W.O. de 1979 como jogo; vice espera.
- BRACE1-008 (baixa, espera decisão D-BRB-06): 1974 e 1995 pelo FN.

## Baiano (`bra-ba-1`) — 7 ids

- BRABA1-001 (alta): `importar.py`, 1991 vice Fluminense-BA; jogos pelo FN.
- BRABA1-002 (média): `rsssf_ba1.py`, ano de 2 dígitos (1914, 1917, 1918) e 1976.
- BRABA1-003 (média): datas de 1943, 1946, 1949 (FN); 2015.
- BRABA1-006 (baixa, pela D-07): `linhas_cf`, 1999 (item 2).
- BRABA1-005 (baixa): artilheiros de 1928 e 1953.
- BRABA1-004 (média, espera decisão D-BRB-06): edições sem jogos pelo FN.
- BRABA1-007 (baixa, espera decisão D-BRB-04): Internacional de Cricket; Guarany.

## Alagoano (`bra-al-1`) — 9 ids

- BRAL1-001 (alta, espera decisão D-BRC-05): 1984, tirar o que repete 1983.
- BRAL1-002 (alta): `rsssf_al1.py`, ano 2008 vira 2009 em al2009.
- BRAL1-003 (alta): JOGOS_ANULADOS, 10 jogos do Penedense (2008).
- BRAL1-004 (média): 2022, pênaltis como jogo, Murici x Cruzeiro-AL, fases.
- BRAL1-005 (média): datas de 2003-2016 (FN e Bola concordam); 2013 "2023-03-09".
- BRAL1-009 (baixa): final de 1947, Alexandria 3x1 Barroso.
- BRAL1-008 (baixa): 6 artilheiros.
- BRAL1-007 (baixa, ver D-BRC-04): vices de 1957 e 1944 com nota.
- BRAL1-006 (média, espera decisão D-BRC-03): W.O. 3-0.

## Mato-Grossense (`bra-mt-1`) — 7 ids

- BRMT1-001 (alta): vices de 1943, 1947, 1950, 1951, 1953 pela tabela (item 1).
- BRMT1-002 (alta, só data): `rsssf_mt1._data_pontos` aceitar " 3. 9.1978"; 1976-1991.
- BRMT1-003 (alta): RSSSF_FORA 2011, 2006 e 2004 (Bola n@ Área).
- BRMT1-007 (média): artilheiro de 1974 do Operário-MS.
- BRMT1-009 (baixa): JOGOS_ANULADOS 1976 Comercial x União.
- BRMT1-006 (média, espera decisão D-BRC-02): qual Operário tem 1994, 1995, 1997.
- BRMT1-008 (média, espera decisão D-BRC-03): 13 W.O. 3-0.

## Amazonense (`bra-am-1`) — 5 ids

- BRAM1-001 (alta): VICES_MANUAIS 1996 Cliper (item 1).
- BRAM1-002 (média): RSSSF_FORA 2001, jogo abandonado.
- BRAM1-003 (baixa): vices de 1919 e 1960 com nota.
- BRAM1-004 (baixa): artilheiros de 1915 e 2013.
- BRAM1-005 (baixa): 3 jogos de 1979 (am1979).

## Mineiro (`bra-mg-1`) — 8 ids

- BRAMG1-001 (média): 25 jogos em dobro (data do FN no 2º).
- BRAMG1-002 (média): datas dos anos 1970-1980, 3ª fonte.
- BRAMG1-004 (média): jogos que faltam de 1915-1942 pelo FN.
- BRAMG1-005 (média): 6 artilheiros (mgtops).
- BRAMG1-006 (baixa): 1931, jogos cancelados que sobraram.
- BRAMG1-008 (baixa): 1958, desempate em 1959.
- BRAMG1-003 (média, pela D-13): 117 placares diferentes do FN, 3ª fonte.
- BRAMG1-007 (baixa, pela D-07): 1956, campeão Cruzeiro e co-campeão Atlético (ou Atlético em 1º).

## Estaduais (todos) — 1 id

- CL4-022 (média): cidade dos 485 clubes sem cidade, pelo cabeçalho da RSSSF (item 6).

## Paulista (`bra-sp-1`) — 7 ids

### `coleta/bra-sp-1/importar.py`
- RC4-014 (média): clube da A2 que só jogou repescagem fora da classificação e de `num_clubes` (mantém o A2-009 no ar).
- SP-003 (média): 3º lugar que falta (1917, 1927 LAF e outros; `revisao/SP/saida_podio.txt`).
- SP-018 (média): 1929 LAF, a tabela ainda difere da publicada.
- SP-017 (baixa): 1971, desempate por saldo (Santos 4º?).
- RC4-009 (baixa): fases de nível 0 na ordem da data.
- SP-021 (baixa): 44 casos de 2 jogos no mesmo dia (1906-1983).

### `coleta/bra-sp-1/pacote.py`
- SP-024 (média): artilheiros de 1927 APEA, 1928 LAF e 1936 LPF pela pt.

## Paulista A2 (`bra-sp-2`) — 4 ids

- A2-009 (alta): o pacote já está certo; sai do site com o RC4-014.
- A2-018 (média): `rsssf_sp2.py`, 2004 com a "Segunda fase".
- A2-024 (baixa): 3º e 4º de 1954, 1966 e outros.
- RC4-013 (baixa): `coleta/comum/observacao.py`, 3 observações em inglês.

## Série C (`bra-serie-c`) — 5 ids

- RC4-012 (média): `importar.py` MANUAL_BOLA, "CEOV Operário" na Série C 1987 Branco.
- RC4-011 (baixa): 1987 Branco, Sobradinho com 2 jogos em 25/10 (2ª fonte).
- QC-012 (baixa): 16 placares, só com 4ª fonte.
- SC-016 (baixa, pela D-13): 3 jogos de 1992 e 1994 esperam o jornal.
- CL-028 (baixa): pacote certo; o banco guarda a cidade antiga: sai com a recarga limpa (RC4-020, agente 1).

## Copa do Brasil e todas as coletas Brasil — 3 ids

- RC4-001 (média): `data/coleta/bra-copa-do-brasil/datas_corrigidas.csv`, tirar as 10 linhas de 2001 (volta em
  21/03/2001).
- CB-005 (média, pela D-13): 1990 e 1991 esperam o jornal; anotado na ficha.
- QC-007 (baixa): observações e `gols_texto` em inglês que sobram (C 1999, 2001, 2003; D 2011).

## Causas comuns

- **Vice e ordem final dos estaduais**: BRARJ1-002 é o principal (regra do `classificacao()`); BRARJ1-001, BRARJ1-003,
  BRARS1-002, BRAPR1-001, BRMT1-001, BRAM1-001, BRASC1-002, BRASC1-003, BRASC1-004, BRAGO1-001, BRABA1-001 saem da
  mesma família.
- **Situação "vice" errada na classificação**: BRASC1-001 é o principal; BRACE1-007, BRABA1-006, BRPA1-004 (lado do
  painel: BRMT1-004).
- **Rebaixados a mais (regex "relegat")**: BRACE1-002 é o principal; BRAGO1-002, BRAPE1-003, BRAGO1-001 (parte).
- **Datas com o ano errado**: BRPA1-002 é o principal (leitor comum); BRABA1-002, BRACE1-004, BRAPE1-004, BRAPR1-004,
  BRMT1-002, BRAL1-002, BRARS1-006, BRAMG1-008.
- **Jogos em dobro RSSSF x ogol**: BRPA1-003 é o principal; BRAL1-001, BRAL1-002, BRMT1-003, BRAPE1-005, BRARS1-008,
  BRARJ1-006, BRARJ1-007, BRAMG1-001, BRAGO1-007, BRACE1-006, BRAPR1-003, BRAM1-002.
- **Duplicados entre revisores** (corrigir uma vez, fechar os dois): CL4-009 = BRARS1-001 = PN4-017 (principal
  BRARS1-001); CL4-008 = BRAPE1-001 (principal BRAPE1-001); CL4-012 = BRACE1-003; CL4-007 = BRAPE1-002; CL4-027 =
  BRARJ1-013; PN4-012 ⊂ BRARJ1-015; CL4-038 ⊂ BRAGO1-006; A2-009 sai com o RC4-014.
- **Estaduais incompletos pelo Futebol Nacional** (uma decisão, D-BRB-06): BRASC1-010, BRAGO1-010, BRABA1-004,
  BRAPE1-007, BRACE1-008; no mesmo espírito, sem decisão: BRARS1-009, BRAPR1-006, BRAMG1-004, BRARJ1-012, BRPA1-008.
- **W.O. 3-0**: BRMT1-008 é o principal (D-BRC-03); BRAL1-006, BRPA1-009, BRARJ1-010.
- **Placares divergentes do FN** (D-13: 3ª fonte): BRARJ1-009, BRAMG1-003, BRAPR1-007.
- **Recarga que não apaga** (agente 1, RC4-020): CL-028.

## Fontes novas a usar

Detalhes em `docs/revisao/fontes.md` e em `revisao/rodada4/fontes_BRA.md`, `_BRB.md`, `_BRC.md` e `_CL4.md`.
- Futebol Nacional (futebolnacional.com.br): resumo por estado e páginas de edição; já baixado e casado jogo a jogo em
  `revisao/BRA/fn_jogos_<slug>.json` e `fn_diferencas_<slug>.csv` (leitor `revisao/QS/fn_jogos.py`).
- Bola n@ Área: estaduais 2002-2024 (datas, jogos em dobro).
- Wikipédia pt (artigo de cada edição) e en (listas de campeões dos estaduais): vices.
- Cabeçalho de clubes das páginas da RSSSF Brasil já guardadas (`data/coleta/bra-*-1/rsssfbrasil/`): cidades.
- ogol (calendários já guardados em `data/coleta/<slug>/ogol/`): datas e placares.
- FGF (fgf.com.br) e campeoesdofutebol.com.br: Gaúcho e conferências.

Cobre 158 de 158 ids abertos de `coleta-brasil` no `achados.csv` (03/12/2026).
