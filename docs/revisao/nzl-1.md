# Revisão — Campeonato Neozelandês (nzl-1)

Data: 03/12/2026 (4ª rodada, grupo OCE). Revisor: subagente OCE. Nada foi corrigido.

**Resumo:** pacote, banco, painel local e site batem (55 edições, 7.480 jogos, 727 linhas de classificação). Campeões e vices
das 55 edições e 29 de 30 placares de final conferem com a Wikipédia fr; 442 de 449 linhas de tabela conferem com a Wikipédia en.
Achados: 2 médios (clubes duplicados: Tauranga City, Takapuna), 3 baixos (datas de 2025, finais sem data/prorrogação, escudos) e 1 nao-e-erro.

## O que é a 1ª divisão em cada época (conferido)
National Soccer League 1970-1992 (pontos corridos, campeão = 1º); Superclub 1993-1995 (ligas regionais + fase nacional + mata-mata);
Summer Soccer League 1996-1997/98; NISL/SISL + final em 1999; National League 2000-2003; NZFC/Premiership 2004/05-2020/21 (liga +
mata-mata; campeão = Grand Final, salvo 2019/20, declarado); 2004 e 2021 sem campeão (fora, decisão de 23/11); National League
2022-2025 (ligas regionais Northern/Central/Southern + fase nacional + Grand Final). O texto da competição no banco diz isso certo.
Desde 1993 o campeão é o da final (o 1º da fase de liga vai na observação), como na lista oficial e na RSSSF.

## A. Edições e títulos
- 55 edições x Wikipédia fr (palmarès com vice e placar): 55/55 campeões e vices iguais. Finais: 29/30 placares iguais; 2024 a fr dá
  3-2, mas a RSSSF e a Wikipédia en dão 1-2 após prorrogação (NZL1-006, nao-e-erro).
- Finais sem data (1993, 1994, 1996, 1996/97, 1997/98, 2001, 2003) e prorrogação não anotada (1993, 2012/13, 2015/16, 2024): NZL1-004.

## B. Classificação
- Pontos da classificação = V×pv + E×pe + ajuste em todas as 727 linhas.
- Tabelas da Wikipédia en (Sports table, 1970-2020/21) x tabelas da RSSSF no pacote: 442/449 iguais; as 7 diferentes são 1992
  (já explicado no recado: classificação pela Wikipédia) e casamentos de nome do script.
- 2025 Northern League: a soma dos jogos do pacote fecha com a tabela da RSSSF (12/12 clubes).

## C. Jogos e datas
- Placar x ogol (2004/05-2025, calendários que a coleta baixou): 1.371 de 1.391 jogos casados iguais. As 20 diferenças: 18 são jogos do
  "Auckland FC Reserves" em 2025 em que o ogol traz outro placar, mas a Northern League do pacote fecha com a RSSSF (o ogol parece ter
  outro torneio); 1 vitória dada (2013/14) e 1 par duplicado. Amostra antiga (1970-2003): só tabelas (acima); não achei fonte
  independente jogo a jogo para 1970-1995 (o ultimatenzsoccer.com não abriu as páginas da liga).
- Varredura: 1993 e 2001 com "Final preliminar" depois da "Final" porque a final não tem data (NZL1-004); 9 casos de clube com 2 jogos
  no mesmo dia em 1999/2000 (como está na RSSSF, rodadas com jogos atrasados).
- 2025: 132 jogos da Northern League sem data; o ogol tem 102 deles com o mesmo placar (NZL1-003).

## D. Gols
- Autores só de 1993-2007/08 (2.888), como diz o recado. Não conferido contra outra fonte (sem fonte em lote).

## E. Clubes e escudos
- **NZL1-001** Tauranga City United (2001-03) e Tauranga City (2024-25) são o mesmo clube (Wikipédia en). **NZL1-002** Takapuna City
  (1981) = Takapuna (2022-23).
- Fusões já decididas (Mount Wellington, Wellington United, Waikato FC x WaiBOP x Hamilton Wanderers): não reabertas. Obs.: o painel
  mostra o mesmo escudo para Waikato FC e WaiBOP United (é o mesmo clube rebatizado? fica a nota, sem achado).
- Nenhum nome colide com clube de outro país no banco. País NZL, OFC, bandeira ok.
- Escudos: 44 de 101 (NZL1-005, grupo todo); faltam campeões como Mount Wellington, Waitakere City, North Shore United.

## F. Painel
- Site = arquivo local (md5 igual). Telas vistas: Pódio (ok, nomes longos cortados com "..."), Classificação 2025.

## O que não deu para conferir
Datas e placares de 1970-1995 jogo a jogo (só tabelas); autores dos gols; datas das finais antigas.

## Perguntas ao Guilherme
- Juntar Tauranga City United com Tauranga City e Takapuna City com Takapuna? (recomendo sim; regra do plano 2.2)

Fontes: https://fr.wikipedia.org/wiki/Championnat_de_Nouvelle-Z%C3%A9lande_de_football ; Wikipédia en das temporadas
(data/coleta/nzl-1/wikipedia/) ; https://en.wikipedia.org/wiki/Tauranga_City_AFC ; https://en.wikipedia.org/wiki/Takapuna_AFC ;
https://www.rsssf.org/tablesn/nz2024.html ; scripts em revisao/OCE/ (ogol_x_pacote.py, nzl_wiki_tabelas.py, datas_faltando.py).
