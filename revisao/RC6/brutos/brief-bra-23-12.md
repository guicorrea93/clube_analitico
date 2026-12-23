# Primeira revisão de estaduais do Brasil (23/12/2026)

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 23/12/2026.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem pastas como C:\c\...: use sempre caminhos absolutos do Windows.
- SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad

## Regras
Leia e siga o briefing projeto/revisao/rodada4/briefing-revisao-v4.md (regras, formato do CSV, gravidades, relatório), com estas
trocas:
- Você NÃO corrige nada e NÃO usa git para escrever (só leitura: log/show/diff).
- Para CADA competição do seu grupo, com o PREFIXO dado na sua tarefa:
  - achados em SCRATCH/RC6/achados_<PREFIXO>.csv (ids <PREFIXO>-001, -002...; quem_corrige: coleta-brasil, ou banco-painel se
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
  pacote. O agente 1 ainda não carregou no banco os estaduais do Maranhense em diante (nem as recargas de bd6befd9 e e5da83b3).

## O que a coleta Brasil diz (use como pista, nunca como prova)
- quem_corrige: coleta-brasil (ou banco-painel se for da carga/painel).
- Guia: coleta/comum/COMECE-AQUI.md (regras, escopos aprovados, ordem das pendências); tabela geral com edições, jogos, clubes
  e tabelas que batem: coleta/comum/documentacao/README.md; ficha de cada estadual: coleta/comum/documentacao/<slug>.md;
  relatório de conferência com as tabelas divergentes: docs/coleta/<slug>.md; escopos: docs/coleta/escopos/<slug>.md;
  recados de fim de coleta: docs/coleta/pedidos.md (um por campeonato).
- Modelo de relatório e profundidade: os estaduais já revisados (docs/revisao/bra-ba-1.md, bra-ce-1.md, bra-pe-1.md,
  bra-sc-1.md, bra-go-1.md, bra-mt-1.md, bra-pa-1.md, bra-am-1.md, bra-al-1.md), e o banco/site deles para comparar clubes.
- Regras que a coleta diz seguir (confira): a identidade do clube é o código do ogol; clube refundado é um cadastro separado
  (D-29 a); nome de clube nunca repete o de outro; cidade tirada só do nome do clube não vale; ano com página da RSSSF entra
  pela página, sem página vai pelo Futebol Nacional (D-60/D-67) ou pelo ogol; W.O. entra sem gols (D-59); edições só com o
  pódio; todas passaram no testar_carga (python coleta/comum/testar_carga.py; passe uma pasta SUA no SCRATCH para o banco de
  teste, nunca a pasta do pacote, e apague o banco de teste no fim: ele tem ~450 MB).
- Decisões do Guilherme valem e não se reabrem sem prova nova: docs/revisao/decisoes-guilherme.md (D-01 a D-175; D-02 ordem
  pela fase alcançada/campanha toda; D-07 título dividido; D-26/D-27 títulos honoríficos; D-29 a identidade; D-31; D-59;
  D-60/D-63/D-67 Futebol Nacional; D-74; D-75 artilheiro só com 2 fontes; caso Pas Hamedan: sem prova de continuidade =
  separado). Se a coleta disser "decisão do Guilherme" sem registro nesse arquivo nem no pedidos.md, registre como pergunta.
- Defeitos que a coleta Brasil já teve (procure nos estaduais novos): sem_repetidos apagando jogo de volta (RC5-002 a 004);
  ordem dos eliminados pela semifinal contra a D-02 (RC5-014); título dividido com "vice" para o 3º (RC5-005/006); vices
  trocados sem fonte (RC5-007/008/012/013); junção com o ogol trazendo jogos que a RSSSF cancelou (BRAL1-003, RC5-019);
  clube com 2 jogos no mesmo dia (RC5-100); clubes duplicados ou juntados (RC5-101, RC5-102, RC5-009); ano da preliminar e
  jogos em dobro (BRPA1-002/003). E os defeitos comuns das outras coletas: rebaixados que faltam ou a mais, data herdada,
  autores com lixo, artilheiro de uma fonte só.

## Fontes
Use fontes DIFERENTES das da coleta (RSSSF Brasil e Futebol Nacional e ogol são as dela): Wikipédia pt (artigos de cada edição
e a lista de campeões), sites das federações estaduais, campeoesdofutebol.com.br, futebolnacional só para conferir o que veio
da RSSSF (e vice-versa), Bola na Área, imprensa (Hemeroteca Digital da Biblioteca Nacional onde der). Bloqueiam (403, não
tente): worldfootball, weltfussball, livefutbol, fbref, kicker, fussballdaten, zerozero; footballdatabase.eu no máximo 10
páginas. Downloads educados (1 pedido a cada 2 s, User-Agent "clube-analitico-revisao/1.0 (uso pessoal)", trate 429).

## Confira, em cada estadual
Campeões e vices contra uma 2ª fonte (todos); classificação pela D-02 nas edições com fases; rebaixados e acessos; as edições só
com pódio e as que vieram do Futebol Nacional; datas; autores e artilheiros (D-75); clubes (identidade pela D-29 a, homônimos de
outros estados com a UF, clubes do mesmo nome na mesma cidade, nomes de época, coerência com o mesmo clube na Série C/D, Copa do
Brasil e outros estaduais já no banco).

## Resposta final (curta, em português)
Por competição: números (o que conferiu e quanto bateu), achados por gravidade, os altos (id + uma linha), o que está no ar,
as perguntas ao Guilherme; e no fim o seu parecer: os defeitos que se repetem e devem ser consertados no código comum antes
de qualquer outra coisa. Caminhos dos CSVs, relatórios e decisões.
