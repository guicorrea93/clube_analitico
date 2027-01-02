# Coleta Ásia — comece aqui

Para o agente de coleta da Ásia (países da AFC, inclusive a Austrália) e para quem for continuar este trabalho. **Leia
primeiro o plano único `docs/coleta/plano-de-coleta.md`** (25/11/2026: ordem das fases e jeito de trabalhar; vale acima
deste arquivo). Leia também o guia geral `docs/agentes-internacionais-COMECE-AQUI.md`, com o formato do pacote, as pastas de cada agente e as
regras de identidade dos clubes. Este arquivo diz o que já foi feito, como foi feito e de onde continuar.

Última atualização: 24/12/2026 (correções da 1ª revisão de 16/12 no GitHub: tha-1 a6e699ee, mas-1 8cf6ba8c, aus-1 d7fa6843, uzb-1 3feee63a, chn-1 abc0ee78; fase 1 concluída em 23/12).

**Documentação completa:** `coleta/comum-asia/documentacao/`, gerada por `python coleta/comum-asia/documentar.py` a partir
dos pacotes, do código e dos relatórios (uma ficha por competição e o índice `README.md`). Rode depois de toda
importação ou correção e mantenha à mão só as listas `LIGAS`, `PAIS` e `PENDENCIAS`, no começo do script. Os relatórios
`docs/coleta/<slug>.md` têm o detalhe edição a edição.

## 1. Regras da casa (combinadas com o Guilherme)

- **Uma competição por vez.** Antes de cada liga, mande ao Guilherme, em poucas linhas, as decisões de escopo.
- **Ao fim de cada liga:**
  - resumo curto e pedido de ok para o commit;
  - **recado de fim de coleta:** seção "Recado de fim de coleta — <slug> — <data>" no fim de `docs/coleta/pedidos-asia.md`,
    para o agente 1 (banco e painel) e para o agente de revisão, e o mesmo texto ao Guilherme, num bloco de código. Os 8
    itens da seção 10 do guia geral:
    1. o que foi feito: edições, jogos, clubes, gols com autor, cartões e fontes;
    2. commits;
    3. resultado do teste de carga;
    4. pedidos ao banco e ao painel: o que carregar, formatos novos, colunas vazias, casos especiais;
    5. decisões tomadas (com o motivo) e as que esperam o Guilherme;
    6. o que não deu para coletar e as pendências, com a fonte que poderia resolver;
    7. onde a revisão deve olhar primeiro;
    8. próxima competição.
  - **liste os países novos** (para o agente 1 baixar as bandeiras).
- **Mexa só nas suas pastas:**
  - `coleta/<slug>/` e `coleta/comum-asia/`;
  - `data/coleta/<slug>/`, `data/cache/*-asia*/` e `data/cache/ogol-<slug>/`;
  - `docs/coleta/<slug>.md` e `docs/coleta/pedidos-asia.md`.

  Nunca toque em `db/`, `futebol/`, `painel/`, `coleta/comum*/` dos outros nem nas pastas das ligas dos outros agentes.
  Não importe código da pasta de outro agente: copie para cá.
- **Banco só para leitura:** `sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)`. O teste de carga usa uma cópia.
- **Git:** nunca `git add -A` nem `git add .`; antes do `git add`, confira que `git diff --cached` está vazio (a pasta é
  compartilhada); commit só com o ok explícito do Guilherme; push só quando ele pedir; não troque de ramo; a mensagem
  termina com `Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>`.
- **Logs e conferências vão para o scratchpad**, nunca soltos no repositório.
- **Critério nas dúvidas:** o que for mais fiel à história e ao que a federação do país reconhece. Registre a decisão com
  o motivo em `explicacoes.py` e no relatório.
- **Fale com ele em português, curto e por partes.** Trabalhe sozinho; pergunte só as decisões que são dele.

## 2. O que está pronto

| Competição | Edições | Jogos | Clubes | Commit do pacote | No banco |
|---|---|---|---|---|---|
| `jpn-1` Japonês | 61 (1965–2026; 2026 não oficial) | 12.390 | 41 | revisão de 03/12 (no GitHub) | 2026 falta carregar |
| `kor-1` Sul-Coreano | 44 (1983–2026) | 7.391 | 26 | revisão de 03/12 (no GitHub) | 2026 falta carregar |
| `ksa-1` Saudita | 69 (1957/58–2025/26) | 5.965 | 43 | 204e7d6d (no GitHub) | sim |
| `uae-1` Emiradense | 53 (1973/74–2025/26) | 4.581 | 23 | e0afcd3a (no GitHub) | recarregar (agente 1) |
| `irn-1` Iraniano | 44 (1970/71–2025/26) | 6.754 | 108 | e0afcd3a (no GitHub) | recarregar (agente 1) |
| `qat-1` Catariano | 62 (1963/64–2025/26; 9 não oficiais) | 3.606 | 20 | c32d822f (no GitHub) | não |
| `tha-1` Tailandês | 29 (1996/97–2025/26) | 5.866 | 54 | 68fa7a24 + a6e699ee (correções de 16/12; no GitHub) | recarregar (agente 1) |
| `mas-1` Malaio | 44 (1982–2025/26) | 4.063 | 42 | f3bef587 + 8cf6ba8c (correções de 16/12; no GitHub) | recarregar (agente 1) |
| `aus-1` Australiano | 49 (1977–2025/26) | 8.048 | 55 | 480d940d + d7fa6843 (correções de 16/12; no GitHub) | recarregar (agente 1) |
| `uzb-1` Uzbeque | 35 (1992–2026) | 7.902 | 42 | 8f85e2e7 + 3feee63a (correções de 16/12; no GitHub) | recarregar (agente 1) |
| `chn-1` Chinês | 67 (1951–2026) | 6.945 | 135 | eaf5088a + b5f8cb16 + abc0ee78 (correções de 16/12; no GitHub) | não |
| `irq-1` Iraquiano | 53 (1974/75–2025/26) | 14.216 | 80 | fd2311c8 + 32fe060c (no GitHub) | não |
| `jor-1` Jordaniano | 74 (1944–2025/26) | 4.016 | 40 | b7baea5c (no GitHub) | não |
| `vie-1` Vietnamita | 43 (1980–2025/26) | 4.870 | 58 | 9a37b7eb + ec1b1188 (no GitHub) | não |
| `sgp-1` Singapuriano | 51 (1975–2025/26) | 4.197 | 42 | 74075eda (no GitHub) | não |
| `idn-1` Indonésio | 43 (1979/80–2025/26; 2016 não oficial) | 8.893 | 102 | 8ce1db61 (no GitHub) | não |
| `cam-1` Cambojano | 41 (1982–2025/26) | 2.219 | 53 | dff27728 (no GitHub) | não |
| `oma-1` Omanense | 51 (1975/76–2025/26) | 4.087 | 40 | dcf013f3 (no GitHub) | não |
| `kuw-1` Kuwaitiano | 64 (1961/62–2025/26) | 3.885 | 19 | e033d545 (no GitHub) | não |
| `bhr-1` Bareinita | 70 (1956/57–2025/26) | 2.816 | 25 | 12ddd33d (no GitHub) | não |
| `tkm-1` Turcomeno | 34 (1992–2026) | 3.740 | 33 | 71005a9e (no GitHub) | não |
| `hkg-1` de Hong Kong | 115 (1908/09–2025/26) | 2.707 | 122 | 56a20e18 (no GitHub) | não |
| `lib-1` Libanês | 66 (1933/34–2025/26) | 5.115 | 43 | fb443c91 (no GitHub) | não |
| `ind-1` Indiano | 38 (1996/97–2025/26; ISL 2014-2016 não oficial) | 4.295 | 56 | 8eea412c (no GitHub) | não |
| `kgz-1` Quirguiz | 35 (1992–2026) | 4.200 | 70 | 55d8eb18 (no GitHub) | não |
| `tjk-1` Tajique | 35 (1992–2026) | 2.944 | 56 | 7b354562 (no GitHub) | não |
| `ban-1` Bangladês | 71 (1948–2025/26) | 3.232 | 55 | 33a0b02e (no GitHub) | não |
| `phi-1` Filipino | 8 (2017–2025/26) | 694 | 21 | 8b6bf073 (no GitHub) | não |
| `tpe-1` Taiwanês | 41 (1983–2025/26) | 1.229 | 37 | acd8cbbb (no GitHub) | não |
| `syr-1` Sírio | 55 (1966/67–2025/26) | 5.995 | 36 | 72c57628 (no GitHub) | não |
| `mya-1` Birmanês | 30 (1995/96–2025/26) | 2.192 | 45 | 4e11f77a (no GitHub) | não |
| `mng-1` Mongol | 58 (1955–2025/26) | 1.725 | 57 | f8b16502 (no GitHub) | não |
| `bhu-1` Butanês | 32 (1986–2026) | 1.077 | 49 | 264383a9 (no GitHub) | não |
| `prk-1` Norte-Coreano | 41 (1985–2025/26) | 417 | 23 | 27fbda50 (no GitHub) | não |
| `mdv-1` Maldivo | 24 (2000–2025/26) | 1.411 | 38 | c2d2801a (no GitHub) | não |
| `ple-1` Palestino | 26 (1976/77–2023/24) | 1.902 | 35 | ac6cfb3b (no GitHub) | não |
| `bru-1` Bruneano | 24 (1984–2025/26) | 1.396 | 43 | 696ad3e7 (no GitHub) | não |
| `lao-1` Laosiano | 34 (1990–2025/26) | 1.213 | 56 | 833110ad (no GitHub) | não |
| `mac-1` Macaense | 42 (1984/85–2026; 2020 não oficial) | 1.847 | 44 | 04914df9 (no GitHub) | não |
| `afg-1` Afegão | 37 (1946–2026) | 481 | 48 | a669f0df (no GitHub) | não |
| `nep-1` Nepalês | 45 (1954/55–2023) | 1.445 | 34 | 9cc9eef7 (no GitHub) | não |
| `tls-1` Timorense | 8 (2016–2026) | 371 | 16 | a828b944 (no GitHub) | não |
| `sri-1` Cingalês | 35 (1985–2021) | 2.152 | 50 | c7c8569f (no GitHub) | não |
| `yem-1` Iemenita | 26 (1990/91–2023/24) | 2.524 | 52 | ec9feac4 (no GitHub) | não |
| `pak-1` Paquistanês | 62 (1948–2021/22) | 2.410 | 73 | e755b474 (no GitHub) | não |
| `gum-1` Guamês | 35 (1990–2026) | 1.328 | 59 | 423e02bb (no GitHub) | não |
| `nmi-1` Norte-Marianense | 33 (2006/07–2026) | 703 | 35 | 9505066b (no GitHub) | não |

**Pasta comum (23/11):** cópia de `coleta/comum-sulamerica/` (ver seção 4). O `rsssf_asia.py` foi atualizado em 25/11 com
a correção do `rsssf_sul.py` (autores em duas linhas, data no título da fase; plano, seção 2.3) e ainda não foi usado:
Japão, Coreia e Arábia Saudita têm leitores próprios, então não houve o que reimportar.

## 3. De onde continuar

