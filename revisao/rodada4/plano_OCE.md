# Plano de correção — grupo OCE (03/12/2026)

## coleta-oceania
1. `coleta/ncl-1/ler.py` linhas() / `edicoes.py` (trecho de 1998): **NCL1-001** (alta, final de 1998). Fonte: RSSSF newcal98 + Wikipédia fr.
2. `coleta/comum-oceania/rsssf_oce.py` _linha_de_data(): **FIJ1-002** (datas "[... ?]", 7 ligas). Reimportar as 9 ligas e comparar. Avisar os outros agentes (mesmo trecho nos rsssf_*.py).
3. `coleta/sam-1/explicacoes.py` CONSERTA_TEXTO / `ler.py`: **SAM1-001** (excluídos fora da tabela: 2009/10, 2018, 2024); `importar.py`: **SAM1-002** (tabela somada de 2024, se o Guilherme aprovar OCE-D6).
4. `coleta/png-1/explicacoes.py` CORRIGE: **PNG1-001** (replay de 2014, Wikipédia en + ogol); `clubes_png.py`: **PNG1-002** (depois de OCE-D1), **PNG1-003** (pesquisa).
5. `coleta/fij-1/explicacoes.py`: **FIJ1-001** (jogos repetidos de 2004).
6. `coleta/ncl-1/explicacoes.py` CORRIGE: **NCL1-002** (2001, abandonado e replay).
7. `coleta/nzl-1/clubes_nzl.py`: **NZL1-001**, **NZL1-002** (depois de OCE-D2).
8. `coleta/nzl-1/ler.py` _wiki_regional(): **NZL1-003** (datas do ogol, 2025).
9. `coleta/tah-1/explicacoes.py` CORRIGE: **TAH1-001**; `coleta/nzl-1/explicacoes.py` CORRIGE: **NZL1-004**.

## banco-painel
1. `baixar_escudos.py` / mapa ESCUDOS: **NZL1-005** (escudos que faltam nas 9 ligas, começando pelos campeões), **SOL1-001** (Kula repetido), **VAN1-001** (Spirit 11, Uripiv, Torba United), **SAM1-004** (Central United, Moaula).

## Fechar como nao-e-erro
NZL1-006, SAM1-003, SOL1-002.
