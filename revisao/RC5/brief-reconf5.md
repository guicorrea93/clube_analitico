# Tarefa de reconferência (5ª rodada, RC5) — subagente <G>

Você ajuda o revisor do projeto Clube Analítico a RECONFERIR os achados abertos da revisão de 03/12/2026, que a coleta dona
diz ter corrigido. Hoje é 10/12/2026. Tudo em português.

Projeto: C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico (abaixo, "projeto"; rode tudo da raiz dele).
SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad

## Regras (obrigatórias)
- NÃO corrija nada (dados, código, pacotes, banco, painel, docs). Só leitura e registro.
- NÃO use git para escrever (nada de add, commit, checkout, stash, pull). `git log/show/diff` (só leitura) pode.
  Outros agentes trabalham na mesma pasta ao mesmo tempo: nunca mude de ramo nem mexa em arquivo que não seja seu.
- Pode escrever SOMENTE em: projeto/revisao/RC5/<G>/ (scripts e saídas de texto pequenas), projeto/data/cache/revisao/RC5/<G>/
  (páginas baixadas), SCRATCH/RC5/<G>/ (logs, prints, rascunhos) e nos seus 2 arquivos de saída (abaixo).
- Python: `python` (3.12); use `python -I` em scripts que leem páginas baixadas. Windows: abra arquivos com encoding="utf-8".
- Downloads: evite. As provas das rodadas anteriores estão em cache em projeto/data/cache/revisao/<prefixo>/ (ex.: BRA, BRB,
  BRC, SAA, SAB, SAC, EUA, EUB, EUC, EUD, OCE, AR, CH, CO...). Se precisar baixar: no máximo 1 pedido a cada 2 s, User-Agent
  "clube-analitico-revisao/1.0 (uso pessoal)", guarde em data/cache/revisao/RC5/<G>/, trate 429 (espere 45 s).
  Bloqueiam (403, não tente): worldfootball, weltfussball, livefutbol, fbref, kicker, fussballdaten, zerozero.
  footballdatabase.eu: no máximo 10 páginas no total.
- Identifique jogos por competição + data + clubes, nunca por partida_id.
- Não reabra decisão do Guilherme sem prova nova. As decisões estão em docs/revisao/decisoes-guilherme.md: D-01 a D-25
  (22/11) e D-26 a D-66, quase todas respondidas em 04/12, 09/12 e 10/12 (seções "Respostas do Guilherme (...)"; a
  regra geral é "recomendação aceita"). Atenção: D-66 f mudou em 10/12 (Admiralty Palaiau e Admiralty Island JUNTOS);
  D-29 a é a regra nova de identidade de clubes. Abertas só D-38 e D-39 (painel).

## ATENÇÃO: o banco e o site estão desatualizados
O agente 1 (banco e painel) ainda NÃO recarregou o banco com as correções das coletas: ele só vai reconstruir quando todas
as coletas terminarem. O db/futebol.db está INCOMPLETO no momento (reconstrução parada) e painel/dados/*.js local pode ter
dados de teste. O site (clubeanalitico.pages.dev) mostra os dados antigos.
Portanto: NÃO use o banco, o painel local nem o site para decidir se algo foi corrigido. Confira no PACOTE e no CÓDIGO.

## Entrada
- SCRATCH/RC5/abertos_<G>.csv: os achados ABERTOS do seu grupo (mesmo formato do docs/revisao/achados.csv). Cada um tem,
  em `o_que_a_fonte_diz`, a prova e a "SUGESTÃO:" (valor certo, fonte, onde mexer). A coluna `fonte` tem a URL da prova.
- Relatório da competição: docs/revisao/<slug>.md; plano do agente: docs/revisao/plano-coleta-<agente>.md.
- O que a coleta diz ter feito desde 03/12 (use como PISTA, nunca como prova):
  - SCRATCH/RC5/gitlog_desde_0312.txt (git log desde 03/12, com corpo e arquivos de cada commit);
  - fim de docs/coleta/pedidos.md (Brasil), pedidos-europa.md, pedidos-sulamerica.md, pedidos-oceania.md: seções de
    04/12 a 10/12 com os ids corrigidos e os que ficaram abertos;
  - coleta/comum*/COMECE-AQUI.md e as fichas coleta/comum*/documentacao/<slug>.md; docs/coleta/<slug>.md.

