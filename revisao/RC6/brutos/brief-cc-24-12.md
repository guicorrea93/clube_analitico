# Primeira revisão de ligas da CONCACAF (24/12/2026)

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 24/12/2026.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem pastas como C:\c\...: use sempre caminhos absolutos do Windows.
- SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad

## Regras
Leia e siga o briefing projeto/revisao/rodada4/briefing-revisao-v4.md (regras, formato do CSV, gravidades, relatório), com estas
trocas:
- Você NÃO corrige nada e NÃO usa git para escrever (só leitura: log/show/diff). Outros agentes trabalham na mesma pasta ao
  mesmo tempo: nunca mude de ramo nem mexa em arquivo que não seja seu.
- Para CADA competição do seu grupo, com o PREFIXO dado na sua tarefa:
  - achados em SCRATCH/RC6/achados_<PREFIXO>.csv (ids <PREFIXO>-001, -002...; quem_corrige: coleta-concacaf, ou banco-painel
    se for da carga/painel; situacao aberto ou nao-e-erro; mesmo cabeçalho do docs/revisao/achados.csv);
  - perguntas ao Guilherme em SCRATCH/RC6/decisoes_<PREFIXO>.md (formato: "### <PREFIXO>-D1 título", Hoje, Opções A/B, Prova com
    URL, Recomendação, Ids). Só o que for de fato escolha dele; se não houver, não crie o arquivo;
  - relatório projeto/docs/revisao/<slug>.md (data 24/12/2026; cite o commit atual do pacote: `git log --oneline -1 --
    data/coleta/<slug>/pacote`). Num grupo de muitas copas pequenas, pode fazer um relatório por competição curto.
- Scripts em projeto/revisao/<PREFIXO>/ (crie; um por competição, ou um só do grupo com o slug como argumento); cache em
  projeto/data/cache/revisao/<PREFIXO>/; logs e prints em SCRATCH/RC6/<PREFIXO>/.
