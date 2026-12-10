# Plano de correção — coleta África

> **Reconferência de 10/12/2026:** este plano foi reconferido no pacote. O que falta, em ordem (regressões e
> código comum antes de voltar a coletar), está em `docs/revisao/recado-rc5-2026-12-10.md`, seção "Agente África".
> Achados novos: RC5-072 a RC5-087. A nota de cada id está no fim de `o_que_a_fonte_diz` do `achados.csv` ("RECONF 10/12: ...").

Para: agente de coleta África (CAF). Revisão de 03/12/2026 (4ª rodada, grupos AFA, AFB e AFC).
Competições: Egito (`egy-1`), Marrocos (`mar-1`), Argélia (`alg-1`), Tunísia (`tun-1`), África do Sul (`rsa-1`),
Nigéria (`nga-1`), Gana (`gha-1`), Camarões (`cmr-1`), Tanzânia (`tan-1`), Angola (`ang-1`), RD Congo (`cod-1`),
Sudão (`sdn-1`) e Mali (`mli-1`).


## Numeração das decisões

Este plano cita as decisões pelo id provisório do revisor. A numeração final (respostas do Guilherme) está em
`docs/revisao/decisoes-guilherme.md`:

| Id do revisor | Decisão |
|---|---|
| D-AFA-01 | D-46 |
| D-AFA-02 | D-66 |
| D-AFA-03 | D-61 |
| D-AFB-02 | D-66 |
| D-AFB-03 | D-57 |
| D-AFC-01 | D-28 |
| D-AFC-02 | D-44 |
| D-AFC-03 | D-66 |
| D-AFC-04 | D-45 |

## Como usar

1. Só comece quando o Guilherme mandar corrigir. A exceção é "ANTES DA PRÓXIMA COLETA": faça antes do `civ-1`.
2. Corrija na ordem: "ANTES DA PRÓXIMA COLETA", "ERRADO NO AR", depois cada competição de cima para baixo.
3. Cada linha é um resumo. A correção completa de cada id está no `docs/revisao/achados.csv`, coluna
   `o_que_a_fonte_diz`, depois de "SUGESTÃO:".
4. "espera decisão D-AFx-xx": o Guilherme ainda não respondeu. As decisões novas (D-26 em diante) estão sendo montadas em
   `docs/revisao/decisoes-guilherme.md`; o texto de cada uma está em `revisao/rodada4/decisoes_AFA.md`, `_AFB.md` e
   `_AFC.md`. "pela D-02" e "pela D-19": decisões já respondidas em 22/11 (corrija pela resposta).
5. Identifique jogos por competição + data + clubes, nunca pelo `partida_id`.
6. Depois de cada liga: `python coleta/<slug>/importar.py`, `python coleta/comum-africa/testar_carga.py <slug> <scratch>`,
   `python coleta/comum-africa/documentar.py`.
7. No fim: escreva os ids corrigidos em `docs/coleta/pedidos-africa.md` e rode as varreduras
   `python -I revisao/tela/varredura.py` e `python -I revisao/tela/datas_repetidas.py` (copie e troque a lista de
   competições). Para conferir as datas: `python -I revisao/AFA/datas_fora.py` e `python -I revisao/AFC/datas_antes_r1.py`
   devem dar 0. O agente 1 recarrega o banco e publica.

## ANTES DA PRÓXIMA COLETA (`civ-1`)

São erros do código comum ou copiado: vão se repetir na próxima liga.
1. **Ano da data pela janela da temporada** — copiar `_acerta_anos` de `coleta/alg-1/ler_rsssf.py` para o
   `ler_rsssf.py` de `egy-1`, `mar-1`, `tun-1`, `ang-1`, `cod-1`, `sdn-1`, `mli-1` e `rsa-1` (ou levar para
   `coleta/comum-africa/rsssf_africa.py`, `ler().fixa_data`). Jogo antes do 1º jogo da temporada vai para o ano
   seguinte; nunca além de `ano_fim`. Cerca de 6.400 jogos. Resolve: EGY1-001, MAR1-003, TUN1-001, ANG1-001,
   COD1-005, SDN1-004, MLI1-002, RSA1-001, NGA1-004.
