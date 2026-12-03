# Plano do grupo CL4 (clubes e países, 03/12/2026)

Ordem: gravidade x tamanho do erro x custo. Ids em SCRATCH/achados_CL4.csv. Fontes em SCRATCH/fontes_CL4.md.

## coleta-brasil (14)
1. coleta/bra-rs-1/importar.py (nomes da RSSSF por ano)
   - CL4-009 (alta, no ar): "SÃO PAULO-RS" (campeão de 1933) -> juntar no São Paulo-RS (id 206).
   - CL4-018: Botafogo-RS -> Botafogo de São Gabriel (1936) e Botafogo de Três de Maio (1986).
2. coleta/bra-pe-1/clubes_pe1.py
   - CL4-008 (no ar): '16927' e '66985' em DE_OUTRAS_COLETAS (viram Vitória-PE e Paulistano-PE).
   - CL4-007: MANUAL_DB['18915'] = 'Ferroviário do Recife' (+ registro comum data/coleta/comum/clubes_ogol.json).
3. coleta/bra-rj-1 (nomes por ano)
   - CL4-010: Carioca 1987-1992 -> "AA Cabofriense" (volta do CL-009).
   - CL4-011: "Barra" 1995 -> "Barra FC" (Teresópolis).
   - CL4-027: "Bangu x Bangu" 1991 (1º turno, Grupo B).
4. coleta/bra-ce-1: CL4-012 (Esporte Limoeiro = EC Limoeiro).
5. coleta/bra-pr-1: CL4-013 (Sport Campo Mourão), CL4-019 (Bela Vista de Curitiba x Bela Vista do Paraíso).
6. coleta/bra-pa-1: CL4-020 (Internacional de Belém x de Alenquer).
7. coleta/bra-go-1: CL4-021 (Independente 1948 x 1974), CL4-038 ("Botafogo/BA" -> "Botafogo de Buriti Alegre").
8. Sistemático, depois dos pontuais: CL4-022 (485 clubes sem cidade; ler a cidade do cabeçalho da RSSSF em todos os
   estaduais; lista em revisao/CL4/lista_bra_sem_cidade.txt). Fonte: páginas já guardadas em data/coleta/bra-*-1/rsssfbrasil/.

## coleta-europa (7)
1. coleta/aut-1/importar.py + coleta/comum-europa/clubes_aut.py
   - CL4-023 (alta, no ar): SVS Linz com 54 jogos em 1960/61-1963/64 (jogos do LASK na matriz). Fonte: wikitext guardado.
   - CL4-037: nomes da RSSSF de 2019/20 trocados entre LASK e Red Bull Salzburg.
2. coleta/comum-europa/clubes_cyp.py: CL4-014 ("Omonia" -> "Omonia Nicosia"), CL4-024 (APOEL de 1978/79 casado com o Apollon).
3. coleta/comum-europa/clubes_tch.py: CL4-015 ("DFC Prag" -> "DFC Praga").
4. coleta/comum-europa/clubes_fra.py: CL4-017 (FC Nancy x AS Nancy-Lorraine), depois da D-CL4-01.
5. coleta/gdr-1: CL4-036 (guardar calendários do ogol para os escudos).

## coleta-sulamerica (2)
1. coleta/ven-copa (nomes da RSSSF): CL4-025 (UCV Aragua e UA Aragua juntados).
2. coleta/col-1 (Wikipédia es 1971): CL4-026 (Santa Fe x Santa Fe).

## coleta-concacaf (2)
1. coleta/comum-concacaf (baixar_ogol): CL4-035 (guardar calendários do ogol de hai, jam, pan, sur, tri, cuw e can: hoje
   0% a 4% de escudos). Vale para as próximas ligas (plano 2.1).
2. Dicionário de clubes do sur-1: CL4-006 ("Nautico" -> "Nautico de Paramaribo").

## banco-painel (12)
1. baixar_escudos.py (arquivo) + gerar_dashboard_v2.py (escudos, cores_auto): CL4-001 (chave do escudo sem colisão; teste
   que pare quando dois nomes derem o mesmo arquivo). Resolve CL4-002 a CL4-005 de uma vez (com a D-25 e para o Olimpia).
2. baixar_escudos.py (descobrir_ogol, descobrir_espn) + data/escudos/*.json: CL4-030 (Sanjoanense; limpar entradas sem
   clube), CL4-031 (USAC e Universidad com o escudo do UCR). Ler só o cache da competição de cada clube.
3. baixar_escudos.py (PAGINAS, SEM_ESCUDO, ERRADOS): CL4-032 (Dukla Praga), CL4-034 (São Caetano EC), CL4-033 (escudos do
   sucessor; depois da D-CL4-02).
4. Carregador do banco: CL4-016 (cadastro órfão "Evian" e outros 49 sem jogos), CL4-028 (Mônaco sem confederação UEFA).
