# Campeonato Esloveno (`svn-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/svn-1/pacote/` e do importador `coleta/svn-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/svn-1.md`.

## 1. O que temos

- **Edições:** 35, de 1991/92 a 2025/26.
- **Jogos:** 6860; **gols:** 18835; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 47; **artilheiros:** 35 temporadas com artilheiro (39 linhas, com empates).
- **Classificação final:** 35 temporadas; **rodada a rodada:** 32 temporadas.
- **Tabelas publicadas guardadas para conferência:** 810 linhas, de 68 tabelas.
- **Observação da competição:** A PrvaLiga da Eslovênia independente, desde 1991/92. Não inclui a liga da república da Eslovênia na Iugoslávia (1920 a 1991), regional e abaixo da 1ª divisão iugoslava.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-eslovena"): base dos jogos, com data, hora (no horário de Brasília; no pacote, a hora local da Eslovênia) e rodada; calendários em `data/cache/ogol-svn-1/`;
- Wikipédia (en): matriz de resultados (conferência jogo a jogo) e tabelas (ordem oficial, punições, notas);
- RSSSF: a página de cada temporada (tabless/slovYY.html; a tabela, conferida com a da Wikipédia), a lista de campeões (slovchamp.html) e a de artilheiros (slovtops.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e dissolução viram "não caiu").

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 31 tabelas, confronto direto em 8, número de vitórias em 0).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 71 tabelas fecham com os jogos e 5 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: nenhuma.
- Temporadas com alguma tabela divergente: 1994/95, 2003/04, 2006/07, 2010/11.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2142 | 87% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1856 | 97% | 43% | 97% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1800 | 100% | 99% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1062 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1991/92: 21 clubes
- 1992/93: 18 clubes
- 1993/94 a 1994/95: 16 clubes
- 1995/96 a 1997/98: 10 clubes
- 1998/99 a 2004/05: 12 clubes
- 2005/06 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1991/92 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1991/92 a 2025/26: PrvaLiga

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 2003/04: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2004/05: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 28 temporadas
- pontos, confronto direto, saldo de gols: 7 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 3 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1994/95: punições: Kočevje -1 pontos
- 2002/03: punições: Ljubljana -3 pontos; Korotan Prevalje -7 pontos
- 2009/10: punições: Olimpija Ljubljana -2 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Maribor: 16
- Olimpija Ljubljana (1945): 4
- ND Gorica: 4
- Olimpija Ljubljana: 4
- Celje: 3
- Domžale: 2
- Koper: 1
- NŠ Mura: 1

**Rebaixamentos:** 58 no total; quem mais caiu: Triglav Kranj (4), NK Primorje (3), Koper (3), Rudar Velenje (3), Aluminij (3).

**Punições em pontos:**

- 1994/95: Kočevje -1
- 2002/03: Ljubljana -3
- 2002/03: Korotan Prevalje -7
- 2009/10: Olimpija Ljubljana -2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/svn-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2002/03 · Korotan Prevalje:** excluído da liga em março de 2003 por não comparecer a dois jogos (Wikipédia: "were excluded from the league")
- **2004/05 · Ljubljana:** dissolvido no meio da temporada por problemas financeiros e excluído da liga (Wikipédia: "were dissolved during the season due to the financial problems, and then were excluded from the league")
- **2004/05 · NK Mura:** dissolvido no meio da temporada por problemas financeiros e excluído da liga (Wikipédia: "were dissolved during the season due to the financial problems, and then were excluded from the league")
- **2004/05 · Olimpija Ljubljana (1945):** dissolvido no meio da temporada por problemas financeiros e excluído da liga (Wikipédia: "were dissolved during the season due to the financial problems, and then were excluded from the league")
- **2025/26 · Domžale:** desistiu depois de 18 rodadas por insolvência e foi dissolvido (Wikipédia: "withdrew from the league after 18 rounds due to financial insolvency")
- **1993/94 · Svoboda Ljubljana:** saiu da liga fora da zona de queda (as fontes não dão o motivo); a zona eram os 2 últimos (Wikipédia: "relegated: Krka, Slovan"; RSSSF, slov94.html)
- **2003/04 · Šmartno ob Paki:** rebaixado administrativamente à 2ª divisão por razões financeiras, fora da zona (Wikipédia, grupo de rebaixamento: "Šmartno were administratively relegated to the Second League due to financial reasons")
- **2016/17 · Koper:** licença negada para 2017/18, 6º colocado (RSSSF, slov2017.html: "Denied License")
- **2023/24 · Rogaška:** licença negada para 2024/25, 8º colocado (RSSSF, slov2024.html: "Denied License")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1993/94:** o Svoboda Ljubljana (Optimizem Svoboda na RSSSF) não está em 1994/95, sem o motivo nas fontes (a tabela da Wikipédia marca só o Krka e o Slovan como rebaixados): fica como rebaixado

