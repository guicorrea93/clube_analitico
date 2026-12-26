# Campeonato Faroês (`fro-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/fro-1/pacote/` e do importador `coleta/fro-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/fro-1.md`.

## 1. O que temos

- **Edições:** 84, de 1942 a 2026.
- **Jogos:** 5703; **gols:** 19248; **gols com autor:** 10043 (52%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 32; **artilheiros:** 45 temporadas com artilheiro (49 linhas, com empates).
- **Classificação final:** 84 temporadas; **rodada a rodada:** 72 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1267 linhas, de 163 tabelas.
- **Observação da competição:** A 1ª divisão das Ilhas Faroé desde 1942: a Meistaradeildin até 1975 e de novo em 2026, a 1. deild de 1976 a 2004 e os nomes de patrocínio de 2005 a 2025 (a Betrideildin desde 2018). De 1942 a 1946, um torneio com fases regionais e mata-mata; 1944 não foi disputado (falta de bolas na ocupação britânica).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-ilhas-faroe"): base dos jogos desde 2005, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de antes vêm vazias ou com poucos jogos); calendários em `data/cache/ogol-fro-1/`. O ogol troca a página da competição por outra: a lista de edições só vale com o canonical dela (`baixar.py`);
- Wikipédia (en): a matriz de resultados (base dos jogos de 1947 a 2004; depois, conferência jogo a jogo), as tabelas (ordem oficial, notas) e os confrontos de 1942 a 1946 ({{TwoLegResult}}, {{OneLegResult}}: o vencedor dos W.O. e a conferência);
- RSSSF: a farhist.html (os jogos do torneio de 1942 a 1946, as tabelas dos grupos sem os jogos e as tabelas finais até 1999), a página de cada temporada desde 1947 (tablesf/far47.html a far2026.html: as tabelas desde 2000, os jogos rodada a rodada com a data e, nas páginas revisadas por Denis Polsinelli, os autores dos gols; nos anos sem o ogol, a rodada, a data, os W.O. e o 3º placar dos jogos da matriz; nos do ogol, voto na conferência; em 1993, 2011 e 2012, só a matriz), a lista de campeões (farchamp.html) e a de artilheiros (fartops.html, desde 1980).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. W.O. ("awd" na RSSSF, a célula vazia ou com a nota de "forfeit" na matriz): 3-0 sem os gols nas tabelas quando elas não os contam, com o vencedor da RSSSF; o resultado dado pelo tribunal no lugar do de campo (2017 e 2022) com os gols que as tabelas contam. Os jogos anulados (1953: o VB; 1964: o KÍ) e o abandonado e anulado de 1973 ficam fora, como nas tabelas oficiais. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (até 1975 não havia acesso e rebaixamento; as fusões de 2004, 2007, 2016 e o fim da de 2018 não são queda). Pontos: 2 por vitória até 1994, 3 desde 1995.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 76 tabelas, confronto direto em 3, número de vitórias em 0, média de gols em 1; em 1952 o KÍ foi campeão pela média de gols).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 142 tabelas fecham com os jogos e 18 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1942, 1943, 1945, 1946, 1980, 1985, 1994.
- Temporadas com alguma tabela divergente: 1950, 1970, 1971, 1980, 1983, 1985, 1986, 1990, 1994, 1996, 1999, 2006, 2011, 2012, 2018.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1940s | 90 | 99% | 0% | 57% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 168 | 100% | 0% | 88% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 146 | 99% | 0% | 95% | 0% | 0% | 0% | 0% | 65% | 0.0 |
| 1970s | 351 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 91% | 0.0 |
| 1980s | 628 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 97% | 0.0 |
| 1990s | 900 | 33% | 0% | 60% | 0% | 0% | 0% | 0% | 8% | 0.0 |
| 2000s | 1125 | 100% | 9% | 100% | 0% | 0% | 0% | 0% | 64% | 0.0 |
| 2010s | 1350 | 100% | 87% | 100% | 0% | 0% | 0% | 0% | 20% | 0.0 |
| 2020s | 945 | 100% | 99% | 100% | 0% | 0% | 0% | 0% | 97% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1942: 9 clubes
- 1943: 12 clubes
- 1945 a 1946: 8 clubes
- 1947: 7 clubes
- 1948 a 1949: 6 clubes
- 1950: 5 clubes
- 1951: 4 clubes
- 1952: 5 clubes
- 1953 a 1955: 4 clubes
- 1956 a 1959: 5 clubes
- 1960 a 1963: 4 clubes
- 1964: 3 clubes
- 1965: 4 clubes
- 1966 a 1970: 5 clubes
- 1971 a 1975: 6 clubes
- 1976 a 1978: 7 clubes
- 1979 a 1987: 8 clubes
- 1988 a 2026: 10 clubes

**Pontos por vitória:**

