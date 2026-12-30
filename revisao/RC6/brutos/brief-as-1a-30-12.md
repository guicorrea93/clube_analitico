# Primeira revisão de ligas da Ásia (30/12/2026), lote 1: posições 12 a 21 do ranking

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 30/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar
subagentes.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem pastas como C:\c\...: use sempre caminhos absolutos do Windows.
- SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad

## Regras
Leia e siga o briefing projeto/revisao/rodada4/briefing-revisao-v4.md (regras, formato do CSV, gravidades, relatório), com estas
trocas:
- Você NÃO corrige nada e NÃO usa git para escrever (só leitura: log/show/diff). Outros agentes trabalham na mesma pasta: nunca
  mude de ramo nem mexa em arquivo que não seja seu. O db/futebol.db é só leitura. DISCO quase cheio: nada de bancos de teste
  (se usar coleta/comum/testar_carga.py, numa pasta SUA no SCRATCH, e apague o banco na hora). Temporários com nomes únicos.
- **Revise o pacote NO COMMIT de agora** (`git log -1 --format=%h origin/main -- data/coleta/<slug>/pacote`; `git show
  <commit>:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco. Escreva o commit no relatório.
- Para CADA competição do seu grupo, com o PREFIXO dado na sua tarefa:
  - achados em SCRATCH/RC6/achados_<PREFIXO>.csv (ids <PREFIXO>-001, -002...; quem_corrige: coleta-asia, ou banco-painel se for
    da carga/painel; situacao aberto ou nao-e-erro; mesmo cabeçalho do docs/revisao/achados.csv);
  - perguntas ao Guilherme em SCRATCH/RC6/decisoes_<PREFIXO>.md ("### <PREFIXO>-D1 título", Hoje, Opções A/B, Prova com URL,
    Recomendação, Ids). Só o que for de fato escolha dele;
  - relatório projeto/docs/revisao/<slug>.md (data 30/12/2026; cite o commit do pacote).
- Scripts em projeto/revisao/<PREFIXO>/ (crie; copie de revisao/QAT1/, revisao/LCA1/ ou revisao/HUN1/varredura_pacote.py, não
  edite os de outros); cache em projeto/data/cache/revisao/<PREFIXO>/; rascunhos em SCRATCH/RC6/<PREFIXO>/ (apague no fim).
- Nenhuma destas ligas está no site. Os clubes se ligam aos das outras competições do banco (copas da AFC, se houver, e as
  ligas vizinhas já revisadas): confira a identidade contra o banco.

## O que a coleta Ásia diz (use como pista, nunca como prova)
- Guia: coleta/comum-asia/COMECE-AQUI.md (escopos, regras, histórico). Ficha de cada liga: coleta/comum-asia/documentacao/<slug>.md.
  Relatório de cada liga: docs/coleta/<slug>.md. Recados: docs/coleta/pedidos-asia.md (a seção da sua liga, os lotes 4 e 5 do
  multiagente de 23/12, "Pendências de fonte, lote 2" e "lote 3", e as perguntas ao Guilherme).
- **ATENÇÃO, a ordem da classificação:** o código comum coleta/comum-asia/.../parte2.py (usado por quase todas as ligas deste lote)
  ordena os eliminados de cada fase pela posição no grupo e pelos pontos crus. A regra decidida é a D-263 (29/12): 1) fase
  alcançada (D-02); 2) pontos por jogo só entre os eliminados da MESMA fase vindos de grupos de tamanhos diferentes (D-247);
  3) desempate pelo critério oficial da competição; 4) a classificação final da página, quando houver (D-74); 5) a disputa do
  3º lugar decide o 3º; e a D-268 (o clube isento de uma fase não perde por não tê-la jogado). A coleta vai mudar esse código
  (bloco de regras comuns). Registre os erros de ordem que achar num achado SÓ por liga ("ordem: D-263/D-268"), com os exemplos,
  sem gastar tempo em cada posição: o foco é o resto (campeão, vice, rebaixados, jogos, gols, clubes).
- Decisões do Guilherme valem e não se reabrem sem prova nova: docs/revisao/decisoes-guilherme.md (D-01 a D-270): D-02, D-07,
  D-10, D-29 a (identidade: fusão, troca de nome, refundação), D-31, D-59 (W.O. sem gols), D-74, D-75 (artilheiro com 2 fontes),
  D-78/D-139 (jogos de fonte nova que fecham a tabela), D-228 (intervalo = sem data com "data entre ..."), D-245, D-246, D-247,
  D-258 (coluna "Día"), D-259 (jogo suspenso: data do início), D-262 (a D-247 não vale para o vice), D-263, D-266 (fechado por
  falta de prova), D-268.
- Defeitos que as outras coletas repetiram e você deve procurar: linhas que o leitor não entende e somem; "bt"/"lt" gravado como
  W.O. (o certo é vit_m/vit_v); pênaltis e prorrogação; rebaixados a mais ou a menos; rebaixado "sem posição" com número; acesso
  não marcado; punições que não viram ajuste de pontos; data herdada de cabeçalho; ano errado em temporada que cruza o ano; nota
  de várias linhas no jogo errado; jogo repetido e clube com 2 jogos no dia; autores com lixo no nome (cp1252 lido como latin-1:
  \x92, \x93, \x94, \x9a); artilheiro de uma fonte só; título dividido com "vice"; homônimos de outros países e de outras
  cidades juntados; times B, militares e de empresas; nomes de época; jogo anulado contado como W.O.

## Fontes
Use fontes DIFERENTES das da coleta (veja no relatório de cada liga): Wikipédia en/ar/vi/id/ms e a da língua do país, sites das
federações e ligas, Soccerway, transfermarkt, ogol, RSSSF, kooora/goalzz, globalsportsarchive, imprensa. Bloqueiam (403, não
tente): worldfootball, weltfussball, livefutbol, fbref, kicker, fussballdaten, zerozero; footballdatabase.eu no máximo 10
páginas. 1 pedido a cada 2 s, User-Agent "clube-analitico-revisao/1.0 (uso pessoal)", 429 = espere 45 s. Modelos de relatório e
profundidade: docs/revisao/qat-1.md, aus-1.md, uzb-1.md (1ªs revisões da Ásia).

## Confira, em cada competição
Campeões e vices contra uma 2ª fonte (todos); classificações (amostra grande); rebaixados e acessos; datas (D-228); autores e
artilheiros (D-75); clubes (identidade pela D-29 a, homônimos, times B e reservas, nomes de época, coerência com o mesmo clube nas
outras competições do banco); edições abandonadas ou sem campeão (D-31); temporadas de transição (anos com dois torneios).

## Resposta final (curta, em português)
Por competição: números (o que conferiu e quanto bateu), achados por gravidade, os altos (id + uma linha), as perguntas ao
Guilherme com a recomendação; no fim, os defeitos que se repetem e devem ir ao código comum. Caminhos dos CSVs, relatórios e
decisões. No fim, apague SCRATCH/RC6/<PREFIXO>/.
