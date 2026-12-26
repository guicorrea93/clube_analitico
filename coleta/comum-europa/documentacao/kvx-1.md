# Campeonato Kosovar (`kvx-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/kvx-1/pacote/` e do importador `coleta/kvx-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/kvx-1.md`.

## 1. O que temos

- **Edições:** 33, de 1991/92 a 2025/26.
- **Jogos:** 4904; **gols:** 12519; **gols com autor:** 1159 (9%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 39; **artilheiros:** 15 temporadas com artilheiro (16 linhas, com empates).
- **Classificação final:** 28 temporadas; **rodada a rodada:** 25 temporadas.
- **Tabelas publicadas guardadas para conferência:** 605 linhas, de 47 tabelas.
- **Observação da competição:** Os 33 títulos do Kosovo "como entidade independente" na lista da RSSSF, desde 1991/92: a liga paralela da FFK de 1991/92 a 1996/97 (não reconhecida na época) e a Superliga desde 1999/00. Ficam de fora 1997/98 (abandonada), 1998/99 (não disputada, a guerra) e a liga provincial da Iugoslávia (1945 a 1990/91).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-kosovo"): base dos jogos desde 2016/17, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-kvx-1/`;
- Wikipédia (en): os artigos de temporada desde 2007/08 ("2007–08 Football Superleague of Kosovo"...): a matriz de resultados (base dos jogos de 2007/08 a 2015/16; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas) e os artilheiros (a ficha do artigo e a tabela "Top goalscorers"); não há artigo antes de 2007/08;
- RSSSF: a página de cada temporada (tablesk/kosovo97.html, kosovo00.html a kosovo09.html, kosovo2010.html a kosovo2026.html; não há página de 1991/92 a 1995/96), lida por `coleta/kvx-1/rsssf_kvx.py`: as tabelas e os jogos rodada a rodada (de 2001/02 a 2006/07, a base dos jogos, com os autores dos gols de 2003/04 a 2006/07; de 2007/08 a 2015/16, a rodada, a data e o 3º placar dos jogos da matriz; desde 2016/17, os W.O., o jogo que o ogol não tem, o voto na conferência e as datas); a lista de campeões (kosovochamp.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (2007/08 a 2015/16): fica a RSSSF só quando fecha melhor com as tabelas (duas passadas). De 2001/02 a 2006/07, a tabela da RSSSF é a única publicada (sem artigo na Wikipédia); de 1996/97 a 2000/01, a classificação é a tabela da RSSSF, sem outra para conferir. Rebaixado = clube que não está na 1ª divisão na temporada seguinte do escopo, depois de buscar o motivo (D-18). 3 pontos por vitória em todas as temporadas.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 22 tabelas, confronto direto em 6, número de vitórias em 1).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 44 tabelas fecham com os jogos e 4 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1999/00, 2000/01, 2025/26.
- Temporadas com alguma tabela divergente: 2009/10, 2010/11, 2025/26.
- Temporadas com número de jogos diferente do turno e returno completo: 2003/04 (169 de 156).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 9 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1835 | 87% | 0% | 100% | 0% | 0% | 0% | 0% | 23% | 0.0 |
| 2010s | 1980 | 89% | 38% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1080 | 100% | 96% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1991/92 a 1995/96:  clubes
- 1996/97 a 1999/00: 18 clubes
- 2000/01: 16 clubes
- 2001/02 a 2003/04: 14 clubes
- 2004/05 a 2005/06: 12 clubes
- 2006/07 a 2008/09: 16 clubes
- 2009/10 a 2019/20: 12 clubes
- 2020/21 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1991/92 a 1995/96: 
- 1996/97 a 2025/26: 3

**Nome oficial:**

- 1991/92 a 1996/97: Liga e Kosovës (liga independente da FFK)
- 1999/00 a 2025/26: Superliga e Kosovës

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 2004/05: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2005/06: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 18 temporadas
- pontos, confronto direto, saldo de gols: 6 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 4 temporadas
- pontos (a ordem da tabela publicada): 3 temporadas
- pontos, número de vitórias, saldo de gols: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1991/92: liga independente organizada pela FFK, paralela à liga sérvia e não reconhecida na época (jogada em campos de escola e de aldeia; os clubes de etnia sérvia, como o FK Priština, jogavam a liga da RF Iugoslávia); só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos
- 1992/93: liga independente organizada pela FFK, paralela à liga sérvia e não reconhecida na época (jogada em campos de escola e de aldeia; os clubes de etnia sérvia, como o FK Priština, jogavam a liga da RF Iugoslávia); só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos
- 1993/94: liga independente organizada pela FFK, paralela à liga sérvia e não reconhecida na época (jogada em campos de escola e de aldeia; os clubes de etnia sérvia, como o FK Priština, jogavam a liga da RF Iugoslávia); só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos
- 1994/95: liga independente organizada pela FFK, paralela à liga sérvia e não reconhecida na época (jogada em campos de escola e de aldeia; os clubes de etnia sérvia, como o FK Priština, jogavam a liga da RF Iugoslávia); só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos
- 1995/96: liga independente organizada pela FFK, paralela à liga sérvia e não reconhecida na época (jogada em campos de escola e de aldeia; os clubes de etnia sérvia, como o FK Priština, jogavam a liga da RF Iugoslávia); só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos
- 1996/97: liga independente organizada pela FFK, paralela à liga sérvia e não reconhecida na época (jogada em campos de escola e de aldeia; os clubes de etnia sérvia, como o FK Priština, jogavam a liga da RF Iugoslávia); a RSSSF (kosovo97.html, "Reported Final Table") anota que os números não fecham: há 4 derrotas a mais que vitórias, o Prishtina e o Dukagjini têm 2 pontos a mais que o V-E-D dá (talvez 26-7-1 e 9-8-17), o saldo geral é +3 e o Ulpiana e o Dukagjini têm os mesmos gols
- 2000/01: Drita -3 pontos
- 2002/03: punições: Dukagjini -3 pontos
- 2006/07: punições: Liria Prizren -3 pontos
- 2013/14: pontos oficiais: Prishtina, 51 (6 pontos a menos por não ter jogado contra o Kosova Vushtrri na 33ª rodada (nota da tabela da Wikipédia, que cita o borozani.com, e a ordem dela, com o Prishtina em 3º, atrás do Trepça '89 e à frente do Ferizaj pelo confronto direto); a tabela da RSSSF dá 57 pontos, sem a punição, e o Prishtina em 2º)

## 6. Campeões, rebaixados e punições

**Títulos:**

- Prishtina: 11
- Drita: 5
- Besa Peja: 3
- Feronikeli: 3
- Ballkani: 3
- Trepça: 2
- Dukagjini: 1
- Liria Prizren: 1
- Besiana: 1
- Hysi: 1
- Vushtrria: 1
- Trepça '89: 1

**Rebaixamentos:** 73 no total; quem mais caiu: Ferizaj (7), Liria Prizren (5), Vëllaznimi Gjakovë (4), Vushtrria (4), Feronikeli (3).

**Punições em pontos:**

- 2002/03: Dukagjini -3
- 2006/07: Liria Prizren -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/kvx-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2003/04 · Getoari:** desistiu ou foi excluído antes de 2004/05, sem se inscrever em nenhuma das 3 primeiras divisões, o que salvou o Vëllaznimi da queda (RSSSF, kosovo04.html: "Getoari either withdrew or were disqualified for the 2004/05 season")
- **2003/04 · Gjilani:** desclassificado depois de não comparecer na 12ª e na 13ª rodadas, com os jogos anulados e a queda automática como punição (RSSSF, kosovo04.html); exclusão não é queda em campo (D-18)
- **2006/07 · Ferizaj:** excluído da competição depois da 25ª rodada, com os jogos que faltavam dados por 0-3 (RSSSF, kosovo07.html: "Ferizaji excluded from competition after round 25"); exclusão não é queda em campo (D-18)
- **2013/14 · Hysi:** desistiu na pausa de inverno, com os jogos que faltavam dados por 0-3 (RSSSF, kosovo2014.html: "Hysi withdrew during winter break"; Wikipédia: "Match awarded due to the exclusion of Hysi"); desistência não é queda em campo (D-18)

## 8. O que não deu para coletar

- **1991/92 a 1995/96:** só o campeão (nenhuma fonte acessível tem a tabela ou os jogos; o livro da FFK "Futbolli 1991–2011" no web.archive.org é a única fonte candidata, não conferida).
- **1996/97, 1999/00 e 2000/01:** só a tabela final da RSSSF (e a 14ª rodada de 1999/00); os números de 1996/97 não fecham, segundo a própria RSSSF.
- **Datas:** de 2001/02 a 2015/16, só a data da rodada ou do dia na RSSSF (as rodadas de mais de um dia ficam sem a data); hora só desde 2016/17 (ogol).
- **Autores dos gols e cartões:** só os das rodadas da RSSSF de 2003/04 a 2006/07, em parte; a ESPN e o football-data não têm a liga; a ficha do ogol traz os autores em 2025/26 (não baixada).
- **Artilheiros:** a RSSSF em 1999/00, 2000/01 (sem o clube), 2001/02 e 2003/04; a Wikipédia desde 2007/08 (a ficha vazia em algumas temporadas: a tabela "Top goalscorers" quando há).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- 1991/92 a 1995/96: só o campeão (a RSSSF não tem página, o ogol tem as edições vazias e a Wikipédia não tem artigo). 1996/97, 1999/00 e 2000/01: só a tabela final da RSSSF, sem outra fonte para conferir (e a 14ª rodada de 1999/00); os números de 1996/97 não fecham, como a própria RSSSF anota.
- Sem data nas rodadas de mais de um dia de 2001/02 a 2015/16: a RSSSF dá só o intervalo ("Round 4 [Sep 13,14]"), e a Wikipédia não tem datas. Os 397 jogos sob intervalo (2002/03 a 2005/06, 2011/12 e 2012/13; 14 deles com "?", "[Nov 8,9?]") levam "data entre ... (a página dá só o intervalo)" (D-228). O jogo sob "[Nov 3?]" de 2004/05 fica em 03/11/2004, com "data incerta" (D-246, 26/12/2026). A hora só existe desde 2016/17: é a do ogol, convertida do horário de Brasília para a hora local. Os autores dos gols só vêm das rodadas da RSSSF de 2003/04 a 2006/07, e só em parte. Sem cartões: a ESPN e o football-data não têm a liga.
- 2010/11: a RSSSF (tabela e rodadas) e a Wikipédia (tabela e matriz) discordam em 3 jogos (Ballkani x Ferizaj, Liria x Drenica, Ballkani x Trepça), sem 3ª fonte; fica a Wikipédia.
- Fora do escopo (decisão do Guilherme, 23/12/2026): 1997/98 (abandonada; a tabela "Most titles" do artigo da liga dá o título à Besa, e isso fica só como nota), 1998/99 (não disputada), a liga provincial iugoslava (1945 a 1990/91), as barragens com a Liga e Parë e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2016/17, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF (rsssf_no_ogol: os W.O. e o jogo que o ogol não tem). De 2007/08 a 2015/16, a matriz, com a rodada, a data e o 3º placar da RSSSF (casar_rsssf, agora em duas passadas e com o mando invertido da RSSSF). De 2001/02 a 2006/07, as rodadas da RSSSF (liga_rsssf, com o leitor próprio rsssf_kvx.py); antes, montar_antigas. 3 pontos por vitória em todas as temporadas.
- Correções: no ogol de 2017/18, o Gjilani 4-0 Vllaznia da 25ª rodada (CORRIGE_OGOL) e o Vllaznia 1-4 Besa que o ogol põe no Vëllaznimi (CLUBE_OGOL_JOGO). W.O. pela RSSSF em 2016/17, 2017/18, 2021/22 e 2024/25, e o Gjilani 0-2 Llapi de 2023/24 entra pela RSSSF. As datas da 21ª rodada de 2021/22 vêm da RSSSF, e a da 8ª rodada de 2010/11 ficou vazia. Em 2007/08, Trepça '89 e Fushë Kosova ficam na ordem da RSSSF (confronto direto e saldo). Em 2013/14, o Prishtina fica com 51 pontos (-6, pela nota da Wikipédia; a RSSSF dá 57). Em 2025/26, ficam os números publicados do Drenica e do Prishtina e Re (PUBLICADOS_CONFIRMADOS).
- Anulados e não rebaixados: em 2003/04, o Gjilani foi desclassificado, com 13 jogos anulados (n/p, sem números); em 2004/05, o Llapi x Kosova abandonado foi jogado de novo, e fica o jogo novo. Não caíram (D-18): Getoari e Gjilani em 2003/04, Ferizaj em 2006/07 (excluído) e Hysi em 2013/14 (desistiu). Identidade 1 (23/12/2026): Kosova Vushtrri, Llamkos Kosova e Vushtrria juntos (FC Vushtrria); Minatori '89 com o Trepça '89; Gjilani '95 com o Gjilani; "Kitka" (1996/97) no Kika; "Flamurtari (Prishtinë)" na exibição.
- W.O. pela nota (item 4 do parecer de 26/12/2026, fora_de_campo.py): o Drita x Besa Peja de 2002/03 (RSSSF: "probably not played and awarded 3-0") fica "awd". O Besa Peja x Kosova ("awarded 3-0?") fica com o 4-1 de campo, que as tabelas contam (WO_NAO_E).

## 10. Arquivos

- Código: `coleta/kvx-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_kvx.py`.
- Fontes baixadas: `data/coleta/kvx-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-kvx-1/`.
- Pacote: `data/coleta/kvx-1/pacote/`; relatório: `docs/coleta/kvx-1.md`.
- Refazer do zero: `python coleta/kvx-1/baixar.py ...` (ver o docstring), `python coleta/kvx-1/importar.py`, `python coleta/comum-europa/testar_carga.py kvx-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