2. **Linha de data com texto** — `coleta/comum-africa/rsssf_africa.py`, `_linha_de_data()` e `_RODADA`: aceitar
   "[Mar 26, Lukala]", "[Jun 30 (postponed ...)]", "[May 14, replay]", "?", e rótulo antes ("First leg [Mar 2]",
   "Final [...]", "Intermediate Half-Round N [data]"). Resolve: RSA1-009, TAN1-001, ANG1-002, COD1-003, TUN1-003 (parte).
3. **Autores com lixo** — `rsssf_africa.py`, `_autores()`: separar minuto; descartar "later", "?", "NB", "]", só
   números. Resolve: RSA1-008 (e EGY1-007 pelo mesmo caminho).
4. **Campeão em duas fontes** — `coleta/<slug>/wiki_tabelas.py`, `campeoes()`, com a lista da Wikipédia (en/fr), e o
   `importar.py` parar quando o campeão da lista não for reconhecido. Hoje a conferência diz "Wikipédia: -" em todas as
   edições. Resolve: NGA1-003 (e evita NGA1-001).
5. **Vice e tabela da página** — `podio()` do `mar-1` (o mesmo no `alg-1` e no `tun-1`): não mover o vice da lista
   para 2º quando a tabela da página diz outro 2º; avisar. Resolve: MAR1-001 (e ajuda MAR1-002, ALG1-001, ALG1-002).
6. **Nome de clube com número na tabela** ("Factory 36") — `ler_rsssf.py`, `linhas()`: hoje a linha não é lida e a
   tabela vira "calculada". Resolve: EGY1-002.
- Depois: reimportar as 13 ligas e comparar os totais (plano de coleta 2.3).

## ERRADO NO AR (altos já visíveis no site)

- MAR1-001 (alta, `mar-1`): 1972/73, vice certo MAS Fès (tabela na ordem da página).
- MAR1-002 (alta, `mar-1`): 1973/74, vice certo Raja Casablanca (a tabela da fr espera decisão D-AFA-03).
- ALG1-001 (alta, `alg-1`): 2019/20, vice certo MC Alger (média de pontos).
- ALG1-002 (alta, `alg-1`): 1999/00, vice certo MO Constantine (confronto direto).
- GHA1-001 (alta, `gha-1`): 1969 e 1970 com a Lower League; vice 1969 certo Susu Biribi.
- NGA1-001 (alta, `nga-1`): 1985 some do painel; 1995 e 1998 com campeão errado ou faltando.
- EGY1-002 (alta, `egy-1`): 1977/78, Factory 36 é 13º e rebaixado (a ordem aparece; a marca de queda só no banco).
- EGY1-003 (alta, `egy-1`): 1993/94, El-Merreikh de Port Said é 13º e rebaixado (idem).

Altos que esperam decisão (o site mostra a versão da RSSSF): SDN1-001 (D-AFC-01), SDN1-003 (D-AFC-02),
MLI1-003 (D-AFC-04).

## Marrocos (`mar-1`) — 7 ids

### `coleta/mar-1/importar.py` (`podio()`) e `edicoes.py`
- MAR1-001 (alta): 1972/73 vice MAS Fès; tabela na ordem da página.
- MAR1-002 (alta): 1973/74 vice Raja; a tabela da fr só com a D-AFA-03 (espera decisão D-AFA-03).
- MAR1-007 (baixa): 2000/01, FAR Rabat 8º e IZ Khémisset 9º.

### `coleta/mar-1/ler_rsssf.py`
- MAR1-003 (média): ano errado em 2.093 jogos (item 1 de "ANTES").

