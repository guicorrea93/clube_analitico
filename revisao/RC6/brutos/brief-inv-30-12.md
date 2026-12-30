# Revisão a fundo do inventário de competições (30/12/2026)

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 30/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar
subagentes. Pedido do Guilherme: revisar o inventário (docs/inventario/) antes de ele virar a base da coleta dos próximos
campeonatos. A coleta pela lista está PARADA até esta revisão fechar.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem C:\c\...: caminhos absolutos do Windows.
- SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Você NÃO corrige nada (só o agente do inventário mexe em docs/inventario/) e NÃO usa git para escrever. Leia o inventário do
  GitHub: `git show origin/main:docs/inventario/<arquivo>` (o disco é igual hoje, mas outro agente pode mexer). O db/futebol.db é
  só leitura. DISCO quase cheio: nada de cópias grandes; temporários com nomes únicos em SCRATCH/RC6/<PREFIXO>/ (apague no fim).
- Scripts que valem guardar: projeto/revisao/RC6/<PREFIXO>/. Cache de páginas: projeto/data/cache/revisao/RC6/<PREFIXO>/.

## O que ler primeiro
- docs/inventario/GUIA-PARA-COLETA.md (os campos, a seção 4 "o que ficou de fora", a seção 5 "partes", a seção 6 "linhas que juntam
  muitas competições"), docs/inventario/ordem-de-importancia.md (as camadas), docs/inventario/COMECE-AQUI.md (as decisões de escopo
  aprovadas pelo Guilherme), docs/coleta/plano-de-coleta.md (o plano único de coleta).
- Os arquivos: competicoes.csv (separador ";": id;pais;escopo;uf;nome;divisao;tipo;inicio;fim;situacao;observacao;fonte;slug;
  parte_de;relacao), ordem-de-importancia.csv (conf;pos_conf;camada;nome_camada;pais;pos_pais;escopo;uf;nome;divisao;tipo;inicio;
  fim;situacao;coleta;slug;id;fonte), subdivisoes.csv, duvidas.md e os *-decisoes.md da sua confederação (o que já foi decidido
  pelo Guilherme ou pela revisão do inventário não se reabre sem prova nova).
- Os pacotes que existem: data/coleta/<slug>/pacote/ (partidas.csv, edicoes.csv). As fichas: coleta/comum*/documentacao/<slug>.md.

## O que conferir (na sua parte)
1. **Coluna "coleta" (temos x falta) contra os pacotes de fato.** Uma linha "falta" cujos jogos JÁ estão num pacote (como grupo,
   fase, turno, antecessora ou parte da série histórica de outra competição) é ALTA: coletar de novo duplicaria jogos. Ex. da
   Oceania: Central League (nzl-2 de 1970 a 2020 e nzl-1 de 2022 a 2026, fase regional), Southern League, NRFL Championship,
   Central League 2 (nzl-2), talvez Canterbury Premiership (= Mainland Premier League?), FootballSouth Premier League, Capital
   Premier e Central Federation League (grupos da nzl-2); na Nova Caledônia, Championnat de Lifou, de Maré e d'Ouvéa = os grupos
   "PH Lifou/Maré/Ouvéa" da ncl-2. Para achar: os nomes de grupo/fase/edição (partidas.csv coluna fase e grupo, edicoes.csv
   nome_oficial e observação) de cada pacote do país contra os nomes das linhas "falta". Para cada caso, a sugestão: parte do pacote
   que já existe (parte_de + slug), linha ligada ao slug, ou competição própria (e então como evitar o mesmo jogo em dois pacotes).
   Também: "temos" sem pacote; slug errado; e os pacotes sem linha no inventário (hoje: arg-copa-superliga, bol-copa-liga,
   bol-torneo-play-off, chi-copa-liga, chi-supercopa, col-supercopa, ecu-supercopa, par-supercopa, per-copa-bicentenario,
   per-copa-liga, per-supercopa, per-torneo-inca, uru-supercopa, ven-supercopa).
2. **Duplicação:** a mesma competição em duas linhas (outro nome, outra época, com e sem patrocinador, a antecessora contada
   duas vezes, a mesma liga com o nome em duas línguas) e partes listadas como competição própria (turno, fase, grupo, liguilla,
   torneio de acesso que é fase da liga).
3. **O que sobra e o que falta:** linhas que deviam estar fora pela seção 4 do guia (base, convite, amistosos, amadoras sem acesso,
   6º nível para baixo, femininas, etc.) e competições importantes que faltam (1ª e 2ª divisão de algum período, copa nacional,
   supercopa, continentais e regionais oficiais).
