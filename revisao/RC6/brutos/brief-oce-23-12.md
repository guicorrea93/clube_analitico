# Primeira revisão de competições da Oceania (23/12/2026)

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 23/12/2026.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem pastas como C:\c\...: use sempre caminhos absolutos do Windows.
- SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad

## Regras
Leia e siga o briefing projeto/revisao/rodada4/briefing-revisao-v4.md (regras, formato do CSV, gravidades, relatório), com estas
trocas:
- Você NÃO corrige nada e NÃO usa git para escrever (só leitura: log/show/diff).
- Para CADA competição do seu grupo, com o PREFIXO dado na sua tarefa:
  - achados em SCRATCH/RC6/achados_<PREFIXO>.csv (ids <PREFIXO>-001, -002...; quem_corrige: coleta-oceania, ou banco-painel se
    for da carga/painel; situacao aberto ou nao-e-erro);
  - perguntas ao Guilherme em SCRATCH/RC6/decisoes_<PREFIXO>.md (formato: "### <PREFIXO>-D1 título", Hoje, Opções A/B, Prova com
    URL, Recomendação, Ids). Só o que for de fato escolha dele; se não houver, não crie o arquivo;
  - relatório projeto/docs/revisao/<slug>.md (data 23/12/2026; cite o commit atual do pacote: `git log --oneline -1 --
    data/coleta/<slug>/pacote`).
- Scripts em projeto/revisao/<PREFIXO>/ (crie; um por competição, ou um só do grupo com subpastas); cache em
  projeto/data/cache/revisao/<PREFIXO>/; logs e prints em SCRATCH/RC6/<PREFIXO>/.
- Revise o PACOTE data/coleta/<slug>/pacote/ (adapte a varredura ao pacote, como em revisao/LCA1/ ou revisao/HUN1/
  varredura_pacote.py: copie, não edite). Diga se a competição está no banco local (db/futebol.db, só leitura) e no site
  (https://clubeanalitico.pages.dev/dados/<slug>.js: se devolver a página inicial, não está) e, se estiver, se banco/site =
  pacote. Hoje quase nada da Oceania nova está no banco; a nzl-copa tem a parte 1 no banco.
- Modelo de relatório e profundidade: docs/revisao/lca-1.md, docs/revisao/atg-1.md e docs/revisao/vin-1.md (1ªs revisões de ligas
  pequenas, 16/12) e docs/revisao/nzl-1.md (a 1ª divisão da NZ).

## O que a coleta Oceania diz (use como pista, nunca como prova)
- Guia: coleta/comum-oceania/COMECE-AQUI.md (seção 2: tabela de competições; seção 3, itens 1 a 41: histórico; escopos e
  armadilhas). Ficha de cada competição: coleta/comum-oceania/documentacao/<slug>.md. Detalhe edição a edição:
  docs/coleta/<slug>.md. Recados de fim de coleta: docs/coleta/pedidos-oceania.md (cada um tem o item 7, "Onde a revisão deve
  olhar primeiro"). Pesquisas: pesquisa-fase3-2026-12-22.md, pontas-soltas-2026-12-23.md (na pasta da coleta ou em docs/coleta).
- Teste de carga: `python coleta/comum-oceania/testar_carga.py <slug> <pasta>` (avisa jogo com mandante = visitante).
- Regras que a coleta usa em toda a Oceania (confira que estão aplicadas e que batem com as decisões do Guilherme):
  - D-31: edição sem campeão não tem vice nem classificação; edição só com o campeão tem uma linha só na classificação;
  - times B, 2 e reservas são clubes à parte;
  - clube com outro nome continua o mesmo clube; fusão vira outro clube (confira com a D-29 a: fusão é continuação quando o
    clube resultante assume a história de um dos dois);
  - jogo anulado entra como "abd" ou "n/p", seguido do jogo repetido;
  - "bt"/"lt": vitória sem placar conhecido, gravada como W.O. sem gols (em outras coletas isso foi achado: CIV1-014, LCA1-007;
    julgue se a tela mostra um W.O. que não houve);
  - playoffs de acesso entre divisões só na observação, salvo onde o escopo diz o contrário.
- Decisões do Guilherme valem e não se reabrem sem prova nova: docs/revisao/decisoes-guilherme.md (D-01 a D-157; D-02 ordem pela
  fase alcançada; D-07 título dividido; D-29 a identidade de clubes; D-31; D-44 lista da fonte com aviso; D-61 fonte só onde
  conferível; D-66 Admiralty; D-74 tabela da última fase; D-75 artilheiro só com 2 fontes; D-78/D-139 importar jogos de fonte
  nova conferindo com a tabela; caso Pas Hamedan: sem prova de continuidade = separado; D-90 vaga vendida = outro clube). Se a
  coleta disser "decisão do Guilherme" sem registro nesse arquivo nem no pedidos-oceania.md, registre como pergunta (ou
  nao-e-erro se for a D-31/D-44).
- Defeitos que as outras coletas repetiram em todas as ligas novas e que você deve procurar aqui: rebaixados que faltam (a
  página diz "Relegated: ..." em linha à parte, em nota ou em repescagem) ou marcados a mais (clube readmitido, "reprieved");
  classificação que não segue a D-02 ou soma fases (D-74); data herdada de cabeçalho sem dia ou com texto; nota de várias
  linhas que vai para o jogo errado; empate sem placar ("drw") fora do pacote; jogo repetido; clube com 2 jogos no mesmo dia;
  autores com lixo no nome; artilheiro de uma fonte só (D-75). Os da Oceania já achados: RC5-047 a RC5-050 (data com texto no
  colchete, "data aproximada", tabela da Wikipédia citada como RSSSF, "placar em campo None-None").

## Fontes
Use fontes DIFERENTES das da coleta: Wikipédia en/fr/de, sites das federações e ligas (ex.: ultimatenzsoccer.com,
nzfootball.co.nz, soccerassociation, fft.pf, fijifootball.com.fj, samoafootball, tongafootball, Oceania Football, imprensa local),
ogol (para jogos, se a coleta só usou para escudos), soccerway, transfermarkt. Bloqueiam (403, não tente): worldfootball,
weltfussball, livefutbol, fbref, kicker, fussballdaten, zerozero; footballdatabase.eu no máximo 10 páginas. Downloads educados
(1 pedido a cada 2 s, User-Agent "clube-analitico-revisao/1.0 (uso pessoal)", trate 429).

## Confira, em cada competição
Campeões (e vices onde houver) contra uma 2ª fonte; classificações (amostra grande); rebaixados e acessos; fases (D-02, D-74);
datas; autores e artilheiros; clubes (identidade, homônimos de outros países, times B); para copas: cada fase, finais,
prorrogação e pênaltis, W.O., e quem é o vice (finalista).

## Resposta final (curta, em português)
Por competição: números (o que conferiu e quanto bateu), achados por gravidade, os altos (id + uma linha), o que está no ar,
as perguntas ao Guilherme; e no fim o seu parecer: os defeitos que se repetem e devem ser consertados no código comum antes
de qualquer outra coisa. Caminhos dos CSVs, relatórios e decisões.
