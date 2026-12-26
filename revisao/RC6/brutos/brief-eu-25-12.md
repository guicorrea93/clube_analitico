# Primeira revisão de ligas da Europa (25/12/2026)

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 25/12/2026.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem pastas como C:\c\...: use sempre caminhos absolutos do Windows.
- SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad

## Regras
Leia e siga o briefing projeto/revisao/rodada4/briefing-revisao-v4.md (regras, formato do CSV, gravidades, relatório), com estas
trocas:
- Você NÃO corrige nada e NÃO usa git para escrever (só leitura: log/show/diff). Outros agentes trabalham na mesma pasta ao
  mesmo tempo: nunca mude de ramo nem mexa em arquivo que não seja seu.
- Para CADA competição do seu grupo, com o PREFIXO dado na sua tarefa:
  - achados em SCRATCH/RC6/achados_<PREFIXO>.csv (ids <PREFIXO>-001, -002...; quem_corrige: coleta-europa, ou banco-painel
    se for da carga/painel; situacao aberto ou nao-e-erro; mesmo cabeçalho do docs/revisao/achados.csv);
  - perguntas ao Guilherme em SCRATCH/RC6/decisoes_<PREFIXO>.md (formato: "### <PREFIXO>-D1 título", Hoje, Opções A/B, Prova com
    URL, Recomendação, Ids). Só o que for de fato escolha dele; se não houver, não crie o arquivo;
  - relatório projeto/docs/revisao/<slug>.md (data 25/12/2026; cite o commit atual do pacote: `git log --oneline -1 --
    data/coleta/<slug>/pacote`). Num grupo de muitas copas pequenas, pode fazer um relatório por competição curto.
- Scripts em projeto/revisao/<PREFIXO>/ (crie; um por competição, ou um só do grupo com o slug como argumento); cache em
  projeto/data/cache/revisao/<PREFIXO>/; logs e prints em SCRATCH/RC6/<PREFIXO>/.