4. **Sem fonte coletável na frente da lista:** edição em andamento, temporada incompleta, sem fonte de jogos (ex.: KIFF Pro League,
   Kiribati 2026, em 15º na Oceania: só a 1ª fase, 52 jogos sem data que não fecham com a tabela, sem campeão). Marque essas linhas
   para não travarem um lote (sugira a marca: ex. situacao "em andamento" ou "sem fonte").
5. **Os campos:** nível (divisao) e escopo certos para a época; inicio/fim; situacao (ativo, extinto, intermitente); tipo; e se a
   observação bate com a fonte citada (amostra: pelo menos 40 linhas da sua parte abertas na fonte, as de camada 1 a 4 todas).
6. **A ordem (só para o grupo INVR):** ver a seção dele abaixo.

## Formato da entrega
- Achados em SCRATCH/RC6/achados_<PREFIXO>.csv com o cabeçalho de docs/revisao/achados.csv:
  id (<PREFIXO>-001...), competicao (o id da linha do inventário, ou "inventario" se for geral), item (ex.: "coleta: temos x
  falta", "duplicada", "sobra", "falta", "sem fonte", "nível", "escopo", "datas", "situação", "observação", "ordem"), edicao (vazio),
  clube (vazio), o_que_esta_no_painel (o que o inventário diz, citando o arquivo e o id), o_que_a_fonte_diz (a prova, com a URL, e
  "| SUGESTÃO: ..."), fonte (URL), gravidade (alta: causa coleta duplicada, competição importante perdida ou fora de ordem de fase;
  media: campo errado que muda a lista ou a camada; baixa: texto, observação, detalhe), quem_corrige "inventario", situacao aberto
  (ou nao-e-erro quando você confere e está certo, se quiser registrar a prova).
- Perguntas ao Guilherme (o que for regra nova ou mudar a ordem) em SCRATCH/RC6/decisoes_<PREFIXO>.md ("### <PREFIXO>-D1 título",
  Hoje, Opções A/B, Prova com URL, Recomendação, Ids).

## Grupos
- **INVU1: UEFA, países das posições 1 a 28 do ranking do plano** (a ordem das páginas; veja a coluna pos_conf/pais).
- **INVU2: UEFA, países 29 em diante, as continentais da UEFA e os países que não existem mais (URSS, Iugoslávia, Tchecoslováquia,
  RDA).**
- **INVS: CONMEBOL** (inclui os estaduais e regionais do Brasil e da Argentina: o Brasil tem a ordem própria do agente 2, seção 1.2
  do plano; confira só se as linhas e os slugs batem com os 27 estaduais e as Séries).
- **INVF: CAF.** **INVA: AFC.** **INVC: CONCACAF.**
- **INVO: OFC e MUNDO** (comece pelos casos da Oceania do item 1: são o exemplo que motivou esta revisão).
- **INVR: a ordem de importância e o guia, todas as confederações** (não refaça os itens 1 a 5 linha a linha; olhe a lista inteira):
  - A regra do Guilherme: uma competição continental vem antes de uma nacional, ainda mais de uma 2ª divisão nacional. As
    continentais ativas estão na camada 1, mas as continentais EXTINTAS (Recopa/Supercopa Sudamericana, Copa Conmebol, Copa
    Mercosul, Merconorte, Taça das Taças, Copa dos Campeões da Ásia, Copa da UEFA antiga, etc.) caíram na camada 8, atrás das 3ªs
    divisões e das estaduais ativas. Diga se faz sentido e proponha a ordem certa (pergunta ao Guilherme com a recomendação).
  - As intercontinentais e globais (MUNDO: Mundial de Clubes, Intercontinental, Copa Rio, etc.): estão todas? em que ordem?
  - A copa nacional antes da 2ª divisão (camadas 3 e 4): é o que o plano de coleta diz (seção 1)? Os níveis históricos (uma 1ª
    divisão de outra época numa camada certa)? As linhas de conjunto (seção 6 do guia: onde ficam e se travam um lote)?
  - O guia (GUIA-PARA-COLETA.md): claro e sem contradição com o plano de coleta e com as decisões do Guilherme
    (docs/revisao/decisoes-guilherme.md, D-01 a D-270, e o COMECE-AQUI do inventário)? Liste cada contradição.
  - Diga, no fim, se o inventário está pronto para ser a base da coleta, ou o que falta.

## Resposta final (curta, em português)
Quantas linhas olhou; achados por gravidade e por tipo (coleta temos x falta, duplicada, sobra, falta, sem fonte, campos, ordem);
os altos um a um (id + uma linha); as perguntas ao Guilherme com a recomendação; e o seu parecer: a sua parte está pronta para a
coleta? Caminhos dos CSVs e das decisões. No fim, apague SCRATCH/RC6/<PREFIXO>/.