### `coleta/mar-1/explicacoes.py` (CORRIGE)
- MAR1-006 (baixa): desempate de 1946/47 em 1947-05-25.

### `coleta/mar-1/edicoes.py` e `clubes_mar.py`
- MAR1-004 (média, espera decisão D-AFA-01): campeões de 1919/20 e 1942/43.
- MAR1-005 (média, espera decisão D-AFA-02): Racing Club Marocain = Racing Casablanca?

## Argélia (`alg-1`) — 5 ids

### `coleta/alg-1/importar.py` e `edicoes.py`
- ALG1-001 (alta): 2019/20 pela média de pontos; vice MC Alger.
- ALG1-002 (alta): 1999/00 pelo confronto direto; vice MO Constantine.
- ALG1-004 (média): reordenar depois de usar os números dos jogos (alg 1967/68, 1981/82; tun 1990/91).

### `coleta/alg-1/explicacoes.py`
- ALG1-005 (baixa): datas inexistentes 1963-11-31 e 2010-11-31; 1965/66 rodadas 4 e 5.
- ALG1-003 (média, espera decisão D-AFA-03): 16 jogos de 1974/75 e 1975/76 em EXTRAS.

## Egito (`egy-1`) — 6 ids

### `coleta/egy-1/ler_rsssf.py` e `explicacoes.py` (CONSERTA_TEXTO)
- EGY1-002 (alta): 1977/78, ler a linha do Factory 36 (13º, rebaixado).
- EGY1-003 (alta): 1993/94, CONSERTA_TEXTO "26 2 14 10"; El-Merreikh 13º, rebaixado.
- EGY1-001 (média): ano errado em 2.812 jogos (item 1 de "ANTES").

### `coleta/egy-1/wiki_tabelas.py` (`artilheiros()`)
- EGY1-005 (média): 2º artilheiro nas 6 edições empatadas (linha de continuação do rowspan).

### `coleta/egy-1/explicacoes.py`
- EGY1-007 (baixa): 2013/14 Zamalek x Haras El-Hodoud, nota fora do `gols_texto`.
- EGY1-008 (baixa): 13 placares diferentes do transfermarkt; 3ª fonte antes de mudar.

## Tunísia (`tun-1`) — 3 ids

### `coleta/tun-1/ler_rsssf.py` e `explicacoes.py`
- TUN1-001 (média): ano errado em 1.260 jogos (item 1 de "ANTES").
- TUN1-003 (baixa): data do replay (tun 2007/08, mar 1999/00, alg 2004/05), não a do abandonado.
- TUN1-002 (baixa, espera decisão D-AFA-03): placares de 8 edições "sem jogos" pela tabela de confrontos da fr.

## Nigéria (`nga-1`) — 4 ids

### `coleta/nga-1/clubes_nga.py`, `explicacoes.py` e `importar.py`
- NGA1-001 (alta): 1985 New Nigerian Bank; 1995 linha do Shooting Stars; 1998; vice de 1995 espera decisão D-AFB-03.
- NGA1-003 (média): campeão em duas fontes (item 4 de "ANTES"; vale para rsa, gha, cmr, tan, ang, cod, sdn, mli).

### `coleta/nga-1/edicoes.py` (FIM_PADRAO)
- NGA1-002 (média): 1998, tirar o jogo do "Second Division Playoff" e os 2 clubes.

### `coleta/nga-1/explicacoes.py`
- NGA1-004 (baixa): 2010/11, datas de 22 e 23/12/2010 (não 2009).

## Gana (`gha-1`) — 1 id

### `coleta/gha-1/edicoes.py` e `importar.py`
- GHA1-001 (alta): 1969 e 1970 pela Upper League; vice 1969 Susu Biribi.

## África do Sul (`rsa-1`) — 9 ids

### `coleta/comum-africa/rsssf_africa.py`
- RSA1-009 (média): linha de data com texto (item 2 de "ANTES"; rsa, nga, gha, cmr).
- RSA1-008 (baixa): autores com lixo (item 3 de "ANTES").

