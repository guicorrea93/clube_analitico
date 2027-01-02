# Coleta CONCACAF — comece aqui

Para o agente de coleta da América do Norte e Central (CONCACAF) que for continuar este trabalho. Leia antes:
1. `docs/COMECE-AQUI.md` (mapa do projeto);
2. `docs/agente-coleta-COMECE-AQUI.md` (método e formato do pacote);
3. `docs/agentes-internacionais-COMECE-AQUI.md` (o que muda fora do Brasil; regras da casa na seção 10);
4. `coleta/comum-sulamerica/COMECE-AQUI.md` e `coleta/arg-1/` (modelo copiado: dois campeões por ano, Apertura e Clausura).

Este arquivo diz o que já foi feito, como foi feito e de onde continuar.

Última atualização: 16/12/2026.

**Documentação completa:** `coleta/comum-concacaf/documentacao/` (gerada por `python coleta/comum-concacaf/documentar.py`
a partir dos pacotes, do código e dos relatórios). Rode depois de toda importação ou correção e mantenha à mão só as listas
`LIGAS`, `PAIS` e `PENDENCIAS`, no começo do script.

## 1. Regras da casa (combinadas com o Guilherme)

- **Uma competição por vez.** Antes de cada liga, mande ao Guilherme, em poucas linhas, as decisões de escopo. Ao fim:
  - resumo curto;
  - pedido de ok para o commit;
  - **recado de fim de coleta**: seção "Recado de fim de coleta — <slug> — <data>" no fim de
    `docs/coleta/pedidos-concacaf.md`, para o agente 1 (banco e painel) e para o agente de revisão, e o mesmo texto ao
    Guilherme, num bloco de código. Os 8 itens da seção 10 do guia internacional; no item 4, **liste os países novos**
    (o agente 1 baixa as bandeiras).
- **Mexa só nas suas pastas:**
  - `coleta/<slug>/` e `coleta/comum-concacaf/`;
  - `data/coleta/<slug>/`, `data/cache/*-concacaf*/` e `data/cache/ogol-<slug>/`;
  - `docs/coleta/<slug>.md` e `docs/coleta/pedidos-concacaf.md`.

  Nunca toque em `db/`, `futebol/`, `painel/` nem nas pastas comuns e de competição dos outros agentes. Não importe código
  da pasta de outro agente (ele pode mudar): copie para cá.
- **Banco só para leitura:** `sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)`. O teste de carga usa uma cópia.
- **Git:** nunca `git add -A` nem `git add .`; antes do `git add`, confira que `git diff --cached` está vazio (a pasta é
  compartilhada); commit só com o ok explícito do Guilherme; push só quando ele pedir; não troque de ramo; a mensagem
  termina com `Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>`.
- **Logs e conferências vão para o scratchpad**, nunca soltos no repositório.
- **Critério nas dúvidas:** o que for mais fiel à história e ao que a federação do país reconhece. Registre a decisão com o
  motivo em `explicacoes.py` e no relatório; o que for decisão dele, pergunte.
- **Fale com ele em português, curto e por partes.** Trabalhe sozinho; pergunte só as decisões que são dele.

## 2. O que está pronto

| Competição | Edições | Jogos | Clubes | Commit do pacote | No banco |
|---|---|---|---|---|---|
| `mex-1` Mexicano | 158 (1902/03–2026 Clausura) | 26.598 | 92 | cb0355f (no GitHub) | sim |
| `usa-1` Norte-Americano | 63 (ASL 1921/22–1932/33, 1967, NASL 1968–1984, MLS 1996–2025) | 8.710 | 135 (13 do Canadá) | 5bace06 (no GitHub) | sim |
| `crc-1` Costarriquenho | 123 (1921–2026 Clausura) | 7.063 | 57 | 17766bf (no GitHub) | sim |
| `hon-1` Hondurenho | 89 (1965/66–2026 Clausura) | 5.389 | 54 | 6e59e93 (no GitHub) | sim |
| `gua-1` Guatemalteco | 101 (1942/43–2026 Clausura) | 6.799 | 72 | 7fd2f61 (no GitHub) | sim |
| `slv-1` Salvadorenho | 111 (1926–2026 Clausura) | 6.026 | 73 | f343c14f (no GitHub) | sim |
| `pan-1` Panamenho | 66 (1988–2026 Clausura, com 2 da LINFUNA) | 4.518 | 34 | 83c08786 (no GitHub) | sim |
| `can-1` Canadense | 15 (CPSL 1983, CSL 1987–1992, CPL 2019–2026) | 922 | 28 | 164164dc (no GitHub) | sim |
| `jam-1` Jamaicano | 52 (1973/74–2025/26) | 5.673 | 55 | ce2affd5 (no GitHub) | não |
| `cuw-1` Curaçao | 96 (1921–2025/26) | 2.909 | 50 | ba98149c (no GitHub) | não |
| `hai-1` Haitiano | 70 (Coupe Vincent 1932/33–1971, Championnat National 1987/88–2025/26) | 4.241 | 53 | aa0d5c7c (no GitHub) | não |
| `tri-1` Trinidad e Tobago | 113 (Port of Spain FL 1908–1973, National League 1974–2025/26) | 2.578 | 60 | 7c84c702 (no GitHub) | não |
| `sur-1` Surinamês | 89 (1923/24–2025/26) | 4.870 | 102 | bad78986 (no GitHub) | não |
| `nca-1` Nicaraguense | 95 (1933–2026 Apertura) | 4.776 | 48 | ecc107eb (16/12) | não |
| `dom-1` Dominicano | 48 (Nacional 1970–2000/01, 2005–2006; Liga Mayor 2001/02–2014; LDF 2015–2025/26) | 1.625 | 52 | da9789de (16/12) | não |
| `guy-1` Guianense | 22 (1977/78–2025: Champions of Champions, Carib League, NBIC, NFL, Elite League) | 1.039 | 44 | 055f5f73 (16/12) | não |
| `skn-1` São-Cristovense | 50 (1951/52–2025/26) | 2.329 | 34 | c9c0d3b4 (16/12) | não |
| `pur-1` Porto-Riquenho | 90 (1911–Apertura 2026, linha oficial; 1982 e 1990 criadas pela D-118, 2010 a Supercopa DirecTV pela D-117) | 1.228 | 78 | 2fd710ea (16/12) | não |
| `cub-1` Cubano | 107 (1912–2025: clubes até 1977, províncias desde 1978) | 3.758 | 55 | 1c8d53b2 (16/12) | não |
| `lca-1` Santa-Lucense | 26 (1997–2023, os 25 títulos da lista + 2020 abandonado) | 537 | 52 | d131a004 (16/12) | não |
| `atg-1` Antiguano | 53 (1961–2025/26, os 52 títulos da lista + 2019/20 abandonado) | 2.433 | 46 | a73b43a4 (16/12) | não |
| `vin-1` Vicentino | 18 (1961–2026, os títulos da lista, com 2003/04 a 2005/06 refeitos pela D-143 em duas edições, + 2007/08 e 2020/21 abandonados) | 839 | 35 | b4f244c8 (16/12) | não |
| `grn-1` Granadino | 35 (1962–2025, os 30 títulos da lista + 5 sem campeão) | 1.642 | 35 | cce1f03a (22/12) | não |
| `ber-1` Bermudense | 63 (1963/64–2025/26, liga unificada: os 62 títulos + 2020/21 abandonado) | 2.337 | 32 | ef539371 (22/12) | não |
| `brb-1` Barbadiano | 67 (1937/38–2026, os 66 títulos da lista + 2020 abandonado) | 2.251 | 51 | 8f665af3 (22/12) | não |
| `msr-1` Montserratense | 9 (1974–2016, os 8 títulos da lista + 1996/97 abandonado) | 3 | 7 | d7f51b4d (22/12) | não |
| `blz-1` Belizenho | 55 (1991–2026 Apertura, liga nacional: os 53 títulos + 2011 e 2020 Clausura abandonados) | 2.909 | 61 | 52c66471 (22/12) | não |
| `aru-1` Arubano | 89 (1930/31–2025/26, A.V.B.: os 87 títulos da lista, 1944 com campeão desconhecido, + 1933/34 e 2019/20 abandonados) | 2.485 | 49 | 970f7a5d (22/12) | não |
| `dma-1` Dominiquense | 62 (1958–2026, liga nacional: os 59 títulos da lista + 1975, 2017/18 e 2021 abandonados) | 1.346 | 50 | 970f7a5d (22/12) | não |
| `cay-1` Caimanês | 55 (1970/71–2025/26, liga nacional da CIFA: os 55 títulos da lista, com os playoffs como fases; 35 com parte dos jogos) | 3.170 | 75 | 970f7a5d (22/12) | não |
| `tca-1` Turco-Caicense | 27 (1999–2025/26, os 27 títulos da lista; 2001 a Micro Soccer League e 2002 o torneio de verão) | 886 | 45 | 970f7a5d (22/12) | não |
| `vir-1` Virginense Americano | 19 (1997/98–2025, título nacional: os 18 títulos da lista + 2019/20 abandonado) | 150 | 18 | 970f7a5d (22/12) | não |
| `bah-1` Bahamense | 27 (1991/92–2025/26, títulos nacionais: a final nacional de 1991/92 a 2002/03 + BFA Senior League 2008/09–2025/26, com 2020 abandonado) | 919 | 29 | 970f7a5d (22/12) | não |
| `vgb-1` Ilhas Virgens Britânicas | 16 (2009/10–2025/26, liga nacional: os 16 títulos da lista, com os 2 torneios de 9 por lado) | 1.035 | 18 | 970f7a5d (22/12) | não |
| `aia-1` Anguilano | 27 (1997/98–2026, os 26 títulos da lista + 2019 abandonado) | 653 | 22 | 970f7a5d (22/12) | não |
| `guf-1` Franco-Guianense | 63 (1962/63–2024/25, Ligue de Guyane: os 61 títulos da lista + 2020/21 e 2021/22 abandonados) | 3.226 | 45 | fb33efef (23/12) | não |
| `glp-1` Guadalupense | 88 (1937–2025/26: os 86 títulos da lista + 1945/46 e 1958/59 com campeão desconhecido; 1996/97 a liga conjunta com a Martinica) | 3.991 | 58 | fb33efef (23/12) | não |
| `mtq-1` Martinicano | 108 (1919–2025/26, a lista inteira: 105 títulos, 1934 anulado, 1983 e 1986/87 com campeão desconhecido; 1996/97 a liga das Antilhas, com 6 clubes de Guadalupe) | 4.461 | 65 | fb33efef (23/12) | não |
| `sxm-1` Sint Maarten | 15 (1975/76–2025/26, os 14 títulos da lista + 2001 com campeão desconhecido) | 345 | 24 | fb33efef (23/12) | não |
| `smn-1` Saint-Martin | 54 (1970–2024/25, os 52 títulos da lista + 1970 sem campeão conhecido + 2018/19 abandonado) | 310 | 22 | fb33efef (23/12) | não |
| `bon-1` Bonairiano | 52 (1960/61–2024/25, B.V.B./F.F.B.: os 51 títulos da lista + 2019/20 abandonado) | 1.259 | 15 | fb33efef (23/12) | não |

Números depois das correções da revisão de 03/12 (09/12, sem commit; o commit de cada linha é o do pacote original).
Gols, cartões, conferência e cobertura: `documentacao/README.md` e uma ficha por competição.

## 3. De onde continuar

**Vale o plano único: `docs/coleta/plano-de-coleta.md` (25/11/2026), acima de qualquer ordem antiga deste guia.** Fase 1 =
a 1ª divisão de todas as federações da CONCACAF, na ordem do ranking abaixo; só depois a fase 2 (copas nacionais), a fase 3
(2ªs divisões) e a fase 4 (o resto). Uma competição por vez, com o escopo antes (proposta ao Guilherme, ok, registro na
seção 6).

### 3.1. Ranking (foto fixa de 25/11/2026)