- 1942 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1942 a 1975: Meistaradeildin
- 1976 a 2004: 1. deild
- 2005 a 2008: Formuladeildin
- 2009 a 2011: Vodafonedeildin
- 2012 a 2017: Effodeildin
- 2018 a 2025: Betrideildin
- 2026: Meistaradeildin

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1942: Fase regional (mata_mata, jogo_unico); Fase inter-regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1943: Fase regional (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Desempate da final (mata_mata, jogo_unico)
- 1945: Fase regional (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1946: Fase regional (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 79 temporadas
- jogo único; empate, jogo extra: 11 temporadas
- pontos, confronto direto, saldo de gols: 3 temporadas
- pontos, média de gols (goal average): 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- nenhuma

## 6. Campeões, rebaixados e punições

**Títulos:**

- HB Tórshavn: 24
- KÍ Klaksvík: 22
- B36 Tórshavn: 11
- TB Tvøroyri: 7
- GÍ Gøta: 6
- B68 Toftir: 3
- Víkingur Gøta: 3
- NSÍ Runavík: 2
- EB/Streymur: 2
- SÍ Sørvágur: 1
- ÍF Fuglafjørður: 1
- B71 Sandoy: 1
- VB Vágur: 1

**Rebaixamentos:** 75 no total; quem mais caiu: ÍF Fuglafjørður (9), TB Tvøroyri (9), 07 Vestur (8), NSÍ Runavík (6), B68 Toftir (6).

**Punições em pontos:**

- nenhuma

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/fro-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2004 · VB Vágur:** fusão: o futebol do VB juntou-se ao SÍ Sumba no VB/Sumba de 2005 (hoje FC Suðuroy), que ficou com a vaga (Wikipédia, "Vágs Bóltfelag": "The football department merged with SÍ Sumba in 2005"; o VB foi 5º)
- **2007 · GÍ Gøta:** fusão: o GÍ e o LÍF Leirvík formaram o Víkingur em 2008, que ficou com a vaga (Wikipédia, "Víkingur Gøta": "founded in 2008 after the merger of GÍ Gøta and Leirvík ÍF"; RSSSF, farchamp.html: "merged into Víkingur (Gøta/Leirvík) before the 2008 season"; o GÍ foi 5º)
- **2016 · TB Tvøroyri:** fusão: o TB, o FC Suðuroy e o Royn formaram o TB/FC Suðuroy/Royn de 2017, que ficou com a vaga (Wikipédia, "TB/FC Suðuroy/Royn": "a merger between all three clubs from the island of Suðuroy"; o TB foi 7º)
- **2018 · TB/FC Suðuroy/Royn:** fim da fusão: em 2019 jogou o TB (Wikipédia, "2019 Faroe Islands Premier League", e RSSSF, far2019.html); o TB/FC Suðuroy/Royn foi 7º, fora da zona de queda

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1960:** um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): o KÍ em 22/05, KÍ 3-3 B36 e TB 2-1 KÍ, os dois na rodada 2 da far60.html
- **1966:** um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): o HB em 19/06, KÍ 2-1 HB (rodada 5) e TB 2-0 HB (rodada 6), na far66.html
- **1970:** um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): o VB em 09/08, KÍ 10-0 VB (rodada 9) e VB 2-4 TB (rodada 10), na far70.html
- **1971:** um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): as rodadas 6 e 7 com a mesma data na far71.html ("Round 6 [Aug 8]" e "Round 7 [Aug 8]"): os seis clubes em dois jogos em 08/08
- **1978:** um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): o ÍF e o MB em 10/09, nas rodadas 13 e 14 da far78.html (HB 2-1 ÍF e MB 0-7 TB; ÍF 4-0 MB)
- **1994:** sem 3ª fonte jogo a jogo: a RSSSF só tem a tabela (far94.html e farhist.html, que não batem entre si nem com a matriz da Wikipédia); os jogos são os da matriz e a classificação fica com os números publicados nos clubes em que a matriz não fecha

## 8. O que não deu para coletar

