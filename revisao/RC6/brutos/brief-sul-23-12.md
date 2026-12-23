# Primeira revisão de competições da América do Sul (23/12/2026)

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 23/12/2026.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem pastas como C:\c\...: use sempre caminhos absolutos do Windows.
- SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad

## Regras
Leia e siga o briefing projeto/revisao/rodada4/briefing-revisao-v4.md (regras, formato do CSV, gravidades, relatório), com estas
trocas:
- Você NÃO corrige nada e NÃO usa git para escrever (só leitura: log/show/diff). Outros agentes trabalham na mesma pasta ao
  mesmo tempo: nunca mude de ramo nem mexa em arquivo que não seja seu.
- Para CADA competição do seu grupo, com o PREFIXO dado na sua tarefa:
  - achados em SCRATCH/RC6/achados_<PREFIXO>.csv (ids <PREFIXO>-001, -002...; quem_corrige: coleta-sulamerica, ou banco-painel
    se for da carga/painel; situacao aberto ou nao-e-erro; mesmo cabeçalho do docs/revisao/achados.csv);
  - perguntas ao Guilherme em SCRATCH/RC6/decisoes_<PREFIXO>.md (formato: "### <PREFIXO>-D1 título", Hoje, Opções A/B, Prova com
    URL, Recomendação, Ids). Só o que for de fato escolha dele; se não houver, não crie o arquivo;
  - relatório projeto/docs/revisao/<slug>.md (data 23/12/2026; cite o commit atual do pacote: `git log --oneline -1 --
    data/coleta/<slug>/pacote`). Num grupo de muitas copas pequenas, pode fazer um relatório por competição curto.
- Scripts em projeto/revisao/<PREFIXO>/ (crie; um por competição, ou um só do grupo com o slug como argumento); cache em
  projeto/data/cache/revisao/<PREFIXO>/; logs e prints em SCRATCH/RC6/<PREFIXO>/.
- Revise o PACOTE data/coleta/<slug>/pacote/ (adapte a varredura ao pacote, como em revisao/ARG3/, revisao/URU3/ ou
  revisao/HUN1/varredura_pacote.py: copie, não edite). Nenhuma das competições pedidas está no banco local (db/futebol.db, só
  leitura): confirme, e confirme que o site não tem (https://clubeanalitico.pages.dev/dados/<slug>.js: se devolver a página
  inicial, não está). Mas os clubes delas se ligam aos do banco (1ª e 2ª divisões e copas do mesmo país já carregadas):
  confira a identidade contra o banco.
- Teste de carga: `python coleta/comum-sulamerica/testar_carga.py <slug>` e `python coleta/comum/testar_carga.py <slug> <pasta>`
  (passe uma pasta SUA no SCRATCH para o banco de teste, nunca a pasta do pacote, e apague o banco de teste no fim: ele tem
  ~450 MB). Veja `--help` ou o topo do arquivo antes de rodar.

## O que a coleta América do Sul diz (use como pista, nunca como prova)
- Guia: coleta/comum-sulamerica/COMECE-AQUI.md. Relatório de cada competição: docs/coleta/<slug>.md. Escopos:
  docs/coleta/escopos/ (se houver). Recados de fim de coleta: docs/coleta/pedidos-sulamerica.md, seções de 16/12 a 23/12 (cada
  uma tem o item 7, "Onde a revisão deve olhar primeiro"). Leia a seção da sua competição.
- Regras da coleta (confira que estão aplicadas e batem com as decisões do Guilherme): ano da edição = ano do troféu nas copas
  da liga e supercopas; uma competição por troféu; edição sem jogo com fonte_titulo ("só o campeão (título sem jogo)"); o
  importador comum das copas é coleta/comum-sulamerica/copa_rsssf.py (fonte de cada jogo: RSSSF ou Wikipédia) e o das ligas é
  rsssf_sul.py (a coleta avisa que ele lê "not continued" como "continued" e não lê título de grupo com data nem tabela com a
  posição sem ponto: procure isso).