- Revise o PACOTE data/coleta/<slug>/pacote/ (adapte a varredura ao pacote, como em revisao/LCA1/, revisao/ATG1/ ou
  revisao/HUN1/varredura_pacote.py: copie, não edite). Diga se a competição está no banco local (db/futebol.db, só leitura)
  e no site (https://clubeanalitico.pages.dev/dados/<slug>.js: se devolver a página inicial, não está) e, se estiver, se
  banco/site = pacote. ATENÇÃO: a nca-1 foi publicada no site em 16/12, antes da revisão. Os clubes se ligam aos das
  outras competições do banco (Copa do Caribe, CONCACAF, ligas vizinhas):
  confira a identidade contra o banco.

## O que a coleta CONCACAF diz (use como pista, nunca como prova)
- Guia: coleta/comum-concacaf/COMECE-AQUI.md (seção 2: tabela das 41 ligas; seção 6: decisões de escopo e de identidade de
  cada liga). Ficha de cada liga: coleta/comum-concacaf/documentacao/<slug>.md. Recados de fim de coleta (um por liga, com o
  item 7 "Onde a revisão deve olhar primeiro") e os recados de pendências de 23/12: docs/coleta/pedidos-concacaf.md.
- Teste de carga: veja em coleta/comum-concacaf/ (testar_carga ou conferencia conjunta) e coleta/comum/testar_carga.py <slug>
  <pasta> (pasta SUA no SCRATCH; apague o banco de teste no fim: ~450 MB).
- Mudanças do código comum em 56be6d25 (23/12), que valem para todas: rebaixamento com frase negada ou desfeita
  ("reprieved", "readmitted", "escaping relegation", "relegation annulled") não marca; a última edição de uma página de
  várias temporadas para no título da seguinte; "11.Clube Relegated" sem números marca; nota de várias linhas recuadas é
  juntada ao jogo; "awarded to X" sem placar vira W.O. para X; INTERVALO DE DATAS ("[Nov 26-30]", "[Feb 1,2]", "(Oct 2,3)"):
  o jogo fica SEM data, com "data entre ... (a página dá só o intervalo)" na observação (decisão do Guilherme, ~3 mil jogos).
- "bt"/"lt" (vitória sem placar): não existe código próprio; hoje vão como "wo" com observação (LCA1-007, VIN1-009, à espera do
  agente 1): confira que a observação existe e que a tela não mostra um W.O. que não houve; não abra achado novo só por isso.
- Decisões do Guilherme valem e não se reabrem sem prova nova: docs/revisao/decisoes-guilherme.md (D-01 a D-209; D-02 ordem pela
  fase alcançada/campanha toda; D-07 título dividido; D-29 a identidade; D-31 edição sem campeão não tem vice; D-44; D-59 W.O.
  sem gols; D-74 tabela da última fase; D-75 artilheiro só com 2 fontes; D-78/D-139 jogos de fonte nova conferindo com a
  tabela; D-90 vaga vendida = outro clube; caso Pas Hamedan: sem prova de continuidade = separado). Também valem as decisões
  do Guilherme registradas em docs/coleta/pedidos-concacaf.md e no COMECE-AQUI da coleta (ex.: escopo A dos territórios,
  aprovado em 23/12). Se a coleta disser "decisão do Guilherme" sem registro, registre como pergunta.
- Defeitos que as outras coletas repetiram em todas as ligas novas e que você deve procurar aqui: linhas com placar que o leitor
  não entende e somem sem aviso (W.O. "W0-0" com zero, "X won", "awd" sem vencedor); pênaltis entre parênteses não lidos e
  prorrogação fora do placar; rebaixados que faltam (a regra escrita no texto, "Relegated" em linha à parte, repescagem) ou a
  mais; acesso que não é marcado; punições que não viram ajuste de pontos; classificação que não segue a D-02 ou soma fases
  (D-74); fase a mais que se funde com a anterior; data herdada de cabeçalho sem dia ou com texto, data na linha do título não
  lida; nota de várias linhas no jogo errado; jogo repetido e clube com 2 jogos no mesmo dia; autores com lixo no nome;
  artilheiro de uma fonte só (D-75); título dividido com "vice"; temporada que cruza o ano com o rótulo errado; clubes
  homônimos de ilhas/países diferentes juntados (o sufixo de país); clubes de um território na liga de outro.

## Fontes
Use fontes DIFERENTES das da coleta (RSSSF e ogol são as dela; veja no recado de cada liga): Wikipédia en/fr/nl/es (a que ela
não usou), sites das federações e ligas (ex.: Ligue de Football de Guadeloupe/Martinique/Guyane, FFB Belize, Fenifut, CIFA,
BFA, SKNFA, Bermuda FA, BFA Barbados, GFA, Dominica FA, AVB Aruba, FFB Bonaire), imprensa local (La Prensa, France-Antilles,
Royal Gazette, Nation News, Cayman Compass, Amandala), soccerway, transfermarkt (gesamtspielplan), ogol para jogos se a coleta só
usou para escudos. Bloqueiam (403, não tente): worldfootball, weltfussball, livefutbol, fbref, kicker, fussballdaten, zerozero;
footballdatabase.eu no máximo 10 páginas. Downloads educados (1 pedido a cada 2 s, User-Agent "clube-analitico-revisao/1.0
(uso pessoal)", trate 429 esperando 45 s). Modelos de relatório e profundidade: docs/revisao/lca-1.md, atg-1.md, vin-1.md,
dom-1.md, cub-1.md (1ªs revisões de ligas da CONCACAF de 16/12).

## Confira, em cada competição
Campeões e vices contra uma 2ª fonte (todos); classificações (amostra grande) e a D-02 nas edições com fases; rebaixados e
acessos; datas; autores e artilheiros (D-75); clubes (identidade pela D-29 a, homônimos de outros países e de outras cidades,
times B e reservas, nomes de época, coerência com o mesmo clube nas outras competições do país já no banco); nas ligas de
dado mínimo (só campeão ou poucos jogos): de onde vem cada campeão e se há 2ª fonte; edições abandonadas ou sem campeão (D-31).

## Resposta final (curta, em português)
Por competição: números (o que conferiu e quanto bateu), achados por gravidade, os altos (id + uma linha), as perguntas ao
Guilherme; e no fim o seu parecer: os defeitos que se repetem e devem ser consertados no código comum antes de qualquer outra
coisa. Caminhos dos CSVs, relatórios e decisões.