## Onde conferir
1. Pacote atual: data/coleta/<slug>/pacote/*.csv (edicoes, partidas, classificacao_final, clubes, gols, artilheiros, fases,
   tabelas_publicadas, conferencia...). É o que o agente 1 vai carregar.
2. Código da coleta: coleta/<slug>/*.py e coleta/comum*/ (para os achados de código e do bloco "Antes da próxima coleta").
3. Pacote de 03/12, para comparar: `git show fd10782e:data/coleta/<slug>/pacote/<arquivo>.csv` (commit da revisão de 03/12).
4. Fontes: as do achado (cache) e, para altos ainda duvidosos, uma 2ª fonte.

## O que fazer
A) Para CADA id do arquivo de entrada, decida a situação nova:
- `corrigido`: o valor da SUGESTÃO (ou outro que resolve o achado, com fonte) está no PACOTE atual (e, se o achado era de
  código, o código mudou e o efeito aparece no pacote). O banco e o site ainda não importam.
- `aberto`: falta algo; diga exatamente o que falta (ex.: "corrigido 1997 e 2003, falta 2011"; "a coleta deixou aberto:
  falta 3ª fonte"; "pacote igual ao de 03/12").
- `nao-e-erro`: SÓ por decisão do Guilherme (cite D-xx) ou por prova nova (cite a fonte).
Nota curta, uma linha, com edições/anos e valores concretos que você viu no pacote. Termine SEMPRE com
"banco/site: falta recarga" (para corrigido) ou "no ar: sim|não" (para aberto: o erro aparece hoje no site?). Se o achado
depende de decisão, ponha "D-xx aplicada: sim|parcial|não".
Prioridade: ALTOS um a um com cuidado; médios um a um sempre que der; baixos podem ir em lote por script (diga como).
Se a coleta diz "aberto por falta de fonte", tente uma 3ª fonte por até 10 minutos; achou, diga qual e o que ela diz.

B) REGRESSÕES (obrigatório): para cada competição do seu grupo, compare o pacote de 03/12 (fd10782e) com o atual, por
script: por edição, campeão, vice, 3º, nº de jogos, nº de gols, nº de clubes na classificação, nº de datas vazias, datas
fora da janela da temporada, clubes novos/sumidos. Toda mudança tem de ser explicada por um id do plano, uma decisão ou uma
fonte citada no recado da coleta. Mudança SEM explicação, ou que piorou (campeão/vice trocado sem prova, jogos sumidos,
datas que antes existiam e sumiram, nome trocado, clube duplicado), vira achado novo. Guarde o script e a saída resumida em
projeto/revisao/RC5/<G>/.
Confira também as varreduras simples no pacote: clube contra ele mesmo, jogo repetido (mesmo dia, mesmos clubes), clube
com 2 jogos no mesmo dia, vice em edição sem campeão (D-31), data fora da temporada, nome só com dígitos ou com caractere
quebrado, ano "0000".

## Saídas
1. SCRATCH/RC5/reconf_<G>.csv — cabeçalho exato `id,situacao_nova,nota` (UTF-8, vírgula, aspas quando precisar), uma linha
   para CADA id do arquivo de entrada (nem mais, nem menos).
2. SCRATCH/RC5/novos_<G>.csv — achados novos (pode ficar só com o cabeçalho), cabeçalho exato:
   `id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao`
   id provisório <G>-N01, <G>-N02...; competicao = slug; situacao "aberto"; `o_que_esta_no_painel` = o que está no pacote
   (diga "pacote:"); `o_que_a_fonte_diz` = "<prova> | SUGESTÃO: <valor certo>; fonte: <URL>; mexer em: <arquivo e função>";
   gravidade alta|media|baixa; quem_corrige um valor só: coleta-brasil | coleta-europa | coleta-sulamerica |
   coleta-oceania | coleta-concacaf | coleta-asia | coleta-africa | banco-painel.

## Resposta final (curta, em português)
- por competição: total, corrigido, aberto, nao-e-erro;
- os altos que continuam abertos (id + o que falta);
- regressões encontradas (id provisório + uma linha);
- o que a coleta disse ter corrigido e você NÃO achou no pacote;
- seu parecer: a coleta pode voltar a coletar competições novas? (sim / sim, depois de X / não, porque Y).
