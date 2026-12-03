# Revisão — Campeonato Sul-Africano (rsa-1)

Data: 03/12/2026 (4ª rodada, grupo AFB). Nada foi corrigido.

**Resumo:** pacote, banco e site batem (55 edições, 8.108 jogos, 89 clubes). Campeões 55/55, vices e rebaixados da PSL 30/30 certos;
placares contra o Transfermarkt 1.409 de 1.410. Achados médios: 2019/20 com o ano errado em ~59 jogos da retomada (RSA1-001) e
identidade de clubes (Highlands Park, Fairway Stars, PUBS). Nenhum alto.

## Escopo (apartheid e eras)
- A coleta seguiu a linha NPSL 1971-1984, NSL 1985-1995 e PSL desde 1996/97 (RSSSF "55 championships since 1971"; Sundowns 18, Chiefs
  12, Pirates 10 — as contagens do pacote batem). Fora: NFL dos brancos (1959-1977), SASL/FPL, a NPSL paralela depois de 1985 e o
  torneio de 1996. Documentado no COMECE-AQUI da África, no recado, na ficha (seção 1) e no `competicao.json`; no painel, cada edição
  leva o nome da liga (NPSL, NSL, PSL). De 1978 a 1984 a NPSL já tinha os clubes brancos (Lusitano, Highlands Park, Durban City):
  coerente com a Wikipédia fr (fusão NFL-NPSL em 1978).

## A. Edições e títulos
- 55 campeões contra a Wikipédia fr (Palmarès por liga) e, de 1996/97 em diante, a en (South African Premiership): iguais.
- Vices 1996/97-2025/26: 30/30. A lista da Wikipédia en dá Orlando Pirates em 1997/98, mas o artigo da temporada confirma o Kaizer
  Chiefs (**RSA1-011**, não é erro).
- A conferência do campeão com a Wikipédia não rodou (NGA1-003).

## B. Classificação
- Pontos = conta em todas as linhas. Rebaixados 1996/97-2025/26 contra a lista da Wikipédia en: 30/30 (os "marcados à mão" pelo
  desempate de acesso estão certos; venda de vaga não conta como queda).
- 1989: Arcadia 8º e rebaixado — a RSSSF diz isso (não é erro).
- **RSA1-006:** 2024/25 Royal AM (excluído, resultados anulados) aparece em 16º com 0 jogos.
- Recado item 7, 1999/00: a página da RSSSF tem "Cosmos 2-1 Mother City" e "Mother City 1-2 Cosmos", os dois em 11/04 — erro da própria
  página; sem 3ª fonte (o Transfermarkt começa em 2008/09). Limite da fonte.

## C. Jogos
- Transfermarkt: 2008/09 239/240 placares (o outro é **RSA1-005**, mando invertido), 2013/14 240/240, 2016/17 240/240, 2019/20 240/240,
  2021/22 240/240, 2024/25 210/210. Datas iguais ou ±1 dia em 96%, fora 2019/20.
- **RSA1-001:** 2019/20, rodadas 21-30 (ago-set/2020) com o ano de 2019.
- **RSA1-009:** linhas de data com "replay"/"?"/nota recusadas pelo leitor comum (14 casos aqui; 48 no grupo).
- **RSA1-007:** rodada parada em 2003/04 e 2005/06; sem rodada em 2001/02, 2002/03, 2004/05.
- Antes de 2008 não há fonte independente para placares (o Transfermarkt tem 8 jogos de 1998/99 e nenhum de 2003/04). Jogos de 1971-1995:
  só 1987, 1992 e 1993 parciais (limite da fonte).

## D. Gols e artilheiros
- Nenhum jogo com mais autores que gols. 27 nomes com lixo ("later", "67 pen", "Oct 1-14?"): **RSA1-008**.
- Artilheiros publicados (5) contra a Wikipédia: 2005/06, 2007/08, 2009/10 e 2010/11 certos; 2006/07 Katongo 13 (a Wikipédia dá 15:
  contagem com autores incompletos; o pacote diz "contagem dos gols com autor").

## E. Clubes e escudos
- **RSA1-002:** "Highlands Park (1959)" junta três clubes (o de 1959, 1978-1982; o de 1990, 1991-1992; o Welkom Eagles, 1993).
- **RSA1-003:** "Fairway Stars" (1991-1992) é o Qwa Qwa Stars / Free State Stars (RSSSF e Wikipédia).
- **RSA1-004:** "PUBS" de 1990 é o Rangers renomeado (RSSSF), não o Pimville United Brothers de 1971-74.
- Vendas de franquia conferidas: Bloemfontein Celtic → Royal AM, Bidvest Wits → TTM/Marumo Gallants, Highlands Park (2016) → TS Galaxy,
  Mpumalanga Black Aces → Cape Town City, Platinum Stars → (dissolvido), SuperSport → Siwelele: todos como clubes próprios, como manda
  o plano 2.2. Dúvidas de regra: SuperSport = Pretoria City (comprado em 1994) junto, mas Jomo Cosmos (comprou o Highlands Park em
  1983) separado; Thanda Royal Zulu = Benoni Premier United (mudou de cidade no meio de 2007/08); Cape Town Spurs = Ajax Cape Town
  (fusão de 1999) — D-AFB-01 e D-AFB-04.
- Homônimos: Santos, Rangers, Dynamos, Leeds, Leicester, Colchester, Vasco da Gama levam "(África do Sul)": sem colisão no banco.
- Escudos: 36 de 89 (folha SCRATCH/AFB/folha_1.png); trocados só os já registrados no CL4-033 (Bloemfontein Celtic, Bay United);
  6 campeões sem escudo (RSA1-010).
- Observação: os arquivos `data/coleta/rsa-1/wikipedia/en_1977.txt` a `en_1989.txt` são da liga australiana (NSL); a coleta não os usou
  (as fontes dessas edições dizem só "RSSSF"). Sem efeito nos dados.

## F. Painel
- Site = arquivo local. Prints: SCRATCH/AFB/rsa_podio.png, rsa_2019_jogos.png, rsa_2024.png. País África do Sul (CAF), bandeira za.png.

## Perguntas ao Guilherme
- D-AFB-01: compra de franquia na mesma cidade (SuperSport/Pretoria City x Jomo Cosmos/Highlands Park): mesmo clube ou outro?
- D-AFB-02: separar Highlands Park (três clubes), juntar Fairway Stars ao Free State Stars e PUBS ao Rangers?
- D-AFB-04: fusão (Ajax Cape Town = Cape Town Spurs aqui; Rivers United clube novo na Nigéria): continuação ou clube novo?

Fontes: https://www.rsssf.org/tablesz/zafchamp.html ; https://www.rsssf.org/tablesz/zaf89.html ; https://www.rsssf.org/tablesz/zaf90.html ;
https://www.rsssf.org/tablesz/zaf93.html ; https://en.wikipedia.org/wiki/South_African_Premiership ;
https://fr.wikipedia.org/wiki/Championnat_d%27Afrique_du_Sud_de_football ; https://en.wikipedia.org/wiki/Highlands_Park_F.C._(1990) ;
https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/SFA1/saison_id/2019 (e 2008, 2013, 2016, 2021, 2024).
