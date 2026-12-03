# Revisão — Campeonato Argelino (`alg-1`)

Revisão da 4ª rodada (grupo AFA), 03/12/2026. Ids `ALG1-001` a `ALG1-006` (entrega em `achados_AFA.csv`).

**Resumo.** Os 64 campeões batem com a Wikipédia fr e en, e as datas estão certas (a liga que inaugurou o acerto de
ano). Dois vices errados e visíveis no site: 2019/20 (é o MC Alger, pela média de pontos) e 1999/00 (é o MO
Constantine). A Wikipédia fr traz os 16 jogos que faltam nas rodadas copiadas de 1974/75 e 1975/76.
Achados: 2 altos, 2 médios, 2 baixos.

## A. Edições e títulos
- Conferido: 64 edições; campeão contra a fr ("Bilan par année", com vice e 3º) e a en; vice contra as duas.
- **ALG1-001** (2019/20): a federação fechou pela média de pontos (o próprio pacote diz); a en (team2 = MC Alger;
  Liga dos Campeões 2020-21 para CR Belouizdad e MC Alger) e a fr dão o MC Alger vice; o pacote ordena por pontos e
  dá ES Sétif.
- **ALG1-002** (1999/00): MO Constantine e MC Oran com 38; en (lista e tabela), fr (lista e artigo) e o confronto
  direto (2-0 e 0-0 para o MOC) dão o MOC vice; só a tabela da RSSSF põe o MC Oran.
- 1993/94 (três clubes com 35): a fr por temporada põe a JS Kabylie em 2º, mas a lista fr, a en e a RSSSF dão a JS Bordj
  Ménaïel: ok. 1962/63 e 1963/64 (fase final): ok.
- Fontes: https://fr.wikipedia.org/wiki/Bilan_par_ann%C3%A9e_du_championnat_d%27Alg%C3%A9rie_de_football ;
  https://en.wikipedia.org/wiki/List_of_Algerian_football_champions

## B. Classificação
- Conferido: 60 edições contra o artigo da temporada na fr (955 linhas): só 8 idênticas, porque a fr tem outros gols
  pró/contra em quase todo ano de 1964/65 a 1998/99 (o mesmo problema "jogos x tabela" que a coleta já registrou).
  Pontos 3-2-1 até 1985/86, 2-1-0 até 1994/95: aplicados certo.
- **ALG1-004**: linhas trocadas pelos números dos jogos ficaram fora de ordem (1967/68, 1981/82; também tun-1 1990/91).

## C. Jogos
- Totais: pacote 15.210 = banco; painel 15.196 (14 sem placar: vitórias "bt", já em PN4-014). Local = site.
- Placares: tabelas de confrontos da fr em 63 edições (1962/63 a 2025/26): 14.175 de 15.235 células iguais; as
  diferenças se concentram onde o nome foi mal ligado pelo meu script (1979/80, 1983/84, 1987/88, 2004/05, 2008/09);
  2006/07 a 2025/26 quase 100%. Transfermarkt 2005/06, 2010/11, 2015/16, 2020/21, 2024/25 (~1.030 jogos sem o MC
  Alger, que o script não ligou): 3 placares diferentes (2020/21) e ~16 datas diferentes. Nenhum ano trocado.
- **ALG1-003**: a fr traz os 8 + 8 jogos verdadeiros das rodadas copiadas de 1974/75 e 1975/76 (lista no CSV).
- **ALG1-005**: datas inexistentes (1963-11-31 em 7 jogos; 2010-11-31) e as rodadas 3 a 5 de 1965/66 no mesmo dia
  (erro da página da RSSSF). Replays de 2004/05: TUN1-003.

## D. Artilheiros
- 58 edições; o leitor aceita artilheiros empatados (6 edições com mais de um). Não conferido a fundo.

## E. Clubes e escudos
- 81 clubes; nomes únicos no banco. Reforma de 1977: JE Tizi Ouzou/JS Kawkabi = JS Kabylie, MP Alger = MC Alger,
  CM Belcourt = CR Belouizdad, MP Oran = MC Oran, EP Sétif = ES Sétif: um cadastro em todas as épocas (confere com as
  tabelas da fr, que usam os nomes da época). Hamra Annaba x USM Annaba separados (decisão da coleta, mantida).
- Escudos: 56 de 81, todos certos; 25 sem (**ALG1-006**), entre eles o campeão de 1963/64.

## F. Painel
- Telas no site: História/Pódio, Classificação de 2019/20 e de 1962/63, Resumo de 1999/00, Jogos de 1974/75, Por
  clube JS Kabylie. Sem erro de JavaScript; os vices errados de 1999/00 e 2019/20 aparecem no Pódio e no Resumo.

## Perguntas ao Guilherme
- **D-AFA-03**: aceitar a Wikipédia fr para os 16 jogos de 1974/75 e 1975/76.
