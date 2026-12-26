# Coleta Europa — comece aqui

Para o agente de coleta Europa (agente 3) que for continuar este trabalho. Leia antes o guia geral
`docs/agentes-internacionais-COMECE-AQUI.md`, que traz o formato do pacote, as pastas de cada agente e as regras de
identidade dos clubes. Este arquivo diz o que já foi feito, como foi feito e de onde continuar.

Última atualização: 26/12/2026.

**Documentação completa:** `coleta/comum-europa/documentacao/`. Tem o índice (`README.md`) e uma ficha por liga, com:
- tudo o que o pacote tem;
- fontes e regras;
- conferência com as tabelas publicadas;
- cobertura de cada campo década a década;
- formato do campeonato ao longo do tempo;
- campeões, rebaixados e punições;
- todas as correções e decisões, com o motivo;
- o que não deu para coletar;
- pendências.

A documentação é gerada por `python coleta/comum-europa/documentar.py` a partir dos pacotes e dos importadores. Rode
depois de toda importação e mantenha à mão só a lista `PENDENCIAS`, no começo do script. Os relatórios
`docs/coleta/<slug>.md` continuam com o detalhe temporada a temporada.

## 1. Regras da casa (combinadas com o Guilherme)

- **Uma liga por vez, e só com o ok dele.** Ao fim de cada liga: resumo curto, pedido de ok para o commit, e recado ao
  agente do banco em `docs/coleta/pedidos-europa.md`.
- **Mexa só nas suas pastas:** `coleta/<slug>/`, `coleta/comum-europa/`, `data/coleta/<slug>/`,
  `data/cache/*-europa*/` e `data/cache/ogol-<slug>/`, `docs/coleta/<slug>.md` e `docs/coleta/pedidos-europa.md`.
  Nunca toque em `db/`, `futebol/`, `serie_b/`, `historico/`, `gerar_dashboard_v2.py`, `painel/`, `dashboard*.html`,
  `data/escudos/`.
- **Banco só para leitura:** `sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)`. O teste de carga usa uma cópia
  (seção 5).
- **Git:**
  - nunca `git add -A` nem `git add .`: adicione só os seus caminhos;
  - commit e push só com o ok do Guilherme;
  - não troque de ramo;
  - push com `env -u GITHUB_TOKEN GIT_TERMINAL_PROMPT=0 git push origin main`;
  - a mensagem de commit termina com `Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>`.
- **Push com commits de outros agentes na fila:** veja `git log --oneline origin/main..HEAD` antes. Se houver commits de
  outros agentes, o envio pode ser barrado pelas permissões; avise o Guilherme ou espere eles enviarem.
- **Logs e conferências vão para o scratchpad**, nunca soltos no repositório.
- **Nome de clube único no mundo:** confira no banco e nos `clubes.csv` dos outros pacotes antes de batizar um clube
  (por exemplo, "Nacional da Madeira", porque já existe o Nacional do Uruguai). Um jeito rápido: ler a tabela `clube` do
  banco e juntar os `data/coleta/*/pacote/clubes.csv`.
- **Calendários do ogol ficam em `data/cache/ogol-<slug>/`:** o agente 1 tira os escudos de lá.
- **Critério do Guilherme nas dúvidas:** "o que for mais fiel à história / ao campeonato". Pesquise na internet quando as
  fontes divergem, e registre a decisão com o motivo no código (dicionários `CORRECOES`, `TRIBUNAL`...) e no relatório.
- **Fale com ele em português, curto e por partes.** Ele gosta de receber o recado ao agente principal num bloco de código,
  para copiar.

## 1.1 Prioridade e recado de fim de coleta (decisão do Guilherme, 22/11/2026)

- **Prioridade agora é coletar ligas novas, na ordem:** `ned-1` (Holanda), `sco-1` (Escócia), `bel-1` (Bélgica) e
  `tur-1` (Turquia). O ok para a `ned-1` está dado.
- **Ordem atualizada (decisão do Guilherme, 22/11/2026):**
  1. `sco-1` (Escócia);
  2. eras antigas no mesmo slug: Holanda 1888/89–1955/56 (`ned-1`) e Alemanha 1902/03–1962/63 (`ger-1`), com os títulos
     oficiais;
  3. `bel-1` (Bélgica);
  4. `tur-1` (Turquia).
- **Situação (24/11/2026):** `sco-1`, eras antigas da Holanda e da Alemanha, `bel-1` e `tur-1` no GitHub (ver git log).
  IT-017 (Itália 1898 a 1928/29) pronto em 24/11. A ordem da seção 1.1 e a fila da revisão estão cumpridas; a próxima
  liga espera o Guilherme.
- **Como fazer as eras antigas:**
  - o painel aceita fases regionais + fase final, edição sem jogos e tabela parcial (colunas vazias, posição repetida,
    como no `bra-sp-2` e no `par-1`);
  - a classificação final traz todos os participantes da fase final (e, se der, dos regionais), com o campeão oficial em
    1º;
  - edição sem campeão (guerra) fica com `campeao` vazio e o motivo na `observacao`.
- **Não trate agora achados da revisão nem pendências antigas.** O agente de revisão está fazendo uma revisão profunda e
  vai deixar um plano em `docs/revisao/plano-coleta-europa.md`. Siga esse plano quando o Guilherme disser que é hora.
- **A qualidade das ligas novas não muda:**
  - conferência com as tabelas publicadas;
  - `testar_carga.py`;
  - `documentar.py` e este guia atualizados no mesmo commit;
  - commit e envio com o ok do Guilherme.
- **Ao terminar cada liga, escreva o recado de fim de coleta.** Ele vai no fim de `docs/coleta/pedidos-europa.md`, numa
  seção "Recado de fim de coleta — <slug> — <data>", para o agente 1 e o agente de revisão. Entregue o mesmo texto ao
  Guilherme. Conteúdo:
  1. o que foi feito: temporadas, jogos, clubes, gols com autor, cartões e fontes;
  2. commit(s);
  3. teste de carga;
  4. pedidos ao banco e ao painel;
  5. decisões tomadas (com o motivo) e as que esperam o Guilherme;
  6. o que não deu para coletar e as pendências, com a fonte que poderia resolver;
  7. onde a revisão deve olhar primeiro;
  8. próxima liga.

## 2. O que está pronto

Todos os pacotes abaixo estão no GitHub, passaram no teste de carga e têm relatório em `docs/coleta/<slug>.md`.

| Liga | Temporadas | Jogos | Gols c/ autor | Cartões | Clubes | Último commit |
|---|---|---|---|---|---|---|
| `eng-1` Inglês | 127 (1888/89–2025/26) | 51.330 | 25.878 | 33.166 | 65 | 103ccf1 |
| `esp-1` Espanhol | 95 (1928/29–2025/26) | 27.716 | 25.072 | 51.662 | 63 | 62a8693 |
| `ita-1` Italiano (grupos regionais e finais até 1928/29; Serie A) | 124 (1898–2025/26) | 34.732 | 24.598 | 43.962 | 191 | (ver git log) |
| `ger-1` Alemão (fase final até 1962/63; Bundesliga) | 124 (1902/03–2025/26) | 20.303 | 56.842 | 30.251 | 194 | (ver git log) |
| `fra-1` Francês | 88 (1932/33–2025/26) | 30.466 | 22.613 | 35.434 | 77 | 469f615 |
| `por-1` Português | 92 (1934/35–2025/26) | 20.978 | 18.958 | 30.915 | 73 | c0ddbdd |
| `ned-1` Holandês (fase final até 1955/56; Eredivisie) | 138 (1888/89–2025/26) | 21.878 | 23.019 | 24.431 | 93 | (ver git log) |
| `sco-1` Escocês | 129 (1890/91–2025/26) | 33.076 | 14.565 | 19.812 | 46 | 2fef629 |
| `bel-1` Belga | 123 (1895/96–2025/26) | 28.712 | 12.031 | 18.167 | 81 | f4a1701 |
| `tur-1` Turco (era antiga até 1958; liga nacional) | 97 (1924–2025/26) | 20.971 | 13.891 | 23.395 | 168 | (ver git log) |
| `gdr-1` Alemanha Oriental (zona soviética e DDR-Oberliga) | 44 (1948–1990/91) | 8.062 | 0 | 0 | 52 | (ver git log) |
| `gre-1` Grego (fase nacional até 1958/59; Alpha Ethniki e Super League) | 90 (1927/28–2025/26) | 18.689 | 8.900 | 20.025 | 69 | (ver git log) |
| `cze-1` Tcheco (liga da República Tcheca) | 33 (1993/94–2025/26) | 8.234 | 7.121 | 0 | 35 | (ver git log) |
| `tch-1` Tchecoslovaco (com o Protetorado; 1948 não oficial) | 68 (1925–1992/93) | 11.791 | 0 | 0 | 66 | (ver git log) |
| `pol-1` Polonês (torneios até 1926, 1946 e 1947; liga) | 98 (1921–2025/26) | 19.667 | 0 | 0 | 103 | (ver git log) |
| `nor-1` Norueguês (Norgesserien, Hovedserien, Eliteserien) | 80 (1937/38–2025) | 12.368 | 14.830 | 11.950 | 128 | (ver git log) |
| `den-1` Dinamarquês (Landsfodboldturneringen, liga, Superliga) | 112 (1912/13–2025/26) | 14.016 | 11.661 | 12.026 | 72 | (ver git log) |
| `cyp-1` Cipriota | 86 (1934/35–2025/26) | 13.465 | 0 | 0 | 46 | (ver git log) |
| `sui-1` Suíço | 127 (1898/99–2025/26) | 21.965 | 8.232 | 12.960 | 65 | (ver git log) |
| `aut-1` Austríaco | 114 (1911/12–2025/26) | 18.673 | 8.349 | 12.751 | 81 | (ver git log) |

Todas as ligas vão até 2025/26, a última temporada terminada. O agente 1 já carregou e publicou Inglês, Espanhol, Italiano
e Alemão até 2024/25 (`docs/coleta/pedidos-europa.md`, respostas dele). Os recados para recarregar Espanhol, Italiano,
Alemão e Francês (com 2025/26) e carregar o Português já estão lá.

**Quando terminar uma temporada nova** (2026/27 termina em maio de 2027), estenda cada liga:
- a) mude `TEMPORADAS` em `edicoes.py` e os `range(..., 2026)` de `baixar.py` e `importar.py`;
- b) baixe com `python coleta/<slug>/baixar.py fd ogol=<ano>-<ano> wiki rsssf espn`; apague antes as listas de campeões
  e de artilheiros já baixadas, para virem atualizadas;
- c) ponha o ano em `SO_FD` do importador, porque o engsoccerdata demora a trazer a temporada nova e a base vem do
  football-data (no Francês a temporada sai do ogol, pelo `reparar`; no Português o ogol já é a base);
- d) importe, teste a carga e rode o `documentar.py`.

**Rebaixamento na última temporada:** como não há temporada seguinte para comparar, vale a marca da Wikipédia.
- A marca de play-off não é rebaixamento.
- Confira o resultado do play-off e ponha quem perdeu à mão (`PLAYOFF_PERDIDO` no Alemão; no Português, o importador
  baixa a temporada seguinte do ogol).

## 3. De onde continuar (pendências, em ordem)

**Revisão profunda (plano `docs/revisao/plano-coleta-europa.md`): corrigida em 23/11/2026**, liga a liga, a pedido do
Guilherme. Commits:
- 5a1d3ea: IT-002, QE-002;
- 5794549: Italiano;
- 3d2db74: Espanhol;
- db95ab2: Inglês;
- f2cfcbc: Francês;
- 28d0534: Alemão;
- b4175a0: Português;
- 692670f e e22bf60: tradutor comum.

**Rodada de fechamento (24/11/2026, a pedido do Guilherme: "não ter nada pendente antes de uma nova etapa").** Nada
ficou em aberto na coleta. Em `documentar.py`, as sobras estão em três dicionários:
- `PENDENCIAS`: o que falta fazer. Está vazio;
- `LIMITES`: limites de fonte, fechados. Nenhuma fonte em lote tem o dado, e o item só volta com uma fonte nova;
- `REVISAO`: decisões da coleta que o agente de revisão confere (fusões da Holanda, tabelas da Escócia, Kayseri,
  clubes da RDA e da era antiga da Itália).

O que foi resolvido na rodada:
- **DE-004:** o ogol concorda com a base nas 3 datas; fica a base (EXPLICACOES de 1964, 1969 e 1978 no
  `ger-1/importar.py`);
- **Alemão 1947/48:** a Wikipédia em alemão confirma os placares da RSSSF (EXPLICACOES de 1947 no `ger-1/antigo.py`);
- **Italiano 1953/54:** o triangular de rebaixamento (Udinese, SPAL e Palermo) entrou com placares, datas, cidades e
  autores dos gols da RSSSF (`EXTRAS` em `ita-1/spareggi.py`);
- **nomes da ESPN:** varredura dos nomes em formato de documento que repetem um jogador do mesmo clube e temporada com o
  nome de jogo. Foram 29 trocas em `nomes_jogadores.py`, em 7 ligas;
- **fechados como limite de fonte:**
  - PT-010: sem terceira fonte; explicado em EXPLICACOES de 1938 e 1939 no `por-1/importar.py`;
  - FR-005 e FR-017: só o jornal da época decidiria;
  - Turco 1962/63: o grupo de classificação não está no ogol nem nas Wikipédias en e tr;
  - PT-020, FR-009 (1 ou 2 dias), FR-022, autores dos gols antes da ESPN e ligas regionais: dados só jogo a jogo.

Também na rodada:
- a ordem dos clubes empatados em tudo na classificação montada da era antiga do Italiano agora é alfabética (antes
  mudava a cada execução);
- o índice da documentação mostra a primeira e a última temporada pelo ano, e não pela ordem das linhas.

Antes, já feito: IT-017 (Itália 1898-1929), em 24/11 (`coleta/ita-1/antigo.py`, Wikipédia em italiano).

Ferramentas novas no código comum, para as próximas ligas:
- `notas_wiki.py`: notas da Wikipédia em português; nota nova sem tradução para o importador;
- `nomes_jogadores.py`: nomes da ESPN em formato de documento, aplicado ao gravar o pacote;
- `bdfutbol.py`: página de temporada do BDFutbol (árbitro, estádio);
- `ogol_ficha.py`: autores dos gols na ficha do ogol. O importador lista as fichas que faltam em
  `data/coleta/<slug>/fichas_pendentes.json`, e `baixar.py fichas` as baixa. Vários minutos do mesmo jogador vêm
  separados por espaço ("44' 69'"; corrigido em 08/12, PT-019);
- `transfermarkt.py` (08/12, PT-019 e DE-010): calendário da temporada e autores dos gols na ficha do transfermarkt, para
  os jogos que seguem sem autor depois da ESPN, da RSSSF e do ogol. O importador lista em
  `data/coleta/<slug>/tm_pendentes.json`, e `baixar.py tm` baixa (calendários e fichas em `data/cache/tm-<slug>/`). Em
  uso no por-1 e no ger-1. O site pode bloquear (405) depois de muitos pedidos: esperar e rodar de novo, sem trocar o
  User-Agent;
- `nomes_jogadores.unificar()` (08/12, RC4-015): no mesmo clube, nomes que só diferem por acento, hífen ou maiúscula
  ficam com uma grafia (a de mais acentos), em todas as ligas ao gravar o pacote; `DOIS_JOGADORES` guarda as exceções.

Correções em lote ficam em `data/coleta/<slug>/correcoes/` (datas, jogos a tavolino), com a fonte de cada linha.

