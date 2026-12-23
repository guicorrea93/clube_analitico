# Revisão: 3º nível colombiano (`col-3`, Categoría Primera C)

Revisor COL3, 23/12/2026 (1ª revisão). Pacote `data/coleta/col-3/pacote/` do commit 30414096 ("Coleta 3º nível colombiano
(col-3): 23 edições"), que é o último do pacote. A competição não está no banco local (`db/futebol.db`, só leitura) nem no
site (`https://clubeanalitico.pages.dev/dados/col-3.js` devolve a página inicial): sem telas (bloco F). Teste de carga OK
nos dois testes (23 edições, 4 jogos, 19 clubes novos; aviso: 1 sem cidade, o Corpach).

**Resumo.** É mesmo a Primera C: o 3º nível, criado em 1991 junto com a Primera B, amador (Difútbol), com acesso de
1992 a 2002, sem acesso de 2003 a 2010, parado de 2011 a 2020 e de volta, amador, de 2021 a 2026. Os campeões batem
com o Historial da Wikipédia es (que a coleta não usou antes de 2021) em 22 das 23 edições; a exceção é 2000. Os vices
batem em 17 de 23. O que mais pesa: faltam 1992 e 2002, que a es dá com fonte da época e que o acesso
confirma no próprio banco; o campeão de 2000 provavelmente é o El Cerrito, não o Chicó; o vice de 1991 é o time B do
Dinastía; e as tabelas de 2003 e 2007 que a página traz não entraram. 13 achados (COL3-001 a 013): 2 altos, 5 médios,
4 baixos e 2 `nao-e-erro`; 2 decisões (COL3-D1 e D2).

## Fontes usadas (a base da coleta é a lista da RSSSF `col3champ.html` e as fichas da es de 2021-2026)
- **Wikipédia es "Categoría Primera C"** (Historia e "Historial de campeones" 1991-2026, com campeão, vice, sede e
  referências do El Tiempo, da Difútbol e da imprensa local): `data/cache/revisao/COL3/`.
- **Wikipédia en "Categoría Primera C"** (baixada; sem lista melhor que a es).
- **Páginas anuais da RSSSF** que a coleta já tinha (`data/coleta/col-1/rsssf/`): o 3º nível só aparece em col00, col03 e
  col07, e os acessos aparecem nas páginas da Primera B (col96 "Promoted from Primera C: Cooperamos Tolima"; col01 com a
  lista de clubes de 2001).
- **Banco local:** a col-2 de 1991 a 2004, para ver quem subiu.
- El Tiempo (eltiempo.com/archivo) responde 403 e o archive.org não abre por aqui. As referências do El Tiempo foram
  lidas pela citação da es (título e data), não pelo texto.

## O que é a competição e se é o 3º nível
- Pela es, a Primera C foi criada em 1991 "de forma simultánea a la Primera B" (em 1991 chamada de "Segunda División"),
  com times amadores e reservas dos profissionais. Não deu acesso em 1991; houve acesso de 1992 a 2002; de 2003 a 2010 foi
  só amadora, organizada pela Difútbol. Não é a Primera B antiga: a Primera B começa em 1991 e está na col-2 do banco
  desde a 1ª temporada. A RSSSF diz o mesmo ("Until 2002 the champions promote to Second Level"; col96: "Primera C is
  amateur as opposed to the professional Dimayor").
- 2021-2026: torneio nacional amador da Difútbol, sem acesso (a Dimayor não aprovou). É o 3º nível de fato; a es chama a
  C1 de 2027 de "Tercera categoría". Está certo no escopo, com a observação de "sem acesso".
- COL3-009 (baixa): a observação "até 2002 o campeão subia" precisa de duas correções. Em 1991 não houve acesso, e
  quando o campeão era um time B, a vaga foi vendida a outro clube (Fiorentina 1993, Deportivo Samarios 1994, Atlético
  Buenaventura 1997, Palmira 1999; todos na col-2 do banco, menos o Palmira, que não está na lista parcial de 1999).

## Bloco A — edições e títulos
- **Conferido:** campeão e vice das 23 edições contra o Historial da es (2021-2026 também contra as fichas da coleta),
  e o campeão contra a col-2 seguinte do banco (de 1992 a 2002).
- **Resultado:** campeões 22 de 23 iguais (2000 diverge). Vices 17 de 23: em 4 a es dá outro clube (1998, 2000, 2001 e
  2004); em 2 o nome é o mesmo, mas a identidade é outra (1991 Dinastía "B"; 1996 Milán do Valle, não de Bogotá).
- **Achados:**
  - COL3-001 (alta, D1) 1992 e 2002 faltam: a RSSSF diz "not played". A es dá Deportes Quindío B / Ferro Club (1992,
    El Tiempo) e Expreso Rojo / Once Caldas B (2002, Difútbol). **Prova nova:** a Fiorentina de Florencia, que comprou a
    vaga do Quindío B, está na col-2 de 1993 do banco, e o Expreso Rojo está na col-2 de 2003.
  - COL3-002 (média, D1) 2005 falta: a es dá La Tebaida FC / Ipiales FC, mas só com um blog local como fonte.
  - COL3-003 (alta, D2) 2000: o pacote tem Chicó FC campeão (RSSSF, numa página feita antes do fim do torneio). A es dá o
    El Cerrito, que está na Primera B 2001; o Chicó entrou na B comprando uma vaga.
  - COL3-004 (média, D2) vices divergentes: 1996 (Milán: Bogotá x Valle), 1998 (Deportivo Junior de Bogotá x Junior B),
    2000 e 2001 (a RSSSF repete o Real San Jorge; a es dá Atlético Bucaramanga B e Deportivo Pereira B) e 2004 (Compensar x
    Escuela Carlos Sarmiento).
  - COL3-008 (baixa): `coleta/col-3/explicacoes.py` é cópia do da col-2. O relatório da coleta traz, em 1991, 1995, 1997,
    1999, 2000 e 2008, divergências da Primera B (Girardot x El Cóndor, Copa Premier, hexagonal col95).
  - COL3-010 (baixa): o formato "sem jogos (só a tabela final)" aparece em edições sem tabela.
- **D-31:** está certo. As edições que a RSSSF dá como não jogadas não entram e não têm vice. Se a D1 for B, 1992 e
  2002 entram com campeão e vice das fontes.

## Bloco B — classificação
- **Conferido:** as três páginas da RSSSF com o 3º nível (2000, 2003 e 2007) contra o pacote; a varredura do pacote
  (`revisao/COL3/varredura_pacote.py`).
- **Achados:**
  - COL3-006 (média) 2007: a tabela final do "Championship Playoff" (3 jogos cada; Boca 7, Alianza Llanos 4, Once Caldas
    2, Santa Fe 2) e as dos grupos A e B não entraram, por serem tabelas sem gols. A classificação ficou com 1 jogo por
    clube; a fase aparece como "Fase única", grupo "B".
  - COL3-007 (média) 2003: a tabela do torneio final em Manizales (Once Caldas 9, Millonarios 4, Esc. Carlos Sarmiento 2,
    Expreso Rojo 1) não está no pacote, embora o relatório diga que está.
- **Ok:** 2000 sem classificação está certo. A página só tem a 1ª rodada do grupo A da semifinal ("Group B did not start
  yet"), e o campeão não está nesses jogos; os 4 clubes que jogaram vão para a lista "jogaram nesta edição" (D-38).

## Bloco C — jogos e datas
- Os 4 jogos (2000: Corsupia 0-1 Millonarios B e Cerrito 0-2 América B, em 05/11; 2007: Once Caldas 0-0 Santa Fe e Boca
  Juniors 4-2 Alianza Llanos, em 12/12) batem com a página da RSSSF. Não há fonte independente com jogos de 1991-2010; a
  es de 2021-2026 tem centenas de jogos amadores, que ficaram fora por decisão da coleta (registrada no recado). Varredura:
  nada além do esperado em 2000 (classificação vazia) e em 2007 (a ordem segue os 2 jogos; ver COL3-006).

## Bloco D — gols e artilheiros
- Sem artilheiros e sem autores. Pela D-75 está certo: nenhuma fonte tem artilheiro da Primera C dessas edições
  (COL3-013, `nao-e-erro`).

## Bloco E — clubes
- **Conferido:** os 35 clubes contra o banco (`revisao/ECU3/clubes_banco.py col-3 COL`: 16 já existem, 19 são novos e
  nenhum novo é cópia de um do banco) e as identidades do item 7 do recado.
- **Achados:**
  - COL3-005 (média) 1991: o vice é o Deportes Dinastía "B" (es). O pacote liga ao Dinastía profissional, que jogou a
    Primera B de 1991 e 1992 (o mesmo clube em duas divisões no mesmo ano).
  - COL3-011 (baixa) Uniautónoma: o vice amador de 2026 está ligado ao Uniautónoma profissional (col-1 2014-2015). A es
    linka outro artigo; é preciso conferir a continuidade.
- **Ok (COL3-012, `nao-e-erro`):** Chicó FC = Boyacá Chicó (o banco já liga "Bogotá Chicó" e "Manpower Chicó" de 2003);
  Corpereira = Deportivo Pereira (reservas) (a es diz "Deportivo Pereira B"); Ferroclub = Santa Rosa de Cabal FC (a es diz
  "Ferro Club" de Risaralda, e o Santa Rosa está na col-2 de 1995; a RSSSF diz Bogotá); Unión Magdalena (reservas) em
  1993, com o Deportivo Samarios (que herdou a vaga) separado, como manda a D-29 a. Os times B como "(reservas)" seguem
  a col-2.

## Perguntas ao Guilherme (`decisoes_COL3.md`)
- **COL3-D1:** 1992, 2002 e 2005 entram? Recomendação B: entram 1992 e 2002 (fonte da época e acesso confirmado no
  banco); 2005 fica fora.
- **COL3-D2:** campeão de 2000 e os vices divergentes. Recomendação B: El Cerrito campeão em 2000, sem vice, com o Chicó
  na observação; os outros vices ficam como estão, com nota.

## Arquivos
Scripts e saídas em `revisao/COL3/` (e `revisao/ECU3/clubes_banco.py`, `baixar.py`, que servem às duas); páginas em
`data/cache/revisao/COL3/`; achados em `SCRATCH/RC6/achados_COL3.csv`; teste de carga em `SCRATCH/RC6/COL3/carga_*.txt`
(os bancos de teste foram apagados).
