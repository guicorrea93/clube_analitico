# Coleta Ásia — comece aqui

Para o agente de coleta da Ásia (países da AFC, inclusive a Austrália) e para quem for continuar este trabalho. **Leia
primeiro o plano único `docs/coleta/plano-de-coleta.md`** (25/11/2026: ordem das fases e jeito de trabalhar; vale acima
deste arquivo). Leia também o guia geral `docs/agentes-internacionais-COMECE-AQUI.md`, com o formato do pacote, as pastas de cada agente e as
regras de identidade dos clubes. Este arquivo diz o que já foi feito, como foi feito e de onde continuar.

Última atualização: 22/12/2026 (irq-1 completo no GitHub: fd2311c8 + 32fe060c; jor-1 no GitHub, b7baea5c; vie-1 completo: parte 1 no GitHub, 9a37b7eb; parte 2 pronta, sem commit).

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
| `tha-1` Tailandês | 29 (1996/97–2025/26) | 5.866 | 56 | 68fa7a24 (no GitHub) | não |
| `mas-1` Malaio | 44 (1982–2025/26) | 3.880 | 44 | f3bef587 (no GitHub) | não |
| `aus-1` Australiano | 49 (1977–2025/26) | 6.121 | 55 | 480d940d (no GitHub) | não |
| `uzb-1` Uzbeque | 35 (1992–2026) | 7.813 | 41 | 8f85e2e7 (no GitHub) | não |
| `chn-1` Chinês | 67 (1951–2026) | 6.944 | 135 | eaf5088a + b5f8cb16 (no GitHub) | não |
| `irq-1` Iraquiano | 53 (1974/75–2025/26) | 14.216 | 80 | fd2311c8 + 32fe060c (no GitHub) | não |
| `jor-1` Jordaniano | 74 (1944–2025/26) | 4.016 | 40 | b7baea5c (no GitHub) | não |
| `vie-1` Vietnamita | 43 (1980–2025/26) | 4.870 | 58 | 9a37b7eb + parte 2 sem commit | não |

**Pasta comum (23/11):** cópia de `coleta/comum-sulamerica/` (ver seção 4). O `rsssf_asia.py` foi atualizado em 25/11 com
a correção do `rsssf_sul.py` (autores em duas linhas, data no título da fase; plano, seção 2.3) e ainda não foi usado:
Japão, Coreia e Arábia Saudita têm leitores próprios, então não houve o que reimportar.

## 3. De onde continuar

**Ordem (plano único, fase 1: 1ª divisão de todas as federações da AFC).** Ranking de federações da AFC para as
competições de clubes ("AFC Club Competitions Ranking"), tabela "2026–27 season", "as of 25 November 2026", na
Wikipédia em inglês (https://en.wikipedia.org/wiki/AFC_club_competitions_ranking; fonte: AFC, the-afc.com/Ranking).
Foto de 25/11/2026, fixa (não muda depois). Depois da fase 1, a fase 2 (copas) segue a mesma ordem.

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
| 14 | Vietnã | 37,241 | `vie-1` | pronto: parte 1 (9a37b7eb) + parte 2 (**sem commit**) |
| 15 | Singapura | 38,088 | `sgp-1` | |
| 16 | Indonésia | 32,309 | `idn-1` | |
| 17 | Camboja | 31,474 | `cam-1` | |
| 18 | Omã | 29,888 | `oma-1` | |
| 19 | Kuwait | 29,795 | `kuw-1` | |
| 20 | Bahrein | 29,174 | `bhr-1` | |
| 21 | Turcomenistão | 27,040 | `tkm-1` | |
| 22 | Hong Kong | 23,732 | `hkg-1` | |
| 23 | Líbano | 23,667 | `lib-1` | |
| 24 | Índia | 20,417 | `ind-1` | |
| 25 | Quirguistão | 20,328 | `kgz-1` | |
| 26 | Tajiquistão | 18,989 | `tjk-1` | |
| 27 | Bangladesh | 17,155 | `ban-1` | |
| 28 | Filipinas | 17,037 | `phi-1` | |
| 29 | Taipé Chinesa | 16,140 | `tpe-1` | |
| 30 | Síria | 15,260 | `syr-1` | |
| 31 | Mianmar | 14,272 | `mya-1` | |
| 32 | Mongólia | 9,736 | `mng-1` | |
| 33 | Butão | 7,535 | `bhu-1` | |
| 34 | Coreia do Norte | 6,657 | `prk-1` | |
| 35 | Maldivas | 6,606 | `mdv-1` | |
| 36 | Palestina | 4,085 | `ple-1` | |
| 37 | Brunei | 3,620 | `bru-1` | |
| 38 | Laos | 3,463 | `lao-1` | |
| 39 | Macau | 2,159 | `mac-1` | |
| 40 | Afeganistão | 1,350 | `afg-1` | |
| 41 | Nepal | 0,967 | `nep-1` | |
| 42 | Timor-Leste | 0,500 | `tls-1` | |
| 43 | Sri Lanka | 0,301 | `sri-1` | |
| 44 | Iêmen | 0 | `yem-1` | (empatados em 44º; nesta ordem) |
| 44 | Paquistão | 0 | `pak-1` | |
| 44 | Guam | 0 | `gum-1` | |
| — | Ilhas Marianas do Norte | sem ranking | `nmi-1` | membro associado; por último, se houver fonte |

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

12. **Vietnã (`vie-1`): parte 1 no GitHub (9a37b7eb, 22/12); parte 2 pronta, sem commit** (teste de carga OK: 26 edições, 3.835 jogos, 39 clubes).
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
