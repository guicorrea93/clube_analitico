# Plano de correção do Sueco (`swe-1`), 1ª revisão (16/12/2026)

Tudo é da coleta Europa (o banco local = o pacote; a liga não está no site). Ordem: gravidade, tamanho e custo.

## coleta/swe-1/copa.py
1. **SWE1-001** (alta) 1919: título de seção com `<ref>` ("===Semifinaler<ref ...>===") que o regex não lê; tirar as refs
   antes de achar as seções. A classificação de 1919 se refaz sozinha.
2. **SWE1-015** (baixa) 1905: a nota `nr=<ref>` do Örgryte x IK Vikingen vira observação.

## coleta/swe-1/importar.py
3. **SWE1-002** (media) 1991 e 1992: `ULTIMA_FASE` com o "Grupo do título" (D-74), com o filtro da 1ª fase em "Fase regular".
4. **SWE1-003** (media) 1991 e 1992: rodada a rodada sem o bônus na 1ª fase.
5. **SWE1-005** (media) `CORRIGE_OGOL` e `PENALTI_VENCEDOR`: 4 placares do play-off (1984 e 1989).
6. **SWE1-004** (media) bloco do play-off: ordem pela fase alcançada (D-02), números conforme a SWE1-D1.
7. **SWE1-006** (media) `DECIDIDOS`: 2004 GIF Sundsvall 3-0 Örgryte (awd).
8. **SWE1-007** (media) `PUBLICADOS_CONFIRMADOS`: 1943/44 e 1953/54 (e o texto da seção 9 em documentar.py).
9. **SWE1-008** (media) `CORRIGE_OGOL`: as 84 datas de `revisao/SWE1/datas_erradas.txt`; `datas_rsssf()` lendo o cabeçalho
   de dois dias (RC5-129 herdado). Fonte nova: transfermarkt (e o football-data, que a coleta já tem).
10. **SWE1-011** (media) `COPA_ANULADOS`: 1905 Gefle IF x IK Stjärnan de 27/08.
11. **SWE1-012** (baixa) 1915: descartar Sleipner x IFK Stockholm de 06/09.
12. **SWE1-013** (baixa) `ARTILHEIRO_CERTO["2026"]`: Paulos Abraham (Hammarby IF), 18.
13. **SWE1-014** (baixa) 1933/34: números apagados do Malmö FF na observação.

## coleta/comum-europa/clubes_swe.py
14. **SWE1-009** (media) IF Svithiod (Helsingborg) separado do IF Swithiod (SWE1-D2 b).
15. **SWE1-010** (media) IF Gothia de 1917 = Kalmar FF (SWE1-D2 a).
16. **SWE1-016** (baixa) cidades da copa onde a fonte disser.

## Fonte nova (opcional)
- transfermarkt: as datas de 1924/25, 1925/26 e 1927/28 (396 jogos, placares iguais aos do pacote).

Depois: `importar.py`, `testar_carga.py`, `documentar.py` e o recado. A liga só entra no site depois do conserto do alto (regra
de 16/12).