Ranking FIFA masculino (o de 18/11/2026, vigente em 25/11), só com as federações da CONCACAF, da melhor para a pior. Fonte:
[globalfootballrankings.com](https://globalfootballrankings.com/rankings/fifa-world-ranking/men) e
[FIFA, notícia de 18/11](https://inside.fifa.com/fifa-rankings/world-ranking/men/news/coca-cola-mens-world-rankings-november-2026-morocco-canada).
A ordem não muda depois, mesmo que o ranking mude.

| # | Federação (posição no mundo) | Slug | Estado |
|---|---|---|---|
| 1 | México (13) | `mex-1` | pronto, no banco |
| 2 | EUA (16) | `usa-1` | pronto, no banco (falta a MLS 2026, depois de 18/12) |
| 3 | Canadá (25) | `can-1` | pronto, no banco |
| 4 | Panamá (45) | `pan-1` | pronto, no banco |
| 5 | Costa Rica (55) | `crc-1` | pronto, no banco |
| 6 | Jamaica (67) | `jam-1` | pronto, no GitHub (falta o agente 1 carregar) |
| 7 | Honduras (68) | `hon-1` | pronto, no banco |
| 8 | Curaçao (81) | `cuw-1` | pronto, no GitHub (falta o agente 1 carregar) |
| 9 | Haiti (86) | `hai-1` | pronto, no GitHub (falta o agente 1 carregar) |
| 10 | Guatemala (97) | `gua-1` | pronto, no banco |
| 11 | El Salvador (101) | `slv-1` | pronto, no banco |
| 12 | Trinidad e Tobago (104) | `tri-1` | pronto, no GitHub (falta o agente 1 carregar) |
| 13 | Suriname (128) | `sur-1` | pronto, no GitHub (falta o agente 1 carregar) |
| 14 | Nicarágua (132) | `nca-1` | no GitHub ecc107eb (16/12) |
| 15 | República Dominicana (136) | `dom-1` | no GitHub da9789de (16/12) |
| 16 | Guiana (140) | `guy-1` | no GitHub 055f5f73 (16/12) |
| 17 | São Cristóvão e Névis (154) | `skn-1` | no GitHub c9c0d3b4 (16/12) |
| 18 | Porto Rico (155) | `pur-1` | no GitHub 2fd710ea (16/12) |
| 19 | Cuba (162) | `cub-1` | no GitHub 1c8d53b2 (16/12) |
| 20 | Santa Lúcia (163) | `lca-1` | no GitHub d131a004 (16/12) |
| 21 | Antígua e Barbuda (164) | `atg-1` | no GitHub a73b43a4 (16/12) |
| 22 | São Vicente e Granadinas (165) | `vin-1` | no GitHub b4f244c8 (16/12) |
| 23 | Granada (168) | `grn-1` | no GitHub cce1f03a (22/12) |
| 24 | Bermudas (171) | `ber-1` | no GitHub ef539371 (22/12) |
| 25 | Barbados (174) | `brb-1` | no GitHub 8f665af3 (22/12) |
| 26 | Montserrat (175) | `msr-1` | no GitHub d7f51b4d (22/12) |
| 27 | Belize (181) | `blz-1` | no GitHub 52c66471 (22/12) |
| 28 | Aruba (183) | `aru-1` | no GitHub 970f7a5d (22/12) |
| 29 | Dominica (184) | `dma-1` | no GitHub 970f7a5d (22/12) |
| 30 | Ilhas Cayman (201) | `cay-1` | no GitHub 970f7a5d (22/12) |
| 31 | Turks e Caicos (204) | `tca-1` | no GitHub 970f7a5d (22/12) |
| 32 | Ilhas Virgens Americanas (206) | `vir-1` | no GitHub 970f7a5d (22/12) |
| 33 | Bahamas (208) | `bah-1` | no GitHub 970f7a5d (22/12) |
| 34 | Ilhas Virgens Britânicas (209) | `vgb-1` | no GitHub 970f7a5d (22/12) |
| 35 | Anguila (210) | `aia-1` | no GitHub 970f7a5d (22/12) |
| 36-41 | Fora do ranking (filiadas à CONCACAF, não à FIFA): Guiana Francesa, Guadalupe, Martinica, Sint Maarten, Saint-Martin, Bonaire | `guf-1`, `glp-1`, `mtq-1`, `sxm-1`, `smn-1`, `bon-1` | no GitHub fb33efef (23/12) |

Os slugs das que faltam seguem o código FIFA (`<pais>-1`); conferir no banco antes de criar.

### 3.2. Onde parou

1. **Prontas e no banco (7):** `mex-1`, `usa-1`, `crc-1`, `hon-1`, `gua-1`, `slv-1`, `pan-1`; tudo no GitHub (último
   pacote: `pan-1`, 83c08786). Recados de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
2. **Correção do plano (seção 2.3), 25/11:** o leitor comum (`rsssf_concacaf.py`) passou a juntar os autores de gol em duas
   linhas (como o `rsssf_sul.py`, a0222fa9); as sete ligas foram reimportadas e os totais comparados (recado em
   `docs/coleta/pedidos-concacaf.md`).
3. **Canadá (`can-1`):** no GitHub (164164dc) e no banco.
4. **Jamaica (`jam-1`):** no GitHub (ce2affd5); falta o agente 1 carregar no banco.
   **Curaçao (`cuw-1`):** no GitHub (ba98149c); falta o agente 1 carregar no banco.
   **Haiti (`hai-1`):** no GitHub (aa0d5c7c); falta o agente 1 carregar no banco.
   **Trinidad e Tobago (`tri-1`):** no GitHub (7c84c702); falta o agente 1 carregar no banco.
   **Suriname (`sur-1`):** no GitHub (bad78986); falta o agente 1 carregar no banco.
   **Nicarágua (`nca-1`):** pronta em 15/12 (escopo A aprovado nesse dia: a lista inteira da RSSSF, 1933 ao Clausura
   2026, 94 edições), no GitHub ecc107eb (16/12); o Apertura 2026 (`nica2027.html`, 95ª edição) entrou em 23/12, nas pendências da
   revisão (item 10). Recado de fim de coleta no fim
   de `docs/coleta/pedidos-concacaf.md`.
   **República Dominicana (`dom-1`):** pronta em 16/12 (escopo A aprovado nesse dia: o Campeonato Nacional de 1970 a 2000/01
   e de 2005 e 2006, a Liga Mayor de 2001/02 a 2014 e a LDF de 2015 a 2025/26, 48 edições), no GitHub da9789de (16/12); a 2026/27
   (`domrep2027.html`) entra depois da final. Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Guiana (`guy-1`):** pronta em 16/12 (escopo A aprovado nesse dia: os 22 títulos da lista da RSSSF, 1977/78 a 2025),
   no GitHub 055f5f73 (16/12); a 2026/27 (`guyana2027.html`) entra depois da final. Recado de fim de coleta no fim de
   `docs/coleta/pedidos-concacaf.md`.
   **São Cristóvão e Névis (`skn-1`):** pronta em 16/12 (escopo A aprovado nesse dia: os 50 títulos da lista de São
   Cristóvão, 1951/52 a 2025/26; Névis fora), no GitHub c9c0d3b4 (16/12); a 2026/27 (`stkitts2027.html`) entra depois da final. Recado de
   fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Porto Rico (`pur-1`):** pronta em 16/12 (escopo A aprovado nesse dia: a linha oficial da lista da RSSSF, 1911 ao
   Apertura 2026, 88 edições; a Liga Mayor dissidente de 1997-2005 fora), no GitHub 2fd710ea (16/12). Recado de fim de coleta no fim de
   `docs/coleta/pedidos-concacaf.md`.
   **Cuba (`cub-1`):** pronta em 16/12 (escopo A aprovado nesse dia: os 107 títulos da lista da RSSSF, 1912 a 2025; o
   Campeonato Profesional paralelo de 1948-1956 fora), no GitHub 1c8d53b2 (16/12). Recado de fim de coleta no fim de
   `docs/coleta/pedidos-concacaf.md`.
   **Santa Lúcia (`lca-1`):** pronta em 16/12 (escopo A aprovado nesse dia: os 25 títulos da lista da RSSSF, 1997 a 2023,
   e 2020 abandonado; fora os campeões incertos de 1980-1988 e a Semi-Professional League de 2024 em diante), no GitHub d131a004 (16/12).
   Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Antígua e Barbuda (`atg-1`):** pronta em 16/12 (escopo A aprovado nesse dia: os 52 títulos da lista da RSSSF, 1961
   a 2025/26, e 2019/20 abandonado; fora 1968, sem dados, e 2026/27, em andamento), no GitHub a73b43a4 (16/12). Recado de fim de coleta
   no fim de `docs/coleta/pedidos-concacaf.md`.
   **São Vicente e Granadinas (`vin-1`):** pronta em 16/12 (escopo A aprovado nesse dia: os 17 títulos do campeonato nacional
   da lista da RSSSF, 1961 a 2026, e 2007/08 e 2020/21 abandonados; os regionais fora), no GitHub b4f244c8 (16/12). Recado de fim de coleta
   no fim de `docs/coleta/pedidos-concacaf.md`.
   **Granada (`grn-1`):** pronta em 16/12 (escopo A aprovado nesse dia: os 30 títulos da lista da RSSSF, 1962 a 2025, e as 5
   edições sem campeão com página; fora a GFA Club Championship de 2020 e 2026, em andamento), no GitHub cce1f03a (22/12). Recado de fim de
   coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Bermudas (`ber-1`):** pronta em 22/12 (escopo A: a liga unificada, 1963/64 a 2025/26, 62 títulos e 2020/21 abandonado;
   as ligas separadas de antes de 1963 ficam para depois), no GitHub ef539371 (22/12). Recado de fim de coleta no fim de
   `docs/coleta/pedidos-concacaf.md`.
   **Barbados (`brb-1`):** pronta em 22/12 (escopo A aprovado nesse dia: os 66 títulos da lista da RSSSF, 1937/38 a 2026, e
   2020 abandonado; fora a liga da Challenge Cup de antes de 1937), no GitHub 8f665af3 (22/12). Recado de fim de coleta no fim de
   `docs/coleta/pedidos-concacaf.md`.
   **Montserrat (`msr-1`):** pronta em 22/12 (escopo A aprovado nesse dia: os 8 títulos da lista da RSSSF, 1974 a 2016, e
   1996/97 abandonado), no GitHub d7f51b4d (22/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Belize (`blz-1`):** pronta em 22/12 (escopo A aprovado nesse dia: a liga nacional de 1991 ao Apertura 2026, os 53 títulos
   da lista da RSSSF, e 2011 e 2020 Clausura abandonados; dois torneios por temporada de 2009 em diante, "AAAA Apertura" e
   "AAAA Clausura"), no GitHub 52c66471 (22/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Aruba (`aru-1`):** pronta em 22/12, no GitHub 970f7a5d (22/12). Escopo A aprovado nesse dia: os 87 títulos da lista da RSSSF, de 1930/31 a 2025/26 (1944 com o campeão desconhecido), mais 1933/34 e 2019/20, abandonados. De 1959 a 1984 a liga de Aruba está nas seções "Aruba" das páginas das Antilhas Holandesas, `nedantAA.html`. Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Dominica (`dma-1`):** pronta em 22/12 (escopo A aprovado nesse dia: os 59 títulos da lista da RSSSF de 1958 a 2026, com 1985 dividido entre Kensborough United e Harlem Bombers, e 1975, 2017/18 e 2021 abandonados; a temporada leva o nome da página, "2001/02" é o "2002" da lista), no GitHub 970f7a5d (22/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Ilhas Cayman (`cay-1`):** pronta em 22/12, no GitHub 970f7a5d (22/12). Escopo A aprovado nesse dia: a liga nacional da CIFA de 1970/71 a 2025/26 (Soccer League, Division One, National League Division One, Foster's League, CIFA Premier League), os 55 títulos da lista da RSSSF, com os playoffs de campeonato como fases. 1987, 1988 e 2022 são de um ano só, como na lista; 1982/83 não teve liga. 35 edições têm só parte dos jogos (fonte de jornal até 2007/08). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Turks e Caicos (`tca-1`):** pronta em 22/12 (escopo A aprovado nesse dia: os 27 títulos da lista da RSSSF, de 1999 a 2025/26, cada um uma edição, com a Micro Soccer League de 2001 e o Men's Summer Tournament de 2002; de 2019/20 em diante Apertura, Clausura e a final da PPL como fases da temporada; 2020/21 não teve campeonato), no GitHub 970f7a5d (22/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Ilhas Virgens Americanas (`vir-1`):** pronta em 22/12 (escopo A aprovado nesse dia: as 19 edições da seção "Overall championship" da lista da RSSSF, de 1997/98 a 2025, ou seja, os 18 títulos e a 2019/20 abandonada; só a fase nacional, isto é, o quadrangular final entre os 2 primeiros de Saint Croix e os 2 de Saint Thomas e, em 2018/19 e 2019/20, a Premier League com as duas ilhas; as ligas das ilhas ficam de fora), no GitHub 970f7a5d (22/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Bahamas (`bah-1`):** pronta em 22/12. O escopo A foi aprovado nesse dia: os 26 títulos nacionais da lista da RSSSF, de 1991/92 a 2025/26, e 2020, abandonado sem campeão, num total de 27 edições. De 1991/92 a 2002/03 a edição é só a final entre os campeões de New Providence e de Grand Bahama; de 2008/09 em diante é a BFA Senior League. No GitHub 970f7a5d (22/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Ilhas Virgens Britânicas (`vgb-1`):** pronta em 22/12 (escopo A aprovado nesse dia: a liga nacional de 2009/10 a 2025/26, os 16 títulos da seção "BVI Championship" da lista da RSSSF, com os torneios de 9 por lado de 2014/15 e 2015/16; 2018/19 não disputado; fora as ligas de Tortola e de Virgin Gorda), no GitHub 970f7a5d (22/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Anguila (`aia-1`):** pronta em 22/12 (escopo A aprovado nesse dia: os 26 títulos da lista da RSSSF, 1997/98 a 2026, e 2019 abandonado sem campeão; 2021, abandonada pela covid-19, entra com o campeão declarado em fevereiro de 2022; em 2020 e 2022 a fase regular e o playoff, que decidiu o título), no GitHub 970f7a5d (22/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **As 8 últimas do ranking (Aruba a Anguila) foram coletadas em paralelo em 22/12** (multiagente, pedido do Guilherme: etapa 1, um agente por liga levantou as fontes e propôs o escopo, e o Guilherme escolheu a opção A em todas; etapa 2, um agente por liga coletou só na pasta da liga; a integração dos arquivos comuns, o ogol e a varredura juntas ficaram com o agente principal). 
   **Guiana Francesa (`guf-1`):** pronta em 23/12 (escopo A aprovado nesse dia: a era da Ligue de Guyane, de 1962/63 a 2024/25, com os 61 títulos da lista da RSSSF e 2020/21 e 2021/22, abandonados sem campeão. 2019/20 entra com o campeão da tabela da parada, e 2024/25 com o da tabela de 16 rodadas. A pontuação é 4-2-1 de 1996/97 em diante, 3-2-1 em 1992/93 e desconhecida nos outros anos antigos), no GitHub fb33efef (23/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Guadalupe (`glp-1`):** pronta em 23/12 (escopo A aprovado nesse dia: a lista inteira da RSSSF, de 1937 a 2025/26, com os 86 títulos e 1945/46 e 1958/59 com o campeão desconhecido; 1996/97 é a liga conjunta das Antilhas com a Martinica, com o Etoile, 3º, como campeão de Guadalupe e os 6 clubes da Martinica só como adversários; 2019/20 e 2020/21 abandonados com o título dado ao AS Gosier; pontuação 4-2-1, em `pontos_empate` e `pontos_derrota`; de 2009/10 em diante a liga está na seção de Guadalupe das páginas `frantAAAA.html`), no GitHub fb33efef (23/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Martinica (`mtq-1`):** pronta em 23/12. O escopo A foi aprovado nesse dia: as 108 linhas da lista da RSSSF (`martinchamp.html`), de 1919 a 2025/26, com os 105 títulos, 1934 anulado e 1983 e 1986/87 com o campeão desconhecido. Entram as finais Ville x Commune de 1923 a 1945, os grupos com playoff dos anos 1940 e a Division d'Honneur/Régional 1, e 1996/97 é a liga das Antilhas, com 6 clubes de Guadalupe como adversários. As páginas são a `martinpre61.html` (1919 a 1977/78), as `martinAA.html`, a `martinguad97.html` e a seção de Martinica das `frantAAAA.html` (2009/10 em diante). No GitHub fb33efef (23/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Sint Maarten (`sxm-1`):** pronta em 23/12 (escopo A aprovado nesse dia: os 14 títulos da lista da RSSSF, de 1975/76 a 2025/26, com 2002 e 2005 marcados "(?)", mais a SMSF League de 2001, disputada, com o campeão desconhecido; os anos "not known" sem página e os "not played" ficam fora; em 2018/19 entram a fase regular e o playoff que deu o título; o Flamingo de 1975/76 é de Saint-Martin, país SMN), no GitHub fb33efef (23/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Saint-Martin (`smn-1`):** pronta em 23/12 (escopo A aprovado nesse dia: os 52 títulos da lista da RSSSF, de 1970/71 a 2024/25, mais 1970, com o campeão desconhecido e as tabelas dos dois grupos, e 2018/19, abandonada sem campeão; 2017/18 e 2019/20 não foram disputadas; em 1999/00, 2014/15, 2015/16 e 2020/21 entram a fase regular e a fase final, que decidiu o título; de fora a liga de Saint-Barthélemy, a Division d'Excellence e as copas), no GitHub fb33efef (23/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Bonaire (`bon-1`):** pronta em 23/12 (escopo A aprovado nesse dia: os 51 títulos oficiais da lista da RSSSF, de 1960/61 a 2024/25, e 2019/20, abandonado sem campeão; de 1967 a 2010 a liga está nas seções "Bonaire" das páginas das Antilhas Holandesas, `nedantAA.html`, aruba67 e aruba68, e de 2013 em diante na seção "Kampionato" das páginas `bonaireAAAA.html`; ficam de fora os três torneios de transição, a liga da FDF de 2008 e a 2025/26, suspensa), no GitHub fb33efef (23/12). Recado de fim de coleta no fim de `docs/coleta/pedidos-concacaf.md`.
   **Os 6 territórios fora do ranking (Guiana Francesa a Bonaire) foram coletados em paralelo em 23/12** (multiagente, pedido do Guilherme, como as 8 últimas do ranking: etapa 1, um agente por território levantou as fontes e propôs o escopo, e o Guilherme escolheu a opção A em todos; etapa 2, um agente por território coletou e rodou a varredura só na pasta da liga; a integração dos arquivos comuns, os nomes entre as ligas, o ogol e a varredura juntas ficaram com o agente principal). **A CONCACAF está completa na 1ª divisão (41 ligas).** Próximo: perguntar ao Guilherme (fase 2, as copas nacionais, ou fase 3, as 2ªs divisões, pelo plano de coleta), com o escopo antes.
5. **MLS 2026:** entra na `usa-1` depois da final (18/12/2026).
6. Ficar de olho em `docs/coleta/pedidos-concacaf.md`: respostas do agente 1 e pedidos da revisão.
7. **Revisão de 03/12 (pedido do Guilherme, 09/12):** plano `docs/revisao/plano-coleta-concacaf.md` (117 ids; a correção
   de cada id no `docs/revisao/achados.csv`, depois de "SUGESTÃO:"). Ordem: "Antes da próxima coleta", "Errado no ar",
   depois cada liga de cima para baixo. Feitos em 09/12 os dois primeiros blocos (no GitHub, 95bc8581), o bloco de
   Trinidad (TRI1-008, TRI1-010, TRI1-011; no GitHub, 406145e0) e, em 10/12, o da Jamaica (JAM1-004, 008, 009, 011; no
   GitHub, 74715107), o do Haiti (HAI1-004, HAI1-005; no GitHub, 6032dd76), o da Costa Rica (CRC1-009, 010, 011, 013, 014,
   015; no GitHub, c2a177d9), o da Guatemala (GUA1-006, 008, 009, 010; no GitHub, 62e5a6ba) e o de El Salvador
   (SLV1-007 a 011; no GitHub, 5b3f586d), o de Honduras (HON1-003 a 007; no GitHub, 5061a012), o do Panamá (PAN1-003,
   006, 007, 008; no GitHub, d3098e40) e, em 10/12 à noite, os do México, EUA, Canadá e o CL4-006 do Suriname: o plano
   inteiro (lista dos ids no fim de `docs/coleta/pedidos-concacaf.md`; no GitHub, de1f098e).
8. **Reconferência de 10/12 (parecer em 11/12, `docs/revisao/reconferencia-2026-12-10.md` seção 8):** os 5 consertos pedidos
   antes da próxima liga estão feitos (11/12): rebaixados (`classificacao_comum.rebaixados_do_ano`, frases e perdedor do
   playoff), D-02 sem as fases "Desempate", Suriname (1961, 1969, 1973/74, 1975/76, 1956, 1957/58, 1976/77, 2025/26),
   GUA1-001 (2011 Apertura e 2012 Clausura) e o ano das datas do México (1959/60, 1962/63, 1964/65, 1965/66); no GitHub,
   296d91d0. A lista "Depois, junto com a próxima liga" do parecer também está feita (15/12; ids na última seção de
   `docs/coleta/pedidos-concacaf.md`): MEX1-004, USA1-008, USA1-010, RC5-058, CAN1-007, PAN1-008, GUA1-005, SLV1-005,
   HON1-005, RC5-059, RC5-064, RC5-068 a RC5-071. Espera a reconferência do revisor.
9. **Regras novas do leitor comum (15/12):** data com "?" ("[Apr 2?]", "[date?]", "[dates unknown]") deixa o jogo sem data
   (desde 26/12, pela D-246, o dia com "?" fica, com a nota "data incerta": item 13);
   data depois do lugar no colchete ("[Estadio Cuscatlán (San Salvador), Jun 22]") vale; "Second Leg" sem data no mata-mata
   não herda a da ida; linha de nota logo abaixo do jogo ("[NB: ...]", "[red card: ...]", "[Mar 16]  fighting; ...") não
   vira autor, e a data dela vale para os jogos de baixo. Na D-02, a soma dos jogos a mais parte dos pontos da tabela
   publicada (`classificacao_comum.d02`; muda só onde os pontos não saem de V-E-D, como a MLS de 1996 e 1999). No México,
   a classificação calculada não soma as fases "Desempate" (título e rebaixamento, de 1925/26 a 1984/85).
10. **Pendências da revisão (23/12, ordem do Guilherme: só as pendências, sem passar à fase 2; NO GITHUB 56be6d25):** feitos a caixa da
   reconferência de 15/12 e os adendos de 16/12 (lista dos ids no fim de `docs/coleta/pedidos-concacaf.md`; decisões na
   seção 6). Regras novas do código comum: frase de rebaixamento negada ou desfeita ("reprieved", "readmitted", "escaping
   relegation", "remained at the top", "relegation annulled") não marca; a última edição de uma página de várias temporadas
   para no título da seguinte; linha "11.Clube Relegated" sem números e nota toda entre colchetes marcam; nota de várias
   linhas (recuadas) é juntada ao jogo; "awarded to X" em jogo sem placar e sem negação vira W.O. para X; intervalo de datas
   ("[Nov 26-30]", "[Feb 1,2]", "(Oct 2,3)") deixa o jogo sem data, com "data entre ..." na observação (decisão do
   Guilherme, 41 ligas). A ficha (`documentar.py`) separa as edições com jogos a menos e a mais. Esperam a reconferência do
   revisor. Depois (pendências 2 e 3, 23/12, NO GITHUB 81bd364e): o Apertura 2026 da nca-1 entrou (95ª edição, 98 jogos; o San Marcos que subiu é o
   San Marcos FC de 1995-2013, "regresó a la Liga Primera", La Prensa 16/06/2026). Esperam página da RSSSF (404 em 23/12): o
   Apertura 2026 de mex-1 (mex2027), hon-1 (hond2027), gua-1 (guat2027), slv-1 (elsal2027), crc-1 (tablesc/cos2027) e pan-1
   (panama2027) e a MLS 2026 (usa2026; a can-1 2026 já entrou pelo ogol). Pendência 3: o ogol da sxm-1 entrou (13 clubes; o baixar_ogol.py parte da edição 2020/21, 163993).
11. **Parecer da revisão de 24/12 (1ª revisão das 21 ligas sem revisão e reconferência de 56be6d25; 243 achados, 29 altos,
   D-210 a D-226):** parte A no código comum (abaixo), parte B nas pastas das ligas (multiagente wf_6382805d-682), parte C
   reimportação das 41, carga e recado com os ids no fim de `docs/coleta/pedidos-concacaf.md`. Regras novas do comum:
   - rebaixados (`classificacao_comum.rebaixados_do_ano`): parágrafos de várias linhas ("NB:", "Relegated:" com um nome por
     linha), o sujeito antes do verbo ("X (ninth) relegated", "apparently X were relegated", "A, B and C relegated"), a
     repescagem perdida escrita em frase ou decidida por "bt/lt", "bottom team relegated"; negação por oração e com o nome
     de quem ficou ("retained", "not relegated", "readmitted": a frase com ano até o início da edição fala da anterior);
     `TABELAS_FORA` não marca; o nome resolvido também pelo apelido entre parênteses e pela única linha da classificação
     com as mesmas palavras. Na classificação parcial, o rebaixado que a página dá e não está nela entra no fim, sem números
     e sem ser vice (`linha_sem_posicao`; D-38, D-134). Por liga, no `ler_rsssf.py`: `CORTE_REBAIXA = True` (linha
     tracejada da tabela + não joga a edição seguinte; mtq-1 e ber-1) e `FIM_REBAIXADOS` (título que acaba a divisão:
     ber-1, glp-1, mtq-1). As listas `REBAIXADOS_OUTRAS_FONTES` e `NAO_REBAIXADOS` aceitam vários clubes por edição e o
     importar.py chama `classificacao_comum.listas_rebaixados`;
   - jogos (`rsssf_concacaf`): "A drw B" vira "emp" (empate sem placar conhecido, conta na tabela sem gols) em todas as
     ligas; nome terminado em "'s" não é mais descartado; "awd" sem placar com "X dns" é W.O. do outro; "loss to both" é
     awd sem gols; a nota aberta junta a coluna da direita das linhas de baixo (também de jogo ou de data);
   - datas: `Jogo.intervalo` (o "data entre ..." dos "bt"/"lt" vai para a observação); intervalo que atravessa o mês
     ("[Feb 28, Mar 1]", "[Aug 31, Sep 1,5]"); "[Oct]" deixa o jogo sem data com "outubro de AAAA (a página dá só o mês)";
     "[Mar 15 (postponed ...)]" é data; "ppd to" vale a data de depois; "not played on" fica sem data;
   - artilheiros: a contagem dos gols com autor sozinha saiu (D-75; era em 12 ligas); a lista TOPS da liga fica;
   - `formato()` sem fases dá "pontos corridos (só a tabela)"; edição sem jogos e sem tabela, "só o campeão e o vice";
     ajuste de pontos sem punição escrita: "os números da página não fecham com os pontos";
   - `testar_carga.py` trava com as travas do teste comum (jogo em dobro com exceção em `explicacoes.DOBROS_OK`) e o nome
     único da D-35 (chave sem acento, caixa, pontuação e espaço contra o banco e os outros pacotes), e avisa a edição "sem
     jogos" que tem jogos no ogol do cache.
   A D-02 nas edições incompletas só foi ligada na skn-1: nas outras ligas trocava vices (hon-1 2019 Apertura, smn-1
   1999/00, gua-1 1997/98) e foi desfeita. Depois da parte B, no comum: os rebaixados sem posição entram em ordem fixa
   (alfabética; antes dependia da ordem de um conjunto), a nota das listas da liga vai também quando a marca já existia e
   a do "não rebaixado" substitui a genérica, e o `_vencedor` (D-02) conta o W.O. sem placar.
   Parte B (10 agentes, um por grupo de ligas): 198 ids feitos, 16 não feitos e 7 que não são erro; dos 16, três saíram
   depois (VIN1-014 e GRN1-022 no `documentar.py`, a trava da crc-1 com a recarga da lca-1), e ficam 13 (7 do agente 1, 4
   sem fonte ou sem 3ª fonte, BRB1-013 com 3 jogos de texto da página fora do lugar, os avisos do ogol sem ordem); a lista está no recado de 24/12 de `docs/coleta/pedidos-concacaf.md`. Parte C: as 41 reimportadas,
   `testar_carga.py` OK nas 41 (sem trava; avisos do ogol em 15 ligas, sem ordem de importar), carga conjunta com 1.602
   achados de varredura (eram 1.619 de manhã). Números do dia (antes -> depois): edições 2.586 (iguais), jogos 137.918 ->
   138.238, clubes 2.035 -> 2.030 (clubes juntados pelas D-210 a D-224), rebaixados 1.258 -> 1.408, artilheiros 328 ->
   330. Nenhum campeão mudou (só nomes: D-35, D-219, D-222); vices novos ou trocados só pelos ids (BRB1-001/003/004/005,
   BER1-006, DMA1-010, SKN1-017, MTQ1-003, D-224). No GitHub cfdf9236 (25/12). Reconferido pelo revisor em 25/12 (173
   corrigidos), com os ids novos do item 12.
12. **Reconferência de 25/12 (RC5-184 a RC5-208 e os abertos; ordem do Guilherme: só consertos, primeiro o que segura o
   site):** no comum, a linha sem posição vai para o pacote com a posição vazia (`classificacao_comum.posicao_csv`,
   RC5-193; 46 linhas em 11 ligas; o `testar_carga.py` tira o NOT NULL só na cópia do banco até o agente 1 mudar o esquema)
   e sai quando o `NAO_REBAIXADOS` a desmarca (RC5-186); "bt"/"lt" viram `vit_m`/`vit_v` (LCA1-007, VIN1-009; 430 jogos em
   27 ligas); decisão desfeita sem "decidido fora de campo" (`rsssf_concacaf._DESFEITA`, no `oficial` e no `_vitoria_dada`
   dos 41 leitores; RC5-208); datas: "[Nov 30, Dec 1: inferred]" é intervalo (RC5-159), "[until Feb 9]" (RC5-185), a data
   antes do "cancelled" no título fica (RC5-204); colchete de nota sozinho em cima de jogos sem placar é cabeçalho deles
   (RC5-195); "abd" é nota; edição sem campeão com formato "sem campeão (só a nota)" (RC5-206). Nas ligas: aru-1 (RC5-184),
   sur-1 (RC5-201, RC5-207), crc-1 (`ORDEM_FINAL`, RC5-202), guf-1 e cay-1 (D-228, RC5-196/197), skn-1 (nome, RC5-187;
   obs de 2001/02), grn-1 e dma-1 (ordem da página, RC5-188/189; num_clubes, RC5-192), dma-1 (RC5-190, RC5-191 com
   `MANDO_FIXO`), brb-1 (RC5-194, BRB1-013 em parte), pan-1 (RC5-203), pur-1 (RC5-205), hai-1 (o RC5-161 agora pelo
   comum). Recado no fim de `docs/coleta/pedidos-concacaf.md`. No GitHub e0e2d069 (25/12). Reconferido pelo revisor em
   26/12: 25 corrigidos, 3 abertos sem 3ª fonte (BRB1-022, BLZ1-007, BLZ1-009), nenhuma regressão; a CONCACAF ficou com 6
   abertos e nenhum alto, e as 20 ligas novas podem subir (pedido ao agente 1).
13. **Parecer de 26/12 (RC5-227, RC5-228, RC5-231 e as regras comuns D-245 a D-247):** "A bt B [0-1?]" e "A bt B (4-1?)"
   guardam a nota da página (`rsssf_concacaf.linha_so_vencedor` nos 29 leitores com "bt"/"lt", `Jogo.nota_bt`,
   `so_vencedor_obs` nos importar.py; RC5-227, 75 jogos; RC5-231, os 4 que eram W.O. viram `vit_m`/`vit_v`); "[before Apr
   18]" é "jogado antes de" (RC5-228); dia com "?" fica com a nota "data incerta (a página: 28/10?)" e, se põe um clube em
   2 jogos no dia, fica sem data com "data provável ..." (`data_interrogada`, `_incerta_dois_no_dia`; D-246: 455 jogos
   ganham o dia, 18 seguem sem data); o dia do ogol/ESPN num jogo com intervalo só fica se cair dentro dele, com "; dia do
   ogol" na nota (`dia_de_fonte` nos 41 importar.py; D-245: hoje nenhum jogo); no `d02`, eliminados na mesma fase por
   pontos por jogo, saldo e gols pró por jogo (D-247: 131 posições em 55 edições de 11 ligas; nenhum campeão nem vice).
   Linha de jogo com "n/p"/"w-l"/"l-w" não vira nome de grupo da tabela (21 leitores; a cay-1 2007/08 pegava "Academy n/p
   Cayman Athletics"). Recado no fim de `docs/coleta/pedidos-concacaf.md`. No GitHub 430c1fe4 (26/12); espera a
   reconferência.

## 4. Código comum (`coleta/comum-concacaf/`)

| Arquivo | O que faz |
|---|---|
| `rsssf_concacaf.py` | leitor genérico das páginas da RSSSF (cópia de `rsssf_sul.py`): `texto`, `ler`, `linha_tabela`, `_jogo`, `chave`. **Mudou? Reimporte as ligas já feitas e compare os pacotes (`git diff --stat`)** |
| `baixar.py` | `pegar(url, destino, espera)`: download educado, com cache |
| `espn.py` | URL do placar diário e `resumir(evento)` (`mex.1`, `usa.1`...) |
| `ogol.py`, `wikipedia.py` | calendário do ogol; wikitexto pela API |
| `documentar.py` | gera `documentacao/` |
| `testar_carga.py` | `python coleta/comum-concacaf/testar_carga.py <slug> <scratchpad>`; deve terminar com `<slug>: N edições, N jogos, N clubes novos -> OK`. Desde 24/12 trava antes (`-> TRAVADO`) com as travas de `coleta/comum/testar_carga.py` (jogo em dobro, data fora da temporada...; o dobro de verdade vai em `explicacoes.DOBROS_OK`) e o nome único da D-35 (o nome sem acento, caixa, pontuação e espaço igual ao de um clube de outro país, no banco ou em outro pacote: o país entre parênteses no nome); avisa a edição "sem jogos" que tem jogos no ogol do cache |
| `classificacao_comum.py` | passos comuns da classificação final, chamados no fim do `classificacao()` de cada `importar.py` (revisão de 03/12): `d02` (ordem pela D-02: campeão, vice, fase alcançada; tabela de uma parte da edição dá lugar à soma dos jogos; vencedor da disputa do 3º lugar), `completar` (clube da fase de liga fora da tabela escolhida), `tabela_so_pontos` ("Final Table" só com pontos), `posicao_da_pagina` (edição só com a tabela: a posição publicada), `rebaixados_do_ano` ("Relegated" da tabela acumulada e do resto da página, frases, negações, repescagem perdida, linha de corte opcional; repescagem só disputada não é queda; seção 3.2, item 11), `listas_rebaixados` (as listas da liga, com vários clubes por edição) e `linha_sem_posicao` (o rebaixado fora da classificação parcial, no fim) |
| `conferir_pacote.py` | `python coleta/comum-concacaf/conferir_pacote.py <slug>`: clube que jogou a fase de liga e não está na classificação (para a importação: código 1) e linha de tabela da página não lida; roda também no fim do `testar_carga.py` |
| `baixar_ogol.py`, `nomes_ogol.py` | calendários do ogol de todas as temporadas (só para os escudos, em `data/cache/ogol-<slug>/`; não em `data/coleta/<slug>/ogol/`, que o `outras_fontes.py` usaria como 2ª fonte dos jogos) e os nomes do ogol no `clubes.csv` (`ogol:<nome>:<anos>`) |

Cache: ESPN em `data/cache/espn-concacaf/`, ogol em `data/cache/ogol-<slug>/calendario_<ano_inicio>_<id>_p<página>.html`
(o agente 1 tira os escudos de lá).

Para uma competição nova, copie `coleta/mex-1/` (o modelo da região) e siga os passos da seção 4 de
`coleta/comum-sulamerica/COMECE-AQUI.md`. O que o `mex-1` tem de diferente do `ven-1`, de onde foi copiado:
- `edicoes.py`: trechos achados pelos títulos de cada página (`_linha`, `_dois_torneios`, `_cortes`), não por número de linha;
  `_PULA` tira competições do meio de um torneio (Libertadores, Interliga);
- `conferir._hist()`: lê a página de tabelas finais de todas as temporadas (`mexhist.html`), que serve de conferência e de
  classificação nas edições sem jogos ou incompletas;
- `conferir.preparar()`: grupos da fase regular só de classificação (todos jogam contra todos) não vão para os jogos;
- `faltam.py`: mostra os confrontos que faltam ou sobram numa fase de pontos corridos (o jeito mais rápido de achar uma rodada
  que o leitor não leu).

Mudanças no leitor comum (`rsssf_concacaf.py`) em 23/11, antes de qualquer liga: páginas em UTF-16 e páginas com fim de linha
`\r` sozinho (antigas, do Mac), que antes viravam uma linha só.

## 5. Armadilhas da região (já sabidas antes da coleta)

**Achadas na revisão de 03/12 (corrigidas em 09/12 no código comum; valem para toda liga nova):**
- **Data no título do mata-mata** ("First Leg [Dec 14]", "Final [Nov 21, BMO Field]", "Moved Matches [Jun 16]",
  "[Oct 25, Stadion Ergilio Hato]") e **no fim da linha do jogo** ("Olimpia 2-2 Independiente [Aug 27]"): o leitor lê; ao
  entrar no mata-mata, a rodada e a data da liga não passam adiante.
- **Ano da data:** pela posição no ano em relação ao início da temporada (`inicio_da_temporada`: a data que deixa a página em
  ordem com menos voltas), não pela sequência das linhas (jogo adiado de janeiro listado no meio de dezembro virava o ano duas
  vezes). Edição de um ano só que termina no ano seguinte (Apertura 1997 de Honduras, agosto a abril) passa a virada certa.
- **Dia da semana e mês só como palavra inteira:** "Monterrey" e "Marathon" não são "Mon" nem "Mar".
- **Linha de tabela:** posição sem ponto (" 9 Guadalupe"), nome com número ("Vancouver 86ers", "York 9 FC", "Sporting 89",
  "1976 FC Phoenix", "Indep. Nacional 1906", "Vibe CT 105 W Connection"), cidade com "?" ou vírgula ("(Kingston?)",
  "(Kintjan, Willemstad)") e soma errada da própria página (fica com aviso). As cópias de `tabelas_texto` usam
  `rsssf_concacaf.nome_e_numeros()`; a regra de nomes da liga precisa reconhecer o nome com o número.
- **Repescagem não é rebaixamento:** "Relegation Playoff" na tabela não marca rebaixado; quem cai sai de "Relegated" (na
  tabela, na tabela acumulada do ano ou numa linha "Relegated: A, B", inclusive depois do fim do trecho do Clausura).
- **Fim do trecho:** títulos entre aspas ("\"Jackie Bell...\""), com o país na frente ("Costa Rica 1995/96 Segunda
  Division") e com a letra holandesa "ĳ" ("Wedstrĳd van het Jaar"); conferir o padrão com o texto exato da página.
- **Listas do revisor:** algumas propostas de data estavam erradas (ano além da temporada); conferir na página antes de
  aplicar.

- **Apertura e Clausura** (México desde 1996, quase toda a América Central): uma edição por torneio que deu título
  ("2023 Apertura", "2024 Clausura"). A Liguilla e as finais são fases. O Clausura 2020 (pandemia) entra sem campeão.
- **Pontos fora do padrão:** MLS com shootout (1996-1999) e NASL com ponto por gol. Nesses anos a classificação vem da
  tabela publicada; explicar no relatório.
- **Clubes de um país na liga de outro:** os canadenses da MLS entram na `usa-1` com país `CAN`.
- **Homônimos:** já existem "Olimpia" (Paraguai) e "Santos" (Brasil). Usar "Olimpia de Tegucigalpa", "América do México" e
  "Santos Laguna"; os outros "América" levam a cidade. Conferir sempre o banco e os `data/coleta/*/pacote/clubes.csv`.
- As armadilhas da RSSSF, da ESPN e do ogol já vistas na América do Sul estão na seção 6 de
  `coleta/comum-sulamerica/COMECE-AQUI.md`.

**Vistas no Suriname (02/12):**
- **Páginas parciais** ("Known results") até os anos 1990, e rodadas faltando de 1999/00 a 2005/06: os jogos ficam e a
  edição fica incompleta (a tabela final cortada, só com o 1º e a ordem, marca sozinha; as outras em `_PARCIAIS`, conferidas
  clube a clube). A regra de "só a tabela" (menos de 90% dos jogos) olha a maior tabela do trecho, não a primeira (tabela de
  período em 2025/26, parcial em 1969).
- **Placar no fim com hífen entre os clubes** ("Inter Moengotapoe - Nacional   0-0", 1999/00 a 2003/04): com um só espaço o
  leitor comum não lê a linha; `linhas()` volta ao formato de sempre (o gerador de edições conta do mesmo jeito).
- **Só o vencedor** ("A  bt  B", "HOB won"): vitória sem placar conhecido (`w-l` com a nota `[bt]`, como no alg-1/ven-1); o
  empate sem placar ("drw") fica fora.
- **Nomes com números** ("Royal95", "Jai Hind92", "Nishan 42"): a linha da tabela sumia (o vice de 2004/05 saía errado);
  `linhas()` põe o número por extenso.
- **Siglas de três letras** ("PVV", "SNL") no "awarded 0-0 win to PVV": `_vitoria_dada` aceitava só palavras de quatro letras.
- **Torneios depois da liga** (Sterrentoernooi, Vierhoekstoernooi), "Nacompetitie" e "Decision matches" (com a 2ª divisão)
  encerram o trecho; os desempates entre clubes da liga ("Relegation Playoff", "Playoff against Ninth Place", "Playoff
  [Dec 25]" de 1965) são fases.
- **Linhas curtas como grupo**: o leitor de tabelas tomava "Final Table", "Known results" ou "[dates?]" por título de grupo;
  no Suriname só "Group/Groep/Poule X" é grupo.
- **Revisão de 03/12 (10/12):** "Nautico de Paramaribo" (CL4-006, homônimo do Náutico do Recife); 1962: o trecho para na
  "JPF Trofee" (outra competição).
- **Reconferência (11/12):** 1961 De Ster pela `explicacoes.CLASSIFICACAO_CORRIGE` (linha com ponto negativo); 1969 a
  "Third Place Playoff" é a disputa do 3º lugar e vale também na edição incompleta; 1973/74 o trecho começa depois do
  triangular de acesso; tabela só com pontos ou com V-E-D sem gols (`tabela_so_pontos(..., misturada=True)`) nas edições
  incompletas (1956, 1957/58, 1973/74, 1976/77); Transvaal 2025/26 8-6-10 (`CONSERTA_TEXTO`).

**Vistas em Trinidad e Tobago (02/12):**
- **Liga sem título até 2003** (no alto da página) e na seção "Professional League" depois (o último título antes do
  primeiro jogo); o fim em "Tobago" tem de ser a seção da ilha, não o clube Tobago United ("Tobago U. bye").
- **Nome de clube com números** ("Vibe CT 105 W. Connection", "1976 FC Phoenix"): o leitor de tabelas corta o nome no
  número e perde a linha (o campeão de 2005 sumia da classificação); `linhas()` tira o patrocinador e põe o ano no fim.
- **"Rounds 20-21 missing"** era lido como jogo; `CONSERTA_TEXTO`.
- **Segunda fase dos seis primeiros** com vários nomes ("Top Six Playoffs", "Big Six", "Super Six Championship Playoff").
- **Lista de campeões sem vice**: o vice é o 2º da classificação.

**Vistas no Haiti (02/12):**
- **Lista de campeões com três camadas** (Coupe Vincent, Championnat National, Championnat de Port-au-Prince) e com os
  torneios do ano marcados por sigla (Ou, Cl, Fe, Tr, Sp): `edicoes.lista()`; "Tr" de 2005/06 é o terceiro turno de pontos
  corridos (não uma supercopa).
- **Cada torneio tem título diferente** a cada ano: o trecho de cada um em `edicoes.TORNEIOS` (página, começo, fim).
- **"Phase des Groups" repetida dentro da "Championship Playoff"** (2024, 2025): não mapear para a fase regular.
- **Páginas antigas com os jogos de um clube só** (1992/93: os do FICA): edição incompleta.

**Vistas em Curaçao (02/12):**
- **De 1960 a 2010 a página é das Antilhas Holandesas** (Curaçao, Aruba, Bonaire, Kopa Antiano): a seção de Curaçao é o
  primeiro título "Curaçao <temporada>" depois do cabeçalho que não é item do índice nem da 2ª divisão (`edicoes._secao`);
  os títulos fora do padrão ("Curaçao Championship", "Curaçao 1969/70 (1969-71)") em `edicoes.SECAO`.
- **2ª divisão na mesma seção** com nomes holandeses ("Tweede Klasse", "Tweede Divisie", "A-Klasse", "B Klasse"): fim do
  trecho; a **repescagem contra a 2ª** no meio da seção (às vezes antes da fase final) sai do trecho (`_sem_repescagem`).
- **Fases finais "Kaya 6" e "Kaya 4"** com várias grafias ("Playoff Kaya Seis", "Buelta di 6", "Playoff di Buèlta di Kuater").
- **Tabela de meia temporada cortada pela linha divisória** ("Halfway Table"): a parte de baixo escapa do reconhecimento de
  parcial; `TABELAS_FORA`.
- **Nome com parte entre parênteses** ("Centro (Dominguito)", 1998/99): `clubes_cuw.clube` tenta também com o conteúdo.
- **Homônimos holandeses** (Ajax, PSV, Feyenoord, Veendam...): conferir cada nome no banco e nos pacotes; só os que existem
  levam a cidade.

**Vistas na Jamaica (02/12):**
- **Páginas antigas (até 1996/97) misturam a liga de Kingston (KSAFA)** e trazem da National League no máximo a final:
  `edicoes.FINAIS` diz o trecho de cada final; a página `jam83` é a temporada de 1983/84 (nota da lista de campeões).
- **Título da liga muda com o patrocinador** ("Craven "A" National Premier League", "Wray & Nephew...", "Jamaica Premier
  League"); o índice do alto da página repete o título: vale o último antes do primeiro jogo (`edicoes._trecho`). A 2ª
  divisão vem na mesma página ("Tier Two", "Tier II", "Second Level"): fim do trecho.
- **"End of Round 1 Final"** (finais de turno que davam pontos de bônus, 2001-2011) e **"Mid-season Final [not league
  match]"** (1997/98): fase "Desempate - final de turno" (fora da tabela: o nome começa por "Desempate", JAM1-008), só o
  jogo logo abaixo do título; os de baixo (mais de 4 linhas, ou depois de um "Round N") voltam à fase de antes
  (`ler_rsssf.ler`).
- **1997/98** (JAM1-004): a página abre com a tabela e o playoff (abril e maio de 1998), depois "Available results:" (a
  liga) e repete tabela e playoff no fim: dois trechos (`edicoes._e98`), cada um com o seu ano das datas, sem a repetição.
  Título com as duas datas da ida e da volta ("Semifinals [Apr 15 ...; Apr 22 ...]"): a volta fica com a segunda
  (`ler_rsssf._data_da_volta`).
- **2011/12** (JAM1-009): a página só tem as tabelas; os jogos vêm do ogol (`Edicao.ogol` = 52890, calendário em
  `data/cache/ogol-jam-1/`). O "POff" do ogol vira "Fase final" ou "Grupo do rebaixamento" pela marca do clube na tabela da
  fase regular ("Championship Playoff" / "Relegation Playoff"). O ogol não traz as finais de turno.
- **Ordem das fases** (JAM1-011): "Terceira fase" no mesmo nível da "Segunda fase" (`importar.NIVEL_FASE`), depois dela
  pela linha.
- **Fases da liga** ("First Stage ('Round One')", "Third Round (penultimate stage)", "Championship Playoff",
  "Championhip Group" [sic]): nomes em `ler_rsssf.FASES`; a conferência testa as somas das fases.
- **Apóstrofo antes do "s"** ("St George's 1-1 Reno"): o leitor comum não lê a linha; `linhas()` troca por "Georges".
- **Jogos só com o resultado** ("bt", "lt", "[away win]", "[draw]"): ficam fora, com a explicação no relatório.

**Vistas no Canadá (25/11):**
- **A ESPN não tem a CPL** (não há `can.1`); o **ogol** tem as edições da CPL completas (códigos em `edicoes._OGOL`): entra
  onde a RSSSF não tem os jogos (fase regular de 2025; 2026 inteiro), por `ler_rsssf.ogol_jogos` (Edicao.ogol).
- **Playoffs do CSL em "Hamilton 1 at Calgary 2"** (visitante primeiro, fase no começo da linha, pênaltis em "- 5-4 Victoria
  Penalty"): `ler_rsssf.playoffs_csl`; o leitor comum lia errado as linhas com pênaltis.
- **Seção da CPL na página do ano** começa no segundo título "Canadian Premier League AAAA" (o primeiro é o índice); a página
  de 2025 diz "2024" no título (erro da página).
- **Temporada em duas fases com tabela somada** (CPL 2019: "Spring Season", "Fall Season", "Overall Table"): fases
  "Primavera" e "Outono"; a classificação sai do cálculo com todos os jogos.
- **Lista de campeões ainda sem o último ano** (a CPL 2026, final em 21/11): entra à mão em `edicoes.lista()`, com o ogol e a
  imprensa como as duas fontes.
- **Revisão de 03/12, bloco do Canadá (10/12):** CSL 1987, 1988 e 1990 com V/E/D da Wikipédia en (`CONSERTA_TEXTO`, CAN1-004;
  fecham sem ajuste); artilheiro da CPL pela Wikipédia en (`explicacoes.ARTILHEIROS_CPL`, CAN1-006); 4 datas de 2026 do ogol
  divergentes do transfermarkt ficam com nota (CAN1-007).

**Vistas no Panamá (25/11):**
- **A ESPN não tem a liga do Panamá** (não há `pan.1` na lista de ligas dela): só a RSSSF.
- **Edições com rótulo do ano do torneio** ("2010 Clausura" = Clausura 2009/10; "2009 Apertura ANAPROF" e "2009 Apertura" da
  LPF): `edicoes.lista()` e `edicoes._torneio()` (o título do torneio vale na página do ano, na seguinte ou na anterior;
  o primeiro título da página é o da 1ª divisão, os seguintes são da 2ª).
- **"Championship Final" com dois sentidos:** até 2000/01 é a final da temporada; de 2002 a 2006 é a decisão entre os
  campeões do Apertura e do Clausura (supercopa, fora): `FIM_TORNEIO` só nos Aperturas e Clausuras.
- **"Topscorers" no meio da página** (antes das semifinais): não serve de fim de trecho.
- **"Sporting '89":** o apóstrofo impede a leitura da linha como jogo; `linhas()` troca por "Sporting 89".
- **Revisão de 03/12, bloco do Panamá (10/12):**
  - **Autores** (PAN1-006): notas numa linha própria ("[all games 1-0 to the winners]", "[date?]", "[Oct 31?]"), placar
    parcial no lugar do minuto ("Anthony Basile 1-0"), "~90", "45+", "Valenzuela79" e "70püen" em `autores`.
  - **Dia que não existe** (PAN1-003, "[Apr 31]" em panama2023): `CONSERTA_TEXTO` põe 31/03.
  - **Artilheiro pela contagem** (PAN1-007): só com 10 jogos ou mais na edição (a LINFUNA só tem a final).
  - **Mando trocado** (PAN1-008): `CORRIGE` só onde o ogol confirma o transfermarkt (os dois de 2024 Apertura).
- **Liga paralela (LINFUNA 1994-96):** edição à parte na mesma temporada ("1994/95 LINFUNA"), ordenada logo depois da oficial.

**Vistas em El Salvador (24/11):**
- **Lista de campeões com seções** ("unofficial editions", "official championships", "Playoff between Zonal Champions",
  "National League"): `edicoes.lista()` lê só as oficiais e já dá o vice; a Copa Pilsener 1998/99 sai pela nota `[Pilsener]`.
- **Página de tabelas finais com as finais antigas** (`elsalhist.html`, 1926 a 1997/98): `edicoes.secoes_hist()` acha a seção
  de cada temporada pelo título (só o ano); de 1926 a 1938 as finais entram como jogos, 1942/43/46 só com a tabela.
- **Trecho a tirar no meio da página** (repechaje de 1996/97 contra clube da 2ª; rodadas anuladas de 2022): `edicoes._corta()`.
- **Jogo extra pela 4ª vaga** ("Fourth Place Match", "Qualifying Playoff", 2002-2013): fase "Desempate do 4º lugar", fora da
  conta da fase regular.
- **Linha de jogo com inicial minúscula** ("once Municipal 0-3 Alianza"): o leitor comum não lê; `CONSERTA_TEXTO`.
- **Vaga comprada** (Inter FA ficou com a do Dragón, Hércules com a do Once Deportivo, 2025): clube próprio. Desde 10/12
  (D-29 g, SLV1-009) o Hércules de 2025 é o "CD Hércules", separado do campeão de 1927 a 1929/30 ("Hércules de El
  Salvador").
- **ESPN (`slv.1`) que não fecha com a RSSSF** nos Aperturas de 2010 e 2011 (as edições só com tabela): não usada para completar;
  serve só para hora, estádio e lances (2006 em diante; sem lances de 2018 a 2025).
- **Revisão de 03/12, bloco de El Salvador (10/12):**
  - **Autores** (SLV1-007): estádio numa linha própria ("[Estadio Juan Torres (Usulutan)]") não é autor
    (`autores.eh_autores`); a lista da disputa de pênaltis ("[penalties: ...") sai do texto (`autores.separar`); "2nd half
    (pen)" é outro gol do mesmo jogador, sem minuto; nomes estragados da ESPN em `outras_fontes.NOMES_ESPN`.
  - **Grupo** (SLV1-008): o subtítulo "Grupo A" da tabela vira o grupo "A" (`ler_rsssf.tabelas_texto`).
  - **Ferrocarril de Santa Ana** (SLV1-010): homônimo do Ferro Carril do `bra-rs-1`.
  - **Escudos** (SLV1-011): calendários do ogol (só os Aperturas, 1998 a 2026: o ogol põe o Clausura em outra competição)
    em `data/cache/ogol-slv-1/` e os nomes no `clubes.csv`. O `baixar_ogol.py` aceita o menu `name="id_edicao"`.

**Vistas na Guatemala (24/11):**
- **Nomes de arquivo irregulares** (`guat71a.html` = 1970/71): `edicoes.paginas_por_temporada()` casa pelo título da página.
- **Pontos por vitória sem data certa da mudança:** `edicoes._pv()` decide pela tabela publicada de cada temporada.
- **Lista de campeões sem vice:** o vice é o 2º da classificação.
- **Revisão de 03/12, bloco da Guatemala (10/12):**
  - **1997/98** (GUA1-006): o "Championship Playoff" é um hexagonal em pontos corridos: `Edicao.fases` da edição o põe em
    "Fase final".
  - **Nomes estragados na ESPN** de 2006-2009 ("Tr?ito Montepe", "Miguel Fern?ez"; GUA1-008): `outras_fontes.NOMES_ESPN`.
    Nota da RSSSF partida em linhas (guat2024, W.O. de Municipal x Mixco): `explicacoes.CONSERTA_TEXTO` junta na linha do jogo.
  - **Número de clubes** (GUA1-009): o da classificação (os da 2ª divisão na repescagem não contam).
  - **Escudos** (GUA1-010): calendários do ogol (2006/07 a 2025/26) em `data/cache/ogol-gua-1/` e os nomes no `clubes.csv`.
    O `baixar_ogol.py` lê o menu de temporadas `name="id"` (a página da Guatemala tem também o das rodadas, maior).

**Vistas em Honduras (24/11):**
- **Nome com a cidade entre parênteses** ("Marathón (San Pedro Sula)", 2002 em diante): `clubes_hon._LIXO` tira.
- **"Grupo A" depois de uma fase chamada "Fase final"** volta à fase regular no leitor comum: dar à fase um nome próprio
  ("Triangulares").
- **Tabelas de 1965/66 a 1994/95 numa página só** (`hondhist.html`): uma seção por temporada, lida como `Edicao.tabelas`.
- **Revisão de 03/12, bloco de Honduras (10/12):**
  - **Rebaixados que a página não marca** (HON1-003): `explicacoes.REBAIXADOS_OUTRAS_FONTES`, pela coluna "Descendido" da
    Wikipédia es (texto em `data/coleta/hon-1/wiki/`), na última edição da temporada; a fonte vai na observação da
    classificação. Real Patepluma (excluído por dívidas depois do Apertura 2003) marcado no Apertura 2003.
  - **Progreso 1969/70 = Honduras Progreso** (D-65 c, HON1-004).
  - **1974** (HON1-005): 3 por vitória, empate decidido nos pênaltis: `Edicao.pontos_fora` (sem ajuste de pontos).
  - **Autores** (HON1-006): "(37", "90+" e "80 pen" em `autores._lado`; nome estragado da ESPN em `outras_fontes.NOMES_ESPN`.
  - **Escudos** (HON1-007): calendários do ogol (1997/98 a 2025/26) em `data/cache/ogol-hon-1/` e os nomes no `clubes.csv`.

**Vistas na Costa Rica (24/11):**
- **Apertura e Clausura como fases do ano** (1997/98 a 2006/07): `ler_rsssf.TORNEIOS` e `FECHA` (do `ven-1`); a fase da final do
  ano ("Championship Playoff") fecha o torneio.
- **Edição só com tabela, decidida pela página:** `edicoes._tem_jogos` compara os jogos da página com a soma da 1ª tabela.
- **Pênaltis colados no nome** ("Belen (Saprissa 4-2 pen)", 1996/97): `linhas()` vira nota de pênaltis.
- **ESPN com jogo adiado repetido** (o original como 0-0) e o Brujas chamado de "Orión FC" em 2010/11: não usar a ESPN para a fase
  regular desses anos. A `crc.1` só traz gols (sem cartões).
- **Revisão de 03/12, bloco da Costa Rica (10/12):**
  - **"Aggregate Table" dos anos 70** (1971-1979, CRC1-010): abre a página e é a classificação do ano; o trecho passa dela
    (`edicoes`, `FIM_PADRAO` sem "Aggregate Table"). Tabela cortada em partes seguidas (a numeração continua): a ordem
    publicada (`importar.classificacao`; só tabelas de grupos diferentes vão por pontos).
  - **1992/93** (CRC1-010): "First Stage." só com jogos e pontos: `classificacao_comum.tabela_so_pontos` com o título
    próprio; o número de clubes da edição sai da classificação.
  - **"Grande final"** (CRC1-011): a decisão entre os vencedores da fase regular e do mata-mata (um segundo título "Final"
    com outro confronto, ou com a nota "between X (winners Regular Stage) and Y (winners Playoff Stage)"; "Championship
    Final" em 1997/98): `ler_rsssf._grande_final`; nível 7 em `importar.NIVEL_FASE`; mata-mata em `conferir.eh_mata` e
    `classificacao_comum._FASES_FORA_DA_LIGA`.
  - **Invierno/Verano** (CRC1-013, D-03): nome oficial do Invierno 2007 ao Verano 2017; o id da edição fica Apertura/Clausura.
  - **ESPN** (CRC1-009): o 2º passo do casamento (`outras_fontes.casar`) aceita até 3 dias, ou até 10 com o mesmo placar;
    jogo da página sem data, só com o mesmo placar e dentro do período da edição.
  - **Autores** (CRC1-014): "49+" (o minuto) e "83peb" (erro de "pen") em `autores._lado`.
  - **Escudos** (CRC1-015): calendários do ogol (2006/07 a 2025/26) em `data/cache/ogol-crc-1/` (`baixar_ogol.py crc-1`) e os
    nomes do ogol no `clubes.csv` (`nomes_ogol`).

**Vistas nos EUA (24/11):**
- **Ligas antigas só com tabelas** (ASL I, NASL): `edicoes.tabelas` e o leitor de tabelas próprio `ler_rsssf.tabelas_texto`, guiado
  pelo cabeçalho de cada tabela ("GP W WS LS L GF GA Pts", "G W L GF GA PTS % Att."), com nome colado no número ("Philadelphia
  Field Club24") e linha sem gols. Vale copiar para ligas com tabelas fora do padrão.
- **Shootout** (MLS 1996-1999, NASL 1975-1984): o jogo é empate com pênaltis; na tabela, WS e LS somam aos empates; a pontuação
  fora do padrão vai em `Edicao.pontos_fora` (sem "ajuste de pontos" na classificação).
- **Conferências e divisões:** a classificação junta as tabelas de clubes diferentes e ordena por pontos (`importar.classificacao`).
- **Páginas da MLS com outras competições** (US Open Cup, USL, MLS is Back 2020, jogos de exibição na ESPN): `FIM_PADRAO` e
  `clubes_usa._NAO_CLUBE`.
- **"Round 1" depois do título dos playoffs** é fase, não rodada (`linhas()` troca por "Playoff First Round").
- **Revisão de 03/12, bloco dos EUA (10/12):**
  - **1996 com o visitante primeiro** (USA1-004): `ler_rsssf.VISITANTE_PRIMEIRO` troca mando, gols, pênaltis e os lados dos
    autores (menos a final, campo neutro) e tira o público do nome/nota; o resumo das séries ("defeated") sai do texto.
  - **Fases** (USA1-007, USA1-016): "MLS Cup Final"/"Final" = Final (antes do padrão de conferência); 1996 "Quarterfinals:",
    "Semifinals:", "MLS CUP '96:"; 2020 "Preliminary Round" = Repescagem.
  - **Tabelas de 1999 e 2002** (USA1-008): "W SOW/SOL L" e "W/ETW D L/ETL" viram J V E D na leitura (`linhas()`).
  - **Autores de 1996** (USA1-011): assistentes entre parênteses saem; "OG (Lee)" = gol contra do Lee.
  - **Artilheiro** (USA1-010, D-33 A): só a fase regular, somando os clubes do jogador.
  - **Identidades** (D-65 a e b, USA1-012/013): Toronto Metros-Croatia = Toronto Blizzard; "New York Giants (1923)" e "New
    York Nationals"; "Fall River FC (1932)" separado do de 1931; Boston Bears = Boston Wonder Workers (Wikipédia en).
  - **Ajustes** (USA1-003): os que a Wikipédia en confirma ficam, com nota em `explicacoes.EXPLICACOES`; Colorado 2001 e Detroit
    1968 corrigidos em `CONSERTA_TEXTO`; os 2 jogos de 2004 em `EXTRAS` (o importar lê `pen_m`/`pen_v` do EXTRAS).
  - **Escudos** (USA1-015): ogol só da MLS (1996 a 2026) em `data/cache/ogol-usa-1/`.

**Vistas no México (23/11):**
- **Fim de linha `\r` sozinho** (1956/57, 1958/59, 1959/60, 1976/77, 1983/84): a página inteira virava poucas linhas e o leitor
  perdia jogos. Corrigido no leitor comum.
- **Placar depois de cada nome** ("Guadalajara 4 León 0": México 70 inteiro, a última rodada de 1995/96, 1933/34): convertido
  em `ler_rsssf.linhas()`.
- **"Final" do playoff de rebaixamento** contava como final do título: depois de "Relegation playoffs", os títulos "Final" e
  "Semifinals" viram "Relegation Final".
- **Jogo suspenso e completado depois** ("abd" e depois "[remaining 79']"): descartar a primeira linha em `CORRIGE`. Se a nota
  diz "result stood", não é jogo repetido: `linhas()` troca "suspended" por "stopped".
- **Tabela do meio do torneio** publicada antes dos jogos (2007 Clausura) e "Table at the end of Round 19" (1974/75): ficam fora
  da conferência (`conferir`: mesma tabela com mais jogos adiante, ou o título diz que é parcial).
- **Página com outra competição no meio** (Copa Eliminatoria no meio da liga de 1927/28; Torneo Presidente López Mateos em
  1962/63; Liguilla Pre-Libertadores e Interliga entre o Apertura e o Clausura): `FIM_PADRAO`, `_PULA` ou trechos explícitos.
- **Coluna de hora e de canal de TV** antes do mandante (1983/84: "20:45   Televisa 4 (D) Necaxa"): limpo em `clubes_mex._LIXO`.
- **ESPN junto com a página** (Apertura 2025 e Clausura 2026: a página só tem as tabelas e a liguilla): limitar a janela da ESPN
  à fase regular, senão a liguilla entra em dobro.
- **Revisão de 03/12, bloco do México (10/12):**
  - **Média e saldo em coluna própria** (MEX1-002): "GAVG" ("58  17  41  3.41") e o saldo ("26  33  -7  10", "DIF" na
    `mexhist`) saem da linha antes da leitura (`ler_rsssf._sem_media_saldo`); com isso a `mexhist` repete as tabelas das
    páginas do ano e o `tabelas_publicadas.csv` guarda uma vez só (as "linhas não lidas" da `mexhist` são essas).
  - **"Desempate do rebaixamento"** (MEX1-004): a fase dos jogos extras de rebaixamento (fora da tabela); o "Playoff" dentro do
    rebaixamento (mex73) também.
  - **Autores** (MEX1-008): `autores._limpa` (minuto com apóstrofo curvo, "2t"/"1T"/"(1p", "ag"/"aog", "(olímpico", "¿Butlin?",
    "50en"/"49oen" = pen, "45seg" = minuto 1, apelido depois do minuto, "¿?" = autor desconhecido).
  - **Artilharia** (MEX1-007): `importar.NOMES_ARTILHEIROS` (o nome dos gols da ESPN).
  - **1902/03** (MEX1-010): a divergência com a Wikipédia es fica no relatório; vale a RSSSF.
  - **Atlante e Necaxa** (MEX1-011, D-29 d): um clube só cada; a cidade de cada época na coluna `observacao` do `clubes.csv`
    (`importar.CIDADES_DA_EPOCA`).
  - **Escudos** (MEX1-009): ogol (1996 a 2026) em `data/cache/ogol-mex-1/`.

## 6. Decisões do Guilherme já tomadas

- **México (23/11):**
  - a era amadora (Primera Fuerza e Liga Mayor, 1902/03-1942/43) entra, com o que houver (tabela ou só campeão e vice);
  - 1920/21 e 1921/22: duas edições por ano, uma por liga (Liga Nacional e Liga Mexicana); o Torneo del Centenario
    (1921, do governo) fica fora;
  - México 70, Prode 85 e México 86 são edições próprias (a Liga MX conta como título);
  - decisões do agente, já combinadas na regra geral: Invierno/Verano (1996-2002) e Apertura/Clausura, uma edição cada
    ("1996 Invierno", "2023 Apertura"); Clausura 2020 sem campeão; nomes "América do México", "Santos Laguna" e
    "Real Club España" (já existe "España" do Equador);
  - **decididas em 24/11, depois de pesquisa (o Guilherme aprovou o commit com elas):** Pachuca AC (era amadora) = Pachuca
    de hoje (o clube conta a história desde 1892; paradas em 1922-1950 e 1952-1960, refundado em 1960 com o mesmo nome);
    Atlético Español (1971-1982) = Necaxa (vendido e renomeado; a Televisa devolveu nome e cores em 1982; todas as fontes
    tratam como o mesmo clube); 1930/31 sem campeão (a federação declarou o campeonato deserto).
- **EUA (24/11; o Guilherme pediu "pesquise a fundo e veja o que é mais pertinente"):** a 1ª divisão é a que a RSSSF conta
  como "Division I" (`usachamp.html`):
  - ASL I (1921/22 a 1932/33, 14 títulos, com as meias-temporadas 1929, 1930 e 1932): edições só com a tabela (a RSSSF não
    tem os jogos);
  - 1967: duas edições, United Soccer Association (a liga da FIFA) e NPSL (a liga "pirata"), como a RSSSF e a Wikipédia;
  - NASL 1968-1984: tabelas e playoffs (a RSSSF não tem os jogos da fase regular); campeão = vencedor dos playoffs (Soccer
    Bowl), o 1º da fase regular na observação; pontos do jeito da NASL (6 por vitória + 1 por gol até 3): a classificação é a
    tabela publicada;
  - 1985-1995 sem edição (não houve liga de 1ª divisão);
  - MLS 1996-2025: campeão = MLS Cup (é o título da liga); a Supporters' Shield (melhor campanha) na observação; shootout de
    1996-1999 pela tabela publicada. A temporada 2026 fica para depois da final de 18/12/2026;
  - fora: ASL II (1933-1983, liga regional e depois de 2º nível), International Soccer League (torneio de verão com clubes
    estrangeiros), APSL / A-League (1985-1995, 2º nível) e as temporadas indoor da NASL.
- **Costa Rica (24/11, pesquisado pelo agente; o Guilherme mandou seguir):** a contagem oficial (UNAFUT, igual à lista da
  RSSSF `tablesc/coschamp.html`): 1921 a 2006/07, um campeão por ano (rótulo "1986/87" em diante, quando a temporada passou a
  cruzar o ano); 1954 e 1956 não tiveram campeonato (sem edição); 1961 com duas edições, uma por entidade (Asofútbol, campeão
  Herediano; Federación, campeão Carmelita, reconhecido pela UNAFUT em 2003); de 2007/08 em diante, Apertura e Clausura, uma
  edição cada ("2007 Apertura", "2008 Clausura"), até o Clausura 2026.
- **Honduras (24/11, pesquisado a pedido do Guilherme: "pesquise a fundo e veja se vale pôr ou não"):** só a Liga Nacional,
  de 1965/66 em diante. A Liga Amateur de Honduras (1947-1964, 17 títulos) fica fora: era um mata-mata entre os campeões
  das ligas regionais, não uma liga; a RSSSF a lista à parte da Liga Nacional (`hondchamp.html`); a liga e a FENAFUTH não
  reconhecem esses títulos (há só um pedido do Olimpia, sem decisão); e quase não há dados (vários anos sem vice, nenhuma
  tabela). Se um dia entrar, como competição própria, não dentro do `hon-1`.
- **Suriname (02/12, ok do Guilherme: "sim"):** a liga da federação oficial (S.V.B., filiada à FIFA) de 1923/24 a
  2025/26, como a lista de campeões da RSSSF (83 títulos), uma edição por temporada da lista; sem campeão os torneios não
  terminados, anulados ou sem título (1929, 1941/42, 1955, 1958, 1960, 2019/20). Ficam fora as tentativas anteriores
  (1914/15-1921), os títulos da R.K.S.C. (1922 e 1923) e as ligas das federações rivais (K.V.B./N.G.V.B. 1924-1955, U.V.V.
  1932/33). Nos títulos que outras fontes dão a mais (Robinhood 28, Transvaal 20), segue a RSSSF (conferiu nos jornais).
- **Trinidad e Tobago (02/12, ok do Guilherme: "sim"):** a contagem de títulos da RSSSF (112): a Port of Spain Football
  League (1908-1973, liga da capital que a RSSSF soma, ao contrário do Haiti e da Guatemala, onde ela lista à parte), a National
  League (1974-1995), a Semi-Professional League (1996-1998), a Professional League (1999-2019/20) e a TT Premier Football
  League (desde 2023, TRI1-011). 1982 e 1983: **mudado em 09/12 (D-41 B)** para o Defence Force, campeão da National League
  (liga da federação); o ASL Sports (TTPSL, liga rival, como a lista da RSSSF) fica na observação. Vices de 1912 a 1997
  pela lista da Wikipédia en, conferida com as páginas da RSSSF (TRI1-010). Ficam fora a Tobago League, a Second League e as ligas locais. North East Stars e AC Port of Spain separados
  (regra do plano), Regiment = Defence Force.
- **Haiti (02/12, ok do Guilherme: "sim"):** a Coupe Vincent (1932/33-1971, campeonato nacional entre campeões regionais,
  como El Salvador 1926-1946) e o Championnat National de 1987/88 a 2025/26, com os torneios de cada ano como edições à parte
  (inclusive o terceiro turno de 2005/06, que a RSSSF conta: na proposta eu o tinha descrito errado como Trophée des Champions;
  corrigido e avisado). Ficam fora o Championnat de Port-au-Prince (1912-1989, regional), o Trophée des Champions e o Super
  Huit; abandonados (2019 Clôture, 2020 Ouverture, 2020/21 Clôture) sem campeão.
- **Curaçao (02/12, ok do Guilherme: "sim"):** o campeonato da federação da ilha (C.V.B., hoje F.F.K.) de 1921 a 2025/26,
  como a lista da RSSSF (92 títulos); semiprofissional desde 1974 (Sekshon Pagá, Promé Divishon), a mesma competição; os
  torneios não terminados (1923/24, 1939, 1946, 2023/24) sem campeão. Ficam fora a Kopa Antiano (Antilhas Holandesas,
  1960-2010: regional, fase 4), a liga católica K.S.C. (1939-1948) e a federação dissidente V.C.V.F. (1973).
- **Jamaica (02/12, ok do Guilherme: "sim"):** a National League / Jamaica Premier League de 1973/74 a 2025/26, como a lista
  da RSSSF (50 títulos); 1978/79 e 2019/20 (abandonadas) sem campeão; 1981/82 e 2020/21 sem edição; o All-Island Championship
  (1933/34, 1951/52) fora. Identidade: pela regra do plano (mudança de cidade = outro clube), o Hazard United de May Pen (até
  2000/01) é outro clube que o Portmore United (Hazard United em Portmore 2001-2003); a RSSSF conta os 8 títulos juntos.
- **Canadá (25/11, ok do Guilherme: "sim"):** as três ligas profissionais nacionais que a RSSSF junta como o topo do
  futebol canadense: CPSL 1983, CSL 1987-1992 e CPL 2019-2026 (15 edições). Ficam fora a National Soccer League (1922-1997)
  e as que a seguiram (1998-2025), de clubes quase só de Toronto (regionais; fase 4, se um dia entrarem); o Canadian
  Championship (copa, fase 2); e os canadenses da MLS (no `usa-1`). Identidade: Vancouver 86ers = Vancouver Whitecaps (a
  mesma organização); o Toronto Blizzard do CSL (refundado em 1986) é outro clube que o da NASL e leva "(CSL)".
- **Panamá (25/11, ok do Guilherme: "sim"):** de 1988 (ANAPROF, depois LPF) em diante, como a lista da RSSSF (63 títulos) e
  a imprensa local; antes só ligas da capital e de Colón, e os campeões de 1952 a 1987 são desconhecidos. Apertura e Clausura
  de 2001 em diante (a liga passou a contar os de 2001 a 2006 como títulos; a final entre os dois campeões fica fora, como
  supercopa). A LINFUNA (1994/95 e 1995/96, liga paralela do racha, reconhecida pela FIFA na época) entra como edições à
  parte: a RSSSF a soma no total e a imprensa conta os 2 títulos do Árabe Unido (15 no total). Apertura 2020 sem campeão.
- **El Salvador (24/11, ok do Guilherme: "siga"):** a lista de campeões da RSSSF (110 títulos), que é a contagem da
  imprensa de lá (FAS 20, Alianza 18, Águila 17). Entram os nove campeonatos nacionais de 1926 a 1946 (final ou quadrangular
  entre os campeões das zonas, que a RSSSF conta como oficiais, como a era amadora do México). Ficam fora 1924-25 (não
  oficiais), os títulos só da Zona Central (1931-36, 1939-41, 1944-45; regionais, como a Liga Capitalina da Guatemala, embora
  a tradição às vezes os conte), 1947 (parou depois de duas rodadas) e a Copa Pilsener 1998/99. O Clausura 2023 (cancelado
  depois da tragédia no Cuscatlán) entra sem campeão.
- **Cuba (16/12, opção A, escolhida pelo Guilherme):** os 107 títulos da lista da RSSSF (`cubachamp.html`): os clubes de
  1912 a 1977 (quase só o campeão; com jogos 1917, 1927, 1930, 1932, 1956 e 1966 a 1970/71) e as seleções das províncias
  de 1978/79 a 2025 (até 1995 o campeão e o vice da lista, com as páginas que existem; 2022, 2023 e 2025 com Apertura e
  Clausura como fases). Fora o Campeonato Cubano Profesional (1948-1956, 2ª coluna da lista). Ciudad de La Habana (até
  2010) = La Habana (2011 em diante), a capital; a antiga província de La Habana (até 2010) = Provincia de La Habana;
  Real Iberia inclui o Iberia FBC; La Habana FC (1916) = "La Habana"/"Habana" dos anos 1960 (como a RSSSF conta). 2 pontos
  por vitória até 1998; 1999/00 a 2002/03 com os pênaltis nos empates (3-2-1-0). Homônimos com o país: Olimpia SC,
  Deportivo Español, Cerro, Racing, Azucareros e Industriales (Cuba; este desde 24/12).
- **Pendências da revisão (23/12, ordem do Guilherme: só as pendências, sem a fase 2):** a caixa da reconferência de 15/12
  (RC5-107 a RC5-119, RC5-055, SUR1-003) e os adendos de 16/12 (dom-1, guy-1, pur-1, cub-1, lca-1, atg-1, vin-1), com as
  decisões D-81 a D-86, D-99 a D-101, D-109 a D-123, D-133 a D-140, D-143 e D-144 (opção A). Lista dos ids no fim de
  `docs/coleta/pedidos-concacaf.md`. Decisão do Guilherme no mesmo dia: rodada com intervalo de datas ("[Feb 1,2]",
  "[Nov 26-30]") deixa o jogo sem data, com "data entre ... (a página dá só o intervalo)" na observação, nas 41 ligas
  (cerca de 3 mil jogos; antes ficavam com o 1º dia). Identidades novas: dom-1 Don Bosco Jarabacoa (2005-2014) separado do
  Jarabacoa FC, Bancredicard = Barcelona Atlético, "La Romana" de 2005-2007 e as seleções provinciais de 2006 à parte;
  guy-1 Pouderoyen = Seawall United, "Beacons (Bartica)"; pur-1 San Juan FC = Real San Juan FC, Interguayamés, Atlético
  Guayamés, Brujos de Guayama e Guayama Cruz Azul = Guayama FC, Vaqueros de Bayamón = Bayamón FC, CF Maunabo à parte, 2010
  = Supercopa DirecTV, edições de 1982 e 1990; cub-1 "La Habana FC" (1916) x "Habana (seleção provincial)" (1965-1970/71),
  "Azucareros (2004)" e "Industriales (1999)" à parte, "Deportivo España (Cuba)"; lca-1 "Orion (Santa Lúcia)", os Platinum
  separados; atg-1 Smitty = Celtics, Aston Villa (Antígua) = Villa Lions, 2011/12 pelo ogol; vin-1 2003/04 (Samba) e 2004/05
  (Hope) refeitos e 2005/06 fora (D-143), 2014/15 pelo ogol (D-144). "drw" = empate sem placar ("emp", como a África) só nas
  ligas que pediram (atg-1, vin-1); desde 24/12 vale nas 41 ligas, pelo código comum. Fica para o agente 1 o código de
  "vitória sem placar" (LCA1-007, VIN1-009). O rebaixado sem posição (lca-1 2016, atg-1 1983/84 e 1994/95) já entra no fim
  da classificação, sem posição (24/12).
- **Parecer da revisão de 24/12 (D-210 a D-226, respondidas em 24/12, todas pela recomendação):** consertado nas pastas
  das ligas (10 agentes) e no código comum. No código comum, nas 41 ligas: o "drw" (empate sem placar) entra como empate
  sem placar conhecido ("emp"); saíram os artilheiros que eram só a contagem dos gols com autor (artilheiro só com duas
  fontes que se conferem, D-75); e o clube com nome igual ao de um clube de outro país leva o país entre parênteses (D-35).
  As decisões:
  - D-210 A (skn-1): SPD United (2012/13 a 2016/17) = Saddlers United, um clube só; o Saddlers FC de 2000/01 fica à parte.
  - D-211 A (ber-1): West End Rovers (1963/64) = Somerset Trojans.
  - D-212 A (ber-1): Devonshire Recreation Club / Devonshire RC = Devonshire Cougars.
  - D-213 A (brb-1): vice de 1999 Youth Milan, pela tabela mais recente (3º Paradise).
  - D-214 A (grn-1): 2016 sem título, com a dúvida na observação (o Hard Rock fica 1º pela fase alcançada).
  - D-215 A (dma-1): Bottlers Saint Joseph (1987-88) e Starrin and Sons St. Joseph (2009/10) = Kubuli All Stars, com observação.
  - D-216 A (dma-1): 2010/11 fora até haver 2ª fonte do título.
  - D-217 A (mtq-1): 1983 e 1986/87 com o campeão desconhecido; a alternativa da Wikipédia fr e do ogol na observação.
  - D-218 a B e b A (glp-1): 1996/97 só com os 83 jogos com clube de Guadalupe; vice Red Star, com nota.
  - D-219 A (guf-1): AS Javouhey = AOJ Mana (com ASJ Mana, "AO Javouhey de Mana" do ogol e "Mana"), um clube só, "AS Javouhey".
  - D-220 A (guf-1): 2024/25 com os 112 jogos das rodadas 1 a 16 do ogol; a 2020/21 fica só com a tabela.
  - D-221 B (blz-1): a Super League of Belize (2006 a 2011) fica fora, como liga não filiada à federação.
  - D-222 A (blz-1): La Victoria (1991 a 2002/03) = Nizhee Corozal, com o nome "Nizhee Corozal" (4 títulos).
  - D-223 A (blz-1): o Benque Viejo United de 2005/06 e 2006 = Benque Viejo DC United (2008); o de 2022 em diante à parte.
  - D-224 A (blz-1): Toledo Ambassadors (vice de 2010 Apertura) = Freedom Fighters, com a nota "possibly".
  - D-225 A (smn-1): 2018/19 com o Junior Stars campeão declarado, sem vice, com nota.
  - D-226 B (tca-1): como está; o nome do ogol "Academy Eagles" fica só no Academy Eagles, não no júnior de 2018.
- **D-228 (25/12, `docs/revisao/decisoes-guilherme.md`):** jogo com intervalo de datas na página ("[Nov 1-2]", "[Apr 9-11]")
  fica sem data, com "data entre ... (a página dá só o intervalo)", em todas as coletas. É a regra que o leitor comum já
  usa; em 25/12 saíram as duas exceções de liga que a apagavam (guf-1, RC5-196; cay-1 1971/72, RC5-197).
- **D-245 a D-247 (26/12, regras comuns):** D-245: no intervalo (D-228), o dia de uma fonte independente (ogol, ESPN)
  que cai dentro dele fica, com "(a página dá só o intervalo; dia do ogol)"; fora dele, sem data (`dia_de_fonte`). D-246:
  dia marcado "?" fica, com "data incerta (a página: 28/10?)"; se o dia põe um clube em 2 jogos, sem data (a RC5-059
  deixava todos sem data). D-247: no D-02, quem parou na mesma fase vai por pontos por jogo, depois saldo e gols pró
  por jogo.

  Identidades e nomes novos (24/12):
  - skn-1: em 1978, Del Monte Rovers = Rovers FC e Sun Island Chelsea = Chelsea; clube novo Soho (Electrofab Soho, de Sandy Point);
  - ber-1: o "St George's Cricket Club" (vice de 1969/70) = St. George's Colts;
  - glp-1: "USR Sainte-Rose" (ogol) = USR; "AS Moulienne" (ogol) = AS Le Moule (outro clube que o CS Moulien);
  - bah-1: o Caledonia Celtic do ogol (2008/09) = Caledonia FC (só nesses anos; os Caledonia da NPFL seguem separados);
  - vgb-1: o Rhe Vibe CT105 do ogol (2022/23) = Positive FC; Wolues FC em Road Town, Tortola;
  - guf-1: cidades novas (Agouado = Apatou, Karib = Cayenne, Ouest e Cosma Foot = Saint-Laurent-du-Maroni, Loyola =
    Remire-Montjoly, Dynamo de Soula = Macouria);
  - sxm-1: A.R.C. e Shell em Cul de Sac, como na smn-1; o Veendam com o nome do ogol "Veendam FC";
  - tca-1: nomes do ogol Hab (HAB FC), Pedagogue (Teachers FC) e Small World (Small World United FC);
  - cay-1: cidade George Town em 345 FC, Academy SC, Roma United e Sunset FC.

  Homônimos renomeados pela D-35 (o nome leva o país): "Riverplate (Aruba)", "Sportboys (Aruba)" e "Pan Am (Aruba)";
  "Honved (Granada)" (pelo Honvéd da hun-1) e "Hard Rock (Granada)" (pelo Hardrock FC da zim-1); "Industriales (Cuba)"
  (pelo Industrial-ES do Brasil; o "Industriales (1999)" fica como está); "Hercules (Curaçao)" (pelo Hércules da Espanha);
  "Hot Spurs (Sint Maarten)" (pelo Hotspurs de Gana); "Panam (Saint-Martin)" (pelo Pan Am de Aruba). Fica "Orión" na
  crc-1 (a liga mais antiga) e "Orion (Santa Lúcia)" na lca-1; a trava da crc-1 some com a recarga da lca-1 no banco.
- **Guiana Francesa (23/12, opção A, escolhida pelo Guilherme):** a era da Ligue de Football de la Guyane, criada em 1962: a Division d'Honneur até 2016/17 e a Régional 1 desde 2017/18. Entram os 61 títulos da lista da RSSSF (`frguychamp.html`, sem o vice), de 1962/63 a 2024/25, e 2020/21 e 2021/22, abandonados sem campeão: 63 edições. A linha 1981/82, repetida na lista, conta uma vez. 2019/20 entra como título (Olympique de Cayenne, 1º da tabela da parada pela covid-19). Em 2024/25 as 10 últimas rodadas foram canceladas, e o campeão (US Sinnamary) é o 1º da tabela de 16 rodadas. Os dois excluídos (AJ Saint-Georges e USC Montsinery) ficam no fim. Em 1996/97 a página diz que a sua tabela final está errada: o Sinnamary, campeão pela lista, fica em 1º. Formatos: 2021/22 em dois grupos; 2022/23 em dois grupos e o playoff do título (AS Etoile Matoury 3-0 Geldar). Ficam de fora:
  - os 5 títulos de antes da liga, todos do ASL Le Sport Guyanais (1936/37?, 1944/45?, 1946/47?, 1951/52 e 1957/58);
  - as copas (Coupe de Guyane, Coupe de France zona Guiana, UNAF, Coupe des Savanes, Coupe Municipale de Cayenne);
  - a 2ª divisão (Promotion d'Honneur / Régional 2, e a "Première Division" de 1972/73 e 1988/89, que era a 2ª) e a Régional 3;
  - a repescagem com o clube da 2ª divisão;
  - a 2025/26, que não está na RSSSF.

  Pontuação: 4-2-1 (vitória, empate, derrota) de 1996/97 em diante, conferida nas tabelas. Em 1996/97 conferi pela conta dos jogos; em 2000/01 é presumida. Em 1992/93 é 3-2-1, pela conta da tabela. Nos anos antigos sem tabela completa fica vazia. O `edicoes.csv` leva `pontos_empate` e `pontos_derrota`, como o `tah-1`. Quatro jogos tiveram derrota dada aos dois clubes ("awarded loss to both", 2014/15 e 2022/23): entram como awd sem placar, e a conta da liga dá a derrota aos dois, como a tabela.

  Identidades:
  - CSC de Cayenne = AS Club Colonial = Club Colonial = CSCC (renomeado em 2006/07; não é o Club Colonial da Martinica);
  - ASL Sport Guyanais = ASL Le Sport Guyanais = "ASI Sport Guyanais" = AS Sport Guyanais;
  - ASC Le Geldar = Geldar = "Gildar"/"Gelder";
  - SC Kouroucien = SC Kourou;
  - AJ Saint-Georges (Cayenne) = St-Georges = ASJ Saint Georges;
  - AS Javouhey = ASJ Mana = AOJ Mana = "AO Javouhey de Mana" (ogol) = "Mana" (1990/91, 1992/93 e de 2005 em diante), um clube só desde 24/12 (D-219 A); a grafia "Jahouvey" fica nos nomes da fonte;
  - US Saint-Élie = US/AS Saint-Elie;
  - AJ Balata Abriba = "Abrida";
  - Transit Macouria = "Transit".

  Ficam à parte: o KC Kourou (1981/82), o Kourou FC, o AS Etoile Matoury, o ED Matoury, o AS Matoury, o AS Sinnamary (1985/86; sem fonte que o ligue ao US Sinnamary), o Mana SMA, o AC Macouria, o FC Montsinery (separado do USC Montsinery), o AS Oyapock (até 2011/12) e o FC Oyapock (2018/19 em diante). Homônimos com o país: Racing Club e Red Star (Guiana Francesa); Saint-Laurent (Guiana Francesa) também leva o país, por prevenção. O nome é "Franco-Guianense" porque "Guianense" já é a `guy-1`.
- **Guadalupe (23/12, opção A, escolhida pelo Guilherme):** a lista inteira da RSSSF (`guadchamp.html`), de 1937 a 2025/26: os 86 títulos e 1945/46 e 1958/59 com o campeão desconhecido ("unknown"), 88 edições. 1938 não foi disputado e fica fora. Eras: 1937 a 1943, antes e logo depois da fusão das ligas de Grande-Terre (1931) e de Basse-Terre (1933) na Fédération Sportive de Guadeloupe (1939); 1939 foi uma final (Racing Club bt AS Redoutable) e 1941 foi o 1º campeonato da ilha inteira. 1944/45 e 1945/46 foram dois grupos e uma final. De 1946/47 em diante é liga única: Division d'Honneur e, de 2017/18 em diante, Régional 1, com grupos e playoff de 2020/21 a 2022/23.

  1996/97 é a liga conjunta das Antilhas (`tablesm/martinguad97.html`, 6 clubes de cada território). O campeão de Guadalupe é o Etoile, o mais bem colocado de Guadalupe (3º; nota [*2]). A classificação são só os 6 de Guadalupe, na ordem da tabela conjunta; os 6 da Martinica entram só como adversários, com país MTQ e o nome da página. Desde 24/12 (D-218) a glp-1 tem só os 83 jogos com clube de Guadalupe (a mtq-1 fica com os 107), e o vice Red Star leva a nota "2º clube de Guadalupe; 4º na tabela conjunta das Antilhas". 2019/20 e 2020/21 foram abandonados com o título dado ao AS Gosier; a classificação é a tabela da parada (em 2020/21, a do playoff do título e depois a do rebaixamento).

  Ficam fora os campeões alternativos da Coupe D.O.M. (nota [*1]: 1990, 1992 e 1996), a Ligue des Antilles, a Coupe de Guadeloupe, a Coupe de France (fase regional), as divisões de baixo e a 2ª divisão da liga conjunta de 1996/97.

  Pontuação: 4-2-1 (vitória, empate, derrota) de 1987/88 em diante ("[4-2-1 point system]", conferida nas tabelas). Vai em `pontos_empate` e `pontos_derrota` do `edicoes.csv`, como na tah-1. 1953/54 é 3-2-1 e 1946/47 é 2-1-0, pela linha do campeão; nos anos só com o campeão a pontuação fica vazia. As posições que as páginas dão sem tabela entram com a posição da página (`TOPO` no `importar.py`): a página do Etoile (`guadetoile.html`) de 1966/67 a 1980/81, os anos 1940 e 1950 e as notas da lista.

  Identidades:
  - CS Moulien = CSM = CS Moule = Moule (outro clube que o AS Le Moule, o Dynamo e o AS Nénuphars);
  - Juventus de Sainte-Anne = ASG Juventus (não é o Juventa nem o Intrépide);
  - o Solidarité Scolaire e o Red Star mudaram de Pointe-à-Pitre para Baie-Mahault e ficam com a cidade de agora;
  - SC Baie-Mahault = Sporting Club B/M (o mesmo clube nas tabelas e nos jogos de 2020/21 a 2022/23); USBM = US Baie-Mahault = US Baie-Mahaultienne;
  - JS Capesterre (Marie-Galante) é outro clube que o CS Capesterrien (CSC);
  - Amical Club (Grand-Bourg) é outro clube que o CA Marquisat (= Club Amical Marquisat = CAM);
  - Olympic Marie-Galante e Olympic Morne-à-l'Eau são clubes diferentes;
  - presumidos: US Rosienne = USR, US Gosier = AS Gosier, Siroco (Gosier) = Siroco e Arsenal (Grand-Bois) = Arsenal;
  - separados por falta de fonte: o AJCS (Terre-de-Haut) do AJSS, e o Sporting de 1987/88 do SC Baie-Mahault.

  Homônimos com o país: Racing Club, Red Star, Arsenal, Juventus, Zénith, AS Dragon e Intrépide (Guadalupe; o Intrépide da Martinica é outro clube). Etoile de Morne-à-l'Eau e La Gauloise de Basse-Terre levam a cidade, porque a Martinica também tem um Etoile e um La Gauloise.

  O ogol só tem a Division d'Honneur 2026/27 (edição 223631, que redireciona sem os clubes). Os escudos teriam de vir dos links `/equipe/` da página do país.
- **Martinica (23/12, opção A, escolhida pelo Guilherme):** a lista inteira da RSSSF (`martinchamp.html`, sem vice), de 1919 a 2025/26: 105 títulos, 1934 anulado (o Intrépide estava na frente) e 1983 e 1986/87 com o campeão desconhecido (D-217 A: a alternativa da Wikipédia fr e do ogol vai na observação). "1982" é a linha da lista ("[1981/82 or 1982/83?]"), e 1983 é a outra das duas temporadas.

  As eras:
  - De 1919 a 1922, só clubes de Fort-de-France.
  - Nos anos de final (1923 a 1933, 1939, 1940, 1944 e 1945), a edição é só a final entre o campeão de Fort-de-France e o do resto da ilha, escrita à mão em `EXTRAS`. Os resultados soltos dos campeonatos da Ville e da Commune ficam de fora. 1927 é o triangular final.
  - De 1935 a 1938, a ilha inteira com 1ª e 2ª divisão; 1941 a 1943, liga ou grupos com final.
  - De 1946 a 1950/51, três grupos e o "Championship play-off".
  - Desde 1951/52, a Division d'Honneur (Régional 1 desde 2017/18). Têm grupos e fase final 1970/71, 1976/77 a 1979/80 e 2020/21 a 2022/23.
  - 1996/97 é a liga das Antilhas, que é o título da lista. A liga local daquele ano foi a 2ª divisão e fica de fora.

  Ficam de fora a Ligue des Antilles, as copas (Coupe de la Martinique, Coupe de France, Coupe La Protectrice, Trophée du Conseil Général), as divisões de baixo e as repescagens.

  Pontos (colunas `pontos_empate` e `pontos_derrota` em `edicoes.csv`):
  - 3-2-1 até 1995/96 e de 2002/03 a 2008/09;
  - 4-2-1 de 1999/00 a 2001/02 e desde 2009/10;
  - 1996/97 presumido 4-2-1;
  - a tabela do playoff de 1970/71 conta 2-1-0.

  Tabelas só com pontos ou só com a ordem: lidas por `tabelas_ordem` no `ler_rsssf.py` e `_tabela_pagina` no `importar.py`.

  Identidades:
  - Aiglon du Lamentin = Aiglon = L'Aiglon = Aiglons;
  - RC Rivière-Pilote = Racing Club (Rivière-Pilote) = RCR Pilote;
  - Rapid Club Lorrain = RC Lorrain = Rapid Club (a página de 1965/66: "RC (Rapid Club) Lorrain");
  - Essor-Préchotain = Essor (de 1956/57 em diante);
  - Excelsior (Fort-de-France na lista, Schoelcher nos anos 2010);
  - Etoile de Basse-Pointe = Etoile = AS Etoile;
  - La Gauloise de Trinité = Gauloise.

  Separados:
  - o Essor (Le Robert) dos anos 1920 e 1930, sem fonte que o ligue ao Essor-Préchotain;
  - Golden Lion e RC Saint-Joseph (a lista separa);
  - JA Trénelle e CO Trénelle;
  - US Ducos e FR Durivage;
  - o Racing Club de Fort-de-France (1949 a 1952/53) e o RC Rivière-Pilote;
  - Stade Franciscain e Club Franciscain;
  - Anses d'Arlet FC (fusão) e RC Arlésien.

  Homônimos com o país (Martinica): Golden Star, Eclair, Excelsior, Racing Club, Santana, New Club, New Star, Olympique, Renaissance e Avenir.

  Os 6 clubes de Guadalupe de 1996/97 têm o país GLP e os nomes da glp-1: Arsenal (Guadalupe), Racing Club (Guadalupe), Red Star (Guadalupe), Etoile de Morne-à-l'Eau, Siroco e CS Bouillante. Arsenal e Red Star já existem no banco (ENG, FRA).

  O ogol tem a "Liga Martinica" de 1996/97 a 2026/27 (/competicao/liga-martinica), só para os escudos.
- **Sint Maarten (23/12, opção A, escolhida pelo Guilherme):** os 14 títulos da lista da RSSSF (`stmaartenchamp.html`, sem o vice), de 1975/76 a 2025/26, e a SMSF League de 2001, que foi disputada (7 participantes na página) e entra com o campeão desconhecido, sem classificação, como o 1944 de Aruba: 15 edições. 2002 (Victory Boys) e 2005 (C&D) têm "(?)" na lista. 2005 e 2005/06 (C&D nos dois) podem ser o mesmo título contado duas vezes; os dois ficam, como na lista, até uma 3ª fonte decidir. Ficam fora os anos "not known" sem página (1977 a 2000, 2003-04 e 2008-10), os "not played" (2011 a 2014, 2017/18 pelo furacão e 2019/20), as copas (Firgos-beker 1976, SXMFF Cup 2018, League Cup 2021 a 2023, Super Cup 2021 a 2024), o torneio de empresas de 2014, o torneio misto Saint Martin/Sint Maarten de 2001 e os torneios da ilha inteira (Division Excellence 2011/12 e 2012/13, SXM Elite Championship 2022/23). Sint Maarten nunca jogou a Kopa Antiano: as páginas nedant* não servem.

  Pontos: 2 por vitória em 1975/76, 3 de 2016/17 em diante, pelas tabelas.

  Como cada edição entra:
  - 2018/19: a fase regular, com parte dos jogos, e o playoff dos 4 primeiros; a classificação vai pela fase alcançada (campeão, vice da final, vencedor da disputa do 3º lugar) e, abaixo, pela tabela da fase regular;
  - 2022/23: a classificação é a tabela de 11/02;
  - 2025/26: a "Top Final Table" e, abaixo, a tabela de 14/04 (`COMPLETA_COM`);
  - 2005/06: o vice é o NAGICO, da final da página (C&D drw NAGICO, 3-1 nos pênaltis; o jogo fica fora porque não tem placar).

  Identidades:
  - C&D = C&D Connection = C&D FC Connection; o D&P Connection é outro clube;
  - Flames United = Flames United SC;
  - SCSA Eagles = scsa Eagles;
  - Hot Spurs (Sint Maarten) = Hot Spurs = Hottspurs = Hott Spurs = FC Hott Spurs = "Veendam/Hot Spurs A" de 2018/19 ("aka Hot Spurs"); o nome leva o país desde 24/12 (D-35, pelo Hotspurs de Gana);
  - Veendam (Sint Maarten) = Veendam FC = "Veendam/Hot Spurs B" ("aka Veendam");
  - United Super Stars = United Superstars;
  - 758 Boyz = 758 Boys;
  - PSV (Sint Maarten) = P.S.V. (Politie Sport Vereniging);
  - A.R.C. = Antillian Racing Club;
  - o Flamingo de 1975/76 é do lado francês: "Flamingo (Saint-Martin)", país SMN, separado de um Flamingo da smn-1 por falta de fonte que os ligue.

  Homônimos com o país no nome: PSV, Victory Boys (há um em Curaçao), Veendam (Países Baixos e Curaçao), Funmakers (Suriname), Belvedere (Uruguai), e Shell e Ennia, que são nomes de empresa.

  O ogol tem a competição /competicao/campeonato-de-sao-martinho-paises-baixos/2998 (10 edições, de 2001/02 a 2022/23), só para os escudos; o baixar_ogol.py parte da edição 2020/21 (163993), porque a de 2022 (181761) às vezes cai na lista de competições (23/12).
- **Saint-Martin (23/12, opção A, escolhida pelo Guilherme):** entram os 52 títulos da seção "Saint-Martin" da lista da RSSSF (`stmartinchamp.html`, 1970/71 a 2024/25, sem o vice), mais 1970 e 2018/19. Em 1970 o campeão é desconhecido ("not known"); a classificação são os dois grupos de 17/06/1970 lado a lado, sem números, com os pontos só do A.R.C. e do Shell. 2018/19 foi abandonada; "according to some sources Junior were declared champions": até 23/12 ficava sem campeão; desde 24/12 (D-225 A) o Junior Stars é o campeão declarado, sem vice, pelo Le Pélican de 03/12/2019. 2017/18 (furacões Irma e Maria) e 2019/20 não foram disputadas. Depois de 2021/22 a temporada é por ano ("2023", de janeiro a abril; o ogol a chama de 2022/23). O título saiu de um quadrangular final em 1999/00, de semifinais e final em 2014/15 e 2020/21, e do "SMFA Playoff" em 2015/16 (o 1º da fase regular foi o FC Marigot; o campeão da lista é o FC Concordia). Nesses anos entram a fase regular e a fase final. Ficam de fora a liga de Saint-Barthélemy (a 2ª seção da lista), a Division d'Excellence 2011/12 a 2013/14 (com clubes de Sint Maarten e Saint-Barthélemy), a Ligue du Nord 2008/09, as copas (Coupe de Saint-Martin, Coupe de Noël, Coupe des Îles du Nord/CCISM, Trophée des Clubs Champions), a Rencontre des Champions 2023 e a 2ª divisão. Pontos: 3-2-1 em 1999/00 e 2000/01, com bônus em 2000/01; 4-2-1 de 2008/09 em diante; o W.O. não dá o ponto da derrota. O `edicoes.csv` traz `pontos_empate` e `pontos_derrota`, e a pontuação fica em branco nas edições só com o campeão até 2007/08. 1999/00 tem o quadrangular numa tabela de confrontos simétrica (`CRUZ_SIMETRICA` no ler_rsssf, só a metade de cima, sem mando). O W.O. duplo de Jah Rebels x Orléans Attackers entra como não disputado (EXTRAS). As classificações escritas à mão (topo da tabela final) estão em `TOPO_PAGINA` (1970, 2002/03, 2010/11, 2011/12), e as linhas do fim (1ª fase de 1999/00, desistentes de 2000/01) em `FIM_DA_CLASSIFICACAO`. Identidades: Orléans Attackers = Attackers = FC Attackers = Attackers SM (a lista separa "Attackers" e "Orleans Attackers"; a página de 2005/06 mostra que são o mesmo); Saint-Louis Stars = ASC St. Louis Stars = St.-Louis = Saint-Louis ACSM; Junior Stars = AS Junior Stars = Junior ("formerly Junior Stars"); Juventus de Saint-Martin = Juventus; Mixte Stars = Saint-Martin Mixte Stars; FC Flamingo = Flamingo. O FC Marigot A de 2016/17 é o FC Marigot (campeão), e o FC Marigot B fica à parte. Presumidos, porque a página não diz: o Juniors de 1970 é o Junior Stars e o Concordia de 1970 é o FC Concordia. O A.R.C. (Antillian Racing Club) e o Shell, do grupo B de 1970, são do lado holandês e ficam com o país SXM. Homônimos com o lugar no nome: Panam (Saint-Martin) (desde 24/12, pelo Pan Am de Aruba), Sporting Club (Saint-Martin), Tigers (Saint-Martin) (há o Tigers FC de Cayman), Jeunesse (Saint-Martin), Dynamo (Saint-Martin), Shell (Sint Maarten). Saint-Louis Stars fica hifenizado (há o St. Louis Stars dos EUA), e Orléans Attackers difere do Attackers de Antígua e do Attackers (Anguila). O ogol tem a liga (`/competicao/liga-sao-martinho-franca/2869`), só para os escudos.
- **Bonaire (23/12, opção A, escolhida pelo Guilherme):** os 51 títulos oficiais da liga da B.V.B. (F.F.B. desde 1988) na lista da RSSSF (`bonairechamp.html`, com o vice desde 1967/68), de 1960/61 a 2024/25, e 2019/20, abandonado pela covid-19, sem campeão (a classificação é a tabela da parada): 52 edições. De 1967 a 2010 a liga está numa seção "Bonaire <temporada>" das páginas das Antilhas Holandesas (`nedantAA.html`, e também aruba67 e aruba68). Lê-se só essa seção: Curaçao, Aruba e a Kopa Antiano ficam de fora. Em 2007/08 entra só o campeonato da FFB, com a liga unificada; a Pre-Temporada e a liga da FDF, abandonada, ficam fora. De 2013 em diante vale a seção "Kampionato" das páginas `bonaireAAAA.html`, cujo rótulo não é o da temporada (bonaire2015 = 2015/16, bonaire2017 = 2016/17, ..., bonaire2023 = 2023/24, bonaire2024 = 2024/25). Ficam fora os três torneios de transição que a lista não conta (2000/01, 2002/03 e 2005/06), os anos sem liga (1964/65, 1966/67, 1973/74, 1982 e 2011), a 2025/26 (suspensa em junho de 2026, sem campeão), as copas (Kopa MCB, Kopa FFB/FFB Cup, Super Cup, Day Cup, Torneo 60 Aña) e as divisões de baixo (A-Klasse e B-Klasse). São 24 anos só com o campeão (17 deles com o vice), 4 só com as tabelas (1967/68 só com a ordem dos quatro primeiros, 1973, 1974/75 e 1999/00) e 7 com parte dos jogos (1976, 1977, 1983, 1988, 1997, 2001/02 e 2004/05). Nas edições com parte dos jogos, a classificação vem da tabela da fase final, completada pela da fase regular (`COMPLETA_COM`). Pontos: 2 por vitória até 1988, 3 de 1999/00 em diante, pelas tabelas. Identidades: Real Rincon = Real (Rincon) = SV Real; Atlétiko Tera Corá = ATC = A.T.C. = SV Atlético (Tera Kòrá); Estrellas = SV Estrellas (Nort Saliña Kunuku Bieu). O Atlétiko Flamingo (Nikiboko), clube novo em 2008, fica separado do Flamingo dos anos 60 a 80, por falta de fonte que os ligue. Homônimos com o país: Juventus, Vitesse, Uruguay, Young Boys, Independiente, Deportivo e Flamingo (Bonaire). O ogol tem a liga (/competicao/liga-bonaire/2861), só para os escudos.
- **Aruba (22/12, opção A, escolhida pelo Guilherme):** os 87 títulos da A.V.B. na lista da RSSSF (`arubachamp.html`, com o vice), de 1930/31 a 2025/26, e os abandonados 1933/34 e 2019/20 (covid), sem campeão: 89 edições. 1944 entra com o campeão desconhecido (Aruba Juniors ou Hollandia), sem classificação. São as três eras da lista: o Escudo Rodger (1930/31 a 1959), a era das Antilhas (1960 a 1985) e o campeonato depois do status aparte (1986 a 2025/26). De 1959 a 1984 a liga está numa seção "Aruba <temporada>" das páginas das Antilhas Holandesas (`nedantAA.html`, e também aruba64, aruba67, aruba68 e aruba81). Lê-se só essa seção: a Kopa Antiano, Curaçao e Bonaire ficam de fora. Também ficam fora a LIPROF de 1990 (liga dissidente, em itálico na lista), o Torneo AVB 2021 (não oficial), o futebol da refinaria de Lago, as copas, as divisões de baixo, a repescagem com os clubes da 2ª divisão (Promotion/Relegation, Silver League) e a 2026/27, em andamento. São 2 pontos por vitória até 1994 e 3 de 1998 em diante, pelas tabelas. Identidades: Racing Club Aruba = R.C.A. = RCA Solito; Deportivo Nacional = Nacional; Juventud Tanki Leendert = JTL = Tanki Leendert; Independiente Caravel = Caravel. O Independiente Porto Caravel (fusão com o FC Porto em 2018/19) fica à parte. O Arsenal que entrou no R.C.A. em 1954 fica separado do SV Arsenal de 1990-91, e o Jong San Nicolas e o FC San Nicolas ficam separados do San Nicolas Juniors. Homônimos com o país: Estrella, Deportivo Nacional, Hollandia, Trappers, Republiek, Jong Holland, Volharding, Velocitas, Atomic, Lasalle, Universal, Estudiantes, Sporting, Standard e os dois Arsenal (Aruba). Os seis primeiros dessa lista existem também em Curaçao. O ogol tem só a 2026/27, em andamento (sem escudos pelo ogol).
- **Dominica (22/12, opção A, escolhida pelo Guilherme):** os 59 títulos da lista da RSSSF (`domichamp.html`, 1958 a 2026), mais 1975, 2017/18 (furacão Maria) e 2021, abandonados sem campeão: 62 edições. 1985 é título dividido (D-07): o Kensborough United fica como campeão e o Harlem United (Harlem Bombers) como co-campeão. "Division I" até 1987 e "Premier League" depois são o mesmo campeonato. O ano da lista é o ano em que a temporada termina; aqui a temporada leva o nome da página ("2001/02" é o "2002" da lista, "2009/10" é o "2010"; 2009 e 2009/10 são temporadas diferentes; "2020" é a página "2019/20", jogada em 2020). Ficam fora os anos "unknown", 2022 ("not held", só copa), 1980 e 2010/11 (fora da lista; 2010/11 até haver 2ª fonte, D-216 A), as copas, as divisões de baixo, a Intermediate, a All-Island, as ligas comunitárias e os playoffs de acesso e rebaixamento. Pontos: 2 por vitória até 1979 e 3 de 1987 em diante.

  Identidades pelas notas da RSSSF:
  - Harlem United = Harlem Rovers = Harlem Bombers;
  - Cedar United = Thunderbirds = Domfruit Rovers;
  - Combermere SC = LIAT = Emeralds;
  - Saints SC = Heineken/Coca Cola Saints (o ACS Zebians, também de Goodwill, é outro clube);
  - Kensborough United = Antilles/RIC Kensbro (o ACS Kens, de 1976 a 1979, é outro clube: joga contra ele);
  - Bath Estate FC = Centre Bath Estate (com Madech e Labour Bath Estate);
  - Dublanc FC = Dublanc Strikers ("Strikers" de 2000 a 2002);
  - South East FC = Sagicor South East = South East Combined;
  - Portsmouth Bombers = Indian River Inn/Fone Shack/NAGICO/Northern Concrete & Steel/LA Enterprises Bombers (não é o Harlem Bombers);
  - Aicons FC = Quick Zone Icons;
  - Kubuli All Stars = St. Joseph de 2001/02 = Starrin and Sons St. Joseph = Bottlers Saint Joseph (1987-88; ligação pelo nome da vila e do patrocinador, decidida na D-215 A, com observação);
  - Pointe Michel FC com todos os patrocinadores (o DS FC, de 2025, é outro clube).

  Separados por falta de fonte que os ligue: Guinness Stars e Blue Stars; JD Rocks e Black Rocks; Superwoods United (vice de 1999) e Dublanc; 7up Crusaders; Los Santos; "Portsmouth" de 1978 e Portsmouth Bombers; a Gutter Crowns/Potters United de 1977. Homônimos com o país: Arsenal, Empire, Shamrock, Blackburns e Portsmouth (Dominica).
- **Ilhas Cayman (22/12, opção A, escolhida pelo Guilherme):** a 1ª divisão nacional da CIFA de 1970/71 a 2025/26, os 55 títulos da lista da RSSSF (`caymanchamp.html`, sem vice). 1982/83 não teve liga. Nomes por época: Soccer League até 1985/86 (1972/73 "Division 'A'"), Division One em 1987 e 1988, National League Division One até 2000/01, Foster Brothers/Foster's League de 2001/02 a 2007/08 e CIFA Premier League desde 2008/09. Os playoffs de campeonato são fases da edição (1988, 1989/90, 1999/00, 2001/02 a 2006/07). Em 1978/79, "Division One/Two" são as duas metades da própria liga depois do 1º turno ("Fase final" e "Grupo do rebaixamento"). 1987 (no lugar da 1986/87), 1988 e 2022 (no lugar da 2021/22) são de um ano só, como na lista. Pontos: 2 por vitória até 1993/94, com 1987 de 3; 3 de 1994/95 em diante; de 1997/98 a 1999/00 o empate ia aos pênaltis, com ponto a mais para quem ganhava. Ficam de fora: as copas; a 2ª divisão (Division 'B', National League Division Two e, desde 2008/09, CIFA First Division/Division One); os playoffs de acesso; as ligas de Cayman Brac, de Little Cayman e das comunidades; a CIFA Master League 2006; e a 2026/27, em andamento. Identidades pelas notas da RSSSF: Scholars International = Western Scholars (21 títulos); By-Rite Stars = Benfica (o time 'B' de 1973/74 fica à parte, como o Lions 'B'); Hadsphaltic Eagles = Royal Eagles = Eagles United; West Bay Lions = Fiat Lions = Republic Lions; McAlpine = Clan McAlpine; Cayman National Bank = CNB (com a fusão de 1997 com o West Bay United); Strikers FC = PC Strikers/PC Warriors/SR Strikers/RC Strikers (o George Town SC, fusão de 1996 com o Yobbo Rangers, fica à parte); Innkeepers = Holiday Inn Strikers = DJ Lions; Western Union FC = Money Express = WD United. Presumidos ou separados por falta de fonte: Bodden Town Nissan = Nissan United; Commodity Strikers, Cable & Wireless (1971/72) e Cable & Wireless Exiles (1978/79) à parte. Homônimos com o país: Juventus, Saprissa, Celtic, Ajax, Boca Juniors, Police, Strikers FC, Barclays, Cable & Wireless, Leeds United e Honduras (Ilhas Cayman). O ogol tem 1970/71 a 2025/26 (só para os escudos, em data/cache/ogol-cay-1/).
- **Turks e Caicos (22/12, opção A, escolhida pelo Guilherme):** os 27 títulos da lista da RSSSF (`turkscaicoschamp.html`, 1999 a 2025/26), cada um uma edição: 1999 a National Western Union FL (a primeira liga), 2000 a liga de 4 clubes, 2001 a Micro Soccer League (jogos de menos de 30 minutos; liga e mata-mata), 2002 o Men's Summer Tournament (2 grupos e mata-mata), 2002/03 a Western Union FL, 2003/04 a 2008/09 a liga (MFL League), 2009/10 e 2010/11 a MFL Super4s, 2012 a 2014/15 a WIV Provo Premier League e de 2016 em diante a Provo Premier League. 2014 e 2014/15, 2019 e 2019/20 são temporadas diferentes no mesmo ano civil, com os rótulos da lista. De 2019/20 em diante Apertura, Clausura e a final da PPL ("PPL Final") são fases de uma edição só, com um campeão; 2019/20 tem o SWA Sharks declarado campeão (Clausura abandonado pela covid-19). 2020/21 não teve campeonato. Fora as copas (President's/Turks Head/PPL Cup, CMBS, Fidelity, FA Cup), o KPMG Provo 7 Championship de 2001 e o 2026/27 (em andamento). Identidades como a contagem de títulos da lista: Academy Eagles = AFC Academy = Academy = Academy Jaguars; o Academy Eagles júnior que estreou em 2018 e jogou junto com o Jaguars até 2019/20 fica à parte, como "Academy Eagles (2018)"; Academy Falcons e AFC National são outros clubes. PWC Athletic = KPMG United; Teachers FC = Pedagogue FC (o Teachers Young Strikers é outro); Provopool FC = ProvoPool Celtic (o OHS Express, que se fundiu com ele em 2009/10, fica à parte); Trailblazers FC = Mango Reef Trailblazers. Separados por falta de fonte: Tropic All Stars, Caribbean All Stars e Provo Haitian Stars; Masters e RMC Master Hammer. Homônimo com o país: Police FC (Turks e Caicos). 3 pontos por vitória em todas as temporadas. O ogol tem 1998/99 a 2025/26 (só para os escudos, em data/cache/ogol-tca-1/).
- **Ilhas Virgens Americanas (22/12, opção A, escolhida pelo Guilherme):** as 19 edições da seção "Overall championship" da lista da RSSSF (`usamaagdchamp.html`, 1997/98 a 2025): os 18 títulos, com o vice, e a 2019/20, abandonada pela covid-19 e sem campeão. Entra só a fase nacional. Até 2016/17, em 2022/23, 2024 e 2025 é o quadrangular final entre os 2 primeiros da liga de Saint Croix e os 2 de Saint Thomas/Saint John (semifinais, 3º lugar e final; turno único em 2007/08; final em ida e volta em 2013/14). Esse torneio aparece como "Association Club Championship", "Association's Cup", "Federation Cup", "USVI Championship" e, em 2024 e 2025, "Premier League Championship", sempre com o mesmo formato. Em 2018/19 e 2019/20 foi a Premier League de verdade, com clubes das duas ilhas. A 1997/98 entra só com o campeão e o vice da lista. Ficam de fora as ligas de Saint Croix e de Saint Thomas, os anos sem disputa, os torneios que a lista diz não serem oficiais (UWS Upsetters em 2000/01 e Waitikubuli em 2002/03) e as copas. Identidades como a lista conta: United We Stand = UWS = UWS Upsetters = UWS SC. Pelas páginas: Helenites = Hellenites; Unique = Unique and Tropical = Unique Tropical; Laraza = La Raza = LRVI FC; Waitikubuli United = TSG Kairi United; Skills = Consumer Skills. Ficam separados por falta de fonte: Positive Vibes, Haitian Victory e "Positive Vibes Victory" (2016/17, talvez uma fusão), e também Haitian Stars. Homônimos com o país: Rovers e Haitian Stars (Ilhas Virgens Americanas). O ogol não tem a liga.
- **Bahamas (22/12, opção A, escolhida pelo Guilherme):** os 26 títulos nacionais da lista da RSSSF (`bahamachamp.html`, de 1991/92 a 2025/26) e 2020, abandonado sem campeão (covid-19), num total de 27 edições. De 1991/92 a 2002/03 (11 títulos) o título saía de uma final entre o campeão da New Providence Football League (Nassau) e o da Grand Bahama Football League. Nessa era a edição é só a final, como a Coupe Vincent do Haiti: o jogo em 1991/92, 1995/96, 1999/00, 2000/01 e 2002/03; nos outros anos, só o campeão. As duas ligas regionais ficam de fora. De 2008/09 em diante é a BFA Senior League, nascida da fusão das duas ligas (15 títulos e 2020). As temporadas têm o rótulo da lista: "2011" é a temporada 2010/11 (página bahama2011) e "2013" é o ano civil de 2013. Ficam de fora: as 5 temporadas sem final nacional (2001/02, 2003/04, 2005, 2005/06 e 2007), 2008 e 2021 (não houve), a Grand Bahama FL, a NPFL antiga, a liga de Abaco, as copas, as 2ªs divisões e 2026/27 (em andamento). A final de 1999/00 ("[Oct 22]") ficou em 22/10/2000, porque em outubro de 1999 a liga de 1999/2000 nem tinha começado. Identidades: Bears FC = IM Bears = Beck's Bears = Cole Albury/Mosley Burnside Bears = Tropigas. United FC = JS Johnson United = Britam United = Nick's Body Shop (a RSSSF diz "apparently"; a fonte das páginas de 1991/92 e 1992/93 é a história do United FC). Freeport RFC = Pub on the Mall Red Dogs. University of the Bahamas FC = College of the Bahamas (COB) = UB Mingoes. Lyford Cay FC (Dragons) = Westside SC-Renegades. Western Warriors SC = Western Warriors Titans. Baha Juniors FC = Baha Juniors Blue. Inter Nassau FC U-17 = Seventeen FC. Ficam como clubes separados: Lyford Cay Warriors (reserva, 2013/14), Western Warriors Gladiators, Baha Juniors Yellow, Inter Nassau BLS, IM Cubs e Future Titans FC (2020, sem fonte que o ligue ao Future Stars). Homônimos com o país: Boca FC, Future Stars e University of the West Indies (Bahamas). O ogol tem 1991/92 a 2023 (só para os escudos, em data/cache/ogol-bah-1/).
- **Ilhas Virgens Britânicas (22/12, opção A, escolhida pelo Guilherme):** a liga nacional de 2009/10 (a 1ª com clubes de Tortola e de Virgin Gorda em pé de igualdade) a 2025/26, os 16 títulos da seção "BVI Championship" da lista da RSSSF (`brmaagdchamp.html`, só o campeão). Entram os torneios de 9 por lado de 2014/15 e 2015/16 ("Marlon A. Penn Nine a Side Tournament"), que a lista põe na liga nacional com a nota "(9-a-side)"; a contagem de títulos da RSSSF (14) os deixa de fora, e o nome oficial leva "(9 por lado)". "2018" e "2021" são os rótulos da lista (a Wikipédia: 2017-18 e 2020-21); 2018/19 não foi disputado. Fora a liga de Tortola (1968-2005), a de Virgin Gorda (1996-2008), as copas, a First Division de 2014 e a 2026/27 (em andamento). As páginas são brmaagd* (não brvirg*), com o nome do ano em que a temporada acaba (brmaagd09 = 2009/10). Identidades pelas páginas: Sugar Boys = Sugar Boyz; St Lucian Stars = Lucian Stars; VG Ballstars = Ball Stars = Ballstarz; Virgin Gorda United = VG United; Panthers FC = HBA Panthers = Police Panthers; One Love United = One Love; Wolues FC fica assim mesmo, com "u"; desde 24/12, em Road Town, Tortola (o "[from Tortola]" das páginas e a Wikipédia en, contra a lista, que diz Virgin Gorda). Homônimos com o país: Lion Heart (Ilhas Virgens Britânicas), por causa do Lion Heart de Samoa Americana, e Haitian Stars (Ilhas Virgens Britânicas), por causa do das Ilhas Virgens Americanas. 2019/20: as datas da volta depois da covid (julho a dezembro de 2020) levam o ano à mão. 2021: os pênaltis da Super Six entram como empates. O ogol tem 2009/10 a 2025/26 (só para os escudos, em data/cache/ogol-vgb-1/).
- **Anguila (22/12, opção A, escolhida pelo Guilherme):** os 26 títulos da lista da RSSSF (`anguillachamp.html`, 1997/98 a 2026, sem o vice) e 2019, que a lista dá como "apparently abandoned" (a WFR dá o Kicks United como campeão, sem confirmação local): fica sem campeão, e a classificação são os 9 participantes na ordem da página, sem números (a tabela zerada fica fora). 1999/00 não foi disputada (furacão Lenny). A lista chama de "2018" e "2019" as temporadas que as páginas chamam de 2017/18 e 2018/19 (a liga foi de fevereiro a maio): aqui como a lista. 2021, abandonada pela covid-19, entra com o Roaring Lions campeão declarado (classificação = tabela da parada). O título saiu de uma final única em 2004, de uma final mata-mata em 2005/06 e do playoff em 2020 e 2022 (fase regular e playoff entram; em 2022 o vencedor da disputa do 5º lugar fica em 5º). Ficam de fora as copas (Knock-Out, President's Cup, Soccerama, Commissioner's Cup), a Digicel Champions League 2020, a AFL Champions League e a Development League 2022, a Super Four 2026 (pós-temporada: o campeão é o Attackers, 1º da tabela), o Preseason Tournament 2021 e o torneio de bairros Orlando Johnson. Pontos: 1998/99 3-2-1 (empate com gols 2, 0-0 1); 2000/01 5-3-0. Até 2011/12 quase só o campeão e o topo da tabela (topo escrito à mão em `TOPO_PAGINA` do importar). Identidades: Spartans International (campeão de 1997/98 e 2004) e ALHCS Spartans (escola Albena Lake-Hodge) são dois clubes, que jogam juntos de 1998/99 a 2008/09; "ALHCS Spartans Int'l", de 2017/18 em diante, e todo "Spartans" de 2012/13 em diante ficam como continuação do ALHCS, sem ligar ao Spartans International (a página não diz se houve fusão); Attackers = Sunset Attackers = Sunset Homes Attackers; Enforcers = Police FC; Uprising = Up Rising; Jam Boyz = "Jam Boys(?)". "Int'l" perde o apóstrofo na leitura (o leitor comum descartava o jogo). Homônimo com o país: Attackers (Anguila), porque há um Attackers em Antígua. O ogol não tem a liga (só a página do país).
- **Belize (22/12, opção A, escolhida pelo Guilherme):** a liga nacional de 1991 (a 1ª temporada semiprofissional) ao Apertura
  2026, os 53 títulos da lista da RSSSF (`belizechamp.html`, com o vice), e 2011 e 2020 Clausura, abandonados sem campeão.
  2002/03 a 2004 a BPFL (a liga dissidente, com os clubes da liga nacional; fora o torneio "A" da federação); 2021 Apertura e
  2022 Clausura o FFB Top League, que substituiu a Premier League (a RSSSF soma os títulos). De 2009 em diante o Fall/Opening
  é "AAAA Apertura" (o ano em que começa) e o Spring/Closing "AAAA Clausura", como Honduras e Nicarágua; o "2006" da BPFL
  (agosto a dezembro) é "2006/07", como a página, para não repetir o "2006" da National League. Fora a liga de Belize City
  (1919/20 a 1978/79), a Inter-District (1952 a 1979/80), o torneio "A" e o Clausura 2026/27 (em andamento). Identidades
  pelas notas da RSSSF: Verdes = Real Verdes = Hankook Verdes; Belmopan Bandits = Internacional FC = Belmopan FC; La Victoria
  Dolphins (1998/99) = San Pedro Dolphins; "Santel's" e "Nairi's" perdem o apóstrofo na leitura (o leitor comum descarta o
  mandante terminado em "'s"). Homônimos com o país: Juventus, Lazio, Southern United, Police United e Boca FC (Belize). O
  ogol tem só o Opening (escudos).
- **Montserrat (22/12, opção A, escolhida pelo Guilherme):** os 8 títulos conhecidos da lista da RSSSF (`montserratchamp.html`,
  1974 a 2016) e 1996/97 (a Carib Football League, abandonada depois da erupção do vulcão, 2 jogos, sem campeão). 2000 e 2001
  com a tabela final; 2002/03 com um jogo e o topo da tabela; o resto só com o campeão. O Police de 1974 separado do Royal
  Montserrat Police Force (como a RSSSF conta). O ogol não tem a liga.
- **Barbados (22/12, opção A, escolhida pelo Guilherme):** os 66 títulos da lista da RSSSF (`barbchamp.html`, 1937/38 a 2026)
  e 2020, abandonado sem campeão. Até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela);
  de cada página só a 1ª divisão (fora copas, divisões de baixo e o Super 8); fora a liga da Challenge Cup de antes de 1937.
  Weymouth Wales = New South Wales = Pan-Am Wales (a RSSSF); a seleção sub-21 jogou em 2001 e 2002. Homônimos com o país:
  Benfica, Paradise, Empire, Everton, Rangers, Cosmos e Carlton (Barbados).
- **Bermudas (opção A, escolhida pelo Guilherme; coleta em 22/12):** a liga unificada (Bermuda Football Union de 1963/64,
  depois Premier Division) até 2025/26, uma edição por título da lista da RSSSF (`bermchamp.html`, 62 títulos com o vice), e
  2020/21, abandonado sem campeão. 1977/78 a 1994/95 só o campeão e o vice; jogos e tabelas das páginas de 1963/64 a 1976/77
  (em parte) e de 1995/96 em diante. De cada página só a 1ª divisão (fora copas, divisões de baixo, a ISL League e a Dudley
  Eve Cup). As ligas separadas de antes de 1963 (B.F.A. 1927-1948, B.F.C. 1948-1957, B.F.L. 1936-1963) ficam para depois,
  como competições próprias (as páginas já estão em `data/coleta/ber-1/rsssf/`). Identidades pela lista (PHC Zebras =
  Pembroke Hamilton Club; Somerset Trojans = Somerset Cricket Club; North Village = Red Devils = Rams). Homônimo com o país:
  Vasco da Gama (Bermudas).
- **Granada (16/12, opção A, escolhida pelo Guilherme):** os 30 títulos da lista da RSSSF (`grenadachamp.html`, 1962 a 2025) e
  as 5 edições sem campeão que têm página (2004, 2009 e 2010 abandonadas, 2016 sem final, 2019/20 abandonada depois de um
  jogo). Até 1997 quase só o campeão (1986 com a tabela, 2 pontos por vitória; 1998 com a final). De cada página só a 1ª
  divisão; fora as copas, as divisões de baixo, as ligas regionais, a GFA Club Championship de 2020 e 2026 (em andamento).
  Nomes sem o patrocinador; SAFL = St. Andrew's Football League (o campeão de 1999 da lista). 2021/22: vale a tabela de depois
  da punição ao Chantimelle. Homônimos com o país: Boca Juniors, Police, Shamrock, Honved e Hard Rock (Granada; os dois
  últimos desde 24/12).
- **São Vicente e Granadinas (16/12, opção A, escolhida pelo Guilherme):** os 17 títulos do campeonato nacional de clubes da
  lista da RSSSF (`stvinchamp.html`, "National Club Championship", 1961 a 2026) e os campeonatos de 2007/08 e 2020/21,
  abandonados sem campeão; 1961, 2012 e 2014/15 só com o campeão. De cada página só o campeonato nacional (Premier Division;
  1998/99 o "Hairoun Club Championship"; 2003/04 a "System 3 National League", só com os jogos do System 3). Os campeonatos
  regionais da lista, a 1ª e a 2ª divisões e as copas ficam de fora. 2005/06: o 1º turno pela grade de resultados (EXTRAS de
  `explicacoes.py`). Nomes sem o patrocinador; BESCO Pastures = Pastures United; a seleção sub-20 ("SVG Under-20") jogou.
  Homônimo com o país: Hotspurs (São Vicente).
- **Antígua e Barbuda (16/12, opção A, escolhida pelo Guilherme):** os 52 títulos da lista da RSSSF (`antigchamp.html`,
  1961 a 2025/26) e o campeonato de 2019/20, abandonado sem campeão. Até 1996/97 só o campeão (1974/75 com a tabela final da
  página, 2 pontos por vitória); de 1997/98 em diante a Premier Division de cada página (copas, 2ª e 3ª divisões, ligas
  regionais e repescagens fora). Fora 1968 ("not awarded", sem dados) e 2026/27 (em andamento). Identidades como a RSSSF:
  Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 separado do Liberta Black Hawks (fundado
  em 1991); Goldsmitty = Smitty = Celtics, um clube só, "Smitty" (D-137, 23/12); Villa Lions = Aston Villa (D-138, com
  o de 1974/75 junto e a dúvida na observação). Homônimos com o país: Aston Villa, Police e West Ham (Antígua).
- **Santa Lúcia (16/12, opção A, escolhida pelo Guilherme):** os 25 títulos da lista da RSSSF (`stluciachamp.html`,
  1997 a 2023; 2014 não houve) e o campeonato de 2020, abandonado sem campeão. De cada página só o campeonato nacional de
  clubes (Premier League, Gold Division, Gold Cup, National Football Championship, SLFA First Division; 2005/06 a "Fruta and
  Wibdeco Football Competition"; 2015 a President's Cup, o título da lista); 1998, 2004/05, 2007/08, 2008 e 2009 só com o
  campeão. Fora os campeões de 1980 a 1988 (a lista não sabe se eram nacionais) e a Semi-Professional League de 2024 em
  diante (seleções dos distritos). Em 2000, 2003/04 e 2005/06 o empate com gols vale 2 pontos e o 0-0 vale 1. Edições com
  parte dos jogos e o mata-mata na página (1997, 2000, 2001, 2005/06, 2006/07, 2010): a classificação vai pela fase
  alcançada. Homônimos com o país: Northern United, Police e Juventus (Santa Lúcia).
- **Porto Rico (16/12, opção A, escolhida pelo Guilherme):** a linha oficial da lista da RSSSF (`p-ricochamp.html`), uma
  edição por título: Torneo Nacional Superior de 1911 a 2001/02 (até 1997/98 só o campeão; os resultados de 1911-1949 são de
  status incerto e não entram; 1963 com Apertura e Clausura), Campeonato Nacional de 2005 a 2007 (a LMFN de 2006 e 2007 é o
  campeonato da federação), PRSL e Liga Nacional de 2008 a 2016 (2010 só o campeão) e Liga Puerto Rico de 2018/19 ao
  Apertura 2026 (os títulos da lista: temporada e, de 2022 em diante, Apertura e Clausura). Fora: a Liga Mayor de Fútbol
  dissidente (1997-2005) e a Copa Excelencia 2017. 2 pontos por vitória até 1999/00. Identidades pelas tabelas: Atléticos
  Fraigcomar = Fraigcomar (separado dos Atléticos de Río Piedras), dois Leones (Ponce e Maunabo); Roosevelt, Guayama e Don
  Bosco dos títulos antigos = os de mesmo nome depois; homônimos com o país: River Plate Ponce, Sevilla FC, Don Bosco,
  España FC e Deportivo Español (Porto Rico).
- **Grupo falso nos jogos (16/12, ok do Guilherme para consertar):** o `tabelas_texto` dos leitores (vindo do `hon-1`)
  tomava o subtítulo da tabela ("Final Table:", "Table:", "Aggregate Table:") e linhas de nota ("[date?]", "for the
  Mid-Season Final.") como nome de grupo, e os jogos herdavam esse "grupo" quando a fase tinha duas tabelas. Consertado nas
  12 ligas que usam esse leitor (crc, hon, gua, slv, pan, jam, cuw, tri, nca, dom, guy, skn): só a coluna `grupo` de
  `partidas.csv` e `tabelas_publicadas.csv` mudou (cerca de 6.200 jogos); classificação, conferência e relatórios iguais.
  Ficaram só os grupos de verdade (A/B/C da Guatemala e de El Salvador, zonas, circuitos).
- **São Cristóvão e Névis (16/12, opção A, escolhida pelo Guilherme):** os 50 títulos da lista de São Cristóvão da RSSSF
  (`stkittschamp.html`), uma edição por título: 1951/52 a 1998 quase só o campeão (1976 com a tabela; os anos "unknown" sem
  edição); 1999 a 2025/26 com a página da temporada (fase de liga, fase final e a final em dois ou três jogos); 2008/09 só a
  Super League 2009 (a Premier League foi anulada); 2018/19 (abandonada) e 2020/21 sem edição. A liga regional de Névis
  fica de fora. 2 pontos por vitória até 2000/01. Identidades pelas tabelas: Superstars = Village Superstars, Cayon FC =
  Cayon Rockets (nunca os dois no mesmo ano), Strikers / Trinity Strikers = St. Thomas Trinity Strikers; SPD United =
  Saddlers United (D-210 A, 24/12); separados sem fonte Old Road United e United Old Road Jets, e o Saddlers FC de 2000/01
  do Saddlers United. Homônimos com o país:
  Rovers FC, Manchester United, Blackpool, Santos, Benfica e Chelsea (São Cristóvão e Névis). Na leitura: o "grupo" Final Table dos
  jogos (vinha do `hon-1`) sai.
- **Guiana (16/12, opção A, escolhida pelo Guilherme):** os 22 títulos do "National Championship" da lista da RSSSF
  (`guyanachamp.html`), uma edição por título: Champions of Champions (1977/78, 1990, 1991/92, 1992), Carib League (1994/95
  a 1997; 1996 e 1997 só com o campeão, porque as páginas são da liga das seleções regionais), NBIC (1998 = o torneio de
  1998/99), NFL / Super League / Premier League (2000/01 a 2013/14, sem os classificatórios) e Elite League (2015/16 a 2025;
  2015/16 com o Genesis e o Finale como fases e o Championship Playoff; 2016/17 só a fase de liga; sem os playoffs de
  acesso). As ligas regionais ficam de fora. Identidades pelas tabelas: Conquerors = Fruta Conquerors, GDF = Guyana Defence
  Force, Police = Guyana Police Force, Bakewell Topp XX = Topp XX; Pouderoyen = Seawall United (D-99, 23/12); dois Beacons
  ("Beacons (Bartica)" e Beacon FC de Georgetown, o "YSM Beacons" até 1992: D-100, 23/12). Homônimos com o país: Arsenal, Botafogo, Santos e Western Tigers (Guiana).
- **República Dominicana (16/12, opção A, escolhida pelo Guilherme):** uma edição por título da lista de campeões da
  RSSSF (`domrepchamp.html`): o Campeonato Nacional de 1970 a 2000/01 (só o campeão; os anos "not known" e o "no
  competition" de 1996 sem edição), a Liga Mayor de 2001/02 a 2014, o Campeonato Nacional de 2005 e 2006 (o mais alto nos
  anos sem Liga Mayor; os de 2001/02 a 2003/04 eram o 2º nível e ficam de fora) e a LDF de 2015 a 2025/26 (2019: Apertura e
  Clausura como fases, decide a Gran Final). Identidades: Don Bosco (Moca) = Moca FC (a nota da RSSSF: 13 títulos do Moca
  até 2015 = 9 do Moca FC + 4 do Don Bosco); Don Bosco (Jarabacoa) = SDB Jarabacoa = Jarabacoa FC (a Wikipédia tem um
  artigo só; o ogol o chama de "Don Bosco" desde 2023); Romana FC = Delfines del Este; CD/Deportivo/Atlético Pantoja e
  Barcelona FC/Atlético Barcelona/Barcelona Atlético (a RSSSF conta juntos); separados San Cristóbal FC e Atlético San
  Cristóbal (2015), Domingo Savio e Atlético Vega Real (2014), Puerto Plata e Atlántico FC, Baninter e Jarabacoa FC. Homônimos
  com o país: Sporting, Santos, San Cristóbal FC e Atlético San Cristóbal (os dois últimos são nomes de clubes da Venezuela).
- **Nicarágua (15/12, opção A do escopo de 02/12, escolhida pelo Guilherme):** a lista de campeões da RSSSF inteira
  (`nicachamp.html`, 95 títulos), uma edição por título: 1933 a 1984 só com o campeão (os anos "not played" sem edição);
  1985 a 2002/03 um campeão por ano; Apertura e Clausura em 2003/04 e 2004/05 (dois títulos, como a lista); de 2005/06 a
  2016/17 um título por temporada (Apertura e Clausura como fases; decide a final entre os campeões, ou ganha quem venceu os
  dois); Apertura e Clausura de 2017/18 ao Apertura 2026 (este em 23/12). Identidades pela lista de fundações da RSSSF (`nicafound.html`):
  MINT = Walter Ferretti, Municipal Jalapa = ART Jalapa, Export Sébaco = Club Sport Sébaco, San Francisco FC = Masachapa FC
  (San Francisco Masachapa, 2009), Indígenas de Matagalpa = Matagalpa FC; separados Deportivo Jalapa (1995-2008) e ART
  Jalapa (2011), Deportivo Masachapa (1982) e San Francisco Masachapa.
- **Guatemala (24/11, mesmo critério de Honduras, com o ok do Guilherme para seguir):** só o Campeonato de Liga (Liga
  Nacional), de 1942/43 em diante, como a contagem oficial (Municipal 33, Comunicaciones 32 títulos até o Clausura 2026). A
  Liga Capitalina / Liga Mayor (1919-1941, liga da capital) e os torneios nacionais da época (Campeonato Nacional 1919-1923,
  Campeonato de la República 1931-1941) ficam fora; a RSSSF os lista à parte (`guatchamp.html`).