1. **EN-016 (revisão, baixa): resolvido** nas correções do Inglês de 23/11 (db95ab2): os 12 jogos têm os autores pela
   ficha do BDFutbol (`GOLS_MANUAIS` em `coleta/eng-1/importar.py`, 37 gols); conferido em 24/11: nenhum jogo do Inglês
   com gols ficou sem autor desde 2002/03. Nenhum achado da revisão segue aberto para a coleta Europa.
2. **Ordem de coleta: plano único de coleta (`docs/coleta/plano-de-coleta.md`, Guilherme, 25/11/2026). Vale acima
   do resto deste guia.**
   - **Fases** (só se passa à seguinte quando a anterior terminar na região inteira):
     1. 1ª divisão de **todas** as federações (`<pais>-1`), inclusive as pequenas. Os países que não existem mais entram
        como competição à parte, logo depois do sucessor;
     2. copa nacional de cada federação (`<pais>-copa`, `tipo` "copa"), começando pelo `eng-copa` (FA Cup);
     3. 2ªs divisões (`<pais>-2`);
     4. o resto: 3ª divisão e abaixo, supercopa e copa da liga, torneios regionais.
   - **Ordem dos países:** coeficiente de países da UEFA, numa foto de 24/11/2026, fixa: não muda quando o ranking mudar.
     Fonte: [UEFA coefficient, Wikipédia](https://en.wikipedia.org/wiki/UEFA_coefficient), tabela "as of 24 November
     2026" (a mesma do [ranking da UEFA](https://www.uefa.com/nationalassociations/uefarankings/country/)). O que já
     está pronto fica pronto; segue-se do primeiro país que falta.
   - **Uma competição por vez:** pesquisa do escopo, proposta curta ao Guilherme com a recomendação, só começa com o ok
     dele, e a decisão fica registrada aqui. Se ele disser "decida você", vale o que a federação reconhece.
   - **Entrega:** teste de carga, `documentar.py`, este guia e o recado de fim de coleta. Pedir o ok ao Guilherme, que vale
     para o commit e o push juntos.

   | Rank UEFA | Federação | Situação |
   |---|---|---|
   | 1 | Inglaterra | **pronta** `eng-1` |
   | 2 | Itália | **pronta** `ita-1` |
   | 3 | Espanha | **pronta** `esp-1` |
   | 4 | Alemanha | **pronta** `ger-1` (e gdr-1, Alemanha Oriental) |
   | 5 | França | **pronta** `fra-1` |
   | 6 | Portugal | **pronta** `por-1` |
   | 7 | Bélgica | **pronta** `bel-1` |
   | 8 | Holanda | **pronta** `ned-1` |
   | 9 | Turquia | **pronta** `tur-1` |
   | 10 | Grécia | **pronta** `gre-1` (24/11) |
   | 11 | Tchéquia | **pronta** `cze-1` (25/11); a Tchecoslováquia também: **pronta** `tch-1` (25/11) |
   | 12 | Polônia | **pronta** `pol-1` (25/11) |
   | 13 | Noruega | **pronta** `nor-1` (25/11) |
   | 14 | Dinamarca | **pronta** `den-1` (27/11) |
   | 15 | Chipre | **pronta** `cyp-1` (27/11) |
   | 16 | Suíça | **pronta** `sui-1` (02/12) |
   | 17 | Áustria | **pronta** `aut-1` (02/12) |
   | 18 | Hungria | **pronta** `hun-1` (09/12) |
   | 19 | Croácia | **pronta** `cro-1` (09/12) |
   | 20 | Suécia | **pronta** `swe-1` (16/12) |
   | 21 | Escócia | **pronta** `sco-1` |
   | 22 | Romênia | **pronta** `rou-1` (16/12) |
   | 23 | Ucrânia | **pronta** `ukr-1` (16/12) |
   | 24 | Azerbaijão | **pronta** `aze-1` (16/12) |
   | 25 | Israel | **pronta** `isr-1` (16/12) |
   | 26 | Eslovênia | **pronta** `svn-1` (22/12) |
   | 27 | Eslováquia | **pronta** `svk-1` (22/12) |
   | 28 | Bulgária | **pronta** `bul-1` (22/12) |
   | 29 | Sérvia | **pronta** `srb-1` (22/12); a Iugoslávia **pronta** `yug-1` (22/12) |
   | 30 | Rússia | **pronta** `rus-1` (22/12); a URSS, **pronta** `urs-1` (23/12) |
   | 31 | Islândia | **pronta** `isl-1` (22/12) |
   | 32 | Irlanda | **pronta** `irl-1` (22/12) |
   | 33 | Armênia | **pronta** `arm-1` (22/12) |
   | 34 | Letônia | **pronta** `lva-1` (22/12) |
   | 35 | Bósnia | **pronta** `bih-1` (22/12) |
   | 36 | Kosovo | **pronta** `kvx-1` (23/12) |
   | 37 | Finlândia | **pronta** `fin-1` (23/12) |
   | 38 | Cazaquistão | **pronta** `kaz-1` (23/12) |
   | 39 | Liechtenstein | sem liga própria (clubes no campeonato suíço): pula a fase 1; entra na fase 2 se tiver copa |
   | 40 | Moldávia | **pronta** `mda-1` (23/12) |
   | 41 | Ilhas Faroé | **pronta** `fro-1` (23/12) |
   | 42 | Albânia | **pronta** `alb-1` (23/12) |
   | 43 | Macedônia do Norte | **pronta** `mkd-1` (23/12) |
   | 44 | Belarus | **pronta** `blr-1` (23/12) |
   | 45 | Lituânia | **pronta** `ltu-1` (23/12) |
   | 46 | Gibraltar | **pronta** `gib-1` (23/12) |
   | 47 | Andorra | **pronta** `and-1` (23/12) |
   | 48 | Malta | **pronta** `mlt-1` (23/12) |
   | 49 | Estônia | **pronta** `est-1` (23/12) |
   | 50 | Geórgia | **pronta** `geo-1` (23/12) |
   | 51 | Irlanda do Norte | **pronta** `nir-1` (23/12) |
   | 52 | Luxemburgo | **pronta** `lux-1` (23/12) |
   | 53 | Montenegro | **pronta** `mne-1` (23/12) |
   | 54 | País de Gales | **pronta** `wal-1` (23/12) |
   | 55 | San Marino | **pronta** `smr-1` (23/12) |

   **Tchecoslováquia (`tch-1`), escopo aprovado pelo Guilherme em 25/11/2026:** 1925 a 1992/93, com a liga do Protetorado
   da Boêmia e Morávia (1938/39-1943/44); o outono de 1948 como edição não oficial; ficam de fora a Boêmia Central antes
   de 1925, o campeonato amador, 1944/45 (abandonado) e a liga eslovaca da guerra (vai com a Eslováquia). Pronta em
   25/11/2026.

   **Polônia (`pol-1`), escopo aprovado pelo Guilherme em 25/11/2026:** de 1921 a 2025/26, os 98 títulos que a
   federação (PZPN) reconhece, como a lista da RSSSF: torneios entre os campeões regionais (1921-1926, 1946 e 1947), liga
   de 1927 a 1938 e desde 1948 (1962 só com a primavera; 1962/63 em diante, outono a primavera). Ficam de fora 1920
   (abandonado), 1924 (não disputado), 1939 (interrompido pela guerra) e as ligas municipais de 1940-1945. 1951: campeão
   o Ruch, pela Copa (a Wisła venceu a liga); 1992/93: o Lech, depois dos dois jogos anulados. Bônus de 1986/87 a 1989/90
   em `ajuste_pontos`. Pronta em 25/11/2026.

   **Noruega (`nor-1`), escopo aprovado pelo Guilherme em 25/11/2026:** de 1937/38 a 2025, os 79 títulos de liga que a
   federação reconhece, como a lista da RSSSF: Norgesserien (1937/38, 1938/39, 1947/48: grupos regionais e mata-mata),
   Hovedserien (1948/49-1961/62), 1. divisjon, Tippeligaen e Eliteserien (ano civil desde 1963). Ficam de fora a
   Prøveligaen de 1914-16 (teste), 1939/40 (interrompida) e a copa (o "campeão norueguês" até 1937 era o da copa: fase 2,
   `nor-copa`). 2026 entra quando a temporada terminar. Pronta em 25/11/2026.

   **Dinamarca (`den-1`), escopo aprovado pelo Guilherme em 25/11/2026:** de 1912/13 a 2025/26, os 112 títulos que a
   federação reconhece, como a lista da RSSSF: Landsfodboldturneringen (1912/13-1926/27), liga desde 1928/29, torneio da
   guerra (1940/41-1944/45), 1. division e Superliga (1991 só a primavera). Ficam de fora Copenhague de 1889 a 1912
   (regional), 1914/15 (suspenso), 1927/28 (sem campeão) e 2026/27. Pronta em 27/11/2026.

   **Chipre (`cyp-1`), escopo aprovado pelo Guilherme em 27/11/2026:** de 1934/35 a 2025/26, os 86 títulos que a
   federação reconhece, como a lista da RSSSF. Ficam de fora os não oficiais de 1931/32 a 1933/34 e as temporadas sem
   campeão (1941/42 a 1943/44, 1958/59, 1963/64 e 2019/20). Pronta em 27/11/2026.

   **Suíça (`sui-1`), escopo aprovado pelo Guilherme em 27/11/2026:** de 1898/99 a 2025/26, os 127 títulos que a
   federação reconhece, como a lista da RSSSF. Ficam de fora 1897/98 (não oficial), 1922/23 (título não dado) e 2026/27
   (em andamento); de 1987/88 a 2002/03, o grupo de acesso e rebaixamento com clubes da 2ª divisão. Pronta em 02/12/2026.

   **Áustria (`aut-1`), escopo aprovado pelo Guilherme em 02/12/2026:** de 1911/12 a 2025/26, os 114 campeonatos
   (Erste Klasse, Nationalliga, Gauliga Ostmark e Donau-Alpenland, Staatsliga, Bundesliga). Ficam de fora 1944/45
   (interrompido) e 2026/27 (em andamento); de 1985/86 a 1992/93, o grupo intermediário com clubes da 2ª divisão. Pronta
   em 02/12/2026.

   **Hungria (`hun-1`), escopo aprovado pelo Guilherme em 09/12/2026:** de 1901 a 2025/26, os 124 títulos da lista da
   RSSSF (hongchamp.html; os campeonatos da guerra de 1916/17 a 1918/19 contam). Ficam de fora 1914 e 1915 (não
   oficiais), 1944 e 1956 (abandonados) e 2026/27 (em andamento). Temporadas de ano civil: 1901 a 1905, 1945, 1950 a 1957
   e 1963 a 1970 (1949/50 e 1950 são dois títulos, como 1970 e 1970/71). Era amadora (1901 a 1925/26): a liga de
   Budapeste é a base; a fase nacional contra os campeões do interior (as disputadas: 1908/09, 1922/23 a 1925/26) entra como fase extra; os
   campeonatos regionais ficam de fora. Pronta em 09/12/2026: 124 edições, 23.938 jogos, 115 clubes;
   base na matriz da Wikipédia até 1999/00 (o ogol só tem jogos desde 2000/01) e em 2000/01-2001/02 (fases que o ogol
   não separa, com as datas dele); ogol desde 2002/03; sem ESPN e football-data (sem autores e cartões); tabelas da
   RSSSF por década (honghist1900 a honghist1980) e por temporada desde 1992/93; W.O. "+:-" da matriz = 3-0 sem gols.
   Parecer da revisão de 10/12 (HUN1-001 a 022, D-70 a D-74) aplicado em 15/12/2026: 124 edições, 24.015 jogos (os grupos
   de rebaixamento de 2001/02 a 2003/04 entraram); 3ª fonte nos casos apontados: magyarfutball.hu (tabelas e notas),
   transfermarkt e Wikipédia húngara, cada correção como constante no `importar.py` com a fonte; 107 das 124
   classificações iguais às do magyarfutball (as outras 17 explicadas em `docs/coleta/pedidos-europa.md`).

   **Croácia (`cro-1`), escopo aprovado pelo Guilherme em 09/12/2026:** de 1992 a 2025/26, os 35 títulos da 1ª divisão
   desde a independência (RSSSF, tablesk/kroachamp.html). Ficam de fora os regionais antes de 1941, os campeonatos da
   guerra (1940/41 a 1943/44, que a RSSSF lista fora da contagem), 1946 e as ligas da república dentro da Iugoslávia, e
   2026/27. Pronta em 09/12/2026: 35 edições, 7.010 jogos, 41 clubes; base no ogol (todas as temporadas; 1992 = "1991/92"
   no ogol), tabelas e matrizes da Wikipédia (matrizes "legs=2" lidas com `wiki_tabela.resultados(..., pernas=True)`),
   páginas da RSSSF por temporada (UTF-16 desde 2009/10; jogos com data desde 1997/98, usados para corrigir placar,
   mando e W.O. quando a matriz concorda); sem ESPN e football-data (sem autores e cartões). 1995/96: liga A + 2ª fase
   inteira (grupo do título e play-off da liga A, com os dois clubes da liga B que a jogaram), liga B fora.

   **Suécia (`swe-1`), escopo aprovado pelo Guilherme em 16/12/2026 (opção A):** os 126 títulos que a federação
   reconhece (RSSSF tablesz/zwedchamp.html; svenskfotboll.se): a copa Svenska Mästerskapet de 1896 a 1925 (30 títulos,
   edições de mata-mata, como as finais alemãs no ger-1; jogos pela Wikipédia sueca, "Svenska mästerskapet i fotboll
   AAAA"), a Allsvenskan de 1924/25 a 1929/30 como edições não oficiais (sem título) e a Allsvenskan de 1930/31 a 2026
   (96 títulos), com o play-off de 1982 a 1990 e a Mästerskapsserien de 1991 e 1992 como fases. Ficam de fora a Svenska
   Serien (1910 a 1924), a Kvalsvenskan de 1991 e 1992 (com a 2ª divisão) e 2027. Fontes: ogol ("liga-sueca", rótulo
   de um ano: "1940" = 1939/40) desde 1939/40; Wikipédia (en) com tabela e matriz desde 1924/25; ESPN ("swe.1") desde
   2009; football-data (new/SWE.csv) desde 2012; RSSSF. Pronta em 16/12/2026: 132 edições, 17.507 jogos, 170 clubes,
   11.967 gols com autor (ESPN desde 2008; a copa, pelas fichas da Wikipédia sueca); 88 temporadas fecham com as duas
   tabelas; os 126 títulos iguais aos da RSSSF. Leitor da copa em `coleta/swe-1/copa.py` (modelos {{Resultat}}); o
   importador veio do da hun-1 (`coleta/swe-1/importar.py`, com a copa em `montar_copa`).

   **Romênia (`rou-1`), pronta em 16/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** os 108 títulos
   da RSSSF e da Wikipédia: os torneios de Bucareste e Ploiești de 1909/10 a 1920/21 (só as tabelas finais,
   `montar_antigas`), o mata-mata nacional de 1921/22 a 1931/32 (RSSSF + fichas da Wikipédia, `montar_mata`; leitor em
   `coleta/rou-1/rsssf_rou.py`) e a Divizia A / Liga I desde 1932/33 (matriz até 1940/41 e em 1954; ogol desde
   1946/47). Cadastro em `clubes_rou.py`, com a regra da temporada (`por_temporada`) para Craiova, Farul, Târgu Mureș,
   Iași e os códigos do ogol divididos; o ogol de 1954-1956 com o ano seguinte (`OGOL_ROTULO` em `edicoes.py`). O
   importador veio do da swe-1. Recado de fim de coleta no fim de `docs/coleta/pedidos-europa.md` (1920/21 confirmado
   pelo Guilherme: Tricolor).

   **Ucrânia (`ukr-1`), pronta em 16/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** as 35 temporadas
   da Vyshcha Liha / Premier League, de 1992 a 2025/26 (2021/22 interrompida, sem campeão). Base no ogol
   ("liga-ucraniana"; 1992 = a edição "1991/92"), conferido com a matriz da Wikipédia; 1992 em dois grupos pela matriz,
   com a final e o 3º lugar da RSSSF e as datas do ogol. As páginas da RSSSF desde 2022/23 vêm em UTF-16
   (`texto_rsssf`). "ANU" no ogol é o jogo decidido fora de campo (fica com o placar da matriz), menos as rodadas que
   não houve depois da interrupção de 2021/22. W.O. sem os gols nas tabelas (até 2004/05, 2015/16, 2019/20). Cadastro
   em `clubes_ukr.py` (um clube por artigo, seguindo os redirecionamentos: os dois Kryvbas juntos). O importador veio
   do da rou-1, sem as partes antigas. Recado de fim de coleta no fim de `docs/coleta/pedidos-europa.md`.

   **Azerbaijão (`aze-1`), pronta em 16/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** as 33 temporadas
   com campeão, de 1992 a 2025/26 (sem 2001/02, abandonada e anulada, e 2002/03, que não houve). O ogol
   ("premyer-liqasi") só tem os jogos desde 2003/04 (`OGOL_DESDE`); de 1992 a 2000/01 a base é a matriz da Wikipédia,
   sem datas, com os W.O. sem placar ("–" e a nota "rated with 2–0 points") decididos pelas tabelas (`resolver_wo`) e o
   clube retirado de 1992 (`RETIRADO_WO`). 1993: semifinais e final pelas fichas da Wikipédia. Notas de rodapé com
   modelos aninhados dentro do placar da matriz saem inteiras (2016/17). Cadastro em `clubes_aze.py` (o código "Araz FK"
   do ogol muda de clube em 2014). O importador veio do da ukr-1. A RSSSF traz os autores dos gols nas páginas recentes
   (fonte possível para depois). Recado de fim de coleta no fim de `docs/coleta/pedidos-europa.md`.

   **Israel (`isr-1`), pronta em 16/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** os 74 campeões do
   Estado de Israel, de 1949/50 a 2025/26 (sem a Liga da Palestina). O ogol ("liga-israelita") tem os jogos desde 1985/86
   (`OGOL_DESDE`); antes, a matriz da Wikipédia. A RSSSF: `israhist.html` (seções por temporada) até 1987/88, depois uma
   página por temporada; artilheiros em `isratops.html`. Trava nova no importador: as trocas pela matriz só ficam quando
   melhoram a conferência da temporada inteira (a matriz israelense de 3 e 4 turnos troca clubes). ESPN de 2016/17 a
   2024/25 (lances só em 2020/21). O importador veio do da aze-1. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Eslovênia (`svn-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** as 35 temporadas
   da PrvaLiga, de 1991/92 a 2025/26. Base no ogol ("liga-eslovena", todos os jogos desde 1991/92), conferido com a matriz
   da Wikipédia. Leitor da matriz: o formato "match1_"/"match2_" de 2025/26 vira dois quadros, e placar impossível
   ("1962–2004") sai. Clube excluído com os jogos depois de uma rodada anulados (`EXCLUIDO_APOS`, Korotan 2002/03); não
   entra jogo da matriz quando o ogol já tem todos. Artilheiros pela RSSSF (slovtops.html). O importador veio do da
   isr-1. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Eslováquia (`svk-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** as 33 temporadas
   de 1993/94 a 2025/26. O ogol ("liga-eslovaca") só tem os jogos desde 2002/03 (`OGOL_DESDE`); antes, a matriz da
   Wikipédia. RSSSF: slowYY.html / slowYYYY.html; campeões em slowchamp.html e artilheiros em slowtops.html. 11 clubes
   com o mesmo nome do tch-1 (o histórico junta as duas ligas). O importador veio do da svn-1. Recado no fim de
   `docs/coleta/pedidos-europa.md`.

   **Bulgária (`bul-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** os 100 títulos de
   1924/25 a 2025/26. O mata-mata (1924/25 a 1947/48, sem a Divisão Nacional) sai da RSSSF (bulghist.html, leitor
   `coleta/bul-1/rsssf_bul.py`), com os clubes pelos links da Wikipédia da temporada, as datas das páginas bulgYY.html
   (até 1936/37) e as fichas das finais (`montar_mata`, no fim do importador). A liga: o ogol ("liga-bulgara") desde
   1999/00 (`OGOL_DESDE`), a matriz da Wikipédia antes. 0-0 sem ponto de 1984/85 a 1986/87 (`SEM_PONTO_0A0`). Os
   refundados que o ogol junta num código (Chernomorets, Etar, Neftochimic, Pirin) ficam em `FAMILIAS`. O importador veio
   do da svk-1. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Sérvia (`srb-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** as 34 temporadas de
   1992/93 a 2025/26 (RF Iugoslávia, Sérvia e Montenegro, Sérvia). O ogol tem três competições ("liga-jugoslava",
   "liga-servia-e-montenegro", "liga-servia": `ogol_competicao` em edicoes.py) e os jogos só em 1999/00 e desde 2003/04;
   nos outros anos, a matriz da Wikipédia, com a rodada, a data e o 3º placar das rodadas da RSSSF (1995/96 a 2002/03:
   `rodadas_rsssf`, `nome_rs_curto`, `casar_rsssf`). O formato IA/IB de 1993/94 a 1997/98 está em `liga_ia_ib`. As páginas
   da RSSSF da Iugoslávia vêm em ISO-8859-2. O importador veio do da bul-1, sem o mata-mata. Recado no fim de
   `docs/coleta/pedidos-europa.md`.

   **Coleta em paralelo (22/12/2026, pedido do Guilherme):** as 7 ligas abaixo foram feitas ao mesmo tempo, um agente
   por liga, cada um só nos arquivos da sua liga (o cadastro `clubes_<xx>.py`, a pasta `coleta/<slug>/`, os dados e o
   relatório). O agente principal juntou os arquivos comuns (notas_wiki.py, documentar.py, este guia e os recados) e
   refez os testes de carga e as varreduras antes do commit.

   **Iugoslávia (`yug-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são 65 edições,
   de 1923 a 1991/92: os 62 títulos "tradicionais" da RSSSF, mais o torneio das seleções de 1945, o grupo final sérvio
   de 1945/46 e o 1991/92. A pesquisa de escopo dizia 64 porque contou o 1945 dentro dos 62. De 1923 a 1986/87, a base é
   a RSSSF jogo a jogo, lida por `coleta/yug-1/rsssf_yug.py`, que tem dois formatos: o de Terzić, com os autores, até
   1979/80, e o de Bešir de 1980/81 a 1986/87. Ela é conferida com a matriz e a tabela da Wikipédia em `conferir_matriz`
   (trava do isr-1). Os nomes curtos das rodadas são resolvidos entre os clubes da fase pela classe `Nomes`. De 1987/88
   a 1991/92, a base é a matriz da Wikipédia, com as tabelas do joeghist.html (`rsssf_tabelas_finais`) e os pênaltis de
   1988/89 a 1991/92 (`atribuir_penaltis`). As temporadas com fases seguem a D-02 e a D-74 A. O ogol não tem jogos. Os
   redirecionamentos dos links estão em `data/coleta/yug-1/wikipedia/_redirecionamentos.json`, e o cadastro em
   `coleta/comum-europa/clubes_yug.py`, com as chaves do srb, do cro e do svn. As notas novas das tabelas estão no
   MANUAL do notas_wiki.py. O importador foi escrito do zero (sem o ogol), com as regras do srb-1 e da bul-1. O recado
   está no fim de `docs/coleta/pedidos-europa.md`.

   **Rússia (`rus-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** as 34 temporadas de
   1992 a 2025/26 (Top Liga, Top Divisão e Premier Liga). O ano é civil até 2010, 2011/12 durou 18 meses e o
   outono-primavera vale desde 2012/13. O ogol ("liga-russa") tem todos os jogos desde 1992 e é a base. Em 1992 (dois
   grupos e depois os grupos finais) a base é a matriz da Wikipédia, com as datas do ogol. As páginas da RSSSF
   (tablesr/rusAA.html) vêm em UTF-16 e trazem todas as rodadas. O leitor `rodadas_rsssf` dá o voto na conferência, a
   rodada dos grupos finais de 2011/12 (`RODADA_RSSSF`), a data dos jogos remarcados até 2006 e as notas dos resultados
   dados fora de campo (`awd_rsssf`). Desde 2024/25 a RSSSF escreve os nomes com diacríticos (PADROES do clubes_rus.py).
   A ESPN ("rus.1", desde 2007) dá os autores dos gols, os cartões e a hora; a hora do ogol vem no horário de Brasília e
   é convertida para a de Moscou (fuso.py); a meia-noite que o ogol põe quando não tem a hora fica sem hora. O
   importador veio do da srb-1. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Islândia (`isl-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** os 115 títulos de
   1912 a 2026 (Íslandsmót até 1954, 1. deild de 1955 a 1996, Úrvalsdeild de 1997 a 2021, Besta deild karla desde 2022).
   O ogol ("liga-islandesa") só tem os jogos de 1955, 1956 e desde 1970 (`OGOL_COM_JOGOS` em edicoes.py). De 1957 a 1969
   entra a matriz da Wikipédia, com a rodada, a data e o 3º placar das páginas de temporada da RSSSF (`casar_rsssf`, com
   a troca conjunta, o jogo na outra casa do par e `virar_turno_unico` no turno único até 1958). Até 1954, a matriz sem
   datas. O leitor da RSSSF é `coleta/isl-1/rsssf_isl.py`: a ijshist.html (tabelas até 1998, desempates, a eliminatória
   de 1929), as páginas de temporada (rodadas com os autores dos gols, desempates com a 1ª e a 2ª partida) e os formatos
   de 1996 e 1997. Os casos especiais estão no importador: 1913 e 1914 só com o campeão (`SEM_JOGOS`),
   `eliminatoria_1929`, `grupos_1953`, 2020 pela média de pontos (critério "ppj", `INTERROMPIDA_COM_QUEDA`), os
   desempates depois da tabela (`desempates`) e os choques de data do ogol resolvidos pela RSSSF (`resolver_mesmo_dia`).
   Até 1954 ninguém caiu (`SEM_2A`). As notas novas das tabelas estão no MANUAL do notas_wiki.py. O importador veio do
   da srb-1. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Irlanda (`irl-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** as 106 temporadas de
   1921/22 a 2026, os 106 títulos da RSSSF. São 81 de inverno até 2001/02, a transição 2002/03 como edição própria e 24
   de ano civil, de 2003 a 2026, com chaves "1921/22" e "2003". O ogol ("liga-rep-irlanda-116") tem os jogos desde
   1996/97. As edições vão pelo id (`OGOL_ID` em edicoes.py), porque o ogol rotula pelo ano do fim e repete "2003".
   Antes de 1996/97, a base é a matriz da Wikipédia, conferida com as tabelas finais da RSSSF (ierhist.html, lida por
   `secao_hist`). As páginas da RSSSF vêm em cp1252. 1981/82 usa pontos por mando (`CASA_FORA`). 1992/93 e 1993/94 são
   lidos como uma liga só (`SO_A_LIGA`). Os jogos extras pelo título estão em `EXTRA_TITULO`. As correções da matriz
   estão em `MATRIZ_COPIADA` (1950/51), `PERMUTA_MATRIZ` (1992/93), `TROCA_MATRIZ` e `PONTOS_PASSADOS`. Até 1983/84
   ninguém cai (liga por eleição). A ESPN só traz os autores dos gols de 2009 a 2016 e de parte de 2021. Os jogos
   anulados do Dublin City (2006) e do Monaghan United (2012) entram como n/p, fora das tabelas (`JOGOS_ANULADOS`;
   PE-24, decisão do Guilherme, 24/12/2026). 2006 vem das rodadas da RSSSF; 2012 vem do football-data, conferido com a
   matriz da RSSSF. As notas novas das tabelas estão no MANUAL do notas_wiki.py. O importador veio do da srb-1. Recado
   no fim de `docs/coleta/pedidos-europa.md`.

   **Armênia (`arm-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** as 35 edições de
   1992 a 2025/26, ou seja, os 34 títulos e a primavera de transição de 1995, sem campeão (`SEM_CAMPEAO`). 1992 tem dois
   campeões (`CO_CAMPEAO`, coluna `co_campeao`). As chaves são "1992" a "1995", "1995/96", "1996/97", "1997" (o outono),
   "1998" a "2011" e "2012/13" a "2025/26" (`janela` em edicoes.py dá os limites de cada temporada). O ogol
   ("liga-armenia") só tem os jogos desde 2007, e a página da competição não traz o seletor (o baixador usa a de uma
   edição). Antes de 2007, a base é a matriz da Wikipédia, com a rodada, a data e o 3º placar das rodadas da RSSSF
   (`rodadas_rsssf` adaptado às páginas tablesa/armeYY.html; `casar_rsssf`). Os grupos finais de 1992 e 2005 levam só o
   confronto direto (`LEVA_SO_DO_GRUPO`, `ULTIMA_FASE`). Os anulados do ogol ("ANU" e "DA") passam por `anulados_rsssf`
   e `WO_DA`. O importador veio do da srb-1. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Letônia (`lva-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** as 54 edições dos
   títulos da Letônia independente na lista da RSSSF: o campeonato letão de 1922 a 1926, a Virslīga de 1927 a 1939/40 e
   o campeonato de 1991 a 2026. As chaves das temporadas são "1922" ou "1937/38". Antes da guerra só há as tabelas
   finais (`montar_antigas`). A classificação de 1922 a 1926 é a do grupo de Riga; o jogo ou o torneio final com a
   província fica numa fase à parte, como no D-72. 1991 sai das matrizes da RSSSF (`montar_1991`). De 1992 a 2004 a base
   é a matriz da Wikipédia, com as rodadas da RSSSF de 1996 em diante (`rodadas_rsssf` lê também o formato de 1996). A
   base é o ogol ("liga-leta") desde 2005. Em 2008 entram a matriz e a RSSSF, porque o ogol só tem a 1ª fase. De 2005 a
   2007 a rodada vem da RSSSF. O ogol usa o mesmo código para dois clubes em alguns casos, e o cadastro trata isso por
   temporada (`OGOL_TEMPORADA` em clubes_lva.py). A RSSSF muda os nomes curtos por temporada (`RSSSF_NOMES`). A página
   da competição no ogol pode vir trocada, e o baixar.py confere as 35 edições. As notas novas das tabelas estão no
   MANUAL do notas_wiki.py. O importador veio do da srb-1. O recado está no fim de `docs/coleta/pedidos-europa.md`.

   **Bósnia (`bih-1`), pronta em 22/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** os 32 títulos de
   1994/95 a 2025/26: a liga da NSBiH, a Premijer Liga da Federação em 2000/01 e 2001/02 e a nacional desde 2002/03. O
   ogol ("liga-bosnia") só tem os jogos desde 2002/03 (`OGOL_DESDE`). Antes, a base é a matriz da Wikipédia, com a
   rodada, a data e o 3º placar das rodadas da RSSSF (`casar_rsssf`). `rodadas_rsssf` foi reescrito para as três formas
   de linha das páginas bosníacas, e o trecho da liga fica em `RS_TRECHO`. 1994/95 (grupos, rodada preliminar e grupo
   final) sai dos quadros de resultados da Wikipédia (`montar_1995`, `quadros`). O play-off do título com os croatas em
   1997/98 e 1999/00 sai das fichas e dos quadros (`montar_playoff`, `fichas`), com autores dos gols, estádio, público e
   árbitro. Os artilheiros vêm da ficha e da tabela "Top goalscorers" dos artigos (`artilheiros_wiki`). As páginas da
   RSSSF vêm em UTF-8 ou windows-1250. As notas novas das tabelas estão no MANUAL do notas_wiki.py. O importador veio do
   da srb-1. Recado no fim de `docs/coleta/pedidos-europa.md`. Em 24/12/2026 (PE-09), os 7 clubes que saíram depois do
   torneio de guerra de 1994/95 ficaram como não rebaixados (D-18).

   **Coleta em paralelo, 2º lote (23/12/2026):** mais 7 ligas, do mesmo jeito do 1º lote (um agente por liga; o agente
   principal juntou os arquivos comuns e refez os testes de carga e as varreduras antes do commit).

   **Kosovo (`kvx-1`), pronto em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são 33 edições, de
   1991/92 a 2025/26, os títulos "as independent entity in football" da RSSSF: a liga paralela da FFK de 1991/92 a
   1996/97 (só o campeão até 1995/96 e só a tabela em 1996/97) e a Superliga desde 1999/00. Até 2000/01, a base é
   `montar_antigas` (o campeão ou a tabela da RSSSF, e a 14ª rodada de 1999/00). De 2001/02 a 2006/07, sem artigo na
   Wikipédia, são as rodadas da RSSSF, lidas por `coleta/kvx-1/rsssf_kvx.py` (`liga_rsssf`, com os autores de 2003/04 a
   2006/07). De 2007/08 a 2015/16, a matriz da Wikipédia, com `casar_rsssf` (duas passadas). Desde 2016/17, o ogol
   ("liga-kosovo"), completado pela RSSSF em `rsssf_no_ogol` (os W.O. e o jogo que falta). O cadastro é o
   `coleta/comum-europa/clubes_kvx.py`: Prishtina e Trepça têm as mesmas chaves do clubes_yug.py, e o FK Priština do
   srb-1 fica de fora. As notas novas das tabelas estão no MANUAL do notas_wiki.py. O importador veio do da bih-1. O
   recado está no fim de `docs/coleta/pedidos-europa.md`.

   **Finlândia (`fin-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** os 117 títulos de
   1908 a 2026 (sem 1914 e 1943). A era de copa (1908 a 1929, 1940 e 1942) vem da Wikipédia em finlandês, com todas as
   rodadas, e é conferida com as semifinais e as finais da RSSSF. O leitor é `coleta/fin-1/wiki_fi.py`: as tabelas das
   rodadas, as chaves {{4RoundBracket-Byes}} e {{Turnauspuu16}}, as fichas {{Jalkapallo-ottelu}}, as tabelas
   {{Sarjataulukko}} e as matrizes {{Fb r}}. No importador, a era de copa sai de `montar_copa`, e 1945 a 1947 (a liga
   interna da SPL e a fase final contra o TUL) de `montar_fase_final`. A liga desde 1930 usa o ogol ("liga-finlandesa")
   em 1991, 1992, 2000, 2001 e desde 2003. Nos outros anos, a matriz da Wikipédia, com as rodadas da RSSSF em 1998, 1999
   e 2002 (`casar_rsssf`). O mata-mata do título de 1984, 1985 e 1990 está em `playoffs`, os desempates em `desempates`,
   e as tabelas de 2019 vêm da RSSSF (`GRUPOS_RSSSF`). O leitor da RSSSF é `coleta/fin-1/rsssf_fin.py`: a finhist.html
   (as tabelas de 1930 a 2019, os desempates, o mata-mata, as semifinais e as finais da era de copa) e as páginas de
   temporada. Os links dos artigos em finlandês vão ao artigo em inglês pelo interlink
   (`data/coleta/fin-1/wikifi/_interlinks.json`). O importador veio do da isl-1. As notas novas das tabelas foram para o
   MANUAL do notas_wiki.py. Recado no fim de `docs/coleta/pedidos-europa.md`. Em 24/12/2026 (PE-T3), os clubes de nome
   por extenso passaram a aparecer com o nome curto (HJK, TPS, KuPS, MyPa...), pelo `EXIBICAO` do clubes_fin.py; a chave
   não mudou.

   **Cazaquistão (`kaz-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 35
   edições de 1992 a 2026, os títulos "as independent championship" da RSSSF, um por ano civil. Entram todas as fases e
   os jogos de ouro de 1997, 2000 e 2008, na fase "Desempate". 2020 foi interrompida, com o Kairat campeão reconhecido.
   O ogol ("liga-cazaque") tem os jogos desde 2007. Antes disso, a base é a matriz da Wikipédia, com a rodada, a data e
   o 3º placar das rodadas da RSSSF de 1997 a 2006 (`casar_rsssf`). De 1992 a 1994, a 3ª fonte são as matrizes da RSSSF
   (`cruzadas_rsssf`/`casar_cruzada`, novo). Também são novos: as notas de W.O. da RSSSF lidas na linha de baixo
   (`awd_rsssf`, como no rus-1); os autores dos gols das rodadas da RSSSF de 2000 a 2007 e de 2022 a 2026
   (`autores_rsssf`); a regra "2 fontes contra 1" depois da trava do isr-1; e a divisão da tabela com "split6" em dois
   grupos (2010 e 2011). As páginas da RSSSF vêm em UTF-16 ou cp1252, e as grafias mudam muito ("Qayrat", "Tobil",
   "Qızıljar", "Şaxtyor": os `PADROES` de clubes_kaz.py). O importador veio do da arm-1. Pela exceção aprovada, o Zhiger
   fica à parte do Ordabasy ("Zhiger (Shymkent)", com observação no clubes.csv). As notas novas das tabelas foram para o
   MANUAL do notas_wiki.py. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Moldávia (`mda-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 35
   temporadas de 1992 a 2025/26, os títulos "since independence" da RSSSF. Desde 2007/08, a base é o ogol
   ("liga-moldava"), pelo id de cada edição (`OGOL_ID` em edicoes.py): os rótulos são o ano do fim até 2014/15 e há dois
   "2017". Antes, a base é a matriz da Wikipédia, com a rodada, a data, os autores dos gols e o 3º placar das rodadas da
   RSSSF (`rodadas_rsssf`, `autores_rs`, `casar_rsssf`). Desde 2022/23, a matriz das duas fases tem a data do ogol (Faza
   1 e Faza 2, com o 2º quadro "match2_"). Em 2008/09, 2010/11 e 2014/15 o ogol para em março, e o resto vem da matriz,
   com a data da RSSSF. Os jogos de ouro de 2015/16 e 2016/17 estão na fase "Desempate". Os resultados anulados ficam
   fora do pacote (`FORA_ANULADOS`). As páginas da RSSSF misturam UTF-8, entidades e bytes ISO-8859-2 (`texto_rsssf`).
   Os clubes da Transnístria estão com o país MDA e uma observação. O cadastro está em
   `coleta/comum-europa/clubes_mda.py`. As notas novas das tabelas estão no MANUAL do notas_wiki.py. O importador veio
   do da arm-1. O recado está no fim de `docs/coleta/pedidos-europa.md`.

   **Ilhas Faroé (`fro-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** os 84 títulos de
   1942 a 2026; 1944 não foi disputado. A liga se chamou Meistaradeildin até 1975, 1. deild de 1976 a 2004 e teve os
   nomes de patrocínio de 2005 a 2025; em 2026 voltou a se chamar Meistaradeildin. De 1942 a 1946 entra o torneio
   inteiro, pela farhist.html da RSSSF (`torneio_fro`, com o leitor `rsssf_fro.torneio`). Os W.O. "w/o" e "o/w" têm o
   vencedor da Wikipédia (`WO_TORNEIO`), e os grupos sem jogos entram pela tabela da RSSSF. De 1947 a 2004, a base é a
   matriz da Wikipédia, com a rodada, a data, os W.O. ("awarded 0-0 win to ...": `resolver_vazios_rsssf`) e o 3º placar
   das páginas de temporada da RSSSF (`casar_rsssf`; em 1993, 2011 e 2012 a RSSSF só tem a matriz: `rsssf_fro.matriz` e
   `matriz_cruzada`). O ogol ("liga-ilhas-faroe") só tem os jogos desde 2005. Ele troca a página da competição por
   outra, por isso o `baixar.py` confere o canonical. O leitor da RSSSF é `coleta/fro-1/rsssf_fro.py`. Ele lê as páginas
   em cp1252, os formatos com hífen de 1991 e 1995, os jogos anulados ("[annulled]") e os autores com "N.N." e "(og)", e
   corrige três erros de digitação (`CORRIGE_TEXTO`). Até 1975 ninguém caiu (`SEM_2A`); as fusões de 2004, 2007 e 2016 e
   o fim da de 2018 estão em `NAO_REBAIXADOS`. Não houve notas novas das tabelas para o MANUAL do notas_wiki.py. O
   importador veio do da isl-1. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Albânia (`alb-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** os 87 títulos
   oficiais da RSSSF (albachamp.html), de 1930 a 2025/26, sem os torneios da ocupação italiana (1939, 1940 e 1942) e sem
   a 1948/49 anulada (a de 1949 é a alba49a.html). O ogol ("liga-albanesa") tem os jogos desde 1997/98. A 1998/99 vem
   sem a rodada, que sai da RSSSF. Antes de 1997/98, a base é a matriz da Wikipédia, com a rodada e a data das rodadas
   da RSSSF de 1994/95 a 1996/97. De 1930 a 1949, a matriz da RSSSF entra como 3º placar e para o mando (`casar_rsssf`,
   `mando_matriz_rsssf`). As páginas da RSSSF (cp1252) são lidas por `coleta/alb-1/rsssf_alb.py`: as tabelas, as
   matrizes, as rodadas nos dois formatos (o de 1994/95 com o placar no fim) e as decisões depois da tabela. As finais
   dos grupos, os desempates entre clubes da 1ª divisão e o Final Four estão em `desempates` e `ordem_decisoes`. Os
   bônus de 1989/90 e 1995/96 estão em `bonus_jogo`, e o grupo dos 4 de 2025/26, com a metade dos pontos para baixo, em
   `METADE` e `REGULAR_PELA_RODADA`. Os redirecionamentos dos links estão em
   `data/coleta/alb-1/wikipedia/_redirecionamentos.json`. O cadastro fica em `coleta/comum-europa/clubes_alb.py`, com a
   exceção da Dinamo Durrës e os nomes de época em `NOMES_EPOCA`. As notas novas das tabelas foram para o MANUAL do
   notas_wiki.py. O importador veio do da isl-1. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Macedônia do Norte (`mkd-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 34
   temporadas de 1992/93 a 2025/26: os 33 títulos da RSSSF mais 2019/20, interrompida e sem campeão, como na RSSSF. O
   ogol ("liga-macedonia") tem no mesmo slug a liga da república iugoslava, e o baixador só pega as edições do escopo.
   Ele só tem os jogos desde 2005/06 (`OGOL_DESDE`). Antes disso, e em 2014/15 e 2015/16 (`MATRIZ_COM_DATAS_OGOL`), a
   base é a matriz da Wikipédia, com a rodada, a data, o 3º placar e os autores dos gols das rodadas da RSSSF
   (`casar_rsssf`, `autores_rs`, copiado da isl-1). O trecho da liga nas páginas da RSSSF fica entre `RS_INICIO` e
   `RS_FIM`, e as datas de rodada fora da sequência são descartadas (`RS_DATA_FORA`). Uma correção nova vem depois da
   trava do isr-1: o jogo do ogol que diverge da RSSSF da mesma rodada e da matriz, quando as duas concordam, fica como
   elas (o mando trocado de 2018/19). Os jogos anulados de 1997/98 e 2009/10 (placar em itálico na matriz) ficam fora
   (`ANULADOS_FORA`), e o Pobeda de 2009/10 entra no fim sem números (`SEM_NUMEROS_FIM`). A barragem 14º x 15º de
   1993/94 vem da ficha (`montar_barragem`). Os artilheiros vêm dos artigos e são conferidos com fyromtops.html
   (`conferir_artilheiros`). Cadastro em `coleta/comum-europa/clubes_mkd.py`, com as chaves do yug para Vardar,
   Pelister, Rabotnički e Teteks. As notas novas das tabelas estão no MANUAL do notas_wiki.py. O importador veio do da
   bih-1. Recado no fim de `docs/coleta/pedidos-europa.md`. Observação a mais na linha da classificação: `OBS_LINHA`
   (24/12/2026, o Vardar de 2010/11, PE-T5).

   **Coleta em paralelo, 3º lote (23/12/2026):** mais 7 ligas, do mesmo jeito do 1º e do 2º lote (um agente por liga; o
   agente principal juntou os arquivos comuns e refez os testes de carga e as varreduras antes do commit).

   **Bielorrússia (`blr-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 36
   temporadas da liga independente, de 1992 a 2026: a primavera de 1992, 1992/93 a 1994/95 (outono-primavera), o outono
   de transição de 1995 e o ano civil desde 1996. A de 2022 fica sem campeão, porque o título do Shakhtyor foi cassado.
   O ogol tem os jogos desde 1999, e o baixador usa os ids das edições (`OGOL_ID` em edicoes.py), porque numa das vezes
   o ogol devolveu a página de outra competição. De 1992 a 1998, a base é a matriz da Wikipédia, com a rodada, a data,
   os autores e o 3º placar das rodadas da RSSSF (`rodadas_rsssf`, `casar_rsssf`). A RSSSF vem em ASCII, cp1252, UTF-16
   e UTF-8 com o BOM (`texto_rsssf`) e escreve os nomes em russo, em bielorrusso e no alfabeto latino bielorrusso
   ("Šachcior", "Pramień" = Luch). As várias formas dos autores dos gols estão em `autores_rs` e `_minutos_1997`. O
   importador veio do da mda-1 e ganhou o critério pontos-vitórias-confronto (`vitorias_confronto`), a derrota para os
   dois no ogol (`DERROTA_DOIS_OGOL`) e os W.O. que a matriz mostra com placar (`WO_MATRIZ`). As notas novas das tabelas
   foram para o MANUAL do notas_wiki.py. O recado está no fim de `docs/coleta/pedidos-europa.md`.

   **Lituânia (`ltu-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 56 edições
   dos títulos da Lituânia independente na RSSSF: 18 do entreguerras (1922 a 1936, "1937", que é a 1ª temporada de
   outono a primavera e fica com a chave da RSSSF, 1937/38 e 1938/39) e 38 desde 1990 (1990, 1991, 1991/92 a 1998/99, o
   outono de transição de 1999 e 2000 a 2026). O ogol ("liga-lituana") tem os jogos desde 2005, com 2007 sem rodada. De
   1991 a 2004 a base é a matriz da Wikipédia, com as rodadas da RSSSF lidas por um leitor novo para os formatos
   lituanos (`rodadas_rsssf`, `_jogo_rs`, `_linha_data`). As páginas lito03 e lito04 misturam o Windows-1252 com o
   Windows-1257 (`texto_rsssf`). O entreguerras sai da litohist.html (`montar_antigas`: tabelas, finais, desempates e o
   mata-mata de 1930 e de 1935). 1990 sai da tabela da Aukščiausioji lyga e das fichas do mata-mata na Wikipédia em
   lituano (`montar_1990`, com os autores dos gols). O importador veio do da lva-1, e as notas novas das tabelas foram
   para o MANUAL do notas_wiki.py. Recado no fim de `docs/coleta/pedidos-europa.md`. Em 24/12/2026 (PE-29), o "Sakalas
   Šiauliai" de antes da guerra e o de 2001 a 2003 ganhou chave própria, separado do FK Kareda: são 120 clubes, eram
   119; o Kareda de 2000 não caiu (excluído por ser time-satélite, D-18).

   **Gibraltar (`gib-1`), pronto em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são 112 edições,
   de 1907/08 a 2025/26, e 113 títulos contando o de 1984/85, dividido entre o Glacis United e o Lincoln (co_campeao).
   São os títulos da lista da RSSSF (gibchamp.html), sem as 7 temporadas sem campeão e sem os "campeões" de 1895/96 a
   1905/06 da Wikipédia. Até 1998/99, a base é `montar_antigas`: em 81 edições, só o campeão; em 1952/53, também os 2
   jogos da RSSSF; em 1950/51, 1951/52, 1993/94, 1994/95 e 1998/99, a tabela da RSSSF, e em 1950/51 também o desempate
   do título. De 1999/00 a 2010/11, sem artigo na Wikipédia, a base são as rodadas da RSSSF, lidas por
   `coleta/gib-1/rsssf_gib.py` (`liga_rsssf`). Em 2011/12 e 2012/13, a matriz da Wikipédia, com `casar_rsssf`. Desde
   2013/14, o ogol ("liga-gibraltina/2631", pelo `OGOL_ID` de edicoes.py), com os grupos "Grupo do título" e "Grupo
   inferior" desde 2020/21 e os autores dos gols das fichas do ogol desde 2017/18 (`baixar.py fichas`). O cadastro é o
   `coleta/comum-europa/clubes_gib.py`: o Europa é um clube só desde 1925, o Lions FC é o Lions Gibraltar, e ficam
   "Europa (Gibraltar)", "Sheffield (Gibraltar)", "St Joseph's (Gibraltar)" (24/12/2026) e "Gibraltar FC". As notas novas
   das tabelas foram para o MANUAL do
   notas_wiki.py. O importador veio do da kvx-1. O recado está no fim de `docs/coleta/pedidos-europa.md`.

   **Andorra (`and-1`), pronta em 23/12/2026 (opção B e identidade 1, aprovadas pelo Guilherme):** são as 32 edições da
   lista de campeões da RSSSF (andochamp.html), de 1994/95 a 2025/26. 1994/95 é o título amador que a FAF reconhece e
   entra só com o campeão; 1995/96 entra só com a tabela final (`montar_antigas`, como no kvx-1). Nas 30 temporadas com
   jogos, a base é a matriz da Wikipédia, fase a fase (a fase regular e os grupos do título e do rebaixamento de 2000/01
   a 2021/22). A rodada e a data vêm das rodadas da RSSSF (`rodadas_rsssf`, que lê os formatos "A 0-4 B" e "A - B 4-2" e
   as notas em várias linhas; `casar_rsssf`). Desde 2008/09, a data, a hora (convertida para a local em `hora_ogol`) e a
   rodada vêm do ogol pelo par e pelo placar (`casar_ogol`), e o placar do ogol só fica quando fecha melhor com as
   tabelas (`testar_ogol`). O mando invertido na matriz fica com o do ogol quando a RSSSF o confirma. Os jogos repetidos
   na matriz de 2025/26 saem, e os grupos de 2017/18, que o artigo não tem, vêm do ogol. Os anulados (`FORA_ANULADOS`:
   Benito 1999/2000, Pas de la Casa 2025/26) ficam fora, e a derrota para os dois de 2024/25 está em `DERROTA_DOIS`. O
   cadastro `clubes_and.py` traz os padrões com faixa de temporadas para os nomes curtos que mudam de clube. As páginas
   da RSSSF vêm em cp1252 ou UTF-8. As notas novas das tabelas foram para o MANUAL do notas_wiki.py. O importador veio
   do do mda-1. Recado no fim de `docs/coleta/pedidos-europa.md`.

   **Malta (`mlt-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 111 edições de
   1909/10 a 2025/26, os títulos da RSSSF (maltchamp.html), sem 1910/11, 1915/16 e 1940/41 a 1943/44, que não foram
   disputados. A base é a matriz da Wikipédia de cada fase, com as tabelas com `show_matches` nas fases finais. A data,
   a hora (a do ogol, convertida do horário de Brasília para o de Malta em `hora_ogol`) e a rodada vêm do ogol desde
   2008/09 e das rodadas da RSSSF de 1995/96 a 2007/08, casadas par a par (`casar`, `aplicar_externo` e
   `resolver_placares` no importador). No ogol, a liga é a `liga-maltesa/513`, e as edições vão pelo id (`OGOL_ID` em
   edicoes.py), porque a página não tem o seletor. O mando da matriz só muda quando o ogol e a RSSSF concordam com a
   outra casa; com uma fonte só contra, fica o da matriz, com a observação (`REGRA_MANDO`, PE-T2, decisão do Guilherme,
   24/12/2026). A nota da própria matriz conta como a base: em 2009/10, Valletta x Hibernians (`CORRECAO_JOGO`). As
   páginas da RSSSF usam o ano do fim (malt2025.html = 2024/25) e são lidas por `coleta/mlt-1/rsssf_mlt.py`, que cobre a
   malthist, as rodadas, a matriz de 1993/94 e as datas sem mando de 1992/93. A metade dos pontos de 1999/2000 a 2015/16
   é regulamento (`METADE`, com os pontos oficiais da última fase). Os dois turnos de 2024/25 e 2025/26 viram as fases
   "1º Turno - ..." e "2º Turno - ...", com a Final Four e a classificação agregada. O importador é novo, com funções
   copiadas do alb-1. As notas novas das tabelas foram para o MANUAL do notas_wiki.py. O recado está no fim de
   `docs/coleta/pedidos-europa.md`.

   **Estônia (`est-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 55 edições
   "Republic of Estonia" da RSSSF, de 1921 a 2026: o mata-mata de 1921 a 1928 (em 1928, só a final do Liiduklass), a
   liga de 1929 a 1939/40, a primavera de 1992, o outono-primavera de 1992/93 a 1997/98, o outono de transição de 1998 e
   a Meistriliiga desde 1999. O mata-mata vem da Wikipédia em estoniano, pelo interlink do artigo em inglês, lida por
   `coleta/est-1/wiki_et.py` (montar_mata_mata, com a classificação de copa da fin-1, D-02). De 1929 a 1998, a base é a
   matriz da Wikipédia, com o 3º placar das tabelas de resultados da RSSSF (`tabelas_resultados_rsssf`,
   `cruzamentos_rs`) e as rodadas da RSSSF em 1997/98 e 1998. 1992 sai das tabelas de resultados da RSSSF, com cada jogo
   uma vez e os jogos levados para os torneios finais (`liga_1992`). Desde 1999, a base é o ogol ("liga-estoniana");
   2020 e 2021 têm as fases separadas pelas tabelas da RSSSF (`liga_playoffs`). Os autores dos gols vêm das rodadas da
   RSSSF, em vários formatos (`autores_rs`, `_lado`). As páginas da RSSSF misturam UTF-16, UTF-8 e cp1252
   (`texto_rsssf`). O Tevalte de 1993/94 está em `DESCLASSIFICADO` e o desempate Flora 5-2 Norma em `DESEMPATE_FICHA`. O
   cadastro é `coleta/comum-europa/clubes_est.py`: os clubes do entreguerras ficam com o nome da época
   (`por_temporada`), o Levadia II e os Lelle SK estão no mapa à mão, e o Tartu Kalev, o EsDAG e o DAG estão juntos pelo
   artigo em estoniano. As notas novas das tabelas foram para o MANUAL do notas_wiki.py. O importador veio do da mda-1,
   e o mata-mata do da fin-1. O recado está no fim de `docs/coleta/pedidos-europa.md`.

   **Geórgia (`geo-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 38 edições de
   1990 a 2026 (Umaglesi Liga até 2016, Erovnuli Liga desde 2017): 1990, a primavera de transição de 1991, 1991/92 a
   2015/16, a temporada curta de 2016 e 2017 a 2026. As chaves "1991" e "1991/92", "2015/16" e "2016" não são únicas
   pelo ano. O ogol ("liga-georgiana", `OGOL_ID` em edicoes.py) só tem os jogos desde 2005/06 e não tem 2016. Antes
   disso, e em 2016, a base é a matriz da Wikipédia, com as rodadas da RSSSF (`casar_rsssf`, que agora testa também a
   fase inteira) e, de 1990 a 1995/96, com as matrizes da RSSSF (`casar_cruzada`, lidas pela coluna do cabeçalho, com
   "3-0*" e o turno único de 1991). O desempate de 2003/04 e os play-offs de 2016 vêm das fichas da Wikipédia
   (`fichas_wiki`, `ordem_playoffs`). A metade dos pontos vale de 1999/2000 a 2003/04, e o W.O. duplo conta os 3 gols
   nas tabelas (`DOIS_SEM_GOLS`, `DOIS_OGOL`). O cadastro está em `coleta/comum-europa/clubes_geo.py`, com o FC Rustavi
   à parte do Metalurgi Rustavi e o Merani Martvili, que o ogol dá com o código do Merani Tbilisi, em
   `OGOL_CLUBE_ERRADO`. O importador veio do do kaz-1. As notas novas das tabelas foram para o MANUAL do notas_wiki.py.
   O recado está no fim de `docs/coleta/pedidos-europa.md`.

   **Coleta em paralelo, 4º lote (23/12/2026):** as 6 que faltavam, do mesmo jeito dos lotes anteriores (um agente por
   liga; o agente principal juntou os arquivos comuns e refez os testes de carga e as varreduras antes do commit).

   **Irlanda do Norte (`nir-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 125
   temporadas oficiais de 1890/91 a 2025/26, sem as 11 das guerras: a Irish League da ilha inteira até 1920/21 (os
   clubes de Dublin com o país IRL e as chaves do clubes_irl.py) e depois a liga da Irlanda do Norte. O ogol
   ("liga-norte-irlandesa/264", sem o seletor de edições: os ids estão em OGOL_ID, no edicoes.py) tem os jogos desde
   2003/04. Antes, a base é a matriz da Wikipédia, com as rodadas e as datas da RSSSF desde 1995/96 (`casar_rsssf`); o
   leitor `rodadas_rsssf` também pega os autores dos gols da página de 2004/05 (`autores_rsssf`). O split (desde 2008/09
   e em 2002/03) fica em `liga_split` e `conferir_split`, com as fases "Fase regular", "Grupo do título" e "Grupo de
   rebaixamento". Os desempates pelo título vêm das fichas da Wikipédia (`desempates_wiki`), conferidos com a nilhist.
   As páginas de dois dígitos da RSSSF (nil91 a nil99) são dos anos 1990, nunca dos 1890 (`arq_pagina`). O importador
   veio do irl-1. As notas novas das tabelas foram para o MANUAL do notas_wiki.py. O recado está no fim de
   `docs/coleta/pedidos-europa.md`.

   **Luxemburgo (`lux-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são os 111
   títulos da RSSSF, de 1909/10 a 2025/26. Ficam fora 1912/13 e 1940/41 a 1943/44, a 2019/20 abandonada, as barragens
   com a 2ª divisão e 2026/27. De 1910/11 a 1998/99, a base é a matriz da RSSSF (luxhist.html), lida por
   `coleta/lux-1/rsssf_lux.py`: o clube da coluna vem da linha que tem o "***", e os W.O. estão em `AWD`, `DERROTA_DOIS`
   e `ANULADOS`. Ela é conferida com a matriz da Wikipédia, a 2ª fonte do placar. As rodadas das páginas da RSSSF
   (lux1910 a lux1916 e desde lux97) dão a data e a rodada. A 1909/10 tem os jogos conhecidos da lux1910.html
   (`jogos_1910`, `NOMES_1910`, `WO_1910`; PE-31, decisão do Guilherme, 24/12/2026), e a classificação fica pela tabela.
   De 1999/2000 a 2025/26, a base é a matriz da Wikipédia, com as rodadas da RSSSF e o ogol desde 2006/07
   ("liga-luxemburguesa", pelos ids em `OGOL_ID`). O importador veio do mlt-1: `casar`, `aplicar_externo` e
   `resolver_placares`. Ele ganhou a matriz da RSSSF como base (`blocos_rsssf`, com `TROCA_MATRIZ` e `ROTULOS_MATRIZ`),
   a metade dos pontos sem arredondar de 1987/88 a 1993/94 (`METADE`; o meio ponto fica vazio, com o valor na
   observação) e os grupos de rebaixamento com a 2ª divisão (`GRUPO_COM_2A`; fora do pacote, como as barragens, desde
   24/12/2026). Tem também os desempates em `DESEMPATES`, o mata-mata de 1914/15 e de 1944/45 (`JOGOS_1915`,
   `JOGOS_1945`, D-02) e o campeão pela federação de 1924/25. O cadastro está em `coleta/comum-europa/clubes_lux.py`,
   com a exceção aprovada: o Alliance e o US Dudelange, e o Chiers e o Racing Rodange, ficam separados pelo nome. Os
   redirecionamentos estão em `data/coleta/lux-1/wikipedia/_redirecionamentos.json`. Não houve notas novas das tabelas
   para o MANUAL do notas_wiki.py. O recado está no fim de `docs/coleta/pedidos-europa.md`.

   **Montenegro (`mne-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 20
   temporadas de 2006/07 a 2025/26 (os títulos "since independence" da RSSSF, montegchamp.html), todas pelo ogol
   ("liga-montenegrina"; as edições estão por id em `OGOL_ID`, no edicoes.py). Os jogos são conferidos com a matriz da
   Wikipédia (trava do isr-1) e com as rodadas da RSSSF em 18 temporadas; em 2011/12 e 2025/26 a RSSSF só tem a tabela.
   O importador veio do mkd-1, com estas novidades: `wo_rsssf`, que marca os W.O. das rodadas da RSSSF no jogo do ogol
   do mesmo par e da mesma rodada; o voto da RSSSF na troca pela matriz, contado só para o jogo da mesma rodada (liga de
   três turnos); o leitor da RSSSF, que agora pula o jogo "n/p", junta a nota quebrada em duas linhas e lê os autores no
   formato "0:1 Nome (7.)" da 1ª rodada de 2007/08; a data da RSSSF para o clube com 2 jogos no mesmo dia no ogol
   (copiada do kvx-1); e `FASES_BARRAGEM` ("POff"/"POut"), que tira as barragens. 2019/20 está em `INTERROMPIDA`, com o
   campeão declarado e a queda pela RSSSF (`QUEDA_NA_INTERROMPIDA`). No cadastro `clubes_mne.py`, a cidade entre
   parênteses da RSSSF sai na busca, e o "Mladost" sozinho muda de clube pela temporada; as chaves dos clubes
   montenegrinos são as do clubes_srb.py. As notas novas das tabelas foram para o MANUAL do notas_wiki.py. O recado está
   no fim de `docs/coleta/pedidos-europa.md`.

   **País de Gales (`wal-1`), pronto em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 34
   edições de 1992/93 a 2025/26, os títulos "League of Wales" da RSSSF (walchamp.html), com os nomes League of Wales,
   Welsh Premier League e Cymru Premier; os artigos da Wikipédia mudam de título com o nome da liga (`wiki_titulo` em
   edicoes.py). A base é a matriz da Wikipédia. A data, a hora (a de Brasília passada para a hora local) e a rodada vêm
   do ogol (a `liga-pais-de-gales/248`, edições pelo id em `OGOL_ID`, usadas só em 1993/94 e desde 1999/00) e das
   rodadas da RSSSF, casadas par a par com as funções do mlt-1. As páginas da RSSSF usam o ano do fim (wal2025.html =
   2024/25) e são lidas por `coleta/wal-1/rsssf_wal.py`, que também cobre os jogos por data de 1995/96 e a matriz de
   1997/98. Os autores dos gols vêm da RSSSF e da ESPN ("wal.1", de 2010/11 a 2024/25). O mando da matriz só muda quando
   o ogol e a RSSSF concordam entre si. Desde 2010/11 há a fase regular e o split, com os pontos acumulados; 2019/20
   está como INTERROMPIDA, pela média de pontos por jogo. O cadastro `clubes_wal.py` junta o TNS num clube só e separa o
   Inter Cardiff (1990-2000) do Cardiff Met. As notas novas das tabelas foram para o MANUAL do notas_wiki.py. O recado
   está no fim de `docs/coleta/pedidos-europa.md`.

   **San Marino (`smr-1`), pronta em 23/12/2026 (opção A e identidade 1, aprovadas pelo Guilherme):** são as 41
   temporadas de 1985/86 a 2025/26, os títulos da lista de campeões da RSSSF, cada uma com as fases que decidem o
   título: a liga (1985/86 e desde 2022/23); a Serie A1 e o play-off (1986/87 a 1995/96, com os clubes da A2 que o
   jogaram); os dois grupos, com os jogos entre eles, e o play-off em eliminação dupla (1996/97 a 2017/18); as três
   fases (2018/19 e 2019/20, esta interrompida); e a liga e o play-off (2020/21 e 2021/22). As páginas da RSSSF
   (tabless/sanmYY.html e sanmYYYY.html, com formatos que mudam com o autor) são lidas por `coleta/smr-1/rsssf_smr.py`.
   A base de cada fase de liga é a fonte completa que fecha melhor com as tabelas (`jogos_liga`), quase sempre a RSSSF.
   O play-off vem da RSSSF (`jogos_playoff`), com a data, o estádio e o árbitro das fichas da Wikipédia e a hora do
   ogol, passada para a hora local ("liga-sao-marino", só em 2008/09, 2012/13 e desde 2018/19). O cadastro
   `clubes_smr.py` tem a exceção do Juvenes e do Dogana, separados até a fusão de 2000, e o San Marino Academy U-22 com
   chave própria; "Aurora" e "Cosmos" ganham "(San Marino)" na exibição. As notas novas das tabelas foram para o MANUAL
   do notas_wiki.py. O importador foi escrito do zero, com as regras do and-1 e do est-1. O recado está no fim de
   `docs/coleta/pedidos-europa.md`. De 2022/23 a 2025/26, o vice é o 2º da liga, e o vencedor do play-off do 2º lugar
   fica na observação da edição (`PLAYOFF_2O_LUGAR`, PE-44, decisão do Guilherme, 24/12/2026).

   **URSS (`urs-1`), pronta em 23/12/2026 (escopo A e identidade 1, aprovados pelo Guilherme):** são as 54 edições da
   lista de campeões da RSSSF ("National First Division"), de 1936 a 1991, com duas edições em 1936 e em 1976 ("1936
   primavera", "1936 outono", "1976 primavera", "1976 outono", chaves de texto como no yug-1). A competição tem o país
   URS e os clubes ficam com o país de hoje, nos 13 países, reaproveitando as chaves dos cadastros das ex-repúblicas e
   as do agente da Ásia ("Pakhtakor", "Pamir Dushanbe"). A base é a RSSSF jogo a jogo, lida por
   `coleta/urs-1/rsssf_urs.py`: ela pega só a seção "(First Level)", e as páginas vêm em cp1252 até 1977 e em UTF-16
   desde 1978. A RSSSF é conferida com a matriz e a tabela da Wikipédia em `conferir_matriz`, com a trava do isr-1, o
   mando invertido, o mando repetido da RSSSF e o "–:+" da matriz. O ogol entra como 3ª fonte de 1970 a 1991 em
   `casar_ogol` e `relatar_ogol`, com a hora (a hora local que ele guarda no relógio de Madri ou de Lisboa, passada de
   volta de Brasília: `relogio_ogol`, `hora_ogol`) e o código do jogo. Os nomes curtos das rodadas ("Dinamo K", "SKA
   R/D", "Kr Sovetov Kb") são resolvidos entre os clubes da fase pela classe `Nomes`. As regras próprias estão no
   importador: os "Awarded" da RSSSF viram W.O. sem gols quando as tabelas os contam assim (`resolver_dados`); a 2ª fase
   de 1960, 1961, 1962 e 1969 leva os jogos da 1ª pela regra que reproduz o número de jogos das tabelas (`levar`); e há
   os desistentes com os jogos anulados (`RETIRADOS`), os pênaltis de 1973 e o limite de empates de 1978 a 1988 em
   `ajuste_pontos`. Os redirecionamentos dos links estão em `data/coleta/urs-1/wikipedia/_redirecionamentos.json` e o
   cadastro em `coleta/comum-europa/clubes_urs.py`, com `POR_TEMPORADA` para os dois Zenit de 1938. As notas novas das
   tabelas foram para o MANUAL do notas_wiki.py. O importador veio do do yug-1. O recado está no fim de
   `docs/coleta/pedidos-europa.md`.

   **A 1ª divisão da Europa está completa** (23/12/2026): todas as federações da tabela acima que têm liga própria (o
   Liechtenstein não tem) e as competições à parte da Tchecoslováquia, da Alemanha Oriental, da Iugoslávia e da URSS. A
   próxima fase do plano de coleta (docs/coleta/plano-de-coleta.md) só começa com a ordem do Guilherme.

   **Pendências (24/12/2026):** o levantamento de tudo o que ficou aberto na Europa está em
   `docs/coleta/pendencias-europa.md` (erros consertados, regras sem padrão PE-T1 a PE-T5, decisões PE-01 a PE-51,
   achados da revisão, fontes para depois e o que é do agente 1). Ordem combinada: etapa 1 (erros sem decisão, feita em
   24/12), 2 (achados da revisão), 3 (decisões, num documento só), 4 (fontes) e 5 (agente 1 e 1ª revisão). A fase 2
   (copas) só com a ordem do Guilherme. Etapa 2 feita em 24/12/2026: dos 48 achados da revisão, 41 corrigidos, 2 não são
   erro, 2 esperam decisão (PE-52, PE-53) e 3 ficaram para depois; as decisões aprovadas (PE-T2 a PE-T5, PE-09, PE-24,
   PE-29, PE-31, PE-44) também estão aplicadas. Falta a PE-T1 (hora local), que refaz todas as ligas junto com as
   mudanças comuns da seção 4b. Fontes novas da etapa 2: transfermarkt (swe-1, cro-1, ger-1), hnl.hr e HNS (cro-1),
   jornais do letempsarchives.ch (fra-1, sui-1) e Wikipédias sueca, croata, dinamarquesa, francesa e holandesa.

   **Ajustes de 25/12/2026 (ordem do Guilherme e recado da revisão):** campeonato novo parado; só ajustes e consertos da
   revisão, com prova e fechando com a fonte de referência; o que muda campeão, vice ou títulos volta ao Guilherme
   antes. **Congeladas, sem commit:** urs-1, rus-1, ukr-1, blr-1, kaz-1, geo-1, arm-1, aze-1, mda-1 (esperam a 1ª
   revisão). Liga sem a 1ª revisão só vai para ela depois dos ajustes. Regra D-228: jogo com intervalo de datas na
   página fica sem data, com a nota "data entre ... (a página dá só o intervalo)". O que foi feito, as decisões novas
   (PE-58 a PE-64) e as ligas prontas para a 1ª revisão estão na seção 3b de `docs/coleta/pendencias-europa.md`; o
   recado, no fim de `docs/coleta/pedidos-europa.md`.

   **Parecer da revisão de 26/12/2026 (1ª revisão das 9 da ex-URSS, D-230 a D-247):** feito primeiro o código comum (seção
   "Código comum de 26/12/2026", abaixo), depois os altos e as decisões das 9 e os itens comuns em todas as 58 ligas. A
   D-245 revê a PE-58: o dia de uma fonte independente dentro do intervalo fica, com a nota "data entre ... (a página dá
   só o intervalo; dia do ogol)" (cze-1 428, svn-1 328, alb-1 72, den-1 60, bih-1 20). A D-230 é a regra da Europa:
   clube refundado é outro clube, com chave nova (ex.: "Rotor Volgograd (2016)", "Karpaty Lviv (2020)"); a exceção é a
   D-235 (Pyunik). O que foi feito, os ids e o que espera o Guilherme estão na seção 3c de
   `docs/coleta/pendencias-europa.md`; o recado, no fim de `docs/coleta/pedidos-europa.md`.

   **Correções do plano (seção 3 e regras da seção 2.2), feitas em 25/11/2026:**
   - colunas `pontos_empate` e `pontos_derrota` preenchidas no 3-2-1 da Grécia (até 1972/73 e na era antiga) e da Turquia
     antiga;
   - Turquia antiga: as 27 edições não reconhecidas (Şampiyonası, Millî Küme) com vencedor e vice e `oficial` = "não";
   - derrota para os dois com gols vazios: Francês 1992/93 (VA x OM), Português 1986/87 (Braga x Benfica) e Grego (greve
     de 1986/87; Niki Volos x OFI, 2014/15). O placar de campo fica na observação;
   - título dividido: Escocês 1890/91, com Rangers em `co_campeao` e sem vice;
   - o `pacote.py` grava as colunas novas (`pontos_empate`, `pontos_derrota`, `co_campeao`, `oficial`) e a regra da
     derrota para os dois (`_derrota_dois` na partida).

   Em 24/11 também ficaram prontos `bel-1`, `tur-1` (com a era antiga), IT-017 e `gdr-1` (D-05b), e a rodada de
   fechamento zerou as pendências. As eras antigas da Holanda (1888/89–1955/56) e da
   Alemanha (1902/03–1962/63) estão prontas (22/11), cada uma no `antigo.py` do seu slug (leitura da RSSSF em
   `rsssf_antigo.py`), chamado pelo `importar.py` antes do cadastro de clubes. O que ficou de fora está nas pendências de
   cada liga (`documentacao/ned-1.md` e `documentacao/ger-1.md`).
3. **Ficar de olho em `docs/coleta/pedidos-europa.md`:** respostas do agente 1 e pedidos novos da revisão.

## 4. Como fazer uma liga nova

Copie a liga mais parecida e adapte:

- **com engsoccerdata como base:** `fra-1` (base engsoccerdata + `reparar` pelo ogol onde a base falha) ou `ita-1`;
- **sem engsoccerdata nos anos antigos:** `por-1`, mais simples, com base no ogol e o clube casado pelo código do ogol.

Arquivos de cada liga, em `coleta/<slug>/`:

| Arquivo | O que faz |
|---|---|
| `edicoes.py` | `TEMPORADAS`, `temporada(a)` ("1992/93"), `nome_oficial(a)`, `wiki_titulo(a)`, `rsssf_url(a)` |
| `baixar.py` | uma função por fonte, que grava em `data/coleta/<slug>/<fonte>/`; rodar `python coleta/<slug>/baixar.py ogol esd fd rsssf wiki espn` (`ogol=1934-1960` baixa só uma faixa; dá para rodar várias faixas em paralelo) |
| `rsssf_<pais>.py` | leitor das páginas da RSSSF daquele país, quando o formato é próprio |
| `importar.py` | monta o pacote em `data/coleta/<slug>/pacote/` e o relatório `docs/coleta/<slug>.md` |

Código comum em `coleta/comum-europa/`:

| Arquivo | O que faz |
|---|---|
| `baixar.py` | `pegar(url, destino)`: download educado, com cache e espera |
| `ogol.py` | `edicoes(slug_da_competicao, cache)` e `calendario(id, ano, cache)`; valida o link canônico porque o ogol às vezes devolve a página de outra competição |
| `espn.py` | `dias(liga, [datas], cache)`: placar diário da ESPN (hora, estádio, público, gols e cartões com minuto) |
| `wikipedia.py`, `wiki_tabela.py` | wikitexto pela API e leitor do módulo "Sports table" (ordem oficial, ajuste de pontos, marcas de resultado) |
| `pacote.py` | `gravar(pasta, competicao, tabelas)` no formato do guia geral; extras `arbitro` e `estatisticas.csv` |
| `clubes_<pais>.py` | cadastro dos clubes do país (nome de exibição, cidade, país), `ALIASES`, `POR_ANO` (nomes que dependem da época) e, no Português, `OGOL` (código do ogol -> clube) |
| `testar_carga.py` | teste de carga numa cópia do banco |

Códigos das competições no ogol: `premier-league` (Inglaterra, desde 1888), `campeonato-espanhol`, `campeonato-italiano`,
`bundesliga`, `campeonato-frances`, `campeonato-portugues`, `campeonato-holandes` (desde 1888/89), `liga-escocesa` (desde 1890/91). Para achar um novo, teste
`ogol.edicoes("<slug>", cache)` com nomes prováveis e fique com o que lista todas as temporadas.

Passos de uma liga:

1. Ver as fontes:
   - engsoccerdata em `data/cache/engsoccerdata-europa/`;
   - football-data;
   - ESPN: testar a URL do placar num dia de jogo para ver desde quando cobre;
   - ogol;
   - RSSSF: lista de campeões, artilheiros e páginas por temporada;
   - Wikipédia en: título da temporada, com redirecionamento.
2. Escrever `edicoes.py` e `baixar.py` e baixar tudo, com os logs no scratchpad.
3. Escrever `clubes_<pais>.py` e garantir que todo nome de toda fonte resolve. Confira a unicidade dos nomes (seção 1).
4. Comparar a base com a outra fonte jogo a jogo (matriz da RSSSF, ogol) antes de escrever o importador. Assim aparecem
   cedo as temporadas quebradas e as colunas trocadas.
5. `importar.py`:
   - cada tabela publicada (RSSSF, Wikipédia) é comparada com a tabela calculada dos jogos;
   - toda divergência vira correção com motivo ou explicação em `EXPLICACOES`;
   - o critério de desempate é testado por temporada;
   - rebaixado = quem não está na temporada seguinte, com as exceções explicadas.
6. Testar a carga e escrever o recado em `pedidos-europa.md`.
7. Pôr a liga em `LIGAS` e `PENDENCIAS` no `documentar.py`, rodá-lo e atualizar este arquivo.
8. Pedir o ok do commit. A documentação vai no mesmo commit da liga.

## 4a. Código comum de 26/12/2026

Novos em `coleta/comum-europa/` (o detalhe e os exemplos estão na docstring de cada um):
- `ordem.py`: a trava "pontos fora de ordem" (`fora_de_ordem`), a ordem oficial pela dupla de fontes que concorda
  (`ordem_oficial(en, rsssf, ru)`) e a D-247 (`chave_d247`, `ordenar_d247`: pontos por jogo, saldo por jogo, gols pró
  por jogo). Exceções legítimas no `importar.py` da liga, num dicionário LITERAL `EXCECOES_ORDEM` (lido com ast):
  `{("2006", "Clube de cima", "Clube de baixo"): "motivo", ("*", 6): "split depois do 6º", ("2010/11",
  "fase:Play-off europeu"): "..."}`;
- `fora_de_campo.py`: W.O., derrota para os dois e anulado pela nota da matriz ou da RSSSF (`ler`) e pela célula
  (`celula`: "[[Walkover|0–3]]", "+:–", "-:-"), com a observação padrão (`observacao`). Use em todo caminho em que um
  jogo leva nota;
- `intervalos.py`: D-228, D-245 e D-246 (`ler` o colchete, `decidir` a data e a nota, `nota_d228/245/246`). Padronize por
  ele as cópias locais (svn, bih, kvx, alb, and, smr, srb, swe, hun, cro, cze, wal, nir, fro);
- `epocas.py`: nomes de época (D-03) pelos nomes de cada temporada (`epocas`, `nomes_fonte`); confira a lista e tire os
  falsos com `ignorar`;
- `artilheiros_rsssf.py`: leitor das listas de artilheiros da RSSSF (parênteses, 2 espaços, a coluna do clube);
- `wiki_ru.py`: tabela, matriz e "Изменения" da Wikipédia ru, a 3ª fonte da ex-URSS (nunca sozinha).

Ampliados: `rebaixados.py` (`notas_rsssf`, `mudancas_wiki`, `situacao_queda`: só a zona é queda, D-18), `datas.py`
(`data_por_fontes`: 2 fontes contra o ogol; `corrigir_par`: troca o mando antes do placar), `transfermarkt.py`
(`votar_nomes`, `casar`) e `testar_carga.py` (roda a trava: AVISO; com `--estrito`, ERRO). As 9 da ex-URSS e as ligas
consertadas em 26/12 fecham com `--estrito`; ainda dão AVISO alb-1 (13 casos sem 3ª fonte, decisão do Guilherme).

## 5. Teste de carga

```
python coleta/comum-europa/testar_carga.py <slug> <pasta temporária (o scratchpad)>
```

Deve terminar com `<slug>: N edições, N jogos, N clubes novos -> OK`.

## 6. Armadilhas já encontradas (vale para as próximas ligas)

**ogol**
- Às vezes devolve a página de outra competição: `pagina_valida` confere o link canônico e baixa de novo.
- Junta clubes diferentes no mesmo código (CD Málaga e Málaga CF). Por isso o voto por código é por temporada (`Mapa`, com
  `get(cod, ano)`).
- "DA" (decisão administrativa) e "IC" vêm sem placar. A ficha do jogo
  (`https://www.ogol.com.br/jogo/<data>-<clubes>/<id>`) traz o motivo e o placar do intervalo ("Int: 1-1"); guarde-a em
  `data/cache/ogol-<slug>/jogo_<id>.html`.
- Anos 1930: datas provisórias (01/07 ou 01/08, com dezenas de jogos no mesmo dia). Ficam vazias.

**engsoccerdata**
- França anos 1930: clubes trocados. Itália 1946–48: temporada quebrada.
- Faltam temporadas inteiras: França 1937/38 e 1994/95; Portugal tudo antes de 1994/95; tudo a partir de 2025/26.

**RSSSF**
- As matrizes têm erros de forma: linhas com o número trocado (Portugal 1977/78) e colunas trocadas (Portugal 1990/91,
  colunas 13 e 14). Confira a matriz contra o ogol antes de confiar nela.
- Às vezes erra pontos ou V-E-D de um clube. Ponto a mais na tabela da RSSSF é erro de digitação, não punição.

**Wikipédia**
- **Tabela:**
  - erra gols de um clube aqui e ali;
  - punições: às vezes põe só como nota (Porto 2007/08: a Wikipédia de hoje não desconta os 6 pontos do Apito Final);
  - França 1973–76: põe o bônus ofensivo no `adjust_points`.
- **Marcas:** a de play-off (`RPO`, "Qualification for the relegation play-offs") não é rebaixamento.
- **Temporadas recentes:** a tabela fica num modelo à parte ("{{2024–25 Ligue 1 table}}"); o `baixar.py` guarda como
  "<título> (tabela).wiki".

**ogol, mais armadilhas (Holanda):**
- A mesma edição traz play-offs (vaga europeia, nacompetitie): fique só com os jogos de rodada ("R12").
- Em temporada cancelada traz jogos adiados ("ADI") e anulados ("ANU"), sem placar: descarte.
- Às vezes põe o antecessor de um clube formado por fusão na ficha do sucessor (Rapid JC no Roda JC, Alkmaar '54 no AZ):
  o `OGOL` do cadastro aceita uma faixa de anos por código (`clubes_ned.py`).

**Escócia, o que serve para outras ligas:**
- **Par que se repete:** o mesmo par joga 2, 3 ou 4 vezes por temporada. As outras fontes são casadas pelo par e pela data
  mais próxima (`casar` em `coleta/sco-1/importar.py`); se só sobra um jogo do par, aceita a data diferente (jogo adiado).
- **Mando invertido no ogol:** quando outra fonte traz o par ao contrário na mesma data e com o mesmo placar, o mando é
  corrigido (`inverter`).
- **Matriz de resultados da Wikipédia** (`wiki_tabela.resultados`): conferência jogo a jogo. Um placar do ogol só é trocado
  pelo da matriz quando as tabelas publicadas fecham melhor com ele (um por um e, se preciso, em combinação de até 4).
- **Divisão em dois grupos depois da 33ª rodada** (2000/01+): na classificação rodada a rodada, o grupo de cima fica nas 6
  primeiras posições; o desempate é testado dentro de cada grupo.
- **RSSSF com erros de leitura óptica** ("l8", "lo", "Z,"): normalizados no leitor (`rsssf_sco.texto`).
- **Velocidade do ogol:** com várias frentes em faixas sem sobreposição, de ~5 para ~50 páginas por minuto (recado ao
  agente do Brasil).

**Bélgica, o que serve para outras ligas:**
- **ogol só desde 1960/61:** antes, a base é a matriz da Wikipédia (sem data). A soma dos jogos nem sempre fecha com a
  tabela da RSSSF: a classificação final fica com os números publicados, com observação (`numeros_pub` no importador).
- **Nomes do ogol não confiáveis:** o clube vai pelo código do ogol, identificado pelos números da campanha iguais aos da
  RSSSF e da Wikipédia (`clubes_bel.OGOL`).
- **Play-offs (2009/10+):** a fase regular é o primeiro jogo de cada par entre os clubes da maior tabela da Wikipédia; o
  resto vai para a tabela de play-off que contém os dois clubes. A tabela do título é a que tem o 1º da fase regular, a de
  rebaixamento a que tem o último, as outras são do europeu (o título da seção na Wikipédia às vezes vem vazio). Os pontos
  de partida (metade da fase regular) vêm do ajuste da tabela.
- **Matriz dentro da tabela:** os jogos dos play-offs ficam em "Sports table" com `match_XXX_YYY`; o importador troca o
  nome do módulo e lê com `wiki_tabela.resultados`. Nota de rodapé dentro da célula (`{{efn|...3–1...}}`) vira placar
  falso: tire antes (`sem_notas`).
- **Código da matriz:** use primeiro o nome da tabela do mesmo artigo (a matriz mostra "Mechelen" para o Racing Mechelen).
- **Modelos transcluídos:** a tabela pode estar em `{{... play-offs table}}`; o `baixar.py wiki` baixa todos.
- **Clube excluído no meio da temporada** (Lommel 2002/03, Mouscron 2009/10): jogos anulados fora do pacote, clube no fim,
  zerado (`EXCLUIDOS`).
- **ESPN 2016/17-2017/18:** gols repetidos, às vezes com 1 minuto de diferença; o importador tira os repetidos.

**Itália antes da Serie A (IT-017), o que serve para outras eras antigas:**
- **Wikipédia em italiano:** cada artigo de temporada tem, por grupo, "Classifica finale" (com o modelo `{{Calcio X}}`,
  que identifica o clube sem ambiguidade), "Calendario" (rodadas com ida e volta e data) e/ou "Tabellone" (matriz). Leitor
  em `coleta/ita-1/wiki_antigo.py`.
- **Identidade pelo modelo `{{Calcio X}}`:** a Wikipédia it separa as entidades ("Hellas (1907-1918)", "Piemonte
  (1910-1915)"); mapa modelo → chave em `clubes_ita.MODELOS_IT`.
- **Nome curto do calendário:** casado com os clubes do mesmo grupo (exato, prefixo, contido, palavras); apelidos de época
  (`APELIDOS`, `APELIDOS_SECAO` em `antigo.py`).
- **Armadilhas do wikitexto:** linha que começa com "||" (célula vazia) e `<ref>` de várias linhas quebram a leitura
  (`notas_em_marcas`); números de ano dentro da célula da classificação; `\b` vira backspace no heredoc do bash (use o
  editor ou `chr(92)`).
- **Dois campeonatos na mesma temporada** (1921/22): temporadas "1921/22 (FIGC)" e "1921/22 (CCI)", ocorrências pela
  temporada em texto.

**Alemanha Oriental (`gdr-1`), o que serve para outras ligas:**
- **RSSSF por temporada** (`tablesd/ddrYY.html`): rodada, data e placar; a primeira seção é a Oberliga, depois vêm a
  DDR-Liga e a copa (o leitor `coleta/gdr-1/rsssf_gdr.py` para na tabela final). Jogo dado fora de campo como "X:0"
  (vitória para o lado do X, gols 0:0); nome do visitante colado no placar ("2:1Hallescher FC Chemie").
- **Identidade:** cadastro próprio (`clubes_gdr.py`) com mapeamento explícito de cada grafia; os clubes que também
  jogaram a Bundesliga usam a chave do `clubes_ger.py` (a busca aproximada do alemão erra aqui: "Vorwärts Berlin" cairia
  no Vorwärts 1890).

**Turquia, o que serve para outras ligas:**
- **Era antiga (antes de 1959):** três competições no mesmo slug, com rótulos "1940 (Millî Küme)", "1940 (Şampiyonası)",
  "1956/57 (Federasyon Kupası)". Só as reconhecidas pela federação têm `campeao` (regra D-09); o sistema de pontos muda
  por edição (3-2-1 ou 2-1-0, `PONTOS_2_1_0` em `coleta/tur-1/antigo.py`). O alvo do link da Wikipédia resolve os nomes
  forçados dos anos 1930 (Alsancak = Altay, Ateşspor = İzmirspor).
- **Escopo pela federação:** a liga nacional começa em 1959; os campeonatos anteriores ficam de fora (ver as pendências da
  liga). A temporada de 1959 (fevereiro a junho) tem a chave 1958 e o rótulo "1959" (`edicoes.temporada`); o
  `documentar.py` agora usa o `temporada()` de cada importador.
- **Nomes do ogol não confiáveis nas temporadas antigas:** de novo, código do ogol identificado pelos números da campanha;
  o ogol às vezes troca os códigos de dois clubes numa temporada (`OGOL_POR_ANO` em `clubes_tur.py`).
- **Troca de nomes (Kayserispor x Kayseri Erciyesspor, 2004):** segue a Wikipédia (linhagem legal).
- **Jogos dados pela federação com placar no ogol** (acidente do Samsunspor em 1989, Ankaraspor em 2009/10): marcados
  `awd` pela data (`DADOS_FORA`).
- **Correções pelo id do jogo no ogol** (`CORRECOES`), com mando: o ogol inverte mandos às vezes.
- **Analisador de placares:** testar, temporada a temporada, trocar o placar do ogol pelo das outras fontes e ver quais
  trocas fecham as tabelas (feito no scratchpad; vale virar ferramenta comum).
- **Matriz mal fechada na Wikipédia:** um bloco que não fecha engole o seguinte; leia os parâmetros de nível de cima, como o
  `wiki_tabela.resultados` (`matriz_wiki` do Turco).
- **RSSSF em UTF-16** (lista de artilheiros turca): `rsssf_tur.texto` detecta pelo BOM.

**Wikipédia, rebaixados:** a caixa de resumo do artigo ("| relegated = ...") traz a lista oficial e explica fusões e
falências. É melhor que as cores da tabela; o Holandês confere com ela. A punição às vezes vem em `startpoints_X`, e não
em `adjust_points_X` (o leitor comum lê os dois).

**football-data:** a hora é a do Reino Unido; converta para a local (o Santa Clara joga nos Açores).

**ogol, hora:** vem no horário de Brasília só onde o ogol tem a hora de verdade. O 00:00 é hora desconhecida, às vezes
já convertido (20:00 a 22:00 de Brasília, ou 23:00 local na noite em que acaba o horário de verão). Nas temporadas
antigas, o ogol pode trazer a hora local sem converter (Portugal 1935-1954, França 1946-1951) ou 1 hora a mais (França
1997/98 e 1998/99). Confira cada temporada com outra fonte (ESPN, transfermarkt) antes de usar.

**ESPN:**
- Cobertura começa em anos diferentes: 2001/02 na maioria; 2006/07 em Portugal.
- Repete eventos.
- Os gols só entram quando a soma bate com o placar.

**Desempate:** varia por país e por época. Já existem os critérios "confronto", "confronto_geral" e "confronto_fora"
(confronto direto aplicado de novo entre os que seguem empatados, com gols fora de casa; Portugal), "saldo" e "media"
(goal average). O teste por temporada escolhe o que reproduz a ordem oficial.

**Rodada:**
- A liga inglesa não tinha rodadas fixas antes de 1992/93: a rodada fica vazia (decisão do Guilherme, EN-007).
- Na Alemanha, a fase "C" do ogol tem a rodada inferida pela data.

**Eras antigas (fase final entre campeões regionais):**
- A RSSSF repete o título da seção no índice do topo da página ("Deutsche Meisterschaft", "Championship Playoff"): leia a
  partir da segunda ocorrência.
- Nas páginas alemãs, a seção da fase final acaba em duas linhas em branco; depois vêm as ligas regionais, com jogos no
  mesmo formato (não deixe o leitor continuar).
- Nota entre colchetes que continua nas linhas de baixo, à direita de outros jogos ("[Königsberg disqualified for
  fielding / ineligible goal keeper..."): o nome do visitante acaba em dois espaços; o resto é nota.
- O minuto do gol na duithist4763 vem com apóstrofo cp1252 ("17\x92").
- Clube que existe até hoje fica com o nome atual (SpVgg Fürth = Greuther Fürth, 1. SV Jena = Carl Zeiss Jena); clube
  extinto, com o nome e a cidade da época. "FSV Frankfurt" caía no Eintracht pela busca reduzida: cadastre o nome exato.
- Data: onde a Wikipédia tem a ficha da partida (football box), vale a data dela. A RSSSF erra em casos conferidos (final
  de 1941 em 22/06; Kaiserslautern com dois jogos em 03/07/1949).
- Classificação de mata-mata: campeão oficial em 1º, vice em 2º, depois a fase alcançada; na mesma fase, a posição no
  grupo e a campanha.


**Grécia, o que serve para outras ligas:**
- **Ogol só com o campeão nas temporadas antigas:** a edição existe no ogol desde 1927/28, mas os jogos só desde 1993/94.
  Testar a página de calendário de alguns anos antes de planejar a base.
- **Matriz da RSSSF x matriz da Wikipédia:** quando discordam, fica o placar que deixa os clubes mais perto das duas
  tabelas publicadas. A troca é testada jogo a jogo e em pares (placares trocados entre duas células), e, na era antiga,
  também com a matriz inteira; fica o caminho que fecha melhor (`importar.py` e `antigo.py` do `gre-1`). Cada troca fica
  anotada no jogo.
- **Células com nota na matriz da RSSSF** ("(1)", "(*)", "{1}"): o placar vem da nota, à mão (`NOTAS_MATRIZ`); "*" ou "x"
  no placar é W.O. A greve de 1986/87 tem "derrota para os dois" (0-0 `awd`).
- **Desempates que só estão nas notas da tabela da Wikipédia** ("7th place play-off: PAOK–Aris 0–0"): entram na fase
  "Desempate", sem data. Deduplicar só contra os outros desempates; a fase regular pode ter o mesmo par e o mesmo placar.
- **Sistemas de pontos que mudam:** 3-2-1 até 1972/73, 2-1-0 até 1991/92, 3-1-0 depois. Na era antiga, o sistema sai da
  tabela da RSSSF. A punição sai da tabela da Wikipédia quando ela fecha com os jogos; a diferença de pontos da RSSSF que a
  Wikipédia contradiz é erro da RSSSF.
- **"ANU" no ogol pode ter valido** (Niki Volos e OFI, 2014/15): tratar como "DA" e buscar o placar oficial.
- **Fusão no meio da história** (Chalkidona em 2004/05, que o ogol põe no Atromitos): seguir a tabela da Wikipédia
  (`OGOL_POR_ANO`).
- **Campeões do Chipre na liga grega (1967/68-1973/74):** país CYP; não contam como rebaixados.
- **`\b` em heredoc vira backspace (chr 8):** caiu de novo. Para código com regex, usar Write/Edit; conferir com
  `chr(8) in texto`.

**Tchéquia, o que serve para outras ligas:**
- **Sem ESPN nem football-data:** confira cedo se a liga existe nessas fontes (a ESPN não tem a `cze.1`).
- **Páginas de temporada da RSSSF com os autores dos gols** (Tchéquia, 1998/99 a 2011/12): "[P.Horvath 45pen, T.Janotka
  80og; P.Sultes 64]", com o mandante antes do ";". Lidas por `rsssf_cze.autores()` e casadas com o jogo do ogol pelo
  par e pelo placar; só entram quando a conta fecha. Vale olhar nas páginas de outros países.
- **Nome de 2 dígitos da RSSSF só até 2008/09:** "tsje22.html" é a Tchecoslováquia de 1922, não 2021/22.
- **Conflito de módulos entre pastas:** ao reaproveitar leitores de outro slug (`wiki_gre`, `rsssf_gre`), pôr a pasta no
  fim do `sys.path` (`append`); com `insert(0, ...)` o `edicoes.py` do outro slug passa na frente.
- **Pontos de 1993/94:** ainda 2 por vitória (a tabela da RSSSF mostra); a Wikipédia calcula com 3.
- **Nome curto ambíguo na RSSSF** ("Bohemians" sozinho em 2008/09 = Střížkov): regra por época em `POR_ANO`.

**Polônia, o que serve para outras ligas:**
- **A RSSSF pode trocar matrizes de lugar** (1922: a do Grupo Sul está sob o Grupo Norte). Sinal: a nota da RSSSF sobre
  um jogo aparece na matriz do outro grupo e os números calculados batem com os do outro grupo. Conferir com uma terceira
  fonte (a Wikipédia polonesa tinha as tabelas).
- **Casar as linhas da RSSSF com a tabela da Wikipédia pelos números (V, E, D, GP, GC)**, não só pela posição: a ordem dos
  grupos e dos empatados muda entre as fontes (`casar_rs` do `pol-1`).
- **Linha vazia na tabela da Wikipédia** ("win_X=-"): clube que saiu no meio e teve os jogos anulados (Dąb 1937, Wawel
  1954). Fica fora da classificação; conta como presente na regra de rebaixamento da temporada anterior.
- **Bônus em colunas "OT" da Wikipédia** (Polônia 1986/87-1989/90: `OTwin_X`/`OTloss_X` = vitórias e derrotas por 3 ou
  mais): somar às vitórias e derrotas e pôr a diferença em `ajuste_pontos`.
- **Pontos divididos por dois antes dos grupos** (Ekstraklasa 2013/14-2019/20): a tabela do grupo da Wikipédia traz os
  números dos 37 jogos e a divisão em `adjust_points`.
- **Ogol com o rótulo errado** (Zagłębie Wałbrzych em 1985/86 era o Sosnowiec) **e mando trocado** (o par duas vezes com o
  mesmo mandante): `OGOL_TEMPORADA` no cadastro e troca pela matriz da Wikipédia quando ela fecha melhor com as tabelas.
- **Placares trocados entre ida e volta no ogol** (2025/26): a tabela não muda, então só o football-data desempata; testar
  o par inteiro, não só jogo a jogo.
- **Heredoc com apóstrofo** ("club's") quebrou o bash: script em arquivo pelo Write.

**Noruega, o que serve para outras ligas:**
- **Prefixo da RSSSF por país não é óbvio** ("noo" para a Noruega): achar pela página `curdom.html` da RSSSF.
- **Ligas de ano civil:** a última temporada pode estar em andamento (2026 tinha 216 de 240 jogos no ogol em 25/11); fica
  para quando terminar.
- **Cabeçalho com `{{Abbr|Agg.|...}}`** nas tabelas de mata-mata da Wikipédia: trocar pelo texto curto antes de limpar.
- **Pênaltis no empate (1987):** a célula da matriz traz `1-1<sup>(4–2)</sup>`, às vezes dentro de um link; a tabela
  usa `style=WL PK` (`PKwin_X`, `PKloss_X`).
- **Página de temporada da RSSSF com a copa no meio:** usar os jogos dela só se 90% ou mais batem com o ogol.
- **Clube e departamento de futebol** com artigos separados na Wikipédia: juntar; refundado com nome novo: separar.

**Dinamarca, o que serve para outras ligas:**
- **A Wikipédia bloqueia (429) depois de muitos pedidos** e o bloqueio dura horas: pedir os artigos em lotes de até 20
  títulos por chamada (`_lote` do `den-1/baixar.py`), respeitando o `Retry-After`.
- **Código de clube da tabela vale para a matriz do mesmo artigo:** a matriz pode ligar o código a outro artigo (1976:
  Randers Freja x Randers FC).
- **Fases sem número de rodada no ogol** (Superliga 2016/17-2020/21, código "1F"): fase regular = primeiro encontro de cada
  par pela data; grupos = turno e returno entre os clubes do grupo (`separar`); o resto é play-off.
- **O ogol pode faltar com jogos ou repetir um jogo** (2016/17 grupos; 2022/23 Silkeborg x AaB): completar pelo
  football-data (`COMPLETA_FD`) e corrigir pelo código do jogo (`CORRIGE_OGOL`).
- **Jogo decidido fora de campo com o placar de campo no ogol** (jogador irregular): `DECIDIDOS` com a data quando o par
  se enfrenta mais de uma vez na temporada.

**Chipre, o que serve para outras ligas:**
- **Sistema de pontos pela RSSSF:** a página de cada temporada anota "3-2-1 points system"; a Wikipédia pode calcular com
  outro (Chipre 1960/61-1969/70).
- **`{{nowrap|[[...]]}}` no nome do clube** apaga o link na limpeza: desembrulhar antes de ler o artigo.
- **Notas "awarded" nas células da matriz** valem para os grupos também: o placar oficial é o da matriz.
- **Tabela antiga da RSSSF em colunas com GD ou GR:** ler a ordem das colunas pelo cabeçalho.
- **Clubes que já estão em outra liga** (os cipriotas do gre-1): mesmo nome e mesma grafia de cidade.

**Suíça, o que serve para outras ligas:**
- **Páginas de temporada antigas da RSSSF com jogos datados** (`coleta/sui-1/rsssf_sui.py`): título de seção, "[data]" e
  "Mandante<tab>placar Visitante [nota]". Cortar a 1ª divisão pelo título da próxima divisão, inclusive com marca de nota
  ("(3) Promotion-Relegation ..."). Uma página veio em UTF-16 (1899/00).
- **Seção com um clube de fora da liga sai inteira** (play-offs com a 2ª divisão); o nome da RSSSF que a Wikipédia liga
  a outro alvo na mesma temporada se resolve pela tabela da temporada (Montreux-Narcisse x Montreux-Sports).
- **Notas "awd 3-0" da RSSSF são ambíguas** quanto ao vencedor: escolher a direção que fecha com a tabela do grupo.
- **Liga de 10 em quatro turnos:** a matriz da Wikipédia vem em dois blocos (rodadas 1-18 e 19-36); juntar os blocos da
  mesma fase antes de comparar com o ogol, senão ele "corrige" placares certos. Bloco com um clube a menos (clube
  excluído no meio da temporada) também é da liga.
- **ogol na Suíça:** fase regular com rodada "R<n>" ou com fase vazia (1992/93, 1993/94); os grupos finais reaproveitam
  os números de rodada (separar pelo 1º encontro do par); "F" é o jogo extra do título; jogos extras de rebaixamento e
  vários do título não estão lá (EXTRAS_OGOL); jogo repetido com outro código (2008/09, CORRIGE_OGOL).
- **Tabelas de outras divisões no mesmo artigo** (Nationalliga B, "1. Liga" dos anos 1940, Challenge National de 1932/33):
  filtrar pelo caminho de seções; clubes sem link nelas não podem travar a leitura.

**Áustria, o que serve para outras ligas:**
- **Um artigo da Wikipédia para vários clubes:** o link "SC Wacker" redireciona para o artigo do Admira Wacker, que cobre
  três clubes que jogaram entre si. Antes de confiar no alvo do link, procurar no ogol dois códigos que caiam na mesma
  chave na mesma temporada; nesses artigos, decidir pelo nome visível (`link(alvo, nome)` em `clubes_aut.py`).
- **Artigo de clube refundado usado para o antigo** ("SV Austria Salzburg"): conferir se o clube do link jogou mesmo a
  divisão naquele ano.
- **W.O. com placar de campo** (RSSSF: "awarded 1-1/win Hertha", "awarded 0-0 win to ..."): o ogol dá 3-0 (ou "DA",
  sem placar) e as tabelas contam os gols de campo. O jogo fica 3-0 e o cálculo das tabelas usa os gols de campo
  (campo "campo" do jogo; MESA em `coleta/aut-1/importar.py`). Às vezes a tabela conta os gols do 3-0 (1924/25): decidir
  pelo que fecha.
- **Tabela da Wikipédia que não soma** (gols pró x contra): erro de digitação dela, não dos jogos.
- **Tabelas da 3ª divisão no mesmo artigo** ("Regional League West"): incluir no filtro de outras divisões.

**Regras novas da revisão de 03/12/2026 (valem para toda liga nova, a começar pela Hungria):**
- **Rebaixado = não está na 1ª divisão seguinte**, com quem estava na liga por `rebaixados.py`: pelos jogos do ogol (quem
  joga nos primeiros 45 dias da temporada ou tem metade da mediana de jogos; play-off e grupo de acesso ficam de fora)
  ou pelas tabelas da 1ª divisão do artigo (sem as seções de acesso e rebaixamento). Excluídos no meio da temporada
  seguinte contam como presentes; fusão e retirada vão para NAO_REBAIXADOS, com a observação "não caiu: ..." (D-18).
  Conferir com a marca "R" da Wikipédia e as notas da RSSSF.
- **Tabela publicada casada pelo nome** (`casar_tabela.py`), depois pelos números únicos e por eliminação; nunca pela
  posição. Nome casado só pelos números, quando o cadastro o lê como outro clube, não vira apelido.
- **Datas do ogol:** ano "0000" -> `datas.data_ogol` (o `pacote.gravar` barra o 0000); conferir as datas com a RSSSF ou
  outra fonte: só o ano errado se corrige sozinho; data diferente pede 3ª fonte (ou duas concordando contra o ogol).
- **Punição** só com duas fontes (ou numa lista PUNICOES com a fonte); diferença só na RSSSF é erro de digitação.
- **Mando corrigido** pede 3ª fonte (o football-data troca o mando às vezes).
- **W.O.:** as notas "awd" da RSSSF marcam o jogo (`especial = awd`), com a nota na observação.

**Regras novas da revisão de 10/12/2026 (hun-1; valem para toda liga nova, a começar pela Suécia):**
- **Antes de marcar um rebaixado, achar o motivo** (HUN1-004): quem só saiu da liga (fusão, extinção, desistência, vaga
  vendida, liga profissional nova) vai para NAO_REBAIXADOS com o motivo e a fonte; o magyarfutball (ou a fonte
  oficial do país) marca quem sai por qualquer motivo, a nota diz por quê.
- **Mando invertido no ogol** (HUN1-007): quando a matriz da Wikipédia tem o par ao contrário com o mesmo placar, vale a
  matriz; num empate (as tabelas não ajudam), conferir com o transfermarkt antes.
- **Punição que a Wikipédia não tem** (HUN1-011, RC5-040): só entra com a 3ª fonte; sem ela, fica anotada e sem ajuste.
- **Temporada com fases:** a classificação é a tabela publicada da última fase (D-74); conferir se os grupos finais somam
  os pontos, dividem ao meio ou levam só os jogos entre os clubes do grupo.
- **Datas:** `testar_carga.py` trava data impossível ou fora da temporada (RC5-046).

**Armadilhas de 25/12/2026:**
- **D-228 e o dia da rodada:** o ogol põe, em muitas temporadas antigas, todos os jogos de uma rodada no mesmo dia.
  Quando a RSSSF dá o intervalo, esse dia não é dia exato: confira se o ogol dá dias diferentes dentro do intervalo
  antes de usar a data dele.
- **Hora desconhecida e o dia:** nas temporadas em que o ogol dá a hora desconhecida, a data dele pode estar 1 dia antes
  em toda a temporada (mkd-1, ltu-1). Compare com a RSSSF.
- **Kreuztabelle da Wikipédia em alemão:** quando a matriz inglesa é cópia de outra temporada (irl-1 1950/51), a
  Kreuztabelle alemã pode ter os placares certos; só vale se somar as tabelas finais.
- **Módulos de mesmo nome:** duas ligas com um módulo próprio de mesmo nome (artilheiros_fontes.py no and-1 e no fin-1)
  quebravam o `documentar.py`; ele agora limpa todo módulo carregado da pasta de uma liga.

**Armadilhas de 26/12/2026:**
- **Saiu da liga não é rebaixado:** só a zona de queda (e a barragem perdida) é rebaixamento; quem saiu por falência,
  expulsão, licença ou desistência fora da zona fica "não caiu: <motivo>" (`rebaixados.situacao_queda`).
- **Ordem com pontos iguais:** a trava não pega; só a `ordem_oficial` com a RSSSF e a ru resolve (URS1-003, KAZ1-001).
- **Wikipédia ru:** a matriz de turno único pode vir só com o triângulo de cima (geo-1 1991), e então a linha não é o
  mandante; as páginas do Azerbaijão não têm "Изменения" (as saídas estão em "Детали чемпионата") e usam "ЗГ"/"ПГ" e
  `{{нп5|...}}`. A ru pode copiar a RSSSF: duas que nunca discordam podem valer como uma (GEO1-003).
- **transfermarkt:** o `saison_id` muda de regra por país e por época (kaz-1 ano − 1; blr-1 1991 = 1992, 1994 = outono de
  1995; arm-1 2007 e 2008 deslocados). O `calendario()` não devolve a rodada; no par com o mesmo placar duas vezes, o
  `casar()` dá "ambíguo" (desempate pela rodada ou pela data do ogol, como no aze-1 e no geo-1).
- **Ano da data da RSSSF:** "julho em diante = ano de início" falha na temporada que começa em maio ou junho (aze-1
  2003/04, mda-1 2025/26) e na de ano civil (RUS1-005); tire o ano da sequência da página.
- **Siglas parecidas em `epocas.py`:** "CDKA" e "CSKA" passam como a mesma palavra; force à mão (urs-1
  `EPOCAS_FORCAR`). Prefixos da RDA e dos Bálcãs (BSG, RNK, PSFC...) viram falso nome de época: tire com `ignorar`.

## 7. Decisões do Guilherme já tomadas

- Inglês 2025/26 incluído (EN-001).
- Wolverhampton x Everton 1888/89 = 5-0 (EN-006).
- Rodada vazia onde não havia rodadas fixas (EN-007).
- Stoke 1889/90 e Darwen 1891/92: "não reeleitos", não "rebaixados" (EN-018).
- Atlético de Madrid 1935/36 rebaixado (ES-001).
- Artilheiros do Espanhol pela contagem oficial da LFP; o Pichichi fica anotado (ES-005).

Detalhes em `docs/coleta/pedidos-europa.md`, seção "Decisões do Guilherme (21/11/2026) aplicadas".
