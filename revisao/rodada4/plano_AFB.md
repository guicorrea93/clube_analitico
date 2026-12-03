# Plano de correção — grupo AFB (rsa-1, nga-1, gha-1, cmr-1), 03/12/2026

## coleta-africa
1. `coleta/nga-1/clubes_nga.py` REGRAS + `coleta/nga-1/explicacoes.py` CONSERTA_TEXTO (nig95:19) + `importar.py` (parar com campeão não
   reconhecido): **NGA1-001** (alta, no ar: 1985, 1995, 1998). Fonte: RSSSF nigchamp + Wikipédia en NPFL. Depois da D-AFB-03 (vice 1995).
2. `coleta/gha-1/edicoes.py` (hist de 1969 e 1970) + `importar.py` classificacao: **GHA1-001** (alta, no ar: Upper League; vice 1969).
   Fonte: RSSSF ghahist.
3. `coleta/<slug>/wiki_tabelas.py` campeoes() + `importar.py` de rsa, nga, gha, cmr (e tan, ang, cod, sdn, mli): **NGA1-003** (campeão em
   duas fontes). Fontes: Wikipédia en NPFL e South African Premiership; fr Ghana e Cameroun. Rodar antes da próxima liga.
4. `coleta/comum-africa/rsssf_africa.py` _linha_de_data() e _RODADA: **RSA1-009** (datas de replay, "?", estádio, nota; cmr 2022
   "Intermediate Half-Round"). Reimportar as ligas da África e comparar os totais (regra 2.3 do plano). Junto, `_autores()`: **RSA1-008**.
5. `coleta/rsa-1/ler_rsssf.py` (ano por edição, como o ANO_UNICO do cmr-1): **RSA1-001** (2019/20). Fonte: Transfermarkt SFA1 2019.
6. `coleta/nga-1/edicoes.py` FIM_PADRAO ("Second Division Playoff"): **NGA1-002** (1998).
7. `coleta/rsa-1/clubes_rsa.py` REGRAS: **RSA1-002**, **RSA1-003**, **RSA1-004** (depois da D-AFB-02 a, b, c);
   `coleta/cmr-1/clubes_cmr.py`: **CMR1-001** (depois da D-AFB-02 d).
8. `coleta/rsa-1/explicacoes.py` CORRIGE: **RSA1-005** (mando 2008/09). `coleta/nga-1/explicacoes.py` CORRIGE: **NGA1-004** (ano 2010/11).
9. `coleta/rsa-1/importar.py` classificacao(): **RSA1-006** (Royal AM excluído). `coleta/rsa-1/ler_rsssf.py`: **RSA1-007** (rodadas).
10. `coleta/cmr-1/ler_rsssf.py` campeoes(): **CMR1-002** (vices 1975/76, 1976/77). `coleta/cmr-1/edicoes.py` fases: **CMR1-003** (3º lugar).
11. Só depois de uma 3ª fonte (footballdatabase.eu/soccerway): **CMR1-004** (datas cmr 2017, 2018; nga 2008/09).

## banco-painel
1. `gerar_dashboard_v2.py` (ED: vice/terceiro só com campeão) e `painel/index.html` (pódio): **GHA1-002**.
2. `baixar_escudos.py` PAGINAS: **RSA1-010** (18 campeões sem escudo).

## Fechar como nao-e-erro
RSA1-011 (vice 1997/98 certo).
