# Plano de correção — grupo CCA (usa-1, mex-1, can-1), 03/12/2026

Ordem: gravidade x tamanho do erro x custo. Depois de cada bloco: reimportar, `testar_carga.py`, `documentar.py`.

## coleta-concacaf

### 1. Leitor comum — `coleta/comum-concacaf/rsssf_concacaf.py` (vale para todas as ligas da CONCACAF; fazer antes da próxima liga)
1. **USA1-005, MEX1-005, CAN1-005** (médio, ~300 jogos): em `ler()`, toda linha de título que não é jogo e tem data entre
   colchetes ("Final [Nov 21, BMO Field]", "First Leg [Dec 14]", "Western Conference [Oct 29]") atualiza `data`. Medir de
   novo com `revisao/CCA/playoffs_espn.py` (ESPN, 2002+). Custo baixo; risco: título com data de outra coisa (testar crc,
   hon, gua, slv, pan, que têm finais iguais).
2. **USA1-006** (médio, ~48 jogos): "Moved Match(es) [data]" como linha de data (mesmo ponto).
3. **MEX1-002** (médio, 24 linhas): `linha_tabela()` / leitor de tabelas da `mexhist`: colunas GAVG e DIF pelo cabeçalho.
   Conferir 1910/11, 1912/13, 1924/25, 1937/38, 1961/62, Clausura 2020.

### 2. `coleta/mex-1/`
1. **MEX1-001** (alto, no ar): `importar.py situacao()` — "vice" só com campeão. Copiar a correção para gua, hon, pan, slv,
   jam, cuw, hai, sur (mesma função).
2. **MEX1-003** (médio, 8 jogos): `edicoes.py` — cortar as Ligas Mexicanas de 1920/21 e 1921/22 no título "Copa Tower".
3. **MEX1-004** (médio, 14 edições): `ler_rsssf.py FASES` — "Desempate do rebaixamento"; refazer 1972/73 (3 jogos).
4. **MEX1-006** (baixo; depende de D-CCA-5): `importar.py classificacao()`.
5. **MEX1-007, MEX1-008** (baixo): `importar.py` (nomes de artilheiros) e `autores.py`.
6. **MEX1-010** (baixo): `explicacoes.py`, 3 jogos de 1902/03 (The Mexican Herald via Wikipédia es).
7. **MEX1-011** (baixo; depende de D-CCA-2): `clubes_mex.py CLUBES`.

### 3. `coleta/usa-1/`
1. **USA1-001, USA1-002, USA1-003** (2 altos, no ar): `ler_rsssf.py tabelas_texto()` — não descartar linha com J ≠ V+E+D;
   `importar.py classificacao()` — manter a ordem publicada na ASL (aproveitamento); `explicacoes.py` — números da
   Wikipédia en (Boston 1926/27 57 pts; Fall River 1923/24 44; Jersey City 1921/22 fora). Fonte: Wikipédia en, uma
   página por temporada da ASL. Conferir as 14 edições.
2. **USA1-004** (médio, 160 jogos): 1996 com o visitante primeiro (`ler_rsssf.py linhas()` ou marca na `edicoes.py`);
   aproveitar o público. Conferir com o transfermarkt (`revisao/CCA/usa1996_mando.py`).
3. **USA1-007, USA1-016** (médio/baixo): `ler_rsssf.py FASES` — MLS Cup ("MLS Cup Final", "Final") antes do padrão de
   conferência; fases de 1996 e o play-in de 2020.
4. **USA1-008** (médio): tabelas de 1999 e 2002 (formatos "W SOW/SOL L" e "W/ETW D L/ETL") em `tabelas_texto()`.
5. **USA1-010, USA1-011** (médio): `importar.py` artilheiros só da fase regular, por jogador (D-CCA-4); `autores.py`
   tirar as assistências de 1996.
6. **USA1-009** (médio, 2 jogos): `explicacoes.py` (transfermarkt e Wikipédia en 2004).
7. **USA1-012, USA1-013** (decisões D-CCA-1 e D-CCA-3): `clubes_usa.py REGRAS`.
8. **USA1-014** (baixo): `explicacoes.py` (Detroit 1968, 48-65).
9. Pendência com fonte nova: jogos da MLS 1997 e 1998 no transfermarkt (saison_id 1996 e 1997, com data e placar).

### 4. `coleta/can-1/`
1. **CAN1-001, CAN1-002** (2 altos, no ar): leitor de tabelas com nome com número ("Vancouver 86ers", "York 9 FC").
2. **CAN1-003, CAN1-004** (médio): `explicacoes.py` com os números da Wikipédia en (CSL 1987, 1988, 1990).
3. **CAN1-007, CAN1-006** (baixo): 4 datas de 2026 e datas dos playoffs de 2025; artilheiros da CPL (Wikipédia en/canpl.ca).

## banco-painel
1. **MEX1-001** (parte do painel): não contar vice em edição sem campeão (`gerar_dashboard_v2.py`, ED/vice), enquanto as
   ligas não forem reimportadas.
2. **USA1-015, MEX1-009** (baixo): escudos (`baixar_escudos.py PAGINAS`): NY Cosmos, Tampa Bay Rowdies, Chicago Sting,
   Tampa Bay Mutiny, Miami Fusion; Real Club España, Asturias, Zacatepec, Oro, Marte, Tampico, Atlético Celaya, Toros Neza.