**Ordem (plano único, fase 1: 1ª divisão de todas as federações da AFC).** Ranking de federações da AFC para as
competições de clubes ("AFC Club Competitions Ranking"), tabela "2026–27 season", "as of 25 November 2026", na
Wikipédia em inglês (https://en.wikipedia.org/wiki/AFC_club_competitions_ranking; fonte: AFC, the-afc.com/Ranking).
Foto de 25/11/2026, fixa (não muda depois). Depois da fase 1, a fase 2 (copas) segue a mesma ordem.

**Fase 1 concluída em 23/12/2026** (as 47 ligas da tabela abaixo prontas; o lote 5 fecha a lista). **Parar e esperar o
Guilherme:** a fase 2 (copas) só começa com ordem dele (pedido de 23/12: "vamos aguardar um pouco antes de seguir").
Pendências que voltam sozinhas: Sri Lanka 2026 e Iêmen 2025/26 entram quando acabarem (seção 2 e recados).

**24/12/2026: pendências (ordem do Guilherme: "vamos fazer todas as pendencias, mas só começar a fase 2 quando eu mandar").** Feito: os 107 achados abertos da 1ª revisão de 16/12 (`tha-1`, `mas-1`, `aus-1`, `uzb-1`, `chn-1`; seções "Correções da revisão de 16/12" no fim de `docs/coleta/pedidos-asia.md`). Feito também (24/12): a hora do ogol nas 17 ligas que a tinham na hora de Brasília (função comum `ogol.hora_local`, 7b1de6b5; seção "Hora do ogol nas ligas da Ásia" no fim de `docs/coleta/pedidos-asia.md`). Feito também (24/12): as identidades "a confirmar" de 38 ligas (seção "Identidades a confirmar" no fim de `docs/coleta/pedidos-asia.md`; as que ficaram sem fonte estão em `documentar.PENDENCIAS`). **25/12: ordem nova do Guilherme: só consertos da revisão** (seção 7): os altos da 1ª revisão de 16/12 já estavam feitos; feito em 25/12 a D-228 em `uzb-1` e `aus-1` e o fim dos achados em parte da `tha-1` (THA1-007, 017, 018 e 021; seção "Consertos da revisão — 25/12/2026" no fim de `docs/coleta/pedidos-asia.md`). À tarde, pelo recado da revisão (seção 7: ajuste do que já existe = liberado), voltaram as pendências de fonte: lote 1 (`jpn kor ksa irn uae qat tha`) no GitHub (seção "Pendências de fonte, lote 1 — 25/12/2026" no fim de `docs/coleta/pedidos-asia.md`). Depois, o lote 2 (`mas aus uzb chn irq jor vie`) e a D-228 conferida pela página nas ligas do lote 1 no GitHub (8f938ad0 a f4b32e48; seção "Pendências de fonte, lote 2, e D-228 pela página — 25/12/2026" no fim de `docs/coleta/pedidos-asia.md`). O vice de 1953 da `chn-1`, a hora do pfl.uz na `uzb-1` e a rodada da Wikipédia ko na `kor-1` foram decididos em 26/12 (D-249, D-251, D-252) e feitos no 2º parecer de 26/12. 26/12: o lote 3 (`sgp idn cam oma kuw bhr tkm`) no GitHub (825d6632 a 330f3215; seção "Pendências de fonte, lote 3 — 26/12/2026" no fim de `docs/coleta/pedidos-asia.md`; esperam o Guilherme o vice de 1988 da `sgp-1` e o de 1997/98 da `tkm-1`); o parecer da revisão de 26/12 (11 ids abertos de `tha-1`, `mas-1`, `aus-1`, `uzb-1`, `irn-1` e as regras D-245 e D-246) no GitHub (ad8f8620 a 084313d3; seção "Parecer da revisão de 26/12 — 26/12/2026" no fim de `docs/coleta/pedidos-asia.md`); o 2º parecer da revisão de 26/12 (altos RC5-301, RC5-305 e QAT1-001; médios e baixos de `chn-1`, `qat-1`, `aus-1`, `uzb-1`, `mas-1`, `kor-1`, `ksa-1`, `uae-1`, `tha-1` e `irn-1`; D-249 a D-253) no GitHub (a13bc84e a 153726db; seção "2º parecer da revisão de 26/12 — 26/12/2026" no fim de `docs/coleta/pedidos-asia.md`). **30/12: recado da revisão** (a Ásia em revisão completa; o lote 1 da revisão, `irq jor vie sgp idn cam oma kuw bhr tkm`, só recebe o bloco de regras comuns até o parecer): parte 1 (altos RC5-337 a 339 da `chn-1` e RC5-340 a 354) no GitHub (579d7606, fdc8decb a 3724d8e1; seção "Parecer da revisão de 29/12 (parte 1 do recado de 30/12) — 30/12/2026"); parte 2 (bloco: D-263, D-268, D-262, D-246, D-228 nos lotes 4 a 7, D-258, D-259) no GitHub nas 47 ligas (8125225e a 04285b90; seção "Bloco de regras comuns (parte 2 do recado de 30/12) — 30/12/2026"; o 3º mudou em 18 edições, todas pela D-263); parte 3 (pendências de fonte dos lotes 4 a 7, com a conferência do rebaixamento) no GitHub (bcec07cb a b62d87ac; PENDENCIAS 199 -> 95, 97 fechados por falta de prova); o 2º parecer de 30/12 (1ª revisão do lote 1, 92 achados, D-285 a D-290) no GitHub (c1ee7ee7 a d0c890a4); seção "2º parecer de 30/12 (lote 1) e pendências de fonte dos lotes 4 a 7 (parte 3) — 30/12/2026"; as 26 dos lotes 4 a 7 estão na lista "pronta para a 1ª revisão" (lote 2 da revisão) e as 10 do lote 1 esperam a reconferência; **02/01/2027:** o 3º recado da revisão de 02/01 (reconferência das 47, nenhum alto; RC5-643 a 678, D-321, D-323 a D-325, D-324 nas 47) no GitHub, com o commit de cada pacote na seção "3º recado da revisão de 02/01/2027" do `docs/coleta/pedidos-asia.md`; antes, os dois recados da revisão de 02/01 (1º: lote 1 e as ligas do site, RC5-593 a 615, D-295 no `_ordem_eliminados`, D-309 a D-314; 2º: 1ª revisão das 26 dos lotes 4 a 7, os 6 altos, D-315 a D-320 e o código comum (a) a (i) nas 47) no GitHub, com o commit de cada pacote na seção "Recados da revisão de 02/01/2027" do `docs/coleta/pedidos-asia.md`; D-266: seção "Fechados por falta de prova" no `docs/coleta/pedidos-asia.md`. Os vices de `sgp-1` 1988 e `tkm-1` 1997/98: a revisão leva ao Guilherme; não mudar. Próximo: um bloco de regras comuns nas 47 ligas (D-247 no modelo `parte2.py`, que hoje ordena os eliminados pela posição no grupo; D-245 e D-246 nas que faltam; D-228 pela página nas 26 dos lotes 4 a 7); depois os lotes 4 a 7 das pendências de fonte. Parado: a fase 2, até ordem dele. Fora da coleta: a 1ª revisão de `qat-1`, `irq-1`, `jor-1`, `vie-1` e das 33 ligas do multiagente; a carga das 37 ligas que não estão no banco (agente 1).

| # | Federação | Pontos | Slug | Estado |
|---|---|---|---|---|
| 1 | Arábia Saudita | 121,298 | `ksa-1` | pronto (204e7d6d), no banco |
| 2 | Japão | 111,174 | `jpn-1` | pronto (71d5006), no banco |
| 3 | Coreia do Sul | 79,237 | `kor-1` | pronto (e04507f), no banco |
| 4 | Emirados Árabes Unidos | 76,831 | `uae-1` | pronto (fedf051f), no GitHub |
| 5 | Irã | 64,050 | `irn-1` | pronto (8703b7f1), no GitHub |
| 6 | Catar | 62,552 | `qat-1` | pronto (c32d822f) |
| 7 | Tailândia | 56,197 | `tha-1` | pronto (68fa7a24) |
| 8 | Malásia | 45,642 | `mas-1` | pronto (f3bef587) |
| 9 | Austrália | 46,078 | `aus-1` | pronto (480d940d) |
| 10 | Uzbequistão | 45,349 | `uzb-1` | pronto (8f85e2e7) |
| 11 | China | 43,897 | `chn-1` | pronto (eaf5088a + b5f8cb16) |
| 12 | Iraque | 42,846 | `irq-1` | pronto (fd2311c8 + 32fe060c) |
| 13 | Jordânia | 40,880 | `jor-1` | pronta (b7baea5c) |
| 14 | Vietnã | 37,241 | `vie-1` | pronto: parte 1 (9a37b7eb) + parte 2 (ec1b1188) |
| 15 | Singapura | 38,088 | `sgp-1` | pronto (74075eda) |
| 16 | Indonésia | 32,309 | `idn-1` | pronto (8ce1db61) |
| 17 | Camboja | 31,474 | `cam-1` | pronto (dff27728) |
| 18 | Omã | 29,888 | `oma-1` | pronto (dcf013f3) |
| 19 | Kuwait | 29,795 | `kuw-1` | pronto (e033d545) |
| 20 | Bahrein | 29,174 | `bhr-1` | pronto (12ddd33d) |
| 21 | Turcomenistão | 27,040 | `tkm-1` | pronto (71005a9e) |
| 22 | Hong Kong | 23,732 | `hkg-1` | pronto (56a20e18) |
| 23 | Líbano | 23,667 | `lib-1` | pronto (fb443c91) |
| 24 | Índia | 20,417 | `ind-1` | pronto (8eea412c) |
| 25 | Quirguistão | 20,328 | `kgz-1` | pronto (55d8eb18) |
| 26 | Tajiquistão | 18,989 | `tjk-1` | pronto (7b354562) |
| 27 | Bangladesh | 17,155 | `ban-1` | pronto (33a0b02e) |
| 28 | Filipinas | 17,037 | `phi-1` | pronto (8b6bf073) |
| 29 | Taipé Chinesa | 16,140 | `tpe-1` | pronto (acd8cbbb) |
| 30 | Síria | 15,260 | `syr-1` | pronto (72c57628) |
| 31 | Mianmar | 14,272 | `mya-1` | pronto (4e11f77a) |
| 32 | Mongólia | 9,736 | `mng-1` | pronto (f8b16502) |
| 33 | Butão | 7,535 | `bhu-1` | pronto (264383a9) |
| 34 | Coreia do Norte | 6,657 | `prk-1` | pronto (27fbda50) |
| 35 | Maldivas | 6,606 | `mdv-1` | pronto (c2d2801a) |
| 36 | Palestina | 4,085 | `ple-1` | pronto (ac6cfb3b) |
| 37 | Brunei | 3,620 | `bru-1` | pronto (696ad3e7) |
| 38 | Laos | 3,463 | `lao-1` | pronto (833110ad) |
| 39 | Macau | 2,159 | `mac-1` | pronto (04914df9) |
| 40 | Afeganistão | 1,350 | `afg-1` | pronto (a669f0df) |
| 41 | Nepal | 0,967 | `nep-1` | pronto (9cc9eef7) |
| 42 | Timor-Leste | 0,500 | `tls-1` | pronto (a828b944) |
| 43 | Sri Lanka | 0,301 | `sri-1` | pronto (c7c8569f) |
| 44 | Iêmen | 0 | `yem-1` | pronto (ec9feac4) (empatados em 44º; nesta ordem) |
| 44 | Paquistão | 0 | `pak-1` | pronto (e755b474) |
| 44 | Guam | 0 | `gum-1` | pronto (423e02bb) |
| — | Ilhas Marianas do Norte | sem ranking | `nmi-1` | pronto (9505066b) membro associado; por último, se houver fonte |

A ordem é a da página (Malásia antes da Austrália e Vietnã antes de Singapura, embora com menos pontos: vale a
posição publicada). Os slugs dos países novos são propostas (códigos FIFA); confirme no banco antes de usar.

**Feito antes do plano único:**
1. **Japão (`jpn-1`)**, **Coreia do Sul (`kor-1`)** e **Arábia Saudita (`ksa-1`)**: prontos, no GitHub e no banco.
   Recados de fim de coleta em `docs/coleta/pedidos-asia.md`; pendências na lista `PENDENCIAS` do `documentar.py`.
2. **Emirados Árabes Unidos (`uae-1`): pronto**, no GitHub (fedf051f, 02/12). Recado no fim de
   `docs/coleta/pedidos-asia.md`. Fontes: RSSSF em `tablesu/` (`uaechamp.html`, `uaeNN.html`), ogol "liga-emiradense"
   (código 496; as edições vêm da página "temporada-a-temporada", sem seletor), Wikipédia.
3. **Irã (`irn-1`): pronto**, no GitHub (8703b7f1, 02/12), teste de carga OK (44 edições, 6.754 jogos, 108 clubes).
   Paykan de Qazvin/Qods = Paykan de Tehran (D-29 b, 09/12), com a cidade de cada época na observação da classificação
   (`CIDADE_POR_ANO` no `clubes_irn.py`; o clubes.csv não tem observação). Revisão de 03/12 no `explicacoes.py`: `AWD`
   também sobre jogo com placar de campo no ogol, `JOGO_CORRIGE` (placar, mando, data); 1970/71 e 1971/72 com os clubes
   da fase regional abaixo dos 8 (`regionais()` no `importar.py`). Recado no fim de `docs/coleta/pedidos-asia.md`. Fontes: RSSSF em `tablesi/`
   (`iranchamp.html` e uma página por temporada; nos anos 1990 o nome não segue o ano: `iran91` = 1991/92 ... `iran94` =
   1994/95, ver `ARQUIVO` no `ler_rsssf.py`; 1970/71 em `iran70`), ogol "liga-iraniana" (código 501), Wikipédia (lista de
   campeões, 1970/71, 1989/90 e os artigos dos clubes em `data/coleta/irn-1/wikipedia/clubes/`). A ESPN não tem a liga.
   O que a liga tem de diferente:
   - a página da RSSSF mistura a Copa Hazfi e a 2ª divisão: os jogos da liga saem pelo bloco ("Azadegan League" até
     2000/01; "Iran Pro League" ou "Halfway Table" depois, porque a Azadegan virou 2ª divisão); título de seção só na
     coluna 0 (nota recuada virava bloco);
   - anos de grupos e mata-mata (1970/71, 1971/72, 1989/90, 1992/93, 1994/95): a etapa ("Region A (Kerman)", "Final Group
     Stage") vem do leitor; fases "Fase regional", "Fase regional - Semifinais"..., "Primeira fase", "Semifinais", "Final";
   - formatos de tabela novos no leitor: posição sem ponto e coluna de saldo (1995/96), sem V/E/D (1994/95), sem gols
     (1978/79); travessão do Windows (0x96) vira hífen; "}" no fim da linha de autores vira "]";
   - o ogol erra o nome do Naft Masjed Soleyman em 2019/20 e 2020/21 (`OGOL_CORRIGE`) e deixa sem placar os jogos dados
     fora de campo (a RSSSF completa; o Tractor x Malavan de 2025/26 entra pelo `AWD` do `explicacoes.py`);
   - a troca de placar ogol -> RSSSF é feita em várias passadas (o erro de um clube se compensa entre dois jogos).

4. **Catar (`qat-1`): pronto em 15/12**, no GitHub (c32d822f; teste de carga OK: 62 edições, 3.606 jogos, 20 clubes). Escopo
   na seção 7. Recado no fim de `docs/coleta/pedidos-asia.md`. Fontes: RSSSF em `tablesq/` (`qatchamp.html`, campeões,
   com a marca "unofficial"/"official"; páginas `qatNN.html`/`qatNNNN.html` de 1979/80, 1983/84, 1984/85, 1991/92,
   1993/94 e de 1995/96 a 2025/26, com jogos de 1996/97 (4 rodadas), 1998/99 a 2009/10 e 2012/13 a 2024/25), ogol
   "liga-catari" (edições no seletor da página "temporada-a-temporada"; jogos de 2008/09 a 2025/26), Wikipédia (títulos
   por clube, artigos dos clubes e 6 temporadas como terceira fonte, `coleta/qat-1/baixar_wikipedia.py`). A ESPN não tem
   a liga; o transfermarkt não foi baixado. Arquivos como no Irã, com `campeoes.py` (RSSSF, conferida com a Wikipédia)
   no lugar do `campeoes_wiki.py`. O que a liga tem de diferente:
   - a página da RSSSF põe as copas depois da liga: o leitor marca `fora` pelos títulos das copas (Golden Four,
     Combined Tournament, Sheikh Jassem/Qassim, Prince Cup, Second Level, a repescagem), também quando a data vem na
     mesma linha do título ("Promotion/Relegation Playoff [Apr 10]"); "Arabi bye" e "Maitheer bt Mseimeer" não são
     título; "[date?]" zera a data (o jogo de baixo herdava a de cima);
   - a tabela vem repetida embaixo das rodadas (2002/03 em diante): vale a primeira; a cidade entre colchetes sai da
     observação; em 2010/11 o Al-Ahli vem sem posição (`CONSERTA_TEXTO`);
   - três turnos (27 rodadas) de 2004/05 a 2008/09: o ogol e a RSSSF são casados pelo par e pela data mais perto
     (`casar()` no `importar.py`), e não só pelo par;
   - jogos de desempate em fase própria: "Desempate do título" (1979/80, o único jogo da temporada) e "Desempate do
     rebaixamento" (2010/11; a varredura acusa "pódio x final", falso positivo);
   - a RSSSF repete o mandante em vários pares (2001/02-2003/04, 2006/07): aviso automático na edição;
   - 2025/26: dois jogos "DA" no ogol entram pelo `AWD` (a tabela da RSSSF e a da Wikipédia fecham com eles).
5. **Tailândia (`tha-1`): pronta em 16/12**, no GitHub (68fa7a24; teste de carga OK: 29 edições, 5.866 jogos, 56 clubes). Escopo
   na seção 7 (só a liga, 1996/97 a 2025/26). Recado no fim de `docs/coleta/pedidos-asia.md`. Fontes: RSSSF em
   `tablest/` (uma página por temporada, menos 1997), ogol "liga-tailandesa" (jogos de 2009 em diante, menos 2016),
   Wikipédia (lista de campeões, artigos das 29 temporadas e de 130 clubes, `coleta/tha-1/baixar_wikipedia.py`). A ESPN
   não tem a liga; o transfermarkt não foi baixado. Arquivos como no Catar, mais o `wiki.py` (tabela e matriz de
   resultados dos artigos de temporada, módulos "sports table" e "sports results"). O que a liga tem de diferente:
   - a temporada é a escrita ("1996/97", "1997", "2020/21"), não o ano em que termina (1996/97 e 1997 terminam em 1997):
     o leitor, as fontes e o importador recebem a temporada; o id do jogo é "199697-0001";
   - o nome do arquivo da RSSSF não segue o ano (`ARQUIVO` no `ler_rsssf.py`; thai2011 se diz "2011/12" e é 2011); o
     ano da data sem ano sai da `JANELA` de meses de cada temporada de dois anos (2020/21 à parte: fevereiro e março de
     2020, parada da covid, setembro a abril de 2021); 1996/97 tem a data na linha "17- 8-96";
   - o rótulo do ogol nem sempre é a temporada ("2012/13" é 2013, "2017/18" é 2018): a edição sai do ano do primeiro
     jogo (`edicao_ogol()` no `fontes.py`; o índice `ogol/edicoes.json` vem do `baixar_ogol.py`);
   - a matriz de resultados da Wikipédia entra como candidata na troca de placar do ogol (2011 e 2012 não têm os jogos na
     RSSSF: em 2011, 7 placares do ogol trocados pelos da Wikipédia fecham a tabela da RSSSF);
   - o ogol põe jogos adiados na data de outra rodada (2014): a data da RSSSF entra quando a do ogol dá ao clube dois
     jogos no dia;
   - identidade cheia de mudança de cidade, troca de vaga e fusão (seção 5 e `clubes_tha.py`); "Si Sa Ket" é um clube
     até 2011 e outro depois (`POR_ANO`); `CIDADE_POR_ANO` em Uthai Thani, Buriram United, Samut Prakan City, Thailand
     Tobacco Monopoly e Esan United;
   - 1996/97 com a fase final dos 4 primeiros (fases "Semifinais" e "Final"); 2013 sem os jogos anulados do Esan
     United; 2016 interrompida pela morte do rei.
6. **Malásia (`mas-1`): pronta em 16/12**, no GitHub (f3bef587; teste de carga OK: 44 edições, 3.880 jogos, 44 clubes). Escopo
   na seção 7 (1982 a 2025/26). Recado no fim de `docs/coleta/pedidos-asia.md`. Fontes: RSSSF em `tablesm/` (uma página
   por temporada; `malay21`...`malay26` são da Malaya Cup dos anos 1920, por isso o nome de 4 dígitos de 2010 em diante),
   ogol "liga-malaia" (jogos de 2009, 2010 e de 2013 a 2024/25; há dois "2019": vale o de mais jogos), Wikipédia
   (artigos das temporadas de 1989 em diante e dos clubes). Arquivos como na Tailândia (`campeoes.py` pela RSSSF). O que
   a liga tem de diferente:
   - a página da RSSSF tem formatos de tabela de época: só jogos e pontos ("15-38", 1986), só pontos (1987, 1990, 1991),
     sem posição e sem traço (1994), empates com pênaltis ("2/ 3", 1999); jogos sem traço ("Selangor  5  Brunei  1",
     1996); datas por extenso ("March 24, 1996", "(March 28)") e "[20.03]" (1999);
   - a liga nunca teve mata-mata: quartas, semifinais e final da página são da Malaysia Cup (`MATA_MATA` no
     `fontes.py`); em 1989 só os "Known Results" (`BLOCO_DA_LIGA`); a tabela escolhida é a final de mais jogos (não a
     dos jogos conhecidos nem a do meio do campeonato); sem os V/E/D, a da Wikipédia;
   - a nota da linha da data ("(also Charity Shield match)", "for Piala Sumbangsih]") e as frases ("Olympic 2000 and
     Penang qualified.") não são título; o título "Regular Stage" da 3ª divisão não volta para a liga;
   - o ogol troca nomes (2019: "Selangor 2" é o PKNS e "PJ Rangers" o Petaling Jaya City; 2021 e 2022: "PBAPP FC" é o
     Penang; 2022: "Sarawak FA" é o Sarawak United): `OGOL_CORRIGE`;
   - clubes de Singapura e do Brunei com o país deles (o `CLUBES` do `clubes_mas.py` tem o país; o `paises.csv` tem
     MAS, SGP e BRU); "Johor" é o Johor FA e "Johor FC" o Johor Darul Ta'zim (`clube()`).
7. **Austrália (`aus-1`): pronta em 16/12**, no GitHub (480d940d; teste de carga OK: 49 edições, 6.121 jogos, 55 clubes).
   Escopo na seção 7 (NSL e A-League, 1977 a 2025/26). Recado no fim de `docs/coleta/pedidos-asia.md`. Fontes: RSSSF em
   `tablesa/` (uma página por temporada, com os nomes de 2 e 4 dígitos misturados; 1986, 1989/90 e 1990/91 das tabelas
   finais `aushist.html`, `HIST` no `ler_rsssf.py`), ogol "liga-australiana" (rótulos deslocados: "1976/77" é 1977; a
   edição sai das datas), Wikipédia (lista de campeões com o vice, temporadas e clubes). O que a liga tem de diferente:
   - campeão = vencedor da Grand Final desde 1984 (como na MLS, coleta CONCACAF); o Premier (1º da fase regular) na
     observação; o vice pela Wikipédia quando a RSSSF não dá; até 1983, o 2º da tabela;
   - a fase final em fases próprias (`FASE_FINAL` no `fontes.py`; "First Legs" pega a fase do bloco), ordenadas pela
     data (a semifinal maior vem antes ou depois da menor conforme a época); 1984 e 1985 com duas conferências
     (`CONFERENCIAS`) e a final nacional em ida e volta ("Championship Playoff" com 2 jogos vira "Final"); 2002/03 com o
     "Grupo do título" dos 6 primeiros;
   - a parte estadual da página ("State Leagues") tem "Super League", "Premier League" e "Grand Final" próprios: só o
     título nacional ("National Soccer League", "A-League") volta para a liga;
   - o ogol troca nomes ("Brisbane Roar" na NSL de 1977-1983 é o Brisbane Lions; "Sydney FC" em 1983 é o Sydney City;
     "North Queensland Thunder" em 2009/10 e 2010/11 é o Fury): `OGOL_CORRIGE`;
   - os neozelandeses com o país NZL; homônimos com a cidade (Western United de Melbourne, Carlton de Melbourne,
     Western Suburbs de Sydney: o teste de carga recusa o nome repetido).
8. **Uzbequistão (`uzb-1`): pronto em 16/12**, no GitHub (8f85e2e7; teste de carga OK: 35 edições, 7.813 jogos, 41 clubes).
   Escopo na seção 7 (Oliy Liga e Super Liga, 1992 a 2026). Recado no fim de `docs/coleta/pedidos-asia.md`. Fontes: RSSSF
   em `tableso/` (`oez92.html` a `oez09.html`, `oez2010.html` em diante; de 2022 em diante em UTF-16; lista de trocas de
   nome `oez-names.html` e de fundação `oezfound.html`), ogol "liga-usbequistao" (jogos de 2009 em diante; o de 2008 vem
   com a fase "C"), Wikipédia (temporadas com tabela e matriz, clubes). Modelo: `mas-1`. O que a liga tem de diferente:
   - placar com dois-pontos em 1997 ("Mandante - Visitante  2:3 (autores)") e em 2022 e 2023 ("Neftchi  1:0
     Qo'qon-1912"): o `texto()` passa para o formato comum; "[?]" na data (1995) deixa os jogos sem data;
   - jogos dados: "[awarded]" depois do placar, "X awd Y [awarded 0-3 ...]", "X +:- Y" (2001, sem placar: fica 3-0) e
     "awarded 0-0 loss to Obod" (2017: sem placar, com o vencedor; a tabela conta só o resultado); em 1992, 1994 e 1995
     a tabela da RSSSF conta os jogos dados sem os gols (`AWD_SEM_GOLS`);
   - 2018 em duas fases: "Regular Stage" (fase Liga) e a segunda fase em dois grupos ("Championship Playoff" e
     "Relegation Playoff" com os jogos da primeira fase entre os 6 na tabela; a "Relegation Playoff" de 2018 não é a
     repescagem, `FASE_2018`); a classificação é a das tabelas dos grupos;
   - 1992 com título dividido (Pakhtakor campeão, Neftchi co-campeão, vice vazio; D-07; coluna `co_campeao`);
   - o ogol inverte o mando de 4 jogos (2017 e 2019, `JOGO_CORRIGE`); os autores e o público da RSSSF entram também nos
     jogos do ogol com o mesmo placar; o gol contra vem com o clube entre parênteses ("Nizometdinov(Q) 30 og").
9. **China (`chn-1`): parte 1 (1994 a 2026) no GitHub (eaf5088a); parte 2 (1951 a 1993) no GitHub (b5f8cb16)**
   (teste de carga OK com as duas: 67 edições, 6.944 jogos, 135 clubes). A parte 2 é do `historico.py` (classificação
   pela configuração `CLASSIFICACAO`: as tabelas de colocação de cada ano; tabelas publicadas, todas as do campeonato) e
   do `ler_hist.py` (seção do ano no `chinahist.html` e as páginas `china90` a `china93`; para nas outras competições do
   ano, `OUTRAS`; formatos de tabela de cada época: sem empates de 1981 a 1985, sem gols em 1981, saldo em 1985, pênaltis
   à parte em 1993, meio ponto em 1988, "-." para quem não concorria); identidade antiga em `clubes_chn.ANTIGAS`
   (`NOMES_ANTIGOS` para os sem clube herdeiro). Escopo na seção 7 (opção C, de 1951 a 2026, em duas partes; a parte 2, 1951 a 1993, vem depois, no mesmo
10. **Iraque (`irq-1`): parte 1 no GitHub (fd2311c8, 22/12); parte 2 no GitHub (32fe060c, 22/12)** (teste de carga OK:
   53 edições, 14.216 jogos, 80 clubes). Escopo na seção 7 (opção A, 1974/75 a 2025/26, em duas partes: a 1 com as
   temporadas de tabela única, a 2 com as 11 em fases, `importar.PARTE_2`, montadas pelo `parte2.py`; a de 2000/01 passou
   para a parte 1: a liga é a "Final Stage" de 16 clubes, e a fase de classificação fica fora). Recado no fim de `docs/coleta/pedidos-asia.md`. Fontes: RSSSF em `tablesi/`
   (`iraq75.html` a `iraq09.html`, `iraq2010.html` em diante; `ARQUIVO` no `ler_rsssf.py`, com "2020" na página de
   2019/20), ogol "liga-iraquiana" (2018/19 em diante), Wikipédia (temporadas com tabela e matriz). Modelo: `uzb-1`. O que
   a liga tem de diferente:
   - a tabela de confrontos ("Cross-Table"), lida por coluna (`_cruzada`; "3a0" jogo dado, "2*1" jogo da seleção
     sub-19 em 1993/94; turno único com só a metade de cima) e juntada às rodadas em `fontes.rsssf_jogos` (quatro passos:
     mesmo mando e placar; mando e placar invertidos; mesmo par com outro placar; o resto sem data);
   - a lista das rodadas nem sempre diz o mando: nos pares de dois jogos, o mando pela matriz da Wikipédia (`importar`);
     1991/92 com ida e volta na mesma linha (`JOGO_2`) e duas datas no cabeçalho;
   - a RSSSF é a base quando tem todos os jogos (de 2018/19 a 2024/25 ela fecha a tabela e o ogol não); a matriz da
     Wikipédia dá os jogos de 1979/80, 1989/90 e 2011/12;
   - "-." na tabela para o excluído no meio da temporada (1990/91); a posição repetida sem número (1980/81);
   - Amanat Baghdad = "Nadi Baghdad Al-Riyadhi" (Baghdad SC, 2009-2014); Al-Shabab de Baghdad e Al-Ittihad de Basra (há
     os da Arábia Saudita); Ararat de Erbil (há o de Teerã);
   - parte 2 (`parte2.py`): `FASES` dá, por temporada, as fases na ordem e o trecho da página de cada uma (do título
     "ini" ao "fim", sem as linhas de índice com "|"); o trecho é lido com `ler_rsssf.pagina(tp, trecho)` (sem o corte das
     outras competições; autores sem colchetes na linha de baixo, 2010/11; o empatado sem número depois do "- - -"); o
     grupo de cada jogo é o dos dois clubes nas tabelas finais (as rodadas às vezes misturam os grupos); classificação
     pela fase alcançada (final, 3º lugar, semifinais, depois os grupos da última fase para a primeira), com os números
     das fases de grupos somados; 1988/89: o grupo de Bagdá com vitórias e empates divididos ("8/6 3/0", `DIVIDIDA`) e
     os pênaltis no fim da linha da tabela de confrontos.
   pacote). Recado no fim de `docs/coleta/pedidos-asia.md`. Fontes: ogol "china-super-league" (id 117; o seletor das
   edições só está na página de uma edição, `temporadas_china-super-league.html` é a de 2022; 2002 e 2003 sem jogos;
   1998 e 1999 sem datas; de 2022 em diante a fase única é "1F"), RSSSF em `tablesc/` (`china90.html` a `china09.html`,
   `china2010.html` em diante, até 2025; `chinahist.html` com as tabelas de 1951 a 1989, para a parte 2), Wikipédia
   (lista de campeões desde 1951, temporadas, clubes com a lista de nomes de cada um). Modelo: `uzb-1`. O que a liga tem
   de diferente:
   - os nomes de patrocínio mudam quase todo ano e vários clubes mudaram de cidade: a identidade é pelo código do ogol e
     pelos artigos dos clubes (`clubes_chn.py`, docstring com as linhagens);
   - 2003 sem campeão (título cassado: `campeoes.SEM_CAMPEAO`); 2008: o Wuhan excluído com todos os jogos dados 0-3
     (`AWD_CLUBE`; "[awarded 0-3]" depois do placar de campo na RSSSF);
   - 2020 e 2021 (covid) pela RSSSF, com a "etapa" de cada jogo no `ler_rsssf.py` (Group Stage, Championship Playoff,
     Relegation Playoff): 2020 com mata-mata de ida e volta e disputas de colocação (`FASE_2020`; a classificação sai
     delas, `classificacao_2020`), 2021 com a segunda fase em grupos (`GRUPO_2A`);
   - o ogol troca a ida e a volta de alguns pares: onde a RSSSF e a matriz da Wikipédia dão o mesmo placar, fica o das
     duas, com a data da RSSSF; 2004: "Beijing Hongdeng" no ogol é o Beijing Guoan (`OGOL_CORRIGE`); 2022: mando
     invertido (`JOGO_CORRIGE`);
   - autores dos gols com os lados separados por ";" (2001 a 2010); a tabela de 1994 a 2000 sem o traço nos gols; o
     "[Relegated]" entre colchetes (`obs_bruta`); a Wikipédia com várias "sports table" (a primeira com todos os clubes)
     e o rebaixado por "status_X=R" ou "resultN=REL".

11. **Jordânia (`jor-1`): no GitHub (b7baea5c, 22/12)** (teste de carga OK: 74 edições, 4.016 jogos, 40 clubes).
   Escopo na seção 7 (opção A, 1944 a 2025/26, as 74 edições da lista de campeões da RSSSF). Recado no fim de
   `docs/coleta/pedidos-asia.md`. Fontes: RSSSF em `tablesj/` (as páginas que a `jordchamp.html` liga; o arquivo de cada
   temporada pelo título, em `rsssf/paginas.json`: `jordsupcup89.html` é a de 1988 e `jordcup91.html` a de 1990), ogol
   "liga-jordania" (id 592; jogos em 2008/09 e de 2017/18 em diante), Wikipédia (temporadas: tabela de 1970 em diante,
   matriz em parte; clubes). Modelo: `irq-1` (copiado; `parte2.py` só para 2003/04). O que a liga tem de diferente:
   - autores com os minutos entre parênteses em 1999 ("Saher Hajjawi (13'; 48')", `ler_rsssf.autores`); placares sem o
     hífen em 2003/04 (`SEM_HIFEN`); 2001 com o "League Shield" de pré-temporada antes da liga (`VOLTA_A_LIGA`); 1988 com
     a tabela de confrontos depois da "Relegation Playoff" (`fora_por`); 1986 com uma casa mais larga ("0-11") na
     tabela de confrontos (a linha pelos espaços);
   - o desempate do título ("Championship Playoff", 1972, 1977, 1996/97, 2011/12) na fase "Desempate do título"
     (`fontes.DESEMPATE`, com os pênaltis);
   - edições sem tabela (só o campeão), 1944 com os participantes (`importar.PARTICIPANTES`), 1993/94 só com os dois
     primeiros (`SO_PONTOS`), as tabelas da Wikipédia de 1992/93 a 1994/95 fora (`SEM_WIKI`); a tabela comum dos anos 90
     na Wikipédia (`wiki.tabela_comum`, usada em 1996/97);
   - nomes com a cidade quando já são de clubes de outro país (Al-Faisaly de Amman, Al-Ahli de Amman, Al-Hussein de
     Irbid, Olympic Club de Amman...); Al-Wehdat = Al-Deffatain; Shabab Al-Ordon = Al-Qadisiya (a confirmar).

12. **Vietnã (`vie-1`): parte 1 no GitHub (9a37b7eb, 22/12); parte 2 no GitHub (ec1b1188)** (teste de carga OK: 43 edições, 4.870 jogos, 58 clubes).
   Escopo na seção 7 (opção A, 1980 a 2025/26, as 43 edições da lista de campeões da RSSSF), em duas partes: a 1 com as
   26 de tabela única (1997, 1998, 1999/00 a 2025/26 menos 2020, 2021 e 2023); a 2 com 1980 a 1996, 2020, 2021 e 2023
   (em fases; `importar.PARTE_2_PENDENTE`, `parte2.py` ainda sem as fases). Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes: RSSSF em `tablesv/` (as páginas que a `vietchamp.html` liga; a temporada pelo título, "Vietnam 1999/2000" ->
   "1999/00"), ogol "liga-vietnamita" (id 534; jogos de 2009 em diante; a temporada pelo rótulo do seletor), Wikipédia
   (temporadas: tabela e, de 2011 em diante, a matriz; clubes). Modelo: `jor-1` (copiado). O que a liga tem de diferente:
   - nomes com os acentos do vietnamita (letra pelo `[^\W\d_]` no `ler_rsssf`), páginas em UTF-8, UTF-16 e latin-1 com
     entidades; o índice das competições no começo das páginas de 2010 em diante; "–" nos placares de 2004 e 2005;
   - o patrocinador muda o nome quase todo ano: a chave tira os acentos e o "CLB.", e os nomes ambíguos ("Hà Nội",
     "Thành phố HCM", "Khánh Hòa", "Ninh Bình", "Công An (Hà Nội)") dependem da temporada (`clubes_vie._pela_temporada`);
     as regras conferidas casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia pelos números;
   - jogos anulados de quem desistiu ("[annulled]" em 2013 e 2014; `fontes.ANULADOS` em 1999/00, o Vĩnh Long); 1997 e
     1998 com a tabela da Wikipédia (`importar.TABELA_WIKI`, fonte VFF); 1998 sem jogos da liga na página
     (`SEM_JOGOS_RSSSF`).
   - parte 2 (43 edições no total, 4.870 jogos, 58 clubes): 2021 (abandonada) como tabela única; 1980 a 1985 pelo
     `parte2.FASES` (grupos com ida e volta na mesma linha, "Rounds 1 and 6"; empates decididos nos pênaltis com os
     pontos da vitória, `pen` "sem_gol"/"com_gol"; a classificação pela "Aggregate Table" da RSSSF,
     `classificacao_agregada`); 2020 e 2023 pelo `parte2.edicao_acumulada` (segunda fase com os pontos da primeira);
     1986 a 1996 pelo `wiki_fases.py` (seções do artigo da Wikipédia: sports table "WDL"/"WL"/"WL PK", tabela comum ou
     lista, footballbox; 1986 com os 5 jogos do Cảng Sài Gòn da RSSSF); o vice de 1991 pela Wikipédia
     (`explicacoes.VICE`).

13. **Singapura (`sgp-1`): no GitHub (74075eda, 23/12)** (teste de carga OK: 51 edições, 4.197 jogos, 39 clubes novos).
   Escopo na seção 7: opção A, de 1975 a 2025/26, as 51 edições da contagem "since 1975" da RSSSF.
   - O que entra: a NFL Division One (1975 a 1987), a FAS Premier League (1988 a 1995) e a S.League/SPL (1996 a 2025/26).
   - 1995: o campeão é o Geylang International, decisão do Guilherme de 23/12.
   - Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tabless/`: as páginas que a `singchamp.html` liga; o arquivo de cada temporada pelo título, em `rsssf/paginas.json` (`sing2025.html` é a 2024/25).
   - ogol "liga-singapura" (id 516): jogos de 2008 em diante; o seletor só aparece na página da edição 2026/27 (219749).
   - Wikipédia: os artigos da liga, as temporadas desde 1996 e os clubes.
   Modelo: `vie-1` (copiado). O `parte2.py` tem duas funções: `edicao_series` (1996) e `edicao_acumulada` (2013 e 2014).
   O que a liga tem de diferente:
   - por período:
     - só o campeão: 1975 a 1978, 1980, 1981, 1987 (`SO_CAMPEAO`, as tabelas parciais da RSSSF fora), 1988 e 1990;
     - vice pela Wikipédia (`explicacoes.VICE`): 1975 a 1981;
     - só tabela: 1979, 1982 a 1986, 1989, 1991, 1992 e 1994 (1994 com os 18 jogos do Perth);
     - só a ordem dos primeiros: 1993 e 1995 (`SO_ORDEM`);
     - 2011 com os jogos do ogol (a RSSSF só tem a tabela);
   - formatos:
     - 1996 em duas séries (Tiger Beer e Pioneer) e final; do 3º em diante, a soma das séries;
     - 2013 e 2014: fase regular e grupos do título e do rebaixamento com os pontos acumulados;
     - 2003 com o empate decidido nos pênaltis ("2/3" na tabela, "[3-2 on penalties]" nos jogos); o ponto a mais fica em `ajuste_pontos`;
   - datas: 2024/25 começou em maio (`ler_rsssf.JANELA` e `virou`);
   - jogos especiais:
     - o DPMM foi anulado em 2009 e em 2020;
     - 2020: jogo dado que a RSSSF não marca (`AWD` com `data`, `TABELA_CORRIGE` na classificação);
     - punições com o motivo em `PUNICAO`;
   - nomes: o nome do jogo pode ter parênteses ("Albirex Niigata (S)"): o `JOGO` não corta mais no "(";
   - identidade (`clubes_sgp.py`; regra D-29 a pelos artigos dos clubes):
     - Warriors = SAF = SAFSA;
     - Lion City Sailors = Home United = Police SA (a confirmar);
     - Tanjong Pagar United = Tiong Bahru;
     - Balestier Khalsa = Balestier Central/United;
     - Hougang United = Sengkang/Marine Castle;
     - Gombak United = Redhill Rangers;
     - Singapore Lions de 1995 = Singapore FA (o do banco);
   - países dos convidados: Albirex (S) JPN, Étoile FRA, Super Reds KOR, os chineses CHN, DPMM BRU, Harimau Muda MAS, Perth e Darwin AUS.

14. **Indonésia (`idn-1`): no GitHub (8ce1db61, 23/12)** (teste de carga OK: 43 edições, 8.893 jogos, 102 clubes).
   Escopo na seção 7 (opção A, de 1979/80 a 2025/26, as 43 edições da lista de campeões da RSSSF, `indochamp.html`): Galatama (13), Liga Indonesia (13), ISL (7), TSC 2016 (não oficial, `oficial` = "não", como a D-53 B do Japão), Liga 1/Super League (9). 1997/98, 2015 e 2020 entram sem campeão, com a tabela da parada; fora a Perserikatan, a LPI e 2026/27. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesi/`: a página de cada temporada em `edicoes.ARQUIVO`; "1980/82" é `indo82`, "1990" é `indo90` (título "1989/90"), "1990/92" é `indo92` (título "1991/92");
   - ogol "liga-indonesia" (id 629): jogos em 2008/09, 2009/10 e de 2017 em diante; o rótulo "2019/20" é a 2020 (`fontes.OGOL_ROTULO`);
   - Wikipédia: temporadas com as tabelas dos grupos e, em 1979/80, 2004 e de 2008/09 em diante, a matriz; os artigos dos clubes em `wikipedia/clubes/`, também em indonésio, com o "#ALIH" seguido.
   Modelo: `vie-1` (copiado; sem `wiki_fases.py`, porque a RSSSF tem todas as fases). O que a liga tem de diferente:
   - o trecho da liga em cada página: `edicoes.TRECHO` nas de tabela única; `parte2.FASES` nas 15 em fases, com regex de começo e fim e o grupo pelo título ("Wilayah Barat" -> "Grupo Oeste", "Group K (in Gresik)");
   - os formatos de data e de jogo viram o formato comum em `ler_rsssf._formatos`: "12-10-1980: A 0-3 B", "24-9-1996, A-B 5-1", "11/11/1990", " 1-11-98", "A vs B 1-0" (1994/95), sempre com `[ \t]` para não passar da linha; o ano pela `edicoes.JANELA` (mês do começo e, em 1979/80 e 2007, o último mês do ano de fim depois da virada);
   - a tabela de confrontos sem a linha dos códigos (1998/99, `_cruzada_sem_cab`), que completa as rodadas e vale sobre a lista (`fontes.CRUZADA_PRIMEIRO`); o visitante com a cidade ("Persiba (Bantul)", 2014); a nota no meio do nome da tabela ("Pupuk Kaltim [PKT]"); o "4(0)" dos empates fora de 1986/87 (`PONTOS_VITORIA`);
   - identidade com muitas mudanças de cidade e vendas de franquia (`clubes_idn.py`, critério na docstring): o "Persebaya" da ISL de 2014 e 2015 é o Bhayangkara; o ogol chama o Putra Samarinda de 2009/10 de "Bali United" e o PS TNI de 2017 de "Persiram" (`_pela_temporada`);
   - o artilheiro publicado pela RSSSF (`explicacoes.ARTILHEIRO_RSSSF`); as tabelas dos grupos conferidas com as da Wikipédia (`wiki.tabelas`).

15. **Camboja (`cam-1`): no GitHub (dff27728, 23/12)** (teste de carga OK: 41 edições, 2.219 jogos, 53 clubes).
   Escopo na seção 7 (opção A, 1982 a 2025/26, as 41 edições da contagem de títulos da RSSSF; 1982 a 1999 e 2002 só com
   o campeão; fora 1965, 2001, 2003, 2004 e 2026/27). Recado no fim de `docs/coleta/pedidos-asia.md`. Fontes: RSSSF em
   `tablesc/` (as páginas que a `cambodchamp.html` liga; a temporada pelo título, `cambod2024.html` é a de 2023/24),
   ogol "liga-camboja" (id 1814; jogos de 2010 em diante; "2023" = 2023/24 e "2025" = 2024/25, `fontes.OGOL_ROTULO`;
   cache em `data/cache/ogol-cam-1/`), Wikipédia (temporadas: tabela e, de 2016 em diante, a matriz; clubes). Modelo:
   `vie-1` (copiado; `parte2.py` refeito para os playoffs). O que a liga tem de diferente:
   - três formatos: tabela única (`importar.edicao`: 2007, 2008, 2011, 2014, 2016, 2018, 2019); primeira fase e playoff
     dos 4 primeiros (`parte2.FASES`: 2000, 2005, 2006, 2009, 2010, 2012, 2013, 2015 em ida e volta, 2017 em escada com a
     "Primeira rodada do mata-mata"); fase regular e grupos com os pontos acumulados (`parte2.ACUMULADAS`: 2020, 2021,
     2024/25, 2025/26; 2022 e 2023/24 só com o Top-4 e o resto pela fase regular, em três turnos);
   - 2005 a 2008 parciais: `parte2.MANUAL` (2005 o topo da tabela; 2007 só jogos, saldo e pontos), `ORDEM`/`SO_ORDEM`
     (2006: a tabela da 4ª rodada e a "Top Final Table", a classificação sem números); 2008 com placares sem o hífen
     (`SEM_HIFEN`) e o saldo real na observação; datas em faixa ("[Jul 9-12]") sem a data (`ler_rsssf.FAIXA`); autores
     sem minuto ("Khim Borey (2)", "Chan Rithy 1-1": `ler_rsssf._sem_minuto`); o minuto da prorrogação fica como está;
   - ogol: o mando trocado conta à parte (`importar.conferir`; 2014: 6 jogos com o mando do ogol onde a RSSSF repete o
     mandante); o Wat Phnom de 2010 com o nome do Chhlam Sakmut (`OGOL_CORRIGE`); 2011 e a primeira fase de 2012 só pelo
     ogol (a RSSSF tem só a tabela);
   - identidade (D-29 a, motivos no `clubes_cam.py`): Royal Cambodian Armed Forces = Ministry of Defense (1985, 1986, 1993;
     a RSSSF conta à parte) = National Defense Ministry = Tiffy Army; MOI Kompong Dewa = Nokorbal Cheat (2000) = National
     Police Commissary = Ministry of Interior FA; Phnom Penh Crown = Samart/Hello/PP United/PP Empire; Angkor Tiger =
     TriAsia = Cambodian Tiger; "Military Police de Phnom Penh" (o nome já é de Uganda); Kampong Cham (2019) = campeão de
     1988 (a confirmar).

16. **Omã (`oma-1`): no GitHub (dcf013f3, 23/12)** (teste de carga OK: 51 edições, 4.087 jogos, 40 clubes).
   Escopo na seção 7 (opção A, de 1975/76 a 2025/26, as 51 edições da lista de campeões da RSSSF; 2020/21 sem campeão, abandonada; a diferença com a Wikipédia e o ogol, que não têm 1975/76 e dão um título a menos ao Fanja, fica na observação; 2026/27 fora). Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes: RSSSF em `tableso/` (a temporada pelo título, "Oman 1999/2000" -> "1999/00"; o link de 2025/26 da `omanchamp.html` é `oman2065.html`, erro de digitação, e o `baixar_rsssf.py` troca por `oman2026.html`); ogol "liga-oma" (id 3360; jogos de 2016/17 em diante; a temporada pelo rótulo do seletor); Wikipédia (temporadas: tabela e, de 2003/04 a 2016/17 e em 2024/25, a matriz; clubes); Sportytrader e Sportradar em dois jogos de 2025/26. Modelo: `jor-1` (copiado), com o `parte2.py` simplificado só para 1985/86.
   O que a liga tem de diferente:
   - as páginas de 2009/10 em diante começam pelo índice das competições (o corte só vale depois de ver a liga; nas anteriores, o primeiro título de copa já corta); a mesma página traz a Sultan Qaboos Cup, a Prime Cup, a Professional Cup e a 1ª divisão (2º nível); 2019/20 parou pela covid e voltou em outubro de 2020 (`ler_rsssf.PAUSA`: as datas depois da nota ficam no 2º ano); jogo dado com o motivo continuado na coluna da direita da linha de baixo ("[Feb 20]   suspended player]" não vira título);
   - edições sem tabela inteira: 1975/76 só com a decisão Fanja 4-0 Rowi (`explicacoes.EXTRAS`, fase "Final"); 1983/84 só a ordem (`importar.ORDEM`); 1994/95 e 2001/02 só os primeiros (`SO_PONTOS`; 2001/02 conferida com a tabela da 11ª rodada, `PARCIAL`); o desempate do título de 1994/95 com a data do ogol (fase "F"); 1985/86 em fases (`parte2.py`, só tabelas); desempates do título (1994/95, 2011/12, 2012/13) e do 2º lugar (1998/99) como fases próprias;
   - jogos de 2010/11 e 2011/12 pela matriz da Wikipédia (sem data); de 2025/26 pelo ogol, que tem mandos e placares invertidos: `JOGO_CORRIGE` com fonte externa, e o par com o mesmo mando nos dois jogos virado quando fecha a tabela da RSSSF; o ogol de 2018/19 é incompleto e errado (fica a RSSSF); o ogol chama o Al-Seeb de "Al-Shabab Seeb" em 2019/20, 2021/22 e 2022/23 e o Muscat de "Al-Ahli Muscat" em 2019/20 (`OGOL_CORRIGE`);
   - o mando dos pares que a lista da RSSSF dá com o mesmo clube na frente vem da matriz da Wikipédia ou do ogol, com os autores no lado certo (`virado`); onde não há outra fonte (1998/99 a 2002/03), fica a lista e a nota na edição;
   - identidade: Salalah = Al-Hilal (a nota da RSSSF de 2010/11 está errada; o Al-Ittihad de Salalah é outro clube); Muscat = Rowi, Ahli Sidab = Al-Ahli e Nizwa = Nazwa (fusões, a confirmar); Al-Nahda de Buraimi e Buraimi separados; nomes com a cidade (Al-Nasr de Salalah, Al-Oruba de Sur, Al-Shabab de Barka...).

17. **Kuwait (`kuw-1`): no GitHub (e033d545, 23/12)** (teste de carga OK: 64 edições, 3.885 jogos, 19 clubes).
   Escopo na seção 7: opção A, de 1961/62 a 2025/26, as 64 edições da lista de campeões da RSSSF. 1990/91 não houve (Guerra do Golfo). De 1961/62 a 1982/83 só a tabela e os desempates do título. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesk/`: as páginas que a `kuwchamp.html` liga, com a temporada pelo título ("Kuwait 2001" é a de 2000/01). 1961/62 a 1978/79 em duas páginas por década (`kuw60s`, `kuw70s`), que o `ler_rsssf.texto` corta pela linha da temporada.
   - ogol "liga-do-kuwait" (id 593): jogos de 2004/05 em diante, com a temporada pelo rótulo do seletor.
   - Wikipédia: temporadas, com tabela de 1961/62 a 1973/74 e de 1983/84 em diante e matriz em 2012/13, 2024/25 e 2025/26; e os clubes.
   Modelo: `vie-1` (copiado). O que a liga tem de diferente:
   - Cortes da liga: a página traz as copas (Emir, Crown Prince, Federation, Super, Kharafi), a repescagem e a "Division 1" (`FORA_DA_LIGA`). 2002/03 foi jogada toda em 2003 (`ANO_FIXO`). Placares sem hífen em 2003/04 e 2004/05 (`SEM_HIFEN`). Autores com os minutos entre parênteses em 1999/2000 e o separador ")- ".
   - Jogos dados: um 0-3 dado aos dois clubes em 2015/16 (`ambos`, a tabela conta a derrota para os dois). O jogo dado da RSSSF só vale sobre o jogo do ogol casado pela data: o código herdado trocava o jogo errado do mesmo par.
   - Mando repetido (os dois jogos do par com o mesmo mando na lista): `importar.mando_repetido` troca o mando pelo ogol no mesmo dia, ou pela matriz da Wikipédia (13 jogos). Os lados dos autores trocam junto (`lados_trocados`).
   - Temporadas em fases (`parte2.FASES`):
     - 1991/92 e 1993/94: grupos só com a tabela e o mata-mata; em 1991/92 também a repescagem interna.
     - 1995/96: o hexagonal com bônus. A RSSSF só tem as rodadas 7 a 10, no formato "Kazma 2 (B Hajji, C Branco) Kheetan 0" (`_jogos_1996`).
     - 1996/97 e 2003/04: semifinais de ida e volta, com gols fora de casa. Em 2003/04 também o "Silver 4" (disputas do 5º e do 7º lugar).
     - 1998/99: três grupos com bônus e quartas.
     - 1999/2000: "Premier League" e "First Division" como dois grupos da segunda fase. A 14ª rodada repete a 7ª (`RODADA_REPETIDA`, fica com nota).
     - 2004/05: "Golden 4" e "Silver 4".
     - 2020/21: a "First League" fica fora, porque é a 2ª divisão.
   - 2022/23 a 2025/26: `parte2.edicao_acumulada`, com o grupo do título e o do rebaixamento de pontos acumulados. 2025/26 com os jogos do ogol (a RSSSF só tem as tabelas).
   - Nomes com a cidade nos nomes árabes comuns: Al-Arabi e Al-Qadsia de Kuwait City, Al-Nasr de Jleeb Al-Shuyoukh, Al-Shabab de Ahmadi, Al-Yarmouk de Mishref, Al-Tadamon de Farwaniya, Al-Sahel de Abu Halifa. Os times de escola e da polícia de 1961/62 a 1963/64 são clubes à parte. O Al-Tadamon de depois da falência de 2015/16 é o mesmo clube (a confirmar).

18. **Bahrein (`bhr-1`): no GitHub (12ddd33d, 23/12)** (teste de carga OK: 70 edições, 2.816 jogos, 25 clubes).
   Escopo na seção 7: opção A, de 1956/57 a 2025/26, as 70 edições da lista de campeões da RSSSF, "Number of Titles (70, since 1957)". Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes: RSSSF em `tablesb/` (as 34 páginas que a `bahchamp.html` liga; a temporada sai do título, e os títulos de um ano só são o ano final: "Bahrain 2004" é a 2003/04, "Bahrain 2002" é a 2001/02), ogol "liga-barenita" (id 821; jogos em 2009/10, 2012/13, 2013/14 e de 2015/16 em diante; cache em `data/cache/ogol-bhr-1/`), Wikipédia em inglês (temporadas: tabela de 1983/84 em diante e matriz em 2009/10, 2011/12, 2019/20 e de 2022/23 em diante; clubes) e em árabe (clubes, `wikipedia/clubes_ar/`). Modelo: `vie-1` (copiado; sem o `wiki_fases.py`). O que a liga tem de diferente:
   - 36 edições só com o campeão: 1956/57 a 1982/83, 1985/86 a 1987/88, 1989/90 a 1993/94 e 1996/97;
   - edições só com a tabela:
     - 1983/84 só com jogos e pontos (`importar.SO_PONTOS`; o único jogo da página é a final da copa, `SEM_JOGOS_RSSSF`);
     - 1988/89 só com a tabela do meio do turno (`MEIO_TURNO`: vai para tabelas_publicadas, e a classificação final tem só o campeão);
     - 1984/85, 1997/98 e 2010/11 (os que desistiram em 2010/11 saem da tabela, e os jogos deles foram anulados);
     - 1994/95, com 6 resultados soltos;
   - em fases pelo `parte2.py`:
     - 1995/96, só o quadrangular final;
     - 1999/00: 1ª fase em 2 grupos, 2ª fase em 2 grupos, grupo do rebaixamento, semifinais de ida e volta, 3º lugar e final. Na ordem das fases o grupo do rebaixamento vem antes do mata-mata (`"do_inicio"`), e na classificação fica entre a 2ª fase e a 1ª (`"ordem_clf"`). O abandonado East Riffa 0-2 Muharraq foi mantido (`CONSERTA_TEXTO`);
   - datas:
     - 1998/99 com só o intervalo de dias da rodada ("Round 2 [Dec 2-4]"): o jogo fica sem data e com o intervalo na observação (`ler_rsssf`, "intervalo");
     - 2019/20 parada pela covid e retomada de agosto a outubro de 2020 (`explicacoes.RETOMADA`);
     - 2025/26 pelo ogol, com um jogo copiado de outra rodada (`JOGO_CORRIGE`);
   - 2000/01 só com o 1º turno; 2011/12 pela matriz da Wikipédia (86 de 90, sem data);
   - mando: a lista da RSSSF às vezes põe o mesmo clube na frente nos dois jogos do par (quase todo jogo é no Estádio Nacional). Onde a matriz da Wikipédia tem os dois jogos, o mando sai dela;
   - autores sem o minuto em 2003/04 ("Salim Khalifa (2)", `importar._sem_minuto`);
   - identidade (`clubes_bhr.py`):
     - Al-Riffa = West Riffa;
     - Bahrain Club = Bahrain (+ Al-Khaleej);
     - Al-Hidd = Al-Sahel (fusão de 2002, renomeada Al-Hadd em 2006/07);
     - Al-Najma = Al-Hilal = Al-Wehda = Al-Arabi, o campeão de 1974/75, pela linhagem do artigo em árabe (a confirmar);
     - nomes com a cidade (Al-Ahli de Manama, Al-Ittifaq de Maqaba, Al-Tadamun de Buri...) ou com o país quando ela não é conhecida (Al-Nasr (Bahrein), Al-Khaleej (Bahrein)).

19. **Turcomenistão (`tkm-1`): no GitHub (71005a9e, 23/12)** (teste de carga OK: 34 edições, 3.740 jogos, 33 clubes). Escopo na seção 7: opção A, de 1992 a 2026, as 34 edições da Ýokary Liga desde a independência, pela lista de campeões da RSSSF (`turkmchamp.html`). Fica de fora o campeonato da RSS Turcomena (1937/38 a 1991). Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablest/` (as páginas que a `turkmchamp.html` liga; a temporada sai do título da página, em `rsssf/paginas.json`; `turkm98.html` é a de 1997/98 e `turkm99.html` a de 1998/99; as de 2025 e 2026 em UTF-16);
   - ogol "liga-turcomenistao" (id 1962; jogos de 2012 em diante, menos 2016; dois ids para 2015, e o certo é o 93172; os rótulos "1998" e "1999" são 1997/98 e 1998/99, em `baixar_ogol.ROTULO`);
   - Wikipédia (temporadas com a tabela e, em 2009 a 2011, 2013 a 2015 e de 2019 em diante, a matriz; não existe o artigo de 2022; os artigos dos clubes).
   Modelo: `vie-1` (copiado; `parte2.py` reescrito só para 1993 e 1997/98). O que a liga tem de diferente:
   - tabela de confrontos de 1992 a 1994 ("Crosstable", com a linha dos códigos "KOP NEB ..." e "XXX" na diagonal; `ler_rsssf._cruzada`), com os W.O. "+:-" e "-:+" sem placar e com o vencedor (a tabela conta a vitória e não conta gols);
   - jogos com o traço entre os clubes e o placar no fim ("Bezmeyin - Nissa 0:2", de 1996 a 1998/99; `JOGO_TRACO`); autores entre parênteses com apóstrofo em 1997/98, que ficam no `gols_texto`;
   - autores na mesma linha do jogo e partidos em várias linhas (2002, 2003); sem o minuto, "A.Meredov-2" vale dois gols; de 2025 em diante, ";" separa os autores de cada lado e " - " separa os lados; o estádio depois do último minuto;
   - de 2012 em diante, "awarded 0-0 win to X": o jogo dado fica sem placar, com o vencedor (`_nota_awd`); a derrota dada aos dois em 2011 fica sem placar (`derrota_dupla`);
   - 2003: os 18 jogos do 3º e do 4º turnos dados 0-3 contra o Garagum suspenso, que a página não lista (`explicacoes.DADOS_SEM_LISTA`; com eles a tabela fecha);
   - 2011 sem jogos na RSSSF e no ogol: vêm das duas matrizes da Wikipédia (`wiki.resultados_lista`, com as casas de W.O. em link, "[[Lebap credited with a forfeit|3–0]]");
   - ligas de 4 turnos: o placar dado da RSSSF vai para o jogo do ogol casado pela data, e não para o primeiro jogo do mesmo mando (o importar copiado errava 2003, 2005 e 2007);
   - identidade por troca de nome com a RSSSF e o código do ogol (`clubes_tkm.py`): Nebitçi = FC Balkan (2010 a 2018); Lebap = Jeýhun = Garagum = Bagtyýarlyk; Turan Daşoguz = FK Daşoguz; HTTU = Ýedigen; o "Balkan" depende da temporada (1993: o Arlan Nebit-Dag; 1997/98: um clube à parte).

20. **Hong Kong (`hkg-1`): no GitHub (56a20e18, 23/12)** (teste de carga OK: 115 edições, 2.707 jogos, 122 clubes novos).

**Escopo** (seção 7): opção A, de 1908/09 a 2025/26, as 115 edições da lista de campeões da RSSSF (`hkchamp.html`) e da Wikipédia. Entram a First Division (até 2013/14) e a Premier League (2014/15 em diante).
- Os anos de antes da guerra entram como oficiais, com a nota da RSSSF.
- 1941/42 e 2021/22 ficam sem campeão.
- Fica de fora a guerra (1942 a 1945).
- O recado está no fim de `docs/coleta/pedidos-asia.md`.

**Fontes:**
- RSSSF em `tablesh/`: as 98 páginas que a lista liga, com a temporada pelo título, em `rsssf/paginas.json`.
- ogol "premier-league-hong-kong" (id 535): jogos de 2008/09 em diante, menos 2010/11; cache em `data/cache/ogol-hkg-1/`.
- Wikipédia:
  - os artigos das temporadas, com a tabela, a matriz de 2008/09 em diante e as caixas de jogo "football box";
  - as caixas trazem autores, estádio e público, de 2004/05 em diante, em parte (`wiki.caixas`);
  - os artigos dos clubes estão em `wikipedia/clubes/`.

**Modelo:** `bhr-1` (copiado). O `parte2.py` foi refeito a partir do `sgp-1`, com `edicao_fases` e `edicao_acumulada`.

**O que a liga tem de diferente:**
- Por período:
  - só o campeão em 17 edições, e 1941/42 sem dados;
  - só a tabela até 1994/95, com estes casos:
    - 1921/22 só com os dois primeiros (`PARCIAL`);
    - 1926/27 pela tabela da Wikipédia;
    - 1925/26 com a linha do RGA sem os números (`explicacoes.LINHAS_EXTRA`);
    - desempates do título em 1921/22, 1928/29 (com o "Replay") e 1933/34 (`fontes.DESEMPATES`).
- Tabelas de confrontos:
  - 1963/64 sem data;
  - de 1995/96 a 1999/2000 com a data em cada célula ("1-3 (30/10)", colunas separadas por tabulação; `ler_rsssf._cruzada_datas`).
  - Em 1995/96 a mesma tabela tem as duas fases: a metade de cima é a 1ª (`"divide"`).
- 1987/88 e 1988/89: o empate decidido nos pênaltis aparece como "19 5/2 1" (`EMPATES_PEN`). Os 7 empates ficam na tabela e o ponto a mais vai para `ajuste_pontos`.
- Em fases:
  - 1995/96 a 2000/01 (`parte2.FASES`): duas fases, ou 1ª fase mais os grupos do título e do rebaixamento com a metade dos pontos (e dos gols). O campeão é o da Grand Final. Os pontos com meio ponto ("26,5") ficam sem o número em tabelas_publicadas.
  - 2020/21 e 2025/26 (`ACUMULADAS`): fase regular e grupos com os pontos acumulados.
- Anulados:
  - 2009/10: o Tuen Mun Progoal (`fontes.ANULADOS`);
  - 2013/14 e 2019/20: os jogos marcados "[annulled]";
  - em 2019/20 ficam os 6 clubes oficiais, e a retomada de setembro de 2020 está em `explicacoes.RETOMADA`.
  - 2003/04: uma derrota dada aos dois clubes ("loss to both", `ambos`).
- Correções com prova (`CONSERTA_TEXTO`): três placares virados que fecham a tabela da RSSSF (1997/98, 1999/00, 2000/01).
- Notas:
  - o vice de 1993/94 sai da tabela (`VICE`);
  - a lista da Wikipédia diverge em 5 anos (`LISTA_WIKI`);
  - o 2011/12 do ogol foi conferido com as caixas da Wikipédia.
- Identidade (`clubes_hkg.py`):
  - Sun Hei = Michelotti/Voicelink/Golden;
  - Double Flower = Instant-Dict;
  - Rangers (de 1958) ≠ Fourway Rangers ≠ Metro Gallery (Yokohama FC HK, pela compra da vaga);
  - três times chineses "Xiangxue Pharmaceutical";
  - os times de clubes da China continental com país CHN;
  - nomes genéricos com "(Hong Kong)".

21. **Líbano (`lib-1`): no GitHub (fb443c91, 23/12)** (teste de carga OK: 66 edições, 5.115 jogos, 43 clubes). Escopo na seção 7: opção A, de 1933/34 a 2025/26. São as 64 edições com campeão da lista da RSSSF (`lebchamp.html`, "Number of Wins (64)"), mais 2000/01 (anulada) e 2019/20 (cancelada), sem campeão. Os títulos com [*] da AUB e do Nejmeh ficam oficiais, com a observação. Ficam de fora os anos sem campeonato, as copas e a 2026/27. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesl/`: as 40 páginas que a `lebchamp.html` liga, com a temporada pelo título ("Lebanon 1934" é a 1933/34);
   - ogol "liga-libano" (id 826): jogos em 2009/10, 2015/16 e de 2017/18 em diante; cache em `data/cache/ogol-lib-1/`;
   - Wikipédia: tabelas de 1974/75 e de 1987/88 em diante; matriz em 2009/10 a 2011/12 e 2020/21; os artigos dos clubes.
   Modelo: `bhr-1` (copiado), com o `parte2.py` refeito (FASES do Bahrein, `edicao_acumulada` do Kuwait e uma `edicao_metade` nova).
   O que a liga tem de diferente:
   - por período:
     - 1933/34 só com a final (Edmond Rubeiz Cup, `SO_FINAL`);
     - 1934/35 a 1972/73 só com o campeão; 1962/63 só com jogos e pontos (`SO_PONTOS`);
     - 1974/75 só com a tabela "reported", que não fecha;
     - 2010/11 e 2011/12 com a matriz da Wikipédia, sem data;
     - 2025/26 com o ogol na fase regular (116 de 121 jogos) e a segunda fase só com as tabelas;
   - formatos da página:
     - 1997/98 em "dd/mm A v B 2-0" (convertido no `ler_rsssf.texto`);
     - 2003/04 e 2004/05 com o placar sem hífen (`SEM_HIFEN`);
     - 1987/88 e 1989/90 jogadas num ano só (`ANO_FIXO`);
     - 2000/01 lida a partir da "Revoked Final Table" (`INICIO`), com os 6 jogos manipulados como derrota por 0-2 dada aos dois ("ambos");
     - "[not played]" e "[played later]" sem data (`SEM_DATA`);
   - fases:
     - 1991/92: grupos, final, 3º lugar e repescagem, em ida e volta (`parte2.FASES`, com `do_inicio`);
     - 1992/93: desempate do rebaixamento em fase própria;
     - 2002/03, 2020/21 e 2021/22: segunda fase com os pontos inteiros (`ACUMULADAS`);
     - 2022/23 a 2025/26: segunda fase com metade dos pontos (`METADE`). A tabela do grupo só com os jogos do grupo em 2022/23 e 2023/24, e somando as duas fases em 2024/25 e 2025/26 (`TOTAIS`). Na classificação, os números da temporada inteira, os pontos oficiais e a diferença em `ajuste_pontos`;
   - correções:
     - 13 em `CONSERTA_TEXTO` (colchetes sem fechar, datas, linhas de tabela, abandonos com o resultado mantido);
     - 4 do ogol de 2025/26 em `JOGO_CORRIGE` (dois mandos, um placar e uma data);
     - o jogo dado da RSSSF só vai para o jogo do ogol casado pela data: o código herdado trocava o outro jogo do par;
   - artilheiro: o da RSSSF (`ARTILHEIRO_RSSSF`, 15 temporadas);
   - identidade (`clubes_lib.py`): Olympic Beirut = Al-Majd ≠ Tripoli SC (vaga vendida em 2005); Salam Zgharta ≠ Salam Achrafieh; Sagesse = Al-Hikma; Shabab Baalbek = Nabi Sheet = Bekaa; Shabab Al-Bourj = Al-Irshad (a confirmar); nomes com a cidade (Al-Ansar de Beirute, Al-Tadamon de Tiro, Homenetmen de Beirute...);
   - código do país: LBN (o da FIFA, como o banco usa).

22. **Índia (`ind-1`): no GitHub (8eea412c, 23/12)** (teste de carga OK: 38 edições, 4.295 jogos, 56 clubes novos).
   Escopo na seção 7: opção A, 38 edições. Entram a NFL (1996/97 a 2006/07, 11), a I-League (2007/08 a 2021/22, 15) e a ISL (2014 a 2025/26, 12; a de 2014, 2015 e 2016 não oficial). De 2017/18 a 2021/22 cada liga é uma edição da temporada, com o nome da liga no rótulo ("2017/18 I-League" e "2017/18 ISL"), como o bra-sp-1 em 1913 a 1916. Fora: antes de 1996/97, a I-League desde 2022/23 (2ª divisão), as copas, o Santosh e 2026/27. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesi/`: uma página por temporada (`india97` a `india09`, `india2010` a `india2026`; a ISL de 2014 está na `india2015`), lida por âncora: `nfl1`, `nflreg`, `nflch`/`champ`, `nflrel`/`releg`, `circreg`, `circpo` e `circus`;
   - ogol: "i-league" (id 643) e "liga-indiana" (id 2732), as 38 edições, com o cache em `data/cache/ogol-ind-1/`;
   - Wikipédia en: temporadas com as tabelas e a matriz de resultados, os artigos dos clubes e a lista de campeões.
   Modelo: `idn-1`, reescrito. As fases de cada edição estão em `edicoes.py` (âncora, cabeçalho de começo e de fim); `parte2.py` só monta a classificação das edições em fases.
   O que a liga tem de diferente:
   - campeão (`campeoes.py`): o da lista da RSSSF, com a regra da ISL de cada época: o vencedor do playoff até 2022/23 (ATK Mohun Bagan), o do Shield em 2023/24 e 2024/25 (Mohun Bagan; a RSSSF dá o Mumbai City em 2023/24) e o 1º da tabela em 2025/26. O vice é o derrotado da final; a classificação é a fase de liga, com o campeão e o vice em cima, como no aus-1;
   - formatos:
     - NFL 1996/97: grupos em turno único e a segunda fase com 8;
     - NFL 1998/99: grupos e a Super League em campo neutro;
     - nas duas, a classificação soma as fases;
     - I-League 2020/21 e 2021/22: os grupos do título e do rebaixamento, com os pontos acumulados (`acumulada`);
     - ISL: Liga, Eliminatória (desde 2022/23), Semifinais em ida e volta e Final, com prorrogação e pênaltis pelo "[aet, 2-4 pen]";
   - leitor (`ler_rsssf.py`):
     - datas "[Jan 5]", "Jan 25", "Round 12 [Mar 5]" e "12-Dec-01: A 1-3 B";
     - o local no fim, colado no visitante, de 2006/07 em diante;
     - os dias da rodada sem data ("[Dec 17,18,19]");
     - autores com o minuto antes ou depois do nome, marcas de clube ("J: ...; M: ...", "MB: ... CB: ...", trocadas quando a marca é do visitante), "54p", "own goal (X)" e "90+";
     - 3.083 gols com autor, de 1997/98 a 2008/09;
   - sem jogos na RSSSF: 2010/11 e 2011/12 pelo ogol; 2025/26 pelo ogol, filtrado pela data para tirar os jogos de 2026/27, mais 1 jogo da matriz da Wikipédia;
   - casos especiais (`explicacoes.py`):
     - 1996/97: Salgaocar x Air India dado como derrota aos dois, sem placar (DERROTA_DUPLA);
     - 1997/98: a tabela do Mohun Bagan corrigida (CONSERTA_TEXTO);
     - 2012/13: East Bengal 3-0 Mohun Bagan dado, e o Mohun Bagan com -12 pontos;
     - 2015: o mando de ATK x FC Goa (JOGO_CORRIGE);
     - 2018/19 I-League: 1 ponto dado ao Real Kashmir e ao Punjab FC pelo jogo não disputado (PONTO_DADO);
     - 2005/06: o Fransa-Pax abandonou depois do 1º turno;
     - 2019/20 I-League: parada pela covid;
   - identidade (`clubes_ind.py`, D-29 a):
     - Mohun Bagan = ATK Mohun Bagan = MBSG; ATK separado;
     - East Bengal (Quess, SC); Punjab FC = Minerva; United SC = Chirag/Prayag United; Viva Kerala = Chirag Kerala;
     - Odisha FC = Delhi Dynamos e Sporting Club Delhi = Hyderabad FC (mudança de cidade, a confirmar); Indian Arrows = Pailan Arrows;
     - FC Pune City ≠ Hyderabad; "Mohammedan de Calcutá" (o de Daca é do ban-1);
     - no ogol, o ATK de 2014 a 2019/20 pode vir como "Mohun Bagan Super Giant" (`_pela_temporada`), e os dois "Chirag United" se separam pelo id (`OGOL_ID`).

23. **Quirguistão (`kgz-1`): no GitHub (55d8eb18, 23/12)** (teste de carga OK: 35 edições, 4.200 jogos, 70 clubes novos).
   Escopo na seção 7: opção A, de 1992 a 2026, as 35 edições da liga desde a independência (Top Liga / Premier League / Jogorku Liga), pela lista de campeões da RSSSF (`kyrgchamp.html`). Ficam de fora o campeonato da RSS Quirguiz (1934 a 1991), a copa, a supercopa, a 2ª divisão e a repescagem. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesk/`: as páginas que a `kyrgchamp.html` liga; a temporada sai do título, em `rsssf/paginas.json`; as de 2023 a 2026 estão em UTF-16.
   - ogol "liga-quirguizistao" (id 1528): jogos de 2010 a 2013 e de 2016 em diante; o rótulo "AAAA/BB" do seletor é o ano BB (`baixar_ogol.temporada`, confirmado pelas datas).
   - Wikipédia: as tabelas das temporadas, a matriz em 2009, 2011 e de 2013 a 2025, e os artigos dos clubes em `wikipedia/clubes/`.
   Modelo: `tkm-1` (copiado). O `parte2.py` foi reescrito com grupos por fase e a fase acumulada.
   O que a liga tem de diferente:
   - Tabela de confrontos de 1992 a 1996 ("Crosstable", `ler_rsssf._cruzada`), com o nome colado na casa ("Shakhtyor Task-Kumyr  0-10").
     - Os W.O. ("+:-") contam 3-0, como as tabelas finais. A exceção é a primeira fase de 1995, em que a tabela não conta os gols (`explicacoes.WO_SEM_GOLS`, pelo bloco da página).
     - 1994: uma derrota dupla escondida num "-:+" (`DERROTA_DUPLA`). A tabela de 1994 da Wikipédia usa os "real goals".
   - 1997: a lista "A - B 0:1", com os autores entre parênteses e o apóstrofo ("Irgeshev'40/'45/'60"), às vezes em duas linhas; 1998 tem o apóstrofo entre colchetes (`ler_rsssf._apostrofo`).
   - Autores sem o minuto ("Kenjisariyev-2", "Chikishev"), ";" entre os lados em 2007, ";" dentro do lado e a cidade do estádio no fim em 2025 e 2026.
   - Resultados especiais:
     - "awd" com a nota na linha de baixo (2026: "Awarded 0-0 win to Bars", sem gols);
     - "awd" sem placar com "X didn't appear" (3-0 para quem veio);
     - "w/o"/"o/w" (2007: a derrota sem gols);
     - "bt" e "drw" (o resultado sem placar; "emp");
     - "-/-" (a derrota dos dois, 2004).
   - Jogos dados que a página não lista: os 10 do Al Fagir em 2005 (`DADOS_SEM_LISTA`, agora uma lista explícita).
   - Anulados: Semetey 2001, Aviator-AAL 2007 e Lider-Chempion 2020 (`fontes.ANULADOS`); Dordoy-Zhashtyk-SKIF 1998 ("[annulled]").
   - Em fases (`parte2.FASES`, trechos pela linha inteira de começo e de fim): 1995, 1998 e 2003 (zonas e fase final); 2006 (grupos A e B e fase final); 2009 (fase regular e grupo do título); 2013 e 2014 (grupos do título e do rebaixamento com a primeira fase somada, "acumulada").
   - Desempates do título: jogo de ouro em 1996, 2006, 2008 e 2009, e o play-off de 2005 (`fontes.DESEMPATE`; o "Championship Playoff" de 2009 é o grupo, não o desempate).
   - O ogol completa o jogo que falta na RSSSF (2018) e dá o mando onde a lista da RSSSF repete o mando do par (5 jogos, em 2012, 2024 e 2026). A RSSSF fica como base e fecha a tabela em todas as temporadas com jogos completos; as diferenças que sobram estão em `TABELA_RSSSF`.
   - Identidade (`clubes_kgz.py`, D-29 a):
     - Alga = SKA-PVO = o Alga de 2010 (a confirmar); Alga-RIIF fica à parte;
     - Dordoi = Dordoy-Dinamo Naryn;
     - Dinamo Bishkek = CAG-Dinamo-MVD = Erkin Farm = Dinamo MVD;
     - Alay Osh ≠ Dinamo-UVD Osh (Dinamo-Alay) ≠ SKA-Alay Osh (Alai Gulcha);
     - Kyrgyzaltyn = KVT Khimik = Kara-Balta;
     - FC Jalal-Abad = Kokart = Kambar-Ata;
     - Shakhtyor Kyzyl-Kiya = Semetey ≠ Metallurg Kadamjay;
     - OshMU ≠ Aldiyer;
     - KG United = FC-96/Manas; FC-95 ≠ Issyk-Kul Karakol;
     - o "FK Plaza" do ogol de 2012 e 2013 é o Ala-Too (`_pela_temporada`).

24. **Tajiquistão (`tjk-1`): no GitHub (7b354562, 23/12)** (teste de carga OK: 35 edições, 2.944 jogos, 56 clubes). Escopo na seção 7: opção A, de 1992 a 2026, as 35 edições da Higher League (Ligai Olii) desde a independência, pela lista de campeões da RSSSF (`tajichamp.html`). Fica de fora o campeonato da RSS Tajique (1937 a 1991), as copas, a 2ª divisão e a repescagem. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablest/` (as 35 páginas que a `tajichamp.html` liga; a temporada sai do título, em `rsssf/paginas.json`; de 2021 em diante em UTF-16; de 2010 em diante com o índice das competições no começo);
   - ogol "liga-tajiquistao" (jogos de 2011 em diante; dois ids para 2014, o certo é o 70908; cache em `data/cache/ogol-tjk-1/`);
   - Wikipédia (temporadas com a tabela e, em 2009, 2012 e de 2014 em diante, a matriz; os artigos dos clubes).
   Modelo: `tkm-1` (copiado; `parte2.py` refeito a partir do `edicao_acumulada` do `kuw-1`). O que a liga tem de diferente:
   - por período: 1992 a 1996 só a tabela; 1997 a 2003 e 2006 a tabela e parte dos jogos ("Known results"); 2004 com os jogos por rodada, sem datas; 2005 e de 2007 em diante completos; 2011 com os jogos do ogol (a RSSSF só tem a tabela); 1992 a 1994 com 2 pontos por vitória;
   - formatos: 1997 e 1998 com o traço entre os clubes ("Sitora - Bokhtar 3:1", `JOGO_TRACO`); 2010 com o placar sem hífen (o travessão \x96 vira "-"); resultados sem placar ("bt.", "lt.", "drw", "n/p") ficam fora; ligas de 4 turnos (2004, 2008, 2010, 2011) e de 3 (2017 a 2019, 2021);
   - 2022 e 2023 em fases (`parte2.py`): fase regular e grupos do título e do rebaixamento em turno único, com os pontos acumulados; em 2022 as duas tabelas dos grupos vêm juntas e as rodadas misturam os grupos (o grupo sai dos clubes); a copa com o patrocinador na frente ("Parimatch Jomi Toçikiston") corta o trecho;
   - jogos especiais: a derrota dada aos dois fica sem placar (1999 "both teams awarded an 0-3 loss", 2004 "-/-", 2012 "abd ... awarded 0-0 loss to both"); os anulados do Pandzhsher em 2013 ficam fora; 1995 com o Pamir campeão (decisão do Guilherme);
   - autores: "Att: 500. In Hisor" e o estádio depois de "pen." cortados; de 2025 em diante ";" entre os autores; notas sem autores vão para a observação;
   - correções (`explicacoes.py`): 2006 (data da 1ª semana), 2014 ("[Oct 15" sem "]"), 2017 (4 mandos invertidos, com o ogol e a matriz), 2026 (posições 10 e 11 trocadas); o "Istaravshan" do ogol de 2014 e 2015 é o Daleron-Uroteppa (`OGOL_CORRIGE`);
   - identidade (`clubes_tjk.py`): Pamir Dushanbe (1992-1995, 2 títulos) ≠ CSKA Pamir (recriado em 1997; a confirmar); CSKA Pamir = SKA Pamir = KMVA; CSKA Dushanbe separado; Vakhsh Bokhtar = Stroitel = Khatlon; Barkchi Hisor = Energetik Dushanbe = Barki Tajik; Hosilot Farkhor = Khosilot Parkhar; Panjsher Balkh = SKA-Panjsher; Varzob = BDA; Parvoz = Aviator; Ravshan Kulob = Ansol; Istaravshan e Hulbuk Vose um clube só cada (a confirmar); Daleron-Uroteppa, Lokomotiv-Pamir, Eskhata e Oriyono separados.

25. **Bangladesh (`ban-1`): no GitHub (33a0b02e, 23/12)** (teste de carga OK: 71 edições, 3.232 jogos, 55 clubes). Escopo na seção 7: opção A, de 1948 a 2025/26, a contagem oficial de 69 títulos.
   - O que entra: a liga de Dhaka de 1948 a 2005 (53 edições, contada como a 1ª divisão do país, com os anos do Paquistão Oriental) e a liga nacional de 2007 a 2025/26 (18 edições).
   - Sem campeão: 1972 e 2020, as duas abandonadas.
   - Fora: o Campeonato Nacional de 2000 a 2005/06 (era copa), a 2026/27 e as divisões de baixo.
   - Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesb/`: a `bangchamp.html` e as páginas das temporadas, com o arquivo em `ler_rsssf.ARQUIVO`. `bang-reg03` e `bang-reg04` são a liga de Dhaka de 2003/04 e de 2005. `bang01`, `bang03`, `bang04` e `bang05` são do Campeonato Nacional e ficam de fora.
   - ogol "liga-bangladexe": de 2008/09 em diante; o rótulo de dois anos vira o da lista (`fontes.OGOL_ROTULO`); a edição "2015/16" repete a 2017/18 e fica de fora.
   - Wikipédia: a lista de campeões, as temporadas em `wikipedia/temporadas/` e `wikipedia/dhaka/`, e os clubes em `wikipedia/clubes/`.
   Modelo: `bhr-1` (copiado). O `parte2.py` foi refeito para a liga de Dhaka em fases. O que a liga tem de diferente:
   - Rótulos: o da lista da RSSSF, que bate com as datas. Um ano quando a liga coube no ano civil ("2012", "2019" a "2022"); a "2004/05" da lista é a "2005" (`campeoes.ROTULO`). Os artigos da Wikipédia têm o nome da federação, com dois anos (`wiki.ARTIGO`).
   - 1962 a 1966 e 1969: os jogos vêm das fichas "football box" da Wikipédia, com autores (`wiki.jogos`, `importar._fichas`).
     - Ficam de fora: os jogos de quem desistiu e saiu da tabela (1962 e 1963), os abandonados e repetidos, e as fichas sem placar nem vencedor.
     - O W.O. entra com o vencedor e sem placar.
     - 1964 a 1966 não têm tabela: a classificação é a tabela calculada dos jogos.
   - Liga de Dhaka em fases:
     - 1984 a 1986 e 1988/89: só a tabela final em blocos com a posição seguida (`fontes._blocos`, `FASES_SO_TABELA`).
     - 1997/98, 1999, 2000, 2001 e 2002: `parte2.FASES`. Primeira fase, grupos do título e do rebaixamento com os pontos acumulados e, em 2000, fase final nas duas pontas. A classificação usa a linha da última fase de cada clube.
     - 1997/98: a 1ª fase pela matriz da Wikipédia, com as datas dos "Known results".
     - 2000 a 2002: o empate decidido nos pênaltis ("7  1/ 1  0" na RSSSF, `parte2._pen`); o ponto a mais vai em `ajuste_pontos`.
     - 2001: só as tabelas da Wikipédia ("style=WL PK").
   - Leitura da RSSSF:
     - "bt" é a vitória sem placar (o W.O. que a tabela conta sem gols, `ler_rsssf.BT`);
     - o índice das competições abre a página de 2007 em diante;
     - 1987: o jogo do título anulado (`ANULADOS_RSSSF`) e o jogo extra.
   - O ogol junta os dois Mohammedan de 2008/09 a 2010/11. Qual é qual sai da RSSSF (`fontes._mohammedan`); o 2º turno de 2010/11 vem do ogol.
   - Identidade (`clubes_ban.py`, D-29 a):
     - Abahani de Dhaka = Abahani KC;
     - Dhanmondi SC = Dhanmondi Club = Sheikh Jamal Dhanmondi;
     - Team BJMC = EPIDC/BIDC/BJIC;
     - Bangladesh Police = Police AC;
     - os três Abahani e os dois Mohammedan levam a cidade.
   - Correções com prova (`explicacoes.py`): os gols de 1994 e 1996 que a própria RSSSF marca como errados; o jogo dado de 2003/04 com o placar na linha de baixo; o jogo repetido de 1999; as grafias dos autores de 2008/09 e 2009/10 (`GRAFIA_AUTOR`; artilheiros iguais aos da Wikipédia); o vice de 1962 (`VICE`).

26. **Filipinas (`phi-1`): no GitHub (8b6bf073, 23/12)** (teste de carga OK: 8 edições, 694 jogos, 21 clubes novos). Escopo na seção 7: opção A, só a Philippines Football League, de 2017 a 2025/26, as 8 edições da contagem "Number of Wins PFL (8; since 2017)" da RSSSF (`philchamp.html`): 2017, 2018, 2019, 2020, 2022/23, 2024, 2024/25 e 2025/26 (2021 não houve). Ficam de fora a UFL (2009/10 a 2016, liga de Manila), a lista "nacional" antiga (1911 a 2014/15), a Philippine Premier League de 2019 (abandonada), a Final Series de 2024/25 (outra competição) e a 2026/27. País novo: PHI. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesp/`: `ler_rsssf.ARQUIVO` fixo, porque o título da página não serve (`phil2017.html` se chama "Philippines 2016/17"). A de 2022/23 é a `phil2022`, a de 2024/25 a `phil2025` e a de 2025/26 a `phil2026`.
   - ogol "Liga Filipina" (id 1828; junta a UFL e a PFL): "2023" = 2022/23 e "2026" = 2025/26 (`fontes.OGOL_ROTULO`). A edição de 2017 só tem a Final Series e a de 2022/23 está vazia. O ogol limita o ritmo: rodar `baixar_ogol.py <id>` de novo quando falhar.
   - Wikipédia: as temporadas com a matriz. A tabela vem num modelo à parte ("Template:2018 Philippines Football League table", `temporadas/<tp>_tabela.txt`). Também os artigos dos clubes.
   Modelo: `cam-1` (copiado; `parte2.py` com o playoff de 2017 e a fase acumulada de 2025/26). O importar e o leitor foram simplificados, porque a RSSSF tem todos os jogos.
   O que a liga tem de diferente:
   - Trecho da PFL na página (`ler_rsssf.trecho`): do segundo título "Philippines Football League <tp>" até a competição seguinte (Copa Paulino Alcantara, UFL Cup, Aboitiz; em 2024/25, a Final Series).
   - Jogos especiais:
     - "n/p ... presumably awarded 0-3" (2019, Global Cebu): entra como dado, com a nota;
     - "abd" com "[replay]" (2017): o abandonado fica fora e o jogo de novo entra;
     - "awarded 0-0" (2020): um empate dado;
     - os dados de 2022/23 ficam com a data marcada ("[May 23 (had been scheduled for Jun 3)]");
     - notas partidas em duas linhas (`CONSERTA_TEXTO`, só texto);
     - o estádio sai da linha da data.
   - Formatos:
     - 2017: fase regular em quatro turnos e Final Series (semifinais em ida e volta, 3º lugar e final);
     - 2018, 2019 e 2022/23: quatro ou cinco turnos (o aviso "mesmo mando repetido" é esperado);
     - 2025/26: Final Series dos 6 e grupo de classificação dos 5, com os pontos acumulados;
     - 2022/23: o ADT e o United City fora da classificação ("-."; `importar.FORA_CLASSIFICACAO`).
   - Mando (`importar.mando_ogol_wiki`): quando o ogol e a matriz da Wikipédia concordam contra a RSSSF, fica o mando deles (2024/25, 5 jogos). As divergências sem prova ficam em `explicacoes.DIVERGENCIA`.
   - A matriz da Wikipédia tem uns 20 placares errados (o ogol confirma a RSSSF), e a conferência de placares compara com todas as matrizes da temporada.
   - Artilheiro: o da tabela "Top goalscorers" da Wikipédia (`wiki.artilheiros`).
   - Identidade (`clubes_phi.py`):
     - United City = Ceres-Negros;
     - Kaya-Iloilo = Kaya FC Makati;
     - Loyola (Filipinas) = Meralco Manila;
     - Global Cebu = Global;
     - Aguilas-UMak = Davao Aguilas;
     - Mendiola 1991 = Valenzuela PB-Mendiola;
     - Maharlika = Maharlika Manila/Taguig;
     - Cebu FC = Dynamic Herb Cebu;
     - o ADT e o Philippine Youth National Team ficam separados (a confirmar);
     - "Philippine Air Force", "Philippine Army" e "Loyola (Filipinas)" porque "Air Force", "Army" e "Loyola" já existem no banco;
     - a cidade de cada época vai na observação do `clubes.csv`.

27. **Taipé Chinesa (`tpe-1`): no GitHub (acd8cbbb, 23/12)** (teste de carga OK: 41 edições, 1.229 jogos, 37 clubes). Escopo na seção 7: opção A, de 1983 a 2025/26, as 41 edições da lista de campeões da RSSSF (`taiwanchamp.html`): National Football League, Fubon Enterprise, Intercity/City A-League/National Urban League e TFPL. Decisões do Guilherme de 23/12: 1994 com o Taipower campeão; a 2016/17 se chama "2017"; ficam fora 1967/68 e a Intercity de 2007 e 2008; a sub-23 (China Steel 2006, Fubon Financial 2007-08) como clubes com a nota. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablest/` (28 páginas; a temporada pelo título, e as páginas de vários anos, "1986-1993" e "1995-1996", cortadas pela linha do ano);
   - ogol "liga-taipe" (id 745; jogos de 2009, de 2011 a 2014 e de 2017 em diante; a edição pelas datas, `fontes.edicao_ogol`, porque o rótulo "2010" tem os jogos de 2009);
   - Wikipédia (tabelas, matrizes com "match1_", caixas de jogo de 2005 a 2007 com autores, cartões e estádio, e os artigos dos clubes).
   Modelo: `bhr-1` (fontes e relatório) e `sgp-1` (fase acumulada); o `importar.py` e o `parte2.py` foram reescritos para a liga. O que a liga tem de diferente:
   - o trecho da liga em cada página está em `ler_rsssf.TRECHO`: a mesma página traz a Intercity de 2007 e 2008, a Division B/B League, os classificatórios e a repescagem;
   - por período:
     - só o top-4 (`SO_TOP4`): 1984, 1998, 1999, 2001/02, 2002/03, 2004;
     - top-4 e participantes sem ordem (`PARTICIPANTES`): 1983, 1986 a 1993, 1995, 1996;
     - só a tabela: 1985, 1997, 2000/01; 1994 com a tabela só em tabelas_publicadas (`TABELA_SO_PUBLICADA`);
   - em fases (`parte2.FASES`):
     - 2010: fase final com os números da 1ª fase (tipo "acumulada", conferida com a "Table at start");
     - 2014 e 2015/16: duas fases e a classificação pela "Aggregate Table";
     - 2017: final e 3º lugar de ida e volta, com o título pelo gol fora (`_serie`);
   - jogos especiais:
     - dados: 2008, 2018, 2020 (o placar de campo pelo "originally");
     - abandonados: fora; entra o replay (2025/26) ou o jogo terminado em outro dia (2020);
     - as notas que continuam na coluna da direita vão no `CONSERTA_TEXTO`;
   - o mando: nas temporadas de sede fixa a RSSSF repete o mesmo clube na frente; fica a ordem dela, com a nota (`mando_repetido`); em 2005 três jogos com o mando da caixa da Wikipédia;
   - o ogol troca nomes: "Tainan City" em 2009 = Taipei PEC; "Taichung City" em 2019 = Taipei Red Lions; em 2013 um só código para dois clubes; em 2023 troca o mando sem trocar o placar (`OGOL_CORRIGE`, `TABELA_RSSSF`);
   - identidade (`clubes_tpe.py`, D-29 a):
     - NSTC = Lu Kuang/Army = Fubon Financial 2006 = Chateau Kenting 2007;
     - NTUS = Taiwan PEC = Molten Tso I = Kaohsiung Yaoti = Hasus TSU = TSU = Taichung City 2013;
     - Taipei PEC = Hun Sing = Tainan County 2009;
     - Ming Chuan = Jing-feng (a confirmar) = Bros 2008;
     - Tainan City = Taiwan Steel (2012 a 2014 a confirmar);
     - Hang Yuan = Air Source = Fujen University;
     - Taipei Elite ≠ Taipei Red Lions (licença assumida em 2021);
     - nome sem patrocinador.

28. **Síria (`syr-1`): no GitHub (72c57628, 23/12)** (teste de carga OK: 55 edições, 5.995 jogos, 36 clubes). Escopo na seção 7: opção A, de 1966/67 a 2025/26, as 55 edições da lista de campeões da RSSSF (`syrchamp.html`). Decisões do Guilherme de 23/12: 2010/11 sem campeão (54 títulos no pacote; o Al-Shorta fica com 2); os anos antigos com o que houver; 2025/26 só com a tabela. Fora: 2026/27, as copas e as divisões de baixo. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tabless/`: a temporada sai do título da página, em `rsssf/paginas.json` ("Syria First Division 2002/03"; "Syria 2013" e "Syria 2014" são de ano civil). Mais `syr72.html`, com as trocas de nome de 1971/72, e `syrfound.html`.
   - ogol "liga-siria" (id 484): jogos em 2008/09, 2009/10 e de 2016/17 a 2024/25; 2018/19 só com 91. O rótulo "2012/13" é a 2013 e o "2013/14" é a 2014 (`fontes.OGOL_ROTULO`). Cache em `data/cache/ogol-syr-1/`.
   - Wikipédia: as temporadas de 2006/07 em diante, com a matriz de resultados em 2010/11 e de 2017/18 a 2024/25, e os clubes.
   Modelo: `bhr-1` (copiado). O que a liga tem de diferente:
   - por período:
     - só o campeão, o vice e o 3º da lista: 1994/95 (`SO_CAMPEAO`);
     - só a ordem: 1968/69, 1972/73, 1974/75 e 1976/77 (`ORDEM`);
     - tabela digitada com números faltando: 1978/79 e 1984/85 (`MANUAL`);
     - só a tabela: 1967/68, 1969/70, 1975/76, 1988/89, 1990/91 e 2025/26;
     - tabela de confrontos sem data: 1966/67, 1981/82 a 1983/84 e 1991/92; a linha de um clube pode faltar (`ler_rsssf.COLUNA_SEM_LINHA`);
     - 4 pontos por vitória e 2 por empate em 1978/79, 1983/84 e 1993/94 (`importar.PE`, coluna `pontos_empate`);
   - em fases (`parte2.py`):
     - 1979/80 e 2024/25: grupos ou turno e quadrangular;
     - 1995/96: quadrangular com os pontos acumulados (opção "clf": "acumulada");
     - 2011/12: só tabelas, ordem em `ORDEM_FINAL`;
     - 2013 a 2015/16: dois grupos e a fase final, com bônus ("pv");
     - 2014: desempate do título;
   - 2010/11 sem campeão:
     - os jogos vêm da matriz da Wikipédia, com uma casa trocada (`explicacoes.WIKI_CORRIGE`);
     - a final pela vaga na Copa da AFC fica em fase à parte;
   - 2008/09: desempates do título e do 5º lugar;
   - anulados: 2001/02 (Al-Jihad e Teshrin, "[annulled]") e 2022/23 (Al-Jazira, `fontes.ANULADOS`); as linhas "-." saem da tabela (`fontes.EXCLUIDOS`);
   - leitura:
     - o visitante leva a cidade entre parênteses (o `JOGO` não corta no "(");
     - a cidade entre colchetes da tabela separa os dois Al-Shourta de 1998/99 e 2000/01;
     - o ano das fases de julho vem do "virou" das fases anteriores;
     - a 2004/05 corta na "Preliminary Round" da copa, sem título;
   - artilheiro publicado pela RSSSF (`ARTILHEIRO_RSSSF`, 11 temporadas);
   - identidade (`clubes_syr.py`, D-29 a):
     - pela reforma de 1971/72: Al-Ittihad de Alepo = Al-Ahly (Aleppo); Al-Ahli de Damasco = Al-Majd; Homs Al-Fidaa = Al-Wathba = Al-Fidaa; Al-Karama = Al-Wahda (Homs); Al-Wahda de Damasco = Qasioun; Al-Foutoua = Ghazy; Al-Horriya = Al-Arabi (Aleppo); Homenetmen Aleppo = Al-Soori = Al-Yarmouk; Al-Jazira de Hasaka = Al-Hasaka; Hottin = Al-Sahel (Latakia); Teshrin = Al-Jalaa = Al-Qadisiya;
     - separados: Barada ≠ Barada (1992) (refundação, a confirmar); Al-Shorta de Damasco ≠ de Alepo;
     - cidades em português (Damasco, Alepo).

29. **Mianmar (`mya-1`): no GitHub (4e11f77a, 23/12)** (teste de carga OK: 30 edições, 2.192 jogos, 45 clubes novos).

**Escopo** (seção 7): opção A, de 1995/96 a 2025/26, as 30 edições da lista de campeões da RSSSF (`myanchamp.html`).
- Entram a Premier League de Rangum (1995/96 a 2008/09) e a Myanmar National League (2009/10 em diante).
- 2021 (cancelada, golpe militar) fica sem edição.
- 2020 entra com a tabela válida (10 clubes, 90 jogos), sem os 21 jogos anulados do Chin United e do Zwekapin United.
- Os rótulos são os de dois anos da RSSSF; o ano da Wikipédia fica na observação.
- 2007/08 entra com a tabela incoerente da RSSSF, como publicada.
- Ficam fora a Rangoon League (1947 a 1987/88), as copas e a 2026/27.

Recado no fim de `docs/coleta/pedidos-asia.md`.

**Fontes:**
- RSSSF em `tablesm/`: as páginas que a lista liga, com a temporada pelo título, e a `myanfound.html` (datas de fundação, para a identidade).
- ogol "liga-myanmar": jogos de 2010 em diante. Os rótulos "2009", "2024" e "2025" são 2009/10, 2023 e 2024/25 (`baixar_ogol.ROTULO`). O ogol ficou instável e foi preciso rodar de novo as edições incompletas.
- Wikipédia em inglês: tabelas da MNL e, de 2013 em diante, a matriz e as caixas de jogo com os autores; os artigos dos clubes.

**Modelo:** `hkg-1` (copiado). Sem o `parte2.py`, porque todas as edições são de tabela única.

O que a liga tem de diferente:
- **Trecho da liga:**
  - nas páginas antigas, por títulos de começo e fim (`ler_rsssf.TRECHO`);
  - nas da MNL, pelo índice do começo da página: do título da liga, na 2ª vez, ao título seguinte do índice;
  - a data pode vir no título da rodada ("Round 22 [Oct 29]").
- **Edições incompletas:**
  - só o campeão: 1995/96 a 1998/99, 2000/01 e 2001/02 (`SO_CAMPEAO` para as páginas de 1997/98 e 2001/02);
  - 2006/07 só com os 14 participantes (`PARTICIPANTES`);
  - 1999/00 e 2007/08 só com a tabela;
  - jogos parciais em 2002/03, 2003/04 e 2004/05. O "Infantry" de 2002/03 sai (`fontes.FORA_DA_TABELA`), os jogos de 2004 da página de 2004/05 também (`fontes.ANTES`), e o Padamya Naga entra sem números (`LINHAS_EXTRA`);
  - 2008/09 com a tabela de março em tabelas_publicadas e a classificação pela ordem dos 5 primeiros (`PARCIAL_MARCO`).
- **Jogos:**
  - 2011 e 2012 pelo ogol (a RSSSF só tem a tabela);
  - 2017 com os 6 jogos dados (awd; o Nay Pyi Taw abandonou);
  - mando repetido em 2009/10 e 2010, sem outra fonte, com nota;
  - 2014: um jogo com o mando corrigido com prova (`CONSERTA_TEXTO`).
- **Autores:**
  - pelas caixas da Wikipédia (`importar.caixas_wiki`): só quando o placar é o mesmo e a caixa tem o autor de todos os gols;
  - a data da caixa vale também com o ano errado (o mesmo dia e mês, 2017, 2018 e 2025/26);
  - datas das caixas em três formatos: "5 January 2013", ISO e dia/mês/ano;
  - o número de homônimo da Wikipédia vira "Nyi Nyi Aung (2)".
- **Identidade** (`clubes_mya.py`, D-29 a):
  - Shan United = Kanbawza; Yangon United = Air Bagan; Finance and Revenue = Customs;
  - Ayeyawady = Delta United; Hantharwady = Okkthar; Rakhine = Rakhapura; Chinland = GFA; Sagaing = Mahar United; City Yangon = Horizon;
  - YCDC = "Municipal"; MAPT = Ministry of Communications, Posts and Telegraphs;
  - à parte: Myawady, Tatmadaw e Mawyawadi (a confirmar);
  - "(Mianmar)" em Ministry of Commerce, Ministry of Transport e Royal FC.

30. **Mongólia (`mng-1`): no GitHub (f8b16502, 23/12)** (teste de carga OK: 58 edições, 1.725 jogos, 57 clubes novos). Escopo na seção 7: opção A, de 1955 a 2025/26, as 58 edições da lista de campeões da RSSSF (`mongchamp.html`).
   - De 1955 a 1995 (27 edições) só o campeão.
   - De 1996 a 2025/26 (31 edições), a MFF League com tudo que houver.
   - 2006 entra sem campeão (a MFF não conta o título); a transição de 2026 e os campeões que só a Wikipédia dá (1986, 1991, 1992, 1993) ficam fora.
   - Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesm/`: as 38 páginas que a lista liga, com a temporada pelo título (`mong2022.html` é a 2021/22, `mong2026.html` a 2025/26; a `mong2026a.html` é a transição, fora).
   - ogol "liga-mongolia" (id 2627): jogos de 2011 a 2025/26, menos 2016. A edição de cada temporada está em `fontes.OGOL_ID`, pelas datas: o rótulo "2015/16" é a de 2015, "2018/19" a de 2019, "2011/12" a de 2012.
   - Wikipédia em inglês: temporadas (tabela de 2006 em diante; matriz em 1997, 2003, 2007, 2009, 2013 a 2017 e 2020) e os artigos dos clubes em `wikipedia/clubes/`.
   Modelo: `kuw-1` (copiado). `parte2.py` com `FASES` e `edicao_acumulada`; `importar.edicao_podio` para os anos só com o campeão ou o pódio. O que a liga tem de diferente:
   - por período:
     - só o campeão: 1955 a 1995;
     - só o pódio (`importar.PODIO`): 1970, 1974, 1985, 1987 e 1989, com as finais de 1987 e 1989 em `explicacoes.EXTRAS`; 1996 e 1998 a 2002 (em 2002 o 3º lugar é dividido);
     - só o mata-mata: 2004 e 2005 (os eliminados antes em `parte2.ELIMINADOS`);
   - formatos:
     - em fases (`parte2.FASES`): 1997, 2003 a 2011, 2013 (com a disputa da 4ª vaga) e 2014;
     - fase regular e grupos do título e de baixo com os pontos levados (`ACUMULADAS`): 2019 e 2025/26;
     - três turnos: 2003 e 2022/23 a 2024/25;
   - 1997: os dois turnos vêm só em tabelas de confrontos com os dois lados do placar e sem o mando (`parte2.cruzada_1997`). O HET entrou só nas semifinais. A casa 8:1 do Erchim virou 8:0 (`CONSERTA_TEXTO`).
   - páginas em cp1252: o travessão 0x96 é o separador do placar (o "placar sem hífen" de 2007 era isso) e o 0x9e é o "ž" dos nomes de 2003.
   - notas da RSSSF que continuam na coluna da direita das linhas de baixo (2022/23, 2024/25): `CONSERTA_TEXTO`.
   - jogos anulados de quem desistiu (2012 Mazaalaynuud, 2022/23 Ulaanbaatar City, 2025/26 SP Falcons): ficam fora também no ogol (`fontes.ANULADOS`).
   - 2010: um jogo só com o vencedor ("lt"), sem placar. A 1ª rodada só tem o intervalo dos dias ("[Jul 30-Aug 1]", `ler_rsssf.FAIXA`).
   - mando: a lista repete a ordem do 1º turno em 1997, 2007 e 2008; a matriz da Wikipédia decide onde bate (`importar.mando_repetido`).
   - 2008: ±3 pontos sem motivo na tabela (`TABELA_RSSSF`).
   - identidade (`clubes_mng.py`; regra D-29 a):
     - Erchim = Khaan Khuns-Erchim (a fusão de 2020 ficou com a história do Erchim); o Khaan Khuns Titem é outro clube;
     - Ulaanbaataryn Unaganuud = Ulaanbaatar University/DS/IS/UB College;
     - Ulaanbaatar City é clube novo (comprou a vaga do Khangarid City);
     - SP Falcons = Selenge Press; Central Stallions = Tuv Buganuud = Tuv Azarganuud; Brera Ilch = Erdenes Ilch; Anduud City = Goyo; Khovdyn Khuleguud = Khovd (o Khovd Western é outro);
     - Khuch = "Strength", vice de 1987;
     - Darkhan, Zamchin e Udriin Od a confirmar.

31. **Butão (`bhu-1`): no GitHub (264383a9, 23/12)** (teste de carga OK: 32 edições, 1.077 jogos, 49 clubes novos).
   Escopo na seção 7: opção A, 32 edições. Entram a A-Division de Thimphu de 1986 e de 1996 a 2011 (a 1ª divisão de fato) e a liga nacional de 2012/13 a 2026 (National League até 2018, Premier League depois). Decisões do Guilherme de 23/12:
   - 1996 e 2000: Druk Pol campeão; as finais das páginas são de outros torneios;
   - 1987 a 1995: sem edição;
   - 2001: a Super League em fases;
   - ficam fora a A-Division de 2012, a Thimphu League de 2013 a 2018 e a Super League de 2019 e 2020;
   - 2026 entra.
   Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesb/`: as 29 páginas que a `bhutanchamp.html` liga e a lista de fundação `bhutanfound.html`. A temporada sai do título: `bhutan2012.html` é a 2012/13 e a "2022/23" é a 2022.
   - ogol "liga-butanesa" (id 2084): os rótulos estão deslocados, e a edição de cada temporada sai das datas (`fontes.OGOL_EDICAO`). O endereço leva o nome da edição (`baixar_ogol.py` próprio). Não há jogos antes de 2010 nem em 2014.
   - Wikipédia: as temporadas, com a tabela, e os clubes. 2023 não tem artigo e 2026 redireciona.
   Modelo: `bhr-1`, com o `ler_rsssf.py` refeito para as páginas do Butão. O que a liga tem de diferente:
   - o trecho da liga sai do índice do topo da página (2012/13 em diante) ou de `ler_rsssf.TRECHO` (antes);
   - por período:
     - só o campeão: 1996 a 2000, 2002 e 2004;
     - só o campeão e 6 jogos: 2006;
     - só a ordem: 2011;
     - tabela sem os gols e 5 jogos: 2003 e 2005;
     - tabela parcial: 2007 (a ordem dos 8) e 2008 (só os 3 primeiros);
     - tabela e todos os jogos: 1986 (pela tabela de confrontos, sem data e sem mando), 2009, 2010 e de 2012/13 a 2026;
   - 2001 em fases (`parte2.py`): grupos de 3, semifinais, 3º lugar e final, com os autores do mata-mata;
   - resultados sem placar ("bt", "lt", "drw", "-") fora dos jogos, na observação;
   - jogos dados: 2009, 2016 (5 do Bhutan Clearing) e 2024;
   - jogos interrompidos e completados no dia seguinte (2024, 2025) com o placar final;
   - pontos: 2 por vitória em 1986;
   - identidade (`clubes_bhu.py`):
     - Druk Pol = Royal Bhutan Police;
     - Tensung = Royal Bhutan Army (a confirmar);
     - Thimphu City = Zimdra; Drukpa = Namlha;
     - Phuentsholing City = Phuentsholing FC (a confirmar);
     - Druk United de 2003 = o de 2014 (a confirmar);
     - Paro FC, Thimphu FC e Samtse FC de 2001 e o Thimphu FC de 2026 à parte, com o ano entre parênteses.

32. **Coreia do Norte (`prk-1`): no GitHub (27fbda50, 23/12)** (teste de carga OK: 41 edições, 417 jogos, 23 clubes novos). Escopo na seção 7: opção A, de 1985 a 2025/26, 41 edições. A base é a lista de campeões da RSSSF (`nkorchamp.html`, 1985 a 2023/24), mais 2017, 2024/25 e 2025/26 pela Wikipédia e pelo ogol. Decisões do Guilherme: 2020/21 sem edição (Ryomyong com 2 títulos), 1984 fora, 2007 com o Pyongyang City campeão, 2014 com o Hwaebul campeão, 2019/20 sem campeão. Ficam fora a era antiga (1947-1960), as copas e os "Prizes". País novo: PRK. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesn/`: a lista de campeões e 24 páginas de temporada. O `baixar_rsssf.py` segue os links "anterior/seguinte", porque a lista não liga 2005, 2008, 2010 e 2012, e pula as páginas femininas. Baixa também a `nkorfound.html` (datas de fundação). Nenhuma página tem autores de gol.
   - Wikipédia em inglês: o artigo da liga (campeões e artilheiros), as temporadas (tabelas, a matriz completa de 2017/18 e as caixas de jogo de 2012 e 2013) e os artigos dos clubes (`wikipedia/clubes/`).
   - ogol "campeonato-da-coreia-do-norte" (id 3037): só os campeões, sem jogos. O rótulo é o ano em que a temporada termina ("2018" = 2017/18; "2013/14" = a liga de 2014).
   Modelo: `bhr-1`, reescrito enxuto. `parte2.py` só para 2007, 2011 e 2012; `campeoes.py` com a lista da RSSSF, mais `EDICOES_EXTRA`, e a conferência com a Wikipédia (`wiki_lista`) e o ogol.
   O que a liga tem de diferente:
   - por período:
     - só o campeão: 1985 a 1994, 1997 a 2001, 2003 a 2006, 2008, 2009 e 2025/26;
     - só o pódio (às vezes com os números do campeão): 2002, 2010, 2014 a 2017 e de 2021/22 a 2024/25;
     - só a tabela: 1995 (completa) e 1996 (os 3 primeiros, jogos e pontos);
     - em fases: 2007 (o mata-mata), 2011 (o quadrangular final, só a tabela) e 2012 (grupos e mata-mata, só pela Wikipédia);
     - com jogos: 2013 (38 de 45), 2017/18 (completa), 2018/19 (os 152 jogados) e 2019/20 (abandonada, 35 jogos);
   - datas: a RSSSF dá os dois dias do fim de semana ("[Dec 2,3]"), intervalos ("[Sep 1-16]") e datas com "?". O jogo fica sem data, com o texto na observação (`ler_rsssf._cabecalho`). A temporada vai de dezembro a outubro desde 2017/18;
   - 2017/18:
     - a lista do fim da página põe o mesmo clube em casa nos dois jogos do par: o mando vem da matriz de resultados da Wikipédia;
     - os 10 jogos que a RSSSF não tem também vêm da matriz;
     - o jogo "apparently reported erroneously" fica de fora (`JOGO_FORA`);
     - a tabela da RSSSF não fecha ("total goal difference -1"; `TABELA_RSSSF`);
   - jogos sem placar ("-", "bt", "probably won") ficam de fora;
   - a lista de campeões da RSSSF troca o 3º de 2021/22 e de 2022/23: vale a página da temporada (`PODIO_PAGINA`);
   - identidade (`clubes_prk.py`):
     - April 25 = Central Sports Training School SC;
     - Pyongyang City = Pyongyang Club = Pyongyang SC;
     - Kyonggongopsong = Ministry of Light Industry;
     - Kigwancha = Locomotive;
     - Chadongcha = Jadongcha = Chandongcha, o campeão de 1989 (a confirmar);
     - Sobaeksu, Ryomyong e Jebi separados do April 25.

33. **Maldivas (`mdv-1`): no GitHub (c2d2801a, 23/12)** (teste de carga OK: 24 edições, 1.411 jogos, 38 clubes novos). Escopo na seção 7: opção A, só a liga, de 2000 a 2025/26, as 24 edições da lista de campeões da RSSSF e da Wikipédia (a Dhivehi League de 2000 a 2014 e a Dhivehi Premier League de 2015 em diante). 2024 e 2025 sem campeonato. De 2000 a 2008 o campeão é o da liga, com o vencedor do playoff nacional na observação. Ficam de fora o National Championship / President's Cup, a Malé League, a repescagem e a 2026/27. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesm/`: a temporada sai do título da página, em `rsssf/paginas.json`; a `maled2023.html` tem o título "2022/23", mas é a liga de 2023 (`ler_rsssf.ARQUIVO_EXTRA`);
   - ogol "liga-das-maldivas" (id 3340): jogos de 2017 em diante; o rótulo "2019" é a 2019/20, o "2021" é a 2020/21 e o "2020" fica de fora (`baixar_ogol.ROTULO`); cache em `data/cache/ogol-mdv-1/`;
   - Wikipédia: o artigo da liga; as temporadas de 2007 em diante, com a tabela, a matriz e as caixas de jogo (os autores e os cartões em 2015, 2017, 2023 e 2025/26); os clubes, em `wikipedia/clubes/`.
   Modelo: `sgp-1` (copiado), com o caixas_wiki do `hkg-1`. O que a liga tem de diferente:
   - a página de cada ano traz todo o futebol do país: a liga é lida só no trecho de cada fase (`edicoes.FASES`: regex "ini" e "fim"; "n" para pular o índice do começo da página, de 2010 em diante);
   - duas fases com os pontos levados: a "Segunda fase" (a "Second Stage", de 2002 a 2008) e a "Fase do título" (o "Championship Playoff", de 2011 a 2014 e em 2019/20). A classificação é a tabela da 2ª fase e, depois, os outros clubes pela 1ª;
   - 2018 numa tabela só (o turno de 10 clubes e o returno dos 8 primeiros); em 2019/20 o Victory foi excluído e todos os jogos que faltavam viraram W.O.; em 2023 houve as desistências do Valencia e do Green Streets (8 jogos dados sem data);
   - todos os jogos no Estádio Nacional: o mandante é só a designação, há pares com o mesmo mandante nos dois jogos, e as matrizes da Wikipédia são por turno. A conferência com as matrizes, com as caixas e com a tabela de confrontos da RSSSF de 2025/26 é pelo par de clubes; as caixas com o mando trocado entram com os lados trocados;
   - 2025/26 pelo ogol (`JOGO_CORRIGE`: um mando e 3 placares, um deles o W.O. do Green Streets); 2015 com as datas das rodadas 3 a 6 pelas caixas da Wikipédia (`DATA_CAIXA`);
   - autores da RSSSF sem minuto ("Fazeel (2)", "Ismail Anil og"; `ler_rsssf._lado`);
   - identidade (`clubes_mdv.py`):
     - VB Addu FC = VB Sports = IFC = New Lagoons;
     - Thoddoo FC = Kalhaidhoo ZJ (a confirmar);
     - Foakaidhoo FC = Foakaidhoo EJ/ZJ;
     - Mahibadhoo SC ≠ Mahibadhoo ZJ; os times de ilha da Minivan Championship com o código do atol ("AA. Maalhos");
     - nomes por extenso: Victory Sports Club, Club Valencia, Club Eagles, Club Green Streets.

34. **Palestina (`ple-1`): no GitHub (ac6cfb3b, 23/12)** (teste de carga OK: 26 edições, 1.902 jogos, 35 clubes novos). Escopo na seção 7: opção A, só a liga da Cisjordânia (West Bank Premier League, a que vai à AFC), de 1976/77 a 2023/24. São as 26 temporadas da lista de campeões da RSSSF (`paleschamp.html`, seção "West Bank League"), 23 com campeão. Decisões do Guilherme de 23/12:
   - 1986/87, 2005/06 e 2023/24 sem campeão; o Markaz Tulkarm de 2005/06 (ogol e Wikipédia) só na observação;
   - a RSSSF vale nas divergências da Wikipédia: 1979 e 1980 entram; o 2º título de 1986, 1999 e 2000 não entram;
   - os rótulos são os da RSSSF ("1984", "1985/86");
   - ficam fora Gaza, o Palestine Championship de 1996 a 2002, o Mandato, as copas, a 2ª divisão e a 2026/27.
   País novo: PLE. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesp/`: a lista de campeões, a `palesfound.html` (datas de fundação) e as páginas de temporada. A temporada sai do título da página: `pales2019.html` é a 2018/19 e `pales06.html` a 2005/06. A página traz todo o futebol do ano, e a liga é o trecho entre o título dela e o da seção seguinte (`ler_rsssf.trecho`: INICIO e FIM; nas páginas com índice, vale a 2ª ocorrência do título). Nenhuma página tem os autores dos gols.
   - ogol "liga-da-palestina" (id 2999; é a liga da Cisjordânia): jogos em 2014/15 e de 2017/18 a 2023/24 (`fontes.OGOL_ID`, pelo rótulo do seletor). As edições de 2005/06 a 2013/14, 2015/16 e 2016/17 vêm vazias. Cache em `data/cache/ogol-ple-1/`.
   - Wikipédia em inglês: o artigo da liga, as temporadas (tabela de 2008/09 a 2021/22 e de 2023/24, sem matriz) e os clubes, em `wikipedia/clubes/`.
   Modelo: `mng-1` (copiado e enxuto: sem `parte2.py`, sem autores). O que a liga tem de diferente:
   - por período:
     - só o que a página tem (`importar.PARCIAL`): os 5 primeiros com os pontos (1976/77), os 2 primeiros (1979), a ordem dos 12 (1981/82), os 3 primeiros (1984, 1985/86 e 1986/87, esta na parada da Intifada) ou só o campeão (1980, 1997 e 2006/07);
     - 2005/06: 7 rodadas de um turno único de 22 clubes e a tabela parcial, que fecha;
     - só a tabela: 2010/11 e 2011/12;
     - todos os jogos: 2008/09 (22 clubes em turno único, com o desempate pelo 10º lugar na fase "Desempate do 10º lugar"), 2009/10 e de 2012/13 a 2022/23;
     - 2023/24: 4 rodadas e a tabela do abandono;
   - a página de 2008/09 repete a tabela e o desempate no fim: os repetidos saem (`fontes.rsssf_jogos`);
   - notas de jogo dado que continuam na coluna da direita da linha de baixo (`CONSERTA_TEXTO`, 5 casos);
   - linha de jogo sem placar (" - ") não é título de seção (`ler_rsssf.NAO_TITULO`);
   - anulados fora e o jogo de novo dentro; "result stood" com o placar; o resto do jogo abandonado ("[remaining time]", "[second half]") com o placar final;
   - W.O. da RSSSF sobre o placar de campo do ogol: é o caso que faz o ogol errar o campeão de 2018/19 (Markaz Balata 2-1 em campo, dado 0-3);
   - `OGOL_DIVERGE`: 3 placares em que fica a RSSSF (2018/19, 2022/23 e 2023/24, este com o mando trocado no ogol);
   - `TABELA_RSSSF`: as diferenças das tabelas da Wikipédia (2008/09, 2009/10, 2011/12 e 2017/18); as de 2015/16 e 2023/24 são de antes do fim e não conferem;
   - identidade (`clubes_ple.py`):
     - Shabab Al-Dhahiriya = Al-Thahriyeh;
     - Taraji Wadi Al-Nes = Wadi Al-Neiss;
     - Markaz Shabab Al-Am'ari = Shabab Al-Am'ari;
     - Mosaset Al-Bireh = Al-Bireh = Al-Bireh Institute = Mu'assassat al-Bireh;
     - Duwwara = Shabab Dura;
     - Markaz Tulkarm ≠ Thaqafi Tulkarm; Shabab Al-Khalil ≠ Ahli Al-Khalil;
     - a confirmar: Silwan (a fundação de 1992 x o título de 1976/77), Al-Bireh Group, Shabab Azzaririya e "Al-Islam" (2005/06) = Islami Bethlehem.

35. **Brunei (`bru-1`): no GitHub (696ad3e7, 23/12)** (teste de carga OK: 24 edições, 1.396 jogos, 42 clubes novos). Escopo na seção 7: opção A, de 1984 a 2025/26, as 24 edições da lista de campeões da RSSSF (`bruneichamp.html`, 21 títulos e 3 abandonadas). Decisões do Guilherme de 23/12: rótulos da RSSSF nos anos antigos (1984, 1985/86), com os da Wikipédia na observação; a seletiva de 2011/12 fica fora; 2011, 2020 e 2021 sem campeão, com a tabela do abandono; 2009/10 da FFBD conta; Brunei Muara (1985/86) e Kuala Belait (1988) como clubes próprios. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesb/`: a lista e as páginas de temporada; a temporada sai do título (`rsssf/paginas.json`; `brunei2025.html` é a 2024/25).
   - ogol "liga-brunei" (id 2872): jogos em 2014, 2017/18, 2018/19, 2020, 2021, 2023, 2024/25 e 2025/26 (`fontes.OGOL_EDICAO`; as edições de 2002 a 2013, 2015 e 2016 vêm vazias).
   - Wikipédia: os artigos "Brunei Premier League" e "Brunei Super League" (campeões, pódio, artilheiros), as temporadas (tabela; matriz só em 2025/26, `wiki.matriz`) e os clubes (`wikipedia/clubes/`).
   Modelo: `bhu-1`, com o `ler_rsssf.py` refeito para as páginas do Brunei. O que a liga tem de diferente:
   - o trecho da liga em cada página sai de `ler_rsssf.TRECHO` (começo, n-ésima ocorrência, fim); de 2009/10 em diante o título aparece primeiro no índice do topo;
   - por período:
     - só o campeão: o playoff dos campeões distritais (1984 a 1993, `importar.SO_CAMPEAO`);
     - em fases (`parte2.py`): 2002 e 2003, 1ª fase em dois grupos e 2ª fase sem os pontos. Em 2002 só os resultados conhecidos, e a classificação dos 8 primeiros pela tabela da Pelita Brunei no artigo da Wikipédia. Em 2003 o grupo do jogo sai das tabelas;
     - tabela e todos os jogos de 2004 a 2025/26 (2016 e 2023 sem o returno);
   - datas sem o ano: `ler_rsssf.JANELA` (mês de começo de cada temporada que cruza o ano); datas incertas ("[Jul 30?]", "[Jun 21,22]") ficam com a nota; a data depois de linha em branco abre rodada desconhecida (2003);
   - notas que continuam na linha de baixo ou na coluna da direita da data seguinte: `ler_rsssf._continua`, e `CONSERTA_TEXTO` em 2005/06;
   - anulados de quem desistiu ficam fora (2005/06 DPMM, 2007/08 Kasuka, 2014 Majra); jogos sem placar (bt, -, n/p, abd) na observação; jogo completado depois ("remaining 33'") com o placar final;
   - autores (RSSSF, 2007/08 e 2009/10): "1-0" no lugar do minuto, "~55", "(og)", "(2)"; `AUTORES_FORA` para os que não dá para separar;
   - mando: a lista repete o mandante em 10 pares (observação da edição); casamento com o ogol pela rodada e depois pela data (até 200 dias); em 2014 só na mesma rodada (`RODADA_ESTRITA`);
   - identidade (`clubes_bru.py`):
     - MS ABDB = Army = Armed Forces (campeão de 1984);
     - MS PPDB = MS PDB = Police Forces;
     - IKLS-MB5 = IKLS; BSRC = Brunei Shell; Kuala Belait FC = Kuala Belait FT;
     - DPMM (8796 do banco) e DPMM II (time B) separados;
     - Persatuan AKSE ≠ AKSE Bersatu;
     - Najip I-Team ≠ Bakes (compra; a confirmar);
     - Kasuka de antes = o de agora (a confirmar);
     - Tabuan Muda (seleção de base) como clube.

36. **Laos (`lao-1`): no GitHub (833110ad, 23/12)** (teste de carga OK: 34 edições, 1.213 jogos, 56 clubes novos). Escopo na seção 7: opção A, de 1990 a 2025/26, as 34 edições da lista de campeões da RSSSF (`laoschamp.html`). Entram a L-League, a Lao League, a Lao Premier League e a Lao League 1. Decisões do Guilherme de 23/12: 1993, 1995 e 1997 com dois campeões (D-07; o principal é o do torneio de Vientiane); 1999 sem edição; 1998 e 2000 com o campeão da lista e nota; os rótulos 2005/06, 2006/07 e 2008. Ficam fora 2009, as copas, a 2ª divisão e a 2026/27. País novo: LAO. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesl/`: 28 páginas de temporada, com a temporada pelo título (`laos08.html` é a "League 2008", `laos2025.html` a 2024/25).
   - ogol "liga-do-laos" (id 2303): jogos em 2013 a 2015, 2017 a 2020 e de 2023 em diante; o rótulo é o ano final (`fontes.OGOL_EDICAO`).
   - Wikipédia: tabelas, matrizes em 2004, 2019, 2020 e 2025/26, e os artigos dos clubes.
   Modelo: `bhu-1` (copiado e enxuto, sem o `parte2.py`). O que a liga tem de diferente:
   - **por período:**
     - só o campeão: 1990 a 1998 e 2000 (`SO_CAMPEAO`; 1991 e 2000 com o vice);
     - o pódio e a final: 2001 (`PODIO`, a National Club Championship);
     - o campeão e jogos soltos: 2002, 2003, 2005/06, 2006/07 e 2008 (`COM_JOGOS`; as tabelas parciais em tabelas_publicadas);
     - 2010 só com a ordem do "Final Ranking" e os números do campeão (`ORDEM`);
     - 2011 com a tabela sem os gols; 2012 com a tabela e 8 jogos;
     - todos os jogos: 2004, 2005 e de 2013 a 2025/26;
     - 2021 abandonada, sem campeão, com a tabela do abandono;
   - **trecho da liga:** de 2010 em diante pelo índice do topo da página; antes pelo `ler_rsssf.TRECHO`. O índice de 2022 tem "Cup Cup", e sem a correção a copa entrava na liga (`CONSERTA_TEXTO`);
   - **datas:** as incertas ("[Oct 23?]", "[Jan 5,6]", "[Jun 6-14?]", "[tba]") deixam o jogo sem a data, com o texto na observação (`ler_rsssf.INCERTA`). Os resultados "Inferred Results" de 2005 ficam com nota. A 14ª rodada de 2023 é de 2 de julho (a RSSSF dá 2 de abril);
   - **jogos especiais:**
     - jogos sem placar, o "abd" e o adversário incerto ("MIC/Ezra", 2008) ficam fora, na observação;
     - os replays (2014, 2017) e o jogo completado no dia seguinte (2019) entram com o placar final;
     - um awd em 2005;
     - as rodadas de 2006/07 e 2011 são falsas (`fontes.SEM_RODADA`);
   - **mando:** a RSSSF repete o mesmo clube na frente em 37 pares de 2004, 2005, 2008, 2014 e 2015. Troca só com o ogol no mesmo placar (`importar.mando_repetido`, 3 jogos); nos outros fica a ordem da RSSSF, com nota;
   - **autores:** 3 jogos de 2003 e 1 de 2010, com o minuto solto do mesmo autor ("Chalana Luang-amath 73, 74, 90");
   - **identidade** (`clubes_lao.py`, D-29 a):
     - Lao Army = Army; Bank of Laos = Banks; Yotha = MCTPC = Telecom and Transportation = MPWT (4 títulos); Lao Police = NPS = MPS;
     - FC Chanthabouly = Lao Toyota; Ministry of Information and Culture = National Radio = LJA;
     - Lanexang United = Lao Lane Xang = Laolangxang = Lanexang Intra; Savan United = Savannakhet FC (2014) = Savan FC;
     - SHB Vientiane = SHB Champasak; Champasak Avenir = IDSEA Champasak United = Champasak FC; Viengchanh = Mazda Laos GB; Master 7 = BIS Master;
     - Vientiane FC = Vientiane Capital (do agente, a confirmar: o escopo os separava);
     - à parte: Vientiane Municipality, CSC Champa, Savannakhet FC (2025/26), TIP Savan, Luang Prabang United x Luang Prabang FC, as seleções de província;
     - "(Laos)" em Eastern Star e Education Ministry.

37. **Macau (`mac-1`): no GitHub (04914df9, 23/12)** (teste de carga OK: 42 edições, 1.847 jogos, 44 clubes novos). Escopo na seção 7: opção A, de 1984/85 a 2026, os 41 títulos da lista de campeões da RSSSF (`macaochamp.html`) mais 2020 não oficial. Decisões do Guilherme de 23/12:
   - fora os 9 campeões soltos de antes de 1984;
   - 2020 ("Macau Cup - 1a Divisão") não oficial, com o Benfica em 1º, sem título;
   - as temporadas de ano único com esse ano (2005, 2006, 2007, 2009 ... 2019);
   - 1993/94 com o Negro Rubro campeão.
   País novo: MAC. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesm/`: uma página por ano de 1999/00 em diante, com todo o futebol de Macau. A temporada sai do título; a `macao09.html` ("Macao 2008/09") é a liga de 2009 (`ler_rsssf.ARQUIVO_EXTRA`). A `macao2020.html` não é ligada pela lista e vem pelo `EXTRA` do `baixar_rsssf.py`.
   - ogol "liga-de-elite-macau" (id 940): jogos de 2007/08 em diante. O rótulo "2008" é a 2007/08; os 4 jogos de jan/2007 dessa edição são de 2008 (`fontes.ogol`).
   - Wikipédia em inglês: a lista de campeões; as temporadas de 2009 a 2022 e 2024 (tabela; matriz por mando em 2009-2011, 2019-2022 e 2024; caixas em 2014-2016 e 2018); os clubes em `wikipedia/clubes/`. A Wikipédia em português dá o vice de 2000 em diante.
   Modelo: `mdv-1` (copiado), com o `edicao_podio` do `mng-1` simplificado para as edições só com o campeão. O que a liga tem de diferente:
   - a liga é lida só no trecho dela (`edicoes.FASES`: regex "ini"/"fim", "n" = 2 quando o título aparece antes no índice da página, de 2010 em diante);
   - por período:
     - só o campeão: 1984/85 a 1998/99;
     - parciais (`importar.PARCIAIS`): 1999/00 (tabela final com V/E/D só do 1º e 1 jogo); 2001/02 (tabela final e 34 jogos); 2002/03 (tabela da 11ª rodada, topo da final e 13 jogos); 2003/04 (tabela de 14/03 e 21 jogos, sem classificação final: `SEM_CLASSIFICACAO`, vice em `explicacoes.VICE`);
     - todos os jogos: 2000/01 e 2005 a 2026;
   - 2024 e 2025: fase regular (turno único de 10) e fase final em dois grupos de 5, com os pontos levados (tipo "acumulada", como o tjk-1);
   - resultados sem placar ("lt", "bt", "drw", "[inferred]") ficam como jogos sem placar, com o vencedor (`fontes.rsssf_fase`; `importar.tabela` conta o resultado sem os gols). Os 3 W.O. de 2006 ("[*16] w/o goals") estão em `WO_SEM_GOLS`;
   - datas vagas ("[Dec 2,3]", "[Feb 8?]", "[dates?]", "[Dec]") deixam o jogo sem data, com a nota (`ler_rsssf.DATA_VAGA`);
   - tabelas incompletas da RSSSF (só pontos, sem gols, V/E/D só do 1º): `ler_rsssf.TABELA_SO_GOLS`, `TABELA_SEM_GOLS` e `TABELA_SO_PONTOS`;
   - autores com o placar no lugar do minuto ("Lee 1-1", "0-3") e "~1": gol sem minuto (`ler_rsssf._lado`). A nota "[NB: ...]" embaixo do jogo vai para a observação;
   - correções com prova: `CONSERTA_TEXTO` (autores partidos, 2007/08); `OGOL_CORRIGE` (o ogol de 2022 troca Benfica e CFB Macau em todos os jogos); `JOGO_CORRIGE` (mando dos 2 Benfica x Must IPO do grupo do título de 2024, pelo ogol e pela matriz); `DATA_CAIXA` (10ª rodada de 2016);
   - jogos interrompidos e completados depois ("[remaining time]", 2014 e 2023) com o placar final;
   - identidade (`clubes_mac.py`):
     - Must IPO = Chao Pak Kei;
     - Ka I = Windsor Arch Ka I = Tak Chun Ka I;
     - Serviços de Alfândega = Polícia Marítima e Fiscal;
     - Artilheiros = Pau Peng;
     - Polícia de Segurança Pública = Polícia;
     - Benfica de Macau, Sporting de Macau e FC Porto de Macau com "de Macau";
     - as seleções de base (sub-18 a sub-23, 2006-2011) e o MFA Development num clube só (a confirmar).

38. **Afeganistão (`afg-1`): no GitHub (a669f0df, 23/12)** (teste de carga OK: 37 edições, 481 jogos, 48 clubes novos). Escopo na seção 7: opção A, 37 edições, a lista inteira da RSSSF (`afghchamp.html`). Decisões do Guilherme de 23/12:
   - a liga de Cabul conta como 1ª divisão de fato de 1946 a 2011, só nos 22 anos com campeão conhecido, quase sempre só com o campeão;
   - 1997/98 com o Maiwand CSC; a pretensão do Pamir na observação; sem edição de 1999 a 2002;
   - os anos desconhecidos e os não disputados (2008, 2023) sem edição;
   - 2021 com o Sorkh Poshan campeão e o Istiqlal vice (Wikipédia), com 5 jogos;
   - rótulos da RSSSF ("2024/25", "2025");
   - 2026 entra;
   - a liga de Cabul de 2012 em diante fica fora.
   País novo: AFG. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesa/`: a temporada sai do título. A `afgh2025.html` é a 2024/25, a `afgh2026.html` a 2025 e a `afgh2026b.html` a 2026. Das páginas da liga de Cabul só 1984, 2006, 2007, 2009 e 2010 têm alguma coisa da liga.
   - ogol "liga-afeganistao" (id 2291): 2012 a 2020 e 2022 (em 2016 e 2017 só o mata-mata). O endereço leva o nome da edição (`baixar_ogol.py` próprio). Cache em `data/cache/ogol-afg-1/`.
   - Wikipédia em inglês:
     - as temporadas: tabelas em wikitext em 2007 e de 2012 a 2015, "sports table" depois; caixas de jogo de 2012 a 2020, 2022 e 2024, com autores em parte; a matriz de 2024/25;
     - a lista de campeões e vices da ACL;
     - os clubes, em `wikipedia/clubes/`.
   Modelo: `bhu-1` (a estrutura), com o `wiki.py` do `mdv-1` (mais tabelas em wikitext). O que a liga tem de diferente:
   - três ligas sem clube em comum, cada uma com sua função em `importar.py`:
     - `edicao_cabul`: só o campeão; o pódio de 1984 (`PODIO`); a tabela de 2007, sem jogos e sem fase; o campeão e os jogos conhecidos em 2006 e 2010;
     - `edicao_apl`: grupos de 4 e mata-mata, com ida e volta nas semifinais de 2013 a 2017 e disputa do 3º lugar até 2017. A classificação segue o mata-mata e depois a fase de grupos, com os números da fase de grupos;
     - `edicao_acl`: tabela única; turno único até 2025, dois turnos em 2026;
   - jogos anulados fora:
     - 2013: Shaheen 3-1 Oqaban, jogado de novo;
     - 2024/25: os 9 jogos do MGM Khadim, excluído; a tabela fica com 11 clubes;
   - 2012: a RSSSF lista os jogos dos dois grupos juntos por rodada; o grupo de cada jogo sai das tabelas;
   - 2013: o mando dos jogos de volta das semifinais vem do ogol (`JOGO_CORRIGE`), e as posições 3 e 4 do grupo 1 foram consertadas (`CONSERTA_TEXTO`);
   - notas de desempate da RSSSF: "[3-1]" e "[2 1 0 1 3-3 3]" em 2025 e 2026. Em 2024/25 os colchetes são os resultados anulados contra o Khadim, e não o confronto direto;
   - o ogol de 2022 chama o Atalan Club de "De Maiwand Atalan" (`fontes.OGOL_NOME`);
   - identidade (`clubes_afg.py`):
     - Feruzi = Kabul Bank FC;
     - Ordu de Cabul = Urdo;
     - Seramiasht = Red Crescent Society (2003);
     - Maiwand de Cabul = Maiwand CSC;
     - Sorkh Poshan = Sorkh Poshan Khafi;
     - Maiwand de Helmand = Esmat Laghmani;
     - Khadim = MGM Khadim; Wahidy = Jawanan Wahidy;
     - a confirmar: Shiva = Shiwa (1984); o Toofan Herat (= Sarrafan) à parte do Toofan Harirod; o Ariana Khost à parte do Ariana de Cabul;
     - nomes com "de Cabul", "de Helmand" e "de Laghman" onde o nome se repete.

39. **Nepal (`nep-1`): no GitHub (9cc9eef7, 23/12)** (teste de carga OK: 45 edições, 1.445 jogos, 34 clubes novos). Escopo na seção 7: opção A, só a Martyr's Memorial A-Division League (a liga de Kathmandu, a 1ª divisão de fato, como em Bangladesh e no Butão), de 1954/55 a 2023, as 45 edições da lista de campeões da RSSSF (`nepalchamp.html`, "Number of Titles (45)"). Decisões do Guilherme de 23/12:
   - 1974: New Road Team campeão, com o Ranipokhari da Wikipédia na observação;
   - 2023: a tabela do campo (Three Star 1-0 Jawalakhel), com a nota das decisões de 2025 e 2026; o campeão não muda;
   - ficam fora a National League e a Nepal Super League (franquias), as copas, a B e a C Division e a 2026/27.
   País novo: NEP. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesn/`: a lista de campeões, as páginas de temporada e a lista de fundação `nepalfound.html`. A temporada vem do rótulo da lista, não do título da página: "Nepal 2003/04" é a liga de 2003; "Nepal 1996/97" é a de 1997. Ver `ler_rsssf.ARQUIVO`. O trecho da liga vem de `ler_rsssf.TRECHO`;
   - ogol "liga-nepal" (id 2036): só há jogos de 2018/19 em diante; o rótulo "2017/18" é a 2018/19 (`fontes.OGOL_EDICAO`). O endereço leva o nome da edição;
   - Wikipédia: o artigo da liga (campeões e artilheiros), as temporadas (tabela; matriz de 2021/22 e 2023) e os clubes (`wikipedia/clubes/`).
   Modelo: `bhu-1`, com o `ler_rsssf.py` refeito (autores no formato do Nepal). O que a liga tem de diferente:
   - por período:
     - só o campeão: 29 edições (de 1954/55 a 1980, de 1982 a 1984, de 1986 a 1995 e 1998);
     - campeão e vice com os pontos: 1981/82;
     - a ordem dos 4 primeiros: 1985;
     - só a tabela: 1997 e 2011;
     - tabela e todos os jogos: 2000, 2003, 2005/06, 2006/07, 2010 e de 2018/19 a 2023;
   - em fases (`parte2.py`): 2004, 2012/13 e 2013/14. A primeira fase em turno único, depois a Super League dos primeiros, com os pontos levados. A classificação é a Super League e, depois, os outros pela primeira fase;
   - datas: em 2000 só o intervalo da rodada ("[May 3-5]"), e os jogos ficam sem data;
   - autores (2000, 2003, 2004 e 2010):
     - os lados separados por ";" ou " - ";
     - "Name 12, 42", "29og", "62pen", "(2)", "1-0" no lugar do minuto;
     - com "or", "?" ou "not known", vão para gols_texto;
   - 2010: o jogo interrompido e completado no dia seguinte entra uma vez (`JOGO_FORA` + `JOGO_CORRIGE`);
   - 2023: o jogo dado ("awd") fica com o placar de campo (`explicacoes.CAMPO`). A tabela é a de 11/06/2023 (`importar.TITULO_TABELA`). O ogol erra 6 placares, e a matriz da Wikipédia confirma a RSSSF;
   - mando: a liga é jogada no Dasharath, e a lista da RSSSF repete o mandante em vários pares;
   - 1997: os pontos da RSSSF não fecham em 2 clubes (`TABELA_RSSSF`);
   - identidade (`clubes_nep.py`):
     - Nepal Police Club = Mahendra Police = "Police Force" (a confirmar);
     - Tribhuvan Army Club = Nepal Army = "Army XI" (a confirmar);
     - Sankata Club = Sankata Boys Sports Club;
     - APF FC = Gyanendra APF Team;
     - Himalayan Sherpa = Yeti Himalayan Sherpa;
     - nomes sem o patrocínio (Iceberg, Mahindra, Nabil, NIB, Samsung, Kathmandu Mall);
     - Annapurna Club, Friends Union e Brigade Boys à parte.

40. **Timor-Leste (`tls-1`): no GitHub (a828b944, 23/12)** (teste de carga OK: 8 edições, 371 jogos, 16 clubes novos). Escopo na seção 7: opção A, só a liga nacional atual, de 2016 a 2026. São as 8 edições da contagem "Number of Wins (8, since 2015)" da RSSSF (`oosttimchamp.html`) e da Wikipédia: 2016, 2017, 2018, 2019, 2021, 2023, 2025 e 2026. Decisões do Guilherme de 23/12:
   - a Faze Apuramentu (dez/2015 a jan/2016) fica fora, e a edição se chama "2016";
   - a Copa FFTL (2020 e 2024) fica fora; 2020, 2022 e 2024 ficam sem edição;
   - a colônia (1973 e 1974) fica fora.
   País novo: TLS. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tableso/`, com `ler_rsssf.ARQUIVO` fixo: a de 2021 é a `oosttim2022.html` (título "East Timor 2021"), e a `oosttim2021.html` não existe.
   - ogol "liga-timor-leste" (id 2734): as 8 temporadas completas. Os rótulos 2006, 2010, 2011 e 2020 não são a liga.
   - Wikipédia: a tabela e a matriz da 1ª divisão. Os artigos de 2016, 2021, 2025 e 2026 trazem também a 2ª divisão: o trecho vai até "Segunda Divisão" (`wiki.FIM_1A`). Os de 2017 e 2018 incluem a tabela do artigo "<ano> LFA Primeira", baixado em `temporadas/<ano>_tabela.txt` (como o de 2019). O de 2023 dá 404.
   - Artilheiros: a tabela "Top scorers" do artigo da Primeira Divisão.
   Modelo: `phi-1` (copiado e simplificado, sem `parte2.py`, porque todas as edições são de tabela única).
   O que a liga tem de diferente:
   - Trecho da Primeira na página (`ler_rsssf.trecho`): do último título "... Primeira Divisaun" até a competição seguinte (Segunda Divisaun, Taça 12 de Novembro, Supertaça). Em 2016 a Faze Apuramentu vem antes e fica fora.
   - Jogos especiais:
     - "awd" com a nota partida na linha da data (2023, Benfica Laulara x Karketu, 0-5; `CONSERTA_TEXTO`) e -3 pontos no `ajuste_pontos`;
     - "abd" e depois o resto do jogo ("[remaining 22']" em 2019, "[second half]" em 2026): um jogo só, com o placar final e a nota de `explicacoes.COMPLETADO`;
     - "-. ... withdrew" sem números (Boavista em 2021, Lalenok em 2023): fora da classificação.
   - Data com o mês trocado: "[Jan 21]" em 2026 vira "[Jun 21]" (`CONSERTA_TEXTO`; o ogol confirma).
   - Formatos: turno e returno com 8 clubes (2016 a 2019); turno único com 7, 9 e 10 clubes (2021 em diante), com folga ("bye"). Em 2025 e 2026 o desempate é pelo confronto direto (as notas da RSSSF vão na observação da linha).
   - Mando (`importar.mando_ogol_wiki`, a regra do phi-1): em 2025, 1 jogo com o mando do ogol e da Wikipédia (DIT 1-2 Ponta Leste). Os mandos sem prova ficam em `explicacoes.DIVERGENCIA` (2017 e 2026).
   - A matriz da Wikipédia tem erros (2018, 2019, 2025) que o ogol desmente: vão em `TABELA_RSSSF`.
   - Identidade (`clubes_tls.py`):
     - Boavista Timor-Leste = Carsae FC;
     - Coração = Atlético Ultramar = Atlético Ultramar/Coração;
     - Benfica Laulara (SLB) não é o Sport Dili e Benfica;
     - Porto Taibesse = Taibessi = Taibesi;
     - "Benfica Laulara", "Académica de Dili", "Boavista Timor-Leste" e "Santa Cruz de Dili" porque Benfica, Académica, Boavista e Santa Cruz já existem no banco.

41. **Sri Lanka (`sri-1`): no GitHub (c7c8569f, 23/12)** (teste de carga OK: 35 edições, 2.152 jogos, 50 clubes novos).

Escopo na seção 7: opção A, de 1985 a 2021/22, as 35 edições da lista de campeões da RSSSF (`srilankachamp.html`).
- A Colombo Football League (1985 a 1988) conta como 1ª divisão.
- Decisões do Guilherme de 23/12:
  - a Super League 2026 fica fora até acabar;
  - rótulos: o ano civil em 2002, 2007, 2008, 2009 e 2021 (o rótulo da RSSSF na observação); nas outras, o da lista ("2003", "2013", "2015");
  - 1988 com o Old Bens campeão, com a nota do York SC;
  - o Champions of Champions fica fora.
- Fora: os anos não disputados, a I-League 2025, a Champions League desde 2021/22, o Segment B, as copas e as ligas regionais.
- País novo: SRI.
- Recado no fim de `docs/coleta/pedidos-asia.md`.

Fontes:
- RSSSF em `tabless/`: as 27 páginas que a lista liga, com a temporada pelo rótulo da lista (`ler_rsssf.ARQUIVO`: "1988/89" = 1989, "2003/04" = 2003, "2012/13" = 2013, "2015/16" = 2015), e a `srilankafound.html` (datas de fundação).
- ogol "liga-sri-lanka": só há jogos em "2011" = 2010/11, "2012" = 2011/12, "2018" = 2017/18 (com o ano errado em janeiro), "2019" = 2018/19 e "2021" (`fontes.OGOL_EDICAO`).
- Wikipédia: a lista de campeões, com os vices e os artilheiros; as temporadas, com a tabela, a matriz de 2016/17 e 2021 e as caixas de 2021; os clubes em `wikipedia/clubes/`.

Modelo: `nep-1` (copiado), com o `ler_rsssf.py` e o `parte2.py` reescritos. O que a liga tem de diferente:
- **Trecho da liga em cada página:** `ler_rsssf.TRECHO` (uma fase) ou `parte2.FASES` (várias). O começo pode ser a 2ª ocorrência, porque as páginas de 2009/10 em diante abrem com um índice.
- **Por período:**
  - só o campeão: 1986, 1987, 1990, 1992 a 1995, 1997 e 1999/00; o campeão e o vice: 1991;
  - só a tabela: 1985 (sem os gols, 2 pontos por vitória) e 2011/12 (os jogos do ogol);
  - tabelas parciais digitadas (`explicacoes.MANUAL`): 1996, 2001/02, 2002 e 2003, com jogos parciais (também em 2000/01);
  - completas: 2004/05, 2005/06 e 2006/07 (só o Segment A), 2010/11, 2014/15, 2017/18, 2018/19 e 2021.
- **Em fases (`parte2.py`):**
  - 1988: dois grupos e a final;
  - 1989: dois grupos em tabela de confrontos (`parte2.cruzada`), semifinais e final;
  - 1997/98: grupos, com o B só com os 2 primeiros (`GRUPO_PARCIAL`), e o quadrangular;
  - 1998/99: a liga, as semifinais e a final;
  - 2007, 2008 e 2009: dois grupos, semifinais e final;
  - 2013: dois grupos de 10, quartas, semifinais e final;
  - 2015 e 2016/17: grupos e Super 8 (em 2015 com o bônus em ajuste_pontos).
  - O grupo de cada jogo sai das tabelas.
- **Leitura da RSSSF:**
  - data incerta ("?", "Aug 16,17", "Nov") deixa o jogo sem data, com o texto na observação;
  - a nota que continua na coluna da direita das linhas de baixo fica no jogo que a abriu;
  - "awd" com "awarded 2-1 to X" ou "awarded to X" (o vencedor sem placar);
  - "bt", "lt", "drw", "-", "ppd" e "abd" ficam fora, na observação;
  - 1997/98: os pênaltis da final por `CONSERTA_TEXTO`.
- **2002:** a lista "[Dec ?]" repete jogos (`REPETIDOS`), e há dois pares contraditórios (`JOGO_FORA`).
- **Anulados:** o Don Bosco de 2015 e o Super Sun de 2018/19 (`fontes.ANULADOS`).
- **2010/11:** a RSSSF dá duas tabelas; fica a segunda.
- **2021:** os autores vêm das caixas da Wikipédia; a matriz não tem o mando (`MATRIZ_SEM_MANDO`).
- **Identidade (`clubes_sri.py`):**
  - Defenders FC = Army; Blue Eagles SC (Colombo) = Air Force (o "Sri Lanka SC" do ogol); Navy Sea Hawks FC = Navy;
  - Sri Lanka Police SC = Police; Civil Security SC = Nandimithra; Matara City SC = Matara SC;
  - dois York SC: o de Colombo (1985 a 1989) e o de Kandy (1996 em diante, o de 1996 a confirmar);
  - a cidade entre parênteses em Renown, Don Bosco, Victory, Red Star, Crystal Palace, Blue Eagles e Municipal.

42. **Iêmen (`yem-1`): no GitHub (ec9feac4, 23/12)** (teste de carga OK: 26 edições, 2.524 jogos, 52 clubes novos).
   Escopo na seção 7: opção A, só a liga do Iêmen unificado, de 1990/91 a 2023/24. São as 26 edições da lista de campeões da RSSSF (`yemenchamp.html`, "25; since 1990"): os 25 campeões e 2014/15, abandonada, sem campeão, com a tabela do abandono.
   Decisões do Guilherme de 23/12:
   - 2025/26 (suspensa desde 04/10/2026) fora;
   - 2019/20 (YFA Tournament) oficial, em duas fases;
   - rótulos da RSSSF ("2002", "2005", "2006", "2007", "2019/20", "2021"), com o da Wikipédia na observação;
   - os jogos anulados dos excluídos fora (Áden em 2021; Al-Saqr e Al-Taliya de Taiz em 2023/24);
   - o desempate do título de 2011/12 em fase própria;
   - os títulos do Norte e do Sul só na observação da competição.
   Fora: Áden colonial, as copas, as ligas regionais e a repescagem. País novo: YEM. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesy/`: a temporada sai do título da página, em `rsssf/paginas.json`. A `yemen2022.html` ("Yemen 2021/22") é a liga de 2021 (`ler_rsssf.ARQUIVO_EXTRA`).
   - ogol "campeonato-do-iemen" (id 3339): só há jogos nas finais de 1999/2000 e de 2019/20, em 2021 (rótulo "2020/21", `fontes.OGOL_ROTULO`) e em 2023/24; as outras edições vêm vazias. Cache em `data/cache/ogol-yem-1/`.
   - Wikipédia em inglês: a lista de campeões do artigo da liga (vice, 3º e artilheiro até 2011/12, em `campeoes.py`), as tabelas das temporadas (sem matriz) e os artigos dos clubes.
   Modelo: `syr-1` (copiado). `parte2.py` para 1990/91, 1999/00, 2019/20, 2021 e 2023/24. O que a liga tem de diferente:
   - por período:
     - só a tabela, com 1 ou 2 resultados soltos ("Known Result", "Final Round"): 1991/92 a 1996/97;
     - 1997/98 com 7 jogos; 2010/11 sem jogos; 2011/12 só com o desempate do título;
     - jogos incompletos: 1998/99, 2000/01 (119 de 240) e 2002, com os sem placar ("-", "ppd") fora;
     - a maior parte das rodadas só com o intervalo dos dias até 2003/04;
     - autores em 2002/03 (em parte), 2003/04 e 2005;
     - 2 pontos por vitória até 1993/94;
   - em fases:
     - 1990/91: 4 grupos só com as tabelas, semifinais, 3º lugar e final em ida e volta;
     - 1999/2000: 2 grupos e o playoff do título;
     - 2019/20: a fase classificatória regional (8 grupos por cidade, só as tabelas, e os desempates do 1º lugar sem data) e a fase final de Seiyun;
     - 2021 e 2023/24: 2 grupos e o mata-mata ("Golden Square" em 2023/24);
     - o grupo pelo título da RSSSF ("Group Aden 1");
   - desempates como fase própria: o do título (2011/12) e o do 2º lugar (2007/08);
   - repescagens internas fora (1999/00, 2005, 2007, 2021), com os rebaixados em `parte2.REBAIXADOS`;
   - excluídos sem números (" -.Al-Saqr (Taizz)   excluded"): `ler_rsssf.EXCLUIDO`, saem da tabela com nota;
   - nomes abreviados com a cidade numa letra ("Wahda S", "Sha'ab I", "Ahli H", "Tadamun S" = Shabwa, "Sha'ab H" = Hadramaut). `clubes_yem.chave` separa a letra, e `_sem_cidade` resolve "Ahli" e "Wahda" sem cidade pela temporada;
   - a lista da RSSSF repete o mandante nos dois jogos do par (44 pares, 28 em 2002/03), sem matriz para decidir: fica a lista, com nota (`importar.mesmo_mando`);
   - identidade (`clubes_yem.py`):
     - Al-Yarmuk Al-Rawda = Al-Yarmouk (Sanaa);
     - Al-Shula = Al-Shoala; 22 May = May 22;
     - Al-Tadamun Hadramaut = Al-Tadamon (Mukalla);
     - Al-Ahli de Hodeida ≠ Al-Hilal de Hodeida (a Wikipédia liga um ao outro, um erro; o ogol de 2021 chama o Al-Hilal de "Al Ahli Hudayda", em `OGOL_CORRIGE`);
     - a confirmar: Al-Samoon, Al-Salam de Al-Garfa e os clubes "(Iêmen)" da fase regional de 2019/20.

43. **Paquistão (`pak-1`): no GitHub (e755b474, 23/12)** (teste de carga OK: 62 edições, 2.410 jogos, 73 clubes novos). Escopo na seção 7: opção A, as 62 edições numeradas da lista de campeões da RSSSF (`pakichamp.html`), em duas partes no mesmo pacote: parte 1 com a liga (National A Division Football League 2004, Pakistan Premier League até 2021/22: 13 edições, 2.132 jogos); parte 2 com o National Football Championship de 1948 a 2003 (49 edições, 278 jogos). Decisões do Guilherme de 23/12: as 4 edições que a PFF não reconhece (1989-1, 1992/93, 1993/94, 1994) oficiais com nota; 1975, 1989 e 1997 com dois rótulos ("1975-1", "1975-2"); seleções de província e de divisão como clubes, com as cores juntas; East Pakistan, Dacca e Chittagong com país BAN; 1948 Sindh Red campeão; 2018/19 KRL campeão; 2021/22 sem campeão. Fora: copas, 2ª divisão, ligas de cidade, National Games. País novo: PAK. Recado no fim de `docs/coleta/pedidos-asia.md`.
   Fontes:
   - RSSSF em `tablesp/`: a liga e o campeonato lidos só no trecho de cada página (`ler_rsssf.TRECHO`: arquivo, título que abre e que fecha); a temporada pelo rótulo da lista, não pelo título da página (`paki08.html` diz "2008/09" e é a de 2008; `paki98.html` é a 1997-2).
   - Wikipédia em inglês: as 28 temporadas (as fichas "Football box" do campeonato nacional de 1957 a 2003; a tabela e a matriz de resultados da liga) e os artigos dos clubes em `wikipedia/clubes/`.
   - ogol "liga-paquistao" (id 703): só 2018/19 e 2021/22 têm o calendário (conferem: 182 e 71 iguais); o resto só o campeão, com os rótulos trocados.
   Modelo: `mng-1` (copiado), com o leitor de fichas do `ban-1` e a ideia das seções do `vie-1/wiki_fases.py`. O que a liga tem de diferente:
   - campeonato nacional em sede única, um torneio por ano: `parte2.py` monta as fases pelos títulos das seções do artigo da Wikipédia (`WIKI`: 1957, 1960, 1961/62, 1981, 1983 a 1985, 1991, 1999 a 2003) e a RSSSF confere placares e tabelas, completa datas e entra com o que falta (`JOGOS_SO_RSSSF`); só a RSSSF em 1975-2, 1994, 1997-1 e 1997-2 (`FASES`); 1992/93 e 1993/94 em liga, só a tabela; o resto só campeão e vice, com a final da lista quando ela dá o placar (1975-1, 1982, 1995);
   - mata-mata com jogo de desempate ("replay") em 1957, 1960 e 1961/62: vale o último jogo do par (`parte2.REPLAY`);
   - classificação do campeonato: campeão e vice da lista, depois a fase alcançada (os eliminados da mesma rodada pelos pontos dos grupos);
   - seleções (`clubes_pak.py`): Punjab Blue/Red/A = Punjab, Karachi Red/Yellow/Blue/White = Karachi, Railway White = Pakistan Railways; o segundo time do mesmo ano é "<seleção> B" (Sindh Blue 1948; as "Green" de 1997 a 2003; East Pakistan Green 1957; Karachi Greens e Punjab Reds 1960; Karachi Whites 1961/62; Karachi Greens 1984, a confirmar);
   - identidade: K-Electric = KESC; WAPDA = WAPDA Lahore; PIA = Pakistan Airlines; Afghan Chaman = Afghan Club/FC; Muslim FC = Muslim Club; Wohaib = Wohaib Club/FC; Karachi Metropolitan Corporation = KMC = CDGK; Higher Education Commission = UGC; PMC Athletico = Punjab Medical College; Bahawalpur State = Bahawalpur Division; Baloch Nushki e Baloch Quetta separados; "Pakistan" na frente de Army, Navy, Air Force, Railways e Police;
   - 2004: 51 dos 240 jogos pela matriz da Wikipédia (`importar.COMPLETA_WIKI`, sem data) e dois placares da lista corrigidos com prova (`CORRIGE_RSSSF`); 2018/19 sem os jogos anulados do Ashraf Sugar (`fontes.ANULADOS`); 2021/22 sem o Army x Navy abandonado;
   - correções com prova em `explicacoes.py`: `CONSERTA_TEXTO` (2007/08, a nota da neve na coluna de baixo), `FORA_RSSSF` (o jogo de exibição de 2001), `WIKI_CORRIGE` (a final de 1984), `WIKI_FORA` (ficha repetida de 1984), `TABELA_RSSSF`; a data de abertura repetida nas fichas de 2001 sai (`parte2.DATA_DE_ENFEITE`); artilheiros pelas listas finais (`ARTILHEIROS`).

44. **Guam (`gum-1`): no GitHub (423e02bb, 23/12)** (teste de carga OK: 35 edições, 1.328 jogos, 59 clubes novos). País novo: GUM.

Escopo na seção 7: opção A, de 1990 a 2026, as 35 edições da lista de campeões da RSSSF (`guamchamp.html`, "34; since 1990"), a mesma da Wikipédia. São 34 com campeão e 2019/20 abandonada (covid), sem campeão, com a tabela do abandono. Uma edição por ano. Ficam fora 2020/21 e 2021/22 (não houve) e a 2026/27 (em andamento).

Fontes:
- RSSSF (`tablesg/`, 25 páginas de 2000 a 2026; o rótulo vem da lista: "Guam 2003/04" é a de 2003);
- ogol ("liga-guam", 630): só confere; o jogo vai para a edição pela data, porque os rótulos do seletor estão deslocados;
- Wikipédia en: a lista de campeões, os artilheiros, as tabelas de 2006 a 2019/20, a matriz de 2016/17 e os artigos dos clubes.

Modelo: o do nep-1 (`importar.py` para as ligas de turno único e `parte2.py` para as edições em fases, como o mng-1).

O que a liga tem de diferente:
- 1990 a 1997 só o campeão; 1998 e 1999 o campeão e o vice, sem placar.
- 2000 a 2006: a Spring League e a Fall League na mesma edição, como fases, com a final geral de 2000 à parte. Entram os jogos com placar e os W.O. com placar dado. O "bt/lt/drw/w/o" vai na observação, e as tabelas parciais da RSSSF vão em tabelas_publicadas. A classificação segue a Fall e depois os clubes só da Spring, sem números e sem vice (o mesmo clube ganhou os dois torneios).
- As seleções de base são clubes à parte: Guam U-19, U-18 (campeã de 2004), U-17, U-16, U-15, Manhoben Lalåhi e U16 National Academy. Os jogos "hors concours" de 2005 entram com placar, fora da tabela.
- 2017/18: fase regular e playoff. O Rovers é o campeão; a Isla de Ladrones, 1ª da fase regular, fica na observação. Um "awarded 0-3 against both" entra sem placar, como "awd".
- 2024 (G-League): três fases de grupos com os números levados, mais o playoff do título e o do 5º ao 8º lugar. As fases vão pela data.
- 2025 (Håya Division): os jogos anulados da U16 National Academy ficam fora, na observação.
- Fora também o pré-temporada de 2022/23, a Fall Classic de 2010/11, a GFA Cup e a 2ª divisão (Division Two e Three, Amateur League, Lagu Division).
- O nome do patrocinador muda a cada temporada (identidade em `clubes_gum.py`):
  - Guam Shipyard = G-Force = Coors Light = Staywell Zoom (9 títulos);
  - Strykers FC = Paintco = Bank of Guam Strykers;
  - Southern Cobras = Team No Ka Oi;
  - Crushers FC = Orange Crushers = IT&E Crushers = Bank of Guam Crushers;
  - nomes com o país: Rovers FC, Islanders FC, Tigers FC, Navy e Pumas, todos "(Guam)".
- Tabelas: fecham com os jogos de 2007 em diante. A Wikipédia de 2016/17 (Soccerway) difere num jogo.
- Datas: o ogol dá a data um dia antes em 2008/09 e 2009/10 (fuso); fica a da RSSSF, sem a hora do ogol.
- Recado no fim de `docs/coleta/pedidos-asia.md`.

45. **Ilhas Marianas do Norte (`nmi-1`): no GitHub (9505066b, 23/12)** (teste de carga OK: 33 edições, 703 jogos, 35 clubes novos). Escopo na seção 7: opção A, de 2006/07 a 2026, as 33 edições da lista de campeões da RSSSF (`nmarianaschamp.html`). São os 31 títulos, um torneio Spring ou Fall por edição, como o Belize, mais 2018 Fall e 2020 Spring, abandonados, sem campeão. Decisões do Guilherme de 23/12:
- os nomes "2012 Spring", "2009", "2006/07";
- 2021 Fall com o CNMI U-18 campeão;
- as seleções de base como clubes (Teen Ayuyu = CNMI U-18; All Blue à parte);
- Eleven Tiger = Matansa;
- o país NMI, na AFC.

Ficam fora 2005, 2015 Fall, 2020 Fall, a divisão B, as copas, o Marianas Club Championship e o feminino. País novo: NMI. Recado no fim de `docs/coleta/pedidos-asia.md`.

   Fontes:
   - RSSSF em `tablesn/`: 22 páginas, `nmarianas05` a `nmarianas2013` e `nmi2014` a `nmi2026`. A página de cada ano traz os dois torneios, a divisão B e as copas; o trecho de cada edição está em `ler_rsssf.TRECHO`.
   - Wikipédia: o artigo "Marianas Soccer League 1"; as temporadas de 2006/07 a 2010, 2012, 2019, 2024 e 2025 (tabela e, em algumas, a matriz, com "match1_"/"match2_" em 2012); os artigos dos clubes em `wikipedia/clubes/`.
   - ogol "liga-das-ilhas-marianas-setentrionais" (id 2957): 17 edições anuais sem jogos, só com o campeão (`baixar_ogol.py --campeoes`, em `ogol/campeoes.json`). Erra 2010, 2011 e 2019.

   Modelo: `bru-1` (relatório e pacote). O leitor, o `fontes.py` e o `importar.py` foram reescritos para a liga; não há `parte2.py` (os playoffs são fases da mesma edição). O que a liga tem de diferente:
   - os resultados sem placar viram jogo com código: "bt"/"lt" = `vit_m`/`vit_v`, "drw" = `emp`, "w/o"/"o/w" e "[awarded to X]" = `wo_m`/`wo_v`, "[awarded 3-0]" = `awd` com o placar (a regra da Oceania de 23/12); "-" e "n/p" ficam fora, na observação;
   - a "skunk rule", de 2021 em diante: fica o placar que conta ("[awarded 0-5; actually 0-6]", "[counted as 5-0]"), e o de campo vai na observação do jogo;
   - a nota que continua na coluna da direita da linha de baixo é juntada pelo leitor (`_junta_nota`);
   - o estádio sai do título da fase ("Final [Dec 21, Oleai Sports Complex Field]") e do "NB: all matches at ...";
   - o playoff: quartas, semifinal, 3º lugar, final, rodada preliminar (2025 Spring); a M-League Cup de 2014 Fall dá o título; 2022 Fall tem 3 "jogos finais". A classificação põe o campeão e o vice (o finalista) em cima e o resto na ordem da tabela, como no aus-1;
   - jogos incompletos em 9 edições, e só a tabela em 2013 Spring e 2016 Spring. A classificação só com o topo em 2010, 2011 (só o campeão), 2021 Fall e 2023 Fall; pelo playoff, sem números, em 2008 Fall e 2023 Spring (`importar.CLASSIFICACAO`, `PELO_PLAYOFF`, `explicacoes.CLASSIFICACAO_EXTRA`);
   - 2013/14: os "Inter-Division Matches" com a divisão 2 ficam fora (`SO_DA_TABELA`): a tabela fecha em 21 jogos por clube sem eles;
   - identidade (`clubes_nmi.py`, D-29 a):
     - Inter Godfather's = Fiesta Inter Saipan;
     - Wild Bill's = Independents;
     - MP United = PTI Guardians = Pacific Telecom;
     - KFAS = Korean FA = FC Arirang = Korean Senior;
     - Latte = Tan Holdings (o nome sem patrocinador desde 2023);
     - Matansa = Eleven Tiger;
     - Paire = Paire/Inter Godfather's = Paire/Hawaiian Rock;
     - Teen Ayuyu = CNMI U-16 NT = U-18 NT A;
     - The Old B Bank ≠ Okadaya;
     - as seleções "Northern Mariana Islands U-18 B/U-17/U-15" e o "Marianas Development Team";
     - Alliance, Hana e Victory com "(Saipan)".

**Como a Arábia Saudita foi feita (`coleta/ksa-1/`), bom modelo para liga só com RSSSF + ogol + ESPN:**

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py`, `baixar_ogol.py`, `baixar_espn.py`, `baixar_wikipedia.py` | fontes (RSSSF `sauNN.html` e `saucuphist.html`; ogol `liga-saudita` 1999/00+; ESPN `ksa.1` 2022/23+; Wikipédia `Saudi_Pro_League`) |
| `ler_rsssf.py` | página da RSSSF: tabelas (completa, só jogos e pontos, só ordem), jogos (com ida e volta numa linha e `awd`), autores, seções (separa as copas) |
| `fontes.py` | jogos e tabelas de cada fonte já com o nome do clube; tira a tabela do meio do campeonato e as repetidas; aplica `OGOL_CORRIGE` |
| `clubes_ksa.py`, `campeoes_wiki.py`, `edicoes.py`, `explicacoes.py` | clubes; lista oficial de campeões (69 temporadas); eras e fases do playoff; correções com prova (`OGOL_CORRIGE`, `DATA_RSSSF`, `RSSSF_CORRIGE` com placar, prorrogação ou só a divergência, `EXTRAS` com as finais de 1994/95 e 1995/96 da Wikipédia ar, `TABELA_RSSSF`) |
| `importar.py`, `relatorio.py` | pacote, conferência (tabela da RSSSF, RSSSF x ogol, ESPN) e relatório |

**Como os Emirados foram feitos (`coleta/uae-1/`):** mesma receita da Arábia Saudita (`baixar_rsssf.py`, `baixar_ogol.py`,
`baixar_wikipedia.py`, `ler_rsssf.py` com o "bloco" de cada jogo, `fontes.py`, `clubes_uae.py`, `campeoes_wiki.py` com o
"rowspan" da tabela da Wikipédia, `importar.py`, `relatorio.py`). Casos: 1993/94 pela tabela de confrontos; 1997/98 em
duas fases com bônus; 2003/04 em grupos e playoffs de classificação; desempates do título; `awd` da RSSSF sobre o ogol;
placar divergente: fica o que fecha a tabela da RSSSF. Correções com prova (revisão de 03/12) no `explicacoes.py`:
`OGOL_CORRIGE` (placar), `AWD` (jogo dado que a RSSSF não marca) e `TABELA_RSSSF` (gols da tabela que mudam com o placar
dado; o `tabelas_publicadas.csv` fica com o número da RSSSF).

**Coreia do Sul (`kor-1`): escopo decidido pelo agente em 24/11** (o Guilherme pediu que o agente pesquisasse e decidisse):
- **K League (1ª divisão profissional) de 1983 a 2025.** A liga semiprofissional (1964-2002) fica de fora: torneio de uma
  semana em grupos e final, títulos divididos, quase sem dados; a K League e a RSSSF contam os títulos desde 1983.
- **2026 entrou em 10/12** (D-30 A; acabou em 06/12, FC Seoul campeão): a RSSSF ainda não tem a página do ano, então
  2026 fica sem essa conferência (o leitor aceita a página ausente); conferem a tabela oficial, o site oficial e o ogol.
  Clube novo: Bucheon FC 1995 (K26, outro clube, não o Bucheon SK que virou Jeju United). Rodar `baixar_rsssf.py 2026`
  quando a RSSSF publicar.
- **Clubes: um por código do portal oficial** (K01...), o mesmo nas mudanças de nome e cidade (Yukong/Bucheon SK = Jeju
  United, K04; Daewoo = Busan IPark; Lucky-Goldstar/LG = FC Seoul; Ilhwa = Seongnam FC). Os times do Exército têm códigos
  diferentes e ficam separados (Sangmu 1985 K24, Gwangju Sangmu K14, Sangju Sangmu K23, Gimcheon Sangmu K35).
- **Campeão oficial** (final ou playoff quando houve); de 2012 em diante a divisão em grupos fica numa fase só "Liga",
  como no Escocês. Fora: copa da liga, repescagem contra a K League 2.

**Como a Coreia foi feita (`coleta/kor-1/`), bom modelo para liga com portal oficial de boletins:**

| Arquivo | O que faz |
|---|---|
| `baixar_portal.py` | portal.kleague.com (convidado): calendário (até 2012), lista oficial (2013+, www.kleague.com `getScheduleList.do`, com fase e rodada) e boletim de cada jogo (cache comprimido em `data/cache/kleague-asia/jogos/`). O portal aguenta várias filas: com 8-12 filas (anos diferentes, `--reverso`) foram ~85 boletins por minuto |
| `baixar_oficial.py` | API do site oficial (`matchInfo.do`, 2013+; 500 antes), em coreano e inglês (língua pela sessão, `/changeLang.do`): conferência do placar e nome em inglês dos jogadores |
| `baixar_tabelas.py` | classificação final oficial (`teamRank.do`, 2003-2026; antes vem vazia) |
| `baixar_rsssf.py`, `baixar_ogol.py`, `baixar_wikipedia.py` | fontes de apoio (RSSSF: `skorhist.html` com as tabelas 1983-2009 e as páginas de cada ano; ogol 2008-2026; Wikipédia: campeões e artilheiros) |
| `competicoes.py` | o que é a 1ª divisão no portal: `meet_seq` 1 de cada ano e as finais de 1984, 1986, 1995 e 1996 |
| `ler_portal.py` | boletim: dados do jogo, gols (minuto, pênalti, gol contra), cartões, disputa de pênaltis |
| `ler_oficial.py`, `ler_rsssf.py` | API oficial; jogos, autores e tabelas da RSSSF |
| `clubes_kor.py`, `nomes_kor.py` | identidade dos clubes; nome dos jogadores (romanização, grafia oficial em inglês, nome de jogo dos estrangeiros) |
| `edicoes.py`, `campeoes_wiki.py`, `explicacoes.py` | fases e pontos de cada época; campeão, vice e artilheiro da Wikipédia; casos especiais com prova (`WO`, `AWD`, `GOL_FALTANDO`, `SORTEIO`, `TABELA_RSSSF`, `OBS_CLASSIFICACAO`) |
| `importar.py`, `relatorio.py` | pacote, conferência e relatório |

**Decisões de escopo já conhecidas (perguntar antes da liga):**
- **Japão, 2026:** decidido (D-53 B, 09/12): o torneio especial do 1º semestre de 2026 ("100 Year Vision League") está no
  `jpn-1` como edição "2026" não oficial (`oficial` = "não"), com aviso e sem contar título; a J1 de 2026/27 entra quando
  acabar, como edição "2026/27".
- **Irã:** Takht Jamshid (1973-1978), Azadegan e IPL; os anos sem campeonato entram como edição sem campeão.
- **Austrália:** o campeão é o da Grand Final (o oficial) e o 1º da fase de liga fica na observação? NSL (1977-2004)
  mais A-League?
- **Índia:** I-League e ISL conviveram como 1ª divisão (2014-2022): qual vale em cada ano?

## 4. Código comum (`coleta/comum-asia/`)

Copiado de `coleta/comum-sulamerica/` em 23/11/2026.

| Arquivo | O que faz |
|---|---|
| `rsssf_asia.py` | leitor genérico das páginas da RSSSF: `texto`, `ler`, `linha_tabela`, `_jogo`, `chave` (cópia do `rsssf_sul.py`). **Mudou? Reimporte as ligas já prontas e compare os pacotes (`git diff --stat`)** |
| `baixar.py` | `pegar(url, destino, espera)`: download educado, com cache e tratamento do 429 |
| `espn.py` | URL do placar diário e `resumir(evento)` |
| `ogol.py`, `wikipedia.py` | calendário do ogol; wikitexto pela API |
| `documentar.py` | gera `documentacao/` (listas `LIGAS`, `PAIS`, `PENDENCIAS` no começo) |
| `testar_carga.py` | teste de carga numa cópia do banco |
| `datas_rsssf.py` | data entre colchetes da RSSSF (`mes_dia`: só o nome do mês inteiro ou abreviado, validado; "[Junior 6" é autor) e o ano pela janela da temporada (`ano_na_temporada`: setembro a dezembro no ano de início, janeiro a junho no de fim, julho e agosto conforme a página já tenha virado o ano); usada pelos `ler_rsssf.py` de `ksa-1`, `uae-1`, `irn-1` e `kor-1` e pelo `ler_jsl.py` do `jpn-1` (revisão de 03/12, KSA1-001; reconferência de 10/12, RC5-051 a 054) |
| `transfermarkt.py` | datas do transfermarkt (gesamtspielplan): `python coleta/comum-asia/transfermarkt.py <slug>` extrai `data/cache/tm-<slug>/*.html` para `data/coleta/<slug>/transfermarkt/<ano>.json`; `datas(slug, fim, jogos)` liga os nomes por votos e dá a data de cada par (IRN1-002, UAE1-006) |

**Teste de carga** antes de todo commit:

```
python coleta/comum-asia/testar_carga.py <slug> <scratchpad>
```

Deve terminar com `<slug>: N edições, N jogos, N clubes novos -> OK`.

**Como fazer uma competição nova:** o passo a passo e os módulos de cada liga (`edicoes.py`, `ler_rsssf.py`,
`clubes_<pais>.py`, `explicacoes.py`, `conferir.py`, `outras_fontes.py`, `autores.py`, `campeoes_wiki.py`,
`importar.py`, `ver.py`) estão em `coleta/comum-sulamerica/COMECE-AQUI.md`, seção 4. O modelo mais recente da América do
Sul é `coleta/ven-1/`. Copie para `coleta/<slug>/` e troque o `sys.path` para `comum-asia`.

**Como o Japão foi feito (`coleta/jpn-1/`), bom modelo para liga com site oficial de dados:**

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py`, `baixar_wikipedia.py`, `baixar_espn.py`, `baixar_ogol.py` | fontes de apoio |
| `baixar_jleague.py` | J.League Data Site: lista de jogos por ano e página de cada jogo (cache comprimido em `data/cache/jleague-asia/`; `--reverso` abre outra fila: o site leva ~2,4 s por página, as 9.759 levaram ~4 h com 8 filas) |
| `baixar_tabelas_jleague.py` | tabelas oficiais de cada turno e a anual |
| `ler_jsl.py` | JSL na RSSSF: tabela final, tabela de confrontos (dois formatos), rodadas de 1988/89, artilheiros |
| `ler_jleague.py` | página do jogo: placar por tempo, pênaltis, autores com minuto, cartões, árbitro, público |
| `clubes_jpn.py` | identidade dos clubes (clube de empresa da JSL = clube da J.League) |
| `edicoes.py` | as 60 edições e as regras de pontos de cada época |
| `campeoes_wiki.py` | campeão, vice, 3º e artilheiro da lista de campeões da Wikipédia |
| `explicacoes.py` | `CONSERTA_JSL`, `AWD`, `ARTILHEIRO_GOLS`, `EXPLICACOES` |
| `importar.py`, `relatorio.py` | pacote, conferência (tabelas oficiais, ESPN, ogol) e relatório |

## 5. Nomes de clube

- **Únicos no mundo:** confira na tabela `clube` do banco e nos `data/coleta/*/pacote/clubes.csv` antes de batizar.
  Homônimo leva a cidade.
- **Nomes árabes** (combinado com o agente da África, 23/11):
  - sempre com hífen;
  - ficam com o nome puro: Al-Hilal, Al-Ittihad, Al-Nassr e Al-Shabab (Arábia Saudita) e Al-Ahly (Egito, da África);
  - os outros levam a cidade: "Al-Ahli de Jeddah", "Al-Ahli de Doha", "Al-Nasr de Dubai", "Al-Wahda de Abu Dhabi".
- **Clube de outro país numa liga da AFC:** entra com o país dele. Wellington Phoenix e Auckland FC jogam a A-League
  com país `NZL`; o agente da Oceania usa o mesmo nome, e o banco junta os dois.
- **Clube que mudou de nome** (Toyo Kogyo → Sanfrecce Hiroshima, Yomiuri → Verdy): um cadastro, com o nome atual; os
  antigos no `nomes_fonte`.

## 6. Armadilhas já encontradas

**RSSSF**
- **Data lida dos autores e ano errado** (revisão de 03/12): "[Junior 6, ...]" virava 6 de junho e a janela fixa
  agosto-julho errava as temporadas que começam em julho. Use `datas_rsssf.py`; zere a data ao abrir rodada ou mata-mata
  sem data (KSA1-002); linha de tabela sem posição (empate) herda a posição; tabelas "J V E D Pts" e "NN points" existem.
- **Ano da data sem ano: nunca pela "última data lida"** (reconferência de 10/12, RC5-051 a 053): guardar a maior data
  e comparar a próxima com ela parece certo, mas um jogo remarcado no meio da página (data de maio numa rodada de
  dezembro) empurra todas as rodadas seguintes um ano para a frente; foram ~350 jogos errados no ar. Use
  `ano_na_temporada(mes, dia, fim, virou)`: o ano depende só do mês e de a página já ter passado por janeiro a junho.
  Depois de mexer em datas, compare os jogos por ano de cada temporada com o pacote anterior (`git show
  <commit>:data/coleta/<slug>/pacote/partidas.csv`).
- **ogol grava o dia seguinte nos jogos da noite** (e às vezes o ano errado, Irã 2006/07): a data do jogo vem do
  transfermarkt quando houver (`transfermarkt.py`).
- **Jogo dado fora de campo sem "awd" na RSSSF** (UAE1-004): a RSSSF às vezes conta o placar de campo, na lista e na
  tabela; procure "disciplinary"/"awarded" na imprensa e na Wikipédia en, e não use o "uncontested" do transfermarkt sem
  conferir o lado (veio trocado).
- **Variável de laço com nome curto**: no `importar.py` dos Emirados, `for fonte, n in ...` apagou o `n` (número de
  clubes) e o formato de 8 edições saiu "pontos corridos, 1 clubes" (corrigido em 09/12). Use nomes que não se repetem.
- **Páginas em UTF-16** (um caractere nulo entre as letras; começam com `ÿþ`): `jap92.html`, `jap94.html` e outras.
  A Bolívia já teve isso: `linhas()` tem de tirar os nulos (ou decodificar como `utf-16`).
- **JSL (1965-1991/92):** tabela final + tabela de confrontos (`Cross-Table`, mandante na linha, "x" na diagonal), sem
  data nem rodada. A mesma página traz depois a JSL2, a Copa do Imperador e outras copas: corte o trecho.
- **J-League 1993-1998:** sem empate. Na tabela de resultados, "1-0" = no tempo normal, "1=0" = na prorrogação
  (morte súbita), placar igual = pênaltis, com ">" (vitória do mandante) ou "<". Os pontos por vitória mudam por
  tipo de vitória: a classificação vem da tabela publicada, e o relatório explica.

- **JSL 1966, 1971 e 1973:** a tabela de confrontos não fecha com a tabela final (1 a 4 gols num confronto, duas células
  possíveis): explicado, sem correção.
- **JSL 1977-1979:** empate decidido nos pênaltis (4/2/1 pontos); a página não diz quem ganhou cada disputa.
- **JSL 1988/89:** a lista de rodadas tem um jogo com o mando invertido; vale a tabela de confrontos.
- **1985/86:** um placar com travessão (byte 0x97) no lugar do hífen.

**J.League (1993-2025)**
- Pontos de cada época, tirados das tabelas oficiais (e não da memória): 1993-94 sem pontos; 1995-96 vitória 3 (também
  nos pênaltis) e **derrota nos pênaltis 1**; 1997-98 3/2/1 (normal, prorrogação, pênaltis); 1999-2002 3/2/1 (normal,
  prorrogação, empate); 2003+ 3/1/0.
- A página do jogo: "Own-Goal" sem nome; acréscimo "90'+2"; cartão com minuto "***" (desconhecido). Não marca pênalti.
- O mesmo jogador com dois nomes ("Otze" e "Ordenewitz", 1994): artilheiro pela lista oficial, não pela soma por nome.
- Lista de campeões da Wikipédia: Will 2001 com 20 gols (são 24); 2020 e 2021 com o artilheiro na mesma linha do pódio.
- 2021, Urawa x Shonan: 2-3 em campo, 0-3 oficial (`AWD`).
- Siglas da lista: "Yokahama M"/"Yokahama F" (com erro de grafia), "F-Tokyo", "V-Kawasaki"...

**ogol, hora dos jogos** (24/12/2026): o ogol.com.br mostra a hora de Brasília (com o horário de verão de antes de
  2019), não a local. Use `ogol.hora_local(data, hora, fuso)`, e só depois de conferir uma amostra com uma fonte da
  hora local: em algumas ligas a hora do ogol é a hora padrão dele (a mesma em blocos, meia-noite da Europa) e sai
  (`ban-1`, `tjk-1`, `tkm-1`, `sri-1`, `uzb-1`, a `idn-1` de 2009/10). O transfermarkt erra 1 h de março a outubro
  no Iraque e na Jordânia; o Soccerway antigo das ligas pequenas dá uma hora só para todos os jogos.

**ESPN**
- `jpn.1` tem jogos desde 2006; tem placares parciais (9 jogos de 2009-2014 com menos gols): só conferência. Hora em UTC
  (Japão: UTC+9, sem horário de verão).

**ogol:** a J1 é `liga-japonesa`; não tem os jogos de 1997 a 2003; em 1996 soma os pênaltis ao placar; algumas páginas
vêm trocadas (rodar de novo o ano).

**K League (portal e site oficial):**
- O total de gols do boletim (`H_Goal_Qty`) **nunca conta o gol contra**; o lance do gol contra tem o `Team_Id` do clube
  que ganhou o gol. O placar é a soma dos lances; quando não bate com o total + gols contra, decide outra fonte.
- Alguns boletins têm gols a menos (o total certo) ou a mais; jogos W.O. aparecem 0-0 sem lances, público nem árbitro
  (1987: Hyundai; 2012: Sangju, 14 jogos); jogo decidido fora de campo fica com o placar de campo (1996, 2021).
- Tipos de lance: G gol, Y amarelo, R vermelho, Z segundo amarelo (expulsão), C substituição, P não é gol. Cartão sem
  número de camisa é de técnico/comissão.
- Disputa de pênaltis: blocos com `Name`/`Gain_YN`, o 1º é o mandante; às vezes só as 5 primeiras de cada lado (1998:
  5-5 decidido no sorteio, sem refletores).
- O calendário do portal esconde jogos nos dias cheios de 2013 em diante: use a lista do site oficial.
- A tabela oficial (`teamRank.do`, 2003+) conta os jogos do playoff (2003-2011), mas os pontos só da liga.
- A K League conta o artilheiro só na liga (sem playoff), com desempate pelo número de jogos.
- A RSSSF da Coreia mistura outras ligas (N-League, K3) com nomes de cidade: ligar nomes só com votos firmes.
- Nomes dos estrangeiros: o hangul é o nome de jogo; o inglês do site é o nome civil completo. Apelido que não está no
  nome civil vai à mão em `nomes_kor.NOME_DE_JOGO`.
- `python -I` tira a pasta do script do `sys.path`: os scripts põem `AQUI` no `sys.path` à mão.

**Liga saudita (RSSSF, ogol, ESPN):**
- A página da RSSSF repete a tabela final no fim e traz a do meio do campeonato ("Halfway Table"): use só uma.
- Jogo decidido fora de campo aparece como "Urooba  awd Nasr  [awarded 0-3, originally 2-1; ...]", às vezes com o
  motivo na linha de baixo misturado com a coluna ao lado; o ogol traz o placar de campo.
- A RSSSF de 2025/26 chama o Neom de "Al-Nojoom"; a de 1990s escreve "Al Hilal" sem hífen.
- O ogol põe jogos do playoff como rodadas a mais (R23-R25) e tem erros de mando/placar (corrigidos em
  `OGOL_CORRIGE`, com a matriz de resultados da Wikipédia como prova).
- Na ESPN o gol contra já vem do lado do time que ganhou o gol (não inverter). A ESPN pôs um amistoso (Al-Raed x
  Al-Wehdat, 2022) na liga.
- Temporada saudita vai de agosto a julho (há finais em julho).

**Python no Windows:** editar arquivo por heredoc com `python - <<'EOF'` estraga `\b` e às vezes `\n`. Para regex, use o
Edit e confira com `grep -c $'\x08'`. Em 15/12 o `grep` achou um `\x08` no lugar de `\b` (`group [ab]\b`, regra do
bloco) nos `ler_rsssf.py` do Irã, dos Emirados e do Catar, de antes: corrigido nos três em 15/12; reimportados, os
pacotes não mudaram.

## 7. Decisões do Guilherme já tomadas

- 25/12, recado da revisão a pedido do Guilherme (vale para todas as coletas): **campeonato novo = parado** (fase 2,
  copas, 2ªs divisões, lotes de ligas não coletadas) até ele avisar; **ajuste do que já existe = liberado** (completar ou
  corrigir campeonatos com pacote: jogos que faltam, autores, datas, mando, público, artilheiros, as pendências de fonte).
  Ordem: primeiro os altos da revisão, depois os ajustes e os médios e baixos. Liga sem a 1ª revisão: ajustar **antes**
  da revisão e, ao terminar, pô-la na lista "pronta para a 1ª revisão" do recado de volta; liga em 1ª revisão fica
  **congelada** (nenhum commit) até o parecer. Regras dos ajustes: só o que tem prova e fecha com a fonte de referência;
  o que mudar campeão, vice ou títulos volta ao Guilherme antes; recado no fim do `docs/coleta/pedidos-asia.md` com as
  ligas que mudaram, os testes e a recarga ao agente 1. (De manhã a ordem tinha sido lida como "só consertos": o lote 1
  das pendências de fonte foi parado e guardado fora do git; voltou à tarde, commits 5e73b311 a d4660592.)
- 25/12, D-228 (regra comum): jogo com intervalo de datas na página fica **sem data**, com "data entre X e Y (a página
  dá só o intervalo)" na observação. Aplicada em `uzb-1` (215 jogos), `aus-1` (161) e `uae-1` (177). **Atenção:** o
  `datas_rsssf.mes_dia` devolve o 1º dia de "[Oct 14,15]" sem nota; a busca só pelas notas não acha esses casos. Falta
  conferir as outras ligas pela página (próximo bloco). Conferida pela página em 25/12 (lote 2): `jpn-1`, `kor-1`,
  `irn-1`, `vie-1` e a RSSSF de 1990 em diante da `chn-1` sem caso; `tha-1` 6 jogos, `ksa-1` 204 (126 sem data e 78
  com o dia do ogol dentro do intervalo), `qat-1` 76, `mas-1` 80, `jor-1` 89, `irq-1` 396, `uzb-1` +9 (rodada 27 de
  1997, "[Sep 30, Oct 1]"), `chn-1` 1.162 nos torneios em sede de 1951 a 1988. Quando outra fonte dá um dia dentro do
  intervalo (o mesmo par e placar), fica esse dia, com a nota (como a `aus-1` com o ozfootball).
- 26/12, regras comuns D-245, D-246 e D-247 (docs/revisao/decisoes-guilherme.md): **D-245**: o dia de uma fonte
  independente dentro do intervalo fica, com a nota "data entre X e Y (a página dá só o intervalo; dia do <fonte>)";
  **D-246**: dia marcado com "?" na página ("[Oct 28?]") fica, com a nota "data incerta (a página: 28/10?)" (sem
  data se criar clube com 2 jogos no dia; se outra fonte dá o dia, fica o dela, com a nota); **D-247**: na ordem pela
  fase alcançada (D-02), os eliminados na mesma fase vão por pontos por jogo, depois saldo por jogo e gols pró por
  jogo (a tabela publicada pela federação vale, D-74). Atenção: o modelo `parte2.py` (irq, jor, vie e as ligas do
  multiagente com fases) põe a posição no grupo antes dos pontos, que é a opção C recusada: tem de mudar.
- 02/01/2027 (3º recado da revisão), regras e decisões: **D-324** artilheiro em todas as ligas: duas fontes
  independentes com o mesmo número; ou a soma dos gols jogo a jogo do pacote (95% com autor e todos os jogos) mais uma
  lista com o mesmo número, desde que a lista não seja a mesma página de onde vieram os jogos (soma da RSSSF + lista da
  mesma RSSSF = uma fonte); ou a D-253 (jogador confirmado, o número da lista oficial ou o da soma de 95%); uma fonte só
  sai, com a nota na edição. **D-323** `kuw-1` 2020/21 Al-Yarmouk e Al-Tadamon (caíram para a First League e subiram por
  ela na mesma temporada) sem a marca, com a nota. **D-325** `irn-1` a D-312 só vale para artilheiro: os 6 rebaixados só
  das Wikipédias en e fa ficam sem a marca, com a nota. **D-321** (regra comum): com isento, o empate nos pontos das fases
  que todos jogaram vai às vitórias e ao saldo nessas fases (só a `pak-1` tem isento: 1960, 1961/62, 1984). Ordem dos
  eliminados pela campanha: com os mesmos pontos, o saldo e os gols pró da campanha também no mesmo grupo (a ordem da
  tabela do grupo só quando empata em tudo, RC5-674); por jogo só com grupos de tamanhos diferentes, nunca pelo número
  de jogos (RC5-673); num grupo só, a tabela dele (D-02 A, D-74). W.O. e "awarded 0-0 win/loss" sem gols = wo_m/wo_v;
  "awd" sem gols é só a derrota dada aos dois (D-229).
- 02/01/2027, regras e decisões: **D-295** a D-268 só quando há isento (clube dispensado de uma fase); sem isento, a
  campanha toda (D-02 A, mata-mata incluído; por jogo só com grupos de tamanhos diferentes, D-263); a disputa do 3º decide antes.
  **D-313** grafias do mesmo jogador entre temporadas só no mesmo clube em temporadas seguidas ou com id do jogador.
  **D-319** quem caiu em campo e ficou pela desistência ou exclusão de outro fica COM a marca e a nota; sem a marca só o
  salvo por ampliação ou rebaixamento revogado. **D-312** duas Wikipédias de línguas diferentes contam como duas
  fontes para o artilheiro quando batem naquela temporada e divergem em outras. Resultado sem placar: "bt"/"lt"/"w/o
  goals" = vit_m/vit_v, "drw" = emp, nunca "awd" (RC5-084). Casos: D-309 uae-1 2003/04 vice Shabab Al-Ahli; D-310
  chn-1 1961; D-311 vie-1 1987; D-314 recarga das ligas do site; D-315 mdv-1 2018 vice Maziya; D-316 sri-1 1997 vice
  Renown; D-317 pak-1 Karachi um clube só; D-318 lib-1 Olympic Beirut = Tripoli SC; D-320 yem-1 2025/26 fora.
- 30/12, decisões do lote 1 (todas pela recomendação): **D-285** `tkm-1` 1997/98 vice Dagdan (time B do Köpetdag) pela
  tabela de 28 rodadas do Sport-Express, Büzmeýin rebaixado; **D-286** `sgp-1` 1987 vice Tampines Rovers, 1988 Balestier
  Khalsa (Tampines rebaixado) e 1990 Jurong pelo GIFFA; **D-287** `vie-1` 1997 e os grupos de 1987 pela tabela impressa
  no PDF da VFF (D-74); **D-288** `jor-1` Shabab Al-Ordon = Al-Qadisiya; **D-289** `kuw-1` 1983/84 a 1993/94 pela RSSSF
  (3 pontos); **D-290** `idn-1` 2007 os 18 fora da ISL nova rebaixados, 2004 sem a marca. O REBAIXAMENTO é o defeito que
  se repete: marcar só com prova da página (Relegation Playoff, "NB: X relegated", "Relegated: X", linha de corte com a
  temporada seguinte confirmando) e tirar a marca de readmitido / "eventually no relegation" / ampliação da liga.
- 29-30/12, regras comuns D-258, D-259, D-262, D-263, D-266 e D-268 (docs/revisao/decisoes-guilherme.md): **D-263** a
  ordem da classificação: 1) a fase alcançada (D-02; o mata-mata conta como fase); 2) entre os eliminados na MESMA fase,
  os pontos dessa fase (pontos por jogo só quando vêm de grupos de tamanhos diferentes, D-247); 3) o critério oficial
  (sem ele, saldo e gols pró); 4) a classificação final da página vale (D-74); 5) a disputa do 3º decide o 3º. Nada de
  posição no grupo antes dos pontos (era o `parte2.py`), nem pontos por jogo para todos de uma vez; expulso ou desistente
  não sobe por ter jogado menos; chave de 2 clubes é mata-mata. **D-268**: o isento de uma fase não perde por não tê-la
  jogado: vale a última fase de liga que todos jogaram. **D-262**: a D-247 não vale para o vice (vem das fontes).
  **D-258**: coluna com o dia da semana dá a data dentro do intervalo. **D-259**: jogo suspenso e completado = um jogo
  só, data do início (a do fim só em `data_ordem`), nota "suspenso em ... e completado em ..." (a hora do ogol, se for
  a do complemento, sai). **D-266**: pendência sem como analisar, depois de procurar de verdade, fecha "por falta de
  prova" (seção "Fechados por falta de prova" do `docs/coleta/pedidos-asia.md`), e reabre com fonte nova.
- 26/12, decisões D-249 a D-253 (docs/revisao/decisoes-guilherme.md, todas pela recomendação): **D-249** `chn-1` 1953
  vice East China, North East China 3º; **D-250** o "Shanghai A" de 1960 = Shanghai Shenhua, o Shanghai Sports
  Institute de 1956/57 fica à parte; **D-251** `uzb-1` hora do pfl.uz só onde o transfermarkt dá a mesma, sem hora
  nos outros com a nota "hora: o site da liga e o transfermarkt discordam"; **D-252** `kor-1` rodada de 1984 a 2012
  pelo calendário da Wikipédia ko (adiado na rodada original); **D-253** `qat-1` artilheiro: o número da lista
  oficial (ou da soma, se cobrir 95%+), com as outras fontes na observação.
- 26/12, regra da revisão para os recados: quando um conserto muda o partida_id de jogos (ou o jogo de um id),
  o recado diz quais, para o agente 1. Na prática: manter os ids (jogo novo no fim da temporada, `data_ordem`
  quando a data muda, número vago quando um jogo sai) e listar no recado os que mudarem.
- 24/12, identidades "a confirmar" (as 21 mudanças propostas pela pesquisa, todas aprovadas; prova na docstring do
  `clubes_<pais>.py`):
  - Quirguistão: Alga Bishkek (1992-2005) ≠ Alga (2010), refundação; o Alga-RIIF de 1993 é o Alga (título de 1993
    para o Alga Bishkek, que fica com 5); o "Alga" 5º de 1993 é o Alga (1993), o segundo time; Ala-Too Naryn (1992)
    ≠ Ala-Too (2012).
  - Tajiquistão: Istaravshan ≠ Istaravshan (2017) e Hulbuk Vose ≠ Hulbuk (2005), refundações (os vices de 1995 e
    1997 com os antigos); Saikhun de Khodjent = Saykhun Chkalovsk.
  - Turcomenistão: Khazar Türkmenbaşy (1992-1993) ≠ Şagadam; Balkan (1997/98) = Arlan Nebit-Dag, agora "Balkan
    Nebit-Dag".
  - China: o Beijing Youth de 1961-1963 é o Beijing Youth, não o Guoan (o Guoan fica com 6 títulos; o de 1963 vai
    para o Beijing Youth); Henan = Henan FC.
  - Taipé Chinesa: Taipei PEC = Tainan City (o vice de 2010 vai para o Tainan City); Jing-feng ≠ Ming Chuan; o
    Hanchuang de 2009 = Ming Chuan.
  - Indonésia: Petrokimia Putra = Gresik United (a fusão de 2005 ficou com a história do Petrokimia; título de 2002 e
    vice de 1994/95 para o Gresik United); o Persegres segue à parte.
  - Vietnã: Công An Thanh Hóa (1986-1991) ≠ Thanh Hóa; Quân Khu 4 (2009) ≠ Navibank Sài Gòn.
  - Brunei: 2017/18 e 2018/19 do Bakes (comprou o Najip), não do Najip I-Team.
  - Butão: Phuentsholing FC (2012/13, 2013) ≠ Phuentsholing City (2017).
  - Palestina: o Al-Bireh Group de 1976/77 = Mosaset Al-Bireh.
  - Iêmen: a cidade no nome dos clubes da fase regional de 2019/20 (Al-Ain de Abyan, Al-Intilaq de Lahij, Al-Fath de
    Dhamar, Al-Tadamun de Al-Qaida); o Al-Nasr de 2019/20 = Al-Nasir de Al-Dhale.
- 24/12, correções da 1ª revisão de 16/12 (as recomendações do agente):
  - Tailândia: o clube da Força Aérea (Royal Thai Air Force / Air Force Central, 1996/97 a 2018) se chama **Air Force
    United**, o último nome, e não "Royal Thai Air Force" (D-90), para não confundir com o Royal Thai Air Force F.C.
    de 2019.
  - Uzbequistão: **sem a hora do ogol** (UZB1-020; não é a hora local) até haver fonte com a hora local conferida; 2000
    com os 10 jogos da matriz ru (D-136 A confirmada).
  - Malásia: 2011 e 2012 sem os jogos de fonte única que não fecham com a tabela da RSSSF (critério da D-98).
  - Austrália: aceitos os 7 placares pela lista de gols do ozfootball; a D-124 **estendida a 1994/95 e 1995/96**
    (entraram as duas: a tabela refeita fecha com a da RSSSF).
- 23/12, lote 5, o último da fase 1 (multiagente, opção A nas 5, recomendada pelo agente; identidade dos clubes do
  agente, pela regra D-29 a, com os motivos no `clubes_<pais>.py`):
  - Sri Lanka: **de 1985 a 2021/22** (35 edições; a Colombo Football League de 1985 a 1988 conta): a Super League 2026
    fora até acabar; o ano civil nas temporadas de um ano só (2002, 2007, 2008, 2009, 2021); 1988 Old Bens; fora o
    Champions of Champions.
  - Iêmen: **de 1990/91 a 2023/24** (26 edições, só a liga unificada): 2014/15 sem campeão; a 2025/26 (suspensa) fora
    até acabar; 2019/20 oficial em duas fases; os títulos do Norte e do Sul só na observação.
  - Paquistão: **de 1948 a 2021/22** (62 edições, em duas partes no mesmo pacote): as 4 edições que a PFF não reconhece
    oficiais, com nota; duas edições em 1975, 1989 e 1997; seleções de província como clubes; East Pakistan, Dacca e
    Chittagong com país BAN; 1948 Sindh Red; 2018/19 KRL; 2021/22 sem campeão.
  - Guam: **de 1990 a 2026** (35 edições, uma por ano): Spring e Fall de 1998 a 2006 como fases; as seleções de base
    como clubes (a U-18 com o título de 2004); 2017/18 NAPA Rovers pelo playoff; fora a pré-temporada de 2022/23.
  - Ilhas Marianas do Norte: **de 2006/07 a 2026** (33 edições, cada Spring ou Fall uma edição, como Belize): 2018 Fall
    e 2020 Spring sem campeão; 2021 Fall CNMI U-18; Eleven Tiger = Matansa; código do país NMI (não é membro da FIFA).
- 23/12, lote 4 (multiagente, opção A nas 7, recomendada pelo agente; identidade dos clubes do agente, pela regra
  D-29 a, com os motivos no `clubes_<pais>.py`):
  - Palestina: **de 1976/77 a 2023/24** (26 edições, só a liga da Cisjordânia, a que vai à AFC): Gaza fora; 2005/06,
    1986/87 e 2023/24 sem campeão; a RSSSF nas divergências da Wikipédia; rótulos da RSSSF; fora o Palestine
    Championship (1996-2002) e o Mandato.
  - Brunei: **de 1984 a 2025/26** (24 edições): o playoff dos distritos (1984-1993) só com o campeão; 2011/12 (seletiva)
    fora; 2011, 2020 e 2021 sem campeão; "Brunei Muara" (1985/86) e "Kuala Belait" (1988) como clubes próprios.
  - Laos: **de 1990 a 2025/26** (34 edições): 1993, 1995 e 1997 com dois campeões (D-07; o principal é o de Vientiane);
    1999 sem edição; 1998 e 2000 com o campeão da lista e nota; Yotha FC com 4 títulos; Vientiane FC = Vientiane
    Capital, um clube só (o agente juntou pelas provas; confirmado pelo Guilherme em 23/12).
  - Macau: **de 1984/85 a 2026** (42 edições): 2020 não oficial; os títulos de antes de 1984 fora; temporadas de um ano
    com esse ano; 1993/94 Negro Rubro.
  - Afeganistão: **de 1946 a 2026** (37 edições): a liga de Cabul até 2011 (só os anos com campeão conhecido), a APL e a
    Champions League; 1997/98 Maiwand (o Pamir na observação); 2026 entra.
  - Nepal: **de 1954/55 a 2023** (45 edições, a A-Division de Kathmandu): 1974 New Road Team; 2023 com a tabela do
    campo; fora a National League e a Super League.
  - Timor-Leste: **de 2016 a 2026** (8 edições, só a liga atual): fora a Faze Apuramentu, a Copa FFTL e a colônia.
- 23/12, lote 3 (multiagente, opção A nas 7, recomendada pelo agente; identidade dos clubes do agente, pela regra
  D-29 a, com os motivos no `clubes_<pais>.py`):
  - Taipé Chinesa: **de 1983 a 2025/26** (41 edições, a lista da RSSSF): 1994 Taipower campeão (o Ta Tung desclassificado
    só em tabelas_publicadas); a 1ª TFPL se chama "2017"; fora 1967/68 e a Intercity de 2007 e 2008; os times da
    seleção sub-23 como clubes com o nome da época.
  - Síria: **de 1966/67 a 2025/26** (55 edições): 2010/11 SEM campeão (decisão da federação), a final Shorta x Jaish
    como fase à parte (valeu a vaga na Copa da AFC); os anos antigos com o que houver.
  - Mianmar: **de 1995/96 a 2025/26** (30 edições: Premier League de Rangum e MNL): 2021 sem edição (cancelada pelo
    golpe); 2020 sem os jogos anulados; rótulos da RSSSF.
  - Mongólia: **de 1955 a 2025/26** (58 edições; 1955 a 1995 só o campeão): 2006 sem campeão (a federação não conta);
    fora a transição de 2026 e os campeões que só a Wikipédia dá.
  - Butão: **32 edições** (a A-Division de Thimphu em 1986 e de 1996 a 2011; a liga nacional de 2012/13 a 2026): Druk Pol
    em 1996 e 2000; 2001 pela Super League; fora a A-Division de 2012 e as eliminatórias.
  - Coreia do Norte: **de 1985 a 2025/26** (41 edições, quase só campeões): 2020/21 sem edição; 2017 entra; 1984 fora;
    2007 Pyongyang City; 2014 Hwaebul; 2019/20 sem campeão.
  - Maldivas: **de 2000 a 2025/26** (24 edições, só a liga): de 2000 a 2008 o campeão é o 1º da liga (o playoff
    nacional na observação; entra com a President's Cup na fase das copas).
- 23/12, lote 2 (multiagente, opção A nas 7, recomendada pelo agente; identidade dos clubes do agente, pela regra
  D-29 a, com os motivos no `clubes_<pais>.py`):
  - Hong Kong: **de 1908/09 a 2025/26** (115 edições, a história inteira, como a Wikipédia e os clubes: South China 41).
    Os anos de antes da guerra entram como oficiais, com a nota da RSSSF (a federação só reconhece desde 1945); o
    "South China B", campeão de 1937/38, é um clube à parte; 1941/42 e 2021/22 sem campeão; 2019/20 sem os jogos
    anulados dos 4 que desistiram.
  - Líbano: **de 1933/34 a 2025/26** (66 edições): os títulos "aparentemente não oficiais" da RSSSF (AUB 3, Nejmeh 2)
    oficiais, com nota; 2000/01 (anulada, com os jogos e a tabela revogada) e 2019/20 sem campeão; 1933/34 só com a final.
    Código do país LBN (o da FIFA).
  - Índia: **38 edições** (NFL 1996/97-2006/07, I-League 2007/08-2021/22, ISL 2014-2025/26; nos anos de convivência, cada
    liga uma edição da mesma temporada; a ISL de 2014 a 2016 não oficial). Campeão da ISL: o do playoff até 2022/23
    (ATK Mohun Bagan), o do Shield em 2023/24 e 2024/25, o 1º da tabela em 2025/26. Mohun Bagan Super Giant = Mohun
    Bagan AC; o ATK à parte. I-League 2019/20: Mohun Bagan campeão.
  - Quirguistão: **de 1992 a 2026** (35 edições); fora a RSS Quirguiz.
  - Tajiquistão: **de 1992 a 2026** (35 edições): 1995 Pamir campeão; 2022 e 2023 com as fases na mesma edição.
  - Bangladesh: **de 1948 a 2025/26** (71 edições): a liga de Dhaka (1948-2004/05, com os anos do Paquistão Oriental)
    conta como 1ª divisão; 1972 e 2019/20 sem campeão; o Campeonato Nacional (2000-2005/06) fora (copa).
  - Filipinas: **de 2017 a 2025/26** (8 edições, só a PFL); fora a UFL e os títulos antigos.
- 23/12, lote 1 (multiagente, opção A nas 7, recomendada pelo agente; identidade dos clubes do agente, pela regra
  D-29 a, com os motivos no `clubes_<pais>.py`):
  - Singapura: **de 1975 a 2025/26** (51 edições: NFL Division One 1975-1987, FAS Premier League 1988-1995,
    S.League/SPL 1996 em diante). 1995: o campeão é o **Geylang International** (decisão do Guilherme), as Singapore
    Lions em 2º com a nota.
  - Indonésia: **de 1979/80 a 2025/26** (43 edições, a lista principal de campeões da RSSSF): em 2011/12 vale a ISL (o
    campeão da LPI na observação); o TSC 2016 entra como edição não oficial (`oficial` = "não", como o jpn-1 2026); a
    Perserikatan fica de fora (pode virar competição à parte).
  - Camboja: **de 1982 a 2025/26** (41 edições); 2004, cancelada, fica de fora.
  - Omã: **de 1975/76 a 2025/26** (51 edições, a lista da RSSSF); 2020/21 sem campeão (abandonada).
  - Kuwait: **de 1961/62 a 2025/26** (64 edições); os desempates do título em fase própria.
  - Bahrein: **de 1956/57 a 2025/26** (70 edições, a lista oficial; anos antigos só com o campeão).
  - Turcomenistão: **de 1992 a 2026** (34 edições, desde a independência); fora o campeonato da RSS Turcomena.
- 23/11, Japão: a JSL (1965-1991/92) entra antes da J1; clube de empresa = clube atual da J.League (Yokohama Flügels
  separado); nos anos de turnos o campeão é o da final, e os turnos são fases.
- Repescagem contra a 2ª divisão fica de fora (decisão do agente, seguindo o Alemão).
- 24/11, Coreia: o Guilherme pediu que o agente pesquisasse e decidisse o escopo ("faça uma pesquisa mais a fundo para
  julgar o que é necessário"). Decidido: K League 1983-2025 (sem a semiprofissional), clube por código do portal (os
  Sangmu separados), campeão oficial, divisão em grupos numa fase só, 2026 quando acabar (seção 3).
- 16/12, Malásia: **de 1982 a 2025/26** (44 temporadas: 1982 a 2005, 2005/06 a 2007/08, 2009 a 2023, 2024/25 e
  2025/26), opção A, recomendada pelo agente: 1982 é o ano do troféu da liga e o começo das listas de campeões da RSSSF
  e da Wikipédia. Fora: 1979 a 1981 (a liga era só a fase de classificação da Malaysia Cup, sem campeão) e a Malaysia
  Cup (fase das copas). Singapura (até 1994; Lions XII, 2012-2015) e o Brunei (DPMM) entram com o país deles.
- 22/12, Vietnã: **de 1980 a 2025/26** (opção A, recomendada pelo agente): as 43 edições da lista de campeões da RSSSF,
  a liga nacional unificada (42 campeões e 2021, abandonada, sem campeão); fora as ligas do Norte e do Sul (1955-1975), as
  regionais de 1976 a 1979 e 2026/27 (em andamento). Do agente: em duas partes (a 2 com as temporadas em fases).
- 22/12, Jordânia: **de 1944 a 2025/26** (opção A, recomendada pelo agente): as 74 edições da lista de campeões da
  RSSSF (a contagem oficial: Al-Faisaly 35, Al-Wehdat 17, Al-Ahli 8...), de 1944 a 1966 só com o campeão; 2026/27, em
  andamento, fica de fora; 1998 sem campeão (abandonado).
- 22/12, Iraque: **de 1974/75 a 2025/26** (opção A, recomendada pelo agente): a liga nacional, criada em 18/08/1974, como a
  contagem de títulos da RSSSF e da Wikipédia (Al-Zawraa 14, Al-Shorta 8, Al-Quwa Al-Jawiya 8...). Fora a liga de Bagdá
  (1948 a 1973), a liga dos institutos de 1973/74, a copa e a repescagem. As abandonadas (1984/85, 2002/03, 2003/04,
  2013/14, 2019/20 e 2020) sem campeão, com a tabela do abandono. Do agente: em duas partes (a 2 com as temporadas em
  fases).
- 16/12, China: **de 1951 a 2026** (opção C, recomendada pelo agente: a história inteira da 1ª divisão, como a lista
  de campeões da Wikipédia; o mesmo critério do Japão e da Arábia Saudita), em duas partes: a parte 1, de 1994 a 2026 (a
  era profissional, com todos os jogos), e a parte 2, de 1951 a 1993 (amadora e semiprofissional: tabela, campeão e os
  jogos que houver; os anos sem campeonato não entram; 1966 e 1976, não terminados, e 1983, sem campeão nacional, ficam
  sem campeão). 2003 sem campeão (título do Shanghai Shenhua cassado em 2013). Repescagem e copa fora.
- 16/12, Uzbequistão: **de 1992 a 2026** (35 temporadas, desde a independência), opção A, recomendada pelo agente. Fora: o
  campeonato da república soviética (1926 a 1991; os clubes grandes jogavam o da URSS), a copa e a repescagem. 1992 com
  título dividido (Pakhtakor e Neftchi, 51 pontos): pela D-07, o Pakhtakor (1º da tabela pelo saldo) em campeão e o
  Neftchi em co-campeão. Identidade do agente (motivos no `clubes_uzb.py`): o "Paxtakor-79" de 1992 é o MHSK; o Kokand
  (até 2011) e o Kokand 1912 (revivido em 2012) são dois clubes (refundação, D-29 a).
- 16/12, Austrália: **NSL (1977-2003/04) e A-League (2005/06 em diante)**, 49 temporadas, recomendado pelo agente:
  campeão = vencedor da Grand Final desde 1984 (antes, o 1º da tabela); o Premier (1º da fase regular) na observação;
  os clubes da Nova Zelândia com o país NZL.
- 16/12, Tailândia: **só a liga, de 1996/97 a 2025/26** (29 temporadas: 1996/97 e 1997; 1998 a 2000; 2001/02 a
  2004/05; 2006 a 2019; 2020/21 a 2025/26; sem 2005), opção A, recomendada pelo agente. A Yai Cup / Kor Royal Cup
  (1916-1995), copa semiprofissional em mata-mata que a RSSSF e a Wikipédia listam como "campeões", fica de fora (é
  copa, e a federação conta a liga desde 1996; pode entrar na fase 2, a das copas). 1996/97 com a fase final dos 4
  primeiros (semifinais e final: Bangkok Bank campeão). 2026/27 só quando acabar.
- 02/12, Catar: **desde 1963/64**: as 9 temporadas de 1963/64 a 1971/72 (não oficiais pela RSSSF e pela Wikipédia)
  entram com `oficial` = "não" e só o campeão; 1974/75 sem campeonato (sem edição). Al-Duhail = Lekhwiya = Al-Shorta
  (1938; Lekhwiya em 2009, Al-Duhail em 2017 com o El Jaish, que fica separado), como o clube e a Wikipédia contam.
  Trocas de nome: Al-Esteqlal = Qatar SC (1981); Al-Ittihad = Al-Gharafa (2004).
- 02/12, Irã: **1970/71 a 2025/26** (42 títulos, como a RSSSF e a Wikipédia): Local League (1970/71, 1971/72), Takht
  Jamshid (1973/74-1977/78), Qods (1989/90), Azadegan (1991/92-2000/01), Pro League (2001/02 em diante); 1978/79
  (revolução) e 2025/26 (guerra de 2026, jogos até a parada) sem campeão; 1972/73, 1979-89 e 1990/91 sem campeonato
  (sem edição); fora a Qods League das seleções provinciais (1985-89) e as ligas regionais. Identidade pela regra do
  plano: Taj = Esteghlal; Persepolis = Piroozi; Pas Tehran ≠ Pas Hamedan (vaga vendida em 2007); Saba Battery ≠ Saba
  Qom (mudou de cidade); Esteghlal Ahvaz ≠ Esteghlal Khuzestan; Saipa continua (só mandava jogos em Karaj).
  Do agente (02/12, pelos artigos dos clubes; motivos no `clubes_irn.py`): Paykan (1967) ≠ Paykan (2000); Esteghlal
  Rasht (= Taj Rasht) ≠ Damash Gilan (= Pegah Gilan); Foolad ≠ Jonoob Ahvaz; Shahr Khodro = Padideh ≠ Mes Sarcheshmeh;
  Pas Hamedan (1970), da fase regional de 1970/71 e 1971/72, ≠ Pas Hamedan atual (2007) (decisão do Guilherme de
  15/12, RC5-120: nenhuma fonte liga os dois; o "1953" da Wikipédia fa é o ano do Pas Tehran). **A confirmar:** o Paykan de Qazvin (2008-2012) e de Qods (2013 em
  diante) fica um clube só com o de Tehran.
- 25/11, Emirados Árabes Unidos: **1973/74 a 2025/26** (a federação declarou oficial em 2001 o título do Al-Oroba de
  1973/74, antes "experimental"); 1990/91 (Guerra do Golfo) e 2019/20 (covid) sem campeão; torneios regionais de antes
  fora. Identidade: o Shabab Al-Ahli (fusão de 2017) continua o Al-Ahli de Dubai, como o clube conta (9 títulos = 7 do
  Al-Ahli + 2); o Al-Shabab de Dubai e o Dubai CSC são clubes separados, encerrados em 2017; Al-Oroba = Sharjah (troca de
  nome); o Al-Shaab é separado (fechou em 2017). A RSSSF e a Wikipédia divergem no campeão de alguns anos antigos:
  resolver com terceira fonte e pôr no relatório.
- 24/11, Arábia Saudita: **desde 1957/58**, como o relatório oficial da federação (2025: Al-Hilal 21 títulos; Arab News,
  Saudi Gazette). A "His Majesty's League" (1957-1974, campeões iguais aos da antiga Copa do Rei, mata-mata) entra com
  campeão e vice, com os jogos que houver. Do agente: até 2025/26; temporadas canceladas ou não concluídas (1966/67,
  1967/68, 1969/70, 1975/76) como edição sem campeão; 1990/91-2006/07 campeão do quadrangular final ("Golden Box");
  temporadas sem jogos só com a tabela final. Fontes: RSSSF (`sauNN.html`, jogos com autores de 1999/00 em diante),
  ogol (`liga-saudita`, jogos de 1999/00 em diante), ESPN (`ksa.1`, 2022/23 em diante).