- **Datas:** jogos sem data em 1943, 1968, 1975, 1977, 1988 e 1991 a 1998 (só alguns em 1943, 1968, 1975, 1977, 1988 e 1997 a 1998): a RSSSF não traz as datas de 1991 a 1996 (1991 e 1995: os jogos sem o dia; 1992 e 1994: só a tabela; 1993: só a matriz; 1996: as rodadas sem o dia) nem as de parte das rodadas de 1997 e 1998; nos outros anos, um jogo da matriz sem par nas rodadas da RSSSF (e o W.O. sem jogo de 1943); o ogol só começa em 2005. Nos grupos de 1943, 1945 e 1946, nem os jogos (só as tabelas da RSSSF).
- **Autores dos gols:** só nas páginas da RSSSF que os trazem; nenhum autor em 1942 a 1961, 1991 a 2003 e 2011 a 2018; poucos em 1962 a 1968 e 1970 a 1971. O "N.N." da RSSSF (autor desconhecido) entra como gol sem o nome.
- **Hora:** só a do ogol, desde 2005, na hora local (o ogol dá a de Brasília; convertida pelo fuso das Ilhas Faroé).
- **Cartões:** a ESPN e o football-data não têm a liga; o faroesoccer.com (a base da federação) bloqueia o acesso.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1991 a 1996: a RSSSF tem os jogos sem o dia em 1991 e 1995, só a tabela em 1992 e 1994, só a matriz em 1993 e as rodadas sem o dia em 1996. Também faltam as datas de parte das rodadas de 1997 e 1998. Na rodada 9 de cada um desses anos, a RSSSF dá só o intervalo ("Round 9 [Jun 28,29]" e "[Jun 28-Jul 5]"), e os 10 jogos levam "data entre ... (a página dá só o intervalo)" na observação (D-228). O ogol só tem os jogos desde 2005. Nos grupos de 1943, 1945 e 1946 nem os jogos existem nas fontes (só as tabelas da RSSSF).
- Autores dos gols só nas páginas da RSSSF que os trazem (as revisadas por Denis Polsinelli, desde 1962 com falhas, e de 2004 a 2010 e desde 2019). Não há autores de 1942 a 1961, de 1991 a 2003, nem de 2011 a 2018. Não há cartões: a ESPN e o football-data não têm a liga, e o faroesoccer.com bloqueia o acesso. A hora é só a do ogol, desde 2005, convertida do horário de Brasília para a hora local das Ilhas Faroé; 7 jogos com a hora que o ogol põe quando não a tem ficam sem hora.
- 1994: sem 3ª fonte jogo a jogo (a RSSSF só tem a tabela, e a farhist e a far94 não batem entre si). A classificação fica com os números publicados em 4 clubes. As datas da RSSSF põem um clube em dois jogos no mesmo dia em 1960, 1966, 1970, 1971 e 1978; ficam as datas dela, explicadas.
- Fora do escopo (decisão do Guilherme, 23/12/2026): as barragens entre o 9º da 1ª e o 2º da 2ª divisão (1995 a 2005) e 2027. Também ficam fora os jogos anulados de 1953 (o VB) e de 1964 (o KÍ), e o TB x VB de 1973, abandonado e anulado.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: de 1942 a 1946, o torneio da farhist da RSSSF (rsssf_fro.torneio), com o vencedor dos W.O. pela Wikipédia (WO_TORNEIO) e os grupos sem os jogos pela tabela da RSSSF. De 1947 a 2004, a matriz da Wikipédia, com a rodada, a data, os W.O. e o 3º placar da RSSSF (casar_rsssf e resolver_vazios_rsssf; em 1993, 2011 e 2012, a matriz da RSSSF). Desde 2005, o ogol, conferido com a matriz e com a RSSSF (trava do isr-1, e a RSSSF conferida de novo depois da trava). Pontos: 2 até 1994 e 3 desde 1995.
- W.O.: a célula vazia ou "–" da matriz recebe o vencedor do "awd ... win to" da RSSSF, com 3-0 sem os gols. O tribunal deu 3-0 ao TB/FC Suðuroy/Royn em 2017 e 0-3 contra o B36 em 2022, e as tabelas contam esses gols. Não caíram: VB 2004, GÍ 2007 e TB 2016 (fusões) e TB/FC Suðuroy/Royn 2018 (fim da fusão). Até 1975 não havia rebaixamento. A ordem de 1983 e de 2004 é a da RSSSF (POSICAO_OFICIAL).
- Identidade 1 (23/12/2026): nas fusões, os clubes antigos ficam separados dos novos (GÍ e LÍF do Víkingur; VB do Suðuroy, que é o VB/Sumba de 2005 a 2009; SÍF e MB do 07 Vestur, que é o FS Vágar; EB do EB/Streymur; TB do TB/FC Suðuroy/Royn). Os reservas de 1948 e 1949 ficam à parte: HB (reservas) e B36 (reservas). O Sumba de 1991 a 2000 é o SÍ Sumba. Em 2005 e 2006, a tabela da Wikipédia liga o "VB Vágur" (LINK_TEMPORADA).
- 2009: o ogol troca as rodadas dos dois ÍF x B68 e põe os dois em 21/06. Pela RSSSF (far09.html), o ÍF 3-2 B68 é da rodada 4 (26/04, a data que o pacote já usava) e o B68 2-1 ÍF da rodada 13 (21/06), com os outros jogos de cada rodada no ogol. As duas rodadas foram corrigidas (CORRIGE_RODADA). O ÍF 3-2 B68 segue sem hora, porque a do ogol é a do dia errado.

## 10. Arquivos

- Código: `coleta/fro-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_fro.py`.
- Fontes baixadas: `data/coleta/fro-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-fro-1/`.
- Pacote: `data/coleta/fro-1/pacote/`; relatório: `docs/coleta/fro-1.md`.
- Refazer do zero: `python coleta/fro-1/baixar.py ...` (ver o docstring), `python coleta/fro-1/importar.py`, `python coleta/comum-europa/testar_carga.py fro-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