- Decisões do Guilherme valem e não se reabrem sem prova nova: docs/revisao/decisoes-guilherme.md (D-01 a D-194; D-02 ordem pela
  fase alcançada/campanha toda; D-07 título dividido; D-29 a identidade; D-30 Wikipédia es para edição que a RSSSF não tem;
  D-31 edição sem campeão não tem vice; D-44; D-59 W.O. sem gols; D-74 tabela da última fase; D-75 artilheiro só com 2 fontes;
  D-78/D-139 jogos de fonte nova conferindo com a tabela; D-90 vaga vendida = outro clube; D-153/D-154 arg-3; caso Pas Hamedan:
  sem prova de continuidade = separado). Também valem as decisões que o Guilherme deu à coleta e que estão registradas em
  docs/coleta/pedidos-sulamerica.md (escopos "ok do Guilherme em 22/12"; identidades de 23/12: Coopsol Trujillo = Deportivo
  UPAO, Deportivo Coopsol = Deportivo Aviación, Sport Coopsol à parte, Cultural Santa Rosa = Los Chankas, Telefunken 20
  separado). Se a coleta disser "decisão do Guilherme" sem registro em nenhum dos dois, registre como pergunta.
- Defeitos que as outras coletas repetiram em todas as ligas novas e que você deve procurar aqui: linhas com placar que o leitor
  não entende e somem sem aviso (W.O. "W0-0" com zero, "X won", "awd" sem vencedor); "bt"/"lt" (vitória sem placar) gravado
  como W.O.; pênaltis entre parênteses não lidos e prorrogação fora do placar; rebaixados que faltam (a regra escrita no texto,
  "Relegated" em linha à parte, repescagem) ou a mais (cancelado, "reprieved", readmitido); acesso que não é marcado; punições
  que não viram ajuste de pontos; classificação que não segue a D-02 ou soma fases (D-74); fase a mais que se funde com a
  anterior; data herdada de cabeçalho sem dia ou com texto, data na linha do título não lida; nota de várias linhas que vai
  para o jogo errado; jogo repetido e clube com 2 jogos no mesmo dia; autores com lixo no nome; artilheiro de uma fonte só
  (D-75); título dividido com "vice"; temporada que cruza o ano com o rótulo errado (ano_inicio x ano_fim).

## Fontes
Use fontes DIFERENTES das da coleta (RSSSF e Wikipédia são as dela; ogol quando ela usou): Wikipédia en/es/pt (a que ela não
usou), sites das federações e ligas (AFA, ANFP, Dimayor, FEF, APF, FPF, FVF, FBF, AUF), imprensa (Olé, La Nación, El Mercurio,
El Comercio, ABC Color, El Tiempo, ESPN), soccerway, transfermarkt (gesamtspielplan), ogol (se a coleta não usou para jogos).
Bloqueiam (403, não tente): worldfootball, weltfussball, livefutbol, fbref, kicker, fussballdaten, zerozero; footballdatabase.eu
no máximo 10 páginas. Downloads educados (1 pedido a cada 2 s, User-Agent "clube-analitico-revisao/1.0 (uso pessoal)", trate
429 esperando 45 s). Modelos de relatório e profundidade: docs/revisao/arg-3.md, uru-3.md, ven-2.md, bol-2.md (1ªs revisões
de 16/12) e, para copas, docs/revisao/arg-copa.md ou chi-copa.md (se existirem).

## Confira, em cada competição
Campeões e vices contra uma 2ª fonte (todos); classificações (amostra grande) e a D-02 nas edições com fases; rebaixados e
acessos; datas; autores e artilheiros (D-75); clubes (identidade pela D-29 a, homônimos de outros países e de outras cidades,
times B e reservas, nomes de época, coerência com o mesmo clube nas outras competições do país já no banco); para copas e
supercopas: cada fase, finais, prorrogação e pênaltis, W.O., quem é o vice (finalista), o ano da edição e a fonte do título
nas edições sem jogo.

## Resposta final (curta, em português)
Por competição: números (o que conferiu e quanto bateu), achados por gravidade, os altos (id + uma linha), as perguntas ao
Guilherme; e no fim o seu parecer: os defeitos que se repetem e devem ser consertados no código comum antes de qualquer outra
coisa. Caminhos dos CSVs, relatórios e decisões.
