# Plano de correção da tha-1 (THA1, 16/12/2026) — coleta Ásia

Tudo da coleta Ásia, menos a bandeira (agente 1). A tha-1 está no banco local (igual ao pacote) e não está no site: nada no ar.

## 1. Depois das decisões do Guilherme (coleta/tha-1/clubes_tha.py)
1. **THA1-001** (alta, D1) Royal Thai Air Force x Uthai Thani: REGRAS linha 114, CLUBES, CIDADE_POR_ANO linha 104.
2. **THA1-004** (média, D4) Sisaket: POR_ANO linhas 175-176, REGRAS linha 132, CLUBES linha 86.
3. **THA1-002** (média, D2) Sinthana -> BBCU: REGRAS linha 158. **THA1-003** (média, D3) SET/BMA/Rattana Bundit -> RBAC:
   REGRAS linhas 120 e 152. Depois refazer os pacotes e conferir títulos por clube (Uthai Thani 0, Royal Thai Air Force 2,
   BBCU 1).

## 2. coleta/tha-1/importar.py e explicacoes.py
4. **THA1-007** (média) regra: mando do ogol repetido no par -> mando da RSSSF/matriz na data (13 jogos; lista em
   revisao/THA1/mando.txt; fonte nova: transfermarkt).
5. **THA1-008** (média) troca pela Wikipédia em 2011: tentar inverter o mando antes de trocar o placar (TOT x Esan; e
   Army x Samut Prakan City 04/06, Samut Songkhram x TOT 2012-01-04).
6. **THA1-009** (média) datas do ogol a mais de 1 dia da RSSSF e longe da rodada -> RSSSF (5 jogos).
7. **THA1-006** (média) 11 jogos da RSSSF com o mando invertido -> JOGO_CORRIGE pelo Soccerway.
8. **THA1-015** (média) 13 rebaixados sem marca (REBAIXADOS por temporada, com o motivo).
9. **THA1-018** (média) 1996/97 Air Force 48-35 e Singha-Thamrongthai 26-101 (TABELA_RSSSF).
10. Baixas: THA1-011 (rodadas pelo transfermarkt), THA1-012 (hora local; vale para qat-1), THA1-016/017 (notas),
    THA1-013 (nota), THA1-021 (artilheiros, D-75, en + transfermarkt/th).

## 3. Agente 1
11. **THA1-022** bandeira painel/bandeiras/th.png na carga.

Fontes novas a usar: transfermarkt (2013 em diante), Soccerway (2000-2012), Wikipédia th (clubes e rebaixados).
A coleta pode seguir para a mas-1: o único defeito que se repetiria é de código da liga (regras de mando/data do ogol x
RSSSF e a hora do ogol, THA1-007/009/012); vale aplicar essas regras na próxima liga já.