- Revise o PACOTE data/coleta/<slug>/pacote/ (adapte a varredura ao pacote, como em revisao/LCA1/, revisao/ATG1/ ou
  revisao/HUN1/varredura_pacote.py: copie, não edite). Diga se a competição está no banco local (db/futebol.db, só leitura)
  e no site (https://clubeanalitico.pages.dev/dados/<slug>.js: se devolver a página inicial, não está) e, se estiver, se
  banco/site = pacote. Nenhuma das ligas pedidas está no site. Os clubes se ligam aos das outras competições do
  banco (Liga dos Campeões e copas europeias, se houver, e as ligas vizinhas já revisadas):
  confira a identidade contra o banco.

## O que a coleta Europa diz (use como pista, nunca como prova)
- Plano: docs/coleta/plano-de-coleta.md. Guia: coleta/comum-europa/COMECE-AQUI.md (escopos, regras, histórico). Ficha de cada
  liga: coleta/comum-europa/documentacao/<slug>.md (se houver). Relatório de cada liga: docs/coleta/<slug>.md. Recados de fim de
  coleta (com o item "Onde a revisão deve olhar primeiro") e de pendências: docs/coleta/pedidos-europa.md (leia a seção da sua
  liga e as de 23/12 a 25/12). Escopos: docs/coleta/escopos/ (se houver).
- Teste de carga: veja em coleta/comum-europa/ (testar_carga ou conferência) e coleta/comum/testar_carga.py <slug> <pasta> (pasta
  SUA no SCRATCH; apague o banco de teste na hora: ~450 MB; o disco está quase cheio).
- A coleta Europa está PARADA, só consertando pendências antigas (cro-1, swe-1): ela não mexe nas ligas que você revisa.
- Decisões do Guilherme valem e não se reabrem sem prova nova: docs/revisao/decisoes-guilherme.md (D-01 a D-229; D-02 ordem pela
  fase alcançada/campanha toda; D-07 título dividido; D-10 edições não oficiais; D-29 a identidade (fusão, troca de nome,
  refundação); D-31 edição sem campeão não tem vice; D-44; D-59 W.O. sem gols; D-74 tabela da última fase; D-75 artilheiro só
  com 2 fontes; D-78/D-139 jogos de fonte nova conferindo com a tabela; D-90 vaga vendida = outro clube; D-228 intervalo de
  datas = sem data com a nota "data entre ..."; caso Pas Hamedan: sem prova de continuidade = separado). Valem também as
  decisões do Guilherme registradas em docs/coleta/pedidos-europa.md (escopos "aprovados", "A em todas" etc.). Se a coleta
  disser "decisão do Guilherme" sem registro, registre como pergunta.
- Defeitos que as outras coletas repetiram em todas as ligas novas e que você deve procurar aqui: linhas com placar que o leitor
  não entende e somem sem aviso (W.O. "W0-0", "X won", "awd" sem vencedor, "drw"); "bt"/"lt" (vitória sem placar) gravado como
  W.O. (o código certo é "vit_m"/"vit_v"); pênaltis entre parênteses e prorrogação fora do placar; rebaixados que faltam (a
  regra escrita no texto, "Relegated" em linha à parte, linha de corte, repescagem) ou a mais (outra divisão da mesma página,
  "reprieved", readmitido); rebaixado "sem posição" gravado com número; acesso não marcado; punições que não viram ajuste de
  pontos; classificação que não segue a D-02 ou soma fases (D-74); fase a mais fundida com a anterior; data herdada de
  cabeçalho, data na linha do título não lida, ano errado em temporada que cruza o ano; nota de várias linhas no jogo errado;
  jogo repetido e clube com 2 jogos no mesmo dia; autores com lixo no nome; artilheiro de uma fonte só (D-75); título dividido
  com "vice"; homônimos de outros países e de outras cidades juntados; nome único (D-35) contra o banco e os outros pacotes;
  e, na Europa, a CONTINUIDADE entre ligas de países que se separaram (URSS -> Rússia/Ucrânia/..., Iugoslávia -> Sérvia/...,
  Tchecoslováquia): o mesmo clube com um cadastro só nas duas, nomes de época, cidade.

## Fontes
Use fontes DIFERENTES das da coleta (veja no relatório de cada liga): Wikipédia en/ru/uk/sr/hr/de/fr (a que ela não usou), sites
das federações e ligas, imprensa, soccerway, transfermarkt (gesamtspielplan), ogol para jogos se a coleta só usou para escudos,
eu-football.info, footballfacts.ru (URSS/Rússia), klisf.info (URSS/Ucrânia). Bloqueiam (403, não tente): worldfootball,
weltfussball, livefutbol, fbref, kicker, fussballdaten, zerozero; footballdatabase.eu no máximo 10 páginas. Downloads educados (1
pedido a cada 2 s, User-Agent "clube-analitico-revisao/1.0 (uso pessoal)", trate 429 esperando 45 s). Modelos de relatório e
profundidade: docs/revisao/hun-1.md, cro-1.md, swe-1.md (1ªs revisões da Europa) e docs/revisao/tch-1.md, gdr-1.md.

## Confira, em cada competição
Campeões e vices contra uma 2ª fonte (todos); classificações (amostra grande) e a D-02 nas edições com fases; rebaixados e
acessos; datas; autores e artilheiros (D-75); clubes (identidade pela D-29 a, homônimos de outros países e de outras cidades,
times B e reservas, nomes de época, coerência com o mesmo clube nas outras competições do país já no banco); edições
abandonadas ou sem campeão (D-31); temporadas de transição (anos com dois torneios, primavera/outono).

## Resposta final (curta, em português)
Por competição: números (o que conferiu e quanto bateu), achados por gravidade, os altos (id + uma linha), as perguntas ao
Guilherme; e no fim o seu parecer: os defeitos que se repetem e devem ser consertados no código comum antes de qualquer outra
coisa. Caminhos dos CSVs, relatórios e decisões.

## Disco
O disco C: está quase cheio. Não crie bancos de teste fora do SCRATCH e apague-os na hora; no fim, apague SCRATCH/RC6/<PREFIXO>/ (prints, rascunhos), deixando só os CSVs e o arquivo de decisões. Faça o trabalho VOCÊ MESMO, sem lançar subagentes.