## 8. O que não deu para coletar

- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga eslovena.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga; a RSSSF traz os autores nas páginas das temporadas, fonte possível para depois). Sem datas nos jogos de 1995/96 e de metade de 1996/97 (o ogol não as tem) e nos grupos finais de 2004/05 (só a matriz). Os 328 jogos de 1997/98 a 2001/02 sob intervalo de datas nas rodadas da RSSSF ("Round 7 [Sep 18,19]") ficam com o dia do ogol, que põe todos os jogos de cada intervalo num dia só, o da rodada. A observação diz "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245, 26/12/2026, no lugar da PE-58 de 25/12).
- 1993/94: o Svoboda Ljubljana, 13º, não está em 1994/95 e as fontes não dão o motivo. A zona eram os 2 últimos, então ele fica sem a marca de rebaixado, com "não caiu: saiu da liga fora da zona de queda (as fontes não dão o motivo)" (D-18, item 1 do parecer de 26/12/2026).
- Fora do escopo (decisão do Guilherme, 22/12/2026): a liga da república da Eslovênia na Iugoslávia (1920 a 1991), as barragens com a 2ª divisão e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol, conferido com a matriz da Wikipédia (com a trava do isr-1). A matriz de 2025/26 usa "match1_" e "match2_" no mesmo quadro (dois quadros na leitura); a de 1998/99 a 2003/04 lia "1962–2004" (nome de artigo) como placar (filtro de placar impossível).
- 2002/03: o Korotan Prevalje excluído, só os jogos até a 11ª rodada valem (os outros n/p). 2004/05: o ogol chama o NK Ljubljana de "IB 1975 Ljubljana" e o Olimpija antigo de "NK Bežigrad"; Olimpija, Mura e Ljubljana dissolvidos no meio da temporada (não caiu).
- Identidade 1 (22/12/2026): Olimpija antigo (1945) e novo separados; NK Mura, ND Mura 05 e NŠ Mura separados; Maribor com o Branik; "ND Gorica" (já há um Gorica croata no banco).
- Item 1 do parecer de 26/12/2026 (D-18: só a zona e a barragem perdida são queda). Não caíram o Šmartno ob Paki em 2003/04, rebaixado administrativamente por razões financeiras (Wikipédia), e o Koper em 2016/17 e o Rogaška em 2023/24, com a licença negada (RSSSF: "Denied License"). Intervalos (D-228, D-245, D-246) pela cópia local coleta/svn-1/intervalos.py, que usa o módulo comum.

## 10. Arquivos

- Código: `coleta/svn-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_svn.py`.
- Fontes baixadas: `data/coleta/svn-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-svn-1/`.
- Pacote: `data/coleta/svn-1/pacote/`; relatório: `docs/coleta/svn-1.md`.
- Refazer do zero: `python coleta/svn-1/baixar.py ...` (ver o docstring), `python coleta/svn-1/importar.py`, `python coleta/comum-europa/testar_carga.py svn-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

