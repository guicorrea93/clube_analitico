# Plano de correção — grupo SAC (7 copas da América do Sul), 03/12/2026

Ordem: gravidade x tamanho x custo. Fontes novas: Wikipédia es das edições (cache em data/cache/revisao/SAC/ed_es_*.json) e a ESPN que a coleta já tem.

## coleta-sulamerica

### coleta/comum-sulamerica/copa_rsssf.py (vale para as 7 copas)
1. PARCOPA-001 (alta): classificação calculada põe o vencedor da "Disputa do 3º lugar" em 3º (hoje ignora). Corrige par-copa 2023 e 2024; reconferir chi-copa 1958 e 1959.
2. CHICOPA-002 e VENCOPA-001 (media): não herdar a data do título/início de intervalo para fases sem data; data vazia (ou a da ESPN, quando ligada). 146 jogos (chi) + 164 (ven).
3. ARGCOPA-003 (baixa): no _casar_espn, listar os jogos com mesmos clubes e data ±1 e placar diferente (hoje somem). Rodar de novo e decidir cada um com a Wikipédia es.

### coleta/chi-copa/importar.py
4. CHICOPA-001 (alta, decisão): edição 1983 = Copa Polla Gol 1983 (seção da Polla Gol na chile83; Wikipédia es "Copa Polla Gol 1983"), vice O'Higgins.
5. CHICOPA-003 (media): pênaltis 5-4 da U. de Chile na semifinal de 2012/13 (17/04/2013); desempates de 2011, 2023 e dos confrontos antigos da lista (revisao/SAC/penaltis.py).
6. CHICOPA-005 (baixa): ordem das fases de 2012/13.
7. CHICOPA-004 (baixa): observação da divergência dos pênaltis da final de 1994.

### coleta/ven-copa/importar.py
8. VENCOPA-002 (alta, decisão): vice de 1971.
9. VENCOPA-003 (baixa): classificação das 7 edições "só tabela" a partir de tabelas_publicadas.csv.

### coleta/arg-copa/importar.py
10. ARGCOPA-001 (media): 3 placares (2013/14, 2018/19, 2022) por trocas/correção com motivo.

### coleta/col-copa/importar.py e clubes_copa.py
11. COLCOPA-001 (media): 5 placares (2014-2018).
12. COLCOPA-002 (media): pênaltis de 2008 (Junior x Envigado, 6-5 Envigado); conferir 2021 Jaguares x Barranquilla.
13. COLCOPA-003 (media, decisão): Depor FC = Atlético FC de Cali.
14. COLCOPA-004 (baixa): data da volta da final de 2017 (08/11/2017) e oitavas de 2011.

### coleta/ecu-copa/importar.py e clubes_copa.py
15. ECUCOPA-001 (media): ano 2019 nos 62 jogos de abril a novembro da edição 2018/19.
16. ECUCOPA-002 (media): Liga de Cuenca = LDU de Cuenca.

### coleta/par-copa/importar.py e clubes_copa.py
17. PARCOPA-002 (baixa): regex "Third Place (Playoff|Match)".
18. PARCOPA-003 (media): Atlético 3 de Febrero = 3 de Febrero (Ciudad del Este); revisar o nome "3 de Febrero FBC".

### coleta/uru-copa/importar.py
19. URUCOPA-001 (baixa): conferir 2 placares de 2025 com 3ª fonte.

## banco-painel

### painel/index.html e gerar_dashboard_v2.py
1. CHICOPA-006 (media): "Pontuação histórica"/Corrida/aproveitamento nas copas (é o CB-013 nas 7 copas novas).
2. ARGCOPA-002 (media): pódio sem 1º/2º quando a edição não tem campeão (arg-copa 1970).
