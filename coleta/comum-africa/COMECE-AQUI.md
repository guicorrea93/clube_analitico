# Coleta África — comece aqui

Para o agente de coleta da África (países da CAF) que for continuar este trabalho. Leia antes:
1. `docs/COMECE-AQUI.md` (mapa do projeto);
2. `docs/agente-coleta-COMECE-AQUI.md` (método e formato do pacote);
3. `docs/agentes-internacionais-COMECE-AQUI.md` (o que muda fora do Brasil; regras da casa na seção 10);
4. `coleta/comum-sulamerica/COMECE-AQUI.md` e `coleta/ven-1/` (o exemplo de onde esta pasta foi copiada).

Este arquivo diz o que já foi feito, como e de onde continuar.

Última atualização: 26/12/2026 (fase 1 concluída; parecer da revisão de 26/12; pendências de fonte por lotes).

## 1. Regras da casa (combinadas com o Guilherme)

**O plano único de coleta (`docs/coleta/plano-de-coleta.md`, 25/11/2026) vale acima de tudo o que estiver diferente
aqui:** ordem das fases e dos países, fontes, formato do pacote, nomes, entrega e git. Pontos dele que mudam o que se
fazia nesta pasta:
- **campeão e vice batem em duas fontes** (a lista da RSSSF e a Wikipédia, ou o site da liga); a divergência vai no
  relatório;
- **decidido fora de campo:** `resultado_especial` "awd", com o placar oficial nos gols (vazios na "derrota para os
  dois") e o de campo na observação; "wo" fica para quem não compareceu;
- **nome repetido:** primeiro a cidade; só sem cidade que resolva, o país entre parênteses. Nunca "de <país>";
- **recado:** item 2 = "Commit: o deste recado (`<mensagem do commit>`)"; o hash vai só na mensagem ao Guilherme;
  **nunca um commit só para anotar o hash**;
- **o ok do Guilherme vale para o commit e o push juntos**; antes do push, conferir `git log origin/main..HEAD`;
- o agente 1 carrega e publica em lotes: não esperar por ele para seguir.

- **Uma competição por vez.** Antes de cada liga, mande ao Guilherme, em poucas linhas, as decisões de escopo (era
  colonial, ligas paralelas, temporadas canceladas). Ao fim de cada uma:
  - resumo curto;
  - pedido de ok para o commit e o push;
  - **recado de fim de coleta**: seção "Recado de fim de coleta — <slug> — <data>" no fim de
    `docs/coleta/pedidos-africa.md`, com os 8 itens da seção 10 do guia internacional, e o mesmo texto ao Guilherme num
    bloco de código. Liste os **países novos** (o agente 1 baixa as bandeiras).
- **Mexa só nas suas pastas:**
  - `coleta/<slug>/` e `coleta/comum-africa/`;
  - `data/coleta/<slug>/`, `data/cache/*-africa*/` e `data/cache/ogol-<slug>/`;
  - `docs/coleta/<slug>.md` e `docs/coleta/pedidos-africa.md`.
- **Banco só para leitura:** `sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)`. O teste de carga usa uma cópia.
- **Git:** nunca `git add -A` nem `git add .`; confira que `git diff --cached` está vazio antes do `git add`; commit e
  push juntos, só com o ok explícito do Guilherme (veja acima); não troque de ramo. A mensagem termina com
  `Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>`.
- **Logs e conferências vão para o scratchpad**, nunca soltos no repositório.
- **Fale com ele em português, curto e por partes.**

## 2. Regras de escopo da África (recado do agente 1, 23/11)

- **Fontes fracas e temporadas incompletas:** entra o que houver. Edição só com o campeão, ou só com a tabela, é aceita;
  edição com parte dos jogos leva `formato` começando por "jogos incompletos ..." (o painel avisa).
- **Temporada cancelada ou anulada** (Egito 2011/12, por exemplo): entra como edição **sem campeão**, com o motivo na
  observação.
- **Fontes:** a RSSSF é a base; o ogol cobre bem o Norte da África e a África do Sul nas últimas décadas.
- **Nomes árabes** (combinado com o agente da Ásia):
  - sempre com hífen ("Al-Ahly");
  - fica com o nome puro o clube mais conhecido no Brasil: Al-Ahly (Egito), Al-Hilal, Al-Ittihad, Al-Nassr e Al-Shabab
    (Arábia Saudita);
  - os outros levam a cidade: "Al-Hilal de Omdurman", "Al-Ittihad de Alexandria", "Al-Ittihad de Trípoli".
- **Lusófonos:** confira o banco antes de batizar ("Benfica" e "Sporting" já são de Portugal); use "Petro de Luanda",
  "1º de Agosto", "Benfica de Luanda".
- **Nome único no mundo:** confira na tabela `clube` do banco e nos `data/coleta/*/pacote/clubes.csv` (inclusive os do
  agente da Ásia, que trabalha ao mesmo tempo) antes de batizar.

## 3. Ordem e estado

**Ordem (plano único de coleta, `docs/coleta/plano-de-coleta.md`, seção 1.1; vale acima da ordem antiga):** ranking de
federações da CAF para as competições de clubes, o de 5 anos que distribui as vagas da Champions da CAF. Foto de
25/11/2026, fixa (não muda depois):
- a tabela em vigor é a da temporada 2026–27 (resultados de 2021–22 a 2025–26): artigo "CAF 5-year ranking" da Wikipédia
  em inglês, seção "Association ranking for the 2026–27 CAF club season", revisão 1384297260
  (https://en.wikipedia.org/w/index.php?title=CAF_5-year_ranking&oldid=1384297260);
- só 27 federações pontuaram. Empates e as 27 com 0 ponto (Burkina Faso inclusive) vão pelo ranking da FIFA masculino
  de 18/11/2026 (https://globalfootballrankings.com/rankings/fifa-world-ranking/men, lido em 25/11/2026);
- o que já está pronto fica pronto; segue-se do primeiro país que falta. Fases (plano, seção 1): 1 = 1ª divisão de
  todas as 54; 2 = copas nacionais; 3 = 2ªs divisões; 4 = o resto. Só se passa de fase com a região inteira feita.

| Ordem | CAF 2026–27 | FIFA (desempate) | País | Slug | Fase 1 |
|---|---|---|---|---|---|
| 1 | 1 |  | Egito (EGY) | `egy-1` | pronto |
| 2 | 2 |  | Marrocos (MAR) | `mar-1` | pronto |
| 3 | 3 |  | Argélia (ALG) | `alg-1` | pronto |
| 4 | 4 |  | África do Sul (RSA) | `rsa-1` | pronto |
| 5 | 5 |  | Tanzânia (TAN) | `tan-1` | pronto |
| 6 | 6 |  | Tunísia (TUN) | `tun-1` | pronto |
| 7 | 7 |  | Angola (ANG) | `ang-1` | pronto |
| 8 | 8 |  | RD Congo (COD) | `cod-1` | pronto |
| 9 | 9 |  | Sudão (SDN) | `sdn-1` | pronto |
| 10 | 10 |  | Mali (MLI) | `mli-1` | pronto |
| 11 | 11 |  | Costa do Marfim (CIV) | `civ-1` | pronto |
| 12 | 12 |  | Nigéria (NGA) | `nga-1` | pronto |
| 13 | 13 |  | Líbia (LBY) | `lby-1` | pronto |
| 14 | 14 |  | Congo (CGO) | `cgo-1` | pronto |
| 15 | 15 |  | Zâmbia (ZAM) | `zam-1` | pronto |
| 16 | 16 |  | Gana (GHA) | `gha-1` | pronto |
| 17 | 17 |  | Guiné (GUI) | `gui-1` | pronto |
| 18 | 18 | 118 | Mauritânia (MTN) | `mtn-1` | pronto |
| 19 | 18 | 139 | Botsuana (BOT) | `bot-1` | pronto |
| 20 | 20 |  | Senegal (SEN) | `sen-1` | pronto |
| 21 | 21 | 42 | Camarões (CMR) | `cmr-1` | pronto |
| 22 | 21 | 115 | Quênia (KEN) | `ken-1` | pronto |
| 23 | 23 | 89 | Uganda (UGA) | `uga-1` | pronto |
| 24 | 23 | 98 | Moçambique (MOZ) | `moz-1` | pronto |
| 25 | 23 | 113 | Togo (TOG) | `tog-1` | pronto |
| 26 | 26 | 114 | Níger (NIG) | `nig-1` | pronto |
| 27 | 26 | 166 | Essuatíni (SWZ) | `swz-1` | pronto |
| 28 | — | 59 | Burkina Faso (BFA) | `bfa-1` | pronto |
| 29 | — | 71 | Cabo Verde (CPV) | `cpv-1` | pronto |
| 30 | — | 85 | Benin (BEN) | `ben-1` | pronto |
| 31 | — | 87 | Gabão (GAB) | `gab-1` | pronto |
| 32 | — | 105 | Comores (COM) | `com-1` | pronto |
| 33 | — | 107 | Gâmbia (GAM) | `gam-1` | pronto |
| 34 | — | 108 | Guiné Equatorial (EQG) | `eqg-1` | pronto |
| 35 | — | 109 | Madagascar (MAD) | `mad-1` | pronto |
| 36 | — | 120 | Guiné-Bissau (GNB) | `gnb-1` | pronto |
| 37 | — | 125 | Ruanda (RWA) | `rwa-1` | pronto |
| 38 | — | 126 | Zimbábue (ZIM) | `zim-1` | pronto |
| 39 | — | 129 | Namíbia (NAM) | `nam-1` | pronto |
| 40 | — | 130 | Malawi (MWI) | `mwi-1` | pronto |
| 41 | — | 131 | Serra Leoa (SLE) | `sle-1` | pronto |
| 42 | — | 138 | Burundi (BDI) | `bdi-1` | pronto |
| 43 | — | 143 | Libéria (LBR) | `lbr-1` | pronto |
| 44 | — | 144 | Etiópia (ETH) | `eth-1` | pronto |
| 45 | — | 147 | Lesoto (LES) | `les-1` | pronto |
| 46 | — | 150 | República Centro-Africana (CTA) | `cta-1` | pronto |
| 47 | — | 170 | Sudão do Sul (SSD) | `ssd-1` | pronto |
| 48 | — | 179 | Maurício (MRI) | `mri-1` | pronto |
| 49 | — | 180 | Chade (CHA) | `cha-1` | pronto |
| 50 | — | 186 | Eritreia (ERI) | `eri-1` | pronto |
| 51 | — | 194 | São Tomé e Príncipe (STP) | `stp-1` | pronto |
| 52 | — | 195 | Djibuti (DJI) | `dji-1` | pronto |
| 53 | — | 199 | Somália (SOM) | `som-1` | pronto |
| 54 | — | 205 | Seicheles (SEY) | `sey-1` | pronto |

| Competição | Edições | Jogos | Clubes | Commit do pacote | No banco |
|---|---|---|---|---|---|
| `egy-1` Egípcio | 73 (1948/49–2025/26) | 11.574 | 74 | 06635c8 (23/11, no GitHub) | sim |
| `mar-1` Marroquino | 110 (1915/16–2025/26) | 11.736 | 100 | 820bf5f (no GitHub) | sim |
| `tun-1` Tunisiano | 109 (1907–2025/26) | 8.092 | 74 | 786998d (no GitHub) | sim |
| `alg-1` Argelino | 64 (1962/63–2025/26) | 15.210 | 81 | b09bbaa (no GitHub) | sim |
| `rsa-1` Sul-Africano | 55 (1971–2025/26) | 8.108 | 89 | b755594 (no GitHub) | sim |
| `nga-1` Nigeriano | 55 (1972–2025/26) | 8.906 | 82 | bc5287a6 (no GitHub) | sim |
| `gha-1` Ganês | 65 (1958–2025/26) | 6.069 | 137 | cd02564c (no GitHub) | sim |
| `cmr-1` Camaronês | 66 (1961–2026) | 6.804 | 85 | e7f2bfa8 (no GitHub) | sim |
| `tan-1` Tanzaniano | 62 (1965–2025/26) | 5.929 | 82 | a22036fc (no GitHub) | sim |
| `ang-1` Angolano | 48 (1979–2025/26) | 6.488 | 93 | ad9ddacc (no GitHub) | sim |
| `cod-1` Campeonato da RD Congo | 63 (1964–2025/26) | 4.451 | 126 | ce3dedc8 (no GitHub) | sim |
| `sdn-1` Sudanês | 61 (1962–2026) | 4.497 | 53 | c5fe5c56 (no GitHub) | não |
| `mli-1` Maliano | 56 (1966–2025/26) | 4.554 | 52 | "Coleta Mali (mli-1)..." (02/12; teste OK) | não |
| `civ-1` Marfinense | 67 (1960–2025/26) | 5.007 | 58 | "Coleta Costa do Marfim (civ-1)..." (15/12; teste OK) | sim (16/12) |
| `lby-1` Líbio | 54 (1963/64–2025/26) | 5.859 | 76 | "Coleta Líbia (lby-1)..." (16/12; teste OK) | sim (16/12) |
| `cgo-1` Congolês | 53 (1961–2025) | 3.290 | 93 | "Coleta Congo (cgo-1)..." (16/12; teste OK) | sim (16/12) |
| `zam-1` Zambiano | 65 (1962–2025/26) | 7.523 | 72 | "Coleta Zâmbia (zam-1)..." (16/12; teste OK) | sim (16/12) |
| `gui-1` Guineense | 55 (1965–2025/26) | 3.271 | 40 | "Coleta Guiné (gui-1)..." (16/12; teste OK) | sim (16/12) |
| `mtn-1` Mauritano | 47 (1976–2025/26) | 3.794 | 57 | "Coleta Mauritânia (mtn-1)..." (16/12; teste OK) | sim (16/12) |
| `bot-1` Botsuanês | 51 (1967–2025/26) | 5.568 | 51 | "Coleta Botswana (bot-1)..." (16/12; teste OK) | sim (16/12) |
| `sen-1` Senegalês | 64 (1959/60–2025/26) | 6.232 | 62 | "Coleta Senegal (sen-1)..." (16/12; teste OK) | sim (16/12) |
| `ken-1` Queniano | 65 (1961–2025/26) | 8.789 | 131 | "Coleta Quênia (ken-1)..." (22/12; teste OK) | sim (22/12) |
| `uga-1` Ugandense | 59 (1968/69–2025/26) | 5.990 | 137 | "Coleta Uganda (uga-1)..." (22/12; teste OK) | sim (22/12) |
| `moz-1` Moçambicano | 49 (1976–2026) | 5.164 | 89 | "Coleta Moçambique (moz-1)..." (22/12; teste OK) | sim (22/12) |
| `tog-1` Togolês | 56 (1961–2025/26) | 3.593 | 41 | "Coleta Togo (tog-1)..." (23/12; teste OK) | sim (23/12) |
| `nig-1` Nigerino | 56 (1966–2025/26) | 3.808 | 46 | "Coleta Níger (nig-1)..." (23/12; teste OK) | sim (23/12) |
| `swz-1` Essuatiniano | 51 (1971–2025/26) | 4.322 | 58 | "Coleta Essuatíni (swz-1)..." (23/12; teste OK) | sim (23/12) |
| `bfa-1` Burquinense | 64 (1960/61–2025/26) | 5.502 | 48 | "Coleta Burkina Faso (bfa-1)..." (23/12; teste OK) | sim (23/12) |
| `cpv-1` Cabo-Verdiano | 45 (1976–2026) | 989 | 68 | "Coleta Cabo Verde (cpv-1)..." (23/12; teste OK) | sim (23/12) |
| `ben-1` Beninense | 49 (1969–2025/26) | 5.708 | 61 | "Coleta Benin (ben-1)..." (23/12; teste OK) | sim (23/12) |
| `gab-1` Gabonês | 47 (1977/78–2026) | 3.588 | 67 | "Coleta Gabão (gab-1)..." (23/12; teste OK) | sim (23/12) |
| `com-1` Comorense | 34 (1979/80–2025/26) | 89 | 24 | "Coleta Comores (com-1)..." (23/12; teste OK) | sim (23/12) |
| `gam-1` Gambiano | 60 (1965/66–2025/26) | 3.604 | 43 | "Coleta Gâmbia (gam-1)..." (23/12; teste OK) | sim (23/12) |
| `eqg-1` Equato-Guineense | 44 (1979–2026) | 1.529 | 74 | "Coleta Guiné Equatorial (eqg-1)..." (23/12; teste OK) | sim (23/12) |
| `mad-1` Malgaxe | 62 (1960–2025/26) | 2.119 | 228 | "Coleta Madagascar (mad-1)..." (23/12; teste OK) | sim (23/12) |
| `gnb-1` Bissau-Guineense | 50 (1974/75–2025/26) | 6.471 | 41 | "Coleta Guiné-Bissau (gnb-1)..." (23/12; teste OK) | sim (23/12) |
| `rwa-1` Ruandês | 47 (1969–2025/26) | 4.239 | 46 | "Coleta Ruanda (rwa-1)..." (23/12; teste OK) | sim (23/12) |
| `zim-1` Zimbabuense | 62 (1962–2026) | 6.611 | 114 | "Coleta Zimbábue (zim-1)..." (23/12; teste OK) | sim (23/12) |
| `nam-1` Namibiano | 36 (1985–2025/26) | 4.174 | 54 | "Coleta Namíbia (nam-1)..." (23/12; teste OK) | sim (23/12) |
| `mwi-1` Malauiano | 42 (1983–2025) | 4.898 | 65 | "Coleta Malawi (mwi-1)..." (23/12; teste OK) | sim (23/12) |
| `sle-1` Serra-Leonês | 38 (1980–2025/26) | 2.384 | 43 | "Coleta Serra Leoa (sle-1)..." (23/12; teste OK) | sim (23/12) |
| `bdi-1` Burundiano | 62 (1963–2025/26) | 3.762 | 65 | "Coleta Burundi (bdi-1)..." (23/12; teste OK) | sim (23/12) |
| `lbr-1` Liberiano | 55 (1963–2025/26) | 2.296 | 75 | "Coleta Libéria (lbr-1)..." (23/12; teste OK) | sim (23/12) |
| `eth-1` Etíope | 80 (1944–2025/26) | 5.175 | 75 | "Coleta Etiópia (eth-1)..." (23/12; teste OK) | sim (23/12) |
| `les-1` Lesotiano | 56 (1970–2025/26) | 3.667 | 55 | "Coleta Lesoto (les-1)..." (23/12; teste OK) | sim (23/12) |
| `cta-1` Centro-Africano | 52 (1968–2024/25) | 1.041 | 37 | "Coleta República Centro-Africana (cta-1)..." (24/12; teste OK) | sim (24/12) |
| `ssd-1` Sul-Sudanês | 10 (2013–2025/26) | 493 | 49 | "Coleta Sudão do Sul (ssd-1)..." (24/12; teste OK) | sim (24/12) |
| `mri-1` Mauriciano | 82 (1935–2025/26) | 2.767 | 51 | "Coleta Maurício (mri-1)..." (24/12; teste OK) | sim (24/12) |
| `cha-1` Chadiano | 34 (1961/62–2025/26) | 393 | 54 | "Coleta Chade (cha-1)..." (24/12; teste OK) | sim (24/12) |
| `eri-1` Eritreu | 25 (1994/95–2025/26) | 338 | 46 | "Coleta Eritreia (eri-1)..." (24/12; teste OK) | sim (24/12) |
| `stp-1` Santomense | 40 (1975/76–2026) | 41 | 17 | "Coleta São Tomé e Príncipe (stp-1)..." (24/12; teste OK) | sim (24/12) |
| `dji-1` Djibutiano | 36 (1987–2025/26) | 1.421 | 48 | "Coleta Djibuti (dji-1)..." (24/12; teste OK) | sim (24/12) |
| `som-1` Somali | 48 (1967–2025/26) | 1.313 | 33 | "Coleta Somália (som-1)..." (24/12; teste OK) | sim (24/12) |
| `sey-1` Seichelense | 46 (1979–2025/26) | 2.708 | 44 | pronto em 24/12, sem commit (teste de carga OK) | não |

Os números de gols, conferência e cobertura estão em `documentacao/README.md`.

**De onde continuar:**
1. `mar-1`: commit 820bf5f; push só quando o Guilherme pedir; esperar o agente 1 carregar (recado no fim de `docs/coleta/pedidos-africa.md`).
2. `tun-1`: commit 786998d (com o `edicoes.csv` do mar-1: pontos por empate e derrota); push só quando o Guilherme
   pedir; esperar o agente 1 carregar (recado no fim de `docs/coleta/pedidos-africa.md`).
3. `alg-1`: commit b09bbaa; push só quando o Guilherme pedir; esperar o agente 1 carregar (recado no fim de
   `docs/coleta/pedidos-africa.md`).
4. `rsa-1`: commit b755594; push só quando o Guilherme pedir; esperar o agente 1 carregar (recado no fim de
   `docs/coleta/pedidos-africa.md`).
5. `nga-1`: commit bc5287a6, no GitHub (24/11); esperar o agente 1 carregar (recado no fim de
   `docs/coleta/pedidos-africa.md`).
6. `gha-1`: commit cd02564c, no GitHub e no painel (25/11). As sete ligas (egy, mar, tun, alg, rsa, nga, gha) estão
   na lista LIBERADAS do painel (`gerar_dashboard_v2.py`).
7. `cmr-1`: commit e7f2bfa8, no GitHub, no banco e no painel (25/11). As oito ligas estão na LIBERADAS.
8. `tan-1`: commit a22036fc, no GitHub e no banco (25/11).
9. `ang-1`: commit ad9ddacc, no GitHub e no banco (25/11); a Wikipédia entrou em 02/12 (vai com o commit do cod-1).
10. `cod-1`: commit ce3dedc8, no GitHub, no banco e no painel (02/12).
11. `sdn-1`: commit c5fe5c56, no GitHub (02/12). O título de 2026 depende do CAS (pendência no `documentar.py`).
12. `mli-1`: pacote pronto (02/12; teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); commit e push
    com o ok do Guilherme.
13. **Plano da revisão de 03/12 concluído (10/12)** (`docs/revisao/plano-coleta-africa.md`): blocos "Antes da
    próxima coleta" e "Errado no ar" em 09/12; liga a liga, Marrocos, Argélia, Egito e Tunísia em 09/12 e África do Sul,
    Camarões, RD Congo, Angola, Sudão, Mali e Tanzânia em 10/12 (registro de cada bloco no fim de
    `docs/coleta/pedidos-africa.md`). Sudão 2026: conferir de tempos em tempos se o CAS decidiu (D-28).
    Reconferência da revisão (10/12, `docs/revisao/reconferencia-2026-12-10.md`): os 3 consertos de antes de voltar a
    coletar (datas, autores, regressões) feitos em 11/12; o resto ("junto com a próxima liga") vai com a `civ-1`
    (RC5-084, RC5-083 + TAN1-001 + RSA1-009, RC5-077, 076, 078, 082, 086, EGY1-008 e NGA1-003 feitos em 15/12; COD1-009 fechado pelo Guilherme em 16/12 (artilheiros só onde duas fontes se conferem); CMR1-004 espera 3ª fonte; os outros ids, registro no fim de `docs/coleta/pedidos-africa.md`).
13a. `civ-1` (Costa do Marfim): escopo aprovado pelo Guilherme em 15/12 (1960 a 2025/26, 67 edições, a lista da RSSSF =
    Wikipédia; fora 1956 e 1958, da era colonial). Pacote pronto em 15/12 (teste de carga OK; recado no fim de
    `docs/coleta/pedidos-africa.md`); no GitHub (b92c5b59).
13b. `lby-1` (Líbia): escopo aprovado pelo Guilherme em 16/12 (1963/64 a 2025/26, 54 edições: 51 campeões e 3 não
    terminadas; 1978/79 sem campeão, com a nota do Darnes por votação da LFF). Pacote pronto em 16/12 (teste de carga
    OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (cc1fde25).
13c. `cgo-1` (Congo-Brazzaville): escopo aprovado pelo Guilherme em 16/12 (1961 a 2025, 53 edições: 49 campeões e 4
    sem campeão, 1994, 2014, 2015 e o "ad hoc tournament" de 2025). Pacote pronto em 16/12 (teste de carga OK; recado
    no fim de `docs/coleta/pedidos-africa.md`); no GitHub (d85d18d2).
13d. `zam-1` (Zâmbia): escopo aprovado pelo Guilherme em 16/12 (1962 a 2025/26, 65 edições, todas com campeão; a lista
    da RSSSF = Wikipédia). Pacote pronto em 16/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`);
    no GitHub (882db7c4).
13e. `gui-1` (Guiné): escopo aprovado pelo Guilherme em 16/12 (1965 a 2025/26, 55 edições: 54 campeões da lista da
    RSSSF e 1997 cancelado; a RSSSF vale onde a Wikipédia diverge; 2004 com o Fello Star). Pacote pronto em 16/12 (teste
    de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (529901ab).
13f. `mtn-1` (Mauritânia): escopo aprovado pelo Guilherme em 16/12 (1976 a 2025/26, 47 edições, todas com campeão; a
    lista da RSSSF = as Wikipédias; opção A em 2024/25: os convidados do Sudão entram). Pacote pronto em 16/12 (teste de
    carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (eed56045).
13g. `bot-1` (Botswana): escopo aprovado pelo Guilherme em 16/12 (1967 a 2025/26, 51 edições, todas com campeão; opção
    A nas duas decisões: a mini liga de 1999 entra com nota, 1967/1969/1970 entram sem jogos). Pacote pronto em 16/12
    (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (1b976e58).
13h. `sen-1` (Senegal): escopo aprovado pelo Guilherme em 16/12 (1959/60 a 2025/26, 64 edições: 62 campeões e 1965 e
    2019/20 sem campeão; antes da independência fora; 1966 pela RSSSF). Pacote pronto em 16/12 (teste de carga OK; recado
    no fim de `docs/coleta/pedidos-africa.md`); no GitHub (ecd6e9c8).
13i. `ken-1` (Quênia): escopo aprovado pelo Guilherme em 16/12 (1961 a 2025/26, 65 edições: 62 campeões e 1961, 1971 e
    2021/22 sem campeão; 2003/04 com a liga oficial e o torneio de 8 clubes). Pacote pronto em 16/12 (teste de carga OK;
    recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (dfcdbe1c).
13j. `uga-1` (Uganda): escopo aprovado pelo Guilherme em 22/12 (1968/69 a 2025/26, 59 edições: 57 campeões e 1972 e
    1973 sem campeão; antes de 1968 fora; 2012/13 só com a liga oficial). Pacote pronto em 22/12 (teste de carga OK;
    recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (7258a226).
13k. `moz-1` (Moçambique): escopo aprovado pelo Guilherme em 22/12 (1976 a 2026, 49 edições, todas com campeão; a era
    colonial, 1998 e 2020 fora; de 1976 a 1999 as zonas e a fase final). Pacote pronto em 22/12 (teste de carga OK;
    recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (bd42ba16).
13l. `tog-1` (Togo): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. São 56 edições de 1961 a
    2025/26: 55 campeões e 2000 sem campeão (a Super-Division não foi jogada). Ficam fora a era colonial, 1963 e os anos
    sem competição (1977, 1991, 1998, 2008, 2010 e 2015). O Lomé 1 é um clube próprio; AS Douane = AS OTR; jogos só de
    2001 em diante. Pacote pronto em 23/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no
    GitHub (e213ead4).
13m. `nig-1` (Níger): escopo aprovado pelo Guilherme em 23/12 (1966 a 2025/26, 56 edições: 55 campeões e 2019/20 sem
    campeão; a era colonial, 1972, 1979, 1995, 2002 e 2026/27 fora; de 1966 a 1987 e em 1990 só o campeão). Pacote
    pronto em 23/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (6646090e).
13n. `swz-1` (Essuatíni): escopo aprovado pelo Guilherme em 23/12 (1971 a 2025/26, 51 edições, todas com campeão; ficam
    fora 1969/70, 1973, 1978-79 e 1998; 2019/20 entra com o Young Buffaloes campeão declarado; 1975/76, 1993, 1994 e
    1995 só com o campeão; 1997 pela tabela de confrontos). Pacote pronto em 23/12 (teste de carga OK; recado no fim de
    `docs/coleta/pedidos-africa.md`); no GitHub (aebb21fd).
13o. `bfa-1` (Burkina Faso): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. São 1960/61 a
    2025/26, 64 edições: 63 campeões e a 2019/20 sem campeão. Ficam fora 1956/57, 1981, 1982 e 2026/27; os rótulos
    seguem a temporada real das páginas da RSSSF; 2011/12 entra com os grupos e a Super Division. Pacote pronto em 23/12
    (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (18006a11).
13p. `cpv-1` (Cabo Verde): escopo aprovado pelo Guilherme em 23/12 (1976 a 2026, 45 edições, todas com campeão; opção A
    em todas as decisões: a era colonial, 1978, 2020 e 2021 fora; só a fase nacional, sem os campeonatos das ilhas; ano
    civil). Pacote pronto em 23/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub
    (ce8cd037).
13q. `ben-1` (Benin): escopo aprovado pelo Guilherme em 23/12, com a opção A nas 9 decisões. Vai de 1969 a 2025/26: 49
    edições, 43 campeões e 6 sem campeão (2004, 2008/09, 2010/11, 2014/15, 2016 e 2019/20). Ficam fora a era colonial,
    1975 a 1977, 1988, 2000 e 2000/01; de 1969 a 1997 só o campeão. Pacote pronto em 23/12 (teste de carga OK; recado no
    fim de `docs/coleta/pedidos-africa.md`); no GitHub (180e9d4c).
13r. `gab-1` (Gabão): escopo aprovado pelo Guilherme em 23/12 (1977/78 a 2026, 47 edições: 44 campeões e 1997, 2020 e
    2022/23 sem campeão; o Championnat de l'Estuaire, 1966/67 a 1976/77, fora; de 1977/78 a 1983/84 só a fase final;
    opção A em todas as decisões). Pacote pronto em 23/12 (teste de carga OK; recado no fim de
    `docs/coleta/pedidos-africa.md`); no GitHub (dcbea6b9).
13s. `com-1` (Comores): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. Vai de 1979/80 a 2025/26:
    34 edições, todas com campeão (os títulos conhecidos da lista da RSSSF). Ficam fora os anos "not known", inclusive
    1997/98. Só a fase nacional, o torneio entre os campeões das ilhas; de 1979/80 a 2005 só o campeão; 2003/04 com a
    Belle Lumière. Pacote pronto em 23/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no
    GitHub (777c73d9).
13t. `gam-1` (Gâmbia): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. Vai de 1965/66 a 2025/26:
    60 edições, 57 campeões e 1988/89, 1990/91 e 2019/20 sem campeão. Ficam fora a era colonial, 1989/90 e o play-off de
    acesso; de 1965/66 a 1993/94 só o campeão; GPA um clube só. Pacote pronto em 23/12 (teste de carga OK; recado no fim
    de `docs/coleta/pedidos-africa.md`); no GitHub (843f3d65).
13u. `eqg-1` (Guiné Equatorial): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões (1979 a 2026, 44
    edições: 43 campeões e a 2019/20 sem campeão; a era colonial, 1993 a 1995, 2020/21 e 2026/27 fora; de 2000 em diante
    os grupos regionais e a Liguilla Nacional; até 2012 quase só o campeão). Pacote pronto em 23/12 (teste de carga OK;
    recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (f670e0d5).
13v. `mad-1` (Madagascar): o Guilherme aprovou o escopo em 23/12, com a opção A em todas as decisões. São 62 edições, de
    1960 a 2025/26: 61 com campeão e a 2019/20 sem campeão (abandonada pela Covid-19). Ficam fora 1956 e o regional de
    Antananarivo, 1957 a 1959 e 1964 a 1966 (campeão desconhecido), 1976 e 1984. De 1960 a 1997 só o campeão; até 2019
    só a fase nacional entre os campeões regionais; a 2024/25 com o grupo nacional e o playoff. Pacote pronto em 23/12
    (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (f47535e8).
13w. `gnb-1` (Guiné-Bissau): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões (1974/75 a 2025/26,
    50 edições: 45 campeões e 1977/78, 1995, 2011/12, 2016 e 2019/20 sem campeão; a era colonial, 1999, 2001 e 2026/27
    fora; 1998 só com o campeão dado pela federação; rótulos mistos como as páginas da RSSSF). Pacote pronto em 23/12
    (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (9530c322).
13x. `rwa-1` (Ruanda): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões (1969 a 2025/26, 47
    edições, todas com campeão: os anos com campeão conhecido da lista da RSSSF; a era colonial, os anos de campeão
    desconhecido, 1968, 1982, 1990-91, 1994 e a 2026/27 fora; 1989/90 separado de 1989; 2025/26 com os convidados do
    Sudão e o APR campeão; 2020/21 só com a temporada refeita). Pacote pronto em 23/12 (teste de carga OK; recado no fim
    de `docs/coleta/pedidos-africa.md`); no GitHub (eba6122d).
13y. `zim-1` (Zimbábue): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. São 62 edições de 1962 a
    2026, todas com campeão: 18 da era da Rodésia e 44 desde 1980. 2020 fica de fora (não disputado), assim como a liga
    da Rodésia e Niassalândia de 1961 e as competições de transição de 1999. Em 1962, 1966, 1973 e 1979 entra só a final
    entre os campeões das zonas ou das ligas (em 1973, também a tabela da Castle League); o Chibuku e o Black Aces são o
    mesmo clube. Pacote pronto em 23/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub
    (9c72ac85).
13z. `nam-1` (Namíbia): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. São 36 edições de 1985 a
    2025/26, todas com campeão: 6 da NNSL (antes da independência) e 30 desde 1991. Ficam fora as ligas regionais (1961
    a 1980), a liga paralela de 1985 a 1989, 1997, 2016/17, 2019/20, 2021/22, a liga de transição de 2021 e os play-offs
    de acesso. De 1985 a 1996 há só tabelas, a ordem ou o campeão e os participantes; parte dos jogos de 1997/98 a
    2004/05; 2018/19 sem os jogos do Young African (expulso). O Bucks Buccaneers (a franquia do Civics) fica separado.
    Pacote pronto em 23/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (972d86dd).
13aa. `mwi-1` (Malawi): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. São 42 edições de 1983 a
    2025, todas com campeão: o National Playoff de 1983 a 1985 e a Super League desde 1986, como a contagem "since 1983"
    da RSSSF. Ficam fora a era colonial, os regionais de Blantyre, a National Football League de 1967/68 e 1968/69, a
    liga da Rodésia e Niassalândia de 1961 e a 2026. 1987 entra com o CIVO United campeão, sem a tabela do Notícias; o
    Berec Power Pack e o MDC United são o mesmo clube; os rótulos são mistos, como as páginas da RSSSF (a 2005/06 é a
    temporada de 2005). Pacote pronto em 23/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no
    GitHub (a47f11aa).
13ab. `sle-1` (Serra Leoa): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. São 38 edições de
    1980 a 2025/26: 37 campeões da lista da RSSSF e a 2019/20 (rótulo 2020) sem campeão, abandonada pela Covid-19. Ficam
    fora os nacionais não oficiais e o Western Area antes de 1980, as temporadas não disputadas (2002 a 2004, 2007, 2015
    a 2018, com a liga rebelde de 2016) e a 2026/27. 1986 entra com o Old Edwardians e 1995 com o Ports Authority. Os
    rótulos são os da lista; de 1983 a 1999, quase só o campeão. Pacote pronto em 23/12 (teste de carga OK; recado no
    fim de `docs/coleta/pedidos-africa.md`); no GitHub (4165ba34).
13ac. `bdi-1` (Burundi): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. São 62 edições de 1963 a
    2025/26: 61 campeões e 2003 sem campeão (interrompido em agosto). Ficam fora 1973, 1993 e a 2026/27. De 1963 a 1996
    só o campeão; de 2005 a 2007 só a fase nacional; em 2001 e 2004 a liga de Bujumbura. Pacote pronto em 23/12 (teste
    de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (0c7abe30).
13ad. `lbr-1` (Libéria): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões. São 55 edições de 1963 a
    2025/26: 52 campeões, e 1969, 2003 e 2019/20 sem campeão. Ficam fora 1956-62, os anos sem competição e a 2026/27.
    Até 2000/01 só há tabelas, classificações incompletas ou o campeão. Na 2025/26 os jogos do Jubilee ficam de fora.
    Pacote pronto em 23/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (c68ce93e).
13ae. `eth-1` (Etiópia): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões (1944 a 2025/26, 80
    edições: 79 campeões e 2019/20 sem campeão; as ligas regionais italianas, 1945 a 1947, o campeonato de Shoa, o
    play-off de 2020/21 e a 2026/27 fora; os clubes de Asmara e da Eritreia com país ERI; 1991, 1992 e 2006/07 com o
    campeão dado pela federação; 2005/06 e 2007/08 com classificação parcial). Pacote pronto em 23/12 (teste de carga
    OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (59ca8665).
13af. `les-1` (Lesoto): escopo aprovado pelo Guilherme em 23/12, opção A em todas as decisões (1970 a 2025/26, 56
    edições, todas com campeão; 1969, a era colonial e a 2026/27 fora; de 1970 a 1987, em 1990, 1991 e de 1994 a 1997/98
    só o campeão; rótulos como as páginas da RSSSF, com 1997/98 e a 2021/22 de dez/2020 a mai/2022). Pacote pronto em
    23/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (8156d615).
13ag. `cta-1` (República Centro-Africana): escopo aprovado pelo Guilherme em 24/12, opção A em todas as decisões. São 52
    edições de 1968 a 2024/25: 49 campeões e 1998, 2002 e 2019/20 sem campeão. Ficam fora a era colonial, 1969, 1970,
    1972, 1987, 2007, 2013 e 2014/15, o Championnat National de 2021 a 2024 e a Super Ligue 2025/26. A Ligue de Bangui é
    a liga desde 2009; de 1968 a 1992 quase só há o campeão. Pacote pronto em 24/12 (teste de carga OK; recado no fim de
    `docs/coleta/pedidos-africa.md`); no GitHub (757697ef).
13ah. `ssd-1` (Sudão do Sul): escopo aprovado pelo Guilherme em 24/12, opção A em todas as decisões (2013 a 2025/26, 10
    edições, todas com campeão; ficam fora o torneio não oficial de 2011/12, 2012, 2016, 2020 a 2022 e a 2026/27; até
    2024 só a fase nacional entre os campeões regionais; 2013, 2014 e 2015 com os jogos que houver; rótulos da RSSSF,
    com a 2025 de dez/2024 a mai/2025; clubes de Abyei com país SSD). Pacote pronto em 24/12 (teste de carga OK; recado
    no fim de `docs/coleta/pedidos-africa.md`); no GitHub (50806483).
13ai. `mri-1` (Maurício): escopo aprovado pelo Guilherme em 24/12, opção A em todas as decisões. São 82 edições, de 1935
    a 2025/26: 80 com campeão (81 títulos; 1957 é dividido entre o FC Dodo e os Faucons) e 2019/20 e 2020/21 sem campeão
    (Covid-19). A era colonial entra. Ficam fora os anos sem competição (1970 inclusive), 2000, 2021/22, a 2026/27 e os
    play-offs de acesso. De 1935 a 1996/97 quase só há o campeão ou a tabela final. Os clubes refeitos na reorganização
    de 2000 ficam separados dos de antes. Pacote pronto em 24/12 (teste de carga OK; recado no fim de
    `docs/coleta/pedidos-africa.md`); no GitHub (54ed1447).
13aj. `cha-1` (Chade): escopo aprovado pelo Guilherme em 24/12, opção A em todas as decisões. São 34 edições de 1961/62
    a 2025/26: 32 campeões, e 2016 e 2017 sem campeão (abandonadas). Ficam fora os anos de campeão desconhecido e os não
    disputados, inclusive 2010, 2011, 2012 e 2014, que só tiveram a liga de N'Djaména. De 1961/62 a 2008 só o campeão;
    os rótulos seguem a lista da RSSSF; os homônimos de cidades diferentes ficam separados, com a cidade no nome. Pacote
    pronto em 24/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (9789ccf5).
13ak. `eri-1` (Eritreia): escopo aprovado pelo Guilherme em 24/12, opção A em todas as decisões (1994/95 a 2025/26, 25
    edições, todas com campeão; a era colonial, os títulos "as part of Ethiopia", 1994, 2015-18 e 2020-22 fora; rótulos
    como as páginas da RSSSF; 2006 só com o campeão nacional, o Al-Nasr de Keren; de 2024 em diante, só o Eritrean Club
    Championship; o Red Sea é o Key Baher do `eth-1`). Pacote pronto em 24/12 (teste de carga OK; recado no fim de
    `docs/coleta/pedidos-africa.md`); no GitHub (2c37ed7c).
13al. `stp-1` (São Tomé e Príncipe): escopo aprovado pelo Guilherme em 24/12, opção A em todas as decisões (1975/76 a
    2026, 40 edições, todas com campeão; a era colonial, 1997 e os anos sem disputa fora; só a fase nacional, a final
    entre os campeões de São Tomé e de Príncipe; 1975/76 experimental dentro; de 1975/76 a 1996, 13 edições só com o
    campeão; rótulos da RSSSF). Pacote pronto em 24/12 (teste de carga OK; recado no fim de
    `docs/coleta/pedidos-africa.md`); no GitHub (2290997c).
13am. `dji-1` (Djibuti): escopo aprovado pelo Guilherme em 24/12, opção A em todas as decisões. São 36 edições de 1987 a
    2025/26, todas com campeão. Ficam fora 1989, 1990, 1992 e 1993 (não disputados), a 2026/27 e a Super Ligue de 2017 a
    2019. Rótulos da RSSSF ("1996" e depois "1996/97"); de 1994 a 1999/00 só o campeão; até 2010/11 quase só o topo da
    tabela e alguns jogos; CDE = AS Arta/Solar7 e FNS = FNP; o FC Arta separado; 2024/25 com o jogo combinado como
    derrota para os dois. Pacote pronto em 24/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`);
    no GitHub (d8210e61).
13an. `som-1` (Somália): escopo aprovado pelo Guilherme em 24/12, opção A em todas as decisões. São 48 edições de 1967 a
    2025/26, todas com campeão. Ficam fora a era colonial, a tutela da ONU, 1961-66, 1974/75 e 2008/09. De 1967 a 2002,
    em 2007 e em 2009/10 só o campeão; 2003 só com a tabela final; 2004/06 é uma edição só. Pacote pronto em 24/12
    (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub (4a6ec72d).
13ao. `sey-1` (Seicheles): escopo aprovado pelo Guilherme em 24/12, opção A em todas as decisões. São 46 edições de 1979
    a 2025/26: 45 campeões, com o título dividido de 2002 (La Passe campeão, St Michel United co-campeão), e a 2020/21
    sem campeão (abandonada). Ficam fora o 1976, 1993, a transição de 2019 e a 2026/27. A era da regionalização (1982 a
    1992) entra; de 1979 a 1996 não há jogos, e de 2020/21 a 2022/23 entram os grupos, a fase final e os playoffs de
    baixo. Pacote pronto em 24/12 (teste de carga OK; recado no fim de `docs/coleta/pedidos-africa.md`); no GitHub
    (48c091f3). **Com ela, a fase 1 está concluída (24/12): as 54 federações da CAF têm a 1ª divisão.** A fase 2 (copas
    nacionais) só começa com a ordem do Guilherme.
13ap. **Pendências (ordem do Guilherme em 24/12: fazer todas; a fase 2 só quando ele mandar).** Em 5 partes, cada uma
    com o ok para o commit: (1) o defeito da `civ-1`; (2) o conserto do código comum, com a prova de que as 54 ligas
    ficam iguais ou melhores; (3) os achados da revisão das 8 ligas revisadas, os 26 altos primeiro; (4) o que depende
    de fonte de fora (CAS do Sudão 2026, CMR1-004, escudos, `moz-1` 2025, Super Ligue da `cta-1`); (5) a documentação e
    o recado ao agente de revisão para a 1ª revisão das 33 ligas novas (`ken-1` em diante). **Parte 1 feita:** no
    `coleta/civ-1/ler_rsssf.py` o bloco do `GRUPO_PELA_TABELA` estava dentro do `if pagina in AUTORES_EM_COLUNA` e fora
    do laço dos jogos (só mexia no último jogo da página). Com ele no lugar, 2002, 2003 e 2020/21 ficam com o grupo das
    tabelas (CIV1-010 e CIV1-011); 2020/21 passa a "2 grupos + fase final". A `moz-1` e a `ken-1` têm o mesmo erro de
    lugar, mas o conjunto delas é vazio (sem efeito); as outras 8 ligas com o conjunto preenchido estavam certas.
    **Parte 2 feita:** o código comum consertado com as sugestões dos agentes (ver a seção 4, "Conserto do código comum
    de 24/12"); 32 ligas regeradas, cada diferença conferida na página; nenhuma tabela passou a divergir e duas passaram
    a fechar. **Parte 3 feita:** os achados da revisão (186 da coleta da África) corrigidos por um multiagente de 9
    agentes, um por liga (civ, lby, cgo, zam, gui, mtn, bot, sen) e um para os espalhados (egy, gha, cod, tun, cmr): 179
    corrigidos ou já resolvidos, 4 sem fonte (CIV1-013, MTN1-011, SEN1-017, CMR1-004) e os 3 do "vit_m" feitos à parte;
    no GitHub e7c6e094 em todas as ligas; também o `_LINHA_TAB` comum. As pendências de cada liga estão no
    `documentar.py`. **Ficam para depois** (sugestões dos agentes ao comum, que cada liga já contornou): a nota em duas
    colunas com autores na coluna da esquerda (RC5-122: rsa-1 2006/07 e tan-1 2007/08 ainda com o defeito);
    "Championship Final" sem data no `_MATA_SEM_DATA` (LBY1-017); intervalo no mesmo mês ("[May 16-29]"), "[between Feb
    26 and Mar 9]", "[inferred, before Jun 28]" e "[ppd]" como cabeçalho sem dia (BOT1-006); "Week N" como rodada
    (zam-1); "played <data>" na nota como data (CIV1-012); a ordem dos eliminados pela D-02 nas ligas que ainda usam a
    posição no grupo (CIV1-019). Fora da África: o `futebol/carregar_pacotes.py` só renomeia o país quando o nome é
    igual ao código (BOT1-013, agente 1). No GitHub 2df7df2c. **Parte 4 feita (24/12), sem mudança nos dados:** o CAS do
    Sudão 2026 ainda não decidiu (as notícias de nov/2026 só falam da decisão do comitê de recursos, que deu o título ao
    Al-Hilal, e do recurso do Al-Merrikh: o pacote segue com o Al-Hilal; conferir de novo); a 3ª fonte do CMR1-004 não
    existe na web (worldfootball.net recusa, o Soccerway não tem os jogos); a página moz2025 da RSSSF é a mesma do
    pacote (atualizada em 21/03/2026); a cafr2026 (Super Ligue da `cta-1`) ainda não existe; os escudos (EGY1-009,
    MAR1-008, ALG1-006, TUN1-004) e o aviso do Sudão no site (RC5-104) são do agente 1. **Parte 5 feita:** recado ao
    agente de revisão no fim do `pedidos-africa.md` (1ª revisão das 33 ligas novas e reconferência das partes 1 a 3).
    **Sugestões ao leitor comum feitas (24/12):** as do "Ficam para depois" acima (seção 4, "Sugestões dos agentes"); as
    54 ligas regeradas e conferidas contra o GitHub: 39 mudam (datas, rodadas, a ordem dos eliminados), nenhum rebaixado
    nem tabela publicada muda, e o vice só muda onde estava errado (ken-1 1997 Gor Mahia; 2000 Oserian, com a fase final
    do minitorneio lida pela ken-1). O que sobra para o agente 1 está no recado do `pedidos-africa.md`.
    No GitHub ccb16f58. **3ª fonte para o que esperava fonte de fora (25/12, ordem do Guilherme; a revisão estava em
    outra tarefa):** CAS do Sudão sem decisão (fica o Al-Hilal); SEN1-017 sem 2ª fonte (sem a marca); CMR1-004 fechado
    (a RSSSF certa em 64 dos 73: Soccerway e Betexplorer guardados no Internet Archive); CIV1-013: 7 datas e 1 mando
    corrigidos (2019/20, 2012/13, 2017/18, 2024/25 com o mando do ISCA, opção A do Guilherme); MTN1-011: 1 placar
    (2015/16 Police 2-0 Kédia) e 5 mandos corrigidos pela federação. Detalhes no `documentar.py` e no recado do
    `pedidos-africa.md`.
13aq. **Consertos da revisão (ordem do Guilherme de 25/12: só consertos; nada de liga nova; não mexer nas 33 ligas sem a
    1ª revisão, menos a regra comum D-228, que ele mandou aplicar nas 54).** No GitHub 0f66d140 (a 3ª fonte do 13ap). Os
    186 achados abertos da África no `docs/revisao/achados.csv` (26 altos) já estavam tratados: 179 no e7c6e094 (24/12;
    o CGO1-002 e o MTN1-001 pelo conserto do leitor de tabela que foi nesse commit, nenhum pelo 1eb8e345), 3 do "vit_m"
    no mesmo commit e 4 no 0f66d140 (CIV1-013 e MTN1-011 em parte, CMR1-004 sem erro, SEN1-017 sem 2ª fonte). Conferidos
    de novo no pacote de 25/12: os 26 altos batem com a fonte. Não são erro (decisão respondida): CGO1-017 (D-104 b),
    BOT1-017 (D-141), MTN1-019 (D-148), MTN1-022 (D-147). A D-228 está na seção 4.
13ar. **Pendências de fonte das 33 ligas sem a 1ª revisão (ordem do Guilherme de 25/12: os ajustes antes da revisão;
    cada liga terminada vai à lista "pronta para a 1ª revisão").** No GitHub 541ed9fe (a D-228 do 13aq). Em 4 lotes: A
    ken, uga, moz, tog, nig, swz, bfa, cpv; B ben, gab, com, gam, eqg, mad, gnb, rwa; C zim, nam, mwi, sle, bdi, lbr,
    eth, les; D cta, ssd, mri, cha, eri, stp, dji, som, sey. Em cada lote, um agente de pesquisa por liga (só leitura:
    jogos que faltam em temporadas recentes, 3ª fonte de divergências, identidades, artilheiros com 2 fontes) e depois
    um agente por liga que aplica só nos arquivos da liga (nada no comum); eu confiro (reprodução, carga, documentar) e
    faço o commit do lote. **Lote A feito (26/12):** decisões do Guilherme: tog-1 2011/12 com os 240 jogos do Flashscore
    (coleta/tog-1/flashscore.py; 11 das 16 linhas da tabela fecham, a classificação é a da RSSSF); ken-1 Re-Union = só o
    Luo United (o Luo Union separado, com 1964 e 1975); ken-1 2001, os 2 abandonados sem valer; bfa-1 2003/04 com os
    dois artilheiros. swz-1 2011/12 com os 132 jogos do Soccerway (coleta/swz-1/soccerway.py; fecham 100%). O resto e o
    que fica aberto estão nas PENDENCIAS de cada liga e no recado do pedidos-africa.md. Fontes que funcionaram: o
    Internet Archive (Soccerway, Betexplorer e ogol antigos, Daily Nation), o Flashscore/Soccerway novo (feed com o
    x-fsign), a federação (FCF, FFRIM, FENIFOOT), a imprensa local (togofoot, Kawowo, Africa Press, Times of Eswatini, A
    Bola, Jornal Domingo, RFI) e o gioscore. Depois do lote A: o parecer da revisão de 26/12 (consertos do comum e das
    ligas revisadas) e os lotes B, C e D.
13as. **Parecer da revisão de 26/12** (sobre o recado de 25/12: 176 corrigidos, nenhum alto aberto). No GitHub 4194eb40
    (o lote A do 13ar). Feitos: o código comum da seção 4 (RC5-229, 235 a 240, D-245 a D-247; 48 ligas mudam, nenhum
    campeão nem rebaixado); RC5-232 (zam-1 num_clubes das edições só com o pódio), RC5-233 (cgo-1), RC5-234 (D-246;
    zam-1 1972 Mufulira x Ndola sem data), CGO1-024 (cgo-1: nota do mando e da data do Soccerway), ZAM1-025 (nota da
    ordem de 2013), ZAM1-028 (a ficha sem a ESPN), RC5-220 e RC5-221 (mtn-1: o JAHE x Police de 2019/20 pela FFRIM, as
    notas dos 5 pares e o ogol casado com o jogo invertido), RC5-230 (no recado). Achados no caminho: tog-1 2004/05 com
    a 2ª fase (vice Dynamic Togolais; decisão do Guilherme), ken-1 2006/07 com set. a nov. de 2007 no ano certo, nga-1
    2001 com nov. e dez. de 2000 ("Round 1 (2000)"), mwi-1 2025 Dedza x Silver Strikers em 05/11 (o "replayed Dec 7]" da
    linha de cima). Recado no pedidos-africa.md.
14. Pendências de cada liga: na lista `PENDENCIAS` do `documentar.py` (e no `documentacao/README.md`).

## 4. Código comum (`coleta/comum-africa/`)

Copiado de `coleta/comum-sulamerica/` em 23/11/2026. Não importe código da pasta de outro agente: ele pode mudar.

| Arquivo | O que faz |
|---|---|
| `rsssf_africa.py` | leitor genérico das páginas da RSSSF (cópia do `rsssf_sul.py`): `texto`, `ler`, `linha_tabela`, `chave`. **Mudou? Reimporte as ligas já feitas e compare os pacotes** |
| `baixar.py` | `pegar(url, destino, espera)`: download educado, com cache |
| `espn.py` | URL do placar diário e `resumir(evento)` |
| `ogol.py` | calendário de uma edição do ogol (`calendario(id, cache, prefixo)`) |
| `wikipedia.py` | wikitexto pela API; `lista_campeoes(texto, secao)` (tabela de campeões do artigo da liga, com rowspan) e `casar_temporadas` (rótulo da Wikipédia -> temporada do pacote) |
| `documentar.py` | gera `documentacao/` (ponha a liga em `LIGAS`, `PAIS` e `PENDENCIAS`) |
| `testar_carga.py` | teste de carga numa cópia do banco: `python coleta/comum-africa/testar_carga.py <slug> <scratchpad>` |

**Como fazer uma liga nova:** copie `coleta/egy-1/` (veio do `coleta/chi-1/`, o modelo da América do Sul para "RSSSF onde
tem jogos, ogol onde ela só tem a tabela"). Módulos:

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py`, `baixar_ogol.py`, `baixar_wikipedia.py` | baixam para `data/coleta/<slug>/<fonte>/` (o ogol guarda as páginas de calendário em `data/cache/ogol-<slug>/`, para os escudos) |
| `edicoes.py` | `EDICOES`: uma `Edicao` por temporada; `trechos` (RSSSF com jogos), `ogol` (ano do calendário do ogol que é a base), `tabelas` (RSSSF só com a tabela), `cancelada` (motivo; sem campeão), `incompleta` (vira o `formato`), `fases` e `nomes` por edição |
| `ler_rsssf.py` | lê cada edição (RSSSF e ogol), `FASES`, `campeoes()`; limpa o texto antes do leitor comum (ver armadilhas) |
| `clubes_<pais>.py` | `CLUBES` (nome de exibição -> cidade, província) e `REGRAS` (regex sobre a chave do nome, nome, ano inicial, ano final) |
| `conferir.py` | soma dos jogos x tabelas publicadas; `python coleta/<slug>/conferir.py [-v temporada]` |
| `wiki_tabelas.py` | tabelas dos artigos de temporada da Wikipédia em inglês (terceira fonte), lista de campeões e de artilheiros |
| `explicacoes.py` | `EXTRAS` (jogos à mão), `CONSERTA_TEXTO`, `CORRIGE` (também `data`, `nota`, `descartar`, `esp`), `TABELAS_FORA`, `EXPLICACOES` |
| `outras_fontes.py` | casa os jogos da RSSSF com o ogol (rodada, data, nome do clube no ogol) |
| `importar.py` | monta o pacote e o relatório; a classificação é a tabela publicada (ou as de `TABELAS_CLASS`, emendadas) |
| `ver.py` | jogos entre dois clubes numa edição, com a linha da página |

**Conserto do código comum de 24/12 (pendências, parte 2; as sugestões dos agentes do multiagente):** antes, as 54
ligas foram regeradas com o código de antes (pacotes iguais aos do GitHub); depois do conserto, regeradas de novo, com cada
diferença conferida na página. Nenhuma tabela publicada passou a divergir; duas passaram a fechar (cmr-1 2015, sen-1
2023/24). O que mudou:
- **`rsssf_africa.linha_tabela(l, frouxa=False)`:** só o cabeçalho "Team"/"Teams" é recusado ("Team Rhino" entra, gam-1);
  `frouxa=True` (também em `ler(..., frouxa=True)`) aceita a linha que não soma, com "[soma]" na observação (nam-1).
- **Datas:** "[Nov 4?, 2006]" fica com o ano (som-1); cabeçalho com dois dias ou intervalo ("[Apr 20,30?]", "[Nov 21 or
  22]", "[May 27-Jun 9]") é cabeçalho sem dia: os jogos ficam sem data e o texto vai para a observação (sle-1); o "9" do
  fim deixou de ser cortado (só o "[later9"); o cabeçalho sem dia vale também com um jogo sem placar logo abaixo (eth-1).
- **Rodada:** "Round ?" zera a rodada (dji-1); o jogo sem rodada entre jogos que o `_rodadas_em_ordem` passou para o ano
  de fim vai junto (`_sem_rodada_entre_vizinhos`, cta-1 2015/16).
- **Grupos (`_GRUPO`):** a letra do grupo tem de ser maiúscula ("Zone de N'Djaména" não é o grupo "DE", cha-1); "Group
  A-B" e "Zone A/B" valem como o grupo "A-B" (ssd-1, ben-1); a linha de índice "Group A | Group B" não é título.
- **Jogo:** nome de letra e número ("Q5", dji-1); nota em texto corrido sem minuto vai para a observação do jogo de cima,
  não para os autores (dji-1); o "anulado" que vem com o resto da nota do jogo de cima passa para ele, conferido com a
  nota inteira (ssd-1, ken-1, tan-1; "annulled a change of decision" não anula, nga-1); o resto da nota em duas colunas
  é juntado até 4 linhas abaixo, ou até 8 se o pedaço fecha o colchete (cmr-1 2024/25).
- **`oficial()`:** "awarded to X" sem placar dado (o placar que vem é o de campo, "originally 1-1") vira W.O. para X, e
  não derrota para os dois (gam-1, som-1 e mais 11 ligas); decisão incerta ("possibly", "awarded to X?") fica como
  estava; decisão revogada ("award revoked", "decision was revoked") deixa valer o placar de campo; sem placar de campo
  e com o jogo a refazer, fica "n/p"; se a nota dá outra decisão depois da revogação, vale a última (cmr-1 2024/25). O
  `_continuados` não trata o W.O. como jogo repetido (les-1 2006/07).
- **`acerta_anos(..., semestre=True)`:** `semestre=False` desliga a regra do começo entre janeiro e junho (mwi-1).
- **`ogol.calendario(..., slug=None)`:** com o nome da edição, as tentativas alternam o endereço curto e o com o nome
  (gnb-1, les-1).
- **`wikipedia.lista_campeoes`:** cabeçalho com "|" e texto em negrito ("| '''Année'''", eth-1, cta-1).
- **`_LINHA_TAB` (parte 3, 24/12):** linha de tabela com a posição sem o ponto (" 3 Ajax de Ouenzé  22 ...", CGO1-002) e
  com o número de jogos colado no fim do nome ("(Nouakchott)19", MTN1-001).
- **Vitória sem placar conhecido ("A bt B"):** o `importar.py` de cada liga grava `vit_m`/`vit_v` (o código que a
  Oceania, a Europa e o painel já usam), e não mais `wo`; o W.O. de verdade ("awarded", "w/o") segue `wo` (CIV1-014).
- **Sugestões dos agentes (24/12, depois da parte 3):**
  - `_RODADA` e o "Round ?" aceitam "Week N" (zam-1; lby-1, bot-1, ken-1 e rsa-1 ganham as rodadas, e as datas
    de fim de temporada sem rodada passam ao ano certo, lby-1 1991/92);
  - `_MATA_SEM_DATA` aceita "Championship Final" e "Title ..." (LBY1-017);
  - `cabecalho_sem_dia`: intervalo de mais de 2 dias no mesmo mês ("[May 16-29]"; o "[Aug 16-17]" do fim de
    semana fica com o 1º dia), "[between Feb 26 and Mar 9]", "[before Jun 28]"/"[after ...]" e "[ppd]" sozinho
    (BOT1-006);
  - nota do jogo "[played Mar 18]"/"[replayed on Apr 10]" é a data do jogo; "[played later]"/"[later]" (a nota
    inteira) deixa o jogo sem data (CIV1-012);
  - `ordena_eliminados(resto)`: a ordem da D-02 (fase alcançada; na mesma fase, pontos, saldo e gols pró entre
    tabelas, a ordem da página dentro da mesma tabela), usada pelo `classificacao()` de 53 ligas (o sen-1 tem a sua,
    igual) (CIV1-019);
  - nas ligas (33 `ler_rsssf.py`), o `_limpa()` não junta a linha de autores que continua embaixo quando ela ou a
    de cima está em duas colunas: o leitor comum separa autores e nota (RC5-122; rsa-1 2005/06, tan-1 2007/08).
- **Intervalo de datas (D-228, regra comum de todas as coletas, 25/12):** o jogo de um intervalo da página ("[Aug 16-17]",
  "Round 5 [Nov 1-2]", "[May 27-Jun 9]", "[Nov 21 or 22]", "[Apr 20,30?]", "[16-17 Aug]", "[between Feb 26 and Mar 9]",
  "First leg [Mar 2-3]", "Group B [Sep 18-19]" e a nota "[Apr 12-13]" depois do placar) vai para o pacote sem data, com
  "data entre 16/08/2025 e 17/08/2025 (a página dá só o intervalo)" na observação (o texto da CONCACAF). Antes, o de 2 dias
  ficava com o 1º dia. Como funciona (`rsssf_africa.py`):
  - `intervalo_datas` acha o intervalo; o `ler()` (pelo `data_cab`) põe o 1º dia em `Jogo.data`, provisório, e o último
    em `Jogo.intervalo`;
  - o `acerta_anos` acerta o ano com o 1º dia (como antes), põe o "data entre ..." no fim da nota (depois da marca
    "bt"/"lt") e guarda o 1º dia em `Jogo.data_iv` (e o último em `data_iv_fim`). O 1º dia segue em `Jogo.data` até a
    gravação, porque é com ele que o jogo casa com o ogol e o Soccerway e se ordena;
  - o `importar.py` de cada liga grava o jogo sem data quando `data` ainda é `data_iv`; a data do ogol (e, na `cgo-1`, a
    do Soccerway) entra só se cair dentro do intervalo (`Jogo.aceita_data`);
  - a correção à mão (`explicacoes.CORRIGE`) vale: a data posta à mão desfaz o intervalo (sai a nota), e a nota posta à
    mão guarda o "data entre ..." no fim (`Jogo.__setattr__`).
  Efeito em 25/12: 43 ligas, 5.436 jogos com o "data entre ...", 5.143 deles sem data e 293 com o dia do ogol ou do
  Soccerway (sempre dentro do intervalo); nenhuma tabela, classificação, campeão, vice ou rebaixado muda.
- **Datas da nota do jogo e do cabeçalho (parecer da revisão de 26/12; D-245, D-246, D-247):**
  - D-245: o dia do ogol (ou do Soccerway) dentro do intervalo fica, com o "data entre ..." (como já estava);
  - D-246: dia marcado "?" na página ("[Apr 2?]", "Round 4 [Feb 28?]", "[Oct 14(?)]", a nota "[Mar 12?]") fica, com a nota
    "data incerta" (`dia_incerto`; o estado `incerta_cab` do `ler()`);
  - cabeçalho aproximado "[ca. Feb 14?]" (`_DATA_APROX`): sem data, "data aproximada: ca. 14/02/2001 (a página)" (RC5-237);
  - nota do jogo que dá o dia: "[May 25; by 1 goal]" (o resto fica na nota), "[replay June 14]" (só se o dia vem depois do
    cabeçalho: "[replay Jul 18]" debaixo de "[Aug 9]" é o rejogo do jogo daquele dia), "(Fri, 13/12/96)" (rsa-1 1996/97,
    415 jogos), "[played later (Sep 23?)]" (RC5-238);
  - "[played later]" debaixo de um cabeçalho com dia: sem data, "depois de 04/06/2000", e o dia de outra fonte só depois
    dele (`Jogo.aceita_data`; RC5-239);
  - nota em duas colunas: a regra de data da nota não vale para o jogo da linha onde ela termina ("Amazulu 4-2 Santos
    replayed Nov 4]"); o "replayed Nov 4" dá o dia ao jogo de cima, se ele não ficou abandonado nem anulado (RC5-235);
  - título com marca no fim ("Relegation Playoff Group B [Jun 18] !!", `_ROTULO_DATA`; RC5-236);
  - `junta_nota`: a nota sem as partes vazias ("; ;", RC5-229);
  - D-247 (`ordena_eliminados`): com tabelas de tamanhos diferentes na mesma fase, pontos, saldo e gols pró por jogo
    (RC5-240).
- **Não mudou** (fica na liga): o "Inter-Group Stage" da eth-1 (o comum trata "Inter-group" como a fase entre grupos, que
  vale nas outras ligas) e os `autores.py`, que são cópias por liga (stp-1 "June 45", eri-1 "(10)").

**Regras que valem para todas as ligas (revisão de 03/12, aplicadas em 09/12 nas 13 ligas; use na liga nova):**
- **Ano da data:** `rsssf_africa.acerta_anos` (chamado pelo `_acerta_anos` do `ler_rsssf.py` no fim do `ler()`, com a
  edição inteira): do começo da temporada (1ª rodada, menos 20 dias) a dezembro, ano de início; antes, ano de fim; nunca
  além do ano de fim. Sem data na 1ª rodada, o começo é o corte que deixa as rodadas em ordem. Começo entre janeiro e
  junho: a temporada é do ano de fim. Fase de depois da temporada (desempate, fase final) bem antes do fim da 1ª fase vai
  para o ano de fim. Exceções por liga no `ler_rsssf.py`: `ANO_UNICO`, `INICIO_TEMPORADA`, `ANO_FIM_DATAS` (rótulo de um
  ano que terminou no seguinte: Sudão 2000, Angola 1979) e `RETOMADA` (África do Sul 2019/20, Covid).
- **Rodadas em ordem** (temporada de 12 meses ou mais, retomada depois da Covid ou de uma parada: Egito, Marrocos,
  Sudão e Tunísia 2019/20): as rodadas andam para frente; rodada cuja data do meio (mediana de baixo: os adiados não
  puxam) fica mais de 120 dias antes das rodadas de antes vai para o ano de fim, se lá fica em ordem (até 330 dias depois);
  jogo do ano de início mais de 60 dias antes da própria rodada também, sem passar do fim da fase
  (`_rodadas_em_ordem`, no fim do `acerta_anos`).
- **Ano escrito no cabeçalho** ("[Oct 18, 2020]"): fica (`Jogo.ano_fixo`); a janela e a regra acima não mexem.
- **Data com texto:** `rsssf_africa.data_com_texto` ("[Mar 26, Lukala]", "[Oct 28, replay of match Sep 16]", cabeçalho
  que continua na linha de baixo) e `rotulo_com_data` ("First leg [Mar 2]", "Final [Mar 23, ...]"); "[?]" deixa os jogos
  sem data. O cabeçalho de data vem antes da nota do jogo de cima.
- **Cabeçalho sem dia** (RC5-083, TAN1-001, 15/12): `rsssf_africa.cabecalho_sem_dia` ("[later]", "[played later?]",
  "[dates unknown]", "[date?; postponed due to ...]", "[no date available]", "[replay]", "[May ?]", "[later9"; o rótulo
  "Postponed Matches", "Moved Matches [inferred, home/away unknown]", "Inferred Results [home/away unclear; Apr/May]",
  "Second Replay [May ?]"; e o título de mata-mata sem data, "Semifinals", `_MATA_SEM_DATA`), com jogo logo abaixo (o
  "Group A" no meio não conta): os jogos de baixo ficam **sem data** (antes herdavam a de cima; o ogol preenche quando
  tem). O que o cabeçalho diz além da data (`resto_sem_dia`: "postponed due to ...", "inferred", "home/away not known")
  vai para a nota dos jogos de baixo, até a próxima data ou rodada. Nas 14 ligas: 172 jogos sem a data falsa (tan 75,
  rsa 36, nga 14, cod 12...); na tan-1, os clubes com 2 ou mais jogos no mesmo dia caíram de 55 para 7. O RSA1-009 (os
  8 "[data]" seguidos da continuação da nota) já tinha saído com a nota em duas colunas.
- **Data que não é a do jogo** (RC5-078, 15/12): "[played before Jul 14]" e "[Jul 24 - moved forward to a date before Jul
  22]" também são cabeçalho sem dia (o texto vai para a nota); o rótulo com o local antes da data ("Second Leg (Replay?)
  [Lubumbashi, Oct 30]") é lido pelo `rotulo_com_data`.
- **Autores:** `autores._limpa_jogador` separa minuto, acréscimo e pênalti ("90+1 pen", "51Pen", "41 (2 pen)") e anula o
  jogo quando o "autor" é nota: melhor sem autor que com autor falso. Revisto em 11/12 (RC5-079/080): a aspa do apelido
  fica quando tem par ('"Patou" Kabangu Mulota', 'Mohamed Abdel Rahman "Henkesh"'); data de cabeçalho só com nome de
  mês fechado ("Marchala 49" e "Ouichaoui 63]" não são data); a nota colada no fim sai sem anular o jogo
  (`autores._corta_nota`: depois do "]", "due to", "result stood", cartão vermelho, "NB", "date?", "inferred"); item que é
  só nota ("later", "date?") sai; lado só com autor desconhecido ("? (1st half)") fica sem autor e o outro lado vale;
  grafias soltas ("Djabelkheir34", "71o.g", "82owngoal", "37epn", "~45", "35 seconds!"). O `gols_texto` (quando os
  autores não fecham) é gravado sem a nota (`autores.sem_nota`).
- **Nota em duas colunas** ("[Jun 16]        Police players, awarded 2-0 to Bandari?]"): a data vale para os jogos de
  baixo e o resto completa a nota do jogo de cima, que ficou com o "[" aberto (RC5-087). Desde 15/12 (civ-1), o resto
  também é tirado de: a linha do jogo de baixo ("Sabé  0-0 Séwé    awarded 0-5 against Stade but..." era nota do Sabé x
  Séwé e virava 0-5); a linha de autores ("  [Nguessan N'dechi 60,        against loss to Daloa]" e a continuação
  "   Rodrigue Tahi 88]      crowd trouble; ..."); um título ("Poule B      for Stade stood]"); a linha só com o resto,
  bem recuada (20 espaços). Fica o texto depois da última lacuna larga ("1º de Agosto  bye      on request of..."). Nas
  14 ligas, isso completou umas 500 notas, acertou a data de ~40 jogos (o "[Jul 15]   failure; award of 0-3" era
  engolido pela nota) e alguns placares dados (nga 2002, cod 2003, cmr 2001, alg 1998/99).
- **"awarded 1-0 to Stade"** (o clube nomeado é o vencedor, mesmo visitante): `oficial()` dá a vitória a ele; também
  "2-0 win (actual score) to JCAT" e "for Bingerville as a 2-0 win". **"against both"/"against them"** (derrota para
  os dois: "awarded a 0-0 loss against them") sai sem placar, sozinho (antes só pelo `CORRIGE`), e o `importar` escreve
  "decidido fora de campo". **"refused to continue"** não é jogo continuado (o `_continuados` juntava o abandonado ao
  replay); jogo "awd" também não entra nessa junção.
- **Campeão em duas fontes:** `wiki_tabelas.campeoes()` lê a lista do artigo da liga (`_LISTA`: arquivo e seção;
  `TEMPORADA_WIKI` para rótulo que as regras não casam). O `importar.py` **para** quando o campeão da lista da RSSSF não é
  reconhecido e põe no log "campeão diferente na Wikipédia" ou "campeão da Wikipédia não reconhecido": toda divergência
  que fica vai para `EXPLICACOES`.
- **Vice:** o `podio()` não move o vice da lista para 2º quando a tabela publicada (de pelo menos um turno) dá outro 2º;
  avisa no log. Ordem pela regra da federação (média, confronto direto) vai em `ORDEM_FINAL`.
- **Nome com número na tabela** ("Factory 36"): o `linhas()` troca por extenso antes do leitor (a linha não era lida).
- **Edição sem campeão** (D-31): sem vice e sem pódio, só a nota.
- **Linha da tabela com os números dos jogos** (erro de digitação da tabela, a Wikipédia confirma os jogos): se os pontos
  mudam, a linha vai para a posição dos pontos, depois das empatadas (`rsssf_africa.reposiciona_pelos_pontos`, no
  `classificacao()` das 13 ligas). Ordem que a página erra sem isso: `ORDEM_FINAL` (Marrocos 2000/01).
- **Data que não existe** ("[Nov 31]", 29/02 fora de ano bissexto): fica sem data, com o motivo na observação; o ogol
  preenche quando tem o jogo (no fim do `acerta_anos`).
- **Nota do jogo que é só uma data** ("Sporting Salé 2-3 Raja Casablanca [Apr 12]", jogo refeito ou adiado): é a data
  do jogo (no `ler()`). Um jogo sem placar com data ("Jasper United  -  Rangers  [May 24]") não é rótulo: a data não passa
  para os jogos de baixo.
- **Rodada parada** (página que para de numerar as rodadas e lista o resto por data): numa rodada o clube joga uma vez;
  quando um clube aparece 3 vezes ou mais na mesma rodada, ela vai até o primeiro clube repetido e o resto fica sem
  rodada (`_solta_rodada_parada`, no fim do `ler()`); o ogol preenche quando tem. Com 2 vezes (jogo refeito) fica.
  Rodada do ogol que não fecha (mais jogos do que cabem) não vale (África do Sul 2005/06, no `importar.py` da rsa-1).
- **Título de grupo** (`_GRUPO`): aceita o local entre parênteses ("Group B (stade de la Kenya, Lubumbashi)"; com ele o
  título não volta à 1ª fase, é grupo da fase em vigor), "zone de développement Est" (grupo "Est") e "Regional group
  Kinshasa" (o "Kinshasa Group" da RD Congo, trocado no `ler_rsssf.py` da cod-1).
- **Clube excluído com os resultados anulados** (`ANULA_CLUBE`): fica no fim da classificação com 0 jogos, a fonte "fora
  da tabela publicada: resultados anulados" e o motivo na observação (`anulados()`, no `importar.py` das 13 ligas).
- **Jogos de outra fonte** (D-61, Wikipédia fr só onde o artigo cita a fonte): em `EXTRAS` com `"fonte"`, `"base"` e
  `"fonte_id"` (Argélia 1974/75 e 1975/76), ou pela tabela de resultados da fr (`Edicao.fr_matriz`, Tunísia 1962/63); a
  coluna `fonte` do jogo diz a fonte, a edição ganha a fonte na lista e um aviso no formato.

**Pontos por empate e por derrota** (recado do agente 1, 24/11): o `edicoes.csv` tem `pontos_empate` e `pontos_derrota`
logo depois de `pontos_vitoria`; preencha só quando não são 1 e 0 (`Edicao.pontos` dá os três; o `importar.py` deixa
vazio quando é 1-0). Egito: sempre 1 e 0; Marrocos 3-2-1 até 1994/95; Tunísia 3-2-1 até 1985/86 e 4-2-1 até 1991/92.

Regra das divergências (Egito, 23/11): quando a tabela da RSSSF e a soma dos jogos não fecham, olhe a tabela do artigo da
temporada na Wikipédia. Se ela fecha com os jogos, o erro é de digitação da RSSSF e a classificação usa os números dos jogos.
Se ela confirma a RSSSF, o relatório aponta o jogo provável, mas **nenhum placar é mudado** só pela tabela. Jogo que falta
numa fonte entra à mão (`EXTRAS`) só quando há outra prova do placar (lista de resultados do clube, notícia).

## 5. Fontes por país (o que já se sabe)

**Egito (`egy-1`):**
- 2000/01 (EGY1-008, 15/12): a página põe o mesmo mandante na ida e na volta em três pares; El-Qanah x Al-Mokawloon
  e Dina Farms x Al-Masry (ida) ficam com o mando do ogol e do transfermarkt (`CORRIGE`); o Al-Ittihad x Sohag fica o da
  página (o ogol não tem o Sohag; o transfermarkt bloqueia o acesso daqui).
- RSSSF: lista de campeões em `tablese/egychamp.html` (não `egypchamp`); uma página por temporada (`egy49` ... `egy99`,
  `egy00` ... `egy09`, `egy2010` ... `egy2026`, pelo ano em que a temporada termina). Faltam as das temporadas não
  terminadas 1954/55, 1970/71, 1973/74 e 1989/90; 2011/12 (`egy2012`) só tem a tabela no abandono.
- ogol: competição `liga-egipcia`, edições de 1948/49 a 2026/27.
- ESPN: não tem a liga egípcia (`egy.1` dá erro 400).
- **Escopo (pesquisa de 23/11):** só a liga nacional, de 1948/49 em diante. Motivos:
  - a liga nacional foi criada por decreto real em 22/10/1948; Wikipédia en e ar, RSSSF e ogol começam aí, e a contagem
    de títulos dos clubes também (Al-Ahly 45, Zamalek 15);
  - o campeonato da U.I.S.S.E. (1912/13 a 1914) era mata-mata, com clubes de colônias estrangeiras (gregos, italianos,
    malteses); a federação atual (1921) **não o reconhece** (RSSSF, `egy1913.html`); o próprio Zamalek o lista como título
    "não oficial";
  - a Liga do Cairo (1922/23 a 1957/58) era regional (havia também as de Alexandria, Canal e Bahary) e é contada à parte.
    Se um dia entrar, é como competição regional própria, não no `egy-1`.
- **1971/72:** a RSSSF chama de 1970/71 a temporada interrompida pela briga em Al-Ahly x Zamalek; o jogo foi em
  24/12/1971 (Kooora; Wikipédia en): é a 1971/72, e 1970/71 não foi disputada.
- **Wikipédia:** há artigo por temporada ("1974–75 Egyptian Premier League") com a tabela final, tirada do site do Dr. Tarek
  Said (um dos autores da RSSSF), em versão mais nova; faltam 1979/80 a 1982/83, 1984/85 a 1986/87, 1988/89, 1989/90 e
  1999/00.

**Marrocos (`mar-1`):**
- RSSSF: lista de campeões em `tablesm/marochamp.html` (39 títulos de 1915/16 a 1954/55 e 70 desde 1956/57).
- **Escopo (pesquisa de 24/11):** entra a era colonial, de 1915/16 a 1954/55 (campeonato do Marrocos da USFSA e, desde 1922,
  da Liga do Marrocos, LMFA). Motivos:
  - a federação marroquina conta esses títulos: em 2015, o site da FRMF anunciou o "18º título do WAC desde 1948" (5 antes
    de 1956 e 13 depois), e o porta-voz disse que o palmarès é contado desde 1916 (TelQuel, 20/05/2015);
  - RSSSF ("Number of Titles: 109, overall, since 1915"), Wikipédia en e fr e o próprio Wydad (22 títulos) contam os
    títulos de antes da independência;
  - era o campeonato do Marrocos inteiro, não uma liga regional (diferente da Liga do Cairo do Egito).
- Ficam de fora: a "Ligue libre" (1946-1956, liga paralela dos clubes marroquinos, que ninguém conta no palmarès) e
  1955/56 (sem competição). 1942/43 (abandonado; a US Marocaine ganhou a Coupe de la Guerre) entra como edição sem campeão.
- Páginas por temporada: `maroAA` (ou `maroAAAA` nos anos 1910 e desde 2010), `maro3944` com 1938/39 a 1944/45. Sem página:
  1917/18 a 1921/22, 1923/24, 1925/26 a 1927/28, 1970/71, 1973/74, 1981/82.
- Tabela de confrontos (matriz) de 1956/57 a 1967/68, 1980/81, 1989/90 e 1990/91: `ler_rsssf.matriz()`.
- Sistema de pontos 3-2-1 (vitória, empate, derrota) até 1994/95; 3-1-0 desde 1995/96 (`Edicao.pontos`).
- ogol: competição `liga-marroquina`; só tem jogos de 2004/05 em diante (antes, vazio). ESPN: não tem (`mar.1` dá 400).
- Wikipédia: artigos "AAAA–AA Botola" de 1956/57 em diante, mas só os de 2002/03 em diante têm tabela (os antigos são
  esboços); "1972–73 Botola" e "1989–90 Botola" redirecionam para o artigo da liga (tabela de todos os tempos: não use).
  Baixe em lote (`baixar_wikipedia.lote`, 50 títulos por pedido): um por um, o limite de ritmo deixa o download em horas.
- 1946/47: a lista de campeões da RSSSF dá a US Marocaine, mas a página da temporada e a Wikipédia dão a USA Casablanca,
  que venceu o desempate do título (`campeao_rsssf` da edição).

**Tunísia (`tun-1`):**
- RSSSF: lista de campeões em `tablest/tunchamp.html` (de 1907; conta 29 títulos de 1921/22 a 1954/55 e 71 desde 1955/56).
- **Escopo (pesquisa de 24/11; o Guilherme autorizou decidir pela pesquisa):** entra a era colonial, desde 1907 (campeonato
  da USFSA até 1920/21 e da Liga da Tunísia de 1921/22 a 1954/55). Motivos:
  - a contagem oficial usada na Tunísia inclui a era colonial: o "34º título" do Espérance em 2024/25 (La Presse de Tunisie,
    Kapitalis, FIFA) só fecha com o título de 1941/42 (33 depois da independência), e o "14º" do Club Africain em 2025/26
    só fecha com os de 1946/47 e 1947/48;
  - a Wikipédia conta desde 1907 ("record of champions since 1907"; as primeiras temporadas, da USFSA); a RSSSF lista desde
    1907 e conta desde 1921. Como no Marrocos (onde a era da USFSA entrou, porque a FRMF conta desde 1916), entra desde 1907.
- Ficam de fora os anos sem competição (1909/10, 1914/15 a 1918/19, 1939/40, 1940/41, 1942/43, 1943/44); 1951/52
  (abandonado) entra sem campeão.
- RSSSF: páginas por temporada `tunAA` (ou `tunAAAA` nos anos 1900-1910 e desde 2009), pelo ano em que a temporada termina;
  na era colonial só há página de 12 anos (`_PAGINAS_COLONIAIS` em `edicoes.py`), quase sempre só com a final. De 1955/56 a
  2002/03, a lista de tabelas finais `tablest/tunhist.html` (seção "1955-56"; `ler_rsssf.secao_hist()`) é a tabela.
- Tabela de confrontos (matriz) de 1968/69, 1970/71, 1977/78, 1980/81, 1982/83 e 1987/88 a 1995/96; em vários anos com o
  nome do clube, não a sigla (`matriz_nomes()`).
- Pontos: 3-2-1 até 1985/86, 4-2-1 de 1986/87 a 1991/92, 2-1-0 de 1992/93 a 1994/95, 3-1-0 desde 1995/96.
- ogol: competição `liga-tunisina`, edições de 1955/56 a 2025/26, mas só com jogos de 2005/06 em diante. ESPN: não tem.
- Wikipédia: artigos "AAAA–AA Tunisian Ligue Professionnelle 1" (ou "... National Championship"), baixados em lote; as
  notas da tabela de confrontos ("match_X_Y_note") explicam resultados dados fora de campo (2025/26).
- 1909/10: a Wikipédia dá um título ao Racing Club de Tunis; a RSSSF diz que não houve campeonato (fica de fora).

**Argélia (`alg-1`):**
- **Escopo (pesquisa de 24/11; o Guilherme aprovou em 24/11):** só o campeonato nacional, de 1962/63 em diante (64
  edições). A RSSSF ("64 títulos; desde a independência") e a Wikipédia (en e fr) contam desde 1962/63, e a contagem dos
  clubes também (o "10º título" do MC Alger em 2026 só fecha sem a era colonial). A era colonial fica de fora: não havia
  campeonato único (ligas regionais de Argel, Orã e Constantine, cujos campeões iam ao Campeonato do Norte da África), e o
  "campeonato da Argélia" de 1957/58 a 1960/61 era do futebol colonial francês, que ninguém conta.
- 2019/20: parado em março de 2020 (Covid); a federação declarou o CR Belouizdad campeão, sem rebaixamento: entra com
  campeão (título oficial), com os jogos até a parada e a observação.
- Nomes: siglas francesas, como os clubes são conhecidos (MC Alger, USM Alger). JS Kabylie = JE Tizi Ouzou = JS Kawkabi;
  CR Belouizdad = CR Belcourt; MC Alger = MP Alger; ES Sétif = EP Sétif; MC Oran = MP Oran. O USM Annaba campeão de
  1963/64 não é o atual (fundado em 1984).
- RSSSF: lista de campeões em `tablesa/algchamp.html`; páginas `alg63` (1962/63) ... `alg99`, `alg00` ... `alg09`,
  `alg2010` ... `alg2026`, pelo ano em que a temporada termina (as `alg1905`, `alg17`, `alg18`, `alg21` a `alg59` são da
  era colonial e não são baixadas).
- ogol: competição `liga-argelina`, edições de 1962/63 a 2026/27. Wikipédia: artigo de toda temporada ("1993–94 Algerian
  Championnat National"; desde 2010/11, "Algerian Ligue Professionnelle 1"); a lista de campeões traz vice, 3º e artilheiro.

**África do Sul (`rsa-1`):**
- Campeão de 1971 a 1995 com a 2ª fonte (NGA1-003, 15/12): o "Palmarès" da Wikipédia fr (`fr_liga.txt`), coluna NPSL
  até 1984 e NSL de 1985 a 1995 (`wiki_tabelas._palmares_fr`); 25 de 25 iguais. Atenção: os `en_1977` a `en_1988`
  baixados são da liga australiana de mesmo nome ("National Soccer League"); não servem para nada aqui.
- **Escopo (pesquisa de 24/11; o Guilherme aprovou em 24/11):** a linha do futebol profissional que a RSSSF ("NPSL/NSL/PSL
  championships, 55, since 1971") e a imprensa contam (Sundowns 18, Chiefs 12, Pirates 10): NPSL 1971-1984, NSL
  1985-1995, PSL desde 1996/97. Fora: as ligas separadas por raça do apartheid (NFL dos brancos, SASL/FPL), a NPSL paralela
  depois de 1985, as NPSL amadoras de 1968 e 1969 e o torneio de transição de 1996 (Coca-Cola Challenge).
- RSSSF: lista em `tablesz/zafchamp.html` (seção "National Champions", uma coluna por liga em cada bloco); páginas `zaf71`
  ... `zaf96` (ano civil), `zaf97` (1996/97) ... `zaf2026`. 1971-1977: a página é da NFL; a NPSL vem no meio (1971, 1974,
  1976) ou nem vem (só o campeão). Até 1995, quase só a tabela final.
- ogol: competição `liga-sul-africana`, edições desde 1996/97, mas só com jogos de 2005/06 em diante.
- Wikipédia: artigos por temporada (48 de 55); o artigo da liga não tem lista de campeões que sirva (desligada).

**Nigéria (`nga-1`):**
- 1995 (RC5-082, 15/12): a nota da D-57 b na observação da edição e na linha do Gombe United (`importar.OBS_LINHA`).
- 2001 (RC5-086, 15/12): a barragem de dezembro (os 4 últimos com os 2ºs da 2ª divisão) fica fora do pacote, como o
  playoff de 1998 (NGA1-002): o trecho é cortado nas linhas 548-576 da `nig01`; 16 clubes; Jigawa, Plateau e Jasper
  sem "rebaixado" (a página diz que ficaram), o Katsina caiu (`SITUACAO_FIXA`).
- **Escopo (pesquisa de 24/11; o Guilherme aprovou em 24/11):** a liga nacional desde 1972, como a liga e a imprensa contam
  (o título de 2025/26 foi o "9º" do Enugu Rangers); fora a Amachree Gold Cup de 1971 (a RSSSF conta), as ligas
  regionais e as copas. 2018 e 2019/20 abandonados, sem campeão.
- RSSSF: lista em `tablesn/nigchamp.html`; páginas `nig72` (a década de 1970 inteira), `nig83` ... `nig99`, `nig00` ...
  `nig09`, `nig2010` ... `nig2026` (sem 1980 a 1982; `nig88` = 1987/88). Temporadas no ano civil até 2007, 2007/08 a
  2011/12, ano civil de 2013 a 2019, depois 2019/20 a 2021/22, 2023 e 2023/24 em diante.
- ogol: competição `liga-nigeriana`, jogos só de 2008/09 em diante; **rotula as temporadas de ano civil pelo ano anterior**
  ("2016/17" = 2017; "2022/23" = 2023): cada edição se liga ao ogol pelo id (`Edicao.ogol_id`), não pelo ano.
- Wikipédia: artigos por temporada só de 2009/10 em diante.

**Gana (`gha-1`):**
- **Escopo (pesquisa de 24/11; o Guilherme aprovou em 24/11):** a liga nacional de 1958 a 2025/26, como a lista da RSSSF,
  sem o campeonato não oficial de 1956 e sem a competição especial do Comitê de Normalização de 2019 (não foi liga; a
  imprensa não a conta: 2021/22 foi o "25º título" do Kotoko). 2018 e 2019/20 abandonados, sem campeão.
- RSSSF: lista em `tablesg/ghachamp.html`; lista de tabelas finais `ghahist.html` (seção = a própria temporada; tabelas só
  até 1987); páginas `gha58` ... `gha99`, `gha00` ... `gha09` (sem `gha06`), `gha2010` ... `gha2026`. "2004/05" é a
  `gha04` e "2005" é a `gha05` ("Ghana 2005/06").
- ogol: competição `liga-ganesa`, mesmo rótulo de temporada que a RSSSF, jogos só de 2008/09 a 2010/11 e de 2015 em diante.

**Mali (`mli-1`):**
- **Escopo (pesquisa de 02/12; o Guilherme aprovou em 02/12):** o campeonato nacional de 1966 a 2025/26 (56 edições),
  como a lista da RSSSF: de 1966 a 1980 entre os clubes de Bamako (só o campeão); desde 1980/81 o Championnat National
  (Ligue 1 desde 2021/22). 1977, 1978, 1993/94 e 2018 sem campeonato; 1990/91 (anulado pelo golpe de Estado) e 2017
  (abandonado) sem campeão. Fora: a era colonial (o "Soudan"), 1960 e 1964 (só numa fonte), 2026/27 (em andamento), a
  copa e a supercopa. A Wikipédia dá o AS Réal em 1990/91 e o Stade Malien em 1993/94: fica a RSSSF.
- RSSSF: lista em `tablesm/malichamp.html` (só o campeão, sem o vice; rótulos de um ano só em 2002, 2004, 2005, 2007,
  2016, 2017 e 2021); páginas `mali81` ... `mali99`, `mali00` ... `mali09`, `mali2010` ... `mali2026` (sem `mali57`, a
  era colonial, e `mali2027`, em andamento). Até 1997/98 só o campeão (e a ordem dos primeiros em seis anos); jogos de
  1998/99 em diante (incompletos até 2000/01); 2010/11 e 2011/12 só a tabela.
- Pontos: 3-2-1 em 1980/81; 2-1-0 até 1991/92; 3-1-0 depois.
- ogol: competição `liga-maliana` (id 673; rotula os anos de um ano só como duas metades: "2002" = "2001/02"); jogos só
  em 2008/09, 2009/10 e de 2019/20 em diante; ligado pelo rótulo (`edicoes._liga_ogol`).
- Wikipédia: "AAAA–AA Malian Première Division" / "AAAA Malian Première Division", tabela de 14 temporadas.

**Seicheles (`sey-1`):**
- **Escopo (pesquisa de 24/12; o Guilherme aprovou em 24/12, opção A em todas as decisões):** a 1ª divisão desde 1979, como a lista da RSSSF (`tabless/seychamp.html`, "45 (of which 1 shared, so 46 winners); since 1979"). Nomes da liga: First Division, Barclays League Division One, Seypearl Premier League e Premier League. São 46 edições: 45 com campeão e a 2020/21 sem campeão, abandonada pela Covid-19. Temporadas: ano civil de 1979 a 2018, sem 1993 (não houve competição), e duas metades de 2019/20 a 2025/26. A sey2020 é a 2019/20 e a sey2026 é a 2025/26. Fora:
  - 1941 a 1978 (campeão desconhecido) e o 1976, que a RSSSF não conta;
  - 2019 e a 2026/27;
  - as copas, a 2ª e a 3ª divisão, o "Premier League Tournament" de 2025/26 e o play-off de acesso ("Promotion/Relegation Playoff"), pela regra da moz-1.
- **Decisões do Guilherme (24/12, opção A):**
  - a era da regionalização (1982 a 1992, times de distrito) e a "classification league" de 1994 entram;
  - 2019 (transição, "no official championship") fica fora;
  - 2002: La Passe campeão e St Michel United co-campeão, na coluna `co_campeao` e sem vice, como no D-07 (`Edicao.co_campeao`, conferido com a lista no `importar.py`);
  - de 2020/21 a 2022/23 entram todas as fases, com o campeão pela fase final;
  - Saint Louis FC, Sunshine SC e Saint Louis Suns United ficam separados, e o Mont Fleuri (1982 e 1984) fica separado do Foresters e do Mont Fleuri FC;
  - os W.O. de 2019/20 com data fictícia ficam sem data (`DATA_FICTICIA` no `ler_rsssf.py`; `SEM_DATA` e `OBS_JOGO` no `explicacoes.py`).
- **De 1979 a 1996 não há jogos:**
  - só o campeão em 13 edições;
  - 1988, 1990, 1995 e 1997 entram como classificação incompleta (`parcial`): 1988 não tem vitórias, empates e derrotas; 1990 vem sem o 10º, "[unknown]"; em 1995 e 1997 há uma linha que não fecha;
  - 1994 só tem a tabela parcial (`tabelas`);
  - "jogos incompletos" em 1997, 1998, 1999, 2001, 2003 e 2016.
- **Pontos:** 2 por vitória até 1994, 3 de 1995 em diante.
- **Casos especiais:**
  - 2009: os playoffs do título e do rebaixamento com a metade dos pontos levada (`TABELAS_CLASS` e `AJUSTE_OBS`, novo no `importar.py`);
  - 2021/22: dois trechos, para tirar o play-off de acesso que fica no meio dos playoffs de baixo;
  - 2021/22 e 2022/23: abaixo da fase final, os clubes vêm pela última tabela de cada um (`RESTO_PELA_ULTIMA`, novo);
  - 2010 e 2021/22: ninguém caiu (`SITUACAO_FIXA`);
  - 2008 e 2016: correções no `CORRIGE`.
- **Grupos:** "Mahé League", "Inner-Island League" e os "Bottom Playoff" viram "Group M/M1/M2/I" no `linhas()`, e o pacote mostra o nome por extenso (`NOME_GRUPO`).
- **Identidade** pelas notas da RSSSF ("were renamed", "merged into", "aka"; ver `clubes_sey.py`). Nomes genéricos levam a cidade ("Red Star de Anse-aux-Pins", "The Lions de Cascade", "Santos de Baie Sainte Anne", "Real Maldives de Anse Etoile") ou, sem cidade, o país ("Rovers (Seicheles)", "Falcons (Seicheles)").
- **ogol** ("Liga Seicheles", competição 1833; o menu vem da edição 184236, com o canonical conferido). Até 2018 o rótulo é o ano anterior e o ano: "2009/10" é a de 2010 (`ROTULO` no `baixar_ogol.py`). 811 jogos casados. O `outras_fontes.casar` ganhou dois passos:
  - o 3º: mesmo par e mesmo placar, sem limite de data;
  - o 4º: o mando trocado, marcado e explicado sozinho no relatório.

  O ogol chama o Saint Louis Suns United de "Saint Louis FC" e o Red Star Defence Forces de "Red Star Anse". Troca o mando em 22 jogos (2012 e 2013), não tem a 3ª rodada de 2012 e repete a 13ª de 2013.
- **Wikipédia:**
  - lista de campeões do artigo fr "Championnat des Seychelles de football", a 2ª fonte do campeão: bate em 45 de 45. A en bate em 44 de 44 e a pt em 35 de 35;
  - os artigos fr de temporada ("Foot classement") são a 3ª fonte da tabela;
  - artilheiros com duas fontes em 2 anos (2006 e 2008).

**Somália (`som-1`):**
- **Escopo (pesquisa de 24/12; o Guilherme aprovou em 24/12, opção A em todas as decisões):**
  - o campeonato nacional desde 1967 (First Division, Somali Football League, Somali Premier League), como a lista da
    RSSSF (`tabless/somachamp.html`, "48 (since 1967); possibly 2 missing"): 48 edições, todas com campeão;
  - temporadas: os rótulos da lista (ano civil de 1967 a 1971, duas metades de 1971/72 a 1980/81, ano civil de 1982 a
    2003); o "2004-06" vira 2004/06; dali em diante, como a lista (`ROTULO_LISTA`);
  - fora: as copas, a 2ª e a 3ª divisões, os torneios entre estados e regiões e as ligas de Puntland e de Jubbaland.
- **Decisões do Guilherme (24/12, opção A):**
  - ficam de fora a era colonial italiana (1933 a 1946/47) e a tutela da ONU (1950/51 a 1959/60);
  - 2002 (sem liga "própria") entra só com o campeão, o Elman;
  - 2004/06 é uma edição só, com os jogos e a tabela final;
  - 2008/09 ("not known") fica de fora;
  - 2003 entra só com a tabela final e 2009/10 só com o campeão (os resultados soltos ficam de fora);
  - Mogadishu City Club = Conis = Banaadir Telecom = Banaadir SC = Mogadishu Municipality;
  - o Heegan e o Somali Police são clubes separados;
  - o play-off do título de 2021 entra como W.O. do Horseed.
- Cobertura das edições:
  - de 1967 a 2002, em 2007 e em 2009/10, só o campeão da lista;
  - 2003 pela classificação incompleta (`parcial`): a página dá os pontos e, entre colchetes, a campanha sem os gols
    ("[14 11  3  0 ?]"), e o `ler_rsssf.linhas` leva isso ao formato da tabela;
  - 2004/06 em dois trechos (2004 e 2006), sem a tabela repetida do topo e sem o amistoso do Elman de maio de 2006; a
    tabela da interrupção fica fora (`TABELAS_FORA`);
  - de 2011 em diante, o trecho começa no último título "First Division" ou "Somali Premier League" dos 40 primeiros
    e acaba nas copas e nas divisões de baixo;
  - 2 pontos por vitória até 1994 (convenção; nesses anos só há o campeão) e 3 depois.
- Casos especiais:
  - 2011 e 2014/15: no play-off do rebaixamento, o perdedor cai (`SITUACAO_FIXA`);
  - 2014/15: um jogo anulado e não refeito;
  - 2021: na tabela, o MCC vem sem o número da posição (`CONSERTA_TEXTO`); o play-off do título, um "awd" sem placar,
    vira W.O. pelo vencedor citado na nota;
  - 2022: três desistências (`ANULA_CLUBE`); o 3-0 dado ao Jeenyo foi anulado (`CORRIGE`);
  - 2004/06: o GASCO desistiu (`ANULA_CLUBE`); a data "[Nov 4?, 2006]" saía em 2004 (`CORRIGE`);
  - 2025/26: a rodada 20 tem "Feb" no lugar de "Jul" (`CONSERTA_TEXTO`).
- Identidade pelas notas das páginas ("were renamed", "returned to their former denomination", "reverted to their former
  name", "aka"; ver `clubes_som.py`):
  - Dekedda = Ports Authority = Ports FC;
  - Sahafi Hotel = SITT Daallo = Sahafi FC;
  - LLPP Jeenyo = Lavori Publici = Jeenyo United = Jeenyo FC;
  - Gasko = GASCO = Kesco;
  - Badbaado = Muqdisho FC (o "Muqdisho FC" de 2015/16, que não é o MCC);
  - Jazeera SC = Mogadishu United = KIGS SC;
  - Madbacadda = National Printing Agency (pelo nome somali, o ogol e a Wikipédia en; a conferir);
  - separados: o Marine Club (1984) e o Dekedda; o Dalsan (2003) e o Horseed;
  - nomes com cidade ou país: Marine Club (Mogadíscio) e Alba (Somália).
- ogol ("Liga Somália", `ogol.com.br/competicao/liga-somalia/2871`):
  - o menu vem da edição 2023/24 (187295), e a ligação edição -> id fica em `edicoes.OGOL_ID`;
  - só têm jogos 2013/14, 2018, 2019, 2019/20, 2021, 2022 e de 2023/24 a 2025/26 (882 casados);
  - a 2024/25 vem um ano antes (`outras_fontes.OGOL_ANO_A_MAIS`);
  - o 3º passo do casamento usa o par de clubes, em qualquer data, para pegar as datas de marcação do ogol;
  - o ogol troca o mando em 2 jogos e tem 29 placares diferentes no returno de 2023/24 (`EXPLICACOES`);
  - a "2020" (154181), que está na competição de Comores, é uma cópia da 2019/20 e fica fora.
- Wikipédia:
  - a lista "Previous winners" do artigo en "Somali First Division" é a 2ª fonte do campeão e bate nas 48 edições (com
    "Gaadiikdka" em 2022 e 2025/26);
  - as tabelas dos artigos de temporada em francês ("Foot classement", lidas por `wiki_tabelas._foot_classement`) são a
    3ª fonte;
  - o artigo pt não serve (rótulos deslocados).

**Djibuti (`dji-1`):**
- **Escopo (pesquisa de 24/12; o Guilherme aprovou em 24/12, opção A em todas as decisões):** a 1ª divisão (Championnat
  National de 1ère Division, hoje Djibouti Premier League), como a lista da RSSSF (`tablesd/djichamp.html`, "Number of
  Known Titles (36; since 1987)"): 36 edições de 1987 a 2025/26, todas com campeão. Rótulos da RSSSF: ano civil em 1987,
  1988, 1991, 1994, 1995 e 1996; duas metades de 1996/97 em diante ("1996" e "1996/97" são edições diferentes). Fora:
  1989, 1990, 1992 e 1993 (não disputados), a 2026/27, a Super Ligue de 2017 a 2019 (pós-temporada entre os 5 primeiros),
  a Coupe du 27 Juin, a supercopa e a 2ª e a 3ª divisões.
- **Decisões do Guilherme (24/12, opção A em todas):** os campeões de 1996/97 (FAD), 1997/98 (CDE) e 1999/00 (AS Boreh)
  pela RSSSF e pela Wikipédia en (as Wikipédias fr e pt dão outros); CDE (CDE-Colas, CDE/Arta, Arta/SIHD) = AS
  Arta/Solar7; FNS = FNP = Police Nationale; o FC Arta (FC Arta/SIHD, de 2024/25) é outro clube; o jogo combinado FC Arta
  x Garde Côtes de 2024/25 entra como derrota para os dois (o 1-2 de campo na observação).
- De 1994 a 1999/00 não há página: só o campeão da lista. 1988 só o campeão; 1991 só a tabela final (`Edicao.tabelas`).
  Classificação incompleta da página (`Edicao.parcial`, lida pelo `parcial()` do `ler_rsssf.py`): "Champions: X  19
  points" (1987), o topo da tabela (2000/01, 2002/03, 2008/09, 2009/10), "Runners-up:" (2006/07), "finished 2nd" e
  "finished 4th" (2007/08) e as listas "Participants:" / "Other participants" (1987, 2000/01, 2001/02); `Edicao.participantes`
  dá os outros clubes de uma tabela do meio da temporada (2003/04, 2005/06) ou da lista de jogos sem resultado (2004/05).
  Os participantes sem posição vêm depois das posições da página e ocupam as que sobram, com a observação "participante"
  (como no tog-1); o 2º que é só participante não é vice. "Jogos incompletos" de 2000/01 a 2007/08 e em 2010/11. 2 pontos
  por vitória até 1991; 3 de 2000/01 em diante.
- Casos especiais: 2019/20 (parada de março a julho de 2020; as rodadas 13 a 18 de 29/07 a 05/09); 2022/23 (a Police
  Nationale desistiu antes de começar: 9 clubes, 72 jogos; Dikhil x SDC Group dado 0-3); 2024/25 (W.O. duplo e -3 do
  Garde Côtes, com a nota inteira da Commission d'Appel); 2025/26 (três 0-3 por "dns" e -3 do AS Arta/Solar7 e da Garde
  Républicaine). As tabelas de 2011/12 a 2025/26 fecham com os jogos (0 divergências).
- Identidade pelas notas da lista e das páginas (ver `clubes_dji.py`): SID = Poste de Djibouti ("changed name"); Garde
  Républicaine = Guelleh Batal; Total = Jeunesse Espoir; AS Espérance Sportive Djibouti = Bahache/Université; ACS
  Hayableh = Académie CS/CNSS; Institut Saoudien = Institut/ETP; Fratacci = FC Barwaqo; SDC Group = Hôpital de Balbala;
  FC Kartileh = Al-Gamil = Kartileh DjibSat (a conferir). Separados: FC Kartileh e AS Kartileh/UCIG, Fratacci e AS
  Barwaqo, OCDE e CDE, ONED e ONEAD. Os nomes genéricos levam "de Djibouti" (AS Port, Gendarmerie Nationale, Garde
  Républicaine, Force Nationale de Police, Aéroport, Total, Garde Côtes, Sheraton Hôtel, Q5).
- ogol ("Liga Jibuti", `ogol.com.br/competicao/liga-jibuti/2870`; o menu vem da página da edição 2025/26, id 215489):
  tudo em duas metades (o "1986/87" é o 1987 da RSSSF); só 2013/14 e de 2017/18 a 2025/26 têm jogos. Devolve páginas de
  outra competição (repetir com pausa; o cache foi semeado com as páginas certas da pesquisa). Chama o Horizon Djibouti de
  2013/14 de "Onead" (regra no `clubes_dji.py`); troca o mando em 4 jogos; datas semanas antes ou depois e 0-0 no lugar do
  placar (sobretudo 2023/24): casado por um 3º passo no `outras_fontes` (o mesmo par com o mesmo mando, que só acontece uma
  vez na liga). Wikipédia: a lista "Wins by year" do artigo en "Djibouti Premier League" (2ª fonte do campeão: bate em 35
  de 35; falta a 2025/26), a lista "Top goalscorers" (artilheiros com duas fontes em 2008/09, 2009/10 e 2013/14) e os
  artigos de temporada de 2015/16 a 2022/23; as listas fr e pt divergem em 1996/97, 1997/98 e 1999/00 (`EXPLICACOES`).

**São Tomé e Príncipe (`stp-1`):**
- **Escopo (pesquisa de 24/12; o Guilherme aprovou em 24/12, opção A em todas as decisões):** a fase nacional do campeonato (a final entre o campeão da ilha de São Tomé e o de Príncipe) desde a independência, como a lista da RSSSF (`tabless/saotomechamp.html`, "since independence", "Number of Titles (40)", "includes 1975/76"): 40 edições, de 1975/76 a 2026, todas com campeão.
  - Rótulos como a lista: duas metades de 1975/76 a 1994/95 e em 2002/03, 2006/07, 2009/10 e 2021/22; ano civil no resto.
  - Fora: a era colonial (1935 a 1974); os anos sem disputa (1982/83, 1986/87, 1991/92, 2002, 2005, 2006, 2008 e 2020); 1997 ("not awarded"); as ligas das ilhas, a Taça Nacional, a Supertaça e os torneios.
- **Decisões do Guilherme (24/12, opção A em todas):**
  - a era colonial fica de fora;
  - só a fase nacional;
  - 1975/76 (experimental) entra, sem jogos;
  - 1997 fica de fora;
  - as 13 edições sem final só com o campeão (e o vice da lista em 1978/79 e 1980/81);
  - rótulos da RSSSF;
  - 2009/10 com o 3-1 da final abandonada ("result stood");
  - 1998 com a final da lista, sem data;
  - um clube só para os vários nomes (decisão 9).
- **Leitura:**
  - trechos pela seção da página (`ler_rsssf.secao` e `FIM_SEMPRE`): começa depois do "Campeonato Nacional" sozinho na linha ou do "21st National Championship" (2001), ou na "Final [...]" do topo (2002/03, 2004 e 2006/07); acaba na liga de São Tomé ou de Príncipe, na 2ª divisão, na Taça, na Supertaça ou nos torneios;
  - uma fase só, "Final" (`FASES`: "Final", "First Leg", "Second Leg", "National Title Playoff");
  - nas edições de duas metades, as datas vão para o ano do fim; o ano escrito na página fica (2004: 16/04/2005);
  - 1998 pela lista (`EXTRAS`, sem data, com o campeão como mandante e o mando desconhecido na observação);
  - as edições sem jogos entram por não ter trecho;
  - 2 pontos por vitória até 1994/95, 3 de 1996 em diante;
  - o artilheiro pela contagem só entra com 2 gols ou mais (como nas Comores).
- **Casos especiais (`explicacoes.py`):**
  - 2009/10: a final foi abandonada aos 56' a 3-1 e o resultado valeu: entra como jogo normal, com a nota;
  - 2014: título pelo gol fora (2-2 no agregado);
  - 2023: título nos pênaltis (6-5);
  - 2024: a 2ª mão é 23/10 na RSSSF e 26/10 no ogol (fica a da RSSSF);
  - 2001: "[Kabagema]" para os dois gols da 1ª mão (fica em gols_texto).
- **Identidade** (ver `clubes_stp.py`):
  - GD Sundy = FC Sundy = GD da Roça Sundy = Desportivo (de) Sundy;
  - FC Porto Real = Desportivo Porto Real Nova Geração (2014);
  - Sport Operário e Benfica = Os Operários = Operário(s);
  - Andorinha SC = Andorinhas SC;
  - Bairros Unidos FC = Caixão Grande;
  - Desportivo 6 de Setembro = Desportivo Militar 6 de Setembro;
  - Agrosport = Agro-Sport = Monte Café (ogol);
  - a região é a ilha;
  - nomes distintos por colisão: "CD Guadalupe" (crc-1), "Santana FC" (bra-ap-1) e "Desportivo 1º de Maio" (ang-1).
- **ogol** ("Liga São Tomé e Príncipe", `ogol.com.br/competicao/liga-sao-tome-e-principe`; o seletor vem da página da edição 2026, `/edicao/campeonato-santomense-2026/207868`):
  - rótulos pelo ano civil ("2009" = 2009/10, "2022" = 2021/22: `_OGOL_ROTULO`);
  - só tem jogos da final de 2013 em diante, menos 2014, 2015 e 2017: 18 jogos, todos casados, sem mando trocado e sem placar diferente;
  - de 2024 a 2026 o calendário traz também a liga de São Tomé (cerca de 190 jogos);
  - a 2ª mão de 2023 vem com a data 0000-00-00.
- **Wikipédia:**
  - a lista "Since independence" do artigo en "São Tomé and Príncipe Championship" (rótulo pelo ano do fim; de 1977 a 2025) e o palmarès do fr "Championnat de Sao Tomé-et-Principe de football" para 2026: 2ª fonte do campeão, bate em 39 de 39 (1975/76 não está em nenhuma);
  - sem artigos de temporada (tratam das ligas das ilhas) e sem lista de artilheiros.

**Eritreia (`eri-1`):**
- **Escopo (pesquisa de 24/12; o Guilherme aprovou em 24/12, opção A em todas as decisões):**
  - o campeonato desde a independência, como a lista da RSSSF (`tablese/eritchamp.html`, "since independence"; "Number
    of Titles (25, since 1995; ...)") e a Wikipédia en ("Eritrean Premier League"): 25 edições, todas com campeão;
  - o campeonato é a liga da Zona Central (Zoba Maekel), que valeu como nacional na maior parte dos anos, o National
    Championship de 2004/05 e de 2006, e o Eritrean Club Championship entre os clubes das regiões de 2024 em diante;
  - fora: as copas, a 2ª divisão e os torneios regionais.
- **Decisões do Guilherme (24/12, opção A em todas):**
  - rótulos como o título da página da RSSSF; nos anos sem página até 2004, as duas metades deduzidas do ano final da
    lista (1994/95, 2001/02, 2002/03 e 2003/04); depois, o ano civil (2010, 2014, 2023). O `ROTULO_LISTA` leva o ano da
    lista ao rótulo e vale também para a Wikipédia ("2019" é a 2018/19);
  - 2006 com o campeão nacional (Al-Nasr de Keren) e sem jogos, sem o Central Region Championship;
  - 1994 e 2020 fora, com o campeão "not known";
  - 2024, 2025 e 2025/26 só com o Eritrean Club Championship, sem a Maekel League e sem o play-off de qualificação de
    2026;
  - o Red Sea é o Key Baher do `eth-1`;
  - fora a era colonial e os títulos "as part of Ethiopia".
- **Trechos** por linha (`_TRECHOS` em `edicoes.py`), com o fim explícito (a copa vem logo depois):
  - classificação incompleta da página (`Edicao.parcial`, lida pelo `ler_rsssf.parcial` da liga): 2006/07 (a tabela de 11
    de outubro, jogos e pontos), 2008 (a tabela final inteira, porque a linha do Al-Tahrir não soma e o leitor comum a
    recusava), 2009 (só o saldo), 2018/19 (só os pontos) e 2025 (o "Final Ranking", só a posição);
  - 1995/96 e 1996/97: a tabela da página é a soma dos jogos conhecidos e é a classificação;
  - `SO_CAMPEAO` em 2000/01 e 2012; `SEM_VICE` (no `importar.py`) em 1995/96, 1996/97, 2006/07 e 2018/19;
  - `NUM_CLUBES` pelos participantes da página em 1997/98 a 2000/01, 2013 e 2024;
  - `ANO_DAS_DATAS` em 2006/07 (2007), 2018/19 (2019) e 2025/26 (2026);
  - 3 pontos por vitória em todas as tabelas.
- **Casos especiais:**
  - 2024: os grupos saem da lista de participantes (`GRUPOS_POR_LISTA`, pelo nome de exibição: a lista diz "Adikieh");
  - 2025/26: os grupos saem das tabelas (`GRUPO_PELA_TABELA`);
  - no mata-mata, a rodada fica vazia;
  - `ORDEM_FINAL` em 2025 (o 3º lugar) e 2025/26 (o pódio); o `parcial_class` da liga aplica o `ORDEM_FINAL`;
  - 1996/97: o "[abd]" vira jogo abandonado (`CORRIGE`); 2018/19: a "Round 10? [results reported Jun 5]" sai
    (`CONSERTA_TEXTO`);
  - 2004/05: 6 linhas que diferem só nos gols, sem terceira fonte (`EXPLICACOES`).
- **Identidade** pelas notas "aka" (ver `clubes_eri.py`): Key Baher = Red Sea = Keih Bahri e Asmara Brewery = Brewery =
  Asmara Bira/Berra/Beer, os mesmos nomes do `eth-1`; Al-Tahrir = Police; Awet = Eritrea Shoe Factories; Food Factory =
  F.P.; Kinfi = Air Force = Haile Ayer; Mdlaw Megbi = Megbi; Al-Nasr de Keren = Alneser.
  - Juntados pela grafia (pendência): Edaga Hamus, Geza Banda, Akria, Maitemenai e o "Anseba" de 2025 e 2025/26.
  - Separados: o Denden e o Denden de Keren; o "Asmara" (2004/05) e o Asmara Brewery.
  - Nomes genéricos com a cidade ou o país: Al-Nasr de Keren, Al-Hilal (Eritreia), LaSalle (Eritreia), City Center de
    Asmara e Chemical de Asmara.
  - Regiões: as seis zonas (Maekel, Anseba, Debub, Gash-Barka, Mar Vermelho Setentrional e Meridional).
- **ogol:** não tem a liga. A página do país só liga a "Taça da Eritrea"; o `baixar_ogol.py` confere isso e grava o
  `edicoes.json` vazio, e o `outras_fontes.ogol` não casa nada.
- **Wikipédia:** a lista do artigo en é a 2ª fonte do campeão e bate em 25 de 25. As listas fr e pt (`WIKI_OUTRAS`)
  divergem só em 2006 (Adulis); a fr não tem a 2025/26 e a pt para na 2018/19. O artigo de temporada da 2018/19 só tem os
  pontos. Não há lista de artilheiros.

**Chade (`cha-1`):**
- **Escopo (pesquisa de 24/12; o Guilherme aprovou em 24/12, opção A em todas as decisões):** o campeonato nacional
  (Championnat National, LINAFOOT, Championnat National Intégral), como a lista da RSSSF (`tablest/tsjachamp.html`,
  "Number of Titles (32 known)"): 34 edições, 32 com campeão e 2016 e 2017 sem campeão (abandonadas). Rótulos como a
  lista: duas metades até 2000/01, ano civil de 2005 a 2008, 2009/10, 2013, 2014/15 (a LINAFOOT 2015), ano civil de 2016
  a 2023 e 2025/26. Fora: as copas, a supercopa, a 2ª divisão e as ligas regionais (a de N'Djaména ou do Chari-Baguirmi
  e as zonas das "Regional Leagues").
- **Decisões do Guilherme (24/12, opção A em todas):**
  - ficam fora 2010, 2011, 2012 e 2014 (só a liga de N'Djaména, que a Wikipédia en conta como nacional);
  - ficam fora 2001/02 e 2002/03 (campeão desconhecido), 2003/04 (não disputado), os outros anos "unknown" e os não
    disputados (1978 a 1986, 2021, 2024 e 2025);
  - 2016 e 2017 entram sem campeão: em 2016 a Zona de N'Djaména da 1ª fase; em 2017 as zonas e a fase final até o
    abandono;
  - os títulos antigos (que a RSSSF diz serem talvez da liga de N'Djaména) entram como a lista os dá, só com o campeão;
  - 2019 com as datas da RSSSF (o ogol tem o mesmo dia em outubro);
  - 2014/15 com o campeão, os 14 resultados conhecidos e a classificação só com os pontos (`parcial`);
  - homônimos de cidades diferentes separados, com a cidade no nome;
  - de 2018 a 2023, a RSSSF é a base e o ogol a conferência.
- Só o campeão de 1961/62 a 2008 (23 edições; páginas da RSSSF só de 2002 em diante). Trechos por linha em `_TRECHOS`
  (`edicoes.py`) para 2009/10, 2013, 2014/15, 2016 e 2017; de 2018 em diante, a página inteira desde o título da fase
  nacional. `ANO_UNICO` na 2014/15 (jogada em 2015) e `INICIO_TEMPORADA` na 2025/26 (13/12/2025, um jogo da 3ª rodada
  adiantado).
- Casos especiais:
  - 2017: a "Poule A" da Zona 2 sai (`CONSERTA_TEXTO`), as Zonas 2 e 3 e os "moved match" ficam sem rodada
    (`SEM_RODADA`), o play-off da Zona 2 sem data (`CORRIGE`); o Gazelle (excluído) depois dos 11 da fase final;
  - 2016: o título "Zone de N'Djaména" virava o grupo "DE" (`CONSERTA_TEXTO`);
  - 2018: a disputa do 3º lugar ("Disputa do 3º lugar") e a `ORDEM_FINAL` (Tourbillon 3º);
  - 2020: a tabela do grupo B é a da 4ª rodada (`TABELAS_FORA`) e a ordem dos dois grupos vai na `ORDEM_FINAL`.
- Identidade pela cidade (o nome de exibição é "<clube> de <cidade>"; ver `clubes_cha.py`):
  - "AS Coton Tchad" é o de Moundou em 2017 e o de N'Djaména nos outros anos;
  - "Foullah Edifice" é o de Moussoro na 2025/26;
  - "AS Santé" é o de Abéché na 2025/26;
  - AS Lycod = Lycot = Aslycod, Eléphant de Zakouma, Scorpion de Faya e AS Commune de Kélo (= AS Mairie de Kélo) são um
    só.
- ogol ("Campeonato do Chade", `ogol.com.br/competicao/campeonato-do-chade`; o menu vem da página da edição 2023, rótulo
  do ano do fim):
  - os jogos de 2013 (a final) e de 2018 a 2023;
  - não tem a 2014/15 nem a 2025/26; a 2016 vem vazia;
  - 2019 com o mês errado (outubro), casado pelo 3º passo do `outras_fontes` (par e placar);
  - troca o mando da final de 2020;
  - em 2022 chama o Gazelle de Sarh e o Espoir de Guéra de "Gazelle FC" e "Espoir De Bongor", com os códigos dos
    outros (regras de 2022);
  - 0-0 em três jogos que a RSSSF dá como não jogados ou sem resultado (2020).
- Wikipédia:
  - as listas de campeões do en "Chad Premier League" e do fr "Championnat du Tchad de football" (2ª e 3ª fontes do
    campeão: batem em 32 de 32);
  - artigos de temporada en de 2015 a 2020 ("<ano> LINAFOOT (Chad)") e fr de 2025-2026 (3ª fonte da tabela);
  - a tabela en de 2014/15 não fecha;
  - nenhum artilheiro com duas fontes.

**Maurício (`mri-1`):**
- **Escopo (pesquisa de 24/12; o Guilherme aprovou em 24/12):** o campeonato de Maurício (First Division, Super League, Premier League, Barclays League) desde 1935, como a lista da RSSSF (`tablesm/maurichamp.html`, "Number of Titles (81 of which 1 shared)") e as Wikipédias en, fr e pt, que dão os mesmos campeões. São 82 edições: 80 com campeão e 2019/20 e 2020/21 sem campeão. Temporadas como os rótulos da lista: ano civil de 1935 a 1976; duas metades de 1976/77 a 1998/99; 2001 (de nov/2000 a set/2001, com `ano_inicio` 2000), 2002 e 2003; duas metades de 2003/04 a 2008/09; 2010 e 2011; duas metades de 2011/12 a 2022/23; 2024; 2024/25 e 2025/26. Ficam fora as copas, a 2ª divisão, Rodrigues e as ligas regionais.
- **Decisões do Guilherme (24/12, opção A em todas):**
  - a era colonial entra (a mesma liga desde 1935);
  - 1957 entra com os dois campeões (`CO_CAMPEOES` no `ler_rsssf.py`, coluna `co_campeao`, sem vice);
  - 1970 ("no competition (other source: FC Dodo)") fica fora, como os outros anos sem competição, 2000 e 2021/22;
  - 2019/20 e 2020/21 entram sem campeão (`Edicao.cancelada`), com a tabela da interrupção;
  - os clubes refeitos na reorganização de 2000 ficam separados dos de antes;
  - o Maurice Espoir (sub-21) e o CTNFB sub-19 (2010) entram como clubes;
  - 2007/08 fica sem os jogos do Olympique de Moka (`ANULA_CLUBE`);
  - a RSSSF é a base dos jogos e o ogol serve para conferir.

  Pela regra da moz-1, ficam fora os play-offs de acesso com clubes da 2ª divisão (1997/98, 2004/05, 2005/06 e 2014/15, pelos `trechos`); em 2004/05 os rebaixados vão por `SITUACAO_FIXA`.
- **O que cada período traz:**
  - de 1935 a 1981/82 e nas temporadas sem página só há o campeão da lista (46 edições, com `num_clubes` vazio);
  - 1982/83 tem só a ordem e os pontos (`Edicao.parcial`);
  - 1985/86 e 1993/94 têm um jogo cada (`SO_CAMPEAO`; o vice de 1985/86 vem da página por `VICE_PAGINA`);
  - 1988/89, 1990/91, 1992/93, 1994/95 a 1996/97, 2011 e 2011/12 têm só a tabela (`Edicao.tabelas`);
  - 1997/98 tem a 1ª fase só com as rodadas 1 a 7 e a tabela só com jogos e pontos (classificação incompleta), e o topo vem pela Super League (`ORDEM_FINAL`, aplicado também no `parcial_class`).
- **Pontos:** 2 por vitória até 1993/94 e 3 de 1994/95 em diante. Os pontos de 1994/95 não fecham com nenhum sistema; a observação vem do `OBS_AJUSTE`.
- **Casos especiais:**
  - 2001: duas tabelas; a divulgada é a classificação (`TABELAS_CLASS`);
  - 2004/05 e 2005/06: a Super League dá do 1º ao 8º e a fase preliminar do 9º ao 12º (`TABELAS_CLASS`);
  - 2015/16: o 5-0 abandonado que valeu entra por `CORRIGE`;
  - divergências pequenas sem terceira fonte em 2002, 2003, 2005/06 e 2006/07, explicadas em `EXPLICACOES`.
- **Identidade** pela lista e pelas notas da mauri01 (ver `clubes_mri.py`):
  - Cadets Club = Hindu Cadets; Scouts Club = Muslim Scouts Club;
  - os clubes de depois de 2000 ficam separados dos de antes, menos os que não mudaram de nome: US Beau-Bassin/Rose Hill, Maurice Espoir e Faucon Flacq SC (= Faucon SC de Curepipe = Faucon Noir), este separado dos Faucons de 1949 a 1958;
  - nome genérico leva a cidade ou o país: "Police Club de Port-Louis", "Garrison (Maurício)".
- **ogol** ("Campeonato das Maurícias", `ogol.com.br/competicao/campeonato-das-mauricias`): as edições com jogos são de 2016/17 em diante, sem a 2019/20 (`ROTULO` no `baixar_ogol.py`; os rótulos não seguem a RSSSF: "2023/24" é a 2024, "2025" é a 2024/25). O que ele tem de diferente:
  - devolve páginas de outra competição; o canonical é conferido e o download repete com pausa;
  - troca o mando em 4 jogos (2016/17 e 2024);
  - dá a data marcada dos jogos adiados (2017/18 e 2018/19) e o ano anterior em 5 jogos de 2017/18, que são casados pelo 3º passo do `outras_fontes`;
  - em 2024/25 dá 0-0 em 11 jogos e o placar ao contrário em 5 (`EXPLICACOES`).
- **Wikipédia:**
  - a lista "Previous winners" do artigo en "Mauritian Premier League" é a 2ª fonte do campeão e bate em 80 de 80;
  - a lista "Top goalscorers" dá os artilheiros com duas fontes em 10 anos (`ARTILHEIROS_2`);
  - os artigos de temporada en (2010, 2011, 2015/16 a 2018/19) e fr (1982/83 a 2025/26, tabelas "Foot classement") são a 3ª fonte da tabela.

**Sudão do Sul (`ssd-1`):**
- **Escopo (pesquisa de 24/12; o Guilherme aprovou em 24/12, opção A em todas as decisões):** o campeonato nacional
  desde a independência (9/7/2011), como a lista da RSSSF (`tablesz/zsoedhonours.html`, "Number of Titles (10)"): 10
  edições, de 2013 a 2025/26, todas com campeão. Até 2024 é a fase nacional entre os campeões regionais: o "Championship
  Tournament" (2013), a "Premier League" (2014, 2015), a "Champions League" (2017 a 2019) e a "South Sudan National League"
  (2023, 2024). De 2025 em diante é a South Sudan Premier League, com 14 clubes. Temporadas: ano civil de 2013 a 2025; a
  2025 foi de dez/2024 a mai/2025 (ano_inicio 2024). A 2025/26 é em duas metades. Fora: as ligas regionais, as copas, o
  "South Sudan Tournament 2013" e a National League de 2026 (hoje a 2ª divisão).
- **Decisões do Guilherme (24/12, opção A em todas):** ficam fora o torneio de 2011/12 ("unofficial") e 2020 (cancelado
  antes da fase nacional), como 2012, 2016, 2021, 2022 e a 2026/27. Entra só a fase nacional. 2024 entra com o
  El-Merriekh de Bentiu e os 24 jogos (a Wikipédia en: "not held"). A edição de dez/2024 a mai/2025 é a "2025". 2013, 2014
  e 2015 entram com os jogos que houver. O jogo extra de 19/10/2018 fica fora (`CORRIGE`). Os clubes de Abyei ficam SSD.
- Trechos pela seção da página (`ler_rsssf.secao`: o último título da 1ª divisão dos 40 primeiros; `FIM_SEMPRE`: a copa,
  a supercopa, o torneio de agosto de 2013, as ligas regionais, a National League de 2026). "bye" e jogo sem resultado
  (" - ") saem no `linhas()`. Em 2014 as rodadas das duas zonas vêm juntas: o grupo sai de `GRUPO_DO_CLUBE`. "Jogos
  incompletos" em 2013, 2014 e 2015; sem vice em 2013 e 2014 (`SEM_VICE` no `importar.py`). 3 pontos por vitória em
  todas as edições.
- Casos especiais:
  - 2018: "Group A-A" e "A-B" viram A1 e A2; o desempate do A2 e a final do grupo A são fases (`Edicao.fases`).
  - 2025/26: Bentiu City x Kator, 3-5 em campo, dado 2-0 (`CONSERTA_TEXTO`); Atlabara x Kator de 23/01 anulado e
    repetido (`CONSERTA_TEXTO` e `CORRIGE` com "sem_oficial", novo no `ler_rsssf.ler`); a nota desse jogo continua na
    linha de Bentiu City x Holy Family, que o leitor marcava como anulado (`CORRIGE`).
  - 2017: os autores da final com o placar parcial (`CONSERTA_TEXTO`).
- Identidade pelas notas das páginas ("aka", a lista da MTN Cup de 2015; ver `clubes_ssd.py`): Tiger de Kuajok = Tiger
  United; Aweil United = 22 Brothers (vira "Twenty-Two Brothers" no `linhas()`: o leitor recusa nome que começa por
  número); Lizira Super Star = Super Star (Yei); Al-Malakia de Juba = Malakia SC. Pelo código do ogol: Al-Salam de Wau =
  Salaam FC (Wau) e Al-Merikh de Renk = El-Merriekh (Renk). Todos os Salam, Merikh, Malakia, Olympic, Tahrir e Imatong
  levam a cidade; "Volcano de Torit" também, por causa do "Volcano" do ken-1.
- ogol ("Campeonato Sudão do Sul", competição 3455; o seletor vem da edição 184197; o calendário vem pela URL com o slug e
  o canonical conferido, como na les-1). Os rótulos são de duas metades, um ano antes da RSSSF ("2012/13" = 2013); o
  "2025/26" é a 2025, sem jogos. Os jogos de 2017, 2019 e 2023 e as finais de 2015 e 2018 dão 62 casados e nenhum mando
  invertido. Divergências: a final de 2015 (1-0) e os pênaltis de 2018 (6-7). O ogol chama o Aweil United de 2019 de "Aweil
  Star" e o Al-Merikh de Abyei de 2017 de "Abyei City" (regras de ano no `clubes_ssd.py`), e põe 0-0 num jogo sem
  resultado de 2019 (`EXPLICACOES`).
- Wikipédia:
  - a lista "Palmarès" do artigo fr é a 2ª fonte do campeão e bate em 10 de 10;
  - as listas do en ("South Sudan National League" e "South Sudan Premier League") batem em 9 de 10 (falta a 2024) e a
    do pt em 5 de 6 (2014 "não houve"), e vão para o relatório;
  - a tabela do artigo en "2024–25 South Sudan Premier League" é a 3ª fonte; a do 2025–26 parou em 11/03/2026 e não é
    usada;
  - artilheiros com duas fontes: nenhum.

**República Centro-Africana (`cta-1`):**
- **Escopo (pesquisa de 24/12; o Guilherme aprovou em 24/12, opção A em todas as decisões):**
  - a liga da lista principal da RSSSF (`tablesc/cafrchamp.html`, "since independence"; a Ligue de Bangui desde 2009), de 1968 a 2024/25: 52 edições, 49 com campeão e 1998, 2002 e 2019/20 sem campeão;
  - rótulos como as páginas: ano civil até 2012, mais a 1993/94, e duas metades de 2013/14 em diante, menos a 2016 (`ROTULO_LISTA` em `edicoes.py`: o "1994" da lista é a 1993/94 e o "2019" é a 2018/19);
  - fora: 1958 (era colonial), 1969, 1970, 1972, 1987 e 2007 (campeão desconhecido), 2013 (cancelada), 2014/15 ("not held"), as copas e a 2ª divisão.
- **Decisões do Guilherme (24/12, opção A):**
  - de 2020/21 a 2023/24 a cta-1 é a Ligue de Bangui; o Championnat National (lista à parte da RSSSF, 2021 a 2024) fica de fora;
  - 1998 entra sem campeão e sem dado; 2002 entra sem campeão, com o único jogo;
  - a Super Ligue 2025/26 espera a cafr2026;
  - 2020/21 com os dois grupos e o playoff Red Star x DFC8 (fase "Final");
  - 2003 e 2001 com o campeão declarado da lista.
- **Trechos e classificação:**
  - os trechos vêm por linha em todas as edições: de 2020/21 em diante as páginas põem o Championnat National antes da Ligue de Bangui;
  - 24 edições só com o campeão;
  - o topo da página (`parcial`) em 1981, 1982, 1984, 2000, 2004, 2006, 2011, 2013/14, 2015/16, 2016 e 2016/17;
  - só a tabela final (`Edicao.tabelas`) em 2017/18 e 2023/24;
  - `SO_CAMPEAO` onde a página só tem tabelas do meio da temporada ou poucos jogos (1993/94, 2001, 2002, 2003, 2009, 2012, 2018/19);
  - `NUM_CLUBES` dá o número de clubes da página;
  - as tabelas do meio da temporada saem por `TABELAS_FORA`;
  - 2 pontos por vitória até 1993/94, 3 de 2003 em diante.
- **Datas:**
  - 1993 começou em 24/12/1992 (`JANELA`, novo no `ler_rsssf.py`);
  - 2015/16 começou em 14/04/2015 (`INICIO_TEMPORADA`);
  - 2018/19 foi jogada toda em 2019 (`ANO_UNICO`).
- **Casos especiais:**
  - 2002: o W.O. do Anges de Fatima (`CORRIGE` wo_v);
  - 2003: os grupos da 8ª rodada e o W.O. do ASCOM trocado pelo jogo remarcado (`CORRIGE`);
  - 2013/14: o jogo mandado repetir (`CORRIGE`);
  - 2015/16: a linha do Olympique Réal que não fecha ("[10 losses?]"), lida pelo `parcial`, com a tabela partida em `TABELAS_FORA`;
  - 2015/16 e 2017/18: as linhas que não fecham explicadas por `OBS_CLASS`;
  - 2011: o vice só na 2ª posição;
  - 2019/20: os "bt N.N." ficam de fora (`EXATOS`).
- **Conferência:**
  - as tabelas de 1993, 1993/94, 2021/22 e 2024/25 fecham com os jogos;
  - nas edições incompletas, as tabelas do meio da temporada fecham com os jogos de antes delas, numa conferência à parte (`EXPLICACOES`);
  - 2020/21: a tabela de resultados conhecidos do grupo B difere só no FC FDS x JS Boeing.
- **Identidade** pela RSSSF e pela decisão (`clubes_cta.py`):
  - Olympique Réal = Réal Olympique Castel;
  - Stade Centrafricain = SCAF Tocages;
  - Sporting Club de Bangui = Publique Sportive Mouara = Sporting Moura;
  - FC FDS = FACA;
  - Anges de Fatima = ASDR;
  - ECB = Espoir Club de Bégoua;
  - os nomes genéricos levam a cidade: "Red Star de Bangui", "FC FDS (Bangui)", "CA Bangui" e "ASCOM Bangui" (há um ASCOM no mar-1).
- **ogol** ("Campeonato da Rep. Centro Africana"; o menu vem da página da competição, 47 edições, com os rótulos deslocados):
  - só a edição "2004" (id 91777, slug "2003-04") tem jogos da liga: os 3 da fase final de 2003;
  - o `baixar_ogol.py` pede pelo slug e confere o canonical;
  - no `outras_fontes.py` da liga, o passo "par e placar a qualquer distância" vem antes do dos 10 dias; sem isso, o 5-0 do ogol casava com o 3-1 do grupo.
- **Wikipédia:**
  - a lista "Previous winners" do en é a 2ª fonte do campeão e bate em 48 de 48;
  - a "Palmarès" do fr cobre a 2024/25 e é lida por `_lista_fr`, porque o cabeçalho dela não usa "!";
  - os artigos fr de 2010 e 2015/16 ("Foot classement") servem de 3ª fonte da tabela;
  - os títulos en pelo padrão redirecionam para outra temporada e ficam de fora.

**Lesoto (`les-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** a liga nacional desde 1970
  (National Premier League, Castle, Buddie e Lesotho Premier League), como a lista da RSSSF (`tablesl/lesochamp.html`,
  "Number of Titles (56)"): 56 edições, todas com campeão. Rótulos como as páginas da RSSSF: ano civil de 1970 a 1997,
  1997/98 (a lista diz 1998), ano civil em 1999 e 2000, duas metades de 2000/01 a 2019/20, 2021/22 (dez/2020 a
  mai/2022, a página "Lesotho 2020-22"; ano_inicio 2020) e duas metades de 2022/23 a 2025/26 (`ROTULO_LISTA` em
  `edicoes.py`). Fora: 1969 ("not considered official"), a era colonial (só copas), a 2026/27, as copas, os play-offs de
  acesso e rebaixamento e a A-Division.
- **Decisões do Guilherme (23/12, opção A):** em 1999 o "Championship Playoff" (a Independence Cup de outubro) entra como
  fase final; as tabelas parciais (os grupos de 2000, 2001/02, 2004/05, 2005/06) não viram classificação (`SO_CAMPEAO`);
  2004/05 com o Likhopo; 2019/20 com o Bantu, campeão declarado, e os 129 jogos; 2017/18 sem o Sundawana
  (`DESCARTA_CLUBE`, novo no `explicacoes.py` e no `conferir.py` da liga: os jogos do clube saem do pacote); LPF = RLDF
  = LDF, LPS = LCS, Maseru United = Maseru Brothers.
- De 1970 a 1987, em 1990, 1991 e de 1994 a 1997/98 só o campeão; 1988, 1989, 1992, 1993 e 2011/12 só a tabela final
  (`Edicao.tabelas`); de 1999 a 2006/07 trechos por linha (`_TRECHOS`), "jogos incompletos"; o topo da página em 2000/01
  e 2002/03 (`parcial`) e só a ordem do topo em 1999 e 2000 (`SO_ORDEM`, novo no `importar.py`); `NUM_CLUBES` dá o
  número de clubes da página quando a classificação só tem o topo ou o campeão. 2 pontos por vitória até 1993; 3 de 1999
  em diante.
- Casos especiais: 1999 (cinco jogos repetidos e "Leribe 1-1 Linare" fora: `CORRIGE` e `EXATOS`; as datas das rodadas e o
  "[Oct ?]" do playoff: `CONSERTA_TEXTO`); 2000/01 (Matlama x Lerotholi abandonado, pontos ao Lerotholi: `CORRIGE`);
  2008/09 (a linha do Joy, 12-8-9, consertada pelos jogos nas duas tabelas da página); 2009/10 (3 gols tirados do Rovers:
  a divergência fica, explicada); 2021/22 (as datas sem ano são de 2021: `ANO_UNICO`); 2025/26 (o 6-1 do Lijabatho, que
  a liga contou 5-1: `CORRIGE`); 1993 (a linha do Bantu não fecha: `OBS_CLASS`, novo no `importar.py`).
- Identidade pelas notas da RSSSF ("formerly", "includes", "aka", "were renamed"; ver `clubes_les.py`). Nomes genéricos
  levam a cidade ("Arsenal de Maseru", "Bantu de Mafeteng", "Roaring Lions de Maputsoe", "Joy de Hlotse") ou o país
  ("Chelsea (Lesoto)").
- ogol ("Campeonato do Lesoto", competição 3292; o menu vem da página de vencedores da 2026/27): só responde pela URL com
  o slug e o canonical conferido (`baixar_ogol.py` tem o seu próprio calendário). Jogos de 2017/18 a 2025/26 e a final de
  2000 (1.661 casados); erra o ano de várias datas (3º passo do `outras_fontes.casar`: o par de clubes e o placar), troca
  o mando em 3 jogos e chama o ACE Maseru de "Arsenal Maseru" (2023/24 e 2024/25) e o Limkokwing University de "Likila
  United" (2023/24) (`EXPLICACOES`). Wikipédia: a lista de campeões do artigo en "Lesotho Premier League" (2ª fonte do
  campeão: bate em 56 de 56), a lista de artilheiros (duas fontes em 4 anos) e as tabelas dos artigos de temporada en
  (2015/16 em diante, "Sports table") e fr (2006/07 em diante, "Foot classement").

**Etiópia (`eth-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** o campeonato nacional desde 1944 (o National Championship, os playoffs entre os campeões regionais, de 1944 a 1997; a National League e a Premier League desde 1997/98), como a lista da RSSSF (`tablese/ethichamp.html`, "Number of Titles (79; ...)") e as Wikipédias en, fr e pt: 80 edições, 79 com campeão e a 2019/20 sem campeão (anulada pela Covid-19, com a tabela da interrupção). Temporadas: ano civil de 1944 a 1997 (1945 a 1947 não houve) e duas metades de 1997/98 a 2025/26 (a lista usa o ano do fim: `ROTULO_LISTA`); o 1997 (o playoff) e o 1997/98 (a 1ª National League) são edições diferentes. Fora: as ligas regionais da ocupação italiana (1938/39 e 1939/40), o campeonato de Shoa e as ligas regionais das páginas, o play-off de acesso e rebaixamento de 2020/21, a 2026/27, as copas e a 2ª divisão.
- **Decisões do Guilherme (23/12, opção A em todas):** começa em 1944; os clubes de Asmara e da Eritreia têm país ERI (`clubes_eth.PAIS` e o `paises.csv` do pacote; o `eri-1` terá de usar os mesmos nomes de exibição: Asmara Brewery, Embassoyra, Tele SC e Key Baher); 1991, 1992 e 2006/07 (abandonados, título dado pela federação) entram com o campeão (em 2006/07 o Hawassa City fica em 1º, acima do Saint George, com a tabela da interrupção); 2007/08 com a tabela de 25 clubes só com o saldo (`parcial`) e 18 jogos; 2005/06 com os resultados reportados e o topo da tabela (St. George 56, Coffee 52; `parcial`); o St. George e o "Brewery" são o mesmo clube.
- De 1944 a 1997 os trechos vêm por linha (`_TRECHOS` em `edicoes.py`): a final de 1944 (só o vencedor), a de 1953, a mini-liga de 1964, a final e o 3º lugar de 1996 e as semifinais e a final de 1997; só a tabela em 1984 (`Edicao.tabelas`); classificação incompleta (`parcial`) em 1972 (só o saldo) e 1994; só o campeão nos outros 43 anos. 1997/98 pela tabela de confrontos (`matriz_nomes`). Incompletas: 2000/01 (151 de 182 jogos; a tabela final é a classificação pelo `parcial`, porque a linha do Wonji Sugar soma 23 jogos e não 26 e o leitor comum a recusava), 2005/06 e 2007/08; 2004/05 está completa (182 jogos, a soma fecha; a pesquisa a dava como incompleta). Só a tabela em 2010/11 e 2011/12. 2 pontos por vitória até 1993 (as tabelas de 1964, 1972 e 1984), 3 de 1994 em diante (em 1994 o St. George tem 33 pontos numa liga de 7).
- Casos especiais: 2006/07 (o Air Force 7-0 Metehara Sugar de junho vem depois da tabela da interrupção; o "[Jun ?]" não zerava a data e o jogo ficava com a de 20/05: `CORRIGE`); 2007/08 (os 11 últimos rebaixados: `SITUACAO_FIXA`); 2024/25 (o Wolkite City excluído depois de dois W.O.: `ANULA_CLUBE`); 2020/21 (os 3 clubes de Tigré sem jogos, fora da tabela); 1996 (os autores com apóstrofo) e 2006/07 (o "[tba]" lido como autor): `CONSERTA_TEXTO`; 2000/01 e 2005/06: `TABELAS_FORA`; 1999/00 e 2001/02: divergências sem terceira fonte (`EXPLICACOES`).
- Identidade pelas notas da lista e das páginas ("includes", "now called", "aka", "renamed", "former"; ver `clubes_eth.py`): Saint George = Brewery; Mekelakeya = Army = Mechal = Ground Forces = Defence; Ethio Electric = Mebrat Hail = EELPA = EEPCO; Ethiopian Coffee = Ethio-Bunna; Ethiopia Medhin = Insurance; Commercial Bank of Ethiopia = Banks = CBE; Hawassa City = Awassa Kenema; Dire Dawa Railway = Medr Babur; Jimma Aba Jifar = Jimma City (o Jimma Aba Coffee é outro); Midre Genet Shire = Suhul Shire; Arba Minch City = Arba Minch Textile. Juntados sem nota (pendência): o Police de 1984 e o Omedla, o Woldya City e o Woldia SC, o Banks de 1994 e o CBE; o 3º de 1994 ("Textiles") fica "Textiles (Etiópia)". "Kenema", "Ketema" e "Kanema" valem "City" (`_K`). Nomes genéricos com a cidade: Air Force de Debre Zeit, Fortitudo de Addis Abeba, Cotton de Dire Dawa, Southern Police de Hawassa.
- ogol ("Campeonato da Etiópia", id 3445, `ogol.com.br/competicao/campeonato-da-etiopia`; o seletor vem da página da competição): rótulos em duas metades ("1943/44" é a 1944, "1996/97" a 1997); os jogos de 2015/16 a 2018/19 e de 2020/21 a 2025/26 e as finais de 1953 e 1997 (2.462 de 2.478 casados). Devolve páginas de outra competição com frequência: 5 edições precisaram de nova tentativa. Chama o Jimma Aba Coffee de 2016/17 de "Jimma Aba Jifar" (código 229511, o do Jimma Aba Jifar: regra só de 2016 no `clubes_eth.py`), troca o mando em 6 jogos e o clube em 6 (o Ethio Electric pelo Ethiopia Medhin em 4 de 2022/23; 2 de 2024/25) e dá a data marcada da rodada em 125 jogos de 2017/18, 2018/19 e 2021/22 (`EXPLICACOES`). Wikipédia: a lista "Previous winners" do artigo en "Ethiopian Premier League" (2ª fonte do campeão: bate em 80 de 80, com a 2019/20 sem campeão; a fr e a pt também batem, só com outros nomes), artilheiros com duas fontes em 4 anos (RSSSF e en; pt em 2011/12) e artigos de temporada de 2008/09 a 2024/25 (3ª fonte; em 2010/11 e 2011/12, só com a tabela, diferem da RSSSF em 6 e 10 linhas).

**Libéria (`lbr-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):**
  - o campeonato nacional (National League, National Premiership League, First Division), como a lista da RSSSF (`tablesl/liberchamp.html`, "Number of (Known) Titles (52)");
  - 55 edições de 1963 a 2025/26: 52 com campeão e 3 sem (1969 anulada, 2003 abandonada pela guerra civil, 2019/20 abandonada pela Covid-19);
  - temporadas: ano civil até 2009 (o "1999" é a página 1998/99 e o "2000/01" a página 1999/2000); depois 2010/11, 2012, 2013, 2013/14, 2015, 2016, 2016/17, 2018 e 2019; duas metades de 2019/20 em diante;
  - fora: 1956-62, os anos sem competição, a 2026/27, as copas, a supercopa, os torneios (County Meet, President's Cup) e as divisões de baixo.
- **Decisões do Guilherme (23/12, opção A em todas):**
  - 1997 e 1999 com o campeão da lista (LPRC Oilers e Invincible Eleven); a Wikipédia dá o contrário;
  - os rótulos da lista; o "2013" (turno único do 1º semestre) é edição própria;
  - 1969 entra sem campeão, com os 2 jogos e sem classificação (`SEM_CLASSIFICACAO`);
  - as edições só com o campeão entram;
  - 2025/26 sem os jogos do Jubilee FC (`DESCARTA_CLUBE`, no `explicacoes.py` e no `conferir.py`);
  - a RSSSF é a base e o ogol confere.
- **Até 2000/01** só há 4 jogos:
  - classificação incompleta da página (`Edicao.parcial`) em 1979, 1984, 1986, 1989, 1994, 1996 e 1999, lida pelo `ler_rsssf.parcial` da liga. Ela pega a ordem, os pontos, o topo ou os participantes ("Participants (12):" em uma ou duas colunas, com a cidade sem parêntese). Os participantes preenchem as posições que faltam (`importar.parcial_linhas`);
  - 1992 e 1993 só com as tabelas;
  - o resto só com o campeão;
  - 2 pontos por vitória até 1989 (a soma da tabela de 1989 prova) e 3 de 1992 em diante.
- **De 2002 a 2013, e em 2015 e 2016**, os jogos são incompletos (`incompleta`). As páginas trazem várias tabelas do meio da temporada:
  - as que valem estão em `TABELA_FINAL` (`explicacoes.py`), e o `conferir.py` marca as outras como parciais;
  - em 2002, 2005, 2007, 2008, 2012 e 2015 a classificação incompleta da página entra com os jogos. Os clubes que faltam vêm das tabelas da 1ª fase (`TABELAS_FIM`, `NOTA_FIM`) ou da soma dos jogos;
  - 2010/11 só tem o campeão (`SO_CAMPEAO`, `NUM_CLUBES`);
  - em 2002 o grupo dos jogos sai das tabelas (`GRUPO_PELA_TABELA`).
- **Casos especiais:**
  - 2008: W.O. com 2-0, pela nota "walkovers awarded 2-0 wins" (`CORRIGE`);
  - 2009: "awd" sem placar com quem não compareceu dá a vitória ao outro (`CORRIGE`); a linha do UMC Roots foi corrigida (`CONSERTA_TEXTO`);
  - 2015 e 2018: a final entre os campeões dos grupos (`Edicao.fases`);
  - 2016: vale a tabela publicada, e a correção da RSSSF fica fora;
  - 2016/17: vale a tabela de 10/9, depois do W.O. dado ao LPRC Oilers;
  - 2021/22: os dois play-offs do rebaixamento ("Desempate do rebaixamento" e "Grupo do rebaixamento"), com `ORDEM_FINAL` e `SITUACAO_FIXA`;
  - 2024/25: a página começa pela 4ª rodada (`INICIO_TEMPORADA`).
- **Identidade** pelas notas das páginas ("renamed", "formerly", "known as"; ver `clubes_lbr.py`):
  - o FC Fassell de hoje (ex-Muscat FC, ex-FC Kallon-Liberia) e o FC Fassell de Sanniquellie (2012 a 2019) são clubes diferentes;
  - Roots FC = UMC Roots e Jubilee FC = PYC Jubilee foram unidos sem nota explícita;
  - nomes com o país quando as fontes não dão a cidade: "Exodus FC (Libéria)", "Liverpool (Libéria)", "Olympic FC (Libéria)", "Alliance FC (Libéria)" e "St Anthony FC (Libéria)".
- **ogol** ("Liga Libéria", `ogol.com.br/competicao/liga-liberia/2912`):
  - a competição não está na lista do país; o menu vem da edição 217374;
  - tem jogos de 2013/14 a 2024/25, sem 2015, 2016 e 2019/20 (a 2025/26 está vazia);
  - as edições são ligadas pelo id (`OGOL_ID` no `baixar_ogol.py`);
  - casa 1.245 jogos;
  - o `outras_fontes` da liga tem dois passos a mais: o mesmo par sem limite de data (o ogol dá outras datas em 2013/14 e 2016/17) e o mando trocado (6 jogos, listados no relatório);
  - em 2019 o "Nimba Kwadoe" do ogol é o Nimba FC.
- **Wikipédia:**
  - a lista "Previous champions" do artigo en "LFA First Division" é a 2ª fonte do campeão: bate em 50 de 52 (1997 e 1999 divergem);
  - a lista "Top goalscorers" dá os artilheiros com duas fontes em 2018 e 2020/21.

**Burundi (`bdi-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas):** o campeonato nacional desde a independência (Championnat National, Ligue A, Primus Ligue), como a lista da RSSSF (`tablesb/buruchamp.html`, "Number of Titles (61)"). São 62 edições, de 1963 a 2025/26: 61 com campeão e 2003 sem.
  - **Temporadas:** como os títulos das páginas. Ano civil de 1963 a 2010 e duas metades de 2010/11 a 2025/26. O "2011" da lista é a 2010/11 (`ROTULO_LISTA`); o 2010 e o 2010/11 são edições diferentes.
  - **Fora:** a 2026/27 (em andamento), as copas, a supercopa, a Ligue B e as divisões de baixo.
- **Decisões do Guilherme (23/12, opção A):**
  - 1973 e 1993 ("no championship") ficam de fora;
  - 2003 (interrompido em agosto) entra sem campeão, com os 7 jogos conhecidos (`Edicao.cancelada`);
  - de 2005 a 2007 só a fase nacional, como em Cabo Verde; as ligas de Bujumbura e do Interior ficam na observação;
  - em 2001 e 2004, a liga de Bujumbura; o "Championnat National pour équipes de l'Intérieur" de 2001 fica de fora;
  - Maniema = Maniema Fantastique, TP Bata = Vital'ô, LLB Académic = LLB S4A;
  - o vice vem da RSSSF onde houver (a nota [*2] da lista, "Vital'ô finished second", vale como vice).
- **Trechos:** de 1997 a 2009 vêm por linha (`_TRECHOS` em `edicoes.py`); de 2010 em diante, depois do título "Ligue A".
  - De 1963 a 1996 não há página: só o campeão.
  - Classificação incompleta da página (`parcial`) em 1998, 2000, 2001, 2004, 2008 (o "Top Final Table") e 2009 (a "Reported Table (rd 22)", sem vice: `SEM_VICE`, no `importar.py`).
  - Sem vice também em 1997 (classificação calculada com 6 jogos).
  - O número de clubes vem da página quando a classificação só tem o topo (`NUM_CLUBES`).
  - 2 pontos por vitória até 1994, 3 de 1995 em diante. As tabelas de 2001 em diante fecham com 3; antes não há tabela com números.
- **Casos especiais:**
  - 2005: a final sem título de fase vira "Final" (`CORRIGE`);
  - 2007: os grupos "Poule A/B" da fase nacional;
  - o mata-mata sai sem rodada;
  - 2010 começa em 24/12/2009 (`INICIO_TEMPORADA`);
  - 2013/14: um jogo "not played";
  - 2014/15: "awarded a 0-1 loss against both", e a tabela conta o gol contra para cada um (`EXPLICACOES`).
- **Identidade** pelas notas das páginas ("renamed", "merged into", "full name", "apparently relocated"; ver `clubes_bdi.py`):
  - Athlético Olympique = Athlético Academy = Athlético New Oil;
  - LLB S4A = LLB Académic = LLB Amasipiri;
  - Bujumbura City = Les Guêpiers du Lac;
  - Magara Star = Nyanza United;
  - Ngozi City (Muremera) = Olympic Muremera, separado do Ngozi City de 2024/25 (ex-Lumière);
  - BS Dynamik = Burundi Sports Dynamic (1972), pela Wikipédia en.
  - Nomes genéricos com a cidade.
- **ogol** ("Liga do Burundi", `ogol.com.br/competicao/liga-do-burundi`; o menu vem da página da edição 2026/27, conferida pelo canonical):
  - os rótulos ficam um ano atrás até 2009/10 (o "1998/99" é o 1999 da RSSSF; `baixar_ogol.temporada`);
  - só tem jogos de 2017/18 em diante e 5 de 1999;
  - um 3º passo do `outras_fontes.casar` casa pelo par e pelo placar quando o ogol dá a data de antes do adiamento (47 jogos de 2018/19 e 2019/20);
  - troca o mando em 8 jogos de 2020/21 a 2023/24 e repete um jogo em 2025/26 (`EXPLICACOES`).
- **Wikipédia:**
  - a lista "Previous champions" do artigo en "Burundi Ligue A", e a "Palmarès" do fr em 2024/25 e 2025/26. É a 2ª fonte do campeão e bate em 61 de 61;
  - a lista "Top goalscorers" do en: artilheiro com duas fontes só em 2008;
  - tabelas dos artigos de temporada en ("Sports table") e fr ("Foot classement") de 2010 em diante.

**Serra Leoa (`sle-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** a liga nacional desde 1980 (National League, Premier League), como a lista da RSSSF (`tabless/sierchamp.html`, "Championships (37; since 1980)"). São 38 edições de 1980 a 2025/26: 37 com campeão e a 2020 (2019/20, abandonada pela Covid-19) sem campeão.
  - Rótulos da lista: ano civil até 2020 e duas metades de 2021/22 em diante.
  - Páginas de duas metades com rótulo de um ano: 1995/96 = 1996, 1999/2000 = 2000, 2000/01 = 2001, 2005/06 = 2006, 2007/08 = 2008, 2008/09 = 2009, 2009/10 = 2010, 2011/12 = 2012, 2019/20 = 2020. O período real vai no `ano_inicio`/`ano_fim` e na observação.
  - Fora: antes de 1980 (os nacionais não oficiais de 1967/68, 1975 e 1977 e os títulos regionais do Western Area, 1923 a 1980); 2002 a 2004, 2007, 2015 e 2017-18 (não disputadas); a liga rebelde de 2016; a 2026/27; as copas, a 2ª divisão e os torneios regionais.
- **Decisões do Guilherme (23/12, opção A):**
  - 1986 com o Old Edwardians e 1995 com o Ports Authority, como a lista da RSSSF (a Wikipédia diverge: `EXPLICACOES`).
  - A 2002/03 (um jogo antes do boicote) fica fora.
  - Entram com o campeão declarado 1991 e 1996 (abandonadas), 2013 (boicote) e 2014 (ebola).
  - Pela regra da moz-1, ficam fora os grupos de qualificação de 2000/01 e o play-off deles (o trecho começa na National Premier League, linha 113), e a Southern Province League de 1981.
- **Edições com pouca informação:**
  - Trechos por linha até 2014 (`_TRECHOS` em `edicoes.py`).
  - Só o campeão em 1983, 1985 a 1988, 1995 e 1997 a 1999; o vice da página em 1989 (`VICE_PAGINA`).
  - Classificação incompleta da página (`parcial`) em 1984, 1990, 1991, 1993, 2006, 2008 e 2010.
  - Só a tabela em 1994, 1996 e 2012.
  - "Jogos incompletos" em 1980, 1981, 2000, 2001, 2005, 2006, 2008 e 2010.
  - 2 pontos por vitória até 1994 (as tabelas de 1992 e 1994 fecham com 2) e 3 de 1995/96 em diante.
- **Casos especiais:**
  - 1992: os grupos de Makeni e de Bo e a fase final só com a ordem (`ORDEM_FINAL`).
  - 2000: os dois grupos da fase final em `TABELAS_CLASS`, sem vice (`SEM_VICE`).
  - 2001: a tabela final da linha 248 (`TABELAS_CLASS`) e o ano 2001 (`ANO_UNICO`).
  - 2005: a final sem data (`CORRIGE`).
  - 2010: quatro jogos escritos duas vezes saem (`CORRIGE` descartar).
  - 2013: a tabela é a de 22/09; os três jogos de depois explicam as 4 linhas divergentes; sem vice.
  - 2007/08 e 2021/22: temporadas de mais de 12 meses; o ano anda com a ordem da página (`ler_rsssf.ANO_SEQUENCIAL`).
- **Identidade** pelas notas das páginas ("renamed", "ex-", "formerly"; e a mesma temporada com os dois nomes; ver `clubes_sle.py`):
  - FC Kallon = Sierra Fisheries; Bo Rangers = Kakua Rangers;
  - Wilberforce Strikers = Central Parade = Cenegal; East End Tigers = Gem Stars;
  - Freetonians SLIFA = Mount Aureol SLIFA; Bullom Stars = Lamboi;
  - Mount Aureol = Mount Aureol Strikers/Galaxy; "Kambul Eagles" = Kamboi Eagles;
  - Freetown City = Freetown United, pela Wikipédia en e pelo ogol (pendência);
  - 1982: Port Loko District = Bai Bureh Warriors e Kenema District = Kamboi Eagles; o Bo District é o Kakua Warriors.
  - Nomes com a cidade: Real Republicans de Freetown (o "Real Republicans" é o de Gana) e Ports Authority de Freetown. Com o país: Young Professionals (Serra Leoa).
- **ogol** ("Liga da Serra Leoa", `ogol.com.br/competicao/liga-da-serra-leoa/4267`, canonical conferido): os links das edições vêm da página da competição.
  - Só a 2019 e as de 2021/22 a 2025/26 têm jogos (1.676 casados); de 1981 a 2013 nada.
  - O endereço curto do calendário devolve uma página cortada: o `baixar_ogol.pre_cache` pede pelo endereço com o nome da edição.
  - A 2019 vem com as datas um ano depois (`outras_fontes.DESLOCA_ANO`).
  - Na 2021/22 põe o turno de 2021 em 2022 e marca rodadas "R1"/"R2" falsas (`importar.OGOL_SEM_RODADA`).
  - 0-0 em jogos sem resultado (2023/24 e 2024/25) e "ADI" nos adiados (2025/26). Nenhum mando trocado.
- **Wikipédia:**
  - A lista "Previous winners" do artigo en "Sierra Leone National Premier League" é a 2ª fonte do campeão: bate em 35 de 37 (1986 e 1995 divergem).
  - O artigo "2019 Sierra Leone National Premier League" é a 3ª fonte da tabela.
  - Artilheiros com duas fontes só na 2000/01. A pt não é confiável (campeões em anos não disputados).

**Malawi (`mwi-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** o National Playoff (1983 a 1985, entre os 2 primeiros das ligas de Blantyre e de Lilongwe; em 1985 também o Norte) e a Super League (desde 1986). É a contagem da lista da RSSSF (`tablesm/malawchamp.html`, "Number of Titles (since 1983) (42)"): 42 edições de 1983 a 2025, todas com campeão.
  - Temporadas com os rótulos das páginas, mistos: ano civil de 1983 a 1995; duas metades de 1995/96 a 2002/03; 2004, 2005/06 (a temporada de 2005, `ANO_UNICO`), 2006, 2007, 2008; duas metades de 2009/10 a 2013/14; ano civil de 2014 a 2019; 2020/21; ano civil de 2022 a 2025.
  - A 2014 é a página `malaw2015` e a 2015 é a `malaw2015a`.
  - Fora: a 2026, as copas, as ligas regionais e os play-offs contra os clubes regionais.
- **Decisões do Guilherme (23/12, opção A em todas):**
  - ficam fora a era colonial (NFA/Royle League de 1948 a 1963/64, Shire Highlands), os regionais de Blantyre (1964/65 a 1966/67 e 1970 a 1982), a National Football League de 1967/68 e 1968/69 e a liga da Rodésia e Niassalândia de 1961;
  - 1987 entra com o CIVO United campeão, sem a tabela do jornal Notícias (`malaw87`) que põe o Wanderers em 1º;
  - as edições só com o campeão entram; as tabelas incompletas entram como parciais (`parcial`: 1985, 1992, 1997/98 e 2004);
  - o Berec Power Pack e o MDC United são o mesmo clube.
- **Trechos e classificação:**
  - os trechos vêm por linha de 1986 a 2006 (`edicoes.py`); de 2007 em diante, do título da Super League até a primeira copa (`FIM_SEMPRE`);
  - 1998/99: a tabela final e a matriz do 2º turno ("Results from second half of the season", `ler_rsssf.matriz`, com células em branco);
  - "jogos incompletos" em 1986 e de 1998/99 a 2006;
  - 1997/98: a página diz "Champions: Wanderers", mas a tabela incompleta põe o Bullets em 1º: o campeão sobe pelo `podio`;
  - `SITUACAO_FIXA` em 1997/98 (os rebaixados da nota) e em 2015.
- **Casos especiais:**
  - 2004: "18 points behind" é nota, não pontos (`CONSERTA_TEXTO`);
  - 2005/06: CIVO x Bullets não jogado, derrota para os dois (`CORRIGE`);
  - 2008 e 2013/14: as datas adiadas ("n/p") ficam como não jogadas, e o jogo vale na data em que foi jogado;
  - 2014: a tabela tira 9 pontos do Silver Strikers e 6 do Mighty Wanderers;
  - 2015: o play-off do rebaixamento de março de 2016 entra como "Grupo do rebaixamento".
- **Identidade** pelas notas das páginas ("renamed", "become", "formerly", "aka"), pela lista ("Bullets [includes Bata/Total Big/Bakili/Nyasa Big Bullets]") e, sem nota, pela Wikipédia en (ver `clubes_mwi.py`):
  - pela Wikipédia: Mighty Tigers = ADMARC Tigers; ESCOM United = Super ESCOM; Michiru Castles = Hardware Stars;
  - separados: o CIVO United e o Civil Service United (o EPAC renomeado em 2017);
  - nomes com a cidade: Red Lions de Zomba, Blue Eagles de Lilongwe, Blackpool de Lunzu, University FC de Blantyre e Civil Service United de Lilongwe.
- **ogol** ("Liga do Maláui", `ogol.com.br/competicao/liga-do-malaui`):
  - só tem jogos de 2017 a 2025, sem 2022, com os rótulos deslocados (`_OGOL_ROTULO`: o "2016/17" é a 2017);
  - o FOMO e o Creck Sporting vêm com o código "999999" e casam pelo nome (`outras_fontes`);
  - um 3º passo casa o mesmo par com o mesmo placar em outra data (os adiados de 2024);
  - 2024: 12 placares 0-0 do ogol e 2 mandos trocados; 2023: o ogol põe o Mighty Wanderers no lugar do Mighty Tigers num jogo (`EXPLICACOES`).
- **Wikipédia en** ("Super League of Malawi"):
  - a lista "Previous winners" é a 2ª fonte do campeão: bate nos 39 anos que tem, depois de mapear os rótulos (`baixar_wikipedia.ROTULO_WIKI`: "1986–87" é a 1987, "2005" é a 2005/06, "2013" é a 2013/14);
  - a lista "Top goalscorers" dá os artilheiros com duas fontes em 5 anos.

**Namíbia (`nam-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):**
  - O campeonato nacional desde a NNSL (Namibia National Soccer League, a 1ª liga nacional, ainda no Sudoeste Africano), com a Premier League e a Namibia Premiership, como a lista da RSSSF (`tablesn/namichamp.html`, "Number of Titles (including NNSL (since 1985), 36)"): 36 edições, todas com campeão, 6 da NNSL e 30 desde 1991.
  - Temporadas: ano civil de 1985 a 1996, 1997/98 (a lista diz "1998"), 1999 e 2000 de ano civil, duas metades de 2001/02 em diante.
  - Fora: as ligas regionais do Sudoeste Africano e o SWA Championship (1961 a 1980), a Central Football League (a liga paralela de 1985 a 1989), 1997, 2016/17, 2019/20 e 2021/22 (não disputados), a liga de transição de 2021, a 2026/27, os play-offs de acesso e rebaixamento, as copas e a 2ª divisão.
- **Decisões do Guilherme (23/12, opção A em todas):**
  - começa em 1985 (NNSL), como a era da Rodésia no zim-1;
  - fora as ligas regionais, a liga paralela e a liga de transição de 2021;
  - "1997/98" como o título da página nami98;
  - os anos parciais entram com o campeão e o que houver;
  - 2018/19 sem os jogos do Young African (expulso), com a tabela oficial de 15 clubes (`EXCLUI_CLUBE`, novo no `conferir.py` da nam-1).
- **De 1985 a 1996:**
  - só a tabela final em 1986, 1988, 1991, 1992 e 1993 (`Edicao.tabelas`; a linha cujas V+E+D não somam os jogos entra como publicada, pelo `_linha_tabela_frouxa` do `ler_rsssf.py`, com a observação);
  - a classificação incompleta (`Edicao.parcial`) em 1985 (com os 2 jogos da última rodada), 1987 (a "Top Final Table"), 1989 (só a ordem) e em 1995 e 1996 (o campeão e os participantes sem posição, como no tog-1; o 2º não é vice);
  - 1990 só com o campeão (`SO_CAMPEAO`: as tabelas dos grupos são de 11/jul e o playoff não tem dados);
  - 1994 com as tabelas dos 3 grupos e os 4 jogos do playoff do título (`ORDEM_FINAL` pela final e pelo 3º lugar).
- De 1997/98 a 2004/05 há parte dos jogos (`incompleta`, com os números); 2001/02 usa o "Final Ranking" da página (`parcial`; o Black Africa sem posição, os 4 rebaixados em 13º). 2005/06 a 2025/26 estão completos, menos 2011/12 (só a tabela): as 16 tabelas fecham com a soma dos jogos. 2 pontos por vitória até 1991; 3 de 1992 em diante.
- **Casos especiais:**
  - 2008/09: o Chief Santos com 7 empates em 22 jogos (`CONSERTA_TEXTO`, pela soma dos jogos e pelos pontos).
  - 2013/14: o 2-0 dado e "later annulled" (`CORRIGE`); o play-off de acesso fora, com o Rundu Chiefs rebaixado (`SITUACAO_FIXA`).
  - 2004/05: o "Qualifying Playoff" e o play-off fora; os 6 últimos rebaixados (`SITUACAO_FIXA`).
  - 1991: o Nampol e o Sorrento Bucs rebaixados (`SITUACAO_FIXA`).
  - 2003/04: "1-0 or 2-1" vira só o resultado (`CONSERTA_TEXTO`).
  - 1997/98: os "Missing Matches" ficam sem data e a linha repetida sai (`CORRIGE` descartar); `INICIO_TEMPORADA` põe os jogos de julho de 1998 no ano certo.
  - O `CORRIGE` da nam-1 aceita `"inverte"` (mando trocado na RSSSF, que repete o mando do turno, quando o ogol dá o outro): 5 jogos em 2013/14 e 2014/15. Os confrontos repetidos sem 2ª fonte (1997/98 a 2005/06) ficam e vão para `EXPLICACOES`.
- **Identidade pelas notas das páginas** ("new name for", "apparently played as", "were renamed", "merged"; ver `clubes_nam.py`):
  - United Africa Tigers = Tigers = Mukorob Pelagic Tigers = Pepsi Tigers = MP Tigers; Eleven Arrows = Black Arrows; FC Ongos = Tura Magic; Julinho Athletic = Julinho Sporting; King Kauluma Palace = KK Palace; Liverpool de Okahandja = "Liverpool/SKW" (2003/04; o SK Windhoek separado).
  - Franquias vendidas são clubes separados: o Bucks Buccaneers (2024/25 em diante, a vaga do Civics comprada pelo Orlando Pirates; o "Civics" das rodadas 1 a 7 de 2024/25 é ele) e o Civics; o Ramblers e o UNAM.
  - Nomes com a cidade: Orlando Pirates de Windhoek (rsa-1), Liverpool de Okahandja, Chelsea de Grootfontein, Benfica de Tsumeb, Ramblers de Windhoek, Young Ones de Windhoek, Young African de Gobabis, Young Chiefs de Oshakati, United Stars de Rundu, Citizens de Windhoek, Hotspurs de Windhoek, Rebels de Windhoek, Blue Boys de Swakopmund, Friends, Flamingoes e Deportivo Alaves de Rehoboth. Com o país: Challengers (Namíbia).
- **ogol** ("Liga Namibiana", id 2090, `ogol.com.br/competicao/liga-namibiana`; o seletor vem da página da competição, conferida pelo canonical):
  - A 1ª tentativa devolveu o Campeonato Gaúcho 1980, e a 2014/15 parou na página 4 e foi baixada de novo.
  - Tem jogos de 2012/13 a 2024/25, sem 2016/17 e 2023/24; as edições de 1986/87 a 2011/12 estão vazias. São 1.650 jogos casados (3º passo do `outras_fontes`, o do zim-1).
  - Troca o mando em 20 jogos (2012/13 a 2015/16, `EXPLICACOES`).
  - Repete 4 jogos de 2014/15 com dois ids.
  - Chama o Okahandja United de 2018/19 de "Liverpool Okahandja" (regra por ano no `clubes_nam.py`).
- **Wikipédia:**
  - as listas de campeões do en ("Namibia Premier League", 1990 a 2018–19; "Namibia Premiership", 2022–23 em diante, com o vice) e do fr ("Palmarès", 1991 a 2025/26): batem em 31 de 31 e 30 de 30;
  - a lista "Top goalscorers" do en (artilheiros com duas fontes em 4 anos, 2004/05 a 2007/08);
  - os artigos de temporada en (8) e fr (24, predefinição "Foot classement") como 3ª fonte da tabela.

**Zimbábue (`zim-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** o campeonato nacional desde a Rhodesia National Football League de 1962 (Castle League, RNFL, NPSL, Premier Soccer League), como a lista da RSSSF (`tablesz/zimbchamp.html`, "Number of Titles (62; 44 since independence, 18 before)") e a Wikipédia en ("List of Zimbabwean football champions"): 62 edições, todas com campeão. Temporadas: ano civil, menos 1998/99 e 2021/22; a página "1999/2000" é a edição 2000. Fora: 2020 (não disputado), a liga da Rodésia e Niassalândia de 1961, as ligas locais de antes de 1962, a South Zone Soccer League de 1977, as copas e as divisões de baixo.
- **Decisões do Guilherme (23/12, opção A em todas):** a era da Rodésia (1962 a 1979) entra; 2026 entra (de ano civil, acabou em 25/11/2026); em 1962, 1966, 1973 e 1979 entra só a fase nacional (a final ou o playoff, com os jogos) e, em 1973, também a tabela da Castle League como 1ª fase; os topos das zonas de 1966 vão só na observação; o vice de 1973 é o Highlanders, finalista; o Chibuku (1975) e o Black Aces (1992) são o mesmo clube e o State House Tornados (1967) é outro; 1966 com o St Pauls; o Madison Trophy 1999 e a "Transitional Competition 1999/2000" ficam de fora.
- De 1962 a 1998/99 os trechos vêm por linha (`edicoes.py`); só o campeão nos anos sem página (404 na RSSSF); classificação incompleta da página (`parcial`) de 1983 a 1990; só a tabela em 1971, 1992 e 1993; `SO_CAMPEAO` em 1991 (dois jogos e uma tabela de setembro) e o vice da página em 1963 e 1991 (`VICE_PAGINA`). Anos com só parte dos jogos (`incompleta`): 1973, 1976, 1980, 1983, 1991, 1994 a 1998/99, 2000 e 2001. 2002, 2003 e 2006 a 2008 estão completos (a soma fecha com a tabela). 2 pontos por vitória até 1993; 3 de 1994 em diante.
- Casos especiais: 2000 (a tabela "based on known results" e a de 1991, de setembro, em `TABELAS_FORA`); 2002 (o "abd" do Lancashire Steel x Sporting Lions com "awarded 0-2": `CORRIGE`); 1994 (o Darryn T expulso: `SITUACAO_FIXA`); 1966 (a linha "St Pauls win 5-4 on agg" em `IGNORAR`). O `importar.py` também confere o vice com a lista da Wikipédia en.
- Identidade pelas notas das páginas ("renamed", "aka", "formerly known as", "later renamed"; ver `clubes_zim.py`); as franquias vendidas são clubes diferentes (Blackpool x Motor Action, Tanganda x Mutare United, Grain Tigers x Arcadia United, Eastern Lions x Bantu Rovers). Nomes com a cidade: Highlanders de Bulawayo (nga-1), AmaZulu de Bulawayo (rsa-1), Blackpool de Harare (eng-1), Dynamos de Harare, Black Aces de Harare, Black Mambas de Harare, Gunners de Harare, Shooting Stars de Harare (nga-1), Eagles de Chitungwiza, Buffaloes de Mutare, Highway de Mutare, St Pauls de Musami; com o país: Bata, Happy Valley, Rio Tinto e Tornadoes "(Zimbábue)".
- ogol ("Liga do Zimbabué", `ogol.com.br/competicao/liga-do-zimbabue/714`; o menu vem da 1ª página do calendário da edição 2026, id 212795, porque a página da edição devolveu outra competição): os jogos de 2008 a 2019 e de 2023 a 2026; o "2020" do ogol (141469) é a temporada de 2019; o "2021" e o "2022" não têm jogos. Devolve páginas de outra competição com frequência: 9 edições precisaram de nova tentativa. Troca o mando em 4 jogos (2009 e 2015, `EXPLICACOES`), chama o Eastern Lions de 2008 de "Bantu Rovers" e tem datas de jogos adiados (casadas pelo 3º passo do `outras_fontes`, par de clubes e placar). Wikipédia: a lista de campeões e vices do artigo en "List of Zimbabwean football champions" (2ª fonte: bate em 62 de 62), a lista "Top goalscorers" do artigo da liga (artilheiros com duas fontes em 6 anos) e artigos de temporada de 2012 a 2026 (sem 2014).

**Ruanda (`rwa-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** o campeonato nacional (Championnat National de 1ère Division, Primus National Football League, Turbo King, Azam Rwanda Premier League, Rwanda Premier League), os anos com campeão conhecido da lista da RSSSF (`tablesr/rwanchamp.html`, "Number of (Known) Titles": 47): 47 edições de 1969 a 2025/26, todas com campeão. Temporadas como os rótulos da lista: ano civil em 1969, 1971, 1975, 1980, 1981, 1983 a 1989, 1992, 1993 e 1996 a 2006; duas metades em 1989/90, 1994/95 e de 2006/07 a 2025/26 (1989 e 1989/90 são edições diferentes). Fora: a era colonial (1945 a 1959), os anos de campeão desconhecido (1960 a 1968, 1970, 1972-74, 1976-79), 1982 e 1990-91 ("not held"), 1994, a 2026/27, as copas e a 2ª e a 3ª divisões.
- **Decisões do Guilherme (23/12, opção A em todas):** 2025/26 com os jogos do Al-Hilal e do Al-Merreikh (convidados do Sudão, com o nome e o país da `sdn-1`) e a tabela da página: o Al-Hilal em 1º sem situação (`FORA_DO_TITULO`, como na `mtn-1` 2024/25), campeão o APR, vice o Rayon Sports (4º); 1989/90 (Kiyovu, 2-1 na final contra o Panthères Noires) separado de 1989, sem jogos; 1968 (o "Tournoi National (status unclear)") fora; 2020/21 só com a temporada refeita (os 16 jogos de dezembro de 2020 fora: o trecho começa na linha 111); 2019/20 com a tabela da 23ª rodada (os 4 jogos anulados da 24ª saem na leitura); 1969 a 1999 sem jogos, 1980, 2000 e 2001 com o topo da tabela (`Edicao.parcial`); 2005 com a "Reported Final Table" (a "based on known results" em `TABELAS_FORA`).
- 2001 a 2004 com parte dos jogos (`incompleta`) e a classificação incompleta da página (`parcial`; em 2003 as duas poules, a do rebaixamento só com o saldo e os pontos); 2011/12 só com a tabela (`Edicao.tabelas`); o vice da NB da lista em 1992, 1998 e 1999 (`VICE_PAGINA`) e o da linha da lista em 1989/90 e 1993 (o adversário da final). 2 pontos por vitória até 1993 (a tabela de 1980 confirma), 3 de 1994/95 em diante (a de 2000 confirma).
- Casos especiais: 2020/21 (4 grupos, que as rodadas não marcam: `GRUPO_PELA_TABELA`; o play-off do título e o do rebaixamento em `TABELAS_CLASS`; "possibly awarded 3-0" que a tabela não conta: `CORRIGE`); 2004 (o "Kigali City drw Kiyovu" repetido: `CORRIGE` descartar); 2024/25 (dois jogos suspensos e completados depois: o suspenso fica abandonado e o completado com o placar final); 2009/10 (o ATRACO e o Electrogaz desistiram no fim, com os jogos dados).
- Identidade pelas notas das páginas ("now called", "renamed", "rebranded", "new name for"; ver `clubes_rwa.py`): Gicumbi FC = Zèbres de Byumba; Muhazi United = Rwamagana City; Umurabyo = Nyamata (o Bugesera de 2006); Gorilla FC = SEC Academy; Mukungwa FC = o "Muhungwa" da lista. Separados: Umurabyo x Bugesera FC, Panthères Noires x APR, Les Citadins x Kigali City FC x AS Kigali, Mukungwa x Musanze, Flash FC x AS Muhanga. Nomes genéricos com o país ou a cidade (Police FC (Ruanda), Simba (Ruanda), Vision FC (Ruanda), Sunrise FC (Ruanda), Military Police (Ruanda), Heroes FC (Ruanda), Espoir FC de Rusizi, La Jeunesse de Kigali etc.).
- ogol ("Liga Ruanda", id 2899, `ogol.com.br/competicao/liga-ruanda`; o seletor vem da página da competição): os jogos de 2014/15 e de 2017/18 a 2025/26 (2.131 de 2.135 casados; a 2020/21 é só o "Championship Playoff 2021"). Tira 5 jogos sem data e com placar falso ("19-0") de 2014/15; chama o Muhazi United de "Rwamagana City FC" em 2023/24 e 2024/25; datas erradas em 2017/18 (8 um ano antes) e 2018/19, casadas pelo 3º passo do `outras_fontes` (o da `tog-1`); 0-0 de jogo sem resultado em 7 jogos de 2023/24 e 2024/25; 1 mando invertido (2014/15) (`EXPLICACOES`). Wikipédia: a lista Palmarès do artigo fr "Championnat du Rwanda de football" (2ª fonte do campeão; o 1989/90 pela lista do en "Rwanda Premier League": batem 47 de 47) e a lista "Top goalscorers" do en (artilheiros com duas fontes em 6 anos).

**Guiné-Bissau (`gnb-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** o campeonato nacional desde a independência (Campeonato Nacional da 1ª Divisão, I Divisão), como a lista da RSSSF (`tablesg/gbischamp.html`, "Championships (45; since independence)"). São 50 edições de 1974/75 a 2025/26: 45 com campeão e 1977/78, 1995, 2011/12, 2016 e 2019/20 sem campeão. Fora: a era colonial (1960 a 1972), 1999 e 2001 (sem competição), 2026/27, as copas, a 2ª e a 3ª divisões e os torneios.
- **Rótulos:** como as páginas da RSSSF (mistos). Duas metades de 1974/75 a 1991/92, de 2002/03 a 2011/12 e de 2016/17 em diante; ano civil em 1993, de 1995 a 1998, 2000, 2002 e de 2013 a 2016. A lista rotula pelo ano do fim (`ROTULO_LISTA`).
- **Decisões do Guilherme (23/12, opção A):**
  - 1977/78 fica sem campeão (anulada em 24/07/1978) e 1978/79 com o Benfica, como as páginas da RSSSF e a Wikipédia fr; a en e a pt trocam os dois anos.
  - 2011/12 entra sem campeão, com os 5 jogos.
  - 1998 entra só com o campeão dado pela federação.
  - 1995 entra com o topo da tabela da interrupção (`parcial`).
  - 1996 é uma edição só: os três grupos e o playoff do título sem placares (`ORDEM_FINAL`).
  - Os jogos dos clubes excluídos saem da tabela (`ANULA_CLUBE`: 1993/94, 2003/04 e 2010/11).
  - Pela regra da moz-1, o play-off de acesso de 2014 fica fora (trecho até a linha 244; o Mavegro rebaixado por `SITUACAO_FIXA`).
- **Edições com pouca informação:**
  - Parte dos jogos (`incompleta`) em 20 edições.
  - Classificação incompleta da página (`parcial`) em 1990/91, 1991/92, 1993, 1995, 2006/07, 2007/08, 2008/09 e 2010/11.
  - Só o campeão (`SO_CAMPEAO`) em 1988/89 e 1998; com o vice da página (`VICE_PAGINA`) em 1997 e 2009/10.
  - Tabelas do meio do campeonato só com "Table:" vão por `TABELAS_FORA`.
- **Formatos e pontos:** 1986/87 tem dois grupos e a final (3-2 na prorrogação, `CORRIGE`); 2020/21 tem duas séries ("Série A/B" viram grupos) e a final. 2 pontos por vitória até 1995 e 3 de 1996 em diante.
- **Casos especiais (`CORRIGE`):**
  - 1979/80: um resultado revogado e repetido, e um jogo escrito duas vezes.
  - 2000 e 2005/06: W.O. lidos como "n/p" ou "awd" sem placar, e uma vitória revogada.
  - 2003/04: as notas em duas colunas ("annulled after exclusion") ficavam no jogo de baixo.
  - 2008/09: um jogo abandonado e dado aos Balantas.
- **Identidade:** pelas notas da lista de participantes ("later renamed", "renamed", "older name"; ver `clubes_gnb.py`). Sporting da Guiné-Bissau = Sporting Clube de Bissau; Mavegro = Ténis Clube; Nuno Tristão = Bula FC; Estrela Negra de Bolama = Bombeiros; Estrela Negra de Bissau = FARP; FC Quínara = FC Buba; FC Cuntum = Cavalos Brancos; Tigres de Fronteira = Tigres de São Domingos; Bijagós FC = Tubarões de Bubaque.
- **ogol** ("Liga Guiné-Bissau", `ogol.com.br/competicao/liga-guine-bissau/2733`; o menu vem da página da edição 2025/26, 207880):
  - Tudo em duas metades; o "2014/15" é a "2015" da RSSSF.
  - Tem jogos de 2014/15, 2016/17 a 2018/19, 2020/21 a 2022/23 e 2025/26 (1.499 casados).
  - O endereço curto do calendário às vezes devolve "Competições": o `baixar_ogol.pre_cache` baixa antes pelo endereço com o nome.
  - O `outras_fontes` casa num 3º passo pelo par e pelo placar, porque o ogol põe a data prevista da rodada.
  - Troca o mando em 4 jogos (`EXPLICACOES`).
- **Wikipédia:**
  - A lista "Previous champions" do artigo en "Campeonato Nacional da Guiné-Bissau" é a 2ª fonte do campeão: bate em 44 anos, e a 1978/79 falta.
  - Os artigos de temporada en de 2003/04, 2004/05, 2005/06, 2017/18 e 2018/19 são a 3ª fonte da tabela.
  - Artilheiros com duas fontes em 5 anos.

**Madagascar (`mad-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** o campeonato nacional desde a independência, pela lista da RSSSF (`tablesm/madagchamp.html`, "National Championship"). Teve vários nomes: Championnat National, Ligue des Champions, THB Champions League, Pro League e Pureplay Football League. São 62 edições, de 1960 a 2025/26: 61 com campeão e a 2019/20 sem campeão (Pro League abandonada pela Covid-19, com a tabela da interrupção). Os rótulos são os da lista: ano civil até 2019 (1999 e 2000 separados), depois 2019/20, 2021, 2021/22, 2022/23, 2024 (a página se chama 2023/24), 2024/25 e 2025/26. Ficam fora:
  - o regional de Antananarivo (1935 a 1937) e 1956, da era colonial;
  - 1957 a 1959 e 1964 a 1966, com campeão "not known" (as Wikipédias dão COSFAP em 1964 a 1966, sem fonte);
  - 1976 e 1984, sem competição;
  - as 22 ligas regionais, a Division 2 de 2019 e a Ligue des Champions de 2020 em diante (o 2º nível), as copas e a 2026/27.
- **Decisões do Guilherme (23/12, opção A em todas):**
  - começa em 1960;
  - 1969 com o US Fonctionnaires (as Wikipédias en e fr dão o USCA Foot);
  - 1962 e 1963 com a AS Fortior e a nota de dúvida da RSSSF;
  - até 2019 entra só a fase nacional entre os campeões regionais, com todas as fases e sedes;
  - em 2019, a Phase 1 e a Division 1;
  - na 2024/25, o grupo nacional único (com o 1º jogo transportado) e o playoff; as três conferências anuladas viram nota;
  - AS Saint-Michel = ASSM Elgeco Plus; CNaPS Sport e Disciples FC separados (fusão em 2021); BTM e BFV pela lista ano a ano.
- **Jogos:**
  - de 1960 a 1997 só o campeão: não há página da RSSSF com a fase nacional, e a `madag92` só traz a liga de Antananarivo;
  - de 1998 a 2002 os trechos vêm por linha (`_TRECHOS` em `edicoes.py`), e de 1998 a 2001 só parte dos jogos (`incompleta`);
  - de 2003 em diante o trecho vem pela seção (`ler_rsssf.secao` e `FIM_SEMPRE`);
  - a 2024/25 começa no "Regular Stage" (linha 129).
- **Fases (`FASES`):**
  - 1ª, 2ª e 3ª fase de grupos, em sedes diferentes;
  - "Fase final" para Final Stage, Groupe/Poule des As, Carré d'As, a Division 1 de 2019 e o Championship Playoff de 2021 (um quadrangular);
  - semifinais e final em 2001, 2003 a 2005 e de 2021/22 em diante;
  - em 2010, dois "Grupo de desempate" de três clubes (`Edicao.fases`);
  - em 2024, o "Grupo do rebaixamento".
- **Classificação:** a tabela da fase final dá o topo. Os outros clubes vêm pela fase em que pararam: a última tabela em que aparecem, no `importar.py` (tabelas em ordem reversa e nível que ignora os jogos não jogados). Em 2010, 2011 e 2012 o empate ia aos pênaltis: 2 pontos para quem ganhava a disputa e 1 para quem perdia (`PONTOS_PENALTIS`). Clubes que desistiram antes de jogar ou foram excluídos com os W.O. anulados estão em `ANULA_CLUBE` (2002, 2006, 2007, 2010 e 2019).
- **Casos especiais:**
  - 2002: o AS Adema 149-0 SOE (placar de três algarismos) entra por `EXTRAS`;
  - 2003: o "FC Jirama" de cada grupo da 2ª fase vem por `TROCA_FAIXA`, e a escalação da final sai;
  - 2005: cinco jogos do grupo B listados no grupo F, e o jogo dado ao USJF, por `CORRIGE`; a final foi 0-0 e o desempate de 2006, W.O. para o USCA Foot;
  - 2007: duas linhas de tabela com 2 resultados em 3 jogos, por `CONSERTA_TEXTO`;
  - 2008: o Varatraza dos jogos do Carré d'As é o Voromaherin'Alaotra, por `CONSERTA_TEXTO`;
  - 2011: uma divergência pequena que fica (Académie Ny Antsika).
- **Identidade:** pelas notas das páginas ("renamed", "aka", "formerly", "merged"; ver `clubes_mad.py`). Fusão faz clube novo: A Dato FC, Mama FCA, AS JET-Kintana FC, AS Avenir Sainte-Anne e CS-DFC (= Disciples FC). Nomes genéricos levam a cidade ou o país: FC Lazio de Antananarivo, FC Tigre de Morondava, FC Transport de Tôlanaro, US Fonctionnaires de Antananarivo, BTM Antananarivo, FC Black Star (Madagascar) e FC Léopard (Madagascar).
- **ogol** ("Campeonato do Madagáscar", `ogol.com.br/competicao/campeonato-do-madagascar/3257`; as edições vão por id em `edicoes.OGOL_ID`):
  - jogos de 2014 em diante, poucos até 2019; sem a 2019/20; só o playoff em 2021/22 e 2022/23;
  - 443 jogos casados;
  - chama a Disciples FC de "CNaPS Sport" de 2021/22 em diante, a COSFA de "COSFAP" e a ASA Diana de "ASED Diana" (2024);
  - troca o mando em 4 jogos (2024/25 e 2025/26) e diverge em 1 placar (2024/25);
  - tem 8 jogos "ANU" em 2021 e põe a ida das quartas de final de 2021/22 em 17/03 (a RSSSF diz 10/04).
- **Wikipédia:** a lista "Palmarès" do artigo fr "Championnat de Madagascar de football" é a 2ª fonte do campeão (bate em 58 anos; 1969 diverge; 1960 e 1961 faltam). As tabelas dos artigos fr de temporada, de 2010 em diante, são a 3ª fonte (citam a RSSSF). Artilheiro com duas fontes só em 2015 (en e fr).

**Guiné Equatorial (`eqg-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** a Primera División desde 1979 (o primeiro ano com as ligas de europeus e de locais unidas), como a lista da RSSSF (`tablese/eqguineachamp.html`; o radical é "eqguinea") e as Wikipédias en, fr, pt e es: 44 edições, 43 com campeão e a 2019/20 sem (abandonada pela Covid-19, com as tabelas e os jogos da interrupção). Temporadas: ano civil de 1979 a 2015, duas metades de 2015/16 a 2021/22 (a 2018/19 e a 2019/20 jogadas inteiras no ano de fim: `ANO_UNICO`), "2023" em ano civil, 2023/24 e 2024/25 em duas metades, "2026" em ano civil (no papel a 2025/26). Fora: as copas, a supercopa, os troféus e a 2ª e a 3ª divisões.
- **Decisões do Guilherme (23/12, opção A):** a era colonial (1948/49 a 1978) fica de fora; 1993, 1994 e 1995 (campeão "not known", nenhum dado) ficam de fora; de 2000 em diante entram os grupos regionais da 1ª fase e a Liguilla Nacional (em 2015/16 também o Top 4, a semifinal e a final); 2019/20 sem campeão; 1990 com a tabela insular como classificação incompleta e 1987 só com o campeão; 1997 Deportivo Mongomo; os rótulos da RSSSF. Pela mesma regra ficam fora a 2020/21 (não disputada), a 2026/27 (em curso) e os play-offs de acesso de 2015 e 2015/16 (`trechos` em duas partes no `edicoes.py`).
- As regiões ("Región Continental", "Región Insular") viram os grupos "Continental" e "Insular" (`ler_rsssf.linhas`); dentro da liguilla o título da região é lista de participantes e sai. Fases: "First Stage" = 1ª fase; "Top 4" = segunda fase; "Liguilla", "Final stage", "National Playoff" = fase final. Anos com só parte dos jogos: `incompleta`; classificação incompleta da página (`parcial`) em 1990, 2001, 2002 e 2004; 2017/18 só com as tabelas "reportadas" (`Edicao.tabelas`); vice da página em 1998, 1999 e 2017/18 (`VICE_PAGINA`). Nas incompletas o vice fica vazio, salvo quando a ordem final ou os jogos completos da liguilla estão na página (`VICE_DA_TABELA`: 2001, 2002, 2004, 2018/19, 2023, 2026; `SEM_VICE`: 2016/17). Tabelas depois de poucas rodadas ficam fora (`TABELAS_FORA`; o `conferir.py` marca como parciais "Halfway Table", "Table (Apr 20)", "Tables (rd 10)", "Top of Table"). 2 pontos por vitória em 1990; 3 de 2000 em diante.
- Casos especiais: 2003 (jogo com adversário incerto: `CORRIGE` descarta); 2016/17 (seis desclassificados depois da 2ª rodada: `ANULA_CLUBE`; a liguilla soma os pontos da 1ª fase e só tem 11 dos 18 jogos); 2023 (os 2 jogos da última rodada da liguilla vêm do ogol: `EXTRAS`; ordem pelos 15 jogos: `ORDEM_FINAL`); 2024/25 (Atlético Semu e Estrella de Futuro desistiram sem jogar; Inter Litoral expulso depois da temporada); rebaixados que a tabela não marca em 2012, 2013, 2015, 2015/16, 2016/17 e 2017/18 (`SITUACAO_FIXA`).
- Identidade pelas notas das páginas ("renamed", "changed name"; ver `clubes_eqg.py`). Nomes genéricos levam a cidade da RSSSF ou o país; cidade só quando a RSSSF dá (o Akonanguí fica sem cidade).
- ogol ("Liga Guiné Equatorial", `ogol.com.br/competicao/liga-guine-equatorial/1577`, canonical conferido): os links das edições de 1979 a 2023, mas só as liguillas de 2019 (a 2018/19), 2022 (a 2021/22) e 2023 têm jogos; o casamento só usa os jogos da fase final (`outras_fontes.ogol`). Wikipédia: a lista "Previous winners" do artigo en "Equatoguinean Primera División" (2ª fonte do campeão, com o quadro do topo para a 2026; bate em 43 de 43); não há artigos de temporada nem artilheiros.

**Gâmbia (`gam-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** o campeonato nacional desde a independência (GFA League First Division, GFF League First Division), como a lista da RSSSF (`tablesg/gambchamp.html`, "Championships (57; since independence only)"). São 60 edições: 57 com campeão e 1988/89, 1990/91 e 2019/20 sem campeão.
  - Temporadas como a lista: duas metades de 1965/66 a 2003/04; ano civil de 2005 a 2014; duas metades de 2014/15 a 2019/20; 2021 (ano civil), 2021/22, 2023 (ano civil) e duas metades de 2023/24 a 2025/26.
  - Fora: as copas, a supercopa, a 2ª e a 3ª divisões, as ligas regionais e a 2026/27.
- **Decisões do Guilherme (23/12, opção A em todas):**
  - a era colonial (1940 a 1964/65) fica de fora;
  - 1988/89 e 1990/91 ("not finished"/"not completed") entram sem campeão e sem dados; 1989/90 ("not held") fica de fora;
  - 2019/20 entra sem campeão, com os 98 jogos e a tabela da interrupção;
  - rótulos da lista (1994/95, 1995/96, 2000/01, 2001/02 e 2010), onde as páginas dizem 1995, 1996, 2001, 2002 e 2009/10;
  - o play-off de acesso e rebaixamento (2021/22 a 2025/26) fica de fora; o 14º que perdeu vai em `SITUACAO_FIXA`;
  - o Gambia Ports Authority é um clube só, com 6 títulos;
  - os anos com jogos parciais entram com o que a página tem.
- **Anos antigos e parciais:**
  - De 1965/66 a 1993/94, só o campeão. As páginas de 1967/68, 1974/75, 1975/76 e 1978/79 só listam participantes, e isso fica na observação.
  - 1994/95 e 2012 só com a tabela final (`Edicao.tabelas`).
  - 1995/96 e 1996/97 só com os participantes (`Edicao.parcial`): o campeão em 1º e os outros sem posição.
  - De 1997/98 a 2002/03 e em 2006, jogos incompletos (`incompleta`) e a classificação incompleta da página (`parcial`, com vários trechos: o primeiro dá as posições que traz e os outros preenchem as que faltam).
  - `PARCIAL_DATA` (no `importar.py`) marca a tabela de uma rodada do meio: vale só a posição, e os números vão para a observação.
  - O vice e os rebaixados que a tabela não diz vão em `VICE_PAGINA` (2002/03) e `SITUACAO_FIXA` (1997/98 a 2002/03, 2023, 2023/24 e 2024/25).
  - 3 pontos por vitória em todas as tabelas.
- **Casos especiais:**
  - 2003/04: a linha do Starlight ("18 2 5 10", que não soma 18) foi consertada no `CONSERTA_TEXTO`.
  - 2000/01 e 2007: "awd" com "awarded to X" e sem placar. Vão no `CORRIGE` com a chave nova `vitoria`, no `conferir.py`.
  - 2005 e 2007 têm os 90 jogos, alguns só com o vencedor. As tabelas fecham com a soma, contando o vencedor sem placar como vitória sem gols.
  - 2006 tem 81 dos 90 jogos; a tabela da página é a dos jogos conhecidos.
  - As tabelas do meio da temporada ficam fora (`TABELAS_FORA`).
  - 1999/00 e 2000/01 são jogadas num ano só (`ANO_UNICO`).
  - Os jogos "---" e "ppd" ficam de fora.
- **Identidade** pela lista de títulos e pelas notas das páginas ("formerly", "changed name", "aka"; ver `clubes_gam.py`):
  - Africell = Sait Matty (2009); Adonis = Arrance; Real de Banjul = Benson and Hedges; Starlight Banjul = Starlight Gunners e SL Gunners; Samger = Cherno Samba Academy;
  - separados: o Falcons de Abuko (2021/22 em diante) e o Falcons que virou GPA em 1996; o Mass Sosseh e o Joggifans.
  - Nomes com a cidade: Banjul Hawks, Starlight Banjul, Young Africans de Banjul (o Young Africans da tan-1 é outro), Fortune de Farato, Falcons de Abuko, Elite United de Banjul, NPE de Sukuta e Interior de Serrekunda.
- **ogol** ("Campeonato da Gâmbia", `ogol.com.br/competicao/campeonato-da-gambia`; o menu vem da página da edição 2025/26, id 211298):
  - os jogos de 2017/18 a 2025/26; o menu não tem a 2019/20 e a 2016/17 vem com 0 jogos;
  - rótulos sempre em duas metades: a "2020/21" é a 2021 e a "2022/23" é a 2023;
  - casado em 3 passos (o 3º, copiado da tog-1, usa o par de clubes e o placar em qualquer data), por causa das datas um mês antes em 2023 e 2025/26;
  - troca o mando em 1 jogo de 2023 (`EXPLICACOES`); "Sporting Real FC" é o Elite United de 2021/22;
  - devolveu páginas de outra competição e precisou de três rodadas de download.
- **Wikipédia:** a lista "Previous champions" do artigo en "GFF League First Division" é a 2ª fonte do campeão e bate em 57 de 57. Os artigos de temporada de 2003/04 a 2009 são a 3ª fonte das tabelas. Artilheiros com duas fontes: nenhum.

**Comores (`com-1`):**
- **Escopo (pesquisa de 23/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):**
  - a fase nacional do campeonato, o torneio entre os campeões das ilhas de Ngazidja, Ndzuani e Mwali, como na lista da RSSSF (`tablesc/comochamp.html`, "Number of Known Titles (34)");
  - 34 edições, de 1979/80 a 2025/26, todas com campeão;
  - rótulos como na lista: duas metades até 2003/04, ano civil de 2005 a 2019 e duas metades de 2019/20 em diante (as páginas de 2020 a 2026 dizem "Championnat des Comores 2020" ... "2026");
  - fora: os 13 anos com o campeão "not known" (1980/81 a 1984/85, 1986/87 a 1988/89, 1993/94, 1996/97, 1997/98, 1999/00 e 2002/03), a 2026/27, as ligas das ilhas, a Coupe des Comores e os torneios.
- **Decisões do Guilherme (23/12, opção A em todas):**
  - os anos "not known" ficam de fora;
  - 1997/98 fica de fora: a Wikipédia en, fr e pt e o ogol dão a US Zilimadjou, talvez o título de Ngazidja;
  - 2003/04: Belle Lumière, pela lista da RSSSF e pela Wikipédia fr (a página como04, a en e o ogol dão o Elan Club);
  - 1992/93: US Zilimadjou, com a nota "unclear whether 1993 title was official";
  - 2005: só o campeão (Coin Nord), sem a "Coupe de Champions 2005";
  - só a fase nacional;
  - 1999/00 fica de fora (é uma tabela parcial de Ngazidja);
  - 2006 entra com o único jogo, a final, como `incompleta`;
  - 2018 entra com a dedução de 3 pontos e com o desempate dado 0-3;
  - rótulos da RSSSF.
- **Leitura:**
  - trechos pela seção da página (`ler_rsssf.secao` e `FIM_SEMPRE`);
  - de 1979/80 a 2005 não há jogos, só o campeão (o que a página diz vai na `obs`);
  - fases pelo `FASES`: Semifinal, Disputa do 3º lugar, Desempate do título e Final; em 2013, "First Leg" = Final (`Edicao.fases`);
  - 3 pontos por vitória em todas as edições;
  - nas edições de duas metades, as datas vão para o ano do fim (`ler_rsssf.ler`);
  - o artilheiro pela contagem só entra com 2 gols ou mais (`importar.py`): nas edições de 2 ou 3 jogos, o "artilheiro" de 1 gol era o empate de todos os que marcaram.
- **Casos especiais (`explicacoes.py`):**
  - 2007: a disputa do 3º lugar foi dada ao Ngazi, sem placar dado (`CORRIGE`);
  - 2008: 4 clubes (o Mwali, como sede, teve dois); o 3º e o 4º são calculados;
  - 2016: Fomboni x Steal Nouvel não foi jogado ("n/p");
  - 2018: a tabela tira 3 pontos dos dois primeiros; o Volcan fica em 1º pelo desempate.
- **Identidade** (ver `clubes_com.py`):
  - Apache = Apaches; Komorozine = AS Komorozine = Comorozine; Djabal FC = Tout Puissant Djabal = Djabal Club; Fomboni Club = Fomboni FC;
  - o Etoile du Sud é de Foumbouni, não do Fomboni;
  - a região é a ilha;
  - nomes genéricos ou repetidos levam a cidade (Coin Nord de Mitsamiouli, Etoile d'Or de Mirontsy, Ngazi Sport de Mirontsy, FCN Espoir de Nioumachoua...), sem colisão hoje.
- **ogol** ("Campeonato das Ilhas Comores", `ogol.com.br/competicao/campeonato-das-ilhas-comores/3262`; o seletor vem da página da edição 2023, `/edicao/-/184181`):
  - os rótulos são os da RSSSF até 2019 e depois o ano do fim ("2020" = 2019/20: `_OGOL_ROTULO`);
  - a 2ª entrada "2020" (154181) é a liga da Somália e fica de fora;
  - só tem jogos de 2016 a 2022/23: 33, todos casados, sem mando trocado e sem placar diferente;
  - devolve com frequência outra competição ou a página "Competições" (o `baixar_ogol` confere e tenta de novo).
- **Wikipédia:**
  - a lista "Previous winners" do artigo en "Comoros Premier League": 2ª fonte do campeão, bate em 33 de 34 (2003/04 diverge);
  - o palmarès do artigo fr "Championnat des Comores de football": 3ª fonte, com o vice; bate em 33 de 34 (1998/99 sem campeão);
  - os artigos de temporada en de 2016 a 2019: 3ª fonte da tabela (nos de 2018 e 2019 vale só a seção "National championship").

**Gabão (`gab-1`):**
- **Escopo (pesquisa de 22/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** o Championnat National desde a primeira edição jogada (1977/78), como a parte "Championnat National" da lista da RSSSF (`tablesg/gabchamp.html`, "Number of Titles (since 1977; 44)"). São 47 edições: 44 com campeão e 3 sem (1997, 2020 e 2022/23, abandonadas).
  - Rótulos da RSSSF: duas metades de 1977/78 a 1991/92; ano civil de 1993 a 2006; duas metades de 2006/07 a 2013/14; depois 2015, 2015/16, 2016/17, 2018, 2019, 2020, 2022, 2022/23, 2024/25 e 2026.
  - A "2001" vai de novembro de 2000 a 2001 (`ano_inicio` 2000).
  - Fora: o torneio de 1976/77 ("cancelled"), 2021 e 2023/24 ("not held"), a 2026/27, as copas, a 2ª divisão e os play-offs de acesso contra a 2ª divisão.
- **Decisões do Guilherme (23/12, opção A em todas):**
  - a era regional do Championnat de l'Estuaire (1966/67 a 1976/77) fica fora;
  - 1997 entra sem campeão, com a ordem dos 3 primeiros (as Wikipédias dão o FC 105);
  - 1999, 2000 e 2004 entram com o campeão atribuído;
  - 2003 entra com o US Bitam;
  - os rótulos são os da RSSSF;
  - de 1977/78 a 1983/84 entra só a fase final (`ANO_UNICO`: o ano do fim; em 1983/84 o trecho começa na "Phase Final");
  - os resultados anulados seguem a tabela oficial (1996 com 5 clubes, o Wongosport no `ANULA_CLUBE`; 2016/17 sem o 2º turno do Port-Gentil FC).
- **Edições com dados faltando:**
  - só a tabela (`Edicao.tabelas`): 1984/85 a 1986/87 e 2011/12;
  - classificação incompleta (`Edicao.parcial`): 1989/90 e 1990/91 sem os gols, 1991/92 só o topo, 1993 a 1995 só os pontos, 1997, 1998, e 2000 e 2010/11 com o saldo;
  - jogos incompletos (`incompleta`): 1987/88, 1988/89, 1991/92, 1993 a 2000 e 2009/10.
- **Pontos:** 2 por vitória até 1991/92; 3-2-1-0 em 1993 e 1994 (empate decidido nos pênaltis); 3-1-0 depois.
- **Casos especiais:**
  - 2001: duas tabelas, a do jornal (a classificação) e a dos resultados conhecidos e deduzidos;
  - 2008/09: as 5 derrotas dadas ao Mangasport pela LINAF entram pelo `CORRIGE`, com o placar oficial; a tabela da FEGAFOOT ("invalidated") fica no `TABELAS_FORA`;
  - 2002 (W.O. revogado), 2005 (jogo repetido), 2006 (W.O. lido como "n/p") e 2016/17 (W.O. anulado): `CORRIGE`;
  - 1999, 2001 e 2016/17: linhas de tabela consertadas (`CONSERTA_TEXTO`);
  - 2019, 2020 e 2022: as rodadas misturam os grupos (`GRUPO_PELA_TABELA`);
  - 2020 ("Halfway Tables (and at abandonment)") e 2022/23 ("Table at suspension"): a tabela da interrupção é a classificação (o `conferir.py` não as marca como parciais).
- **Identidade, pelas notas da lista e das páginas** (ver `clubes_gab.py`): FC 105 = ASMO; JAC = AS OPRAG; Mbilinga FC = Shellsport; O'Mbilia Nzami = USM; Delta Téléstar = Delta Sports FC = AS OPT = Gabon Télécom = En Avant Estuaire; JS Libreville = Ndella Energie; Stade Mandji = Royal FC; Sogéa FC = Faucons FC; AS Pélican = Lambaréné AC. O "AS Douanes (Gabão)" leva o país no nome (mtn-1 e nig-1).
- **ogol** ("Liga do Gabão", `ogol.com.br/competicao/liga-do-gabao`): o menu vem em duas metades (`edicoes._OGOL_ROTULO`: 2025/26 = 2026, 2021/22 = 2022, 2019/20 (150133) = 2020, 2018/19 = 2019, 2017/18 = 2018, 2014/15 = 2015). Há jogos só em 8 edições, de 2013/14 em diante; 765 casados, nenhum com o mando trocado.
  - Na 2016/17 o ogol desloca rodadas inteiras em 4 a 18 dias (o 2º passo casa pelo par de clubes até 30 dias).
  - Na 2025/26 o ogol junta o US Oyem e o Oyem AC num clube só (`outras_fontes.OUTRO_NOME`).
- **Wikipédia:** a lista "Previous winners" do artigo en "National Foot 1" é a 2ª fonte do campeão. Até 1983 ela desloca os rótulos (`baixar_wikipedia.ROTULO_WIKI`); bate nos 44 anos com campeão, e 1997 diverge. A lista "Top goalscorers" dá os artilheiros com duas fontes em 5 anos.

**Benin (`ben-1`):**
- **Escopo (pesquisa de 22/12; o Guilherme aprovou em 23/12):** o campeonato nacional desde 1969 (o Daomé até 1975; Championnat National, Première Division, Ligue 1, Ligue de Football Pro), como a lista da RSSSF (`tablesb/beninchamp.html`, "Number of Championships (43)"). São 49 edições: 43 com campeão e 6 sem campeão (2004, 2008/09, 2010/11, 2014/15, 2016 e 2019/20). Rótulos como a RSSSF: ano civil de 1969 a 1999 e em 2003, 2004, 2007, 2016, 2017 e 2021; duas metades nas outras. Fora: a era colonial (1949 a 1959), 1975 a 1977 e 1988 ("no competition"), 2000 e 2000/01 ("no official championship"), a 2026/27, as copas, a 2ª e a 3ª divisões e os play-offs de acesso.
- **Decisões do Guilherme (23/12, opção A em todas):**
  - as abandonadas entram sem campeão, com a tabela da interrupção ou da 1ª fase;
  - 1999 (o "Mini Tournoi") é edição normal;
  - a temporada de janeiro a agosto de 2021 é "2021";
  - em 2001/02, 2003 e 2005/06 entram a 1ª fase e a "Super-Ligue" como fase final, com a tabela oficial (a "(Unofficial) Table" somada de 2001/02 está em `TABELAS_FORA`);
  - os 2 jogos de maio de 2005 ficam de fora (o trecho de 2005/06 começa na linha 73) e os jogos da Police em 2018/19 também;
  - 2007 com a tabela oficial;
  - o campeão de 2025/26 é o "AS Sobemap".

  Pela regra da Police, os jogos do Vautours em 2005/06 e do JS Ouidah em 2024/25 também ficam de fora (`explicacoes.DESCARTA_CLUBE`, tratado no `conferir.preparar`).
- **Edições sem jogos:**
  - de 1969 a 1997 só o campeão;
  - 1982, 1996 e 1997 com a ordem dos primeiros (`Edicao.parcial`, sem números);
  - 1998, 2010/11 e 2011/12 só com a tabela (`Edicao.tabelas`).
- **2007:** a classificação é a "Official Final Table", lida pelo `parcial()`: jogos, vitórias, empates, derrotas e pontos, e o saldo "(+29)" na observação. A "Final Table (based on reported results)" é a conferência dos jogos. Espoir e JAM sem rebaixamento (`SITUACAO_FIXA`).
- **Fases:**
  - "Barrage" (2005/06), "Bottom Playoff" e "Relegation Playoff" são o grupo do rebaixamento. O `importar` põe as tabelas dele antes das da 1ª fase na ordem dos clubes de baixo;
  - "Poule A", "Zone A (Zone Nord)" e "Zône B" viram "Group A". Dentro da fase final, viram "Group A (Final Stage)", como o "Championship Playoff" de 2017;
  - por edição (`Edicao.fases`), as finais dos grupos de baixo de 2021 e 2021/22 e a final de 2024/25.
- **Casos especiais** (`explicacoes.py`):
  - `CORRIGE`:
    - 2003: o 3-0 dado e depois remarcado; a derrota de 0-3 para os dois (`gc_ambos`, no `conferir.soma`);
    - 2007: dois abandonados dados 0-0 a um lado;
    - 2013/14: a nota "later annulled" de outro jogo;
    - 2014/15: um resultado para cada lado (`lados`, no `conferir.soma`);
  - `CONSERTA_TEXTO`: as posições trocadas na Poule A de 2003;
  - `TABELAS_FORA`: a fase final de 2016 com 0 jogos e as tabelas da 9ª rodada da Super Ligue Suite de 2021.
- **Identidade pelas notas das páginas** ("were renamed", "changed name to", "new name for"; ver `clubes_ben.py`). O apóstrofo vira espaço no `clube()`, porque "l'Ouémé" virava "loueme". Nomes distintos por colisão: "AS Police Républicaine", "Coton Sport de Ouidah" e "Abeilles de Parakou".
- **ogol** ("Liga Benin", `ogol.com.br/competicao/liga-benin/758`; o menu vem da página da edição 2026/27):
  - rótulos deslocados ("2010" é a 2009/10, "2015" a 2014/15, "2020/21" a 2021), por isso as edições vão por id (`edicoes.OGOL_ID`);
  - jogos só em 2009/10, 2014/15 e de 2018/19 em diante;
  - troca o mando em 2 jogos (2014/15 e 2021) e põe 0-0 nos jogos sem resultado (uns 70 em 2023/24 e 2024/25);
  - chama o AS Sobemap de "USSK" e dá o código do antigo "US Kraké" ao USS Kraké novo (2024/25 em diante).
- **Wikipédia:** as listas de campeões dos artigos en ("Benin Premier League", "Previous champions") e fr ("Championnat du Bénin de football", "Palmarès"), 2ª fonte do campeão: as duas batem nos 43 anos. As tabelas dos artigos de temporada em francês ("Foot classement") são a 3ª fonte. Os artilheiros (en, 2019/20 a 2023/24) não têm 2ª fonte e ficam de fora.

**Cabo Verde (`cpv-1`):**
- **Escopo (pesquisa de 22/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** a fase nacional do
  campeonato (o torneio entre os campeões das ilhas) desde a independência, como a lista da RSSSF
  (`tablesk/kaapvchamp.html`, "after independence": 45 títulos) e a federação (fcf.cv, palmarés desde 1976): 45 edições,
  de 1976 a 2026, todas com campeão. Rótulo em ano civil (a lista usa duas metades: "1975/76" = 1976; "1990/00" é erro de
  digitação de 1999/00, a de 2000: `ROTULO_LISTA`). Fora: a era colonial (1952/53 a 1973/74) e os títulos não oficiais de
  1938/39 a 1950; 1975, 1979, 1982 e 1986 (sem disputa); 1978 (final nacional não jogada, "not awarded"); 2020 e 2021
  (canceladas sem jogos); 2026/27 (em andamento); os campeonatos das ilhas, a Taça Nacional, a Supertaça e os torneios.
- **Decisões do Guilherme (23/12, opção A em todas):** a era colonial fica de fora; só a fase nacional; ano civil; 1978
  fora; 1976 a 1998 com os jogos que a RSSSF tem; 1993 com a 2ª mão da final abandonada a 2-2 (entra como "abd"; o placar
  da interrupção fica no jogo) e a Académica do Sal campeã; Académica Operária, Sal-Rei FC, Académica do Sal e Académico
  do Aeroporto são quatro clubes.
- Trechos pela seção da página (`ler_rsssf.secao` e `FIM_SEMPRE`: começa no último "Campeonato Nacional" / "National
  Championship" dos 45 primeiros; 1997 e 1998 depois da frase "Championship played out ..."; acaba nos campeonatos das
  ilhas, na Taça ou num torneio). 1977 sem página (só o campeão e o vice: `SO_CAMPEAO`). 17 anos com só parte dos jogos
  (`incompleta`, 1976 a 1997); 1995 sem vice (`SEM_VICE` no `importar.py`); as tabelas de 1994 (depois da 2ª rodada) fora
  (`TABELAS_FORA`). 2 pontos por vitória até 1996; 3 de 1997 em diante. A regra das outras ligas "tabela com até 60%
  dos jogos é parcial" fica desligada no `conferir.py` (os grupos têm 5 ou 6 jogos e os finalistas jogam mais 4).
- Casos especiais (`explicacoes.py`): 1976 (o 0-3 da volta da final pela lista e pela Wikipédia en: `CORRIGE`); 2003 (a
  semifinal do Cutelinho, abandonada e dada 0-3: `CORRIGE`; Batuque 1-1 Cutelinho diverge da tabela, sem 3ª fonte);
  2017 (semifinal Ultramarina x Mindelense: ida não jogada com o 0-3 revogado, volta anulada, W.O. de 13/8 pelo
  `CORRIGE`, "[tba]" pelo `CONSERTA_TEXTO`).
- Identidade pela ilha que a RSSSF põe entre colchetes (vira parênteses no `linhas()`; ver `clubes_cpv.py`); "Académica"
  sozinha por edição (`Edicao.nomes`). Nomes com a cidade por colisão: "Barreirense do Maio" e "CS Marítimo do Porto
  Novo".
- ogol ("Liga Cabo Verde", `ogol.com.br/competicao/liga-cabo-verde/762`; o seletor vem da página da competição): as
  edições de 1976 a 2026 pelo ano civil, mas só com jogos de 2009 em diante. Troca o mando em 13 jogos (o
  `outras_fontes.ogol` os tira do casamento e o relatório os lista); em 2010 põe a "Académica Boa Vista" nos 7 jogos do
  Académico do Aeroporto (sem par); 11 placares diferentes (fica a RSSSF, que fecha com as tabelas). Wikipédia: a lista
  de campeões e finalistas do artigo en "Cape Verdean Football Championship" (2ª fonte do campeão: bate em 45; a linha de
  2026 vem com o rótulo "2025", vale o ano do link), os artigos de temporada en de 1999 a 2023 (3ª fonte da tabela) e a
  "List of Cape Verdean league top scorers" (artilheiros com duas fontes em 10 anos).

**Burkina Faso (`bfa-1`):**
- **Escopo (pesquisa de 22/12; o Guilherme aprovou em 23/12):** o campeonato nacional desde a independência (Alto Volta
  até agosto de 1984; Championnat National, Première Division, Ligue 1), como a lista da RSSSF
  (`tablesb/burkfchamp.html`, "Number of Championships (63)") e as Wikipédias en e fr. São 64 edições, de 1960/61 a
  2025/26: 63 com campeão e a 2019/20 sem campeão. Os rótulos vêm das páginas da RSSSF e misturam ano civil e duas
  metades (precedente do Senegal); a lista usa o ano do fim (`ROTULO_LISTA`). Fora: 1981 e 1982 (sem campeonato), a
  2026/27, as copas, a 2ª e a 3ª divisões.
- **Decisões do Guilherme (23/12, opção A em todas):** a 1956/57 (torneios regionais da era colonial) fica de fora; a
  2019/20 entra sem campeão, com a tabela da interrupção; os anos só com o campeão entram sem jogos; 1997/98, 1998/99 e
  2000 entram com o que a RSSSF tem; 2011/12 tem duas fases; USFA = ASFAN = USFAN e ASFA-Yennenga = Jeanne d'Arc; a
  RSSSF é a fonte dos jogos e o ogol confere de 2014/15 em diante. Pela mesma regra, ficam fora os play-offs com a 2ª
  divisão e as tabelas por cidade (2007 a 2008/09).
- Só o campeão em 28 edições (1960/61 a 1988 e 1994 a 1997; nestas, `NUM_CLUBES` = 12 no `importar.py`). A tabela final
  sem jogos (`Edicao.tabelas`) em 1989/90, 1990/91, 1992/93 e 2010/11. A classificação incompleta (`parcial`) em 1984,
  1988/89, 1991/92, 1997/98 e 2000. `incompleta` em 1963/64 (só a ida da final), 1997/98, 1998/99 e 2000.
- 2011/12: os jogos dos grupos A e B vêm das tabelas de confrontos (`ler_rsssf.matriz_por_cabecalho`, `MATRIZES`; a 1ª
  linha não tem a célula da diagonal). A Super Division vem pelas rodadas. A opção A supunha os grupos sem jogos.
- Pontos: 3-2-1 de 1988/89 a 1992/93; 3-1-0 de 1994 em diante; 2-1-0 nos anos sem tabela até 1988.
- Casos especiais:
  - 2004/05: "SONABEL26" (`CONSERTA_TEXTO`), e a linha do ASEC Koudougou não fecha;
  - 2005/06, 2009/10 e 2016/17: jogos dados fora de campo (`CORRIGE`);
  - 2007/08: colunas trocadas em duas linhas. O `importar.pontos_fecham` usa os números dos jogos quando os pontos da
    linha fecham com eles;
  - 2020/21: "awarded 0-3 against both", com 3 gols contra cada um (`conferir.soma`);
  - rebaixamentos pela cota de cidade e pelos play-offs (`SITUACAO_FIXA`).
- Identidade pelas notas das páginas ("Older names", "Founded ... as", "later known as", "aka"; ver `clubes_bfa.py`).
  Siglas que mudam com o ano: "JCB" em 1997/98 e "USCO"/"USC Ouagadougou" em 1998/99. Nomes com a cidade: AS Douanes de
  Ouagadougou e AS Police de Ouagadougou.
- ogol ("Liga da Burkina Faso", `ogol.com.br/competicao/liga-da-burkina-faso`; o menu vem da página da edição 2026/27):
  - tem jogos de 2014/15 a 2025/26, menos a 2019/20; tudo em duas metades (o "1999/00" é o 2000, o "2012/13" é o 2013);
    a 2014/15 aparece duas vezes (vale o id 93155);
  - o ogol devolve com frequência a página de outra competição: repetir o `baixar_ogol.py` até as contagens fecharem;
  - troca o mando em 22 jogos, e em 2022/23 e 2025/26 troca os clubes deixando o placar na mesma ordem (`EXPLICACOES`);
  - o 3º passo do `outras_fontes.casar` aceita até 75 dias, para os jogos adiados.
- Wikipédia:
  - a lista "Previous winners" do en (2ª fonte do campeão; cita a RSSSF) e o palmarès do fr (3ª fonte): batem nos 63
    anos;
  - a caixa "meilleur buteur" dos artigos fr de temporada: artilheiros com duas fontes em 7 anos;
  - as tabelas "Foot classement" do fr (`wiki_tabelas._foot_classement`).

**Essuatíni (`swz-1`):**
- **Escopo (pesquisa de 22/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** a 1ª divisão nacional (Swaziland National Football League em 1971 e 1972, depois Premier League e, desde 2003/04, MTN Premier League), como a lista da RSSSF (`tabless/swazchamp.html`, "Number of Known Titles (51)"): 51 edições de 1971 a 2025/26, todas com campeão. Temporadas como a RSSSF: ano civil de 1971 a 1997 (com a exceção da 1975/76) e duas metades de 1998/99 em diante; em 1998 não houve campeonato (a troca de calendário). Ficam fora 1969/70 ("no information available"), 1973 e 1978-79 (campeão "not known"), 2026/27 (em andamento), as copas, a First Division, as ligas regionais e os play-offs de acesso ("Promotion/Relegation Playoff" de 2016/17, 2024/25 e 2025/26).
- **Decisões do Guilherme (23/12, opção A em todas):**
  - 2019/20 (abandonada pela Covid-19 depois de 18 das 26 rodadas) entra com o Young Buffaloes campeão e a tabela da interrupção.
  - Os rótulos são os da RSSSF: o ogol rotula até 1996/97 um ano antes ("1996/97" é o 1997).
  - 1975/76 e 1993 (tabelas do meio da temporada) e 1994 e 1995 (só os 3 primeiros) ficam só com o campeão.
  - Os jogos soltos das notas da lista (1985, 1986, 1990) não entram.
  - 1997 entra pela tabela de confrontos, com os 3 resultados dados: o Highlanders é campeão pelo replay dado 0-2.
  - O Peacemakers (Mhlume), de 1981 e 1992, fica separado do Mhlume Peacemakers de 2019/20 (ex-Matsapha United).
- **Por período:**
  - Só o campeão: 1974, 1977, de 1980 a 1991 e as 4 edições da decisão. Nelas não há página ou ela não serve.
  - Só a tabela final, em `Edicao.tabelas`: 1971, 1972, 1992, 1996 e 2011/12.
  - 1998/99: a tabela final e um jogo só (`incompleta`).
  - Os jogos rodada a rodada: de 1999/00 em diante.
  - 2 pontos por vitória até 1993; 3 de 1996 em diante. 1994 e 1995 não têm tabela e ficam com 3.
- **Casos especiais:**
  - 1999/00: uma linha "[played later]" repete o "Moved Match" (sai pelo `CORRIGE`).
  - 2002/03: a "Reported Final Table" tem erros que a página marca ("[??]") e fica fora (`TABELAS_FORA`). A classificação é a tabela "based on known and inferred results", e o título foi decidido no play-off "Desempate do título" (Wanderers 1-0 Rovers), sem data na página: a data vem do ogol (`CORRIGE` com `data` e `rodada`).
  - 2006/07: o "awarded 2-0" é a favor do Sundowns (o `CORRIGE` põe 0-2).
  - 2016/17: "possibly later awarded 0-3", mas a tabela conta o 0-1.
  - 2009/10: a tabela diz "Relegated", mas ninguém caiu.
  - 2016/17 e 2024/25: os rebaixados saem do play-off de acesso (`SITUACAO_FIXA`).
  - 2013/14: a 1ª rodada foi adiada para outubro (`INICIO_TEMPORADA`).
- **Identidade pelas notas da RSSSF** ("renamed", "formerly", "reverted"; ver `clubes_swz.py`):
  - Manzini Sundowns = Denver Sundowns; Eleven Men in Flight = XI Men in Flight; Ubombo Sugar = Illovo; Sidvwashini United = Seven Dreams; Umbelebele = Umbelebele/Jomo Cosmos.
  - Fusão vira clube novo: Mhlume United e RSSC United; o Ubombo Flyers fica à parte do Illovo.
  - Vaga vendida não é o mesmo clube: Nsingizini Hotspurs e Ezulwini United.
  - Nomes que repetem os de outros países: "Hellenic (Mangwaneni)" (o da rsa-1 é o da Cidade do Cabo), "Rangers (Shiselweni)" e "Manchester United (Essuatíni)".
- **ogol** ("Campeonato de Essuatini", `ogol.com.br/edicao/premier-league-eswatini-2026-27/224836`):
  - Tem jogos em 2014/15, de 2017/18 em diante e um em 2002/03 (o play-off), usados como 2ª fonte de data, placar e mando.
  - O ogol devolveu a página de outra edição em 5 das 28: o json ficou parcial e foi baixado de novo.
  - Troca o mando em 8 jogos (2014/15, 2022/23 e 2025/26), põe a rodada de 23/12/2017 em 2018 e dá 0-0 em 35 jogos de 2024/25 (`EXPLICACOES`).
  - Chama o Mhlume Peacemakers de 2019/20 de "Mhlume United".
- **Wikipédia:**
  - A lista de campeões do artigo en é a 2ª fonte (51 de 51); a fr e a pt servem de conferência.
  - A lista "Top goalscorers" do artigo en, cruzada com a página da RSSSF, dá artilheiros com duas fontes em 6 anos (COD1-009).
  - Os artigos de temporada en (15) e fr (30) são a 3ª fonte das tabelas.

**Níger (`nig-1`):**
- **Escopo (pesquisa de 22/12; o Guilherme aprovou em 23/12):** o campeonato nacional desde a independência
  (Championnat National, Ligue 1, Superligue), como a lista da RSSSF (`tablesn/nigerchamp.html`, "Championships (55;
  since independence)"): 56 edições, 55 com campeão e 2019/20 sem campeão.
  - Temporadas como a lista: ano civil de 1966 a 1996, 1997/98, ano civil de 1999 a 2004, 2004/05 a 2006/07 em duas
    metades, ano civil em 2008, 2009 e 2010, duas metades de 2010/11 em diante.
  - Fora: as copas, a 2ª divisão, as ligas regionais e a repescagem com a 2ª divisão.
- **Decisões do Guilherme (23/12, opção A em todas):**
  - a era colonial (1952/53 a 1955/56) fica de fora; 1972, 1979, 1995 e 2002 (sem campeonato) e 2026/27 (em andamento)
    também;
  - 2019/20 (abandonada e anulada pela Covid-19) entra sem campeão, com os jogos e a tabela da interrupção;
  - Secteur 6 e Secteur 7 são o Olympic FC e o Sahel SC, e o AS-FNIS é o AS GNN; o nome da época vai no `nomes_fonte`
    (`importar.EPOCAS`);
  - o rótulo de 1988 é "1988";
  - os anos com dados parciais entram com o que a página tem.
- **Anos sem jogos ou com poucos jogos:**
  - de 1966 a 1987, em 1990 e em 2000, só o campeão;
  - 1989, 1991, 1992, 1994, 1997/98 e 1999: a classificação incompleta da página (`Edicao.parcial`);
  - 1993: só a tabela do playoff; 1996: só a final; 1988: só a 11ª rodada (`SO_CAMPEAO`).
- **Ajudas novas em `edicoes.py`:**
  - `Edicao.parcial` aceita uma lista de trechos: o primeiro dá o topo e os outros o resto (2001, 2009, 2010, 2012/13);
  - `Edicao.confere`: em edição com jogos incompletos, as tabelas das fases completas são conferidas (1ª fase de 2009,
    fases finais de 2005/06 e 2010);
  - `Edicao.sistema_fase`: 3-1-0 na fase final de 2003 (3-2-1 na 1ª fase).
- **Casos especiais:**
  - 2003: `CORRIGE` em Sahel x Entente e em Olympic x AS CBK;
  - 2004: Olympic, JS Ténéré e Entente desclassificados (`ANULA_CLUBE`); `ORDEM_FINAL` pela final e pelo 3º lugar;
  - 2004/05: a fase final não está na página (`PRIMEIRA_FASE`, `SEM_VICE`);
  - 2006/07: o Espoir é o vice pela nota da página (`VICE_PAGINA`);
  - 2010/11: faltam as rodadas 21 a 26, e o "annulment revoked" vale;
  - 2012/13: sem vice (`SEM_VICE`);
  - 2015/16: um jogo repetido na página sai (`CORRIGE`);
  - tabelas do meio da temporada ficam em `TABELAS_FORA`;
  - os rebaixados da repescagem vão em `SITUACAO_FIXA` (2008, 2009, 2010);
  - `NUM_CLUBES` e `OBS_LINHA` ficam no importar.
- **Identidade:** pela lista de títulos (Secteur 6 e 7, AS-FNIS) e pelas siglas (ver `clubes_nig.py`). Nomes com a
  cidade: AS Douanes de Niamey (por causa da mtn-1 e da gab-1) e AS Police de Niamey (da mli-1 e da ben-1).
- **ogol** ("Campeonato do Níger", `ogol.com.br/competicao/campeonato-do-niger/3285`; menu da edição 2015/16; o rótulo é
  o ano do fim):
  - tem os jogos de 2016/17 a 2022/23, menos 2019/20: 1.150, todos casados;
  - o `outras_fontes.casar` ganhou um 3º passo: mesmo par, mesmo mando e mesmo placar, em qualquer data, porque o ogol
    erra o ano em 2016/17 e em 2022/23;
  - as páginas são pedidas pelo endereço com o nome da edição (`baixar_ogol.SLUGS`): o "/edicao/-/<id>" devolvia outras
    competições.
- **Wikipédia:**
  - 2ª fonte do campeão: a lista "Previous champions" do artigo en "Super Ligue (Niger)" e o "Palmarès" do fr; batem nos
    55 anos;
  - 3ª fonte das tabelas: os artigos de temporada en de 2015/16 a 2018/19;
  - artilheiros com duas fontes: nenhum.

**Togo (`tog-1`):**
- **Escopo (pesquisa de 22/12; o Guilherme aprovou em 23/12, opção A em todas as decisões):** o campeonato nacional desde a independência (Championnat National de 1ère Division), como a lista da RSSSF (`tablest/togochamp.html`, "Championships (55; since independence (April 1960))"). São 56 edições de 1961 a 2025/26: 55 com campeão e 2000 sem campeão ("not finished": a Super-Division não foi jogada).
  - Temporadas como a RSSSF: ano civil de 1961 a 1980, 1980/81, ano civil de 1982 a 2002 (a "1999" é a página 1998/99), duas metades de 2003/04 a 2006/07, 2009, 2011/12, 2013, 2014, duas metades de 2016/17 a 2019/20, 2021 (ano civil) e duas metades de 2021/22 a 2025/26.
  - Fora: as copas, as supercopas, os torneios de pré-temporada, a 2ª e a 3ª divisões.
- **Decisões do Guilherme (23/12, opção A):**
  - a era colonial (1934 a 1960, 17 títulos) fica de fora;
  - 1963 ("not known") e os anos sem competição (1977, 1991, 1998, 2008, 2010 e 2015) ficam de fora;
  - 2000 entra sem campeão, com as duas poules na interrupção (`Edicao.parcial`, pela posição na poule e pelos pontos) e os 2 jogos do play-off do rebaixamento;
  - o Lomé 1 (fusão de 1974 a 1977) é um clube próprio, com 3 títulos;
  - AS Douane = AS OTR;
  - 1979 e 1980 entram com o campeão e o vice (`VICE_PAGINA`).
- **Sem jogos até 2000.**
  - Tabelas (`Edicao.tabelas`) em 1980/81, 1995, 1997, 1999 (os grupos incompletos, com `SO_CAMPEAO`) e 2011/12.
  - Classificação incompleta (`Edicao.parcial`, com o `parcial()` do Togo) em 1983, 1984, 1988, 1989, 1990, 1992, 1993, 1994, 1996 e 2002. Os participantes sem posição ("Other participants", " .Clube") vêm depois, na ordem da página, com a observação, e não são vice. 1984 fica sem vice (`SEM_VICE`: a tabela é de três rodadas antes do fim).
  - Jogos de 2001 em diante. 2001 e 2002 são `incompleta`. Em 2001, a Super Division é conferida (`conferir.FASES_COMPLETAS`), e os outros 10 clubes saem das tabelas dos grupos com o saldo no lugar dos gols (`TABELAS_SALDO`, `ler_rsssf.tabela_saldo`).
- 2 pontos por vitória até 1993; 3 de 1994 em diante (1992 e 1993 sem números).
- Casos especiais:
  - 1997: a linha do Gbohloé-Su soma 21 jogos em 22 (`CONSERTA_TEXTO`);
  - 2004/05: a "Second Stage" dá as 8 primeiras posições (`TABELAS_CLASS`);
  - 2005/06: Kakadlé desistiu (`ANULA_CLUBE` e `SITUACAO_FIXA`); o "n/p" com "3-0 awarded" vai pelo `CORRIGE`;
  - 2009: dois jogos dados aos adversários do Maranatha e revogados pelo CAS (`CORRIGE` com "oficial": None);
  - 2013: "0-3 [apparently awarded; originally reported 0-1]" (`CORRIGE` com "campo");
  - 2014: derrota por 0-3 para os dois (`CORRIGE` com "gc_ambos");
  - 2019/20: parado pela Covid depois da 20ª rodada;
  - 2021: poules + mata-mata (`ORDEM_FINAL`);
  - 2021 e 2021/22: as rodadas misturam as duas poules (`GRUPO_PELA_TABELA`).
- Identidade pelas notas da RSSSF (ver `clubes_tog.py`): AS OTR = AS Douane; AC Barracuda = AS Togo-Port ("renamed", 2023/24); o Lomé 1 é um clube próprio; ASKO Kara e ASC Kara são separados; Etoile Filante de Lomé (há o de Koutiala no mli-1).
- ogol:
  - competição "Campeonato do Togo", id 4898; o menu vem da página da edição 2025/26, id 209721;
  - os jogos de 2017/18 a 2025/26, todos casados; a 2021 é a "2020/21";
  - devolve páginas de outra competição e precisou de várias tentativas com pausa;
  - nenhum mando invertido;
  - datas um ano depois em 15 jogos de 2017/18 e semanas antes em 39 de 2023/24, casadas pelo 3º passo do `outras_fontes` (par de clubes e placar); 0-0 em 13 jogos de 2024/25 que a RSSSF tem com outro placar (`EXPLICACOES`).
- Wikipédia:
  - a lista "Previous winners" do artigo en "Togolese Championnat National" (2ª fonte do campeão: bate em 55 de 55) e a lista "Top goalscorers" (artilheiros com duas fontes em 2000 e 2013);
  - artigos de temporada só em 2016/17, 2017/18, 2018/19 e 2022/23.

**Moçambique (`moz-1`):**
- **Escopo (pesquisa de 22/12; o Guilherme aprovou em 22/12):** o campeonato nacional desde a independência (Campeonato
  Nacional, Liga Moçambicana, Moçambola), como a lista da RSSSF (`tablesm/mozchamp.html`, "Championships (49)") e a
  Wikipédia pt ("49 (1976-2026)"): 49 edições, todas com campeão. Temporadas: ano civil de 1976 a 1997, 1998/99, 1999/00
  e 2000/01 em duas metades, ano civil de 2002 em diante. Fora: as copas, a 2ª divisão e os campeonatos provinciais.
- **Decisões do Guilherme (22/12, opção A nas três):** a era colonial (os campeonatos de Lourenço Marques e o "Moçambique
  Colonial", 1955 a 1974) fica de fora; 1998 (a mini-liga do Costa do Sol, "not an official championship") e 2020
  (cancelado pela Covid-19 antes da 1ª rodada) ficam de fora; de 1976 a 1999 entram a fase de zonas e a fase final (o
  "Campeonato Nacional" da página), sem os campeonatos provinciais. Pela mesma regra, ficam fora o "Qualifying
  Tournament" de 1999/00 (as séries que davam 6 vagas na liga de 12) e o play-off de acesso de 2006.
- De 1976 a 2000/01 os trechos vêm por linha (`_TRECHOS` em `edicoes.py`), na ordem das fases (1991 e 1993 a 1996 trazem
  a fase final antes das zonas). As zonas viram grupos N, C e S (`ler_rsssf.linhas`). Anos com só parte dos jogos:
  `incompleta`; classificação incompleta da página (`parcial`) em 1982, 1983, 1984 e 1997; só o campeão em 1986
  (`SO_CAMPEAO`); o pódio da página em 1981 e 1989 (`ORDEM_FINAL`) e o vice da página em 1988, 1993 e 1996
  (`VICE_PAGINA`, no `importar.py`); tabelas depois de poucas rodadas fora (`TABELAS_FORA`, e o `conferir.py` marca como
  parciais "Table (rd 4)", "Top table" e "Tio Final Table"). 2 pontos por vitória até 1994; 3 de 1995 em diante.
- Casos especiais: 1981 (o "Palmeiras" da Zona Norte é o de Quelimane: `CONSERTA_TEXTO`); 1984 (a tabela diz "relegated",
  a nota "no relegations": sai); 1991 e 1992 (jogo mandado repetir e jogo abandonado: `CORRIGE`); 2013 ("to be annulled
  and replayed", mas valeu: `CORRIGE`); 2021 (o play-off do rebaixamento não foi jogado: `SITUACAO_FIXA`); 2025 (parado
  em 18/12 com 158 dos 182 jogos).
- Identidade pelas notas das páginas ("now called", "ex-", "new name of", "formerly"; ver `clubes_moz.py`). O "ex-" dos
  nomes de 1978 sai na leitura (o leitor comum recusava o mandante em minúscula).
- ogol ("Liga Moçambicana", `ogol.com.br/competicao/liga-mocambicana`; o menu vem da página da edição 2026): os jogos de
  1999/00 a 2026, pelo ano civil (o "2000" é a 1999/00, o "2001" a 2000/01). Troca o mando em 28 jogos de 2010 a 2026
  (`EXPLICACOES`). Wikipédia: a lista de campeões e vices do artigo pt "Campeonato Moçambicano de Futebol" (2ª fonte do
  campeão: bate em 47 anos; 2004 diverge, 2026 falta) e a lista "Top goalscorers" do artigo en "Moçambola"
  (artilheiros com duas fontes em 14 anos).

**Uganda (`uga-1`):**
- **Escopo (pesquisa de 22/12; o Guilherme aprovou em 22/12):** o campeonato nacional (National League, Super League,
  Premier League), como as "official championships" da lista da RSSSF (`tableso/oegchamp.html`, "oeg" de Oeganda): 57
  títulos, de 1968 a 2025/26. Temporadas como as páginas: o "1968" da lista é a 1968/69 (a 1969 é outra edição), o
  "2003" a 2002/03 e o "2007" em diante as duas metades (`ROTULO_LISTA`); 2002 e 2002/03, 2006 e 2006/07 são edições
  diferentes. Fora: a 2026/27, as copas e as divisões de baixo.
- **Decisões do Guilherme (22/12, opção A nas três):** antes de 1968 (a Kampala and District Football League, 1949 a
  1964, e os títulos não oficiais de 1966 e 1967) fica de fora; 1972 e 1973 ("annulled"; algumas fontes dão o Simba)
  entram sem campeão, com o topo da classificação na interrupção (`Edicao.parcial`); 2012/13 só com a FUFA Super League
  (KCCA campeão; `Edicao.trechos` até a linha 455), sem a Bell Uganda Super League (Maroons). Pela RSSSF: 1991 e 2019/20,
  parados com mais de 75% dos jogos, com o líder campeão.
- 1968/69 a 1991 pela página "Various Data 1925-1991" (`oeghist.html`): a tabela final pela seção do ano (`Edicao.hist`)
  ou, nos anos com alguns jogos, um trecho com as linhas da seção (sem a copa). 1978 como classificação incompleta (as
  linhas do Nytil e do Black Rhino não fecham na página); 1986 com a linha do Buikwe consertada (`CONSERTA_TEXTO`). 2
  pontos por vitória até 1993.
- Casos especiais: 2000 (State House desistiu, resultados cancelados: `ANULA_CLUBE`); 2002/03 (os jogos do Akol no
  returno, "ann ... [annulled; originally 3-0]", viram anulados com o placar original); 2005 (3 grupos, mata-mata do
  título e grupo do rebaixamento); 2009/10 (a tabela tira 3 gols por jogo não comparecido); rebaixados que a tabela não
  marca em 1996, 1997, 2002 e 2023/24 (`SITUACAO_FIXA`).
- Identidade pela lista de títulos ("includes ...") e pelas notas das páginas ("renamed", "aka", "formerly"; ver
  `clubes_uga.py`). Nomes com a cidade: Pamba de Lira (tan-1) e Uganda Police FC (o Police FC da tri-1).
- ogol ("Uganda Premier League", `ogol.com.br/pais/uganda`): os jogos de 2016/17 a 2025/26 (antes, só o campeão, e os
  rótulos de antes de 2006/07 não batem com o ano civil); troca nomes em três anos (ver `clubes_uga.py`). Wikipédia: o
  palmarès do artigo fr "Championnat d'Ouganda de football" (2ª fonte do campeão: bate nos 57 anos), a lista "Top scorers"
  do artigo en (artilheiros com duas fontes em 6 anos) e os artigos de temporada (3ª fonte das tabelas).

**Quênia (`ken-1`):**
- **Escopo (pesquisa de 16/12; o Guilherme aprovou em 16/12):** o campeonato nacional (Kenyan National Football League,
  Super League, Premier League), como a lista da RSSSF (`tablesk/kenyachamp.html`): 62 títulos, de 1963 a 2025/26.
  Temporadas como as páginas (ano civil até 2018, duas metades depois, e 1970/71 e 2002/03 a 2006/07); a lista usa o ano
  do fim nesses anos (`ROTULO_LISTA`). Fora: 1962 (sem campeonato), a liga rebelde de 2003/04, a 2026/27, as copas e as
  divisões de baixo.
- **Decisões do Guilherme (16/12, opção A nas duas):** 1961 e 1971 (abandonados) e 2021/22 ("declared null and void" em
  09/11/2023, com o Tusker FC em 1º; a Wikipédia o dá campeão) entram sem campeão; 2003/04 com a liga oficial (KFF/STC) e
  o torneio de 8 clubes que deu o título ao Ulinzi Stars (dois trechos da página: `Edicao.trechos`), sem a liga rebelde
  (KNFL). Pela RSSSF: 1969 (Nakuru All Stars) e 2002/03 (o título do Nzoia cassado, a final refeita: `ORDEM_FINAL`).
- Casos especiais: 2006/07 com a KPL e a KFF PL paralelas e depois a liga unificada (os jogos do AFC Leopards e do
  Shabana da liga paralela não contam; Kangemi United desclassificado e Mumias Sugar dissolvido: `ANULA_CLUBE`); as
  linhas "record at disqualification:" (campanha do excluído, sem o nome) saem no `linhas`; 2000 com os grupos
  "Sportsman Zone" e "Tusker Zone" (patrocinadores; viram Group A e B).
- Identidade pela lista de títulos e pelas notas das páginas (ver `clubes_ken.py`); vários nomes curtos mudam de clube
  com o ano ("Police", "Eldoret", "Kisumu", "Muhoroni Youth"). Nomes com a cidade ou o ano: Bandari de Mombasa (tan-1),
  Caledonians de Nairobi (arg-1), Black Stars (1964) e Brazil (1965) (jam-1).
- ogol ("Kenya Premier League", `ogol.com.br/pais/quenia`): todos os jogos de 2009 a 2025/26; o ogol dá nomes de hoje a
  anos antigos ("Vegpro FC" é o Karuturi Sports). Wikipédia: a lista do artigo "Kenyan Premier League" (copiada da
  RSSSF) e os artigos de temporada, 3ª fonte das tabelas. Artilheiros: só 2008 com duas fontes.

**Senegal (`sen-1`):**
- **Escopo (pesquisa de 16/12; o Guilherme aprovou em 16/12):** o campeonato nacional desde a independência, como a lista
  da RSSSF (`tabless/senechamp.html`, "since independence"): 62 títulos, de 1959/60 ("1960") a 2025/26. Temporadas como
  as páginas (ano civil ou duas metades); a lista usa o ano do fim (`ROTULO_LISTA`). Fora: 1961 a 1963 ("not disputed"),
  a 2026/27 (em andamento), as copas e as divisões de baixo.
- **Decisões do Guilherme (16/12, opção A nas duas):** o campeonato de antes da independência (1955/56 a 1958/59) fica
  de fora, como na Guiné; 1965 ("not awarded") e 2019/20 ("abandoned", covid-19) entram sem campeão (64 edições). 1966:
  vale a RSSSF (Saint-Louisienne); a Wikipédia dá o Olympique de Thiès (como a D-44).
- Pontos: 3-2-1 em 1959/60 ("3-2-1 points system"); 2-1-0 até 1990/91; 3-1-0 desde 1991/92.
- Casos especiais: 2006/07 com o "Tournoi du CCPC" dos clubes rebeldes (fora: encerra o trecho) e 9 jogos com 0-2 para
  os dois; 2010/11 e 2011/12 com os jogos do ogol (em 2011/12 a fase final está nas rodadas 1 a 6 do ogol, depois do fim
  dos grupos: `ler_rsssf.OGOL_FASE_DEPOIS`); 1992/93 com o Dial Diop desclassificado (`ANULA_CLUBE`); 1996 com a
  campanha do ETICS errada na tabela (`CONSERTA_TEXTO`).
- Identidade pela lista de títulos e pelas notas das páginas (ver `clubes_sen.py`); o SEIB fica separado do Sonacos (os
  dois na liga de 1988/89, embora a RSSSF some os títulos). "AS Douanes de Dakar" e "ASC Police de Dakar" levam a cidade
  (os da Mauritânia estão na mtn-1). O ogol dá nomes de hoje a anos antigos ("Mbour Petite Cote" para o Touré Kunda,
  "ASSUR" para o CSS).
- ogol ("Ligue 1", `ogol.com.br/pais/senegal`): todos os jogos de 2010/11 a 2025/26 (rótulos de duas metades: o
  "2012/13" é a 2013 da RSSSF, o "2020/21" a 2021). Wikipédia: a lista de campeões do artigo "Senegal Premier League"
  (copiada da RSSSF; diverge só em 1966) e os artigos de temporada em inglês (28) e em francês (38), 3ª fonte das
  tabelas.

**Botswana (`bot-1`):**
- **Escopo (pesquisa de 16/12; o Guilherme aprovou em 16/12):** o campeonato oficial, desde 1966, como a lista da RSSSF
  (`tablesb/botschamp.html`): 51 títulos, de 1967 a 2025/26. Temporadas como as páginas: ano civil até 1999 e em 2003;
  duas metades de 1999/2000 em diante (a lista usa o ano do fim: o "2000" é a 1999/00 ... o "2026" a 2025/26). Fora: a
  liga da época colonial (Bechuanaland Union, 1949 a 1977), os anos sem campeão conhecido (1966, 1968, 1971 a 1977), a
  2020/21 ("not held"), a 2026/27 (em andamento), as copas e as divisões de baixo.
- **Decisões do Guilherme (16/12, opção A nas duas):** a "Mini League" de transição de 1999 entra, com a nota da RSSSF
  ("this title may not be official"); 1967, 1969 e 1970 entram sem jogos, só com o campeão (Gaborone United).
- Casos especiais: 2003 é a "Mini-League" depois da briga da BFA com a BOSA, com desempate do título (Fighters 2-1
  Police); 2003/04 só tem uma tabela "reportada" (campeão e vice pela página: `ORDEM_FINAL`); 2015/16 teve desempate do
  título (a federação: o título não pode vir só de jogos decididos fora de campo); 2019/20 abandonada pela covid (a
  tabela do abandono vale); 2023/24 com 12 jogos "awarded 0-0 loss to both" (o leitor da bot-1 troca o "loss to both"
  pelo "loss against both" do leitor comum); 2011/12 com os jogos do ogol (a RSSSF só traz a tabela).
- Identidade pelas notas das páginas (ver `clubes_bot.py`); "Black Lions de Gaborone" leva a cidade (o Black Lions da
  Jamaica está na jam-1: o carregador recusa nome repetido de outro país).
- Pontos: 2-1-0 até 1992; 3-1-0 desde 1993 (a tabela do meio de 1996 e a de 1997). Artilheiros: só as 4 temporadas com
  duas fontes (COD1-009).
- ogol ("Botswana Premier League", `ogol.com.br/pais/botswana`): todos os jogos de 2009/10 a 2025/26 (nada antes; 2020/21
  vazia). Wikipédia: a lista de campeões do artigo "Botswana Premier League" (51 de 51 iguais, mas copiada da RSSSF) e os
  artigos de temporada em inglês (13) e em francês (21), 3ª fonte das tabelas.
- Classificação incompleta com posições puladas (1994: "1. 2. 3. . 11. 12."): fica a posição da página
  (`parcial_class`, como pede o GUI1-002).

**Mauritânia (`mtn-1`):**
- **Escopo (pesquisa de 16/12; o Guilherme aprovou em 16/12):** o campeonato nacional desde 1976, o primeiro com liga
  nacional, como a lista da RSSSF (`tablesm/maurchamp.html`; a `maurichamp` é a de Maurício): 47 títulos, de 1976 a
  2025/26. Temporadas como as páginas: ano civil até 2005, duas metades de 2005/06 em diante (fora 2009 e 2010); a lista
  usa o ano do fim (o "2006" é a 2005/06 ... o "2026" a 2025/26). Fora: a fase por regiões de 1973/74 a 1975 (campeão
  desconhecido), os anos sem campeonato (1980, 1989, 1996, 1997), a 2026/27 (em andamento), a copa, a supercopa e as
  divisões de baixo.
- **Decisão do Guilherme (16/12, opção A):** em 2024/25 o Al-Hilal de Omdurman e o Al-Merreikh, do Sudão, jogaram como
  convidados, fora da disputa do título ("hors concours"): os jogos entram e a tabela fica como a página (o Al-Hilal em
  1º, "champion d'honneur"); o campeão é o FC Nouadhibou, 2º, e o vice o Chemal FC, 3º (`FORA_DO_TITULO` no importar).
  Os dois levam o nome da `sdn-1` ("Al-Hilal de Omdurman", "Al-Merreikh", país SDN: `clubes_mtn.PAIS`) e caem nos clubes
  que já estão no banco.
- Identidade pelas notas das páginas: ASC SNIM = CF Cansado (2010 a 2013/14); FC Tevragh-Zeïne = FC Khaïry; Chemal FC =
  ASC Tidjikja = El Ahmedi; Nouakchott King's = ASC Zem-Zem = NASR de Sebkha; FC Ksar = ACS Ksar = ASC Sonader Ksar;
  ASC Police = ASC Corpus Police; AS Armée Nationale = AS Forces Armées (ASFA). Separados: os cinco Trarza de Rosso,
  Amicale Douanes (1988) e AS Douanes (2021 em diante), Ittihad Assaba e ASC Itihad de Sélibaby.
- Pontos: 2-1-0 até 1993 (as somas das tabelas de 1988 e 1992 fecham assim); 3-1-0 desde 2000. Artilheiros: só as 8
  temporadas com duas fontes (a página da RSSSF e a lista "Top goalscorers" da Wikipédia en; COD1-009).
- ogol ("Super D1", `ogol.com.br/edicao/super-d1-2026-27/227013`): todos os jogos de 2017/18 a 2025/26 e 12 de 2005/06,
  2ª fonte (data e placar; os 13 jogos com o clube "999999" de 2017/18 ficam de fora). Wikipédia: a lista de campeões
  do artigo "Super D1" (47 de 47 iguais) e os artigos de temporada em inglês (9) e em francês (20), 3ª fonte das tabelas.

**Guiné (`gui-1`):**
- **Escopo (pesquisa de 16/12; o Guilherme aprovou em 16/12):** o campeonato nacional desde a independência, de 1965 a
  2025/26 ("Championnat National", "Ligue 1"), como a lista da RSSSF (`guineachamp.html`, "since independence"): 54
  títulos e 1997 ("championship cancelled"). Temporadas como as páginas: o "1988" da lista é a 1987/88, o "2005" a
  2004/05, o "2013" a 2012/13. Fora: o campeonato de antes da independência (1937 a 1957), os anos sem campeonato (1973
  a 1977, 1999), a copa, a supercopa e as divisões de baixo.
- **Decisões do Guilherme (16/12):** onde a Wikipédia en diverge (1965, 1970, 1982; e os títulos de 1969 e 1973 a 1977,
  anos sem edição na RSSSF), vale a RSSSF, com nota (como a D-44); 2004 (sem campeonato) entra sem jogos, com o Fello
  Star, vencedor da copa e campeão pela federação (a RSSSF o conta).
- Identidade: Conakry II = Hafia FC, Conakry I = AS Kaloum Star (a lista da RSSSF); o Conakry 2e arrondissement (campeão
  de 1970) é separado. Nomes que já existiam no banco levam a cidade: "Satellite FC de Conakry", "Milo FC de Kankan",
  "FC Renaissance de Conakry".
- Pontos: 2-1-0 até 1992; 3-1-0 desde 1998. Artilheiros: só as 5 temporadas com duas fontes (a página da RSSSF e a lista
  "Top goalscorers" da Wikipédia; COD1-009).
- O ogol não tem a liga. Wikipédia en: a lista de campeões do artigo da liga (53 de 53 casadas; 3 divergem, as da
  decisão) e 6 artigos de temporada (2015/16 a 2019/20, 2022/23), a 3ª fonte das tabelas.

**Zâmbia (`zam-1`):**
- **Escopo (pesquisa de 16/12; o Guilherme aprovou em 16/12):** o campeonato nacional de 1962 a 2025/26 ("Northern
  Rhodesia National Football League", "National Football League", "Premier League", "Super League"), como a lista da
  RSSSF (`zambchamp.html`): 65 títulos, todos com campeão. Ano civil até 2019, duas metades de 2019/20 em diante (o
  "2020" da lista é a 2019/20). Fora: a liga da Rodésia e Niassalândia de 1961, os regionais de antes de 1962, 2026/27,
  a copa, a supercopa e as divisões de baixo.
- Pontos: 2-1-0 até 1990 (as tabelas de 1972 a 1987 contam assim); 3-1-0 desde 1991.
- O ogol não tem a liga. Wikipédia en: a tabela de campeões por clube ("Winning seasons"), 65 de 65 iguais.

**Congo (`cgo-1`):**
- **Escopo (pesquisa de 16/12; o Guilherme aprovou em 16/12):** o campeonato nacional desde a independência, como a
  lista da RSSSF (`kongchamp.html`, "since independence"): 49 campeões e 4 sem campeão (1994, abandonado pela guerra
  civil; 2014 e 2015, abandonados; 2025, o "ad hoc tournament" abandonado), 53 edições. Os anos sem campeonato
  (1962-66, 1972, 1974, 1992-93, 1999) não são edição. Fora: o Moyen-Congo (1953 e 1958) e o Stanley Pool (1923-50), de
  antes da independência; os regionais, a copa, a supercopa, as divisões de baixo.
- Formato: playoff entre os campeões regionais (1961 a 1977/78, 1995 a 2008, 2010 a 2012) ou liga nacional (1979 a
  1991, 2009, 2013 em diante). A lista dá o vice de quase todos os anos e o 3º de 1967 a 1977/78 (`ler_rsssf.TERCEIROS`,
  que entra na classificação das edições sem jogos).
- O ogol não tem a liga. Wikipédia en: lista "Previous winners" (o campeão em negrito; de 2013 em diante o rótulo é um
  link), 52 de 53 iguais à RSSSF (2025 não está nela).

**Líbia (`lby-1`):**
- **Escopo (pesquisa de 15/12; o Guilherme aprovou em 16/12):** o campeonato nacional de 1963/64 a 2025/26, como a lista
  da RSSSF (`libchamp.html`, "a national league championship exists since 1963"): 51 campeões e 3 edições não terminadas
  (1978/79, 2010/11, 2018/19), 54 edições; os anos sem campeonato (1979-82, 2011-13, 2014/15, 2016/17, 2019/20) não são
  edição. Duas metades, fora 1966/68 (uma edição), 1987, 2000, 2016 e 2021 (a Wikipédia chama 2016 e 2021 de "2015–16" e
  "2020–21"). Fora: os regionais de antes de 1963, a copa, a supercopa, as divisões de baixo e a liga da base de Wheelus.
- 1978/79: a RSSSF dá "not finished"; a Wikipédia dá o Darnes "after a vote by the LFF": fica sem campeão, com a nota
  (decisão do Guilherme, 16/12, como a D-44).
- Pontos: 2-1-0 até 1985/86 e em 1992/93; "3-2-1 point system" em 1987 e 1991/92; 3-1-0 desde 1993/94.
- ogol (`liga-libia`, 60 edições, mas jogos só em 2009/10 e de 2020/21 em diante): conferência; a base dos jogos em
  2025/26 (a RSSSF só tem as tabelas), com `Edicao.ogol_fases` ("1" a "4" grupos, "A"/"B" fase final, "F" final).
- Wikipédia en: lista "Champions by season" (em marcadores, `wiki_tabelas.campeoes`) e artigos de temporada
  ("Libyan Premier League 1968-69", "2013–14 Libyan Premier League"; 49 de 54), a terceira fonte das tabelas.

**Costa do Marfim (`civ-1`):**
- **Escopo (pesquisa de 09/12; o Guilherme aprovou em 15/12):** o campeonato nacional de 1960 a 2025/26 (67 edições),
  como a lista da RSSSF ("since independence") e a da Wikipédia (as 67 batem). Ano civil até 2012 (com três páginas de
  duas metades: 1963/64, 1986/87 e 1987/88) e duas metades de 2012/13 em diante. Fora: 1956 e 1958 ("before
  independence"), 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.
- RSSSF: lista em `tablesi/ivochamp.html` (o vice só em 1976); páginas `ivo64`, `ivo81` ... `ivo99`, `ivo00` ... `ivo09`,
  `ivo2010` ... `ivo2026`, e `ivotops.html` (artilheiros de 1992 a 2004). Até 1996 quase só o campeão (tabelas de 1981,
  1991, 1994 e 1995; a final de 1963/64 e de 1984; 1986/87 e 1987/88 com uma ou duas rodadas); jogos de 1997 em diante;
  2011 e 2012 só as tabelas.
- Pontos: 3-2-1 até 1989 (as páginas anotam "3-2-1 points system"), 2-1-0 de 1990 a 1994, 3-1-0 desde 1995.
- O ogol e a ESPN não têm a liga. Wikipédia: "AAAA Ligue 1 (Ivory Coast)" / "AAAA–AA Ligue 1 (Ivory Coast)", lista de
  campeões e de artilheiros (1992 em diante) no artigo da liga.

**Sudão (`sdn-1`):**
- 2000 termina em 2001 (`ano_fim`, RC5-076, 15/12): da 8ª rodada em diante os jogos são de jan-mar de 2001.
- **Escopo (pesquisa de 02/12; o Guilherme aprovou em 02/12):** o campeonato nacional de 1962 a 2026 (61 edições), como a
  lista da RSSSF: o playoff entre os campeões provinciais (o "Shield") até o início dos anos 1990 e a liga nacional depois.
  1963, 1976, 1979 e 1980 sem campeonato; dois campeonatos em 1974 ("1974 (1)" e "1974 (2)"); 2022/23 abandonado, sem
  campeão. Fora: a "Super league" de 2024 (3 clubes e 2 jogos em Dar es Salaam, não oficial), a liga de Cartum, o jogo de
  1934, a copa e as divisões de baixo.
- RSSSF: lista em `tabless/soedchamp.html` (campeão e vice com a cidade; de 2019 a 2021 e em 2023 o ano é o do fim);
  páginas `soed92` ... `soed94`, `soed98`, `soed99`, `soed00` ... `soed09`, `soed2010` ... `soed2026` (sem `soed2024`, a
  "Super league"). Até 1998 só o campeão e o vice (mais os primeiros colocados de 1992 a 1994 e de 1998); 2001 só a tabela.
- Pontos: 3-1-0 em todas as tabelas (desde 1994); antes, 2-1-0.
- ogol: competição `liga-sudao` (o ano vem do fim do nome; "2019" = 2018/19, "2021" = 2020/21); jogos só de 2008 a 2010,
  2017 e 2018 em diante (em 2018 e 2018/19 só a fase final); ligado por id (`edicoes._OGOL`).
- Wikipédia: "AAAA Sudan Premier League" / "AAAA–AA Sudan Premier League", tabela de 15 temporadas (2007 a 2020/21). A
  lista de campeões do artigo da liga começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 e em 1988 (fica a RSSSF).
- **2026:** a RSSSF parou na decisão de 13/07 (título do Al-Merreikh no tribunal); o comitê de recursos a anulou em
  novembro e o pacote dá o Al-Hilal (o 0-1 de campo). O Al-Merreikh recorreu ao CAS: conferir a decisão.

**RD Congo (`cod-1`):**
- **Escopo (pesquisa de 02/12; o Guilherme aprovou em 02/12):** o campeonato nacional de 1964 a 2025/26 (63 edições),
  como a lista da RSSSF: a Coupe du Congo/Zaïre entre os campeões regionais (1964 a 1989 e 1992 a 1997) e a liga nacional
  LINAFOOT (1990, 1991, 1998 em diante). A RSSSF, o ogol e os clubes contam juntos (o Mazembe soma 1966 e 1967). 1969 e
  1970 (não terminados) e 2022/23 (abandonado) sem campeão. Fora: ligas coloniais, ARSC (1958), a copa atual, as ligas
  regionais e provinciais e as divisões de baixo.
- RSSSF: lista em `tablesz/zairechamp.html` (campeão e, nos anos da copa, vice e final; desde 2006 o ano é o do fim, menos
  2010 a 2013); páginas `zaire64` ... `zaire74`, `zaire84`, `zaire88`, `zaire90`, `zaire94`, `zaire97` ... `zaire2026`. As
  páginas trazem também ligas regionais, a copa e as divisões de baixo: cada edição marca o trecho (`edicoes._TRECHO`).
- Pontos: 2-1-0 até 1994, 3-1-0 desde 1995.
- ogol: competição `campeonato-da-rep-dem-congo` (os nomes de liga do ogol não acham: "liga-congolesa" redireciona); jogos
  só em 1964 (a final) e de 2017/18 em diante (sem 2024/25); ligado por id (`edicoes._OGOL`).
- Wikipédia: "AAAA–AA Linafoot", tabela de 14 temporadas (2011 em diante).

**Angola (`ang-1`):**
- 1979 termina em 1980 (`ano_fim`, RC5-076, 15/12). 2007 (RC5-077): a linha do Atlético do Namibe diz 25 jogos com
  4-4-18; `CONSERTA_TEXTO` (26) nas duas cópias da tabela: 13º rebaixado, Juventude do Moxico 14º.
- **Escopo (pesquisa de 25/11; o Guilherme aprovou em 25/11):** o Girabola de 1979 a 2025/26 (48 edições), como a
  federação o numera (2025/26 = "XLVIII Girabola") e os clubes contam os títulos. 2019/20 abandonado (Covid-19), sem
  campeão. Fora: o Campeonato Provincial da era colonial (1941–1974; 1975 abandonado), a Taça e a Supertaça.
- RSSSF: lista em `tablesa/angochamp.html` (parte "Since Independence"; desde 2019 o ano é o do fim da temporada); páginas
  `ango79` ... `ango99`, `ango00` ... `ango09`, `ango2010` ... `ango2026`. Tabela só de 1981 a 1997.
- Pontos: 2-1-0 até 1994, 3-1-0 desde 1995 ("introduction of 3-1-0 point system in 1995").
- ogol: competição `liga-angolana`, mesmo rótulo; jogos só de 1999 em diante.
- Wikipédia: "AAAA Girabola" / "AAAA–AA Girabola", tabela de 43 temporadas (baixada em 02/12/2026; em 25/11 a API
  recusou por excesso de pedidos, com outro agente baixando ao mesmo tempo: se der 429, tentar mais tarde).

**Tanzânia (`tan-1`):**
- **Escopo (pesquisa de 25/11; o Guilherme aprovou em 25/11):** a liga do continente (Tanganica), hoje Ligi Kuu Tanzania
  Bara, de 1965 a 2025/26 (62 edições), com o campeão do continente em todos os anos: é a lista que a TFF e os clubes
  contam (2024 = "30º título" do Young Africans). Fora: a liga de Dar es Salaam (1921–1964), a "Union League" de 1982 a
  2003 (continente x Zanzibar; é o campeão que a lista da RSSSF dá nesses anos), Zanzibar (membro associado da CAF, fica
  fora da lista das 54) e as copas. A mini-liga de transição de 2007 entra (a RSSSF e o Simba a contam).
- RSSSF: lista em `tablest/tanzchamp.html` (de 1982 a 2003, o campeão do continente está na 2ª coluna); páginas `tanz65`,
  `tanz82` ... `tanz91`, `tanz96` ... `tanz99`, `tanz00` ... `tanz09`, `tanz2010` ... `tanz2026`. O "1995/96" e o "1996/97"
  das páginas são os campeonatos que a lista chama de 1996 e 1997; desde 2008 a lista usa o ano do fim ("2008" = 2007/08).
- Pontos: 2-1-0 até 1995 (pelas tabelas até 1989), 3-1-0 desde 1995/96 (pelas tabelas desde 1996/97).
- ogol: competição `liga-tanzaniana`, mesmo rótulo; jogos só de 2007/08 em diante (as edições antigas vêm vazias).
- Wikipédia: "AAAA–AA Tanzanian Premier League", com tabela de 2015/16 em diante.

**Camarões (`cmr-1`):**
- **Escopo (pesquisa de 25/11; o Guilherme aprovou em 25/11):** o campeonato nacional de 1961 a 2026 (66 edições), como a
  lista da RSSSF ("since independence"); "1960" e "1961" da lista são o mesmo campeonato (uma edição, "1961"). Fora: o
  campeonato territorial da era colonial (1936/37 a 1955/56), as ligas do Camarões anglófono até 1972 e as copas.
- RSSSF: lista em `tablesk/kamchamp.html`; páginas `kam61`, `kam68`, `kam79` ... `kam99`, `kam00` ... `kam09`,
  `kam2010` ... `kam2026` (sem página: 1962 a 1967, 1969 a 1977/78, 1984/85, 1992). O rótulo alterna ano civil e duas
  temporadas (mapa em `edicoes._PAG`). Até 1998 só tabela, topo da tabela ou campeão; jogos de 1999 em diante.
- Pontos: 2-1-0 até 1987/88 e de 1991 a 1994; 3-1-0 em 1988/89 e 1989/90 (a página anota) e desde 1995.
- ogol: competição `liga-dos-camaroes`; jogos de 2005 em diante, fora 2013 a 2016 (vazios); **rotula pela data** ("2004/05"
  = 2005; "2011" = 2010/11; "2024" = 2023/24): mapa em `edicoes._OGOL`.
- Wikipédia: "AAAA Cameroonian Premier League" até 2007 (com o ano do fim da temporada), "AAAA–AA Elite One" depois; tabela
  de 1982/83 em diante.

## 6. Armadilhas já encontradas

**RSSSF (Egito):**
- **Nome com apóstrofo perto do fim** ("Razja'h", "Ala'ab"): o leitor comum recusa a linha do jogo (protege de "58' Kempes")
  e o jogo some sem aviso; 2013/14, 2014/15 e 2017/18 perdiam de 10 a 38 jogos. `ler_rsssf.linhas()` tira o apóstrofo.
- **Cidade entre colchetes na tabela** ("8.Al Qanat [Suez]  26 7 9 10 ..."): a linha não é lida e a tabela se parte em duas
  (1991/92 a 1995/96). Vira parênteses em `linhas()`.
- **Autores que continuam na linha de baixo** sem "[" ("   Mohamed Abd Rabbou 22]"): o "Abd" era lido como jogo abandonado.
  `_sem_resultados()` junta a continuação à linha de cima.
- **Listas "Results Ahly:"** (ida e volta na mesma linha, sem data nem mando): ficam de fora.
- **Tabela cruzada** ("Ismaily  xxx 0-1 0-1"): a linha é apagada e os jogos entram à mão (`EXTRAS`).
- **Copa sem título** depois da liga ("Preliminary Round", 2004/05) ou com título curto ("Cup 2001/02"): corte o trecho
  (`FIM_PADRAO` ou linha final explícita).
- **Índice no topo** das páginas de 2009/10 em diante ("First Level", "Egypt Cup", "Second Level"): o campeonato começa no
  segundo "First Level" (`inicio()`).
- **"Championship Playoff"** é um jogo só em 2008/09 (desempate do título) e um grupo em 2013/14, 2024/25 e 2025/26; e
  "Relegation Playoff" é um jogo em 1997/98 e 1998/99 e um grupo em 2024/25: `fases` por edição.
- **Jogo interrompido e completado** (2023/24, Pyramids x Smouha): duas linhas; fica a da continuação (`CORRIGE`).

**ogol (Egito):**
- O calendário vem cortado quando o ogol limita o ritmo (aviso "edição incompleta"): apague o `<id>.json` e baixe de novo
  (as páginas do cache ficam).
- **Cobertura:** jogos de 1964/65 em diante; antes, as edições existem mas vêm vazias.
- **Clube trocado:** "Suez Club" é um código só para dois clubes de Suez; "Bani Ebeid" em 2011/12 é o Telephonat Beni Suef;
  "Team" (1999-2002) não identifica o clube.
- **Temporada abandonada** (2011/12): 0-0 em jogos que nunca aconteceram e "ANU" nos anulados; confira com a tabela no
  abandono.
- **Rodadas recomeçam** na fase final (2025/26: "R1" de novo): a fase sai do segundo encontro do par (`DIVIDE_DEPOIS`).
- Faltam jogos isolados (1990/91 e 1993/94: um Al-Ahly x Ismaily cada).

**RSSSF (Marrocos):**
- **Tabela de confrontos com siglas repetidas** ("KAC" é o Kawkab de Marrakech e o Kénitra na mesma página) e sigla longa
  ("LARACHE"): cada linha da matriz é ligada ao clube da tabela pela campanha mais parecida, e a ordem desempata. Tire da
  conta a linha do clube que desistiu (vários "n/p"), senão a ligação troca clubes de mesma campanha (1959/60).
- **"A bt B" / "A lt B"** (venceu / perdeu sem placar): viram vitória sem placar, com a nota. A marca e a nota ficam
  juntas ("[lt; by 1 goal?]"; `rsssf_africa.so_vencedor` e `sem_marca`): até 15/12 o "[bt]" ia depois da nota da linha
  e o jogo saía como W.O., com a nota embaralhada ("by 1 goal?]  [lt"; 55 jogos em 7 ligas, civ 28). O "V-D"/"D-V"
  (mli-1, civ-1) usa a mesma marca. "drw", "tie" e "draw" (empate
  sem placar) entram com o resultado especial "emp", sem gols (a conferência conta o empate; RC5-084, 15/12). Placar no fim da linha ("COD Meknes  - SA Sale   5-2", anos 1990) volta ao formato comum em `linhas()`.
- **Notas de outra fonte com placares** ("OC Khouribga   38-21 instead of 40-22"): eram lidas como jogos; saem em `_limpa()`.
- **Classificação só com pontos** ("2.USD Meknes  22   59"): `ler_rsssf.parcial()`; o nome acaba no primeiro número.
- **Copa no meio da página** com título "Morocco Cup ..." ou "XVIIIth edition of the Coupe du Trone": no `FIM_PADRAO`.
- **Siglas e nomes curtos dos anos 1990** ("Fes", "KAC", "Ittihad") dependem do ano: `nomes` da edição.
- **Nome grudado no número** na tabela ("Credit Agricole Rabat30"): `CONSERTA_TEXTO`.

**RSSSF (Tunísia):**
- **Células "awd" na tabela de confrontos** (1968/69, 1970/71, 1977/78, 1980/81): o leitor da matriz pula; quem venceu está
  no "NB: X-Y was awarded a win to Z". Entram em `EXTRAS` como W.O. (a tabela conta a vitória sem gols).
- **Nota do resultado dado antes do placar e quebrada** ("[2-0 awarded; originally 0-0; / ... ineligible player]",
  2006/07): o leitor não pega o 2-0; `CORRIGE` com `"oficial": (2, 0)` (chave nova, em `conferir.preparar`).
- **"Groupe A"** (francês) vira "Group" em `linhas()`; **título de grupo com data** ("Group A [Sep 12]"): o leitor comum
  (`rsssf_africa._GRUPO`) passou a aceitar.
- **Jogos da 1ª fase sem o grupo** (2021/22 a 2023/24): `GRUPO_PELA_TABELA` deixa o grupo em branco e a conferência o tira
  das tabelas.
- **"Final Table:" x "Final [data]"**: padrão de fase `^Final\b` pega o título da tabela e some com as tabelas (2021/22);
  use `^(Semi)?[Ff]inal \[`.
- **"Relegation Playoff"** é grupo na maioria dos anos e jogo único em 2023/24; **"Seventh Place Match"** etc. (2012/13,
  2021/22) são jogos de classificação e a ordem final vem deles (`ORDEM_FINAL` no `importar.py`).
- **Rebaixamento fora da tabela** ("NB: AS Marsa relegated", "Barrages" com a 2ª divisão, exclusão, decisão do CAS):
  `SITUACAO_FIXA` no `importar.py`; "Not Relegated" não conta como rebaixado.
- **Tabela partida por erro de digitação** (`tun06`, Club Africain "12 9 3"): `CONSERTA_TEXTO`.
- **"ES" em 1949/50** é o Espérance (o Étoile é "ES Sahel"): `nomes` da edição.

**RSSSF (Argélia):**
- **Índice no topo** de toda página ("Ligue 1", "Coupe Nationale", "Ligue 2"...): a 1ª divisão é a primeira seção depois
  dele; o fim é a seção seguinte do índice ou o padrão de fim, o que vier primeiro (`ler_rsssf.secao()`; o título da copa
  no corpo nem sempre é o do índice). 1999/00 a 2001/02: a 1ª divisão é a "Super Division" (a "Division 1" é a 2ª).
- **Tabela com o nome atual e o da época entre colchetes** ("JS Kabylie ... [as Jamiat Sari' Kawkabi]"); os jogos usam o
  nome da época (JS Kawkabi, MP Alger, NAR Alger...): as regras de `clubes_alg.py` saíram desses colchetes.
- **Listas de jogos que não fecham com a tabela da própria página** (quase todo ano de 1964/65 a 1998/99): o ogol copia a
  RSSSF (mesmos placares) e a Wikipédia confirma a tabela; nada a corrigir sem outra fonte.
- **Rodada copiada** (1974/75, 1975/76) ou repetida (1972/73): o mesmo mandante x visitante duas vezes; procure com um
  contador de pares por temporada.
- **Datas com o ano errado:** jogo adiado listado depois de janeiro faz o leitor comum avançar o ano de novo
  (`ano < ano_fim + 1` em `rsssf_africa.ler`); a Argélia acerta o ano pelo mês (`ler_rsssf._acerta_anos`).
- **"[0-3 awarded; abd at 1-2]"**: o placar vem antes de "awarded"; `linhas()` inverte para "[awarded 0-3; ...]".
  "temporarily awarded ... later revoked" (2002/03) foi tirado com `CONSERTA_TEXTO`.
- **Nome partido por espaços** ("NA Hussein          Dey 1-2", "MO  Constantine") e cidade repetida ("ASPTT Alger
  Alger"): `linhas()`.
- **Tabela "acumulada":** a conferência herdada pula tabela com mais jogos que a soma; na Argélia não há tabela acumulada
  e isso escondia os anos com jogos faltando (desligado em `conferir.py`).

**RSSSF (África do Sul):**
- **Fim do trecho:** copa com o nome entre parênteses ("Datsun Challenge 1982 (NPSL League Cup)"), ligas regionais ("Natal
  Football League", "Transvaal Soccer Board League") e desempates de acesso com a 2ª divisão ("Mvela Golden League
  Platinum Playoffs", 2006/07; "Promotion/Relegation Playoff"): no `FIM_PADRAO` ou linha final explícita.
- **Cidade entre colchetes** na tabela ("Bush Bucks [Durban]"): vira parênteses em `linhas()`.
- **Vitórias + empates + derrotas que não dão os jogos** (1982, 1986, 1993): a linha não é lida e a tabela se parte;
  `CONSERTA_TEXTO`, com os pontos dizendo o número certo.
- **Clube que muda de nome no meio da temporada** (1993, 2007/08) ou "Rangers" que muda de dono por época: regras por ano e
  `nomes` da edição.
- **Clube excluído com resultados anulados** (Royal AM, 2024/25): `ANULA_CLUBE` e a linha "record at exclusion" em
  `TABELAS_FORA`.
- **Rebaixamento pelos desempates de acesso** não vem na tabela: `SITUACAO_FIXA` (15º que some no ano seguinte); venda de
  vaga (comum na PSL) não é rebaixamento.

**RSSSF (Nigéria):**
- **Tabelas dos anos 1990 em outros formatos** ("Teams P W SD GLD L GF GA GD PTS", "P W D L ...", "14  9/ 3   4"): convertidas
  em `linhas()`; o empate com gols valia 2 pontos (o ponto a mais vai no `ajuste_pontos`).
- **"3SC"** (Shooting Stars) começa por número: o leitor comum recusa a linha; trocado em `linhas()`.
- **Nota que continua nas linhas de baixo** cola em outro jogo ("committee annulled ..." marcou como anulado um jogo
  válido, 2023/24): `CORRIGE`.
- **Rodada anulada e jogada de novo** ("Replay Round 20", 2005) e resultado dado depois revogado: `CORRIGE`.
- **"3 points and 3 goals deducted"**: a tabela desconta os gols; os jogos não fecham (explicado).

**RSSSF (Gana):**
- **Nota que lista resultados dados com o placar de campo** ("rd 1 Goldfields 1-0 Arsenal, awarded 0-3", 2003): era lida
  como jogo (os nomes "1 Goldfields", "3 BA United"); descartada, e os jogos das rodadas ficam com o placar dado.
- **"FC Samartex 1996"**: o ano no fim do nome confunde o leitor; vira "FC Samartex" em `linhas()`.
- **2ª divisão regional logo depois da liga** ("Central Regional Division 2", 2017): linha final explícita.

**RSSSF (Camarões):**
- **"awarded 0-0 win to X"**: vitória dada sem gols (a tabela conta a vitória e nenhum gol); o leitor deixa sem resultado.
  `CORRIGE` com `wo_m`/`wo_v` e sem placar (2009/10, 2023/24); "original score stood but points awarded" fica com o placar.
- **Resultado dado marcado "abd" ou "n/p"** ("abd ... [awarded 3-0; 1-0 abd at 75']", "n/p ... [awarded 3-0]"): ficava fora
  da conta; `CORRIGE` com `oficial`.
- **Nota que continua na linha de baixo** ("award of 3-0 annulled, match refixtured", 2024/25) anulou um jogo válido.
- **Rodada copiada** (2000: a 21 repete a 22) e **tabelas "not checked with scores"** (2000) ou duas tabelas (2001: a
  oficial da FECAFOOT e a dos resultados conhecidos).
- **"Poule A"** não é título de grupo para o leitor comum: vira "Group A" em `linhas()`.
- **Artilharia no meio da liga** ("Topscorer (only playoff)", 2004) encerra o trecho pelo `FIM_PADRAO`: trechos explícitos.
- **Fase final que numera depois dos clubes só da 1ª fase** (2019: grupo do rebaixamento 13º a 18º): `TABELAS_FIM` no
  `importar.py`.
- **Dois Aigle Royal** (Moungo, de Nkongsamba; Menoua, de Dschang) e "Aigle" sozinho nos jogos: regra por ano em
  `clubes_cmr.py`.

**RSSSF (Tanzânia):**
- **Zanzibar e a Union League na mesma página**, às vezes logo depois dos primeiros colocados do continente (sem tabela):
  `FIM_SEMPRE` no `ler_rsssf.py` encerra o trecho em qualquer ponto.
- **Clubes do exército com número** ("977 KJ Meru Warriors", "82 KJ Rangers", "44KJ"): o número vira posição ou
  campanha; trocados em `linhas()` ("KJ977 ...").
- **Matrizes de vários tipos:** numerada com a campanha nas pontas (1984: `matriz_numerada`) e por grupo, com siglas e
  "xxx" na diagonal (2000: `matriz_grupos`, só dentro do trecho: a Union League vem em matriz depois).
- **A "Superleague 1991"** é a fase com Zanzibar (Small Simba, Jamhuri): 1991 fica só com o campeão.
- **Tabelas do meio da temporada** (2005) e **linhas de campanha anulada** de clube excluído (2001, 2004): `TABELAS_FORA`;
  vários clubes excluídos na mesma edição: `ANULA_CLUBE` aceita lista.
- **Nota de jogo dado que não valeu** ("may yet be awarded 2-0", 1999): `CORRIGE` com `"oficial": None`.
- "Second level" em nota corrida casava com o `FIM_PADRAO` (que ignora maiúsculas): os nomes de divisão ficam em
  `(?-i:...)`.

**RSSSF (Angola):**
- **Clubes com data no nome** ("1º de Agosto", "17 de Maio", "4 de Abril", e "1º Agosto", "1° de Agosto"): o número
  quebra a linha da tabela e a do jogo; `linhas()` troca pelo extenso ("Primeiro de Agosto") e `clubes_ang.clube()` faz o
  mesmo com os nomes do ogol. Os ids das tabelas mudam depois da troca (as linhas passam a ser lidas inteiras).
- **Nota recuada que cita uma copa** ("    Cup, together with ..."): encerrava o trecho; o `fim_padrao` ignora linhas
  recuadas.
- **Tabela final sem o clube desclassificado** (1998, Kabuscorp): o importar escolhia uma tabela do meio da temporada que
  tinha todos os clubes; `TABELAS_CLASS` com a final.
- **O mesmo jogo duas vezes**, uma delas colada na continuação de uma nota (1999): `CORRIGE` descarta.
- Nomes repetidos em outros países: "ASA" já é o de Arapiraca (vira "ASA de Luanda"); os Benficas levam a cidade.

**RSSSF (RD Congo):**
- **Ida e volta na mesma linha** ("Union St-Gilloise 2-4 5-0 Union Sud-Kasai"): o leitor juntava a volta ao nome do
  visitante; `_ida_e_volta()` separa em dois jogos (a volta com o mando trocado). Também tira a data do começo da linha
  ("23-Feb-68 Englebert 5-1 Sporting") e as linhas com adversário sem nome ("champion of (Butembo)").
- **A página de cada ano mistura competições** (ligas regionais e provinciais, copa, Ligue 2): trecho por edição.
- **Fase final com outro nome a cada ano** ("Final Stage", "Second Group Phase", "Playoff Stage", "Super 8"): o
  `importar` usa a última tabela da fase final para abrir a classificação quando não há tabela com todos os clubes.
- **Tabelas que não valem** (2019/20: "clearly incorrect"; 2020/21: antes da decisão do CAS e a "erroneous" da LINAFOOT):
  trecho mais curto ou `TABELAS_FORA`.
- "awarded 0-3 against both" (derrota para os dois) era lido como vitória de um deles: `CORRIGE` com "awd" sem placar.
- A lista de campeões tem vice com espaço simples depois da cidade ("(Lubumbashi) 0-1 2-0 Banque..."): `campeoes()`
  separa.

**RSSSF (Mali):**
- **Índice no topo das páginas** (2009/10 em diante): "Championnat National Première Division", "Cup Tournaments",
  "Second Level" repetidos antes do campeonato; o trecho começa no último título da 1ª divisão dos primeiros 30.
- **Apóstrofo no nome do mandante** ("Jeanne d'Arc   2-1 Police"): o leitor comum recusa a linha e o jogo some (2008/09,
  2009/10, 2012/13 perdiam jogos); `linhas()` tira o apóstrofo entre letras.
- **"[awarded 0-0 win to X]"** é vitória dada sem gols, não empate: `linhas()` vira "w-l"/"l-w" pelo nome na nota.
  "[0-0 awarded]" sem o vencedor (2005) vai no `CORRIGE`, pela tabela.
- **Derrota para os dois** (2002, boicote; 2009/10, rodada 14 "awarded 0-2 against both"): `CORRIGE` com "awd" sem
  placar; o `conferir.soma` conta um jogo e uma derrota para cada.
- **Grupos misturados por rodada** (2016, 2019/20, 2021): `GRUPO_PELA_TABELA`; "Carré d'As" é a fase final.
- Resultados sem placar: "bt"/"lt" e "V-D"/"D-V" viram vitória sem gols; "drw"/"tie"/"draw" viram empate sem placar ("emp").
- Clubes desclassificados com os jogos anulados (2014/15): `ANULA_CLUBE`.

**RSSSF (Seicheles):**
- **Onde a 1ª divisão começa e acaba:**
  - até 2006 a página começa direto na tabela; depois, no título ("First Division", "Barclays League Division One", "Seypearl Premier League", "Premier League"). De 2010 em diante o topo repete os títulos num índice: vale o último dos 40 primeiros, e as linhas de índice com " | " ficam vazias;
  - acaba no play-off de acesso ("Promotion/Relegation Playoff"), nas copas (Homemakers, Land Marine, Airtel, President's, Intelvision, PillayR, GranKaz, SFF Cup) e nas divisões de baixo;
  - em 2021/22 o play-off de acesso fica no meio dos playoffs de baixo, por isso a edição tem dois trechos.
- **Formatos de linha:**
  - "n/p ... [awarded 2-0]" (os W.O. de 2019/20) e "abd ... [abandoned at 1-1 in 55', awarded 2-0]" (1998) viram "awd";
  - a tabela traz o clube excluído sem posição ("-.Victoria City", 2019/20; Plaisance em 2016; Anse Royale em 2022/23), e ele ganha a posição seguinte;
  - a continuação recuada de uma nota ("    National Champions League", 2022/23) era lida como título de fase.
- **Erros de digitação** (`CONSERTA_TEXTO`): "May 24[?]" e "[Oct]" em 1999, "{Jun 15]" em 2021/22.
- **Tabelas que não fecham na própria página:**
  - 1995: St. Louis com 14+2+7 em 22 jogos, e o Falcons "[5 9 7 24?]";
  - 1997: Western Tigers com 5+3+8 em 18 jogos;
  - 1994: Beau Vallon "[33?]";
  - 1988: "2 points less than fits".
- **2008:** a tabela vem com os números "reported" entre colchetes.

**RSSSF (Somália):**
- A lista `tabless/somachamp.html` tem três blocos: "as Italian colony", "as UN trust area" e "since independence". O
  `campeoes()` lê do terceiro até "Number of Titles"; o "2004-06" vira 2004/06. No fim vem o Inter-State Championship,
  que fica fora.
- Páginas de temporada que faltam ou não servem:
  - de 1967 a 2001 não há página; dão 404 soma67 a soma01, soma05, soma06, soma08, soma09 e soma2014;
  - a soma02 e a soma07 não têm a liga;
  - a soma2010 (2009/10) só tem os resultados do Feynuus;
  - a soma2023 só tem o torneio regional e as copas.
- De 2011 em diante, o topo da página repete os títulos num índice ("First Division", "General Da'ud Cup", "Super
  Cup"...) e depois põe a liga de novo: vale o último título dos 40 primeiros. A liga acaba:
  - nas copas: General Da'ud Cup, Super Cup, One Day Cup, Independence Cup;
  - na 2ª e na 3ª divisões: "Second Division", "Third Division" e "Division One" (em 2019 e 2020, a 2ª divisão se chama
    "Division One");
  - nos torneios regionais.
  O "Championship Playoff" de 2021 é da liga: não pode encerrar o trecho.
- Formatos estranhos:
  - 2003: a tabela traz os pontos e a campanha entre colchetes, sem os gols ("36  Champions  [14 11  3  0 ?]");
  - 2004/06: "[date? (2004)]" virava nota dos jogos; com o "?" depois do dia ("[Nov 4?, 2006]"), o leitor perde o ano;
  - 2021: o "awd" sem placar ("[awarded to Horseed, MCC dns]") vira W.O. pelo nome citado na nota; o empatado em 1º vem
    sem o número da posição;
  - 2018: "[Mar 30}", com chave no lugar do colchete;
  - 2025/26: "Feb" no lugar de "Jul" na rodada 20.

**RSSSF (Djibuti):**
- A 1ª divisão começa no título "Championnat National de 1ère Division" (2002/03 a 2007/08), "Championship" (2008/09 a
  2010/11) ou "Championnat national de la 1ère division" / "1ére division" (de 2011/12 em diante); de 2009/10 em diante o
  topo repete os títulos num índice: vale o último dos 40 primeiros. 2000/01 e 2001/02 não têm título (trechos por linha).
  Acaba na Coupe du 27 Juin / Coupe de Djibouti, na Super Coupe, na Super Ligue (2017 a 2019), na 2ª e na 3ª divisões e
  nos torneios regionais e de jovens.
- "Round ?" e "other infos." não são reconhecidos pelo leitor comum (a rodada de cima continuava): os jogos debaixo deles
  ficam sem rodada. Muitos jogos dos anos 2000 vêm sem placar ("A  -  B", "A  ---  B", "ppd") e ficam de fora; "bt", "lt"
  e "drw" entram sem placar.
- Nomes com número: "Q5" (uma letra só: o leitor recusava o nome e o jogo sumia) e "EAD/PK 12" (o "12" entrava nos
  números da tabela e a tabela se partia) viram marcas na leitura e voltam depois (`_NUMERADOS`).
- 2024/25: a nota de seis linhas embaixo do jogo combinado (começa por "[" sem palavra-chave) era lida como os autores
  dos gols; vai inteira para a nota (`_nota_longa`). "[awarded 0-0 loss to both, originally 1-2]" vira "against both".
- 2008/09: "(goal record: 55-21 after 18 rounds)" no nome do 2º dá os gols e os jogos da classificação incompleta.

**RSSSF (São Tomé e Príncipe):**
- **Lista e páginas:**
  - a lista é `tabless/saotomechamp.html`: vale o bloco "since independence" até "Number of Titles (40)"; o bloco "before independence" (a era colonial) fica de fora;
  - a lista dá o campeão e o vice com a ilha entre colchetes e o placar da final do ponto de vista do campeão, não do mandante (em 1984/85 a lista diz "Praia Cruz 2-0 Porto Real" e a página, "Porto Real 0-2 Praia Cruz"); "bt" é só o vencedor;
  - as páginas são `saotome76` a `saotome99`, `saotome00` a `saotome09` e `saotome2011` a `saotome2026` (a `saotome09` é a 2009/10 e a `saotome2022`, a 2021/22); 77, 78, 91 a 93, 96, 98, 02, 05, 07, 08, 2010, 2021 e 2027 dão 404;
  - `saotome83` e `saotome2020`, fora da lista, só têm torneios e taças;
  - a `saotome76` só tem um jogo da liga de São Tomé e o campeão.
- **Começo e fim da fase nacional:**
  - começa no "Campeonato Nacional" sozinho na linha (de 2009/10 em diante o topo tem antes um índice, "Campeonato Nacional | Taça Nacional | ...", que não conta), no "21st National Championship" (2001, perto da linha 309, depois da liga de São Tomé) ou na "Final [...]" do topo (2002/03, 2004 e 2006/07, sem título);
  - em 1988/89, 1999 e 2000 a fase nacional vem depois das ligas das ilhas;
  - acaba em "São Tomé Championship", "Campeonato de São Tomé", "Second level", "Taça Nacional", "Supertaça" ou "Cup Tournaments".
- **Outras leituras:**
  - a ilha também vem entre colchetes nos jogos ("Inter Bom-Bom [São Tomé]", 2000): o leitor comum a tomava por nota e ela vira parênteses;
  - os autores vêm com vírgula entre o nome e o minuto ("Lulu, 57, 87; Chinho, 55", 1988/89; 1999) e, em 2000, entre parênteses na linha de baixo;
  - em 2026 a escalação vem logo depois dos autores ("1º de Maio:    Safu, Tó, ...", continuando recuada) e sai do trecho, como os árbitros;
  - "First Leg"/"Second Leg" sem título "Final" de 2013 em diante, e "National Title Playoff (one leg)" em 1999, são a final;
  - na final de 2009/10, "[abandoned at 3-1 in 56'; Vitória walked off, result stood]" é lido com o 3-1 valendo.

**RSSSF (Eritreia):**
- A lista (`eritchamp.html`) tem três blocos: "before independence", "as part of Ethiopia" e "since independence". Ela
  usa o ano final ("1996" é a página 1995/96, "2007" a 2006/07), menos em "2018/19" e "2025/26". Os anos seguidos com o
  mesmo campeão vêm juntos ("1998–2000", "2009–2014") na Wikipédia en, e o `wiki_tabelas._anos` os separa.
- As páginas são curtas e trazem quase só os jogos de um clube, o Tesfa, que é a fonte delas em 2004/05, 2008 e 2009.
  Também há tabelas do meio do campeonato ("Table (Jun 4):", que o `conferir.py` marca como parcial), tabelas só com o
  saldo ("+9") ou só com os pontos (o leitor comum não as lê, e elas vão pelo `parcial`) e resultados escritos como "bt",
  "lt", "drw", "unk" e "-". O "unk" e o "-" ficam de fora; o "[abd]" na nota não é marcado pelo leitor comum.
- 2008: uma linha da tabela não soma ("6.Al-Tahrir 22 9 4 8"), e o leitor comum partia a tabela em duas (`TABELAS_FORA`).
- 2018/19: "[results reported Jun 5]" é a data da notícia, não a dos jogos.
- 2024: os grupos vêm numa lista de participantes antes dos jogos. 2025/26: as tabelas dos dois grupos vêm antes dos
  30 jogos, sem dizer o grupo. Nas duas páginas, o título do último grupo contaminava os jogos.
- A página erit2018 (3 jogos, "competition (nor season) clear") é ligada pela navegação e fica de fora.
- Os autores com quantidade de dois dígitos ("Khald Abdullah (10)") pediram a regex `\d{1,2}` no `autores.py` da liga.

**RSSSF (Chade):**
- A lista é `tablest/tsjachamp.html` ("tsja" de "Tsjaad", o nome holandês; `chadchamp`, `tchadchamp` e `tsjadchamp` dão 404)
  e as páginas são `tsjaYY` (até 09) e `tsjaYYYY` (de 2010 em diante); não existem as de 1988 a 2001, a tsja07 nem a
  tsja2015. A tsja2014 é a "Chad 2014/15", a tsja2020 a "Chad 2019/20" e a tsja2023 a "Chad 2022/23", mas a lista diz
  2014/15, 2020 e 2023. Depois da contagem, a lista traz a dos campeões do Chari-Baguirmi, que fica de fora.
- A fase nacional começa no título ("National Championship", 2009/10; "Championnat National", "Championnat National
  Intégral 2018"...): vale o último dos 40 primeiros, porque o topo repete os títulos num índice. Acaba nas copas ("Coupe
  du Tchad", "Coupe Nationale"), na supercopa ("Supercoupe du Tchad"), nas "Regional Leagues", na "Première Division
  (Ligue de N'Djamena)", no "Tournoi de la Paix" e na navegação do fim da página.
- Os índices de navegação ("Group Stage | Knockout Stage", "Group A | Group B", "Poule A | Poule B", "Zône 1 | Zône 2")
  viravam título de grupo: saem. O "[0-3 awarded; originally 2-2]" vira "[awarded 0-3", para o leitor pegar o placar dado.
- Formatos à parte:
  - "Start: Feb 7" (2014/15) e "Played Nov 17-24" (2013) eram lidos como data dos jogos de baixo: ficam no `IGNORAR`;
  - o "Top of Table" de 2014/15 traz um traço no lugar dos gols;
  - os "moved match [Oct 15]" de 2017 não dizem a rodada;
  - a final e as semifinais herdavam a rodada da última "Round N" de cima (2009/10).
- Erros da página: o local da final de 2022 diz "Niamey" (é N'Djaména; o leitor não o usa); o "Round 3 [Dec 13]" da
  2025/26 é um jogo adiantado, antes da 1ª rodada (20/12).

**RSSSF (Maurício):**
- A lista (`tablesm/maurichamp.html`) vai de 1935, mas só há páginas de temporada de 1982/83 em diante, e com lacunas: 1983/84, 1984/85, 1986/87, 1987/88, 1989/90 e 1991/92 não têm página (os nomes sem link dão 404). As páginas de 2010 a 2014/15 vêm em UTF-16 com BOM; o `linhas()` tira o "﻿".
- **Onde a 1ª divisão começa:** no título. Os títulos são estes:
  - '"Miko" Super League' em 1997/98 e 1998/99. Em 1997/98 esse título é a 1ª fase, e a "Super League" sozinha é a fase final dos 4 primeiros;
  - "WORLD Super League" em 1994/95;
  - "Allsport Premier League 2002";
  - "Premier League 2003" a "Premier League 2025/26";
  - "Barclays League 2010" a "Barclays League 2012/13".

  De 2010 em diante o topo repete os títulos num índice; vale o último dos 40 primeiros.
- **Onde acaba:** em "Cup Tournaments", "Cups 2004", "Cup Final", "State Bank 2nd Division", "National Division", "Rodrigues", "Regional Leagues" ou "Allocation of home grounds".
- **2001:** a página começa com a temporada de 2000 marcada (a 1ª rodada sem placar) e repete as duas tabelas no topo. O trecho começa no "Round 1" de novembro de 2000.
- **"AS Port-Louis 2000" numa linha de tabela:** o "2000" era lido como número da tabela e a tabela se partia em duas. Ele vira "Dois Mil" só na linha da tabela e volta no `ler()`.
- **Linhas que o leitor lia errado:**
  - "3,Cadets Club" (1995/96) e " 5 Cadets Club" sem o ponto (1997/98) vão pelo `CONSERTA_TEXTO`;
  - a tabela da 1ª fase de 1997/98 só tem jogos e pontos ("14  -  28") e é lida como classificação incompleta;
  - "Rounds 8-14 missing" era lido como jogo e sai pelo `IGNORAR`;
  - "record at withdrawal:" (2007/08) era lido como tabela de um clube só e sai;
  - a nota em minúscula "promotion/relegation league" (2004/05) virava título de fase; o padrão agora é sensível a maiúsculas.
- **Outras marcas:**
  - 2008/09 usa o travessão no placar ("1–0");
  - "ann" é o jogo anulado;
  - em 2007/08 a tabela traz entre colchetes os resultados anulados contra o Moka ("[3-0]"), e os jogos dele depois da desistência vêm como "n/p".

**RSSSF (Sudão do Sul):**
- As páginas de temporada (`tablesz/zsoed2011.html` a `zsoed2027.html`) levam o número do ano em que a temporada
  termina: a `zsoed2023` é a "South Sudan 2022/23", com a National League de maio de 2023, e a `zsoed2025` é a "2024/25",
  com a Premier League que a lista chama de "2025". O topo de cada página repete os títulos num índice; a 1ª divisão
  começa no último título dos 40 primeiros.
- A folga da rodada vem como jogo ("Malakia (Juba)  bye Salaam (Abyei)", "Salaam FC (Wau)  bye"), e o jogo sem resultado
  como "A  -  B": os dois saem na leitura. "bt"/"lt" sem placar (2014, 2018).
- "22 Brothers FC (Aweil)" começa por número, e o leitor comum recusa a linha do jogo e a da tabela. "Group A-A" e "Group
  A-B" (2018) têm grupo de três caracteres. Na tabela do A2, a linha empatada vem sem o número da posição (o leitor lê).
- Em 2025/26 a nota do jogo continua à direita das linhas de baixo ("[awarded 2-0; originally 3-5, Kator" ... "fielded 6
  foreign players]"). "awd" e "ann" vêm no lugar do placar, e o placar de campo fica na nota ("originally 3-5", "original
  score 1-2").
- Erros de digitação: "Merikh FC (Abyeil)" (2017) é Abyei; "Malut" e "Melut" são a mesma cidade.

**RSSSF (República Centro-Africana):**
- A lista é a `tablesc/cafrchamp.html`. As páginas de temporada usam 2 dígitos até 2009 (`cafr93`, `cafr00`, `cafr09`) e 4 dígitos de 2010 em diante (`cafr2010`).
- Não existem as páginas de 1968 a 1980, 1985 a 1992 e 1995 a 1998, nem a `cafr2014` e a `cafr2026`. A `cafr83` só tem a copa.
- O nome do arquivo nem sempre é a temporada:
  - a `cafr94` é a 1993/94;
  - a `cafr2013` é a 2013/14;
  - a `cafr2015` é a 2015/16 (o título da página diz "2015");
  - de 2017 em diante, o arquivo tem o ano do fim (`cafr2017` = 2016/17).
- De 2010 em diante o topo da página repete os títulos num índice. De 2020/21 em diante o Championnat National vem antes da Ligue de Bangui na mesma página, e de 2022/23 em diante vêm também as zonas regionais. Por isso os trechos vão por linha.
- O fim da liga é a copa ("Coupe Nationale", "Coupe Barthélémy Boganda", "Coupe de la Ligue", "Coupe Touadéra") ou a "Deuxième Division".
- As tabelas têm vários formatos:
  - só com os pontos (2004, 2006) ou só com os jogos e os pontos (2013/14), lidas pelo `parcial`;
  - com um traço no lugar dos gols ("21 14 2 5 - 44");
  - "Reported Final Table" que não fecha, publicada como está (2015/16, 2017/18, 2023/24);
  - "Halfway", "Top table" e tabelas "based on known results" no meio da temporada.
- Grupos como "Poule A" (2020/21) e "Groupe A" (2003) viram "Group A".
- Notas e marcas que o leitor comum não entendia:
  - "[tba]" na linha de baixo do jogo era lido como autor dos gols e virou "[date?]";
  - "ann ... [annulled; originally 1-0]" e "awd ... [awarded 2-0; originally 1-7]": o placar de campo volta para a linha;
  - "awd ... [awarded 0-0 win to USCA]" (1993) é vitória sem gols;
  - "bt N.N." (2019/20) não diz o adversário.

**RSSSF (Lesoto):**
- A 1ª divisão começa no título ("Castle Premier League", "Premier League", "Buddie Premier League", "Lesotho Premier
  League"); de 2009/10 em diante o topo repete os títulos num índice: vale o último dos 40 primeiros. Acaba em "Cup
  Tournaments", nas copas (Independence Cup, Top 4, Top 8, Soccer Spectacular, Four Rivers Trading Trophy), na 2ª divisão
  ("A-Division", "Second Level") e nos play-offs de acesso e rebaixamento. A leso2022 não existe: a 2021/22 é a leso2021.
- Em 1999 as datas de duas rodadas vêm sem colchetes ("Round  Apr 17,18") e o playoff do título vem com o título de copa
  ("Independence Cup [Oct 1999]"); notas na linha de baixo do jogo eram lidas como autores ("[tba]", 2012/13; "[first
  loss for leaders LPS]", 2000/01); a cidade no lugar do adversário ("Leribe", 1999; "Teyateyaneng", 2006/07); a tabela de
  2008/09 se repete no fim da liga com o mesmo erro; "[... the league included it as 5-1 in the standings]" (2025/26) era
  lida pelo leitor comum como resultado dado.

**RSSSF (Etiópia):**
- A lista de campeões é a `tablese/ethichamp.html` (o padrão de 4 letras, "ethi"; "ethchamp" e "ethiochamp" dão 404). De 1998 em diante a lista usa o ano do fim ("1998" é a 1997/98); as páginas usam duas metades e o nome do arquivo, o ano do fim (`ethi98` é a 1997/98, `ethi2026` a 2025/26). De 1944 a 1997 só há 12 páginas (`ethi44`, `ethi48`, `ethi53`, `ethi64`, `ethi72`, `ethi84`, `ethi85`, `ethi88`, `ethi89`, `ethi94`, `ethi96`, `ethi97`), mais as da era italiana (`ethi38` a `ethi41`, fora).
- A 1ª divisão começa em "National League" (1997/98 e 1998/99), "Premier League" (1999/00 a 2006/07), "Midroc Millennium Ethiopia Premier League" (2007/08) e "Ethiopia Premier League" (2008/09 em diante, repetido no índice do topo: vale o último dos 40 primeiros; em 2011/12 e 2012/13 o índice também traz "National League", a 2ª divisão). A tabela final vem no começo e de novo no fim. Acaba nas copas (Cup, EFF Cup, League Cup, Super Cup, Addis Ababa City Cup, Sidama Gofere Cup), na 2ª divisão (First Division, Second Level, National League, Ethiopia Higher League), na "Run-Away League" de 2007/08, no "Promotion/Relegation Playoff" de 2020/21 e nas ligas regionais.
- Formatos: a data "26-Apr-64" no começo da linha do jogo (1964) e "[17-Nov-96]" com o ano de dois dígitos (1994, 1996), que o `linhas()` leva ao formato do leitor; a tabela de 1997/98 é uma matriz com siglas no cabeçalho e o nome escrito na linha ("Awassa  xxx 1-1 ..."); 1972 e 2007/08 só com o saldo no lugar dos gols; "Inter-Group Stage" (2025/26) era lido pelo leitor comum como grupo "Interzonal" e sai; "ppd?" (adiado), "A  -  B" (sem resultado), "bye" e "unk" não são jogo; "[tba]" é data a definir (2006/07); em 2004/05 os placares usam o travessão ("2–1"). Tabelas intermediárias marcadas como parciais no `conferir.py`: "Halfway Table", "based on known/reported results", "compiled by EFF", "Reported Table", "Top of Table" e "Table (May 19)".

**RSSSF (Libéria):**
- **Onde começa a 1ª divisão:** no título ("First Division 1992", "Championship 1993", "First Division 1999/2000", "National Football Championship League", "National Premiership League", "First Division 2016"). De 2010/11 em diante, o topo repete os títulos num índice e vale o último dos 40 primeiros. Em 2010/11 e 2012, o "First Division" do índice é a 2ª divisão.
- **Onde acaba:**
  - nas copas: "Cup Tournaments", "Cups 2007", "LFA Cup", "2004 Knockout Tournament";
  - nos torneios: Sillah, Year-End, County Meet;
  - nas divisões de baixo: "Second Level", "Second Division".
- **Tabelas do meio da temporada:** há muitas ("Table (Apr 10)", "Reported Table (Aug 30)", "Top of Table", "Table (based on known and inferred results)"), algumas com linhas sem números ("?.Mighty Barrolle"). Só valem as de `TABELA_FINAL`.
- **Jogos:**
  - "---" e " - " são jogos sem resultado e ficam de fora;
  - "bt"/"lt" só dão o vencedor;
  - "awd" com "[awarded to IE]" (as iniciais do clube) ou com "[X dns]" sem placar: o vencedor sai da nota;
  - "[0-2, awarded; ...]", com vírgula, vira "[awarded 0-2".
- **Tabelas:**
  - "4,St Anthony" traz uma vírgula no lugar do ponto da posição;
  - a cidade entre colchetes no fim da linha ("[Monrovia]", 1993) sai.
- **Classificações incompletas:** vêm em vários formatos:
  - "Participants (12):" em duas colunas, com a cidade sem parêntese ("Bame Monrovia", "Lamco Enforcers Yakepa");
  - " ." e "4?." na posição;
  - "15 pts";
  - a tabela sem os gols ("30 17 10 3 61").

**RSSSF (Burundi):**
- **A lista** (`buruchamp.html`) usa o ano do fim de 2011 em diante (2011 = 2010/11). A nota [*2] ("Vital'ô finished second") é o único vice; a nota [*V] conta a história do Vital'ô (Rwanda Sport, ALTECO, TP Bata, Espoir, Vital'ô).
- **Páginas de temporada:**
  - vão de buru97 a buru09 e de buru2010 a buru2027; de 1963 a 1996 não há página;
  - de 2010 em diante o topo repete os títulos num índice e põe "Ligue A" de novo antes da liga: vale o último dos 40 primeiros;
  - a liga acaba na Ligue B, na Coupe du Président, na Super Coupe, em "3e/4e Division", "Lower Levels", "Division 4" e "Tournoi de Qualification";
  - a tabela final vem duas vezes (no topo e no fim), às vezes com a da metade no meio.
- **O que muda a leitura:**
  - "Vital'ô" (apóstrofo antes de letra acentuada): o leitor comum recusava a linha com ele de mandante; a troca do apóstrofo passou a aceitar À-ÿ.
  - "Royal Vision 2026" (2024/25 e 2025/26): o ano no nome partia a tabela.
  - Em 2008, "15 Wazee FC" vem com a posição sem o ponto, e as tabelas trazem um traço no lugar dos gols.
  - "Poule A/B" (2007) vira "Group A/B".
  - As mini-tabelas de desempate na linha da tabela ("[2 1 1 0 3-2 4]") não atrapalham.
  - O mata-mata não tem "Round": o leitor levava a rodada dos grupos para as semifinais.
  - "[apparently awarded a 0-1 loss against both]" (2014/15): a tabela conta um gol contra para cada clube.
  - 2010 começa em 24/12/2009.
  - De 1997 a 2009 a página mistura a liga de Bujumbura, a do Interior, a fase nacional, copas e torneios de reconciliação: os trechos vêm por linha.

**RSSSF (Serra Leoa):**
- **Nomes das páginas e onde começa a liga:**
  - As páginas são `sierYY.html` até 2009 e `sierYYYY.html` de 2010 em diante; o nome nem sempre é o rótulo. A `sier95` é a 1995/96 ("1996"), a `sier00` a 1999/2000, a `sier01` a 2000/01, a `sier06` a 2005/06 e a `sier07` a 2007/08. A `sier09` é a 2008/09, com os jogos de 2009. A `sier2021` é a 2021/22, e de 2023 em diante o arquivo usa o ano do fim (não há `sier2022`).
  - Não existem a 83, 86, 87, 88, 96, 97, 2015 e 2022. A `sier98` é a 3ª divisão.
  - De 2019 em diante a liga começa em "Premier League AAAA" ou "Premier League AAAA/AA", repetido no índice do topo: vale o último dos 40 primeiros.
  - Acaba na FA Cup, na Super Cup, no Community Shield, na Challenge Cup, na Division One (SLFA, WAFA, National), nas ligas regionais (COFA, District Leagues, Regional Leagues), no Ernest Bai Koroma Trophy e na Promotion Tournament.
- **Tabelas:**
  - As de 1990, 2007/08 e 2009/10 vêm só com jogos e pontos.
  - Em 1992 os empatados vêm com "=" antes da posição ("=1.Freetown United").
  - As tabelas do meio da temporada vêm com a data no título ("Table (May 20):", "Top of Table (Dec 10):").
  - A tabela final aparece no topo e de novo no fim da página.
- **Datas:**
  - Em 1982 a data vem no começo da linha do jogo ("16-10-82 Real Republicans  bt  Bo District").
  - Vários cabeçalhos têm dois dias ou o dia incerto ("[Apr 20,30?]", "[Nov 21 or 22]", "[May 27-Jun 9]"); o leitor comum pegava o primeiro dia.
  - "[Mar 11|" (2019) e "[Aug 7 or 14]" (2005).
- **Outras armadilhas:**
  - Nomes com dois espaços ("Bo  Rangers", "Kallon  FC") e notas de texto lidas como jogo ("Held 27-29 November 1992", "Lions have 4 wins and 1 draw ...").
  - "---" e " - " são jogos sem resultado (ficam fora).
  - "[*i] missing goals i matches" (2008/09): a tabela não conta os gols dos jogos só com o vencedor.
  - Em 2009/10 a página (de notícias) repete jogos e põe o mesmo mandante duas vezes em vários pares.

**RSSSF (Malawi):**
- A lista é `malawchamp.html` (não "malawichamp"). As páginas de temporada são `malawYY` até 2009/10 (a `malaw09` é a 2009/10) e `malawYYYY` depois (a `malaw2011` é a 2010/11). A `malaw2015` é a 2014, e a 2015 é a `malaw2015a`. Não existem as páginas de 1988 a 1991, de 1993 a 1995, a `malaw2010` nem a `malaw2021`.
- **Onde a Super League começa e acaba:**
  - começa no título: "TNM Super League 1986", "Limbe Leaf Super League", "Bakili Muluzi Super League", "Telekom Super League 2006", "tnm Super League 2008", "Super League 2016";
  - de 2009/10 em diante o topo repete os títulos num índice: vale o último dos 40 primeiros;
  - sem título (1998/99 a 2002/03), começa logo depois do cabeçalho;
  - acaba nas copas (Carlsberg, Chibuku, Press, Kamuzu, FAM, Standard Bank, Bingu, Airtel Top 8, FDH Bank, Castle e FISD Challenge Cup, BP Top 8), na Charity Shield e nas divisões de baixo ("Second Level", "National Division League").
- **Formatos que o leitor comum não pega sozinho:**
  - "Week N" (2002/03 a 2007) vira "Round N";
  - a cidade entre colchetes na tabela ("Bata Bullets [Blantyre]", 1992 e 1997/98) vira parênteses;
  - a nota entre o nome e os números ("Kamuzu Barracks (Lilongwe) [*2] 28 ...") vai para o fim da linha;
  - o apóstrofo do "Sammy's United" sai;
  - de 1999/00 a 2006 os nomes vêm abreviados: "Bata B.", "Telecom W.", "Tel. Wanderers", "ADMARC T.", "ASMARC T." (um erro de digitação), "Silver Str", "Strikers".
- **Tabelas do meio da temporada**, que ficam fora da conferência: "Halfway Table", "Table (Aug 22)" (2005/06), "Top of Table (at Mar 12)" e "Table (based on known results ...)" (2004). Este último título era lido como jogo, pelo "14-22", e vai para o `IGNORAR`.
- **Datas:** as temporadas de duas metades começam de abril a junho e acabam em fevereiro. Com a regra do comum, as primeiras rodadas saíam no ano de fim: a janela é própria (`ler_rsssf._janela`, `INICIO_TEMPORADA`). A 2008 acaba em janeiro de 2009, e o play-off da 2015 é de março de 2016 (`ANO_FIM`).

**RSSSF (Namíbia):**
- **Páginas:**
  - As páginas são `namiYY.html` até 2009 (a 1997/98 é a `nami98`, a 1999 a `nami99`, a 2000 a `nami00`) e `namiYYYY.html` de 2010 em diante (a 2009/10 é a `nami2010`). Não existem a `nami97`, a `nami01`/`nami2001` nem a `nami2027`. Não há página `nation.html`; a lista é a `namichamp.html`.
  - A lista tem duas contagens ("since 1991", 30; "including NNSL", 36) e um bloco "Number of Titles (NNSL, 6)" no meio, que o `campeoes()` pula.
- **Início e fim da liga:**
  - A liga começa no título "NNSL Super league" (até 1988), "Premier League", "\"Tafel Lager\" Premier League", "(MTC) Namibia Premier League" ou "Namibia Premiership"; de 2009/10 em diante, repetido no índice do topo (vale o último dos 40 primeiros).
  - Acaba na liga paralela (Central Football League), nas copas (NFA Cup, Mainstay, JPS, FNB, Bidvest, Debmarine, Newspaper Cup, Standard Bank), na 2ª divisão ("Second Level", "First Division") e nos play-offs ("Promotion/Relegation Playoff", "Qualifying Playoff", 2004/05).
  - A tabela final vem no começo e de novo no fim.
- **Formatos que enganam o leitor:**
  - A cidade vem entre colchetes depois dos números ("[Windhoek]") e vai para junto do nome.
  - "Final Round [Oct 20]" (1985) é a última rodada, não uma fase.
  - "Table (missing rounds 12-15)" (2001/02) e "Halfway Table" são parciais; "Reported Table (Oct 3)" (1991) é a classificação.
  - As tabelas antigas trazem linhas em que V+E+D não dão os jogos (1988, 1991) e marcas "[??]" e "[?!]" (1988, 1993).
  - " .Clube" é empate com o de cima (1985, 2001/02), mas depois de uma linha em branco é posição desconhecida (o Black Africa de 2001/02).
  - 1995 e 1996 são só listas de participantes ("(champions)", "(3rd)", "(relegated)").
- **Notas e jogos à parte:**
  - Notas que o leitor lia como jogo vão para o `IGNORAR`: "Rounds 12-15 missing", "In rounds 11 and 12 ..." e "Liverpool lost 0-3 at home (to Ramblers?)".
  - 1997/98 usa nomes curtos ("Pirates", "Stars", "Rollers", "Fighters"), "Missing Matches" sem data e "Rollers v Chief Santos [away win]".
  - Em 2018/19 os jogos anulados do Young African vêm entre colchetes e a campanha dele na linha de baixo ("record at expulsion").

**RSSSF (Zimbábue):**
- As páginas são `zimbYY.html` até 2009 e `zimbYYYY.html` de 2010 em diante; não existem as de 1964, 1965, 1967 a 1970, 1972, 1974, 1975, 1977, 1978, 1982, 1998 e 2022 (a 2021/22 é a `zimb2021`). A `zimb2020` só tem a copa.
- De 2000 a 2009 a 1ª divisão começa em "National Premier Soccer League AAAA"; de 2010 em diante em "Premier Soccer League" (com o ano de 2021/22 em diante), repetido no índice do topo: vale o último dos 40 primeiros. A tabela final vem no começo e de novo no fim. Acaba nas copas e troféus (Castle Cup, Chibuku Cup, BP League Cup, Madison Trophy, Independence Trophy, Charity Shield), na repescagem ("Promotion/Relegation Playoff") e na 2ª divisão ("Division One", "Second Level").
- "Final Round" (1995 e 2000) é a última rodada da liga, não uma fase (o `FASES` da zim-1 não a pega); "Table (based on known results)" (2000) é calculada pela RSSSF; "Reported Table after 23 rounds" (1996) e "Halfway Table" são parciais. "ppd" (adiado) não é jogo. A cidade vem entre colchetes depois dos números ("[Bulawayo]", "[Kuwadzana, Harare]") e vai para junto do nome; apóstrofos nos nomes ("St Paul's", "E'Lands", "G'ma") saem antes do leitor.

**RSSSF (Ruanda):**
- A lista de campeões é a `tablesr/rwanchamp.html` (a "rwachamp" dá 404). As páginas `rwan68` e `rwan70` não estão na lista. O nome do arquivo usa o ano do fim (`rwan2010` é a 2009/10; `rwan06` é a 2006 de ano civil e `rwan07` a 2006/07).
- A 1ª divisão começa no título: "Championnat National de D1" (2002), "Championnat National de 1ère Division [aka Primus National Soccer League]" (2003 a 2015/16), "Azam Rwanda Premier League" (2016/17 a 2019/20) e "Rwanda Premier League" (de 2020/21 em diante). De 2009/10 em diante o topo repete os títulos num índice: vale o último dos 40 primeiros. A 2001 não tem título. Acaba na Amahoro Cup / Coupe de la Paix, na Supercopa, nos torneios (Lotto, Bralirwa, Genocide Memorial, MVK), na 2ª e na 3ª divisões ("Championnat National de 2ème Division", "Second Level") e na navegação do fim.
- 2005 traz duas tabelas: "Final Table (w/o some goals; based on known results)" (o "w/o" era lido como jogo: `IGNORAR`) e "Reported Final Table". A tabela final de cada temporada aparece no topo e de novo no fim da página.
- Erros de digitação (`CONSERTA_TEXTO`): "Rund 9" (2019/20); "Round 9" no lugar de "Round 19" (2018/19); o 2º play-off de 2020/21 com o título "Championship Playoff" (é o do rebaixamento); "[date?; before Jul 8]" lido como autores (2006/07); autores do Military 0-13 APR em três linhas (2007/08).
- "[Mar 14, behind closed doors; matches later annulled]" (2019/20): o leitor já tira o bloco dos jogos anulados. Em 2020/21 as rodadas da fase de grupos não dizem o grupo, e o título "Group D" da última tabela contaminava os jogos: o grupo sai das tabelas (`GRUPO_PELA_TABELA`, que estava com defeito no `ler_rsssf` da moz-1). Em 2025/26 os jogos dos sudaneses vêm em "Additional Matches (outside of round schedule)", sem rodada. Jogo suspenso e completado depois ("[remaining 30']", 2024/25) vem em duas linhas: a suspensa ("abd") e a final.

**RSSSF (Guiné-Bissau):**
- **Onde começa e onde acaba a 1ª divisão:**
  - Começa em "Campeonato Nacional da 1ª Divisão" (1974/75 a 1989/90 e 2000 a 2008/09, às vezes com "[National Championship]"), em "Campeonato Nacional" (1990/91 a 1997) e em "I Divisão" (de 2009/10 em diante).
  - De 2016/17 em diante, o índice do topo repete o título: vale o último dos 40 primeiros.
  - Acaba em "Cup Tournaments", "Taça Nacional", na Supertaça, em "Other cup tournaments" ou "Other Tournaments", na 2ª divisão ("Campeonato Nacional da 2ª Divisão", "II Divisão") e em "Campeonato Provincial".
  - Em 2014, o "Promotion/Relegation Playoff" do fim é o acesso e fica fora.
- **Tabelas:**
  - Algumas vêm sem o ponto depois da posição: " 1 Sporting  24 15 6 3 47-19 36" (1993/94), "  1 Benfica  6 6 0 0 22 4 12" (1995, gols separados) e "  1 Mansabá  27 pts".
  - Em 2010/11, a tabela sem gols traz um traço ("7 4 2 1 - 14").
  - As tabelas do meio do campeonato vêm só com "Table:". A tabela final aparece repetida no topo e no fim.
- **Resultados:**
  - "1t" é o "lt" digitado com o número 1.
  - "[0-0 awarded; X dns]" é a vitória do adversário sem gols, e o leitor lia empate.
  - "[0-3 awarded; both teams dns]" e "[0-3 awarded to both]" são derrota dada aos dois.
  - Os placares dados também vêm como "[awd 3-0; ...]" e "[2-0, awarded; ...]".
- **Outras armadilhas:**
  - Em 2003/04, a nota em duas colunas continua ao lado do jogo de baixo ("annulled after exclusion").
  - Em 1977/78, a nota da anulação repete dois placares ("Bula FC 0-6 UDIB and FC Tombali 4-12 Benfica Bissau."): vai para `IGNORAR`.
  - Em 2020/21, "Série A" e "Série B" são os grupos.
  - Na 24ª rodada de 1979/80, o mesmo jogo aparece em duas linhas.

**RSSSF (Madagascar):**
- **Páginas:**
  - a lista é `tablesm/madagchamp.html`;
  - as páginas de temporada são `madag98`, `madag99`, `madag00` a `madag09` e `madag2010` a `madag2026`;
  - a `madag92` só traz a liga de Antananarivo; as `madag35`, `36`, `37` e `41` são do regional de Antananarivo;
  - de 1960 a 1997 não há página (dá 404).
- **Rótulos:** a `madag00` se chama "1999/2000" (é a 2000), a `madag2020` é a 2019/20 e a `madag2024` se chama "2023/24" (é a 2024).
- **Onde começa a fase nacional:**
  - 1998 a 2002, por linha: "Championship Final", "Final Tournament 1999", "Ligue de Champions", "Ligue des Champions";
  - depois, nos títulos "National Championship" (2003, 2004), "Ligue des champions 2005/2006/2007", "THB Champion's League" (2008, 2009), "THB Champions League" (2010 a 2019), "Pro League" e "Pureplay Football League";
  - de 2009 em diante o topo repete os títulos num índice: vale o último dos 40 primeiros.
- **Onde acaba:** nas ligas regionais ("Regional Championship", "Regional Leagues", ALFA, a "NB: there are (theoretically) 22 leagues"), nas copas (Coupe de Madagascar, Telma Coupe, Yas Coupe, Super Coupe) e na "Division 2" de 2019.
- **Formatos que o leitor comum não conhecia:**
  - grupos "Vondrona A" / "Vondrona 1" (malgaxe), "Poule", "Groupe", "GRoup" e as conferências "Conference/Conférence Nord, Sud, Centre", que viram os grupos N, S e C;
  - linha de tabela empatada sem número de posição (2010);
  - nome que começa com número numa tabela ("3FB Toliara", "3FA Antalaha", que ganham um "#" na leitura) ou que termina com número ("COSRM 21");
  - empates com pênaltis "0/1" nas tabelas de 2010 a 2012;
  - "o/w" (o mandante não compareceu) e "w/o" sem placar dado;
  - linhas de jogo recuadas (a 1ª fase de 2005);
  - o placar de três algarismos (149-0, 2002);
  - título de fase com as datas ("Second Stage (Oct 16-24 ...)", o "16-24" era lido como placar);
  - a linha "record at withdrawal:" (2016);
  - nas segundas fases de 2005 e 2009, as tabelas dos grupos vêm antes das rodadas, com os jogos de todos os grupos juntos (o grupo de cada jogo sai das tabelas, no `conferir.py`).
- **Notas que o leitor tomava por autores** (`CONSERTA_TEXTO`): "[DSA = ...]", "[AS Fortior won 4-3 on penalties]", "[no extra time played]" e a escalação da final de 2003.

**RSSSF (Guiné Equatorial):**
- O radical da pasta `tablese/` é "eqguinea" (não "eqguichamp"); a página de 1997 é a `eqguineacup97`; de 2015/16 em diante a página leva o ano do fim (`eqguinea2016` é a 2015/16, `eqguinea2022` a 2021/22, `eqguinea2026` a "2026"). Antes de 2000 só existem 1979, 1987, 1990 e 1997 a 1999.
- A 1ª divisão começa no título ("Campeonato de Liga", "Primera División", "Liga Profesional", "Liga Nacional de Fútbol SEGESA", "Liga Nacional de Fútbol"); de 2010 em diante o topo repete os títulos num índice: vale o último dos 40 primeiros. Acaba na Copa de S.E., na Supercopa, nos troféus ("Trofeo", "TNO Cup"), na 2ª e na 3ª divisões, na liga de Annobón e nos "Known Results" de 2000 (jogos de outra competição, talvez feminina).
- "Región Continental" e "Región Insular" são os grupos (às vezes com a data entre colchetes); na liguilla, a mesma linha é a lista dos classificados. "[0-3 awarded both teams; ...]" é derrota para os dois (vira "against both"); "X awd Y [awarded to X, Y dns]" vem sem placar (vira vitória sem gols); "15 de Agosto" vira "Quinze de Agosto" na leitura (o número quebrava a linha do jogo).
- A tabela final insular de 2013 vem sem os gols ("9  5  3  1  -  18") e não é lida; as tabelas "reportadas" de 2017/18, 2018/19 e 2023 não fecham nem com elas mesmas (as notas "total goal difference +5"); a nota "2 more losses than wins as one match was awarded 0-3 against both clubs" (2016/17) era lida como jogo (`IGNORAR`); em 2010 o "Sony de  Elá Nguema" tem espaço duplo (`CONSERTA_TEXTO`).

**RSSSF (Gâmbia):**
- A 1ª divisão começa no título. Os títulos variam:
  - "Gambia FA League" e "Division One" (1995, 1997/98);
  - "Piccadilly League 1998/99" e "LTI League 1999/2000";
  - "First Level" (2002);
  - "GFA League Division I" (2002/03 e 2003/04);
  - "GFA League First Division" (2005 a 2009);
  - "GFA League First Division 2014" (de 2010 em diante; o índice do topo repete os títulos, e vale o último dos 60 primeiros).
- A página de 2000/01 não tem título: o trecho vai por linha.
- A 1ª divisão acaba nas copas ("GFA Cup", "GFF Cup", "National FA Cup", "Cup Tournaments"), na supercopa, na 2ª e na 3ª divisões, nas ligas regionais e no "Promotion/Relegation Playoff".
- Em cinco anos o título da página não é o rótulo da lista: a "Gambia 1995" é a 1994/95, a "1996" é a 1995/96, a "2001" é a 2000/01, a "2002" é a 2001/02 e a "Gambia 2009/10" (`gamb3-2010.html`) é a 2010.
- De 2010 em diante, a tabela final vem no topo e repetida no fim; as "Halfway Table" ficam de fora.
- Formatos de tabela que pedem conversão:
  - traço no lugar dos gols ("18 11 5 2 - 38", 1999/00 e 2000/01);
  - saldo real entre colchetes entre os gols e os pontos ("19-11 [+8] 29", 2005);
  - cidade entre colchetes no fim da linha ("Champions [Banjul]", 2003/04 a 2006).
- O leitor comum recusa linha de tabela cujo nome começa por "Team": "Team Rhino" vira "TeamRhino" na leitura.
- Até 2007 há muitos "bt"/"lt" (às vezes com "[by 1 goal?]") e "---" (sem resultado). O "awd" com "[awarded to X; originally 1-1]" era lido como 1-1 dado.

**RSSSF (Comores):**
- **Lista e páginas:**
  - a lista é `tablesc/comochamp.html`: vale o bloco "Champions Comoros" até as notas "[*1]"; os campeões das três ilhas, que vêm depois, ficam de fora;
  - o vice só aparece em 1992/93 ("; Faigaffe Club (Ouani) runners-up");
  - as páginas de temporada vão de `como00` a `como09` e de `como2010` a `como2026`; de 1979/80 a 1998/99 não há página;
  - a `como93` existe, mas só tem um jogo da liga de Ngazidja;
  - a `como2020` é a 2019/20, e assim por diante até a `como2026`, que é a 2025/26.
- **Codificação:** as páginas de 2011, 2013, 2014, 2016 e 2017 vêm em UTF-16 com BOM (o `rsssf_africa.texto` já lê); as outras vêm em latin-1.
- **Começo e fim da fase nacional:**
  - começa no título: "Championship" (2006), "Championship 2007", "Championship 2008", "Championnat des Comores 2009" ... "2026" e "Phase Nationale" (2009);
  - de 2009 em diante o topo repete os títulos num índice: vale o último dos 45 primeiros (a página de 2024 põe antes os "Jeux des Comores 2024");
  - acaba na Coupe des Comores, nas copas e ligas das ilhas ("Regional Leagues"; "Mwali (Mohéli)" em 2008), na Super Coupe e nos torneios;
  - "Ngazidja Stage", "Mwali Stage" e "Ndzuani Stage" (2010) são da fase nacional: dizem a sede de cada jogo.
- **Tabelas:**
  - na maioria dos anos a tabela final aparece duas vezes, antes e depois dos jogos: conta uma vez;
  - em 2018 a 2ª linha vem sem posição (empate no 1º, com "[-3]").
- **Outras leituras:**
  - os autores dos gols às vezes continuam por duas ou três linhas (2009): o `_limpa` junta;
  - "Etoile d'Or" vira "Etoile d Or": o leitor comum recusava o mandante com apóstrofo;
  - "Third Place Match" é a disputa do 3º lugar e "Championship Playoff" (2018) é o desempate do título;
  - "[awarded to Ngazi; originally 1-0 ...]" (2007) não tem o placar dado: o leitor comum tomava o 1-0 pelo placar oficial (`CORRIGE`).
- **Datas:** a fase nacional é jogada dentro de um ano (de junho a dezembro). Nas edições de duas metades, o ano das datas é o do fim.

**RSSSF (Gabão):**
- **Páginas:** `gab78` a `gab92` são 1977/78 a 1991/92 (o ano do fim); `gab93` a `gab06` são 1993 a 2006; `gab07` a `gab09` são 2006/07 a 2008/09; de `gab2010` em diante, o ano do fim (`gab2015` é a 2015 e `gab2016` é a 2015/16). A `gab2021` não existe; a `gab77` e a `gab2024` são baixadas e ficam fora.
- **Onde começa a 1ª divisão:** no título "Championnat National", "Championnat National Expérimental", "Championnat National de D1", "Championnat National Professionnel", "Gabon Oil National Foot 1" ou "LINAF National Foot 1". De 2009/10 em diante o topo tem um índice, e vale o último título dos 40 primeiros. Em 1996, 1997 e 1999 a 2001 não há título, e o trecho começa no início da página.
- **Onde acaba:** nas copas (Coupe du Gabon, Interclubs, Coupe de l'Indépendance, Super Coupe, Coupe de la Ligue, FA Cup), na 2ª e na 3ª divisões, nos play-offs de acesso ("Promotion/Relegation Playoff", "Tournoi de la Montée") e nos torneios regionais (Ligue des Champions de Woleu, Tournoi Interclubs de Port-Gentil, Provincial Leagues).
- **O "105" do FC 105 antes dos números numa linha de tabela** ("14.FC 105  26 ...", "11.F Canon 105  26 ..."): o leitor comum tomava o 105 por número e recusava a linha, e a tabela se partia. Vira "FC-105" só nessas linhas. O `parcial()` não parte o nome no número ("FC 105", "FC 120", "Munadji 76").
- **Grupos:** "Poule A" e "Groupe A" viram "Group A". "A  bye B" (os dois clubes de folga lado a lado, de 2019 a 2022) sai.
- **Marcas soltas:**
  - "1t" é o "lt" digitado com o número 1;
  - "(by 2 goals)" vira nota do bt/lt;
  - "unk" (2001) entra pelo `CONSERTA_TEXTO`;
  - a continuação recuada "10) awarded 0-3 losses ..." (2008/09) era lida como jogo e entra no `IGNORAR`.
- **Tabelas parciais e da interrupção:** "Table (with nine matches left)" e "Table mid-June 1998" são parciais. "Halfway Tables (and at abandonment)" (2020) e "Table at suspension" (2022/23) são a classificação.

**RSSSF (Benin):**
- Páginas em `tablesb/` (`benin82`, `benin96` a `benin99`, `benin00` a `benin08`, `benin2010` a `benin2027`). Dão 404: `benin83` a `benin95`, `benin06`, `benin09`, `benin2007` a `benin2009` e `benin2018`.
- **Onde começa a 1ª divisão:** no título, que muda: "Championnat National du Bénin", "Première Division", "Championnat de transition de première division", "Ligue 1 du Bénin", "Championnat National de la Ligue 1", "Vitalor Ligue 1", "Ligue 1", "Ligue de Football Pro du Bénin" ou "Mini Tournoi de Football". De 2009/10 em diante o topo repete os títulos num índice: vale o último dos 40 primeiros.
- **Onde acaba:** nas copas ("Coupe", "Super Coupe", "Supercoupe"), nas divisões de baixo ("Ligue 2", "Ligue 3", "Ligue Amateur", "Championnat National de Deuxième Division") e nos torneios. O "Barrage" de 2005/06 não acaba a liga: é o grupo do rebaixamento.
- **As tabelas se repetem** no topo e depois das rodadas. As "Halfway Tables" das 4 zonas passam de 40 linhas abaixo do título, por isso o `conferir` olha 100 linhas para cima.
- **"awarded 0-0 win to X"** aparece com "awd", "w/o", "n/p" ou com o placar de campo ("1-1 ... [0-0 awarded to X]"), às vezes no meio da nota ("[replay; awarded 0-0 win to Buffles; ...]"). Vira "w-l"/"l-w", e a nota fica "win without goals given to X". Com "awarded", o "originally 2-2" da linha de baixo virava o placar dado.
- **"drw" com "[awarded 3-0 win to Lions, originally draw]"** vira "awd".
- **Notas em duas colunas são comuns** (2007, 2013/14, 2014/15): o fim da nota do jogo de cima fica à direita do jogo de baixo, e a marca "annulled" ou "awarded" passava para ele (`CORRIGE`).
- **"Mogas 90" numa linha de tabela:** o 90 era lido como o 1º número. Vira "Mogas 90 FC".
- **Tabelas de confrontos** ("Cross-Tables", 2017, com "XXX" nos jogos de fora) saem da leitura.
- **Formatos fora do padrão:**
  - tabela oficial só com o saldo ("34 21 8 5 (+29) 71", 2007);
  - "result for JSA stood but awarded 0-1 loss against ASPAC" (um resultado para cada lado, 2014/15);
  - "awarded 0-3 loss to both teams" (2003);
  - "record at expulsion:" e "record at disqualification:" (a campanha do clube excluído, que sai);
  - "[*] missing goals round 10" (2021).

**RSSSF (Cabo Verde):**
- Cada página de temporada traz a fase nacional e, depois, os campeonatos das ilhas, a Taça e outros torneios: a fase
  nacional começa em "Campeonato Nacional" (de 2010 em diante o título se repete no índice do topo: vale o último dos 45
  primeiros), "National Championship" (2000 a 2002) ou "Cape Verde National Championship" (1999); 1997 e 1998 não têm
  título (começa depois da frase "Championship played out in a tournament between the champions of the nine islands").
  Acaba em "Islands Championships", "Island Competitions", "Taça ...", "Torneio ..." ou "About this document".
- A ilha vem entre colchetes depois do nome ("Académica [Sal]", "CS Mindelense [São Vicente]", "[Santo Antão North Zone]",
  "[S. Vicente]", e "[Sal)" com erro na lista): `linhas()` a troca por parênteses, porque o `_separa_b` do leitor comum a
  tomava por nota do jogo e as tabelas com a ilha depois dos números não eram lidas.
- "1t" é o "lt" digitado com o número 1 (1995); "draw" (1998) é empate sem placar; "Poule A" (2003) vira "Group A";
  "Académico 83" no fim do nome quebrava a linha da tabela (2015); "[3-0, awarded" com vírgula (2002); ida e volta na
  mesma linha ("0-0 1-1", "--- ---") em 1988 e 1997; "[2-2 abd]" e "[0-0, abd aet ...]" dão o placar do abandono; a
  escalação na linha de baixo dos autores (finais de 2018, 2023 e 2026) era juntada aos autores e sai.

**RSSSF (Burkina Faso):**
- A lista é `tablesb/burkfchamp.html`, pelo ano do fim, e liga todas as páginas de temporada. As páginas são `burkf61`,
  `burkf64`, `burkf84`, `burkf89` a `burkf99`, `burkf00` a `burkf09` e `burkf2010` a `burkf2027`; a de 1995 é
  `burkfcup95`, e a `burkf57` é da era colonial.
- Onde começa a 1ª divisão:
  - de 2001 a 2008/09, depois do título "Championnat National de 1ère Division";
  - de 2009/10 a 2022/23, depois de "Championnat National Première Division"; de 2023/24 em diante, depois de "Ligue 1";
  - de 2009/10 em diante o topo repete os títulos num índice: vale o último dos 40 primeiros;
  - sem título em 1963/64, 1998/99 e 2000.
- Onde acaba: nas copas (Coupe du Faso, Coupe Nationale, Super Coupe, Supercoupe AJSB, Coupe des Leaders, Coupe de Radio
  National), na 2ª e na 3ª divisões, nas ligas regionais e nos play-offs ("Promotion/Relegation Playoff", "Ouagadougou
  Promotion/Relegation Playoff", "Bobo Playoff", "Play Off").
- Siglas e nomes:
  - quase tudo vem em siglas, e algumas mudam com o ano ("JCB" é o JC Boulkiende em 1997/98; "USCO" é o "USC
    Ouagadougou" da tabela de 1998/99);
  - de 2007 a 2009/10 há tabelas só dos clubes de Ouagadougou (e uma "Rest-Table"), repetidas no fim da página, e uma
    delas tem números diferentes da tabela geral;
  - os nomes das tabelas de 2011/12 vêm cortados ("Racing Club Bobo (Bobo-Dioulas"): o `clube()` tira o parêntese
    aberto.
- Formatos de linha:
  - de 2007/08 a 2009/10 parte dos placares usa o travessão 0x96;
  - 2004/05 tem "SONABEL26", sem o espaço, e 2007 tem "5,AS", com vírgula;
  - 1963/64 tem dois espaços antes da cidade do mandante;
  - "Rounds 10-14 and final tables missing." (1997/98) era lida como jogo.
- Jogos dados fora de campo:
  - "[1-0 awarded; EFO players abd ...]" vem com "abd" no lugar do placar;
  - "[apparently awarded; reported 0-2]" faz o leitor comum tomar o placar do campo pelo dado;
  - "[awarded as win to Santos but original score of 1-0 apparently stood]";
  - "[awarded 0-3 against both]" conta 3 gols contra cada um.
- As páginas de 1984, 1988/89 e 1991/92 trazem só os pontos, e a tabela final de 2000 está incompleta.

**RSSSF (Essuatíni):**
- **Onde começa a 1ª divisão:** no título "Premier League" (1992 a 2002/03) ou "MTN Premier League" (de 2003/04 em diante; em 2005/06 é "First Level (MTN Premier League)"). As páginas de 2005/06 e de 2009/10 em diante repetem os títulos num índice no topo: vale o último dos 40 primeiros.
- **Onde acaba:**
  - Nas copas: Trade Fair Cup, Swazi Bank Cup, Ingwenyama Cup, Telecom Charity Cup, Castle Premier Challenge e PLS Cup.
  - Na First Division e no "Second Level".
  - Nas Super Leagues regionais.
  - No "Promotion/Relegation Playoff".
  - Notas recuadas que citam a "First Division" (2009/10, 2010/11) cortavam a liga: o `fim_padrao` ignora as linhas recuadas antes do `FIM_SEMPRE`.
- **1997:** é uma tabela de confrontos com siglas de 3 letras ("C&M"), nomes cortados em 10 letras ("Mbabane Sw", "Midas MbaC") e "xxx" na diagonal. As células "awd" têm o placar dado na lista de baixo ("Mbabane Swallows 0-2 Mbabane Highlanders awarded"): é a `matriz_1997`. A página diz que o mando não é conhecido, e os jogos da "Final Round" repetem a tabela.
- **1993:** a página tem o nome `swazcup93`. Não há página de 1973 a 1975, de 1977 a 1991 (menos 1983, só com as copas) nem de 1998.
- **2002/03:**
  - Um "[??]" depois dos pontos quebrava a linha da tabela.
  - Uma linha da "Reported Final Table" soma 23 jogos em 22.
  - Três jogos são "inferred".
  - O "Championship Playoff" vem sem data, logo depois da última rodada.
- **Formatos da página:**
  - Os autores dos gols (2003/04 a 2010/11) vêm em até 3 linhas: o `_limpa` junta.
  - Em 2003/04, uma nota continua à direita da linha de outro jogo (`CONSERTA_TEXTO`).
  - "awarded 2-0" às vezes vem do ponto de vista de quem ganhou o jogo, não do mandante (2006/07).
  - "bt"/"lt" são vitórias sem placar (2001/02).
- **Datas:** em 2013/14 a 1ª rodada foi adiada para outubro, e a página abre na 2ª, em 6/9 (`INICIO_TEMPORADA`).
- **Tabelas que não fecham, avisadas pela própria página:** 1999/00 ("does not fit results") e 2000/01 ("cannot be reconciled with reported results"). Em 2000/01 a página traz também a tabela dos jogos conhecidos, que fecha.

**RSSSF (Níger):**
- **Lista e páginas:**
  - A lista (`tablesn/nigerchamp.html`) só tem o campeão.
  - Não há página de 1966 a 1987, de 1990, de 1995 nem de 1997 (niger80 e niger81 são só da copa).
  - De 1988 a 2000 as páginas só trazem uma tabela (muitas vezes só com jogos e pontos), a ordem dos primeiros ou a
    final.
  - A niger88 tem o título "Niger 1987/88" (a lista diz 1988), e um placar "2-ß" que não se lê.
- **Onde a 1ª divisão começa e acaba:**
  - Começa no título: "Championnat national de première division", "Ligue 1 Orange", "Ligue 1" ou "Superligue".
  - De 2013/14 em diante o topo repete os títulos num índice: vale o último dos 40 primeiros.
  - Acaba na Coupe Nationale, na Super Coupe, nas copas da liga de Niamey de 2001, na 2ª divisão ("Deuxième Division",
    "Ligue Nationale"), nas ligas regionais e na repescagem ("Promotion/Relegation Playoff").
- **Grupos e fases (2001 a 2010):**
  - os grupos vêm como "Poule A" ou "Groupe B (Niamey-Diffa)" e viram "Group A" e "Group B";
  - a fase final muda de nome a cada ano: "Super League", "Super Division", "Super Ligue", "Super Huit" ou "Carré d'As";
  - os grupos da fase final de 2004 ficam na fase final.
- **Vitória dada fora de campo:**
  - "A awd B [awarded to A]", "[X dns]" e "[forfait X]" vêm sem placar, e a tabela conta a vitória sem gols: viram "w-l"
    ou "l-w";
  - o "originally 1-1" não entra nos gols;
  - "[awarded as win to X; goal records unchanged]" (2010/11 em diante) dá os pontos ao clube e mantém os gols do campo;
  - "Malbaza n/p Racing [awarded 0-3]" vira "awd".
- **Notas que enganavam o leitor:**
  - "[annulment revoked]" (2010/11) não é anulação: o leitor anulava o jogo;
  - "[tba]" no lugar da data era lido como o autor dos gols;
  - o apóstrofo ("Akokana FC d'Arlit") fazia o jogo sumir;
  - a cidade entre colchetes ("[Niamey]", "[Agadez]") partia as tabelas.
- **Tabelas do meio da temporada:** só com o título "Table:" (2006/07, 2009, 2010, 2010/11, 2012/13); ficam em
  `TABELAS_FORA`.

**RSSSF (Togo):**
- **Lista e páginas:**
  - A lista (`tablest/togochamp.html`) separa "before independence" de "since independence". Os anos sem campeão aparecem como "not known" (1963), "no competition" e "not finished" (2000). O vice está entre colchetes só em 1982 ("[runners-up: ASFOSA (Lomé)]").
  - As páginas não seguem um padrão de nome: togo79 ... togo99 e togo00 ... togo09 (togo03 = 2003/04, togo05 = 2004/05, togo06 = 2005/06, togo07 = 2006/07, togo09 = 2009); depois, togo2012 = 2011/12 e togo2016 ... togo2026 pelo ano do fim. togo59 e togo61, da era colonial, só aparecem na navegação.
- **Onde a 1ª divisão começa e acaba:**
  - Começa em "Première Division" (2000 a 2002) ou em "Championnat National de 1ère Division" (2003/04 em diante, com o sublinhado "=====" e, em 2009, com o ano). De 2009 em diante o topo repete o título num índice: vale o último dos 40 primeiros.
  - Acaba nas copas ("Coupe du Togo", "Coupe Nationale", "Coupe de l'Indépendance", "Royals Cup", "Coupe de la Fédération", "Cup Tournaments"), nas supercopas ("Super Coupe", "Supercoupe", "Trophée des Champions"), nos torneios de pré-temporada, na 2ª e na 3ª divisões ("Deuxième Division", "Championnat National de 2ème Division", "Second Level", "2. Division", "Division 3").
- **Formatos que o leitor comum não pega sozinho:**
  - "Poule A", "Poule A (Zone Sud)" e "Poule B [Sep 18]" viram "Group A" (`linhas()`).
  - "Halfway Table" e a tabela do meio da temporada de 2002 (só a 15ª rodada) ficam fora da conferência.
  - As páginas antigas trazem "Top Final Table" com "Other participants" sem posição e linhas " .Clube"; em 2000 o formato é "14  28  GD: + 8". O `parcial()` do Togo lê esses formatos.
  - Em 2001, as tabelas dos grupos trazem o saldo no lugar dos gols.
  - Em 2017/18 há uma "Cross-Table", que sai: os jogos vêm das rodadas.
- **Notas que mudam a leitura:**
  - "[3-0 awarded; ...]" vira "[awarded 3-0", para o leitor pegar o placar dado.
  - "n/p ... [3-0 awarded]" (2005/06) é vitória dada.
  - "awd ... [awarded 0-3 against both clubs]" (2014) é derrota com 3 gols contra para cada.
  - "awarded revoked by CAS" (2009): vale o placar de campo.

**RSSSF (Moçambique):**
- A página de 2026 vem em UTF-16 com BOM: o `rsssf_africa.texto` passou a ler esse formato em 22/12 (nenhuma página das
  outras ligas da África tem BOM: os pacotes não mudam).
- De 2000/01 a 2006 a 1ª divisão começa em "Campeonato Nacional da 1ª Divisão"; em 2007, 2008 e 2009 no título com
  "Liga Moçambicana"; de 2010 em diante em "Moçambola" (o último dos 40 primeiros). Acaba na Taça Nacional, na Supertaça,
  nos torneios de Maputo e de Nampula, na 2ª divisão e nos campeonatos provinciais.
- "1t" é o "lt" digitado com o número 1 (1990, 1991); a tabela sem os gols traz um traço no lugar ("14  8  5  1 - 21"),
  que saía como "-21" pontos; em 1999/00 os autores dos gols vêm entre parênteses na linha de baixo.

**RSSSF (Uganda):**
- A 1ª divisão começa no título ("Super League", "TOP Radio Super League", "FUFA Super League", "Azam Uganda Premier
  League", "StarTimes Uganda Premier League", "Nile Special League Serie A (First Level)"); de 2009/10 em diante o topo
  repete os títulos num índice: vale o último dos 40 primeiros. Sem título (1992 a 2002/03), logo depois do cabeçalho
  ("Uganda 2000"). Acaba nas copas (Kakungulu Cup, Uganda Cup, Super 8, Masaza Cup, Bika by'Abaganda), na 2ª divisão
  ("Second Level", "FUFA Big League", "Serie B") e nas mini ligas regionais.
- "Final Rounds:" (1993) e "Final Rounds included:" (1986) são as últimas rodadas da liga, não uma fase (o FASES não as
  pega). A linha "last known record:" (2000) sai, como a "record at ..." do Quênia.

**RSSSF (Quênia):**
- A 1ª divisão começa no título ("Premier League", "Kenya Premier League (KPL)", "Unified League", "Kenya National Soccer
  League 1963", "First Division"); de 2009 em diante o topo repete os títulos num índice e põe a liga de novo com o ano
  ("Kenya Premier League 2010"): vale o último dos 40 primeiros (o índice de 2023/24 tem 10 títulos). Acaba nas copas e
  escudos ("FKF Cup", "GOTV Shield", "SportPesa Shield", "Moi Golden Cup", "Mozzart Bet Cup"), na 2ª divisão
  ("Nationwide", "National Super League", "Division One"), nas ligas regionais e na repescagem
  ("Promotion/Relegation Playoff").
- "Final Ranking" (1987) não é a final (fica no lookahead do FASES). Notas entre o nome e os números das tabelas
  ("[-16]", "[*2]", 2002/03) saem, senão a tabela se partia.

**RSSSF (Senegal):**
- A 1ª divisão começa no título ("Championnat National de 1ère Division", "Championnat Professionnel Ligue 1", "Ligue 1";
  de 2010 em diante o topo repete os títulos num índice). Acaba nas copas ("Coupe du Sénégal", "Coupe de la Ligue",
  "Senegal Cup"), na 2ª e na 3ª divisões ("Ligue 2", "National 1", "Nationale 1"), nas ligas regionais e no "Tournoi du
  CCPC" (2006/07).
- Muitas tabelas antigas só trazem os jogos e os pontos ("28  54 Champions"): são a classificação incompleta
  (`Edicao.parcial`). A lista de campeões traz o vice em três anos ("[runners-up: ASC Jaraaf]").

**RSSSF (Botswana):**
- A 1ª divisão começa no título ("Castle Super League", "St Louis Premier League", "Mascom Premier League", "Premier
  League", "FNB Premiership", "Mini League", "Mini-League 2003", "Castle League"); de 2009/10 em diante o topo repete os
  títulos num índice: vale o último dos 30 primeiros. Acaba nas copas ("Coca Cola Cup", "Orange FA Cup", "Mascom Top-8",
  "Challenge Cup"), na 2ª e na 3ª divisões ("First Division", "Regional Leagues") e na repescagem com a 2ª divisão
  ("Promotion/Relegation Playoffs", "Promotion Playoffs to First Division").
- A nota da tabela "Relegation Playoff: Comets, Centre Chiefs" (2003/04) parecia título de fase: a edição a manda para a
  fase única (`Edicao.fases`). A RSSSF põe a tabela final no topo e no fim da página.

**RSSSF (Mauritânia):**
- A 1ª divisão começa no título ("Championnat national de 1ère division", "Championnat National de Première Division";
  de 2010 em diante o topo repete os títulos num índice: vale o último dos 30 primeiros; em 2000, sem título, logo depois
  do cabeçalho "Mauritania 2000"). Acaba nas copas ("Coupe Nationale", "Coupe du Président", "Cup Tournaments"), na
  supercopa, na 2ª e na 3ª divisões ("Super D2", "Deuxième Division", "Troisième Division"). O "Top scorer" não encerra
  (em 2003 ele vem entre a 1ª fase e a fase final).
- Muitas páginas repetem a tabela final no topo e no fim (a conferência as conta uma vez). Fases: grupos e "Play-Off" /
  "Play-down" (2005/06), "Championship Playoff" e "Relegation Playoff" (2013/14 e 2020/21; em 2020/21 as tabelas finais
  já somam os jogos da 1ª fase entre os clubes do grupo): `TABELAS_CLASS` e `TABELAS_FIM` no importar.
- "annulation revoked" (2010) e a campanha entre parênteses na tabela de 2004 vão pelo `CONSERTA_TEXTO`.

**RSSSF (Guiné):**
- A 1ª divisão começa no título ("Championnat National de 1ère Division", "Championnat National de Ligue 1 [patrocinador]",
  "Ligue 1", "Championship 2005", "Superdivision" em 1998; sem título, logo depois do cabeçalho "Guinea 1999/2000"); de
  2009/10 em diante o topo repete os títulos num índice ("Ligue 1 / Coupe Nationale / Ligue 2 / Championnat National de
  Ligue 1"): vale o último dos 30 primeiros. Acaba nas copas ("Coupe Nationale", "Cup Tournaments", "Cup Final",
  "Super Coupe"), na 2ª divisão ("Championnat National de Ligue 2") ou nas regionais.
- 1998 a 2006: grupos ("Poule A", "Groupe A") e fase final ("Super Division", "Second Stage", "Playoffs", "Final Stage").
  As tabelas com a cidade acentuada entre colchetes ("[Labé]", "[Boké]") viram parênteses no `linhas` (sem isso a linha
  da tabela não era lida).
- Classificação só com a ordem e os pontos (`Edicao.parcial`) em 2004/05, 2007, 2008 e 2008/09; só o campeão
  (`SO_CAMPEAO`) de 1998 a 2003. A cidade entre colchetes dessas linhas ("19 pts [Conakry] Champions") sai da observação.
- Abandonados com o placar que valeu: "result stood" e "3-0 awarded" na linha "abd" vão pelo `CONSERTA_TEXTO`.

**RSSSF (Zâmbia):**
- A 1ª divisão começa no título ("National Football League", "Premier League", "Konkola Copper Mines Premier League",
  "KCM/MTN Super Division", "Super League"; "Division One" em 1980); de 2010 em diante o topo repete os títulos num
  índice ("Super League / Cups / Division One / Super League"): vale o último dos 30 primeiros. Acaba nas copas ("Castle
  Cup", "Charity Shield", "Cup Tournaments"), na 2ª divisão ("Division One", "Division II") ou nas provinciais.
- 1962 a 1998: poucos jogos ou só a ordem dos primeiros (`Edicao.parcial`); 1999: a classificação é a "Last Table
  Known" (`TABELAS_CLASS`) e as tabelas do meio da temporada saem da conferência (`TABELAS_FORA`).
- 2000: "[Mar 11, ppd to Apr 21]": o leitor fica com a 1ª data; o `CONSERTA_TEXTO` põe a data jogada primeiro.

**RSSSF (Congo):**
- Cada página traz o campeonato nacional junto com a liga de Brazzaville (LIFOBRA), as ligas regionais e
  departamentais, a copa, a supercopa e as repescagens; de 2010 em diante o topo tem um índice ("Coupe du Congo",
  "Ligue 2"). O trecho do campeonato vai com a linha inicial e a final de cada página (`edicoes._TRECHO`); 2008: a
  fase nacional começa em "Championnat National 2008" (as fases zonais e departamentais ficam fora).
- 1979 a 1991: a classificação só com a ordem e os pontos ("Final Standings", `Edicao.parcial`); 2002: o "Final Ranking"
  dos 15 clubes; 2000: só os 3 primeiros ("Top of Final Table").
- Nomes: a cidade vem entre parênteses depois dos números na tabela ("4.Olympic ... (Nkayi)"); "Poule de Brazzaville"
  e "Poule de Pointe-Noire" (2010 a 2012) viram os grupos A e B; fases em francês ("Première Phase", "Deuxième Phase",
  "Finale").

**RSSSF (Líbia):**
- A 1ª divisão começa em "First level" (até 1987), "League Division 1" (2006/07 a 2021/22) ou "Premier League" (2004/05,
  2005/06, 2022/23 em diante; o índice do topo repete o título); acaba na copa ("Cup", "Cup 2025", "Al-Fateh Cup"), na
  supercopa, nas outras divisões ("Second level", "League Division 2", "First Division" = a 2ª divisão de 2022/23 em
  diante) ou na navegação do fim ("1964/65", "1949-62"). A liga da base aérea de Wheelus (1967/68) fica fora.
- **Cidade entre colchetes na linha da tabela** ("4.Al-Ahli  30 13 12 5 48-31 51  [Tripoli]"): vai para junto do nome; é o
  que separa o Al-Ahli de Trípoli do de Benghazi. Nos jogos, "Al-Ahli" sozinho vai no `Edicao.nomes`; o ogol escreve
  "Al-Ahli SC" (Trípoli) e "Al-Ahly SC" (Benghazi) (`clubes_lby.EXATOS`).
- **Grupos da 2ª fase** ("Final Stage", "Super Division", "Championship Playoff", "Relegation Playoff",
  "Promotion/Relegation" com "Group 1", "Group A" dentro): o leitor comum voltava à 1ª fase num "Group 1" depois da fase
  final; aqui o título do grupo ganha "(Final Stage)" e a fase fica. 2024/25: o "Championship Playoff" (6 clubes, com
  rodadas) é o "Hexagonal final" (uma rodada nova depois de "Desempate..." volta à 1ª fase no leitor comum).
- Linhas dos campeões regionais ("Western province: Ittihad Tripoli (beat Ahly Tripoli 3-2 in a playoff)") não são jogo
  (`IGNORAR`). 1991/92: a 3ª coluna é o local (vai para a cidade do jogo).
- 1992/93: a tabela de confrontos sem cabeçalho de siglas ("Afriqi   xxx 0-0 ..."), lida pelo `matriz_nomes` (a diagonal
  "xxx" sai do nome).
- Repescagem com clubes da 2ª divisão (2007/08, "Promotion/Relegation Playoff") fica fora do pacote, como no nga-1.

**RSSSF (Costa do Marfim):**
- **W.O. com dois placares** (1998 a 2016: "awarded 2-0 to the winners and 0-5 against the losers"): o jogo fica com o
  placar do vencedor e `Jogo.gc_perdedor` = 5; o `conferir.soma` conta os 5 gols sofridos do perdedor
  (`ler_rsssf._regra_do_perdedor`). Com "result ... stood" / "(actual score)", vale o placar de campo para o vencedor.
- **Grupos da 1ª fase só com pontos e saldo** (1997) ou só a ordem (1999): não entram como tabela; a ordem dos clubes
  fora da "Super Division" é calculada e os rebaixados vão no `SITUACAO_FIXA`.
- **Autores sem colchetes, numa coluna** (fase final de 1999: "Africa  11-0 Korhogo   Fadel Kéita (2), ..."):
  `AUTORES_EM_COLUNA` no `ler_rsssf`.
- **Classificação só com pontos e empatados sem número** (1986/87: "   USY    30    57"): `parcial` com a posição de
  cima. 1987/88 (duas rodadas): `SO_CAMPEAO` no `importar`.
- "Bouake" nos jogos de 1998 é o Alliance (`Edicao.nomes`); "San Pedro" até 2014 é o Séwé; "ASI" é o AS Indenié.
- O grupo do rebaixamento de 2011 e 2012 (11º a 14º) fecha a classificação (`TABELAS_FIM`).

**RSSSF (Sudão):**
- **A lista de campeões tirava a cidade** ("Al-Merreikh (Obayed)" virava o de Omdurman; o Al-Hilal de Port Sudan,
  campeão de 1992, virava o de Omdurman): `campeoes()` mantém o parêntese e o `clube()` resolve.
- **Tabela com a cidade depois dos números** ("3.Al-Merrikh  26 12 9 5 33-23 45  (Port Sudan)", 2001): `linhas()` leva
  a cidade para junto do nome.
- **Jogos anulados em bloco** ("[Apr 25 - annulled]", 2018/19): `linhas()` esvazia o bloco até a linha em branco.
- **Abreviações pela cidade** nos jogos ("Hilal O", "Hilal PS", "Merreikh Ko", "Ahli WM"): cada uma na regra do clube;
  "Merreikh" tem várias grafias (`m[ei]rr?[ei]+kh`).
- **Grupo do rebaixamento** (2018 e 2018/19) fecha a classificação (`TABELAS_FIM`); o rebaixado no desempate (2005, 2008,
  2009) vai no `SITUACAO_FIXA`.
- Placar de tribunal desfeito numa linha "awd" (sem placar de campo): `CORRIGE` com `gm`/`gv` e `"oficial": None`.

**ogol (Camarões):** em 2010/11 o Union e o Caïman Douala têm o mesmo nome e o mesmo id (2482): os jogos dos dois ficam de
fora. Nomes como "Lausanne SA De Yaoundé", "FC Renaissance", "Eagle Royale Casamba".

**ogol (Argélia):** só tem jogos de 1985/86 em diante, com os mesmos placares da RSSSF (copiados): serve para data e
rodada, não como segunda fonte de placar. Nomes curtos ("CS Constantinois", "Ol. Medea", "Tadjenanet", "MCE Bayadh").

**ogol (Tunísia):** "DA" (decisão administrativa) vem sem placar e o jogo some: entra em `EXTRAS` com o resultado dado
(2025/26, US Monastir x CS Sfaxien). Edições cortadas pelo limite de ritmo: veja os avisos do log e baixe de novo.

**Python no Windows:** como no guia da América do Sul, editar por heredoc com `python - <<'EOF'` transforma `\b` em
backspace; o `sed` com `\\b` também erra. Use o Edit e confira com `grep -c $'\x08'`.