### `coleta/rsa-1/ler_rsssf.py`
- RSA1-001 (média): 2019/20, os jogos da retomada em 2020.
- RSA1-007 (baixa): rodadas de 2001/02 a 2005/06 pelo ogol ou pela página.

### `coleta/rsa-1/importar.py` e `explicacoes.py`
- RSA1-006 (baixa): 2024/25, Royal AM excluído fora da tabela (ou "excluído" com observação).
- RSA1-005 (baixa): 2008/09 rodada 24, mando invertido (Platinum Stars 2-1 Moroka Swallows).

### `coleta/rsa-1/clubes_rsa.py`
- RSA1-002 (média, espera decisão D-AFB-02): Highlands Park (1959), (1990) e Welkom Eagles.
- RSA1-003 (média, espera decisão D-AFB-02): Fairway Stars = Free State Stars.
- RSA1-004 (média, espera decisão D-AFB-02): PUBS 1990 = Rangers (África do Sul).

Nada a fazer: RSA1-011 (vice de 1997/98 certo) já está como `nao-e-erro`.

## Camarões (`cmr-1`) — 4 ids

### `coleta/cmr-1/ler_rsssf.py` e `edicoes.py`
- CMR1-002 (baixa): vices de 1975/76 (Racing Bafoussam) e 1976/77 (Caïman Douala).
- CMR1-003 (baixa): fase "Disputa do 3º lugar" em 2020/21 e 2022.
- CMR1-004 (baixa): datas de cmr 2017, 2018 e nga 2008/09: 3ª fonte antes de mexer.

### `coleta/cmr-1/clubes_cmr.py`
- CMR1-001 (média, espera decisão D-AFB-02): Botafogo de Buéa x Botafogo de Douala.

## RD Congo (`cod-1`) — 7 ids

### `coleta/cod-1/edicoes.py` e `ler_rsssf.py`
- COD1-003 (média): 2005/06, grupos e torneio final separados; jogo da Uniffac fora.
- COD1-004 (média): 2010, Eliminatórias, Segunda fase e Fase final.
- COD1-001 (média): 2015/16 a 2017/18, grupo = zona (Est, Ouest, Centre-Sud), não "DE".
- COD1-002 (média): 1998, torneio regional como "Eliminatórias", não "Final".
- COD1-005 (média): ano e datas do cabeçalho (itens 1 e 2 de "ANTES").

### `coleta/cod-1/clubes_cod.py` e `importar.py`
- COD1-007 (baixa): vice de 1971, só com 3ª fonte.
- COD1-009 (baixa): artilheiros 2000-2014/15 (fr + RSSSF).

## Angola (`ang-1`) — 9 ids

### `coleta/ang-1/edicoes.py` e `coleta/comum-africa/rsssf_africa.py`
- ANG1-001 (média): 1979, jan-mar em 1980 (itens 1 e 2 de "ANTES").
- ANG1-002 (média): datas do cabeçalho com texto (2008, 2010, 2022/23 a 2024/25).

### `coleta/ang-1/clubes_ang.py`
- ANG1-007 (baixa): cidades de 1979.
- ANG1-003 (média, espera decisão D-AFC-03): Desportivo da TAAG = ASA de Luanda.
- ANG1-004 (média, espera decisão D-AFC-03): Sporting de Luanda (3 cadastros).
- ANG1-005 (média, espera decisão D-AFC-03): Benfica do Huambo (3 cadastros).
- ANG1-006 (média, espera decisão D-AFC-03): Benfica do Lubango (2 cadastros).

### `coleta/ang-1/importar.py`
- ANG1-008 (baixa): artilheiros de todas as edições (Wikipédia pt "Girabola" + RSSSF).
- ANG1-009 (baixa, pela D-19): ordem de 1994 só com prova do regulamento.

## Sudão (`sdn-1`) — 6 ids

### `coleta/sdn-1/ler_rsssf.py` e `clubes_sdn.py`
- SDN1-004 (média): ano errado em 2000, 2020/21 e 2025 (item 1 de "ANTES").
- SDN1-002 (média): vice de 1965 Al-Shati de Atbara (clube novo).

### `coleta/sdn-1/explicacoes.py` e `edicoes.py`
- SDN1-005 (média): 2009, anotar a divergência dos 2 jogos.
- SDN1-006 (baixa): nome das edições até 1998 em português, não em francês.
- SDN1-001 (alta, espera decisão D-AFC-01): 2026, Al-Hilal até o CAS decidir.
- SDN1-003 (alta, espera decisão D-AFC-02): lista de campeões dos anos 1960-1970 e 1988.

## Mali (`mli-1`) — 3 ids

- MLI1-002 (média): `ler_rsssf.py`, ano errado em 4 temporadas (item 1 de "ANTES").
- MLI1-004 (baixa): `importar.py`, artilheiros onde a fonte tem.
- MLI1-003 (alta, espera decisão D-AFC-04): `edicoes.py`, título de 1993/94 (e 1990/91).

## Tanzânia (`tan-1`) — 3 ids

- TAN1-001 (média): `rsssf_africa.py`, data do cabeçalho com texto (item 2 de "ANTES").
- TAN1-002 (média): `edicoes.py` e `ler_rsssf.py`, 2001 grupos pelo clube e rodadas.
- TAN1-003 (baixa): `importar.py`, artilheiros.

## Causas comuns

- **Ano da data errado** (cerca de 6.400 jogos): EGY1-001 é o principal; MAR1-003, TUN1-001, ANG1-001, COD1-005,
  SDN1-004, MLI1-002, RSA1-001 e NGA1-004 saem juntos.
- **Linha de data com texto ou rótulo**: RSA1-009 é o principal; TAN1-001, ANG1-002, COD1-003 e TUN1-003 junto.
- **Vice errado pela regra do pódio**: MAR1-001 é o principal; MAR1-002, ALG1-001, ALG1-002 e GHA1-001 são casos da
  mesma família (vice da lista contra a tabela da página).
- **Vice e pódio em edição sem campeão** (painel, agente 1): EGY1-004, GHA1-002, COD1-006, MLI1-001 estão no plano do
  banco e painel; principal lá: RC4-018.
- **Campeão sem conferência**: NGA1-003 é o principal; NGA1-001 (campeões não reconhecidos) sai com ele.
- **Identidade de clube** (decisões): D-AFB-02 (RSA1-002 a RSA1-004, CMR1-001) e D-AFC-03 (ANG1-003 a ANG1-006).
- **Tabela da fr como fonte**: uma decisão só (D-AFA-03) libera MAR1-002 (tabela), ALG1-003 e TUN1-002.
- **Artilheiros vazios**: ANG1-008, COD1-009, MLI1-004, TAN1-003 (mesmo trabalho, liga a liga).

## Fontes novas a usar

Detalhes em `docs/revisao/fontes.md` e em `revisao/rodada4/fontes_AFA.md`, `_AFB.md` e `_AFC.md`.
- Wikipédia fr (artigos de temporada e palmarès): Marrocos, Argélia, Tunísia, Gana, Camarões, RD Congo (vices, tabelas,
  artilheiros).
- Wikipédia en (listas de campeões e artigos de temporada): Nigéria (NPFL), África do Sul (Premiership), matrizes de
  Angola, Tanzânia e Sudão.
- Wikipédia pt "Girabola": vice, 3º e artilheiro de todas as edições de Angola.
- Wikipédia ar: Sudão.
- Transfermarkt (gesamtspielplan): datas e placares (3ª opinião).

Cobre 67 de 67 ids abertos de `coleta-africa` no `achados.csv` (03/12/2026).
