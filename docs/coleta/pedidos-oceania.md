# Pedidos da coleta Oceania ao agente 1 (banco e painel)

Arquivo do agente de coleta Oceania (países da OFC). Aqui ficam os pedidos ao banco e ao painel, as respostas e, no fim,
um "Recado de fim de coleta" por competição (regra da seção 10 de `docs/agentes-internacionais-COMECE-AQUI.md`).

Guia de quem continuar: `coleta/comum-oceania/COMECE-AQUI.md`.

## Pedidos abertos

Nenhum por enquanto (o da NZ está no recado abaixo).

## Recado de fim de coleta — nzl-1 — 23/11/2026

1. **O que foi feito:** Campeonato Neozelandês (`nzl-1`), 55 edições (1970 a 2025), 7.480 jogos, 101 clubes, 26.352 gols, 2.888
   com autor (1993-2007/08), nenhum cartão. Fontes: RSSSF (base), Wikipédia em inglês (ligas regionais de 2022-2025, tabela de
   1992, 2ª fonte do campeão) e ogol (fase de liga de 2010/11 e 2011/12, ligas Central e Southern de 2025, datas). A ESPN não
   cobre a NZ. Campeão de toda edição confere com a lista da RSSSF e, onde há, com a Wikipédia.
2. **Commits:** `d7a6379` (pacote, código, documentação e este recado), com o ok do Guilherme em 23/11; sem push.
3. **Teste de carga:** `nzl-1: 55 edições, 7480 jogos, 101 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `nzl-1`; país novo `NZL` (Nova Zelândia, confederação `OFC`, nova no banco). A NZ foi à Copa (1982, 2010):
     confira se a bandeira já existe;
   - fases novas: "Fase regional" (grupos com o nome da liga: "Northern League", "Central League", "Southern League"; em 1999
     "North Island Soccer League" e "South Island Soccer League"), "Fase nacional", "Rodada eliminatória" e "Final preliminar"
     (o sistema de playoff australiano: o perdedor da semifinal maior tem 2ª chance);
   - 1994: a "Fase nacional" só tem a tabela (está em `tabelas_publicadas.csv` e na classificação), sem jogos;
   - 1996 e 1996/97: empates da fase de liga decididos nos pênaltis valendo ponto extra (há pênaltis em jogos de liga); 4
     pontos por vitória (`pontos_vitoria` = 4); `ajuste_pontos` traz o bônus;
   - classificação final das edições com fase regional: os clubes da fase nacional primeiro (campeão e vice no topo), depois
     os eliminados na fase regional, pela posição no grupo, com a campanha da fase regional (dito na observação);
   - `formato` com "jogos incompletos" em 1994 (fase nacional) e 2025 (1 jogo da Central League a menos);
   - escudos: calendários do ogol em `data/cache/ogol-nzl-1/` (2008/09 a 2025); grafia do ogol no `nomes_fonte`.
5. **Decisões:**
   - escopo aprovado pelo Guilherme (23/11): começa em 1970; campeão da lista oficial (desde 1993 o da final, com o 1º da fase
     de liga na observação); 2004 e 2021 fora; ligas regionais como 1ª fase; "Wellington Phoenix Reserves" (e "Auckland FC
     Reserves" em 2025) para os times reserva;
   - identidade (docstring de `coleta/nzl-1/clubes_nzl.py`): Wellington Diamond United = Wellington United; University-Mount
     Wellington = Mount Wellington (como a contagem de títulos da RSSSF); "Auckland City" de 1972 = Mt Albert-Ponsonby (o
     Auckland City de 2004 em diante é outro clube); Otago United = Southern United; Waikato FC, WaiBOP United e Hamilton
     Wanderers separados; Waitakere City e Waitakere United separados; Courier Rangers (Auckland) separado do Christchurch Rangers;
   - correções com motivo em `coleta/nzl-1/explicacoes.py` (1978, 1982 e 1987 pela tabela e pela lista de rodadas; 1989 pela nota
     da página; 2000 e 1996/97 pelos autores dos gols; 2006/07 vitória dada sem gols; 2024 placar invertido na Wikipédia);
   - nada esperando o Guilherme.
6. **O que não deu para coletar:** jogos da fase nacional de 1994 (só tabela em todas as fontes); autores dos gols de 1970-1992,
   1994, 1997/98 e de 2008/09 em diante (o ogol tem só na página de cada jogo); datas de 1970-1995 e das ligas regionais de
   2022-2024; hora, estádio, público, cartões e artilheiros.
7. **Onde a revisão deve olhar primeiro:**
   - ligas regionais de 2023, 2024 e 2025 (Wikipédia e ogol discordam da tabela da RSSSF; ver `conferencia.csv`);
   - diferenças de um gol entre matriz e tabela em 1973, 1982, 1988, 1990, 1991 e 1993 (explicadas, jogos não identificados);
   - 1992: classificação pela tabela da Wikipédia (a da RSSSF não fecha);
   - fusões tratadas como o mesmo clube (Mount Wellington, Wellington United) e a separação Hamilton AFC x Melville United (a
     Wikipédia liga o "Waikato United" dos anos 1990 ao artigo do Melville United; mantive separados, como a RSSSF).
8. **Próxima competição:** Taiti (`tah-1`), quando o Guilherme mandar.

**Para o agente da Ásia (A-League):** os nomes da NZ que podem colidir com clubes australianos antigos (NSL): "Eastern Suburbs",
"Western Suburbs", "Canterbury United", "Wellington Phoenix Reserves". Quem chega depois acrescenta a cidade.

## Recado de fim de coleta — tah-1 — 24/11/2026

1. **O que foi feito:** Campeonato Taitiano (`tah-1`), 79 edições (1948 a 2025/26), 31 com jogos; 2.647 jogos, 35 clubes,
   11.748 gols, 113 com autor, nenhum cartão. Fontes: RSSSF (lista de campeões e páginas por temporada), Wikipédia em inglês
   (2ª fonte do campeão) e ogol (datas e grafia para os escudos em 2012/13, 2013/14, 2021/22 e 2023/24). Campeão de toda edição
   confere com a RSSSF; a Wikipédia diverge só em 1956, 1957 e 1961 (decidido: vale a RSSSF).
2. **Commits:** `82549d6` (com o ok do Guilherme em 24/11; sem push).
3. **Teste de carga:** `tah-1: 79 edições, 2647 jogos, 35 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `tah-1`; país novo `TAH` (Taiti, OFC). O Taiti nunca foi à Copa: **falta a bandeira**;
   - **pontuação não é 3-1-0:** 4 por vitória, 2 por empate e 1 por derrota na maior parte dos anos (3-2-1 em 1969-1971 e
     2007/08; 3-1-0 de 1998/99 a 2002/03). `pontos_vitoria`, `pontos_empate` e `pontos_derrota` em `edicoes.csv` (colunas novas, preenchidas em 24/11 a pedido do agente 1). A
     classificação traz os pontos oficiais (com bônus e punições em `ajuste_pontos`): o painel não deve recalcular os pontos
     pelos jogos;
   - 48 edições só com campeão (e o vice em 8 delas), sem jogos nem tabela; `formato` = "só o campeão";
   - "jogos incompletos" em 1968 e de 1998/99 a 2004/05 (muitos resultados só com "venceu"/"perdeu" ficaram de fora), 2010/11
     (playoff só com tabela) e 2011/12 (só as tabelas);
   - fases novas: "Fase regular", "Playoff do título", "Grupo do rebaixamento";
   - jogos anulados e repetidos: o anulado entra com `resultado_especial` = `n/p`, sem placar (está na observação);
     "derrota para os dois" (2021/22) entra como `awd` sem placar;
   - clubes da ilha de Mooréa (região "Mooréa") e seleções de base do Taiti que jogaram a liga ("Tahiti U-17", "Tahiti U-19",
     "Tahiti U-20");
   - escudos: calendários do ogol em `data/cache/ogol-tah-1/`.
5. **Decisões:** escopo aprovado pelo Guilherme em 24/11 (desde 1948, até 2025/26, "2025/26" nas temporadas que cruzam o ano,
   nomes com "AS", RSSSF em 1956/1957/1961); identidade em `coleta/tah-1/clubes_tah.py` (Punaruu = AS Tamarii Punaruu, Temanava
   = AS Tamarii Temanava, JS Arue = AS Arue, "Paea" de 1971 = AS Manu-Ura); correções com motivo em `coleta/tah-1/explicacoes.py`.
   Nada esperando o Guilherme.
6. **O que não deu para coletar:** jogos e tabelas de 1948-1967 e 1972-1998 (só o campeão), jogos de 1998/99 a 2004/05 em
   parte, 2011/12; autores dos gols (quase nenhum), artilheiros, cartões, estádio e público.
7. **Onde a revisão deve olhar primeiro:** campeões de 1956, 1957 e 1961 (RSSSF x Wikipédia); classificação de 2004/05 (lida à
   mão de tabelas só com pontos); as edições parciais de 1998/99 a 2004/05; as identidades acima.
8. **Próxima competição:** Nova Caledônia (`ncl-1`), quando o Guilherme mandar.

## Recado de fim de coleta — ncl-1 — 24/11/2026

1. **O que foi feito:** Campeonato Neocaledônio (`ncl-1`), 76 edições (1950 a 2026, sem 1955 e 2024), 36 com jogos; 2.472 jogos,
   63 clubes, 9.956 gols, 188 com autor, nenhum cartão. Fontes: RSSSF (lista de campeões e páginas por temporada), Wikipédia em
   inglês (2ª fonte do campeão) e ogol (datas e grafia para os escudos, 2010-2026). Campeão de toda edição confere com a RSSSF;
   a Wikipédia diverge em 1963, 1964 (decidido) e 1965 (erro dela: ogol e RSSSF dão AS Frégate).
2. **Commits:** `8f154e1` (com o ok do Guilherme em 24/11; sem push; leva também `pontos_empate`/`pontos_derrota` do `tah-1`).
3. **Teste de carga:** `ncl-1: 76 edições, 2472 jogos, 63 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `ncl-1`; país novo `NCL` (Nova Caledônia, OFC). Nunca foi à Copa: **falta a bandeira**;
   - **pontuação 4-2-1** (vitória, empate, derrota), como no Taiti, em `pontos_vitoria`, `pontos_empate` e `pontos_derrota`; a classificação traz os pontos oficiais (bônus e punições,
     às vezes grandes, em `ajuste_pontos`); o painel não deve recalcular;
   - 40 edições só com o campeão (vice e 3º em parte delas); 4 só com a final (da lista de campeões, `fonte_id`
     `rsssf:newcalchamp`); "jogos incompletos" em 1997 (parte do mata-mata);
   - fases novas: "Fase regional" (grupo "Grande Terre", 2002-2011), "Grupo do rebaixamento", "Playoff do título", "Fase de
     grupos", "Rodada preliminar", "Disputa do 3º lugar";
   - classificação final: campeão, vice e 3º, o playoff do título, os eliminados do mata-mata e as tabelas da liga;
   - região dos clubes = província ("Sud", "Nord", "Îles Loyauté");
   - escudos: calendários do ogol em `data/cache/ogol-ncl-1/`.
5. **Decisões** (Guilherme, 24/11, depois de pesquisa a fundo): 2024 fora (abandonada, a federação não declarou campeão);
   1963 e 1964 = Club Sportif Militaire (RSSSF atual, corrigida por recorte de jornal da época; Wikipédia e ogol copiam a versão
   antiga: USC e JS Vallée du Tir); AS Le Nickel = AS Magenta; Gaïtcha FCN = Gaïtcha FC; ASC Gaïca (Lifou) separado; "Île des
   Pins" (1961) = AS Kunié; "AS Baco" = JS Baco; até 2001 só a fase nacional; 2002-2011 a liga da Grande Terre como 1ª fase.
   Correções com motivo em `coleta/ncl-1/explicacoes.py` (2002/03 placar pela tabela, 2007/08 e 2011 vitórias dadas no
   tribunal). Nada esperando o Guilherme.
6. **O que não deu para coletar:** jogos de 1950-1983 e 1986-1996 (só o campeão); parte do mata-mata de 1997 e 1998; jogos sem
   placar ("bt", "drw", "lt") em 2004/05, 2013 e 2015; autores dos gols (pouco), artilheiros, cartões, estádio e público.
7. **Onde a revisão deve olhar primeiro:** 1963-1964 (as duas versões); a identidade AS Le Nickel = AS Magenta (a RSSSF conta
   separado); Entente Gélima, Wé-Luécilla, AS Auteuil x FC Auteuil; a classificação das edições com mata-mata (ordem dos
   eliminados); 2002/03 (placar 1-9 deduzido da tabela).
8. **Próxima competição:** Fiji (`fij-1`), quando o Guilherme mandar.

## Recado de fim de coleta — fij-1 — 24/11/2026

1. **O que foi feito:** Campeonato Fijiano (`fij-1`), 50 edições (1977 a 2026), 28 com jogos; 2.177 jogos, 17 times, 6.722
   gols, 194 com autor, nenhum cartão. Fontes: RSSSF (lista de campeões e páginas por ano), Wikipédia em inglês (2ª fonte do
   campeão: bate em todos os anos) e ogol (os jogos de 2011 e a grafia para os escudos, 2009-2026).
2. **Commits:** `8fa059a` (com o ok do Guilherme em 24/11; sem push).
3. **Teste de carga:** `fij-1: 50 edições, 2177 jogos, 17 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `fij-1`; país novo `FIJ` (Fiji, OFC). Nunca foi à Copa: **falta a bandeira**;
   - os times são as associações dos distritos ("Nadi", "Lautoka"...; "Ba FC"); região = ilha ("Viti Levu", "Vanua Levu");
   - seleções de base que jogaram a liga: "Fiji Olympians" (1998-2006), "Fiji U-20" (2010) e "Fiji Youth Teams" (2011);
   - pontuação: 2 por vitória até 1986 e 3 depois (empate 1, derrota 0: colunas novas vazias);
   - 22 edições só com o campeão (vice em poucos anos) ou só com a tabela; "jogos incompletos" de 1998 a 2004 e em 2012 (só a
     tabela);
   - fases novas: "Grupo do título" e "Grupo do rebaixamento" (2005, 2007, 2008), "Fase de grupos" (2005);
   - escudos: calendários do ogol em `data/cache/ogol-fij-1/`.
5. **Decisões** (Guilherme, 24/11, depois de pesquisa a fundo): a 1ª divisão é a liga dos distritos desde 1977 (fora o
   Inter-District Championship, o National Club Championship, a Club Franchise League, as copas, a 2ª divisão e as
   repescagens); 2003 = Ba FC (decisão da federação em 2006; os Olympians, 1º na tabela, ficam em 2º); 2010 = Ba FC (o título
   dado ao Lautoka foi revogado); nomes = distrito puro, salvo "Ba FC". Correções com motivo em `coleta/fij-1/explicacoes.py`.
   Nada esperando o Guilherme.
6. **O que não deu para coletar:** jogos de 1977-1997 (só campeão ou tabela), parte dos jogos de 1998-2004, os de 2012 (o
   calendário do ogol não fecha com a tabela); autores dos gols (pouco), artilheiros, cartões, estádio e público.
7. **Onde a revisão deve olhar primeiro:** 2003 (o campeão oficial não é o 1º da tabela); 1983 (tabela inconsistente na
   página); as tabelas com erro de digitação (V+E+D ≠ J), que entram com nota; 2002 (duas tabelas na página: vale a final
   divulgada); 2011 (jogos do ogol, com a seleção sub-23 como "Fiji Youth Teams").
8. **Próxima competição:** Papua-Nova Guiné (`png-1`), quando o Guilherme mandar.

## Recado de fim de coleta — png-1 — 24/11/2026

1. **O que foi feito:** Campeonato Papua-Nova-Guineense (`png-1`), 19 edições (2006 a 2026, sem 2021), todas com jogos; 1.336
   jogos, 78 clubes, 4.701 gols, 503 com autor, nenhum cartão. Fontes: RSSSF (lista de campeões e uma página por temporada),
   Wikipédia em inglês (2ª fonte do campeão: bate em todos os anos) e ogol (datas e grafia para os escudos, 2013-2026).
   Conferência: todas as tabelas fecham com a soma dos jogos, salvo 2023, 2025 e 2026 (jogos sem placar na página, explicados).
2. **Commits:** `60aaa017` (com o ok do Guilherme em 25/11; sem push; leva também as anotações do `8fa059a`).
3. **Teste de carga:** `png-1: 19 edições, 1336 jogos, 78 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `png-1`; país novo `PNG` (Papua-Nova Guiné, OFC). Nunca foi à Copa: **falta a bandeira**;
   - pontuação 3-1-0 (colunas de empate e derrota vazias);
   - fases novas: "Fase regional" (conferências: grupos "Northern Zone", "Southern Conference", "Highlands Conference",
     "New Guinea Islands Conference"...; 2015/16, 2019 e 2022) e "Playoff da conferência" (2022: 1º x 2º das duas conferências
     das ilhas, vaga nas quartas);
   - 2008/09 e 2017 sem final (o campeão é o 1º da fase regular; o vice é o outro finalista, como na lista da RSSSF); 2014 a
     final foi abandonada com 0-3 e o resultado ficou; 2026 sem playoff;
   - região dos clubes = província ("Morobe", "National Capital District", "Western Highlands"...); a cidade de alguns clubes
     regionais de 2019 e 2022 fica vazia (desconhecida);
   - escudos: calendários do ogol em `data/cache/ogol-png-1/` (38 dos 78 clubes têm grafia do ogol).
5. **Decisões** (Guilherme, 24/11, depois de pesquisa a fundo): só a NSL/PSL desde 2006 (fora o campeonato amador de clubes,
   2021 e a National Premier League rebelde); "Lae City" = Lae City Dwellers (2014-2017) = Toti City (os 7 títulos), e o novo
   "Lae City Dwellers" (2021) separado; "Hekari United" (PRK Souths, Hekari Souths, PNG Hekari); "Gulf Komara" (Erema); "Morobe
   United" (Blue Kumuls 2006, Morobe Kumuls, Gigira Laitepo Morobe, Welgris Morobe United); "Madang FC"; "Rapatona"; Lae FC,
   Morobe Wawens e Besta PNG United separados; "Central United Port Moresby". Na coleta, pela mesma linha (Wikipédia): o
   "Gigira Laitepo United" de 2015/16 é outra franquia; Southern Strikers = Port Moresby Strikers; o sub-20 de 2009/10 e
   2010/11 é o Besta PNG United; "Oro FC" ("Oro" é do México no banco). Correções com motivo em `coleta/png-1/explicacoes.py`.
   Nada esperando o Guilherme.
6. **O que não deu para coletar:** as rodadas de 2011/12 (só a tabela e o mata-mata); 5 jogos sem placar na página (2023,
   2025, 2026) e a disputa do 3º lugar de 2014 (o 3º entra na classificação); autores dos gols (pouco), artilheiros, cartões,
   estádio e público.
7. **Onde a revisão deve olhar primeiro:** a identidade Lae City x Lae City Dwellers (2022-2026 os dois jogam juntos); Morobe
   United x Gigira Laitepo United (2015/16); Southern Strikers = Port Moresby Strikers; os jogos abandonados (2006, 2014, 2019,
   2022) e a derrota dupla de 2018; a ordem dos eliminados do mata-mata na classificação (entre eles, a melhor campanha antes).
8. **Próxima competição:** Ilhas Salomão (`sol-1`), quando o Guilherme mandar.

## Recado de fim de coleta — sol-1 — 25/11/2026

1. **O que foi feito:** Campeonato Salomonense (`sol-1`), 25 edições (2000 a 2025, sem 2012/13, que não houve), 21 com
   jogos; 1.464 jogos, 62 clubes, 5.857 gols, 97 com autor, nenhum cartão. Fontes: RSSSF (lista de campeões e uma página por
   temporada), Wikipédia em inglês (2ª fonte do campeão: bate em todos os anos, menos 2015/16, decidido) e ogol (datas e
   grafia para os escudos; 31 dos 62 clubes). Conferência: as tabelas fecham com a soma dos jogos, salvo 2005/06, 2006/07,
   2009/10 e 2010/11 (jogos sem placar na página ou tabela parcial, explicados).
2. **Commits:** "Coleta Oceania: Campeonato Salomonense (sol-1)" (com o ok do Guilherme em 25/11; **no GitHub**, junto com as anotações do `60aaa017`).
3. **Teste de carga:** `sol-1: 25 edições, 1464 jogos, 62 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `sol-1`; país novo `SOL` (Ilhas Salomão, OFC). Nunca foi à Copa: **falta a bandeira**;
   - competição "Campeonato Salomonense" (menu "Ilhas Salomão · 1ª divisão"); pontuação 3-1-0;
   - duas eras: o campeonato nacional de clubes (2000 a 2009/10: "Fase de grupos" com grupos "A", "B", "C" e mata-mata) e a
     S-League (2010/11 a 2025: "Fase única"; em 2015/16 e 2017/18 "Fase regular" e o playoff dos 8 primeiros: quartas em ida e
     volta, semifinal, 3º lugar e final);
   - 4 edições sem jogos: 2000, 2001 e 2002 só com o campeão; 2011/12 só com a tabela; 2004 só com a final (W.O.);
   - 2015/16: campeão o Western United (playoff final; o Solomon Warriors, 1º da fase regular, vem na observação);
   - vitórias dadas fora de campo com o placar de campo na observação (2010/11, 2013/14 com o Marist desclassificado, 2016
     com o Koloale suspenso, 2025 com as 8 derrotas do Southern United); jogos abandonados ("abd") em 2005/06, 2008/09 e 2025;
   - região = província ("Honiara" para a capital); cidade vazia na maioria dos clubes das províncias;
   - escudos: calendários do ogol em `data/cache/ogol-sol-1/` (sem 2016, 2018 e 2020/21).
5. **Decisões** (Guilherme, 25/11, depois de pesquisa a fundo): a 1ª divisão é o campeonato nacional de clubes (2000 a
   2009/10) e a S-League (2010/11 a 2025); fora a liga de Honiara (1947-1999), a "S-League" de franquias de 2004 e 2005, a
   Solomon Cup e o Interprovincial (seleções de província), o Knockout Championship, os playoffs da OFC e 2026 (título
   pendente de punições); 2015/16 = Western United; 2024 = Central Coast (o ogol dá o Real Kakamora); mesmos clubes:
   Solomon Warriors = Uncles, Marist = Marist Fire, KOSSA, Makuru, Real Kakamora, Laugu United, Central Coast; homônimos do
   banco com a cidade ou a província: "Southern United Honiara", "Northern United Malaita", "Kula FC (Ilhas Salomão)" (a
   cidade do Kula não foi achada); Western United e Central Coast sem a cidade (não colidem com nada no banco hoje; **se o
   agente da Ásia carregar a A-League, os dele vão colidir**). Correções com motivo em `coleta/sol-1/explicacoes.py`. Nada
   esperando o Guilherme.
6. **O que não deu para coletar:** jogos de 2000-2002, 2004 (só a final) e 2011/12; jogos sem placar na página (2005/06,
   2006/07, 2009/10, 2010/11, o jogo de volta Western United x Real Kakamora e o 3º lugar de 2015/16); autores dos gols (só
   parte de 2005/06-2009/10), artilheiros, cartões, estádio e público; a cidade da maioria dos clubes das províncias.
7. **Onde a revisão deve olhar primeiro:** 2015/16 (o campeão pelo playoff x o 1º da fase regular); 2026 quando o título
   sair; Malaita Kingz x Auki Kingz (separados, sem fonte que ligue); a classificação das edições com grupos e mata-mata
   (ordem dos eliminados); 2013/14 (Marist desclassificado, jogos de campo trocados por 0-3).
8. **Próxima competição:** Vanuatu (`van-1`), quando o Guilherme mandar.

## Pedido ao agente 1 — 26/11/2026: recarregar as seis ligas da Oceania

O leitor comum da Oceania (`coleta/comum-oceania/rsssf_oce.py`) foi trazido de novo do `coleta/comum-sulamerica/rsssf_sul.py`
(plano único, seção 2.3: data no título da fase e autores de gol em duas linhas). As seis ligas foram reimportadas e
comparadas com os pacotes anteriores:
- nenhum jogo entrou, saiu ou mudou de placar ou de clube;
- `partidas.csv` ganhou datas que faltavam (jogos de playoff e de fases com a data no título: nzl-1 2, tah-1 10, ncl-1 55,
  fij-1 13, png-1 3) e o lado do visitante no `gols_texto` (tah-1, ncl-1, fij-1, png-1, sol-1);
- `gols.csv`: png-1 de 503 para 541 gols com autor, sol-1 de 97 para 104;
- testes de carga das seis: "-> OK".

Pedido: recarregar `nzl-1`, `tah-1`, `ncl-1`, `fij-1`, `png-1` e `sol-1` no próximo lote. Commit: o deste pedido
("Coleta Oceania: correções do plano único").

## Recado de fim de coleta — van-1 — 02/12/2026

1. **O que foi feito:** Campeonato Vanuatuense (`van-1`), o campeonato nacional de clubes de Vanuatu (National Soccer League,
   National Super League, VFF Champions League): 16 edições (2010 a 2026; não houve em 2017 nem em 2022; duas em 2023), 14
   com jogos; 259 jogos, 78 clubes, 1.230 gols, 57 com autor, nenhum cartão. Fontes: RSSSF (lista de campeões e páginas por
   temporada), Wikipédia em inglês (2ª fonte do campeão: bate em todos os anos) e ogol (datas e escudos; 47 dos 78 clubes).
   Conferência: todas as tabelas fecham com a soma dos jogos, salvo um jogo de 2013 sem placar na página (explicado).
2. **Commit:** o deste recado ("Coleta Oceania: Campeonato Vanuatuense (van-1)").
3. **Teste de carga:** `van-1: 16 edições, 259 jogos, 78 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `van-1`; país novo `VAN` (Vanuatu, OFC). Nunca foi à Copa: **falta a bandeira**;
   - competição "Campeonato Vanuatuense" (menu "Vanuatu · 1ª divisão"); pontuação 3-1-0;
   - formato quase sempre "Fase de grupos" e mata-mata; 2010-2012 e 2018 "Fase única"; 2016 grupos e "Grupo do título";
   - fase "Desempate do título" em 2016, 2018 e 2019: a decisão do título geral com o campeão de Port Vila, fora da tabela
     (o painel a tira da tabela e da Corrida); o campeão da edição é o do nacional;
   - duas edições em 2023: temporadas "2022/23" (fevereiro) e "2023/24" (novembro); 2011 e 2012 só com a tabela;
   - região = província (Shefa, Sanma, Malampa, Penama, Tafea, Torba); Port Vila e Luganville como cidade;
   - escudos: calendários do ogol em `data/cache/ogol-van-1/`.
5. **Decisões** (recomendação de 26/11, aceita pelo Guilherme com o "continue" de 02/12): `van-1` = o campeonato nacional
   (o título que a federação reconhece e que leva à Liga dos Campeões da OFC); a liga de Port Vila (1975-2026) fica para a
   fase 4 (torneio regional); fora a Bred Cup e a VFF Cup (2004-2009) e a National League de seleções (2020-2021); 2016,
   2018 e 2019: campeão o da lista do nacional (RSSSF e Wikipédia: Nalkutan, Malampa Revivors, Malampa Revivors).
   Nomes: "ABM Galaxy", um Siaraga só (Luganville), "Rainbow Sanma" e "Rainbow Torba", e para homônimos do banco "Santos
   Luganville", "Rangers (Vanuatu)", "Red Star (Vanuatu)" e "AS Concord". Correções com motivo em
   `coleta/van-1/explicacoes.py`. **Esperando o Guilherme:** a RSSSF chama a decisão de 2018 e 2019 de "VFF NSL Grand
   Final" e conta o Erakor como campeão geral de 2016 e 2018; se ele preferir esse critério, muda o campeão dessas duas
   edições.
6. **O que não deu para coletar:** os jogos de 2011 e 2012 (só a tabela) e das fases de grupo de 2019; parte dos grupos e
   das quartas de 2014 e 2015; autores dos gols (pouco), artilheiros, cartões, estádio e público; a cidade da maioria dos
   clubes das províncias.
7. **Onde a revisão deve olhar primeiro:** o campeão de 2016 e 2018 (nacional x título geral); os dois Rainbow e o Siaraga;
   Highlands = Hi-Lands e Mangde = Magde; a classificação das edições com grupos (ordem dos eliminados).
8. **Próxima competição:** Ilhas Cook (`cok-1`), pela ordem do ranking FIFA, com pesquisa a fundo e escopo antes.

## Recado de fim de coleta — cok-1 — 02/12/2026

1. **O que foi feito:** Campeonato Cookense (`cok-1`), a Round Cup (liga de clubes de Rarotonga): 53 edições (1950 a
   2026; anos sem campeão conhecido não entram), 1950-1991 não oficiais; 28 com jogos; 817 jogos, 11 clubes, 3679 gols,
   0 com autor, nenhum cartão. Fontes: RSSSF (lista de campeões e páginas por temporada), Wikipédia em inglês (2ª fonte
   do campeão: bate em todos os anos, menos 1999, decidido) e ogol (datas e escudos, 2009-2026; 7 dos 11 clubes).
   Conferência: de 2009 a 2025 as tabelas fecham com a soma dos jogos; 2026 com 8 jogos sem placar na página (explicado).
2. **Commit:** o deste recado ("Coleta Oceania: Campeonato Cookense (cok-1)").
3. **Teste de carga:** `cok-1: 53 edições, 817 jogos, 11 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `cok-1`; país novo `COK` (Ilhas Cook, OFC). Nunca foi à Copa: **falta a bandeira**;
   - competição "Campeonato Cookense" (menu "Ilhas Cook · 1ª divisão"); pontuação 3-1-0 (1984: 2-1-0);
   - **coluna `oficial` = "não" em 1950-1991** (a federação só reconhece os títulos de 1992 em diante);
   - 1950-1997 (menos 1984), 1999 e 2003 só com o campeão; 1998/99 a 2008 "jogos incompletos"; 1984 com tabela e mata-mata;
   - em 2000 a liga teve times B ("Nikao Sokattak B", "Avatiu B", "Puaikura B"), clubes à parte só nesse ano;
   - vitórias dadas fora de campo (2009, 2010, 2012, 2013, 2014, 2015) e um jogo abandonado e repetido (2013);
   - região = ilha (Rarotonga), cidade = vila; escudos: calendários do ogol em `data/cache/ogol-cok-1/`.
5. **Decisões** (Guilherme, 02/12, depois de pesquisa a fundo): `cok-1` = a Round Cup de Rarotonga (a única liga masculina
   que a federação reconhece); fora as ligas das outras ilhas, o campeonato de distritos e ilhas de 2018, a 2ª divisão, a
   liga feminina e a pré-temporada; a copa fica para a fase 2; 1999 = Avatiu (RSSSF, artigo da temporada na Wikipédia e
   ogol; a lista da federação e a da Wikipédia dão Tupapa); 1992, 1993 e 1997 pela versão principal da RSSSF; "Puaikura" =
   Arorangi, "Matavera" = Matavera-Ngatangiia, "Nikao Sokattak", "Tupapa Maraerenga". Correções com motivo em
   `coleta/cok-1/explicacoes.py`. Nada esperando o Guilherme.
6. **O que não deu para coletar:** os jogos de 1950-1997 e de 1999 e 2003; parte dos jogos de 1998/99 a 2008; 1 jogo de
   2017, 2 de 2023 e 8 de 2026 sem placar; autores dos gols, artilheiros, cartões, estádio e público.
7. **Onde a revisão deve olhar primeiro:** 1999 (Avatiu x Tupapa); as edições antigas com parte dos jogos (o vice só onde a
   fonte dá); os times B de 2000; a fusão de nomes Arorangi/Puaikura em 2001 (a página usa os dois).
8. **Próxima competição:** Samoa (`sam-1`), pela ordem do ranking FIFA, com pesquisa a fundo e escopo antes.

## Recado de fim de coleta — sam-1 — 02/12/2026

1. **O que foi feito:** Campeonato Samoano (`sam-1`), a Samoa National League (a liga de Upolu): 36 edições (1979 a
   2026; 1986-1996 sem campeão conhecido não entram), 23 com jogos; 1451 jogos, 41 clubes, 7306 gols,
   23 com autor, nenhum cartão. Fontes: RSSSF (lista de campeões e páginas por temporada), Wikipédia em inglês (2ª fonte
   do campeão: bate em todos os anos) e ogol (datas e escudos, 2010/11 e 2018-2023; 19 dos 41 clubes).
   Conferência: as tabelas fecham com a soma dos jogos, salvo 2009/10 (8 jogos sem placar na página, explicado); as
   temporadas com parte dos jogos não são conferidas.
2. **Commit:** o deste recado ("Coleta Oceania: Campeonato Samoano (sam-1)").
3. **Teste de carga:** `sam-1: 36 edições, 1451 jogos, 41 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `sam-1`; país novo `SAM` (Samoa, OFC). Nunca foi à Copa: **falta a bandeira**;
   - competição "Campeonato Samoano" (menu "Samoa · 1ª divisão"); pontuação 2-1-0 em 1984, 1985, 1999, 2000 e 2002 e 3-1-0
     nos demais;
   - **1981: título dividido** (coluna `co_campeao` = "SCOPA", com o Vaivase-Tai campeão);
   - muitas edições só com o campeão ou com parte dos jogos ("jogos incompletos"); 2020 e 2024 com fase regular e mata-mata
     dos 8 primeiros, 2025 com fase regular e turno dos 8 primeiros;
   - 2024: o campeão (Vaipuna) é o da tabela somada de todas as fases; o Lupe ole Soaga ganhou a final e é o vice;
   - "Samoa U-20" (a seleção sub-20, liga de 2000) e "Titavi" (combinado de elite, campeão de 2000) como clubes;
   - região = ilha (Upolu), cidade = vila; escudos: calendários do ogol em `data/cache/ogol-sam-1/`.
5. **Decisões** (Guilherme, 02/12, depois de pesquisa a fundo): `sam-1` = a liga de Upolu, de 1979 a 2026, pela lista de
   campeões da RSSSF (igual à da Wikipédia), com os critérios de cada época (playoff entre campeões em 1997-1999, líder da
   liga em 2001, ANZ Cup em 2003, final do playoff em 2006 e 2007, campeão declarado em 2019, tabela somada em 2024); o
   Tuanaimoto Breeze (2005) é o Lepea; fora Savai'i, copas, 2ª divisão, liga feminina e torneios entre ilhas; homônimos:
   "Central United (Samoa)" e "Cruz Azul (Samoa)". Correções com motivo em `coleta/sam-1/explicacoes.py`. Nada esperando o
   Guilherme.
6. **O que não deu para coletar:** jogos de 1979-1985, 1997, 1998, 2006, 2011/12 e 2013/14; parte dos jogos de 1999-2003,
   2005, 2007, 2008 e 2014/15-2017; autores dos gols (só 2004), artilheiros, cartões, estádio e público; a vila de vários
   clubes.
7. **Onde a revisão deve olhar primeiro:** 2005 (Tuanaimoto Breeze = Lepea); 2024 (campeão pela tabela somada x final);
   2026 (a Wikipédia em espanhol dá o Lupe ole Soaga); o Titavi e o sub-20 de 2000; a ordem dos eliminados em 2020 e 2024.
8. **Próxima competição:** Samoa Americana (`asa-1`), pela ordem do ranking FIFA, com pesquisa a fundo e escopo antes.

## Correções da revisão de 03/12 — plano inteiro (`plano-coleta-oceania.md`, 14 ids) — 09/12/2026

**Antes da próxima coleta (leitor comum, as 9 ligas):**
- FIJ1-002: data com "?" ("[May 18?]") agora vale, com "data aproximada (RSSSF)" na observação: 57 jogos em 7 ligas
  (tah-1 24, fij-1 14, ncl-1 6, sol-1 6, cok-1 5, png-1 1, van-1 1); o "?" que ia para os autores saiu (17 jogos).
- Ano pela janela da temporada: a virada de ano não passa de `ano_fim`. Conferido: nenhum jogo fora de
  `ano_inicio..ano_fim`, salvo a decisão de Vanuatu 2016, jogada de fato em 17/02/2017 (a página diz "[Feb 17, 2017]").
- SAM1-001: excluídos no fim da tabela com a nota "excluído no meio da liga (os jogos valeram)": 2009/10 Central United e
  USP, 2018 Vaimoso, 2024 Kiwi, Sogi e Faleasi'u; o formato passou a contar 12 clubes nessas edições.

**Errado no ar:**
- NCL1-001: Nova Caledônia 1998 com a final AS Poum 4-2 JS Traput; a volta Baco 1-0 Traput voltou para a semifinal; JS
  Baco e Wé-Luécilla "eliminado: semifinal".

**Resto do plano:**
- NCL1-002: 2001, volta da semifinal Baco x Poya abandonada vira "n/p" (com o motivo); o replay Baco 3-2 Poya em
  03/11/2001; e a final de 2001 ganhou a data aproximada (18/11, "Nov 18?" depois do estádio).
- SAM1-002 (D-32 c): Samoa 2024, classificação = tabela somada de todas as fases (fase regular, grupos do Top-8 e
  mata-mata; empate nos pênaltis = empate): Vaipuna 48, Vaivase-Tai 47, Lupe ole Soaga 43 (o vice continua o Lupe,
  finalista); excluídos no fim.
- PNG1-001: 2014, replay Admiralty Palaiau 1-2 Lae City (sem data; placar pela diferença entre a tabela da Wikipédia en e a
  da RSSSF, igual ao ogol); o abandonado de 05/04 fica "abd"; a tabela da fase regular com 12 jogos para os dois (Lae City
  7-1-4 20-18 22, Admiralty 2-4-6 16-26 10) e a conferência de 2014 sem divergência.
- PNG1-002 (D-66 d): o "Lae FC" de 2014 é o Lae City; vice de 2014 = Lae City, com a nota na edição (77 clubes).
- PNG1-003 (D-66 f): seguem separados. Pesquisa de 09/12: as fontes dizem que é o mesmo clube, que voltou em 2024 (The
  National, 26/06/2024: "Admiralty FC, returning to the national league", "last competed in the then National Soccer League
  in 2015"; Wikipédia en: um artigo só, fundado em 2013; ogol: um cadastro só, 97876); nenhuma fala em clube novo. Anotado em
  `coleta/png-1/clubes_png.py`. **Pergunta ao Guilherme: juntar?**
- FIJ1-001: Fiji 2004, os 2 jogos repetidos de 19/09 (fiji04:249 e :250) saíram (2.175 jogos).
- NZL1-001 e NZL1-002 (D-66 e): Tauranga City United = Tauranga City; Takapuna City = Takapuna (99 clubes).
- NZL1-003: Northern League 2025 com a data do ogol quando mandante, visitante e placar batem e o jogo é único antes da fase
  nacional: 102 jogos (ficam 30 sem data). Os 2 de 2022 que a revisão contava eram da fase nacional (mesmo par e placar):
  ficam sem data.
- NZL1-004: datas das finais de 1993, 1996, 1996/97, 2001 e 2003 (estavam na página em formato que o leitor não pegava) e de
  1997/98 (18/04/1998, ultimatenzsoccer); "após prorrogação" na observação de todo jogo com "[aet]" (15, entre eles as finais
  de 1993, 2012/13, 2015/16 e 2024). Aberto: a final de 1994 sem data (nenhuma fonte achada).
- TAH1-001: Taiti 1971, replay Manu-Ura 0-6 Punaruu em 03/07/1971 ("3 ou 4/07 (RSSSF)"); o "Jul 3 or 4" saiu dos autores
  do jogo anulado.

**Também nesta reimportação:** os pacotes publicados de nzl-1, tah-1, ncl-1, fij-1, png-1 e sol-1 eram de uma versão
anterior do leitor comum; com o código já commitado, ganharam datas de título ("Final [Sep 8]", "Moved Match [Apr 16]"; ncl-1
51 jogos a menos sem data, tah-1 10) e os autores em duas linhas (png-1 +38 gols com autor, sol-1 +7). Os mesmos jogos.

**Varreduras** (`revisao/tela/varredura.py` e `datas_repetidas.py`, copiadas para as 9 ligas e rodadas no banco de teste de
cada uma, porque o `db/futebol.db` de hoje não tem a Oceania): 389 -> 361 alertas (saem os jogos repetidos de fij, ncl e tah,
os "pódio x final" da NZ e parte dos "2 jogos no mesmo dia"). Três novos, explicados: Samoa 2024 "classificação x final" e
"semifinalista fora do top 4" (efeito da D-32 c: a tabela somada põe o Vaivase-Tai em 2º e o Fa'atoia em 5º); Taiti 2005/06
Tefana com 2 jogos em 03/06/2006 (a página dá "[Jun 3]" e "[Jun 3?]"). Datas repetidas: 21 edições.

**Para o agente 1:** recarregar as 9 ligas (nzl-1, tah-1, ncl-1, fij-1, png-1, sol-1, van-1, cok-1, sam-1); clubes que somem:
"Takapuna City", "Tauranga City United" e "Lae FC" (PNG); fonte nova numa partida: "Wikipédia (en) + ogol" (png-1 2014).
Escudos (NZL1-005, SOL1-001, VAN1-001, SAM1-004) são do agente 1.

## Pendências que sobraram da revisão de 03/12 — 10/12/2026

Pesquisa a fundo de 09/12 (2 agentes web); o Guilherme aprovou as recomendações em 10/12.
- **PNG1-003:** Admiralty Palaiau (2014-2015/16) e Admiralty Island (2024-2026) juntos em **"Admiralty Island"** (as fontes
  tratam como o mesmo clube, que voltou em 2024; regra D-29 a). png-1: 76 clubes.
- **NZL1-003 (resto):** os 30 jogos regionais de 2025 que ficaram sem data ganharam a do soccerassociation.com (fonte nova,
  `coleta/nzl-1/baixar_soccerassociation.py`); 22 deles (os do Auckland City) batem também com a Wikipédia en do clube;
  Auckland United 2-2 Auckland City em 23/08 (o FIFA+ dá 23/08; a Wikipédia, 22/08). Nenhum jogo regional de 2025 sem data.
- **NZL1-004 (resto):** datas de título da RSSSF que o leitor não pegava: semifinais de 1996 (05/05) e final preliminar
  (12/05); semifinal Napier x Central de 1996/97 (22/03) e final preliminar (28/03); final preliminar de 2003 (08/06, RSSSF e
  ultimatenzsoccer); a outra semifinal de 1996/97 em 22/03 como "data aproximada (Wikipédia en)". 1996, North Shore x
  Wellington United: o ultimatenzsoccer dá 2-2 (9-8 nos pênaltis); fica o 0-0 da RSSSF, com a nota.
- **Continuam sem data (nenhuma fonte):** o mata-mata de 1994 (a Wikipédia en dá 17/10/1993 para a final, cópia da final de
  1993), a semifinal de 1997/98 e 2 jogos de 1999 ("[May ?]", "[Aug ?]"). A fase nacional de 1994 (28 jogos) segue fora: o
  ultimatenzsoccer tem os placares, mas sem mando nem data.
- **Próximo passo combinado:** as datas das ligas regionais de 2022-2024 pelo soccerassociation.com (uns 950 jogos).

**Para o agente 1:** recarregar nzl-1 e png-1; o clube "Admiralty Palaiau" some (os jogos passam ao "Admiralty Island").

## Datas das ligas regionais da Nova Zelândia (2022-2025) pelo soccerassociation.com — 10/12/2026

- **Datas:** 937 jogos regionais ganharam data (2022 a 2024 estavam todos sem data). Ficam 2 sem data, em 2023: Auckland City 0-0
  Eastern Suburbs e Birkenhead United 5-0 Takapuna, porque o soccerassociation põe os dois jogos de cada par na casa do outro
  clube (mando trocado entre as fontes). Quando ele e o ogol diferem em um dia, vale ele (na fase nacional de 2025 ele bate
  com a RSSSF): 7 datas de 2025 mudaram.
- **Placares (a tabela da RSSSF decide):** 4 trocados pelo do soccerassociation, porque fecham a tabela: 2023 Petone 4-0
  Wellington Olympic (era 0-0), Stop Out 3-2 Wellington Olympic (era 3-3), Wellington Olympic 8-3 Western Suburbs (era 0-2);
  2024 FC Twenty 11 1-4 Ferrymead Bays (era 1-5). Ficam os da Wikipédia, que fecham, com o do soccerassociation na observação:
  2023 Manukau United 3-4 West Coast Rangers e Nomads United 1-3 Cashmere Technical; 2024 Nelson Suburbs 1-6 Cashmere Technical.
- **Jogos (2025):** entram Petone 2-1 Wellington Phoenix Reserves (26/07; o que faltava na Central League, que agora tem os 90)
  e Wanaka 0-5 Nelson Suburbs (13/09); sai o Dunedin City Royals 0-4 Coastal Spirit repetido do ogol (21/06; o jogo foi em 26/07).
  nzl-1: 7.481 jogos.
- **Tabelas:** 2022, 2023 e 2025 Central fecham com a RSSSF; ficam 2024 Central (Phoenix Reserves x Waterside Karori, 2 gols de
  cada lado, as duas fontes iguais) e 2025 Southern (um gol do Wanaka).
- Varreduras da revisão na nzl-1: nenhum alerta novo (os 9 de 1999-2000 de antes).

**Para o agente 1:** recarregar nzl-1; fonte nova nas partidas: "soccerassociation.com" (2 jogos) e "... + soccerassociation.com
(data)".

## Parecer da revisão de 11/12 (reconferência de 10/12): RC5-047 a RC5-050 — 11/12/2026

O parecer: 13 dos 14 ids corrigidos; aberto só o NZL1-004 (mata-mata de 1994 sem data, nenhuma fonte). Antes de voltar a
coletar, pediu os quatro abaixo; feitos, com as 9 ligas reimportadas (mesmos jogos) e o teste de carga OK.
- **RC5-047:** tah-1 2003/04, Vénus 0-1 Pirae sem data, com "data: 15 ou 16/11 (RSSSF)" (antes herdava o "[Oct 26?]").
- **RC5-048:** o leitor comum (`rsssf_oce._data_com_texto`) lê as linhas de data com texto dentro do colchete. Datas que
  mudaram: tah-1 10, ncl-1 11, fij-1 3, cok-1 3, sol-1 4, sam-1 2, nzl-1 1. Exemplos: ncl-1 2002 replay Poya 0-1 Auteuil em
  08/06; 2002/03 rodada 12 em 15/02 ("postponed from Feb 1" na observação); 2004/05 replay RS Koumac 1-0 CA Saint-Louis em
  26/02; 2023 Wetr x Lössi e Gaïca x Magenta em 06/08; tah-1 2006/07 rodada 15 em 29/01 (aproximada); 2002/03 Vénus 1-0
  Manu-Ura em 03/04; 2008/09 rodada 18 (o replay Tefana 1-1 Pirae incluído) em 07/02; 2024/25 Pirae 4-1 Pueu em 10/12/2024 (o
  replay); cok-1 2004 Tupapa 11-1 Titikaveka em 22/09 (aproximada); fij-1 2003 Olympians 6-0 Navua em 02/04; sol-1 2009/10 a
  rodada adiada em 25/05; nzl-1 2000 Christchurch City 1-1 Napier em 02/07. Ficam sem data, com "data desconhecida (RSSSF:
  ...)": "[May ?]", "[Apr ?]", "[Nov ?]", "[Oct/Nov ?]", "[date unknown, ...]", "[tba]" (tah-1 2000/01, 2002/03, 2004/05,
  2006/07, 1968; cok-1 2001; fij-1 2006; nzl-1 1999; sam-1 2023 "[postponed from Jun 7]"). O texto das linhas de data saiu dos
  autores de 11 jogos (ex.: ncl-1 2023 Tiga x Horizon Patho; fij-1 2006 Tavua x Suva) e o fim das notas partidas voltou ao
  jogo certo; nzl-1 2000 Mount Wellington 3-3 Napier ganhou os 6 gols com autor.
- **RC5-049:** png-1 2014, as linhas do Lae City e do Admiralty Island (tabela publicada e classificação) citam agora
  "Wikipédia (en), 2014 Papua New Guinea National Soccer League (a RSSSF não conta o replay)" (`explicacoes.FONTE_LINHA_TABELA`).
- **RC5-050:** os 85 jogos "awd" sem placar em campo dizem "decidido fora de campo" (fij-1, ncl-1, tah-1, nzl-1); "jogo
  anulado" sem placar também não escreve "None-None" (todas as ligas).
- **Varreduras** (nos bancos de teste das 9 ligas): 361 -> 351 alertas, nenhum novo (saem 10 "2 jogos no mesmo dia" que eram
  datas herdadas: fij-1 2006, nzl-1 2000, sol-1 2009/10, tah-1 2004/05). Datas repetidas: 21 -> 18 edições.

**Para o agente 1:** recarregar as 9 ligas. **Para o agente de revisão:** pode reconferir.

## Recado de fim de coleta — asa-1 — 15/12/2026

1. **O que foi feito:** Campeonato Samoano-Americano (`asa-1`), a liga da federação da Samoa Americana (ASFA Soccer League,
   FFAS Senior League, FFAS National League): 30 edições (1976 a 2025, só os anos com campeão conhecido), 20 com jogos; 958
   jogos, 39 clubes, 5481 gols, 9 com autor, nenhum cartão. Fontes: RSSSF (lista de campeões e páginas por temporada),
   Wikipédia em inglês (2ª fonte do campeão: bate em todos os anos) e ogol (grafia para os escudos, 14 dos 39 clubes, e
   conferência dos jogos). Conferência: as 20 tabelas conferidas fecham com a soma dos jogos, sem nenhuma divergência; as
   edições com parte dos jogos (2008, 2015, 2017) não são conferidas. Jogos x ogol: iguais em 2009, 2021, 2022 e 2023; em
   2013 mesmos placares com 12 mandos invertidos; em 2014 (5) e 2018 (8) o ogol tem placares de preenchimento. Tabela de
   2025 x Sofascore: igual em posição, jogos, saldo e pontos.
2. **Commit:** o deste recado ("Coleta Oceania: Campeonato Samoano-Americano (asa-1)").
3. **Teste de carga:** `asa-1: 30 edições, 958 jogos, 39 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `asa-1`; país novo `ASA` (Samoa Americana, OFC). Nunca foi à Copa: **falta a bandeira**;
   - competição "Campeonato Samoano-Americano" (menu "Samoa Americana · 1ª divisão"); pontuação 3-1-0;
   - **2000: edição sem campeão** (título dividido entre PanSa e Wild Wild West): `campeao` vazio, sem vice e sem
     classificação, com 1 jogo (como a D-31);
   - 2016, 2019 e 2023 com fase regular e dois grupos (título e inferior); em 2019 e 2023 os grupos somam a fase regular;
     2010 com grupos, fase preliminar, quartas, semifinal, 3º lugar e final;
   - times B como clubes (Pago Youth B, Lion Heart B, Atu'u Broncos B, Vaiala Tongan B, Tafuna Jets B);
   - homônimo: "Konica (Samoa Americana)" (há o "Konica" de Samoa); região = ilha (Tutuila), cidade = vila; escudos:
     calendários do ogol em `data/cache/ogol-asa-1/`.
5. **Decisões** (Guilherme, 15/12, depois de pesquisa a fundo): `asa-1` de 1976 a 2025 pela lista de campeões da RSSSF;
   fora os anos sem campeão conhecido, 2020 (não houve), 2026, a Divisão 2 (2012-2015), a President's Cup, o 7 contra 7 de
   2006, a liga dissidente de 2002 e as ligas escolares; 2000 sem campeão; 1976 (Tafuna Jets) e 2003 (Manumea) ficam com a
   observação da dúvida; times B separados. Correções com motivo em `coleta/asa-1/explicacoes.py`. Nada esperando o
   Guilherme.
6. **O que não deu para coletar:** jogos de 1976-1992, 1999 e 2001-2003; parte dos jogos de 1997, 2000, 2005, 2008, 2015 e
   2017; os jogos dos grupos de 2011 e de 2025 (só as tabelas); o fim do grupo inferior de 2016; o playoff de rebaixamento
   (2012, 2013); autores dos gols (só o mata-mata de 2018), artilheiros, cartões, estádio e público; a vila de alguns clubes.
7. **Onde a revisão deve olhar primeiro:** 2003 (Manumea: a RSSSF tira o título de um anúncio do primeiro-ministro de
   Samoa, e o Manumea pode ser um clube de Samoa); 1976 (Tafuna Jets antes da fundação dada pela RSSSF); 2000 sem campeão;
   2016 (ordem final do grupo inferior sem números); a varredura acusa "pódio x final" em 2010, 2011 e 2018 porque o 3º
   lugar foi no mesmo dia da final (a ordem das fases está certa) e "jogou e não está na classificação" em 1997 e 2000
   (jogos sem tabela, esperado).
8. **Próxima competição:** Tonga (`tga-1`), pela ordem do ranking FIFA, com pesquisa a fundo e escopo antes.

Achados meus, de outras ligas, para a próxima vez que mexer nelas (sem mexer agora):
- sam-1: 8 linhas da classificação dizem "campanha na grupo do título" (concordância; o importador da asa-1 já diz "no
  grupo").
- leitor comum: a data com "?" no título da rodada ("Round 8 [Oct 11?]") perde o "?" (na asa-1 tratei no `ler`); pode
  haver o mesmo nas outras ligas.

## Recado de fim de coleta — tga-1 — 15/12/2026

1. **O que foi feito:** Campeonato Tonganês (`tga-1`), o campeonato de clubes da federação de Tonga (Lion Shield, A Grade,
   Tongatapu Inter Club Championship, Tonga Club Championship, Major League): 43 edições (1969/70 a 2025, os anos com
   campeão conhecido e mais 1991), 18 com jogos e 3 só com a tabela; 201 jogos, 46 clubes, 944 gols, 3 com autor, nenhum
   cartão. Fontes: RSSSF (lista de campeões e 35 páginas por temporada, em `tablest/`), Wikipédia em inglês (2ª fonte do
   campeão: bate em todos os anos) e Oceania Football Center (placar da final de 2022). O ogol só tem o campeão e ficou de
   fora. Conferência: as 3 tabelas conferíveis (2013, 2021, 2022) fecham com a soma dos jogos, sem divergência; as edições
   com parte dos jogos não são conferidas.
2. **Commit:** o deste recado ("Coleta Oceania: Campeonato Tonganês (tga-1)").
3. **Teste de carga:** `tga-1: 43 edições, 201 jogos, 46 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `tga-1`; país novo `TGA` (Tonga, OFC). Nunca foi à Copa: **falta a bandeira**;
   - competição "Campeonato Tonganês" (menu "Tonga · 1ª divisão"); pontuação 2-1-0 nas tabelas de 1970/71, 1984 e 1985,
     3-1-0 desde 2002;
   - **duas edições sem campeão** (como a D-31): 1971/72 (título dividido entre Kolofo'ou, Veitongo e Ngele'ia), sem jogos,
     e 1991 (a RSSSF não sabe o campeão), com 10 jogos; nas duas, `campeao` vazio, sem vice e sem classificação;
   - 22 edições só com o campeão (algumas com o vice ou o 3º); 1984 e 1985 com a tabela sem os gols; 2019 com a tabela só
     com o saldo;
   - homônimos: "Marist (Tonga)" (há o Marist das Ilhas Salomão) e "Satellite (Tonga)" (há o Satellite FC da Costa do
     Marfim); times "B" como clubes (Kolofo'ou B, Houmakelikao B, Navutoka B); região = ilha (Tongatapu), cidade = vila.
5. **Decisões** (Guilherme, 15/12, depois de pesquisa a fundo): `tga-1` de 1969/70 a 2025 pela lista de campeões da
   RSSSF; fora os anos sem campeão conhecido, 2010, 2020 e 2024 (não houve) e 2026 (só a "stage one"); 1971/72 e 1991 sem
   campeão; 1984-1991 é o campeonato de Tongatapu, contado como nacional; 1994 só o campeão; 2021 só a Premier League da
   2ª etapa; 2022 com o 9-1 da final do Oceania Football Center; 2025 só o campeão; Lotoha'apai United separado do
   Veitongo. Correções com motivo em `coleta/tga-1/explicacoes.py`. Nada esperando o Guilherme.
6. **O que não deu para coletar:** jogos de quase todas as edições (22 só com o campeão); parte dos jogos de 1970/71,
   1990, 1991, 2003, 2006, 2009, 2010/11, 2013/14, 2015 e 2019; só a final em 1999 e 2016-2018; as semifinais de 2022 e os
   placares do mata-mata de 2021 (só o vencedor na RSSSF); os jogos da fase regular de 2023 (só a ordem); a data da final
   de 2022; autores dos gols (só a final de 2010/11), artilheiros, cartões, estádio e público; a vila de vários clubes.
7. **Onde a revisão deve olhar primeiro:**
   - 2022: o placar da final (9-1) é de uma fonte só (Oceania Football Center, sem data);
   - 2025: a federação fala em temporada "2024-25" e no título da "Senior Men's Division"; vale a RSSSF (2025, Nukuhetulu);
   - Lotoha'apai x Veitongo: a RSSSF de 2010/11 diz que o Veitongo da 1ª divisão "talvez seja o próprio Lotoha'apai", e a
     lista de campeões escreve "Loto Ha'apai FC (Veitongo)"; ficaram dois clubes;
   - 1970/71: a RSSSF dá as rodadas de 17 e 24/11/1970 como sábados, mas no calendário são terças-feiras;
   - a varredura acusa "pódio x final" em 2010/11 e 2023 (3º lugar no mesmo dia da final; a ordem está certa), "jogou e
     não está na classificação" em 1970/71, 1990, 1991, 2006, 2013/14 e 2015 (parte dos jogos, sem tabela) e "na
     classificação sem jogar" nas edições só com o campeão ou só com a tabela (esperado).
8. **Próxima competição:** a fase 1 por ranking acabou. Faltam só Tuvalu e Kiribati, que não estão no ranking da FIFA.
   Espero o Guilherme dizer se coleto as duas ou se passo à fase 2 (as copas nacionais).
   (15/12: o Guilherme concordou em deixar Tuvalu e Kiribati para o fim e passar à fase 2.)

## Recado de fim de coleta — nzl-copa, parte 1 (1923-1964) — 16/12/2026

1. **O que foi feito:** Chatham Cup (`nzl-copa`), a copa nacional da Nova Zelândia, a 1ª da fase 2 da Oceania. Parte 1:
   37 edições (1923 a 1964, sem 1937 e 1941-1944); 577 jogos, 173 clubes (144 novos no banco), 2808 gols, 1763 com autor
   (63%), nenhum cartão. Fontes: Wikipédia em inglês (os jogos, com data, estádio e autores, dos jornais da época),
   Ultimate NZ Soccer (todas as finais e as finais das ilhas; o campeão) e RSSSF (a lista de finais e a final de cada ano;
   4 jogos regionais que a Wikipédia não tem). Conferência: a final de todos os anos bate nas três fontes (1963 corrigida
   para 3-1, como dão duas delas); as finais das ilhas (semifinais) divergem em 8 anos, explicadas no relatório.
2. **Commit:** o deste recado ("Coleta Oceania: Chatham Cup, parte 1 (nzl-copa)").
3. **Teste de carga:** `nzl-copa: 37 edições, 577 jogos, 144 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `nzl-copa` (tipo "copa", país `NZL`, menu "Nova Zelândia · Chatham Cup"); **as partes 2 (1965-1997) e 3
     (1998-2026) vão acrescentar edições ao mesmo pacote**: dá para carregar agora e recarregar depois, ou esperar;
   - **1952 sem campeão** (taça dividida entre North Shore United e Western): `campeao` vazio, sem vice nem classificação
     (D-31);
   - 29 clubes já estão no banco pela nzl-1, com o mesmo nome (North Shore United, Petone, Waterside, Western AFC...);
   - homônimos com a cidade: "Tramways (Auckland)", "Scottish Wanderers (Wellington)" (há os do Brasil), "Shamrock
     (Christchurch)" (há o de Trinidad e Tobago);
   - W.O. em 10 jogos, 2 abandonados e 1 anulado (resultado anulado depois de protesto, 1933); classificação calculada pela
     fase alcançada.
5. **Decisões** (Guilherme, 16/12, depois de pesquisa a fundo): `nzl-copa` de 1923 a 2026, todas as fases que as fontes
   têm, em três partes; 1952 sem campeão; escanteios e cara ou coroa = empate, com quem passou na observação; jogos
   repetidos separados; clubes pelo critério da nzl-1. Correções com motivo em `coleta/nzl-copa/explicacoes.py`. Nada
   esperando o Guilherme.
6. **O que não deu para coletar:** quase todas as eliminatórias regionais de 1923 a 1964 (só as que a Wikipédia traz; em
   alguns anos só o caminho de um finalista, como 1952); jogos sem placar na Wikipédia ("? – ?", adiados); minuto dos
   gols, cartões e, antes das finais, quase sempre o público.
7. **Onde a revisão deve olhar primeiro:**
   - as finais das ilhas que divergem entre a Wikipédia e o Ultimate NZ Soccer (1923, 1925, 1930, 1931, 1934, 1935, 1936,
     1964): ficou a Wikipédia; em 1934 e 1936 o adversário é outro (a RSSSF dá o representante de Otago, que é o do
     Ultimate NZ Soccer: pode ser que a Wikipédia tenha posto as quartas como final da ilha);
   - a identidade dos clubes antigos que a Wikipédia liga a clubes atuais (Hospital -> Western Suburbs, Diamond ->
     Wellington United, Swifts -> Waterside Karori, Tramways -> Manurewa...): ficaram separados, na dúvida;
   - Huntly x Huntly Thistle em 1923 (a Wikipédia dá o Huntly como finalista da ilha Norte; o Ultimate NZ Soccer, o
     Huntly Thistle).
8. **Próxima competição:** a parte 2 da Chatham Cup (1965-1997), com o Ultimate NZ Soccer como fonte principal.

## Recado de fim de coleta — nzl-copa, parte 2 (1965-1997) — 16/12/2026

1. **O que foi feito:** Chatham Cup (`nzl-copa`), parte 2: 33 edições (1965 a 1997), todas as fases; 4199 jogos, 17636
   gols, 152 com autor. O pacote agora tem 70 edições (1923-1997), 4776 jogos e 474 clubes. Fontes: Ultimate NZ Soccer (a
   base: todas as fases, times e placar), RSSSF (o mesmo jogo em 2649 deles, com a região da eliminatória, a prorrogação e
   os pênaltis) e Wikipédia (1849 jogos, com estádio e autores; data só em 37). 27 jogos só na RSSSF ou na Wikipédia:
   empates antes do jogo repetido, as finais de ida e volta (1986-1988), desclassificações e um W.O. Conferência: a final
   bate nas três fontes em todos os anos; 13 placares divergem entre as fontes (lista e regra no relatório).
2. **Commit:** o deste recado ("Coleta Oceania: Chatham Cup, parte 2 (nzl-copa)").
3. **Teste de carga:** `nzl-copa: 70 edições, 4776 jogos, 261 clubes novos -> OK` (e "1 clube sem jogo apagado": o
   "Swifts (Wellington)" da parte 1, que agora se chama "Karori Swifts").
4. **Pedidos ao banco e ao painel:**
   - **recarregar `nzl-copa`** (a parte 1 já estava no banco): entram 1965-1997;
   - o "Swifts (Wellington)" vira "Karori Swifts" (o mesmo clube);
   - 254 clubes sem cidade nem região (os que só jogam a copa e que nenhuma fonte localiza); homônimos com a região:
     "Malvern (Canterbury)", "Northern United (Northland)", "Western United (Auckland)";
   - finais de ida e volta em 1986, 1987 e 1988 (dois jogos na fase Final; o campeão pelo agregado, e em 1988 pelos gols
     fora); 8 W.O. (desclassificações e resultado invertido, com o placar de campo na observação), 1 jogo anulado.
5. **Decisões:** as do escopo de 16/12 (todas as fases; jogos repetidos separados; clubes pelo critério da nzl-1). Novas, do
   agente, no código e no relatório: o clube que nenhuma regra resolve vira um nome automático (limpo: sem a nota grudada,
   com as abreviações por extenso); placar que troca o vencedor do Ultimate NZ Soccer fica o dele quando só o vencedor
   dele joga a fase seguinte (1968, 1986). Nada esperando o Guilherme.
6. **O que não deu para coletar:** a data de quase todos os jogos (37 de 4199); autores fora das finais e de alguns jogos
   da Wikipédia; cidade e região de 254 clubes; minuto dos gols e cartões.
7. **Onde a revisão deve olhar primeiro:**
   - os 13 placares divergentes (relatório, "Parte 2"), sobretudo os em que só duas fontes têm o jogo e cada uma dá um;
   - a identidade de clubes automáticos parecidos (Massey, Massey Rovers, Massey University; Central City e Central
     United; Brooklyn Northern United, Northern (Wellington) e North Wellington);
   - os 54 nomes da RSSSF e da Wikipédia que não casaram (o relatório só conta): pode haver jogo que ficou sem a segunda
     fonte por grafia.
8. **Próxima competição:** a parte 3 da Chatham Cup (1998-2026).

## Recado de fim de coleta — nzl-copa, parte 3 (1998-2026) e a Chatham Cup completa — 16/12/2026

1. **O que foi feito:** Chatham Cup (`nzl-copa`), parte 3: 28 edições (1998 a 2026, sem 2020), todas as fases; 3593
   jogos, 16381 gols, 2586 com autor; data em 1720 e estádio em 1544 (Wikipédia). A Chatham Cup está completa: 98
   edições (1923-2026), 8360 jogos, 36782 gols, 4501 com autor, 673 clubes. Fontes: Ultimate NZ Soccer (a base), RSSSF
   (o mesmo jogo em 3052 da parte 3) e Wikipédia (2464; de 2024 em diante a final vem do artigo próprio dela). A final bate
   nas três fontes em todos os anos (a de 2026 com a página de finais do Ultimate NZ Soccer: a página do ano dele traz
   outra, errada); 41 placares divergem entre as fontes, decididos pela regra (lista no relatório).
   **Correção da parte 2 (já no GitHub, 89b2c888):** o "Diamond" de 1965-1967 é o Wellington United (o "Wellington
   Diamond" da RSSSF); antes ficavam 9 jogos em dobro (1965: 6; 1966, 1967 e 1982: 1 cada). A parte 2 passa de 4199 para
   4190 jogos; os placares que a RSSSF soma com os pênaltis passaram a ser reconhecidos (de 13 para 11 divergências).
2. **Commit:** o deste recado ("Coleta Oceania: Chatham Cup, parte 3 (nzl-copa)").
3. **Teste de carga:** `nzl-copa: 98 edições, 8360 jogos, 183 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - **recarregar `nzl-copa`** (o banco tem a parte 1; a parte 2 ainda não tinha sido carregada, ou foi carregada com os
     9 jogos em dobro): entram 1965-2026;
   - 2021 com `ano_fim` 2022 (a final foi em 06/03/2022);
   - 435 clubes sem cidade nem região (os que só jogam a copa); homônimo novo com a região: "Independiente (Waikato)" (há
     o da Argentina); o University-Mount Wellington (até 2015) é o Mount Wellington, como na nzl-1;
   - W.O. por desistência (2021, North Shore United na semifinal, covid), por "won by default" e por desclassificação, com o
     placar de campo na observação.
5. **Decisões:** as do escopo de 16/12. Novas, do agente, no código e no relatório: a RSSSF que soma os pênaltis ao placar
   ou dá só o dos pênaltis é reconhecida como o mesmo placar; "won 4-0 but fielded an ineligible player" = o placar da
   página é o oficial e o vencedor em campo foi desclassificado; o "Uni-Mt Wellington" da Wikipédia de 2016 em diante é o
   Uni-Mount Bohemian. Nada esperando o Guilherme.
6. **O que não deu para coletar:** a data e o estádio de metade dos jogos de 1998-2026 (e de quase todos antes de 2009);
   autores de parte dos gols; a cidade e a região de 435 clubes; cartões.
7. **Onde a revisão deve olhar primeiro:**
   - os 52 placares divergentes de 1965 a 2026 (relatório), sobretudo os em que só duas fontes têm o jogo;
   - 2013, University of Canterbury x FC Twenty 11: os dois desclassificados (fica o placar de campo, nenhum passou);
   - clubes automáticos parecidos (Massey e Massey University; Central City e Central United; Northern (Wellington), North
     Wellington e Brooklyn Northern United; Bohemian Celtic e Uni-Mount Bohemian).
8. **Próxima competição:** a copa das Ilhas Salomão (`sol-copa`), 2ª da fase 2 pelo ranking, com pesquisa e escopo antes.

## Recado de fim de coleta — sol-copa — 16/12/2026

1. **O que foi feito:** Knockout Championship das Ilhas Salomão (`sol-copa`), a única copa nacional de clubes do país: 2
   edições (2011 e 2012), 24 jogos, 113 gols, os 8 clubes da S-League (todos já na sol-1, com os mesmos nomes). Quartas em
   ida e volta, semifinais, 3º lugar e final, no Lawson Tama. Fonte: RSSSF (solom2011, solom2012; todos os jogos com
   data); a OFC e a Wikipédia confirmam o campeão (Solomon Warriors nos dois anos).
2. **Commit:** o deste recado ("Coleta Oceania: Knockout Championship das Ilhas Salomão (sol-copa)").
3. **Teste de carga:** `sol-copa: 2 edições, 24 jogos, 0 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar `sol-copa` (tipo "copa", país `SOL`, menu "Ilhas Salomão · Knockout
   Championship"); as quartas são em ida e volta (2011: o Western United passou pelos gols fora; 2012: o Real Kakamora
   pelo agregado).
5. **Decisões** (Guilherme, 16/12, depois de pesquisa a fundo): só o Knockout de 2011 e 2012; fora a Solomon Cup
   (seleções provinciais), a President's Cup (cancelada; depois, futsal), os playoffs de 2015/16 e 2018 (estão na sol-1) e
   os torneios regionais. Nada esperando o Guilherme.
6. **O que não deu para coletar:** autores dos gols (a OFC cita Kakate e Feni na final de 2012, sem minutos), cartões e
   público.
7. **Onde a revisão deve olhar primeiro:** se a Solomon Cup (seleções das províncias) deve entrar em outra fase (torneios
   regionais, fase 4); o critério de desempate das quartas de 2011 (gols fora, deduzido de quem jogou a semifinal).
8. **Próxima competição:** a copa de Fiji (`fij-copa`), 3ª da fase 2 pelo ranking, com pesquisa e escopo antes.

## Recado de fim de coleta — fij-copa — 16/12/2026

1. **O que foi feito:** FACT, Fiji FA Cup Tournament (`fij-copa`), a copa nacional de Fiji: 35 edições (1991 a 2026; não
   houve em 2021), 518 jogos, os 14 distritos que a jogaram (todos já na fij-1, com os mesmos nomes). Dois grupos,
   semifinais e final, numa sede só. Fontes: RSSSF (seção da FACT nas páginas de temporada; lista de finais em
   fijicuphist) e Wikipédia (as finais, para conferir). As 35 finais batem com a lista da RSSSF; os 34 campeões únicos
   batem com a Wikipédia.
2. **Commit:** o deste recado ("Coleta Oceania: FACT, a copa de Fiji (fij-copa)").
3. **Teste de carga:** `fij-copa: 35 edições, 518 jogos, 0 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `fij-copa` (tipo "copa", país `FIJ`, menu "Fiji · FACT (copa)");
   - 1997 com título dividido: Ba FC campeão e Labasa co-campeão (`co_campeao`), sem vice;
   - jogos sem placar: "wo" (só o vencedor; 1991, 2011) e "emp" (empate sem placar, decidido nos pênaltis; 1999, 2005);
     1999, final abandonada e dada ao Labasa ("awd", 2-1); 2005, Nadi x Nasinu dado ao Nadi ("awd", 1-0);
   - 1992: os grupos estão só nas tabelas (sem os jogos); a classificação soma a tabela publicada e o mata-mata.
5. **Decisões:** as do escopo de 16/12 (só a FACT; o IDC, a Battle of the Giants, a supercopa e o National Club
   Championship ficam para a fase 4). **Para o Guilherme confirmar:** em 1997 a proposta de escopo dizia "sem campeão",
   mas o plano de coleta manda o título dividido para `co_campeao`; segui o plano (Ba FC e Labasa co-campeões). Novas,
   do agente: a página de 1993 dá outra final ("Ba 1-0 Labasa", deve ser de outro torneio) e fica de fora; vale a lista e
   a Wikipédia (Nadroga 2-0 Tavua).
6. **O que não deu para coletar:** os grupos de 1991 e de 1993 a 1999 (só o mata-mata, ou só a final); os jogos dos
   grupos de 1992; 5 jogos sem resultado na RSSSF (2002, 2011 e 2013); autores dos gols (só em algumas finais), cartões e
   público.
7. **Onde a revisão deve olhar primeiro:**
   - as tabelas publicadas que não batem com os jogos (2000, 2009 e 2012; explicadas no relatório `docs/coleta/fij-copa.md`);
   - 1999, semifinal Labasa x "Nadi?" (a RSSSF põe o adversário com dúvida);
   - as sedes: só as que a RSSSF dá (a Wikipédia às vezes diverge).
8. **Próxima competição:** a copa da Nova Caledônia (`ncl-copa`), 4ª da fase 2 pelo ranking, com pesquisa e escopo antes.

## Recado de fim de coleta — ncl-copa — 16/12/2026

1. **O que foi feito:** Coupe de Calédonie (`ncl-copa`), a copa nacional da Nova Caledônia: 71 edições (1954 a 2026; não
   houve em 1955 nem em 2024; 2021 parou nas quartas), 549 jogos, 112 clubes (55 da ncl-1 e 57 que só jogam a copa).
   De 1954 a 1998 só as finais; de 1999 a 2026 a fase nacional (16-avos ou oitavas em diante). Fontes: RSSSF (lista de
   finais e páginas de temporada) e Wikipédia (listas em inglês e francês; artigos de 2018 e 2019). As 70 finais batem
   com a lista da RSSSF e com as duas Wikipédias; os jogos de 2018 e 2019 batem com a Wikipédia.
2. **Commit:** o deste recado ("Coleta Oceania: Coupe de Calédonie (ncl-copa)").
3. **Teste de carga:** `ncl-copa: 71 edições, 549 jogos, 57 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `ncl-copa` (tipo "copa", país `NCL`, menu "Nova Caledônia · Coupe de Calédonie");
   - temporadas cruzadas de 2003 a 2009 ("2002/03" a "2008/09"), como na ncl-1;
   - 2021 sem campeão e sem classificação (D-31), só com as oitavas;
   - finais repetidas (1961, 1967, 1968, 1976): dois jogos na fase "Final"; o campeão é o do segundo;
   - jogos abandonados e repetidos (2009, 2026): o primeiro como "abd".
5. **Decisões:** as do escopo de 16/12 (só a fase nacional; sem as eliminatórias das províncias). Novas, do agente, em
   `coleta/ncl-copa/clubes_copa.py`: clubes que a regra da ncl-1 juntaria pelo nome e ficam separados (AC Thio x Thio
   Sport; CS Traput x JS Traput; AS Wet x AS Wetr; US Yaté x UAC Yaté; US Gélima x USL Gélima; FC Auteuil-Dumbéa à
   parte); "AS Magenta Le Nickel" (1991) = AS Magenta; "CSM" (1967) = Club Sportif Militaire; o vice de 1956 é a
   "Seleção de Ouvéa". Nada esperando o Guilherme.
6. **O que não deu para coletar:** de 1954 a 1998, tudo menos as finais; 2010 só a final; as eliminatórias das províncias
   (fora do escopo); autores dos gols (só em algumas finais), cartões; estádio e público na maioria dos jogos; a cidade de
   vários clubes que só jogam a copa.
7. **Onde a revisão deve olhar primeiro:**
   - Croix Bleue: a lista da RSSSF diz Ponérihouen (finais de 1972 e 1983); a ncl-1 tem o clube em Nouméa;
   - as separações e junções de clubes acima (nenhuma fonte liga ou separa de vez), e "ES Maré" = "ES Maréenne";
   - 2004, US Gélima x AS Poum (a RSSSF dá 2-3 com dúvida; quem passou foi o US Gélima);
   - 1964: a final da lista (JS Vallée du Tir 1-0 USC Nouméa) contra a versão do Facebook que a própria RSSSF cita.
8. **Próxima competição:** a copa do Taiti (`tah-copa`), 5ª da fase 2 pelo ranking, com pesquisa e escopo antes.

## Recado de fim de coleta — tah-copa — 16/12/2026

1. **O que foi feito:** a copa da FTF (`tah-copa`; "Coupe de Tahiti", "Coupe de Polynésie", "Coupe Tahiti Nui"), a copa
   nacional do Taiti: 82 edições (1938 a 2026; não houve em 1993; 2020 parou nas quartas), 612 jogos, 71 clubes (33 da
   tah-1 e 38 que só jogam a copa). Até 1998 quase só o campeão e a final; 1969/70, 1970 e 1999-2026 com o mata-mata das
   páginas de temporada da RSSSF. Conferido com a Wikipédia (lista em francês; artigos em inglês de 2015/16 a 2020/21) e
   com o calendário da FTF de 2016/17 a 2024/25: todos os placares batem; 6 datas diferem (vale a RSSSF).
2. **Commit:** o deste recado ("Coleta Oceania: Coupe de Polynésie, a copa do Taiti (tah-copa)").
3. **Teste de carga:** `tah-copa: 82 edições, 612 jogos, 38 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `tah-copa` (tipo "copa", país `TAH`, menu "Taiti · Coupe de Polynésie");
   - 19 edições só com o campeão (sem jogos) e 2020 sem campeão (D-31), só com os jogos até as quartas;
   - ida e volta de 2005 a 2011 (finais de 2007 e 2007/08 em dois jogos): fases com `formato_serie` "ida_volta";
   - temporada cruzada quando a edição cruza o ano ("1969/70", "2007/08", "2009/10", "2011/12", "2015/16" a "2019/20").
5. **Decisões:** as do escopo de 16/12 (a lista principal da RSSSF; a "Coupe de Tahiti" paralela de 2001-2006 fica para a
   fase 4). Novas, do agente, em `coleta/tah-copa/clubes_copa.py`: "AS Postes" = AS PTT; "Tefana B" (2014) é outro clube;
   "Paea" de 1969-70 = AS Manu-Ura; "Papeari" (1969-70) separado do AS Juventus; "AS Saint-Étienne (Ua Pou)" com a ilha
   (nome de clube francês). 2000: os dois jogos com "Tiaré" ambíguo ficam de fora. Nada esperando o Guilherme.
6. **O que não deu para coletar:** até 1998, tudo menos o campeão e a final (19 anos sem a final); 2000-2002, 2011, 2012 e
   2015 incompletos; autores dos gols (a FTF tem com minuto desde 2016/17; não coletados), cartões e público.
7. **Onde a revisão deve olhar primeiro:**
   - 2001: a RSSSF troca os nomes das duas copas na página do ano, e a Wikipédia em francês dá outro placar na final;
   - 2004: a Wikipédia em francês põe a final da outra copa;
   - as junções e separações de clubes acima;
   - as 6 datas diferentes entre RSSSF e FTF (2016/17 e 2019/20).
8. **Próxima competição:** a copa de Vanuatu (`van-copa`), 6ª da fase 2 pelo ranking, com pesquisa e escopo antes.

## Recado de fim de coleta — cok-copa — 16/12/2026

1. **O que foi feito:** Cook Islands Cup (`cok-copa`), o Knock-Out Tournament da federação, entre os clubes da 1ª divisão
   de Rarotonga: as 45 edições com campeão conhecido (1950, 1978-1985, 1991-2026), 104 jogos, 8 clubes (todos da cok-1).
   Até 1997 só o campeão; 1998-2009 quase só a final; 2010-2026 o mata-mata. Fontes: RSSSF (lista e páginas de
   temporada) e Wikipédia (campeões: batem todos; a edição de 2025 diverge na 1ª fase, vale a RSSSF).
   Também nesta etapa: Vanuatu e Papua-Nova Guiné ficaram sem copa (aprovado pelo Guilherme; motivos no COMECE-AQUI).
2. **Commit:** o deste recado ("Coleta Oceania: Cook Islands Cup (cok-copa); Vanuatu e Papua-Nova Guiné sem copa").
3. **Teste de carga:** `cok-copa: 45 edições, 104 jogos, 0 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar `cok-copa` (tipo "copa", país `COK`, menu "Ilhas Cook · Cook Islands Cup");
   23 edições só com o campeão; a final de 2016 com dois jogos (o primeiro "abd"); "1998/99" como temporada.
5. **Decisões:** as do escopo de 16/12. Novas, do agente: o "Arorangi B" de 1998/99 é o "Puaikura B" que a cok-1 já tem;
   o vice de 1984 vem da final da página (a lista só tem o campeão). Nada esperando o Guilherme.
6. **O que não deu para coletar:** os campeões de 1951-1977 e 1986-1990; o mata-mata antes de 2010 (só a final, e em 2005
   e 2008 nem ela); autores dos gols, cartões, estádio e público quase sempre.
7. **Onde a revisão deve olhar primeiro:** 2025 (a Wikipédia tem Puaikura 1-0 Titikaveka e Avatiu 1-2 Matavera na 1ª fase;
   a RSSSF, Matavera 2-0 Titikaveka e Avatiu 2-1 Puaikura); 1984 (a "Cup" pode ter sido um playoff dos quatro primeiros da
   liga, segundo o agente de pesquisa).
8. **Próxima competição:** a copa de Samoa (`sam-copa`), 9ª da fase 2 pelo ranking, com pesquisa e escopo antes.

## Recado de fim de coleta — sam-copa — 22/12/2026

1. **O que foi feito:** a copa de Samoa (`sam-copa`): as copas de clubes em mata-mata da federação, que nunca teve uma
   contínua: Cup 1997-1999, FA Cup 2002, National Cup 2005 e Samoa Cup 2009/10, 2010/11, 2012/13 e 2014. 9 edições, 58
   jogos, 22 clubes (20 da sam-1 e 2 novos). Fonte: RSSSF (samoacuphist e páginas de temporada); a federação confirma as
   finais de 2010 e 2013.
2. **Commit:** o deste recado ("Coleta Oceania: copa de Samoa (sam-copa)").
3. **Teste de carga:** `sam-copa: 9 edições, 58 jogos, 2 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar `sam-copa` (tipo "copa", país `SAM`, menu "Samoa · Copa (Samoa Cup)"); 2005
   sem campeão (D-31; só até a fase intermediária); 1998, 2002 e 2014 só com o campeão; 2009/10 com fase de grupos (2 grupos,
   3 pontos) e mata-mata.
5. **Decisões:** as do escopo de 22/12 (o Champ of Champs de 2000-2008 fica para a fase 4; fora as "Samoa Cup" de seleções
   de zonas e os convites com a Samoa Americana). Novas, do agente: "Mynas Aele" e "EFKS Sinamoga" (2005) como clubes novos
   (o EFKS e o OSM Sinamoga jogaram a mesma rodada); em 1999 a semifinal abandonada com 2-0 como vitória dada ao Moaula; em
   2005 o W.O. do Lupe ole Soaga sobre o Vaivase-Tai, que mesmo assim jogou a 2ª fase (a RSSSF marca "?!"). Nada esperando
   o Guilherme.
6. **O que não deu para coletar:** a final de 2005; o placar das finais de 1998, 2002 e 2014; quase toda a 1ª fase de 1999;
   autores dos gols (só alguns de 2009/10), cartões, estádio e público.
7. **Onde a revisão deve olhar primeiro:** se o Champ of Champs (2000-2008) deve entrar nesta copa (a RSSSF o lista como
   copa de 2000 a 2003); 2005 (o W.O. contraditório e a final desconhecida).
8. **Próxima competição:** a copa da Samoa Americana (`asa-copa`), 10ª da fase 2 pelo ranking, com pesquisa e escopo antes.

## Recado de fim de coleta — asa-copa — 22/12/2026

1. **O que foi feito:** FFAS President's Cup (`asa-copa`), a copa em mata-mata da federação da Samoa Americana: 4 edições
   (2010, 2012, 2013, 2014), 17 jogos, 16 clubes (todos da asa-1). 2010 completa (RSSSF); 2012 e 2013 só a final (RSSSF);
   2014 só a final, pelo site da federação (ffas.as). As quatro finais batem com a Wikipédia.
2. **Commit:** o deste recado ("Coleta Oceania: President's Cup da Samoa Americana (asa-copa)").
3. **Teste de carga:** `asa-copa: 4 edições, 17 jogos, 0 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar `asa-copa` (tipo "copa", país `ASA`, menu "Samoa Americana · President's
   Cup"); a final de 2014 sem data (fonte FFAS).
5. **Decisões:** as do escopo de 22/12. Novas, do agente: "Lion Heart A" (2012) = Lion Heart; a final de 2014 vem da FFAS
   porque a página da RSSSF de 2014 não tem a copa (o "Utulei Youth 2-1 Lion Heart" dela é um "Cup Match" da liga). Nada
   esperando o Guilherme.
6. **O que não deu para coletar:** os grupos e as semifinais de 2012, 2013 e 2014; a data da final de 2014; autores dos gols
   (só 2012 e 2014), cartões e público.
7. **Onde a revisão deve olhar primeiro:** a data da final de 2014 (a FFAS diz "sábado, 28/11"; o sábado foi 29/11); se a
   lista de campeões da RSSSF confundiu a final de 2014 com o "Cup Match" da liga do mesmo placar.
8. **Próxima competição:** a copa de Tonga (`tga-copa`), 11ª e última da fase 2 pelo ranking, com pesquisa e escopo antes.

## Recado de fim de coleta — tga-copa — 22/12/2026

1. **O que foi feito:** a copa de Tonga (`tga-copa`): a série de copas de clubes da federação (clubes de Tongatapu), pela
   lista de copas da RSSSF: Tonga Chronicle Cup (1981-1989), Coca-Cola Trophy (1994), Cup (1998, 1999), Knock-Out
   Competition (2002), TFA Cup (2003, 2009) e Challenge Cup (2011, 2020, 2024/25). 18 edições, 55 jogos, 32 clubes (21 da
   tga-1 e 11 novos). Fontes: RSSSF (lista e páginas de temporada), federação e Sofascore (final de 2024/25). **Com ela a
   fase 2 (copas) da Oceania está concluída.**
2. **Commit:** o deste recado ("Coleta Oceania: copa de Tonga (tga-copa); fase 2 concluída").
3. **Teste de carga:** `tga-copa: 18 edições, 55 jogos, 11 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar `tga-copa` (tipo "copa", país `TGA`, menu "Tonga · Copa (Tonga Cup)"); 8
   edições só com o campeão; 2009 sem campeão (D-31); 2011 e 2020 com fase de grupos (rodadas parciais) e mata-mata;
   "2024/25" como temporada da última.
5. **Decisões:** as do escopo de 22/12 (1989 e 1999 pelas páginas do ano; em 1998 a final da lista; a Biscuit Cup de
   1971-72 para a fase 4). Novas, do agente: o 2º time do Ha'amoko United (2009) como "Ha'amoko United B" (como os times B
   da tga-1); 11 clubes novos com o nome da RSSSF ("Lapaha FC" = Lapaha; "Nui'aunofo" = Niu'aunofo; "Va'epopoa" e "Toa ko
   Va'epopua" separados, porque jogaram a mesma rodada); 1988 como vitória dada ao Ngele'ia (3-3 em campo). Nada esperando
   o Guilherme.
6. **O que não deu para coletar:** os campeões de 1990-1993, 1995-1997, 2000-2001 e 2010-2019; placares das finais de 1985
   e 2002; quase todos os jogos de grupo de 2020 (rodadas 2-10) e as quartas de 2011; cartões, estádio e público.
7. **Onde a revisão deve olhar primeiro:** 1989 e 1999 (a lista de copas da RSSSF não os tem); 1998 (duas copas no mesmo
   ano); 2011 (o 4-3 da final pode incluir pênaltis); 2020 (o Nukuhetulu perde nas oitavas e joga as quartas, pela RSSSF);
   2024/25 (a RSSSF conta o Nukuhetulu campeão da copa e da liga com o mesmo jogo?).
8. **Próxima competição:** a fase 2 acabou. Perguntar ao Guilherme: Tuvalu e Kiribati (deixados para o fim da fase 1) ou a
   fase 3 (2ªs divisões).

## Recado de fim de coleta — tuv-1 — 22/12/2026

1. **O que foi feito:** Campeonato Tuvaluano (`tuv-1`), a 1ª divisão de Tuvalu (torneio de liga 1980-1990; A-Division desde
   2001), jogada em Funafuti por clubes que representam as ilhas: 35 edições (uma por título da lista da RSSSF), 183 jogos,
   13 clubes. Jogos completos em 2011-2014, 2020 e 2023; parciais em 2005, 2006, 2019, 2021, 2022 e 2026; só o campeão nos
   outros anos. Fonte: RSSSF; a Wikipédia confere os campeões.
2. **Commit:** o deste recado ("Coleta Oceania: Campeonato Tuvaluano (tuv-1)").
3. **Teste de carga:** `tuv-1: 35 edições, 183 jogos, 13 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar `tuv-1` (tipo "liga", nível 1, país `TUV`, menu "Tuvalu · 1ª divisão"); 23
   edições só com o campeão; 2019 e 2021 com a tabela parcial (depois da 8ª e da 6ª rodada); 2026 com a tabela só com o
   saldo; o campeão de 2018 é a seleção ("Tuvalu (seleção)").
5. **Decisões:** as do escopo de 22/12 (fora 2024, a liga da comunidade na Nova Zelândia; 2017 e 2018 pela RSSSF). Novas, do
   agente: 2005-2006 com os nomes dos atóis convertidos para os clubes (Funafuti = Nauti, Nanumea = Lakena United, Vaitupu
   = Tofaga, Nukufetau = Tamanuku, Nanumaga = Ha'apai United, Nui = Vaoloa); a final de 2006 só com o vencedor. Nada esperando
   o Guilherme.
6. **O que não deu para coletar:** tabelas e jogos de 1980-1990, 2001-2004, 2007-2010 e 2015-2018; a 9ª rodada de 2019, a
   7ª de 2021 e quase toda 2022; os gols das rodadas 5-7 de 2026; cartões e público; autores dos gols só em 2019-2021.
7. **Onde a revisão deve olhar primeiro:** 2017 (o título do Manu Laeva pode ser dos Tuvalu Games) e 2018 (seleção x Manu
   Laeva); a conversão dos atóis de 2005-2006; 2024 (o Tofaga ganhou a liga na Nova Zelândia: fica de fora).
8. **Próxima competição:** Kiribati (`kir-1`), a última da fase 1, com pesquisa e escopo antes; depois a fase 3 (2ªs
   divisões).

## Recado de fim de coleta — kir-1 — 22/12/2026

1. **O que foi feito:** Campeonato Kiribatiano (`kir-1`), o Te Runga: o campeonato nacional de Kiribati (desde 1984), torneio
   entre as seleções das ilhas e dos conselhos de Tarawa, com grupos e mata-mata. 17 edições (uma por título da lista da
   RSSSF), 431 jogos, 50 times. Jogos completos em 2004, 2006, 2013, 2017, 2023 e 2025; parciais em 2010 e 2019; só o
   campeão (ou a final de 1984) nos outros anos. **Com ele a fase 1 (1ªs divisões) da Oceania está concluída.**
2. **Commit:** o deste recado ("Coleta Oceania: Te Runga de Kiribati (kir-1); fase 1 concluída").
3. **Teste de carga:** `kir-1: 17 edições, 431 jogos, 50 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar `kir-1` (tipo "liga", nível 1, país `KIR`, menu "Kiribati · Te Runga"); o
   formato é de torneio (fase de grupos com 4 grupos e mata-mata), como uma copa; 8 edições só com o campeão; em 2025 os
   times são clubes.
5. **Decisões:** as do escopo de 22/12 (2014 fora; 2025 com o DJ Joren Trading campeão, não o TUC; os vices da Wikipédia só
   na observação). Novas, do agente: "Christmas" = Kiritimati; "Buratitari" = Butaritari (erro de digitação); os segundos
   times à parte ("Tarawa Urban Council 2", "Arorae 2"); em 2025 o "TUC" dos jogos é o "Teinainano Urban Council FC" da
   tabela, isto é, o Tarawa Urban Council; o jogo anulado de 2004 (Onotoa x Marakei, protesto) como "n/p" e a repetição.
   Nada esperando o Guilherme.
6. **O que não deu para coletar:** os jogos de 1987-2002 e 2009 (só o campeão); os grupos de 2019 (sem placar); parte dos
   gols de 2010; o campeão de 2014; cartões, estádio e público.
7. **Onde a revisão deve olhar primeiro:** 2025 (DJ Joren Trading x TUC: a RSSSF soma o título ao TUC); 2014 (Christmas pela
   Wikipédia, sem fonte); os vices da Wikipédia de 1987-2009; se a KIFF Pro League (2026) deve continuar a kir-1.
8. **Próxima competição:** a fase 1 acabou; a próxima é a fase 3 (2ªs divisões), pelo ranking, com pesquisa e escopo antes.

## Recado de fim de coleta — nzl-2 (parte 1) — 22/12/2026

1. **O que foi feito:** Ligas regionais da Nova Zelândia (`nzl-2`), o 2º nível, parte 1 (1970-1992). A Nova Zelândia nunca
   teve 2ª divisão nacional: abaixo da NSL jogavam em paralelo a Northern, a Central e a Southern League, que aqui são os
   grupos de uma edição por ano. 23 edições, 6.904 jogos, 121 clubes. Campeão de 1970 a 1975 (o vencedor do playoff de
   acesso à NSL, pela RSSSF); de 1976 a 1992 sem campeão (D-31), com o campeão de cada liga no 1º lugar do grupo e na
   observação. **Fase 3 (2ªs divisões) começada.**
2. **Commit:** o deste recado ("Coleta Oceania: ligas regionais da Nova Zelândia (nzl-2), parte 1").
3. **Teste de carga:** `nzl-2: 23 edições, 6904 jogos, 13 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar `nzl-2` (tipo "liga", nível 2, país `NZL`, menu "Nova Zelândia · 2ª
   divisão"); as edições têm de 3 a 4 grupos na 1ª fase (a Southern League em duas zonas em alguns anos), e algumas têm a
   decisão da Southern League e o playoff de acesso; 17 edições sem campeão; os jogos não têm data nem rodada (a fonte é a
   matriz de resultados). 8 times B de clubes da NSL, em 33 temporadas ("Dunedin City B", "Christchurch United B"...).
5. **Decisões:** as do escopo de 22/12 (grupos regionais; campeão só no playoff de 1970-1975; em partes). Novas, do agente:
   times reserva dos clubes da NSL como clubes B (a RSSSF confirma todos); "Courier Rangers" (Auckland) separado do
   Christchurch Rangers; Central 1989 com os nomes da tabela trocados (Wellington Olympic x Wellington United B), corrigido
   pela RSSSF; "Whangarei" da matriz = "Whangarei City" da tabela (1972-1973); o "Mt Albert-Ponsonby" do playoff de 1970 é
   o Mount Albert; na Northern 1983 os jogos da classificatória ganham o mando pela matriz do grupo B; os vices de 1973 a
   1975 são o último da NSL, que jogou o playoff. **Achado para corrigir só com a sua ordem:** a `nzl-1` (NSL 1978-1979) e
   a `nzl-copa` juntam o "Courier Rangers" de Auckland com o Christchurch Rangers.
6. **O que não deu para coletar:** os jogos da Central League de 1978-1979, da Southern League de 1970-1979 (salvo o playoff
   de 1974) e da zona Sul de 1984 (só a tabela); os playoffs de acesso de 1983-1985 e 1991 (sem os jogos na fonte); datas,
   rodadas, autores dos gols e público. Fora do escopo: as divisões de baixo e os playoffs pós-temporada da Northern e da
   Central, que não davam título nem acesso.
7. **Onde a revisão deve olhar primeiro:** as 26 tabelas (de 71) que não fecham com os jogos (no relatório `docs/coleta/nzl-2.md`;
   quase todas por pontos dados ao adversário ou por um gol de diferença na fonte); os playoffs de 1971 e 1974 (a tabela da
   RSSSF não bate com os jogos dela); 1987 (o "Waikato" da tabela, que a nzl-copa liga ao Waikato United, é o "AFC Waikato"
   do quadro de honra); o Courier Rangers na nzl-1 e na nzl-copa.
8. **Próxima competição:** decidir com o Guilherme as partes 2 a 4 da `nzl-2` (1993-2003, 2004/05-2020/21, 2021-2026), ou
   passar ao 2º nível das Ilhas Salomão (`sol-2`), com pesquisa e escopo antes.

## Correção — Courier Rangers (nzl-1 e nzl-copa) — 22/12/2026

Por ordem do Guilherme: o "Courier Rangers" de Auckland (Otahuhu; campeão da Northern League de 1977, NSL de 1978 e
1979) deixa de ser o Christchurch Rangers e vira um clube à parte, "Courier Rangers" (Auckland). Muda na `nzl-1` (os jogos
da NSL de 1978-1979) e na `nzl-copa` (1968 e 1972-1981, quando os dois jogaram a mesma copa e o "Christchurch Rangers"
somava os jogos dos dois). Regra em `coleta/nzl-1/clubes_nzl.py`. Testes de carga: `nzl-1: 55 edições, 7481 jogos, 1
clubes novos -> OK`; `nzl-copa: 98 edições, 8360 jogos, 1 clubes novos -> OK`. **Pedido ao agente 1:** recarregar a
`nzl-1` e a `nzl-copa` (o Christchurch Rangers perde os jogos de 1978-1979 na NSL e os do Courier Rangers na copa).

## Recado de fim de coleta — nzl-2 (partes 2 a 4) — 22/12/2026

1. **O que foi feito:** as partes 2 a 4 da `nzl-2` (2º nível da Nova Zelândia, 1993-2026), pela recomendação de escopo de
   22/12; com a parte 1, a nzl-2 fica completa: 57 edições, 20.670 jogos, 246 clubes. Parte 2 (1993-2003): 11 edições,
   5.123 jogos; parte 3 (2004-2020): 17 edições, 6.542 jogos; parte 4 (2021-2026): 6 edições, 2.101 jogos. Campeão só
   onde houve série de acesso com jogos na fonte: 2000 Caversham, 2001 North Shore United, 2002 Caversham (e 1970-1975 da
   parte 1); os outros anos sem campeão (D-31).
2. **Commit:** o deste recado ("Coleta Oceania: ligas regionais da Nova Zelândia (nzl-2), partes 2 a 4").
3. **Teste de carga:** `nzl-2: 57 edições, 20670 jogos, 44 clubes novos -> OK` (a parte 1 sai idêntica à do GitHub).
4. **Pedidos ao banco e ao painel:** recarregar a `nzl-2` inteira; de 2000 em diante há até 5 grupos (as ligas das
   federações) e fases de finais de zona e série de acesso; jogos sem data nem rodada, salvo os playoffs da RSSSF de
   2000-2002.
5. **Decisões:** as do escopo (as ligas abaixo da liga nacional em cada época, como grupos). Novas: 1996-1999 entram com
   observação (liga nacional de verão ao lado); times B só nos anos em que a liga nacional era do mesmo inverno
   (1970-1995, 1999-2003, 2021-2026); 2004 entra (a liga de franquias só começou em outubro); 2009, o título da Northern
   pelo playoff dos 4 primeiros (Melville United); 2010, a Northern em classificatória e Premier (só os jogos novos);
   2018-2019, a Southern League como 2ª fase da Mainland e da Football South; 2021, a Southern League fica de fora (é da
   nzl-1); 2025-2026, a Central League 2 no lugar da Capital e da Central Federation (que caíram para o 3º nível).
   **Confirmado pelo Guilherme em 23/12:** 2000 = Caversham campeão (venceu a série entre os campeões de zona, mas perdeu depois
   o jogo de acesso para o Metro, último da liga nacional).
6. **O que não deu para coletar:** Canterbury e Nelson de 2022 e 2026 (só o campeão, na observação); os jogos de
   Canterbury e Nelson de 2023-2025 (só a tabela da RSSSF); a South Island Football Championship (2008-2017); os playoffs
   de acesso e rebaixamento entre divisões; datas, autores e público.
7. **Onde a revisão deve olhar primeiro:** 29 das 149 tabelas novas não fecham com os jogos (1993 Southern Norte, 1995
   Central com "7" gols do Tararua, 1999 Southern Sul; o resto, pontos dados ao adversário ou um gol; lista em
   `docs/coleta/nzl-2.md`); a 2000; os achados de clubes: a nzl-copa junta FC Nelson e Nelson Suburbs; "Woolston Working
   Mens Club" x "Woolston"; Queenstown x Queenstown Rovers; Red Sox x Red Sox Riverside x Red Sox Manawatu; Tauranga City
   United x Tauranga City (mantidos separados, como na nzl-copa).
8. **Próxima competição:** a fase 3 dos outros países, com os escopos já pesquisados
   (`coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`), depois do ok do Guilherme.

## Recado de fim de coleta — fij-2 — 23/12/2026

1. O que foi feito: a 2ª divisão de Fiji (o 2º nível da liga dos distritos), 26 edições (1985, 1986, 1998, 1999,
   2003-2010, 2013-2026), 526 jogos, 1.617 gols (17 com autor), 18 clubes (9 novos). As zonas são os grupos da
   1ª fase; as finais de zona, o triangular/quadrangular e a final nacional são as fases seguintes. Jogos completos
   em 2013 e de 2019 a 2026, menos 2022. Fontes: RSSSF (as páginas da fij-1), a plataforma de resultados da
   federação e da OFC (2019 Vanua Levu, 2020, 2025, 2026; em 2024, hora e estádio) e a Wikipédia (matriz de Viti
   Levu de 2019; vencedores das zonas).
2. **Commit:** "Coleta Oceania: fase 3, sete segundas divisões (fij-2, ncl-2, tah-2, van-2, sam-2, asa-2, tga-2)", um só para as sete.
3. Teste de carga: fij-2: 26 edições, 526 jogos, 9 clubes novos -> OK.
4. Pedidos ao banco e ao painel: carregar a fij-2; tipo "liga", nível 2, país FIJ; menu "Fiji · 2ª divisão"
   (rótulo "Fijiano 2ª divisão"). Nenhum país novo. Os 9 clubes novos não têm escudo.
5. Decisões:
   - do escopo (aprovado em 23/12): as 26 edições; zonas como grupos e a final nacional; a repescagem com o último
     da 1ª fora (só na observação); 2013 = Dreketi (sem acesso), 2021 = Tailevu Naitasiri (sem final), 2018 = Nasinu
     (só o campeão), 2004 = Tailevu Naitasiri (no tribunal), 1999 = Nadroga (o Rewa também subiu); os clubes pelo
     clubes_fij.py; Tailevu North = Northland Tailevu, separado do Tailevu Naitasiri; ficam fora o IDC, o Battle of
     the Giants, o campeonato de clubes de 2005 e o "Second Level Tournament" de 2004;
   - novas (minhas):
     a) 2003: "Naitasiri" = Tailevu Naitasiri e "Tailevu" = Tailevu North;
     b) cinco jogos em que a tabela publicada conta outro placar viraram "awd" com o placar da tabela (o de campo
        na observação): 2019 Bua 3-2 Seaqaqa vale 0-3; 2019 Tailevu Naitasiri 0-1 Tailevu North vale 3-0;
        2020 Rakiraki 2-3 Tavua vale 3-0; 2025 Nadogo 2-3 Dreketi vale 0-0; 2025 Seaqaqa 1-1 Taveuni vale 3-0;
     c) 2019 Dreketi x Bua: W.O. 3-0, pela Wikipédia;
     d) 2021 Dreketi x Nadogo ("possibly cancelled"): n/p;
     e) 1998: 3 pontos por vitória;
     f) 2026: ficam os placares dos jogos, mesmo com 5 linhas da tabela sem fechar.
6. O que não deu: os 9 anos só com a repescagem e os anos sem nada; jogos das zonas de 1985, 1986, 1998,
   2004-2006, 2014-2017 e 2022; parte dos jogos de 1999, 2003 e 2007-2010; Vanua Levu de 2007-2009 só com o
   vencedor; 10 jogos da RSSSF sem placar; público, cartões e artilheiros (a plataforma tem os das zonas).
7. Onde a revisão deve olhar primeiro: os cinco "awd" deduzidos das tabelas (item 5b); as divergências de 2026; a
   identidade de 2003; 2018 (Nasinu só por "Promoted") e 2021 (campeão sem final).
8. Próxima competição: a próxima da fase 3, pelo ranking.

## Recado de fim de coleta — ncl-2 — 23/12/2026

1. **O que foi feito.** A ncl-2 é a Promotion d'Honneur, o 2º nível da Nova Caledônia, de 2002 a 2026 (sem 2011, 2012, 2021, 2024 e 2025), em duas partes no mesmo pacote. Uma edição por temporada, com os nomes da ncl-1.
   - **Grupos da fase "Promotion d'Honneur":** PH Nord e PH Sud, ou a PH Grande Terre única em 2013-2015; o Championnat des Îles; e as PH de Lifou, Maré e Ouvéa em 2022 e 2026.
   - **"Barragem":** fase final com a Super Ligue em 2016, 2018, 2019, 2022 e 2023.
   - **"Playoff das PH":** 2ª fase de 2020.
   - Nenhuma edição tem campeão (D-31).
2. **Commit:** "Coleta Oceania: fase 3, sete segundas divisões (fij-2, ncl-2, tah-2, van-2, sam-2, asa-2, tga-2)", um só para as sete.
3. **Teste de carga:** `ncl-2: 21 edições, 1288 jogos, 28 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel.**
   - Carregar a competição nova ncl-2: tipo "liga", nível 2, país NCL (Nova Caledônia, já existe), menu "Nova Caledônia · 2ª divisão", rótulo "Neocaledônio 2ª divisão".
   - São 28 clubes novos e nenhum país novo.
   - Todas as edições estão sem campeão e sem classificação; o 1º de cada grupo está em `tabelas_publicadas`.
   - 2013 e 2015 não têm jogos (só promovidos). 2019 e 2023 têm só a barragem.
5. **Decisões.**
   - **Do escopo (aprovado em 23/12):**
     - 2002-2026, fora 2011, 2012, 2021, 2024 e 2025;
     - grupos regionais em paralelo; barragem como fase final; playoffs de 2020 como 2ª fase;
     - sem campeão (D-31);
     - ilhas como grupos só em 2022 e 2026; Lifou fora até 2011;
     - pontuação 4-2-1, e 3-1-0 na PH Nord de 2022 e 2026;
     - tabelas só com o topo entram sem conferência;
     - times B à parte; clubes pela ncl-copa;
     - fora: antes de 2002, o 3º nível e as copas.
   - **Novas, minhas:**
     - 2019 (Lifou, Maré) e 2020 (jogos das ilhas antes do Championnat des Îles) ficam só na observação, porque a recomendação limitou as ilhas a 2022 e 2026.
     - Promovidos sem posição conhecida entram na tabela com posição vazia (2013, 2015, 2016); os "winners" de 2018, 2019 e 2023 entram em 1º.
     - 2015 vai num grupo "PH Grande Terre", porque a RSSSF não diz se a PH foi única.
     - O Championnat des Îles, que é mata-mata, entra como grupo, com a etapa na observação e sem rodada.
     - 2016, 2018 e 2020 têm `ano_fim` 2017, 2019 e 2021 (jogos do ano seguinte).
     - "bt"/"lt" viram "wo" sem gols e "drw" vira "emp".
     - Jogo anulado vira "n/p" com o placar de campo na observação.
     - "n/p [awarded 3-0, X dns]" vira "awd" 3-0; "[probably awarded 3-0]" fica "n/p".
     - As tabelas parciais de 2010 servem só para a conferência e não entram no pacote.
     - A tabela da PH Sud de 2026 entra mesmo sendo de 01/12.
     - Corrigi um erro de digitação da RSSSF: o Boulouparis de 2009 aparece com 9-2-10 e a conta de jogos e pontos dá 9-2-7.
     - **Identidade dos clubes:**
       - "AS Wet"/"AS Wetr" da PH Sud até 2010 = AS Wet (a separação da copa); a partir de 2013 é o AS Wetr.
       - O "AS Auteuil" de 2007/08 = FC Auteuil.
       - Ficam à parte: FC Thuahaïck (do SC Thuahaïck), Frégate Nakéty, UF Païta, ESN (do Entente du Sud) e "OC Hmeleck (Lifou)" (do OC Hmeleck de Nouméa).
       - Juntei: AS Lito com FC Lito Gaitcha ("FC Lito"); AS Weneky com Wénéki; ES Nengone com CS Nengone; Olympique Nea com Olympique Nouméa; Tonnerre Tchami com Tonnerre de Tchamba; FC Mahamate com AS Mahamaté.
6. **O que não deu para coletar.**
   - Nenhuma fonte tem 2011, 2012, 2021, 2024 e 2025.
   - Faltam os jogos sem placar ("-", "ppd") de 2002 a 2010 e as rodadas 4 a 18 de 2010.
   - De 2013 a 2025 não há jogos da PH Nord e da PH Sud (nem em 2026).
   - Há só o topo das tabelas finais de 2003/04 a 2007/08, e a PH Nord de 2006/07 e 2007/08 não tem tabela final.
   - A PH Maré de 2022 só tem os nomes dos clubes.
   - Não há autores de gols, cartões nem público.
7. **Onde a revisão deve olhar primeiro.**
   - **AS Wet x AS Wetr:** pode ser um clube só; a RSSSF de 2007/08 escreve "AS Wet [aka AS Wetr]".
   - **ncl-copa 2022 (não mexi):** a copa põe no OC Hmeleck de Nouméa o jogo da fase de Lifou ("OC Hmeleck 0-1 SJB Hnathalo").
     **Conferido em 23/12/2026: não era erro.** O jogo de Lifou fica nas eliminatórias, fora do escopo da copa (não entrou),
     e os jogos do OC Hmeleck na copa (2022 e 2026) são do de Nouméa.
   - **Identidades sem fonte:** ESN, FC/SC Thuahaïck, ES/CS Nengone, Wénéki e FC Lito.
   - **2002 Nord:** a nota da RSSSF diz que subiu o FC Koh "em 2º", mas a tabela o põe em 3º.
   - **2002/03 Sud:** o campeão da RSSSF é o Gaïtcha, 2º na tabela.
   - **2005/06:** o Gaïtcha aparece com 13+4+2 jogos, que não dá 17.
   - **2026 Lifou:** a tabela não bate com os jogos (10 gols).
   - **A pesquisa de 22/12 superestimou a cobertura:** 2002/03 tem 55 jogos com resultado, não ~150; 2003/04 só tem tabelas parciais; a PH Nord de 2007/08 não tem tabela final.
8. **Próxima competição:** a próxima da fase 3, pelo ranking.

## Recado de fim de coleta — tah-2 — 23/12/2026

1. **O que foi feito:** a 2ª divisão de Tahiti, de 1965 a 2025/26, com estas partes:
   - os anos só com o campeão ou o promovido: 1965, 1968, 1985, 1999/00, 2001/02 e 2002/03;
   - as tabelas de 1969-1971, 2015/16 e 2016/17;
   - os jogos da RSSSF de 2005/06 a 2014/15 e os da FTF de 2017/18 a 2025/26;
   - os playoffs mistos e as barragens com a 1ª divisão, como fase final;
   - os campeões batem com a Wikipédia, salvo nos anos em que ela põe o campeão de Mooréa.
2. **Commit:** "Coleta Oceania: fase 3, sete segundas divisões (fij-2, ncl-2, tah-2, van-2, sam-2, asa-2, tga-2)", um só para as sete.
3. **Teste de carga:** `tah-2: 31 edições, 1803 jogos, 11 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar a tah-2: tipo "liga", nível 2, país TAH (Taiti), menu "Taiti · 2ª divisão";
   - não há país novo, então não há bandeira a baixar;
   - pôr a tah-2 no `documentar.py` (LIGAS, PAIS e PENDENCIAS), que não é meu.
5. **Decisões do escopo (a recomendação da pesquisa, aprovada em 23/12):**
   - só a ilha de Tahiti, de 1965 a 2025/26, numa parte só. Mooréa e as outras ilhas ficam fora, como a 3ª divisão e as copas;
   - o campeão é o 1º da tabela, mesmo quando é time B sem direito ao acesso. O Tefana B foi campeão em 2014/15, 2015/16, 2022/23 e 2024/25, com o promovido na observação;
   - times B e 2 são clubes à parte, com o sufixo "B";
   - 2019/20: o Excelsior é campeão pela média de pontos da RSSSF, e a edição leva "jogos incompletos";
   - de 2017/18 em diante a FTF é a fonte principal, também em 2023/24.
   
   **Decisões novas minhas** (onde a pesquisa não dizia nada, escolhi a opção mais conservadora):
   - sem campeão (D-31) em 2003/04 (só os dois promovidos), 2004/05 (só o líder no meio da temporada, mais um jogo) e 2011/12 (só a tabela do playoff misto);
   - nos anos com playoff misto, o campeão é o 1º da fase só da 2ª divisão. A classificação segue a fase regular, reordenada pelo grupo do rebaixamento ou play-down e, em 2020/21, pelo play-in;
   - as barragens com a 3ª divisão (1969-1971 e 2016/17) entram também, como fase final;
   - os jogos dos clubes que desistiram entram como "n/p", com o placar de campo na observação: Teva FC em 2018/19, Vaiete em 2019/20, Mataiea B e Pirae B em 2021/22, Pirae B em 2022/23;
   - 2021/22: o Arue x Dragon B de 08/04 foi jogado de novo em 07/05 e fica "n/p";
   - 2021/22: o Vaiete x Arue de 03/07 vale, pela FTF, embora a RSSSF diga que foi anulado;
   - 2022/23: o Arue x Manu-Ura que a RSSSF diz anulado vale, pela FTF;
   - "A.S.P.T." (1969-1971) é o AS PTT, porque a RSSSF escreve "aka A.S. Postes";
   - 1965 sai com o top-3 sem números;
   - as rodadas com intervalo de datas ficam sem data, com o intervalo na observação.
6. **O que não deu para coletar:**
   - não há fonte para 1948-1964, 1966-1967, 1972-1984, 1986-1998/99, 2000/01 e 2010/11;
   - faltam os jogos de 1965-1985, 1999/00-2004/05, 2011/12, 2015/16 e 2016/17;
   - a fase 2 de 2013/14 só tem a tabela de 1º de maio, e a Super Ligue Vini de 2012/13 parou antes do fim;
   - os 2 jogos de 2019/20 parados pela covid ficaram sem placar;
   - faltam os autores dos gols da FTF: o "Top Buteurs" lista o clube-mãe, não o time B. Faltam também hora, público e cartões.
7. **Onde a revisão deve olhar primeiro:**
   - os anos do Tefana B campeão;
   - 2008/09, em especial o Roniu x Arue com derrota para os dois;
   - 2021/22 e 2022/23 (os jogos anulados e a diferença com a RSSSF);
   - os jogos dos clubes que desistiram, marcados "n/p";
   - em 2023/24, o "Mira x Vénus B" da RSSSF, que na FTF é Mira x Excelsior;
   - o nome de fonte "AS TEFANA" da FTF (2018-2020) aponta para o Tefana B.
8. **Próxima competição:** a próxima da fase 3, pelo ranking.

**Achado fora das minhas pastas (não mexi):** na tah-copa, o "ASPT" de 1969/70 ficou como clube à parte, mas é o AS PTT (tahiti69, linha 270; tahiti70, linha 289).

## Recado de fim de coleta — van-2 — 23/12/2026

1. O que foi feito: van-2 = a 1ª divisão da liga de Port Vila (PVFA Premia Divisen; Super League desde 2024/25), 2º nível
   do país (alimenta o nacional, a van-1), de 2009/10 a 2025/26: 17 edições, uma por título da lista da RSSSF; 1.011 jogos
   (22 do Top-4), 3.201 gols (107 com autor), 20 clubes (10 novos). Jogos completos em 15 edições; 2009/10 com 27 dos 55
   jogos; 2011/12 só a tabela. A soma dos jogos fecha com a tabela publicada em todas as edições completas.
2. **Commit:** "Coleta Oceania: fase 3, sete segundas divisões (fij-2, ncl-2, tah-2, van-2, sam-2, asa-2, tga-2)", um só para as sete.
3. Teste de carga: "van-2: 17 edições, 1011 jogos, 10 clubes novos -> OK".
4. Pedidos ao banco e ao painel: carregar a van-2, com tipo "liga", nível 2, país VAN (Vanuatu), menu "Vanuatu · 2ª divisão",
   rótulo "Vanuatuense 2ª divisão". A fase "Desempate da vaga (Top-4)" (2016 a 2019/20) fica fora da tabela e da Corrida,
   pela regra do nome "Desempate...". 10 clubes já estão no banco pela van-1 (mesmos nomes); 10 são novos.
5. Decisões.
   Do escopo (aprovadas em 23/12):
   - opção A: só a 1ª de Port Vila, de 2009/10 a 2025/26;
   - campeão pela lista da RSSSF (temporada regular; é sempre o 1º da tabela da página);
   - Top-4 como fase à parte, sem mudar o campeão;
   - repescagens fora;
   - a Super League é a mesma competição;
   - 1975-2009 fica para a fase 4; a 2ª divisão de Port Vila fica fora;
   - edições com o nome do título da página ("2016", "2017", "2017/18", "2024", "2024/25");
   - 3-1-0; tabelas como publicadas.
   Novas, minhas:
   - "Siaraga Port Vila" é um clube à parte do Siaraga de Luganville da van-1 (a RSSSF de 2006 tem os dois no mesmo ano);
   - o Top-4 ganhou o nome "Desempate da vaga (Top-4)": em 2016 é liga (turno único, com tabela); de 2017 a 2019/20 é
     mata-mata, com a etapa na observação;
   - "bt"/"lt" viram W.O. sem gols ("wo"), como na tuv-1 (2009/10 e 2018/19);
   - abandonado e jogado de novo = "abd" + o replay; anulado = "n/p" + o replay;
   - "rebaixado" para quem a tabela marca "Relegated" e quem a nota da página dá como rebaixado, também na repescagem
     (2009/10, 2010/11, 2011/12, 2013/14, 2017/18, 2018/19, 2020/21);
   - 2024: o 7º ao 11º ficam "rebaixado", porque foram para a Premier League (o novo 2º nível de Port Vila) na reforma;
   - 2017/18: o W.O. Erakor x Shepherds fica 0-3 (a decisão de 17/05), não o 0-1 da nota.
6. O que não deu para coletar: metade de 2009/10; os jogos de 2011/12; quase todos os autores; artilheiros, cartões,
   estádio e público. Sem segunda fonte independente do campeão (o ogol "Liga Vanuatu", 1748, não foi baixado; a lista da
   Wikipédia tem títulos trocados). Escudos sem a grafia do ogol.
7. Onde a revisão deve olhar primeiro:
   - Siaraga Port Vila x Siaraga (Luganville);
   - os rebaixados de 2024 por causa da reforma;
   - as datas das temporadas de mais de um ano civil: 2019/20, 2021/22 e 2022/23 (de uma linha da página em diante, tudo
     no ano final);
   - 2017/18: título no saldo, depois de o W.O. passar a 0-3.
8. Próxima competição: a próxima da fase 3, pelo ranking.

## Recado de fim de coleta — sam-2 — 23/12/2026

1. O que foi feito: a sam-2, o 2º nível de Upolu (Division Two em 1984; Division One/First Division de 2001 a 2013;
   Upolu First Division de 2014/15 a 2023), pelo escopo aprovado em 23/12 (a recomendação da pesquisa de 22/12). São 13
   edições (1984, 2001, 2004, 2010/11, 2012/13, 2014/15, 2016, 2017, 2018, 2020, 2021, 2022, 2023), 288 jogos, 1.373
   gols e 49 clubes (24 novos, quase todos times B). Jogos completos em 2004 (45), 2010/11 (123 disputados; 9 não foram
   jogados) e 2018 (120, 16 decididos na mesa); as três tabelas fecham com os jogos. 2023 fica sem campeão (D-31), com
   as tabelas dos dois grupos.
2. **Commit:** "Coleta Oceania: fase 3, sete segundas divisões (fij-2, ncl-2, tah-2, van-2, sam-2, asa-2, tga-2)", um só para as sete.
3. Teste de carga: "sam-2: 13 edições, 288 jogos, 24 clubes novos -> OK" (sem clubes apagados e sem homônimo).
4. Pedidos ao banco e ao painel: carregar a sam-2: tipo "liga", nível 2, país SAM (Samoa), menu "Samoa · 2ª divisão"
   (rótulo "Samoano 2ª divisão"). Não há país novo (bandeira de Samoa já existe).
5. Decisões:
   Do escopo (aprovadas): as 13 edições; campeão pelo 1º da tabela em 2014/15 (Vaiusu), 2016 (Togafuafua, pelo saldo)
   e 2022 (Moata'a); 2021 pela tabela revisada (Lepea), com a original (Moaula 1º) na observação; 2023 com os dois
   grupos e sem campeão; 2020 com o "Lupe ole Soaga B" pelo Samoa Observer; times B e C à parte; playoffs de acesso só na
   observação; clubes com os nomes da sam-1; 3-1-0.
   Novas, minhas:
   a) 2017 e 2020 entram com a ordem do topo como classificação sem números (campeão, vice e os outros), como a aia-1;
      2001 só com o campeão (a RSSSF dá os outros 3 dos 4 primeiros sem ordem: na observação);
   b) 2004 "Vikings n/p Togafuafua [neither showed]" = derrota para os dois ("awd", sem gols), como a tabela conta;
      "Vaitoloa 2-3 Maagao" abandonado, com o resultado mantido; os W.O. de 2004 sem gols ("no goals are awarded");
   c) 2010/11 não leva "jogos incompletos": os 9 que faltam não foram disputados e a tabela fecha;
   d) 2018: os três excluídos (Adidas B, Marist Saint Joseph, Togafuafua B) em 14º a 16º, com a nota; 2021: o USP B,
      o Alamagoto e o Sogi B (resultados anulados) só na tabela publicada, sem posição e fora da classificação
      (num_clubes 12);
   e) "acesso" só onde a página diz "Promoted" (2017 Moata'a; 2022 Alamagoto, Lotopa e Togafuafua);
   f) "Moamoa Roosters" (2018) = One Way Wind e "One Way Win" (2010/11) = One Way Wind, pela regra da sam-1; "YVAM"
      (2014/15) = YWAM; "Marist Saint Joseph" (aka Marist Brothers) como clube novo, sem juntar com nenhum Marist;
      o "Lupe o le Soaga" de 2010/11 é o time principal (não estava na 1ª divisão);
   g) 1984 sem pontuação (só o campeão); o artilheiro de 2020 (Fredly Nipiko, do USP, sem o número de gols) só na
      observação.
6. O que não deu para coletar: os jogos de 2014/15, 2016, 2021, 2022 e 2023; as tabelas de 1984, 2001, 2012/13, 2017 e
   2020; as temporadas sem nada na RSSSF (1985-1999, 2006, 2009/10, 2011/12, 2013/14, 2019, 2024-2026); os anos só com
   fragmentos (fora pelo escopo); os playoffs de acesso; autores, cartões, estádio e público. Segunda fonte do campeão só
   em 2018 (Samoa Observer).
7. Onde a revisão deve olhar primeiro: 2020 (campeão só pelo jornal, e a leitura de time B); a tabela de 2016 (saldo
   absurdo do Vaitele-Uta B e uma derrota a mais); a de 2014/15 (12 clubes com 10 jogos); a identidade do One Way Wind
   / Moamoa Roosters em 2018; e se o Lion of Judah (3º em 2020 pelo jornal) é o mesmo "clube novo" da Premier de 2021.
8. Próxima competição: a próxima da fase 3, pelo ranking.

## Recado de fim de coleta — asa-2 — 23/12/2026

1. **O que foi feito:** a `asa-2` (Segunda Divisão Samoano-Americana) é a Division 2 da FFAS Senior League, de 2012 a 2015, a única 2ª divisão nacional que o país teve. São 4 edições e 102 jogos, todos da RSSSF (páginas copiadas da asa-1).
   - 2012 e 2013 estão completas, e a tabela final fecha com os jogos.
   - O playoff de acesso de 2013 entra como fase da asa-2: Vaiala Tongan 3-1 Black Roses, com data aproximada de 14/12.
   - 2014 e 2015 entram como "jogos incompletos".
   - Os clubes são os da asa-1, sem nenhum novo.
2. **Commit:** "Coleta Oceania: fase 3, sete segundas divisões (fij-2, ncl-2, tah-2, van-2, sam-2, asa-2, tga-2)", um só para as sete.
3. **Teste de carga:** `asa-2: 4 edições, 102 jogos, 0 clubes novos -> OK`. Nenhum clube apagado e nenhum homônimo. As tabelas fecham com os jogos: as finais de 2012 e 2013, a de 2014 depois da 6ª rodada e a de 2015 depois da 4ª.
4. **Pedidos ao banco e ao painel:** carregar a `asa-2`, com tipo "liga", nível 2, país ASA (Samoa Americana) e menu "Samoa Americana · 2ª divisão". O rótulo é "Samoano-Americano 2ª divisão". Não há país novo nem bandeira para baixar.
5. **Decisões**
   - **Do escopo (aprovado em 23/12):**
     - as 4 edições;
     - 2014 e 2015 como "jogos incompletos";
     - o playoff de 2013 como fase "Desempate da promoção (contra a 1ª divisão)";
     - o playoff de 2012 só na observação, porque não tem placar;
     - os clubes e os times B como na asa-1.
   - **Novas, minhas (a opção mais conservadora):**
     - 2015: os 2 jogos que o Tafuna Jets jogou (3-0 no Black Roses e 2-3 para o Green Bay) ficam "n/p", com o placar de campo na observação. A tabela da página não os conta, por causa da exclusão do Tafuna Jets.
     - 2015: os 2 W.O. do Tafuna Jets também ficam "n/p", com a nota.
     - "bt"/"lt" viram W.O. sem gols (`wo`), como na tuv-1.
     - As tabelas do meio da temporada (2014 e 2015) ficam fora das tabelas publicadas, mas foram conferidas com os jogos.
     - A classificação de 2014 e 2015 é a da página: só os números que ela dá. Os dois excluídos de 2015 ficam em 4º e 5º, com a nota.
     - O jogo de 07/11/2015 fica sem rodada.
6. **O que não deu para coletar:**
   - os jogos do playoff de acesso de 2012;
   - as rodadas 7 a 9 de 2014;
   - a 2ª metade de 2015;
   - os números completos das tabelas finais de 2014 e 2015;
   - autores dos gols, cartões, estádios e público.
7. **Onde a revisão deve olhar primeiro:**
   - A classificação final de 2015: o Pago Youth tem 12 pontos, mas perdeu do Black Roses ("bt"), e o formato da 2ª metade não é conhecido.
   - Os "n/p" de 2015.
   - A data aproximada do playoff de 2013.
   - Um achado sobre a asa-1, onde não mexi:
     - o Vaitogi United foi 6º da Divisão 1 em 2012, fora da zona do playoff, mas jogou a Divisão 2 em 2013;
     - o Pago Youth B foi 8º e continuou na Divisão 1;
     - o Kiwi Soccers sumiu.
8. **Próxima competição:** a próxima da fase 3, pelo ranking.

## Recado de fim de coleta — tga-2 — 23/12/2026

1. **O que foi feito:** a 2ª divisão de Tonga (`tga-2`), uma competição só, com o nome de cada ano:
   - First Division em 2009 e 2010/11;
   - Division 1 em 2013/14, sem campeão (D-31), com as tabelas parciais de 26/10;
   - Division I em 2019;
   - Division II da 2ª etapa em 2021;
   - Men's Division II em 2023, só a final, pela federação.
   - Campeões: Longoteme, Veitongo, Nukuhetulu, Nukuhetulu e Ha'amoko United.
   - Ao todo: 6 edições, 61 jogos, 228 gols e 35 clubes.
2. **Commit:** "Coleta Oceania: fase 3, sete segundas divisões (fij-2, ncl-2, tah-2, van-2, sam-2, asa-2, tga-2)", um só para as sete.
3. **Teste de carga:** `tga-2: 6 edições, 61 jogos, 18 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - Carregar `tga-2` com tipo "liga", nível 2, país TGA e menu "Tonga · 2ª divisão".
   - País novo: nenhum.
5. **Decisões**
   - Do escopo aprovado:
     - Escopo A com as 6 edições.
     - O Veitongo de 2010/11 é o clube da vila, separado do Lotoha'apai United.
     - 2013/14 entra sem campeão, só com as tabelas parciais.
     - Uma competição só, com o nome de cada ano.
     - Segundos times à parte e os nomes da tga-1.
     - Tuvalu e Kiribati ficam de fora.
   - Novas, minhas:
     - Em 2010/11, Kolofo'ou, Manuka, Longoteme e Ha'amoko viraram "B", porque o 1º time deles jogava a Premier na mesma temporada (regra automática no código).
     - O "(2nd)" da RSSSF em 2019 virou "B".
     - "Navutoka Punjas" = Navutoka.
     - "Warlord"/"Warlords" (2013/14) = Ngele'ia.
     - "Houmakelikao Steeler" e "Houmakelikao Zion" ficaram como dois clubes novos, separados entre si e do Houmakelikao.
     - "Hihifo Young Stars" fica separado do Hihifo Gents (que é o Fahefa).
     - Classificação: campeão e vice pela final, depois os eliminados do mata-mata ordenados pela tabela, com os números da fase regular. 2009 tem só os 3 primeiros e 2010/11 só os 4 do mata-mata.
     - Na final de 2023, o minuto 15 do Vakatapu foi deduzido do texto ("3 minutos" depois do 12'). O pênalti do Fili e dois gols do Kendler ficaram sem minuto.
     - Os jogos de 2013/14 ficaram sem data ("26 ou 27/10").
     - Os W.O. com "awarded 3-0" entram como `awd` 3-0. As vitórias "bt"/"lt" entram como `wo`, sem placar.
6. **O que não deu para coletar:**
   - 2009: quase todos os jogos e o playoff de acesso.
   - 2010/11: as rodadas 1 a 5 e 7 em diante, e as semifinais.
   - 2013/14: o resto da temporada e o campeão.
   - 2019: os 90 jogos da fase regular e as datas do playoff.
   - 2021: os placares das semifinais e da final, e o 3º lugar.
   - Em geral: cartões e público.
7. **Onde a revisão deve olhar primeiro:**
   - Os segundos times de 2010/11.
   - "Warlords" = Ngele'ia.
   - Os dois Houmakelikao de 2019.
   - A tabela de 2019, que só traz o saldo e não fecha.
8. **Próxima competição:** a próxima da fase 3, pelo ranking.

## Correção — identidades de clubes da Nova Zelândia (nzl-copa e nzl-2) — 23/12/2026

Por ordem do Guilherme (análise em `coleta/comum-oceania/pontas-soltas-2026-12-23.md`):
- **nzl-copa:** FC Nelson separado do Nelson Suburbs (eram 9 jogos do Nelson Suburbs contra ele mesmo; ~29 jogos de 2011 a
  2026 passam ao FC Nelson, clube novo); Woolston WMC (2002-2006) = Woolston; Christchurch City de 2000-2001 = o
  Christchurch City da nzl-1 (não o Christchurch City AFC); Queenstown = Queenstown Rovers; Red Sox de 2002-2004 = Red Sox
  Riverside; Tauranga City United de 2000 = Tauranga City.
- **nzl-2:** as mesmas regras: 196 jogos passam a "Woolston" e 18 (1999) a "Woolston B"; 42 do Christchurch City AFC a
  "Christchurch City B"; 33 a "Queenstown Rovers"; 54 a "Red Sox Riverside"; 24 a "Tauranga City" (o vice de 2000 muda).
- **nzl-1:** só as regras (nenhum jogo muda).
- Testes de carga: `nzl-1: 55 edições, 7481 jogos -> OK`; `nzl-copa: 98 edições, 8360 jogos, 2 clubes novos -> OK` (o
  carregador apaga 3 clubes que deixaram de existir: Queenstown, Woolston WMC, Tauranga City United); `nzl-2: 57 edições,
  20670 jogos -> OK`.
- **Pedido ao agente 1:** recarregar a nzl-copa e a nzl-2 (e a nzl-1, para os nomes de fonte). O `testar_carga.py` da
  Oceania agora avisa jogo com mandante igual ao visitante.

## Correção — tah-2 com os jogos de 2015/16 e 2016/17 — 23/12/2026

Por ordem do Guilherme (item 13 de `coleta/comum-oceania/pontas-soltas-2026-12-23.md`): as duas temporadas tinham só a
tabela da RSSSF; agora têm os jogos do calendário da FTF (https://tps.ftf.pf/2015-2016/L2_P1_2015, 108 jogos;
https://tps.ftf.pf/2016-2017/L2_P1_2016, 84 jogos, 4 W.O. com 3-0), conferidos com a tabela da RSSSF (zero diferença em
jogos, vitórias, empates, derrotas e gols; a tabela que vale continua a da RSSSF, porque a FTF não tem os pontos de bônus de
2015/16). Regras de clube novas: "AS PUEU" (2015/16) = AS Taravao AC; "TEFANA" e "TAIARAPU FC" (2016/17) = AS Tefana B e AS
Taiarapu B (os principais jogavam a 1ª divisão). Nenhum clube novo. Teste de carga: `tah-2: 31 edições, 1995 jogos -> OK`.
**Pedido ao agente 1:** recarregar a tah-2.

## Recado de fim de coleta — tuv-copa — 23/12/2026

1. **O que foi feito:** `tuv-copa` = Independence Cup de Tuvalu (a fase 2 que tinha ficado para trás), só a Divisão A: 28
   edições (1988, 1990, 1998-2013, 2015-2024), 86 jogos (84 com placar), 333 gols, os 8 clubes da tuv-1. Só a final em
   1988, 1990, 1998-2011 e 2015 (a de 2002 com data, pela tuvalucup02); grupos e mata-mata em 2012, 2013, 2020, 2021 e
   2023; 2018 só a 1ª rodada dos grupos; 2022 só semifinais e final; 2016, 2017, 2019 e 2024 só o campeão. Fontes: RSSSF
   tuvalucuphist, tuvalucup02 e as páginas da tuv-1.
2. **Commit:** "Coleta Oceania: tah-2 2015/16-2016/17 e Independence Cup de Tuvalu (tuv-copa)" (junto com a correção da
   tah-2).
3. **Teste de carga:** `tuv-copa: 28 edições, 86 jogos, 8 clubes novos -> OK` (carregada depois da tuv-1: 0 clubes novos).
4. **Pedidos ao banco e ao painel:** carregar a `tuv-copa` depois da `tuv-1` (tipo "copa", país TUV, menu "Tuvalu ·
   Copa"); nenhum país novo.
5. **Decisões:** as do escopo de 23/12 (ilha = clube em todos os anos, com a contagem da lista na observação; "Vaitupu"
   de 2015 = Tofaga, com dúvida; 2018 só Funafuti "A", campeão Manu Laeva; 2023 só "Taulaga"; "bt" sem placar; fora o 3º
   lugar de 2012, o "n/p" de 2021 e os grupos de 2022; datas só da página; final de 2022 2-0, "1-0" na observação; fora
   B-Teams, Outer Islands, Overall e Tutokotasi). Novas: as finais tiradas da lista com o vencedor como mandante, sem data
   ("mando desconhecido"); 2018 com os grupos A e B da tabela da RSSSF ("Pool A?") e só o campeão na classificação;
   classificação calculada (fase alcançada, pontos) nas edições com mais de uma fase, nenhuma nas só com a final (como na
   sam-copa e na tga-copa); artilheiros de 2020 pela linha "Topscorers"; estádio Funafuti Sports Ground de 2011 em diante.
   Kiribati: sem copa nacional de clubes (a "National Day Tournament" de 2025, na RSSSF kiri2025, é só de Tarawa, edição
   única).
6. **O que não deu para coletar:** os jogos antes da final em 1988-2011 e 2015; as datas das finais da lista; 2016, 2017,
   2019 e 2024 (só o campeão); as rodadas 2 e 3, as semifinais e a final de 2018; os grupos de 2022 e o 3º lugar de 2012
   (sem placar); o placar das finais de 2020 e 2023; autores fora de 2020, cartões e público.
7. **Onde a revisão deve olhar primeiro:** 2015 ("Vaitupu" contado como Tofaga); 2018 (campeão pela lista e grupos com
   "?"); o mando das finais tiradas da lista; o artilheiro de 2020 (5 x 6 gols do Kelesoma); 2021 (a lista escreve a final
   ao contrário; vale a página).
8. **Próxima competição:** as pontas soltas restantes (nzl-1 2026, fij-1 1991/1996, ncl-copa 1988, notas da ncl-2 e da
   asa-1); a fase 4 está parada.

## Correção — pontas pequenas (fij-1, ncl-copa, asa-1) — 23/12/2026

Por ordem do Guilherme (itens 9, 10 e 12 de `coleta/comum-oceania/pontas-soltas-2026-12-23.md`):
- **fij-1 1991:** o vice (Nasinu) e a nota dos semifinalistas e da repescagem, pela página fiji91 (que a lista de campeões
  não liga); **1996:** a nota da repescagem (fiji96). Nenhum jogo muda.
- **ncl-copa 1988:** a data da final (16/10/1988), pela newcal88.
- **asa-1 2012:** a observação da saída do Vaitogi United e do Kiwi Soccers (OFC, 09/08/2013). Nenhum jogo muda.
- A nota de 23/12 sobre o OC Hmeleck na ncl-copa não era erro (corrigida na `ncl-2` e acima).
- Testes de carga: `fij-1: 50 edições, 2175 jogos -> OK`; `ncl-copa: 71 edições, 549 jogos -> OK`; `asa-1: 30 edições,
  958 jogos -> OK`. **Pedido ao agente 1:** recarregar a fij-1, a ncl-copa e a asa-1.

## Recado de fim de coleta — nzl-1 de 2026 — 23/12/2026

1. **O que foi feito:** a temporada 2026 da New Zealand National League na `nzl-1`, no formato de 2022-2025: as ligas
   regionais como 1ª fase (Northern 132 jogos, Central 90, Southern 90), a fase nacional (11 clubes, 55 jogos) e a Grand
   Final (13/12/2026, Kiwitea Street: Auckland City 3-3 Wellington Olympic, 5-6 nos pênaltis). 368 jogos, 1.316 gols, 32
   clubes. **Campeão: Wellington Olympic; vice: Auckland City** (1º da fase nacional, na observação).
2. **Commit:** "Coleta Oceania: nzl-1 de 2026".
3. **Teste de carga:** `nzl-1: 56 edições, 7849 jogos, 1 clubes novos -> OK` (1970-2025 sai igual).
4. **Pedidos ao banco e ao painel:** recarregar a `nzl-1` (edição 2026 nova; clubes novos FC Western e Northern AFC).
5. **Decisões:** pela ordem do Guilherme ("pode seguir a Wikipédia"), a fonte principal é a Wikipédia, conferida com o
   Ultimate NZ Soccer, o soccerassociation.com e o ogol (a RSSSF nz2026 ainda não existe; campeão e vice pela lista nzchamp
   de 20/12); os 3 jogos do playoff de acesso a 2027 ficam fora (como em todos os anos), só na observação. Do agente: o mando
   de Auckland FC Reserves x Birkenhead United pela Wikipédia e pelo Ultimate NZ Soccer (o soccerassociation e o ogol dão os
   dois jogos com o Birkenhead em casa); datas do soccerassociation (8 jogos com 1 dia a menos no ogol); a tabela nacional
   da Wikipédia (a do Ultimate NZ Soccer erra os gols do Napier City Rovers, mas a matriz dele bate).
6. **O que não deu para coletar:** autores dos gols (a Wikipédia tem só os da final), cartões e público.
7. **Onde a revisão deve olhar primeiro:** conferir com a nz2026 da RSSSF quando sair; o mando de Auckland FC Reserves x
   Birkenhead United; a Southern League de 2025, que o leitor agora consegue ler completa (está no `WIKI_FORA`).
8. **Próxima:** nenhuma pendente na Oceania além da fase 4 (parada), do Waterside Canterbury (espera o ok) e da KIFF Pro
   League (campeão entre fevereiro e maio de 2027).

## Correção — Waterside Canterbury = Woolston (nzl-copa) — 23/12/2026

Por ordem do Guilherme: o Waterside de Christchurch (Chatham Cup de 1964 a 1968) é o Woolston, com outro nome (Ultimate NZ
Soccer, DBSouthern/id77: "FORMED 1944 as Waterside ... Name changed to Woolston Working Men's Club in 1969", com a ficha
dos jogos de 1965-1968; a RSSSF não traz os dois nomes no mesmo ano e não há outro Waterside em Canterbury depois de 1969).
8 jogos da nzl-copa passam ao Woolston (1964-0012, 1965-0044, 1965-0073, 1966-0024, 1966-0058, 1966-0076, 1967-0005,
1968-0006); o de 1964 está na parte 1, já no banco. Divergência anotada: em 1969 a RSSSF dá "Technical wbd Woolston WMC"
na 1ª fase e o Ultimate NZ Soccer dá folga e 0-2 com o Technical na 2ª (a copa segue o Ultimate NZ Soccer). Teste de carga:
`nzl-copa: 98 edições, 8360 jogos -> OK`. **Pedido ao agente 1:** recarregar a nzl-copa (inclusive a parte 1).

## Revisão de 23/12, parte 1 de 6: código comum — 23/12/2026

1. **O que foi feito:** o "antes de qualquer outra coisa" do parecer da revisão de 23/12, no código comum
   (`coleta/comum-oceania/rsssf_oce.py`, `testar_carga.py`) e nos importadores. As 31 competições foram reimportadas e
   comparadas, linha a linha, com os pacotes de antes.
   - Vitória sem placar ("bt"/"lt", "w-l"/"l-w"): código próprio **"vit_m"/"vit_v"**, com o vencedor no código. 167 jogos
     deixam de ser "wo": tah-copa 47, ncl-2 64, ncl-copa 17, tuv-1 10, cok-copa 5, sam-copa 5, van-2 4, fij-copa 3, tga-2 3,
     tga-copa 2, tuv-copa 2, kir-1 2 e asa-2 2.
   - W.O. de verdade:
     - "A w/o B" passa a ser W.O. a favor do A, e não mais "awd" sem vencedor;
     - "wbd"/"lbd" passam a ser lidos: a nzl-copa ganha os 30 W.O. do NZLC-003, sem o 2-0 convencional, e 1 jogo novo
       (2005, Royal Navy lbd Three Kings United);
     - na kir-1, o placar dado da nota ("[awarded 3-0]").
   - Datas: "[date?]", "[dates?]", "[date ?]", "[dates unknown]", só o mês ("[Jan]") e o intervalo ("[Apr 9-11]") deixam o
     jogo sem data, com "data desconhecida (RSSSF: ...)". Antes, o jogo herdava a data de cima e o texto ia para os autores.
     A rodada com "?" ("Round 5 [Jun 24?]") passa a ser data aproximada.
   - Notas de duas linhas: o resto da nota, à direita da linha de baixo, volta ao jogo certo.
   - "awd" das 1ªs divisões: a nota entra na observação, e o placar de campo vem do "originally X-Y" / "abandoned at X-Y".
   - Formato: começa por "jogos incompletos" em 8 competições, com `rsssf_oce.formato_incompleto()`.
   - Classificação das copas, numa regra única (`rsssf_oce.classificacao_minima()`):
     - edição só com o campeão: uma linha;
     - edição só com a final: o campeão e o vice, com os números da final;
     - edição sem campeão: nenhuma linha.

     Ganham linhas: ncl-copa 88, tah-copa 85, tuv-copa 34, cok-copa 23, tga-copa 22, sam-copa 9 e asa-copa 6.
   - Teste de carga: nas copas, avisa clube em dois confrontos da mesma fase, eliminado que volta e vencedor que some.
2. **Commit:** "Coleta Oceania: revisão de 23/12, parte 1 (código comum)".
3. **Teste de carga:** as 31 competições dão "-> OK".
   - O aviso novo de mata-mata aponta casos para as partes 2 e 5: nzl-copa 92, tah-copa 12 e cok-copa 3. Entre eles estão
     o Wellington United de 1965-1967 (NZLC-001) e o Western Suburbs de 1966-1968.
4. **Pedidos ao banco e ao painel (agente 1):**
   - **painel:** tratar "vit_m"/"vit_v" no `SEM_PLACAR` (rótulo "vitória (placar desconhecido)", não "W.O.") e no `jogoSP`
     (destacar o vencedor, como "wo_m"/"wo_v"). Até lá, o código novo aparece como "sem placar", em cinza;
   - **recarga:**
     - as 1ªs divisões que já estão no banco, porque mudam datas, notas e W.O.: nzl-1, fij-1, tah-1, ncl-1, cok-1, sam-1,
       sol-1, png-1, asa-1, tga-1 e van-1. Na fij-1, 2004 Ba FC x Labasa passa de "awd" sem vencedor para W.O. do Ba;
     - a nzl-copa;
     - quando entrarem, as demais competições da Oceania.
5. **Decisões:**
   - Do Guilherme (23/12): o nome do código, "vit_m"/"vit_v".
   - Do agente, nas copas:
     - na edição só com a final, o vice entra com os números da final (como a cok-copa de 1984 já fazia);
     - a final sem placar conhecido fica com os gols em branco.
   - Do agente, na FIJ2-010: a rodada "[Jun 24?]" é data aproximada, como a FIJ1-002 de 03/12. O caso do clube com dois
     jogos no mesmo dia fica para a parte da fij-2.
6. **Ainda não feito (vai nas partes seguintes):**
   - os nomes de clube da Nova Zelândia e o cruzamento de nomes entre as competições (item 4 do parecer);
   - o "acesso" em todo promovido (item 5);
   - a asa-1 com "1996/97" (item 6). É a única competição com o ano do nome diferente do `ano_inicio`: nzl-copa 2021,
     cok-copa 1999, ncl-2 2016/2018/2020 e png-1 2022 já têm `ano_inicio` igual ao nome;
   - as partes por competição: NZLC-003 (a nota do 2-0 do Ultimate NZ Soccer e o 2-2 de campo de 2023), ASA2-003 (o jogo
     de 21/10, provável W.O.), VAN2-004 (o 0-1 do ogol), NCLC-004 (o "awd" de 2003/04) e TAHC-001 (o leitor da tah-copa).
7. **Ids corrigidos (para a revisão reconferir):**
   - **completos:** TAHC-004, NCLC-004 (os 17 "bt"/"lt"), FIJC-001, COKC-002, SAMC-001, TUVC-002, NCL2-003, VAN2-004 (o
     código), TGA2-001, TGAC-004, TUV1-003, KIR1-009, KIR1-001, RC5-138, RC5-139, TUV1-001, KIR1-005, COKC-008, SAMC-002,
     TGAC-005, NCLC-005 e TAHC-008;
   - **em parte:** NZLC-003 (os 30 W.O.) e ASA2-003 (o jogo de 07/11).
8. **Próxima:** a parte 2, nzl-copa (NZLC-007, NZLC-008, RC5-141, as D-161 a D-165 e os nomes de clube).

## Revisão de 23/12, parte 2 de 6: nzl-copa (Chatham Cup) — 23/12/2026

1. **O que foi feito:** os achados da 1ª revisão da `nzl-copa` e as decisões D-161 a D-165, pela recomendação do Guilherme.
   - **D-161 (NZLC-001):** a linha do Diamond é o Wellington United da nzl-1, inclusive o Diamond dos anos 1920. O
     Wellington United de 1964-1967 (ex-Zealandia) fica à parte, como "Wellington United (1964-1967)".
   - **D-162 (NZLC-008):** 1952 com dois campeões (North Shore United e Western AFC, `co_campeao`) e sem vice.
   - **D-163 (NZLC-009):** o Hospital, campeão de 1935, é o Western Suburbs.
   - **D-164 B (NZLC-010):** o Tramurewa, campeão de 1931, é o Manurewa; o Tramways fica à parte.
   - **D-165 (NZLC-011):** o FC Nelson continua o Nelson United, campeão de 1977, com o nome da nzl-1.
   - **NZLC-002 (homônimos de outra região):** "Western Suburbs (Wanganui)" (8 jogos de 1966-1968), "Shamrock (Hawke's
     Bay)" (1969), "Eastern Suburbs (Whangarei)" (1999), "Western (Taranaki)" (2008-2009) e "Central SC (Blenheim)" (2019,
     2023 e 2025).
   - **NZLC-006 (nomes duplicados):** Western Subrubs, Marist Palm. North, Northern Heart, Madhatters, Petone Wests e
     Island Bay United Marist voltam ao clube certo.
   - **RC5-141:** o "Waterside Karori" de 1971 é o Waterside (o Waterside Karori é a fusão de 1988).
   - **NZLC-007:** 1929 Auckland Thistle 5-3 Auckland YMCA volta à fase regional de Auckland, com "depois da prorrogação".
     A nota "Final quarter of match..." era lida como "Final".
   - **NZLC-003:** os 30 W.O. da parte 1 ganham a nota "o Ultimate NZ Soccer dá 2-0". Em 2023, West Auckland x Papakura
     City ganha a nota "em campo, 2-2 e 8-9 nos pênaltis para o Papakura City, desclassificado depois".
   - **NZLC-004:** 1978 Mount Wellington 1-0 Courier Rangers é o jogo repetido. Antes era um W.O. invertido.
   - **NZLC-005:** 1979, "Porirua City" 1-13 Victoria University (pela RSSSF); 1987, Massey University "vit_m" Red Sox (a
     RSSSF dá "bt"; a observação diz que o Ultimate NZ Soccer dá 1-2).
   - **NZLC-016:** os 6 jogos com "placar dado pela federação" passam a "awd". O de 2013, com os dois desclassificados,
     fica "awd" sem gols, derrota para os dois.
   - **NZLC-012:** final de 1947 com prorrogação.
   - **NZLC-018:** 1962 com dois "passou nos escanteios"; 1976 com o 2-2 e o jogo repetido da semifinal.
   - **NZLC-013:** quartas de 2023 em 2023-07-29.
   - **NZLC-014:** as finais de 1992, 2022, 2023 e 2024 ganham a data ("{{Start date}}" e "Sept.").
   - **NZLC-015:** em 2023, quem só levou cartão sai dos autores; o gols.csv ganha 300 autores.
   - **Prorrogação:** o campo "aet" das caixas da Wikipédia passa a ser lido, e cerca de 70 jogos ganham "depois da
     prorrogação".
   - **NZLC-017:** a região da página da RSSSF não vale mais nas rodadas nacionais (55 jogos a menos com grupo).
2. **Commit:** "Coleta Oceania: revisão de 23/12, parte 2 (nzl-copa)".
3. **Teste de carga:** `nzl-copa: 98 edições, 8361 jogos, 6 clubes novos -> OK`.
   - O aviso de mata-mata cai de 92 para 49 casos, sem nenhum novo.
   - Saem 10 clubes: Diamond, FC Nelson, Hospital, Tramurewa e os 6 nomes duplicados.
   - Entram 5: os homônimos de outra região e o Wellington United (1964-1967). O Porirua City já existia como automático
     e agora ganha cidade e região.
   - A nzl-1 e a nzl-2 saem iguais.
4. **Pedidos ao banco e ao painel (agente 1):** recarregar a `nzl-copa` inteira, também a parte 1 (1923-1964), porque
   mudam Diamond, Hospital, Tramurewa e 1929. É também o NZLC-019.
5. **Decisões:**
   - Do Guilherme (23/12): D-161 a D-165, pela recomendação.
   - Do agente:
     - na D-165, o clube único fica com o nome da nzl-1, "Nelson United", como o Woolston e o Wellington United. Assim a
       nzl-1, que está no site, não muda;
     - o "Central SC" da RSSSF e o "Central (Blenheim)" do Ultimate NZ Soccer são um clube só, "Central SC (Blenheim)":
       em 2023 ele recebe o Nelson Suburbs no A&P Showgrounds de Blenheim. A revisão sugeria "Central SC (Nelson)" e
       "Central (Blenheim)" separados;
     - as desclassificações com placar de campo seguem "wo", com o vencedor e o placar de campo na observação. O plano
       reserva o "awd" sem gols para a derrota dos dois.
6. **Ainda não feito:**
   - **NZLC-005, "a conferir":** 1989, 2000, 1964, 1972 e 1999, e os 49 avisos de mata-mata que restam. A revisão pediu
     para conferir no Papers Past antes de mexer.
   - **NZLC-006, "prováveis":** Fury, Maycenvale, Kawerau, Selwyn e South End. Ficam separados: quatro deles têm os dois
     nomes no mesmo ano, e do Fury não há prova.
   - **NZLC-017:** os grupos das 4ª e 5ª fases dos anos 1980, que eram regionais de fato. O 1986-0086 é da 3ª fase, com o
     rótulo da página.
   - **NZLC-015:** os autores de 1986 e 2007.
   - **NZLC-014:** as datas de 1997 sem data na página.
   - **D-165 na nzl-2:** o FC Nelson da nzl-2 tem regra própria e vai na parte 3.
7. **Ids corrigidos (para a revisão reconferir):**
   - **completos:** NZLC-001, NZLC-002, NZLC-003 (com a parte 1), NZLC-004, NZLC-007, NZLC-008, NZLC-009, NZLC-010,
     NZLC-011, NZLC-012, NZLC-013, NZLC-016, NZLC-018 e RC5-141;
   - **em parte:** NZLC-005 (1979 e 1987), NZLC-006 (os 6 certos), NZLC-014 (as finais), NZLC-015 (2023) e NZLC-017 (os
     exemplos de 1979 e 1971).
8. **Próxima:** a parte 3, nzl-2 com a nzl-1 (D-158 a D-160, NZL2-001 a NZL2-012 e o FC Nelson).

## Revisão de 23/12, parte 3 de 6: nzl-2 (com a nzl-copa) — 23/12/2026

1. **O que foi feito:** os achados da 1ª revisão da `nzl-2` e as decisões D-158 a D-160, pela recomendação do Guilherme,
   mais a D-165 na nzl-2.
   - **D-158 (NZL2-011):** o Caversham continua campeão de 2000. Não muda nada; a decisão só ficou registrada.
   - **D-159 (NZL2-012):** o último da NSL que jogou o playoff sai da classificação da edição. Os jogos contra ele
     continuam contando, e ele fica na observação. Saem o Western Suburbs (1971), o Caversham (1973), o Wellington United
     (1974), o Wellington City (1975) e o Waitakere City (2002). Os vices passam a ser Christchurch Rangers (1973), Porirua
     United (1974) e Christchurch Rangers (1975).
   - **D-160 (NZL2-008):** o New Plymouth Old Boys é o New Plymouth Rangers, com o nome da nzl-1. Vale na nzl-2 (1988-1989)
     e na nzl-copa (1962-1993). O "New Plymouth Rangers" de 1989 na nzl-copa, que cai na 1ª fase enquanto o Old Boys vai
     às quartas, é outro clube: "Rangers (New Plymouth)". A nzl-1 não muda.
   - **D-165:** na nzl-2, o FC Nelson (2023-2025) é o Nelson United, e o FC Nelson B é o Nelson United B.
   - **NZL2-007:** na nzl-copa, o AFC Waikato (1986-1987) é o Waikato United.
   - **NZL2-009:** Naenae Old Boys = Naenae (1970-1974), Gisborne City Marist = Gisborne City (2004) e Rangers AFC Blenheim
     = Blenheim Rangers (2023-2025), com os nomes da nzl-copa.
   - **NZL2-001 e NZL2-002:** observação nos jogos do playoff de 1971 (Takapuna 0-0 Western Suburbs: a tabela da RSSSF
     conta vitória do Western Suburbs por 3 gols) e de 1974 (Caversham 1-1 Porirua United: a tabela conta 1-0).
   - **NZL2-003:** as 12 linhas da tabela publicada com erro de digitação do Ultimate NZ Soccer foram corrigidas para o
     valor em que a RSSSF e os jogos concordam, com a nota na coluna da fonte.
   - **NZL2-004:** os 3 jogos da série de acesso de 2001 ganham a nota "data do cabeçalho da RSSSF; a série foi de 31/08 ao
     início de setembro".
   - **NZL2-005:** os autores dos gols dos jogos da RSSSF de 2000-2002 (15 jogos) entram no `gols_texto`.
   - **NZL2-006:** as ligas regionais de 2000-2005 ganham a data e a rodada da RSSSF (1.630 jogos), em
     `coleta/nzl-2/datas_rsssf.py`. Só entra o jogo que casa pelos dois clubes do mesmo grupo, com o mesmo mando e o mesmo
     placar. Conferido: todas as datas caem entre março e setembro e nenhum clube tem dois jogos no mesmo dia.
   - **NZL2-010:** a observação das edições de 1977-1982 e 1987-1990 diz quem subiu para a NSL. A fonte é a RSSSF, menos em
     1981 e 1982, que vêm dos clubes novos da NSL do ano seguinte.
   - **Leitor comum:** a linha "[?]" (data desconhecida) deixa o jogo sem data. Antes ele herdava a data de cima: 2000,
     Wanganui City x Gisborne City. As outras 28 competições saem iguais.
2. **Commit:** "Coleta Oceania: revisão de 23/12, parte 3 (nzl-2)".
3. **Teste de carga:**
   - `nzl-2: 57 edições, 20670 jogos -> OK`;
   - `nzl-copa: 98 edições, 8361 jogos -> OK`, com o aviso de mata-mata em 47 casos (eram 49);
   - `nzl-1: 56 edições, 7849 jogos -> OK`, igual.
4. **Pedidos ao banco e ao painel (agente 1):** recarregar a `nzl-copa` (New Plymouth e Waikato) e, quando entrar, a
   `nzl-2`.
5. **Decisões:**
   - Do Guilherme (23/12): D-158, D-159 e D-160, pela recomendação.
   - Do agente:
     - na D-160, o clube único fica com o nome da nzl-1 ("New Plymouth Rangers"), como na D-165. O nome de época "New
       Plymouth Old Boys" fica nos `nomes_fonte`;
     - o Rangers de 1989 da nzl-copa fica à parte;
     - nas datas da RSSSF, só o jogo de placar igual. Nos 53 de placar diferente nada muda, e eles estão em
       revisao/NZL2/rsssf_jogos.txt.
6. **Ainda não feito:**
   - **NZL2-009, os "prováveis":** Papanui Working Mens Club (1979) e Parklands (1996). Ficam separados até a página do
     clube no Ultimate NZ Soccer confirmar.
   - **NZL1-004:** a data do mata-mata de 1994 da nzl-1 continua sem fonte.
7. **Ids corrigidos (para a revisão reconferir):**
   - **completos:** NZL2-001, NZL2-002, NZL2-003, NZL2-004, NZL2-005, NZL2-006, NZL2-007, NZL2-008, NZL2-010 e NZL2-012
     (com a D-159);
   - **em parte:** NZL2-009 (as 3 certas);
   - **só registro:** NZL2-011 (D-158).
8. **Próxima:** a parte 4: kir-1, asa-1 ("1996/97"), tga-1 e tuv-1.

## Revisão de 23/12, parte 4 de 6: kir-1, asa-1, tga-1 e tuv-1 — 23/12/2026

1. **O que foi feito:**
   - **asa-1:**
     - **ASA1-001 (alto, no ar):** as temporadas que cruzam o ano ganham a barra: "1996/97", "1999/2000" e "2004/05". O
       ano da lista de campeões vai para `edicoes.LISTA` e para a observação; antes, o site mostrava "1996", "1999" e "2004";
     - **D-167 (ASA1-005):** 1999/2000 com dois campeões, PanSa e Wild Wild West (`co_campeao`), sem vice;
     - **ASA1-002:** os 110 jogos de 2025 da plataforma de resultados da federação (Comet, no site da federação de Fiji),
       com data e rodada. Eles fecham com a tabela da RSSSF: 1 tabela conferida, 0 divergente;
     - **ASA1-003:** a rodada 11 de 2023 em 10/10 (a RSSSF dá "Oct 9?"); nos outros 5 jogos, a data da plataforma vai na
       observação;
     - **ASA1-004:** a observação de 2023 diz que a plataforma mostra outro formato.
   - **tga-1:**
     - **D-168 (TGA1-001):** 1971/72 com três campeões: Kolofo'ou, mais Veitongo e Ngele'ia em `co_campeao`
       ("Veitongo / Ngele'ia", como a bra-ce-1 de 1992), sem vice;
     - **TGA1-002:** os 36 jogos com placar da fase regular de 2023, pela plataforma da federação. Ficam fora os dois
       "WBD" (W.O.) do Fasi mo e Afi, que desistiu antes de jogar, e o Lotoha'apai 3-0 Fasi vira "awd" (provável placar
       dado);
     - **TGA1-003:** o texto de 2022 diz o que a classificação faz: o Popua, excluído, em último.
   - **kir-1:**
     - **KIR1-002:** os 19-2 e 26-4 de 2006 entram (o "(!)" depois do placar escondia os dois jogos);
     - **KIR1-003:** o jogo repetido de 2006 (Makin 9-1 Nikunau) vai para a fase "Desempate (jogo repetido)", fora da
       tabela do grupo;
     - **KIR1-004:** 2010 e 2019 ganham os eliminados nos grupos (6 e 15) abaixo dos clubes do mata-mata, sem números e com
       a campanha na observação. A tabela publicada de 2010 fica com as 22 linhas;
     - **D-175 (KIR1-006):** em 2025, "Teinainano Urban Council FC", "Marakei FC" e "Nonouti FC" ficam à parte das seleções
       das ilhas e dos conselhos;
     - **KIR1-007:** 3 pontos por vitória em 2010 e 2019;
     - **KIR1-008:** o 3º lugar de 2013 sem data, com a nota;
     - **KIR1-010:** as notas da RSSSF vão para a observação ("by default", "result inferred from footage", "Makin nos
       pênaltis", os placares da súmula de 2025). As tabelas publicadas ganham o grupo: o "Final Table:" era lido como a
       fase Final. Entram também as linhas com número no nome ("Tarawa Urban Council 1", "Arorae 2").
   - **tuv-1:**
     - **TUV1-002:** o artilheiro de 2019, James Lepaio (Tofaga), 15 gols, pela RSSSF e pela Wikipédia (D-75);
     - **TUV1-004:** em 2012, "o Vaoloa não compareceu" (a nota diz "defaulted", não "forfeited").
   - **Código comum:** `coleta/comum-oceania/plataforma_comet.py`, o leitor da plataforma, que serve à Samoa Americana
     (2021-2025) e a Tonga (2022-2026). As páginas ficam em `data/coleta/asa-1/plataforma/` e
     `data/coleta/tga-1/plataforma/`.
2. **Commit:** "Coleta Oceania: revisão de 23/12, parte 4 (kir-1, asa-1, tga-1, tuv-1)".
3. **Teste de carga:**
   - `kir-1: 17 edições, 433 jogos -> OK`;
   - `asa-1: 30 edições, 1068 jogos -> OK`;
   - `tga-1: 43 edições, 237 jogos -> OK`;
   - `tuv-1: 35 edições, 183 jogos -> OK`.
4. **Pedidos ao banco e ao painel (agente 1):**
   - recarregar a **asa-1** e a **tga-1**, que estão no site. Atenção: as temporadas "1996/97", "1999/2000" e "2004/05" da
     asa-1 trocam de nome. É também o ASA1-006;
   - carregar a **kir-1** e a **tuv-1** quando entrarem;
   - **TGA1-004 (escudos de Tonga):** é do agente 1 (`baixar_escudos.py`); a coleta não mexe.
5. **Decisões:**
   - Do Guilherme (23/12): D-167, D-168 e D-175, pela recomendação.
   - Do agente:
     - os eliminados nos grupos de 2010 e 2019 da kir-1 entram sem números, porque os de cima só têm os números do
       mata-mata;
     - na tga-1 de 2023, os W.O. do Fasi mo e Afi ficam fora, como a RSSSF ("desistiu antes de jogar").
6. **Ainda não feito:**
   - **ASA1-004:** o formato da plataforma para a 2ª fase de 2023, com placares repetidos. Fica a RSSSF, como a revisão
     sugeriu.
   - **TGA1-004:** os escudos, que são do agente 1.
7. **Ids corrigidos (para a revisão reconferir):**
   - **completos:** ASA1-001, ASA1-002, ASA1-003, ASA1-004 (a nota), ASA1-005, TGA1-001, TGA1-002, TGA1-003, KIR1-002,
     KIR1-003, KIR1-004, KIR1-006, KIR1-007, KIR1-008, KIR1-010, TUV1-002 e TUV1-004;
   - **para o agente 1:** ASA1-006 e TGA1-004.
8. **Próxima:** a parte 5, as copas (tah-copa, ncl-copa, cok-copa, tga-copa, tuv-copa, fij-copa, sam-copa, asa-copa e
   sol-copa).

## Revisão de 23/12, parte 5 de 6: as copas — 24/12/2026

1. **O que foi feito:**
   - **cok-copa:**
     - **D-169 (COKC-003):** 1984 só com o campeão; o jogo 6-1 fica só na cok-1;
     - **COKC-001:** as semifinais de 2011 com o placar e os autores do Cook Islands News (4-0 e 1-5), não mais "bt"/"lt";
     - **COKC-004 a 007:** a final abandonada de 2016 em 17/12; as datas das semifinais e da final de 2013 e da final de
       2017; o autor da final de 2011 (Jonathon Rowe; a RSSSF dá Romeo Keu); a nota da final de 2024 (o jornal diz quarta,
       18/12; fica a data da RSSSF).
   - **tga-copa:**
     - **D-170 (TGAC-001):** nas oitavas de 2020, o Nukuhetulu passa nos pênaltis (4-5), com a nota;
     - **TGAC-003:** a final de 1988 em 06/08/1988.
   - **tah-copa:**
     - **TAHC-001:** o cabeçalho com intervalo ("Second Legs [Apr 9-11]") deixa o jogo sem data, com a nota. Isso vale para
       2005, e também para 2003 e 2006;
     - **TAHC-002:** a observação de 2000 explica a contradição da página;
     - **TAHC-003:** ASPT = AS PTT;
     - **TAHC-005:** as 6 datas da FTF, a organizadora, com a da RSSSF na observação;
     - **TAHC-006:** a fase de 8 confrontos antes das quartas passa a ser sempre "Oitavas de final" (56 jogos);
     - **TAHC-007:** os "?" saem dos autores.
   - **ncl-copa (e ncl-1, ncl-2):**
     - **D-171 (NCL2-001, NCLC-007):** um clube só, "AS Wetr", da Grande Terre (zona Sul). O "AS Wet" da PH Sud e da copa
       entra nele; o "ES Wetr" da liga de Lifou (2009) fica à parte;
     - **NCLC-002:** o Croix Bleue é de Ponérihouen (Nord);
     - **NCLC-003:** a final de 2010 em 14/08/2010 (Les Nouvelles Calédoniennes);
     - **NCLC-006:** "data: RSSSF newcal88" (e newcal85) na observação;
     - **NCLC-001:** 1991, "o vice aparece como AS Magenta Le Nickel".
   - **asa-copa:** **ASAC-001**, a final de 2014 em 29/11/2014; **ASAC-002**, a final de 2013 com o estádio e os autores
     (Samoa News).
   - **sol-copa:** **SOLC-001**, a nota dos gols fora nas quartas de 2012.
   - **tuv-copa:** **TUVC-001**, sai o artilheiro de 2020, que tem uma fonte só e que a própria página contradiz (D-75).
   - **documentar.py (COKC-009):** a ficha das copas não deixa mais linhas vazias e lê as regras de clubes da 1ª divisão.
2. **Commit:** "Coleta Oceania: revisão de 23/12, parte 5 (copas)".
3. **Teste de carga:** OK nas 9 (tah-copa, ncl-copa, cok-copa, tga-copa, tuv-copa, asa-copa, sol-copa, ncl-1, ncl-2).
   - O aviso de mata-mata ainda dá 12 casos na tah-copa e 3 na cok-copa. Todos estão explicados na observação da edição:
     a contradição da página em 2000 e 2001, as semifinais que faltam em 2006 e o melhor perdedor de 2018.
4. **Pedidos ao banco e ao painel (agente 1):**
   - recarregar a **ncl-1** (AS Wetr na zona Sul; Croix Bleue em Ponérihouen), que está no site, e as copas quando entrarem;
   - **TUVC-003 (campo neutro nas finais):** é dele.
5. **Decisões:**
   - Do Guilherme (23/12): D-169, D-170 e D-171, pela recomendação.
   - Do agente:
     - na tah-copa, a data da FTF vale sobre a da RSSSF (a revisão sugeriu);
     - a ficha das copas usa as regras da 1ª divisão do país.
6. **Ainda não feito:**
   - **TGAC-002:** a final de 2011 da copa de Tonga (o 4-3 pode ser dos pênaltis). O site da federação (tongafootball.to)
     continua fora do ar: erro de DNS em 24/12, como no dia da revisão. Fica a nota que já existe.
   - **FIJC-002:** as semifinais e a final da Copa de Fiji no mesmo dia. É o que a RSSSF escreve, e a revisão pediu para
     conferir na imprensa antes de mexer.
   - **COKC-007:** a final de 2024. Só uma fonte contra outra; fica a data da RSSSF, com a nota.
7. **Ids corrigidos (para a revisão reconferir):**
   - **completos:** COKC-001, 003, 004, 005, 006, 009; TGAC-001, 003; TAHC-001, 002, 003, 005, 006, 007; NCLC-001, 002, 003,
     006, 007; NCL2-001; ASAC-001, 002; SOLC-001; TUVC-001;
   - **só a nota:** COKC-007;
   - **abertos:** TGAC-002 (o site fora do ar) e FIJC-002 (pede imprensa);
   - **para o agente 1:** TUVC-003.
8. **Próxima:** a parte 6, as 2ªs divisões (tah-2, ncl-2, van-2, fij-2, asa-2, sam-2 e tga-2).

## Revisão de 23/12, parte 6 de 6: as 2ªs divisões — 24/12/2026

1. **O que foi feito:**
   - **tah-2:**
     - **TAH2-001 (alto):** todo promovido tem a situação "acesso", também os vices (18 linhas: os 17 da revisão e o AS
       PTT de 1971, já da lista de promovidos). A regra fica no código: sobe quem está na tah-1 do ano seguinte e não
       estava na deste, com as duas temporadas da tah-1 conhecidas;
     - **TAH2-002:** na tah-1 e na tah-copa, o "AS Pueu" de 2020/21 em diante é o AS Taravao AC renomeado ("AS Taravao AC
       were renamed AS Pueu", RSSSF tahiti2021; Wikipédias en e fr). O Pueu de 1969-1970 da tah-copa fica à parte.
   - **ncl-2:**
     - **NCL2-002:** sai o "AS Wet 2-0 Thio Sport [?]" de 20/10/2007, porque o Thio Sport jogava a 1ª divisão. A nota vai
       na edição;
     - **D-173 (NCL2-004):** o "ES Nengone" (PH Maré 2026) fica à parte do CS Nengone da copa;
     - **D-172 (NCL2-005):** o FC Thuahaïck continua separado do SC Thuahaïck, com a dúvida registrada;
     - **D-171 (NCL2-001):** foi feita na parte 5.
   - **van-2:**
     - **D-174 (VAN2-001):** o Seveners United rebaixado em 2012/13, com a nota;
     - **VAN2-002:** os 56 jogos de 2011/12 do ogol (edição 33111; `coleta/van-2/baixar_ogol.py`, em
       `data/coleta/van-2/ogol/`). Conferidos com a tabela da RSSSF: só o Spirit 08 4-0 Teouma Academy difere (a tabela
       conta 3-0), com a nota;
     - **VAN2-003:** 2022/23 com o Mauriki (27 pontos) em 7º e o Erakor Golden Star (26) em 8º, com a nota. A tabela
       publicada fica como a página (`explicacoes.REORDENA`).
   - **fij-2:**
     - **FIJ2-006:** os dois "awd" sem motivo na fonte dizem "placar da tabela oficial, motivo não publicado";
     - **FIJ2-010:** a data aproximada que põe o clube em dois jogos no mesmo dia fica vazia (2023, Nadogo x Taveuni);
     - **FIJ2-003:** a observação de 2018 conta o triangular de acesso (Fiji Village e FBC).
   - **asa-2:**
     - **ASA2-003:** o "Vaitogi United lt Green Bay" de 21/10/2015 é provável W.O. ("wo", com a nota);
     - **ASA2-004:** uma regra só para a asa-2 e a sam-2. O clube excluído com todos os resultados anulados fica fora da
       classificação, como o Tafuna Jets de 2015 e os da sam-2 de 2021. O excluído com os jogos valendo fica no fim, com a
       nota, como o Vaitogi United.
   - **sam-2:** **SAM2-005**, nota nos 17 jogos de 2010/11 em que a RSSSF põe o mesmo clube em dois jogos no mesmo dia.
   - **tga-2:** **TGA2-002**, as cidades do Longolongo (Nuku'alofa) e do Fua'amotu.
2. **Commit:** "Coleta Oceania: revisão de 23/12, parte 6 (2ªs divisões)".
3. **Teste de carga:** OK nas 9 (tah-1, tah-copa, tah-2, ncl-2, van-2, fij-2, asa-2, sam-2, tga-2).
4. **Pedidos ao banco e ao painel (agente 1):**
   - recarregar a **tah-1**, que está no site (o AS Pueu de 2020 em diante passa a ser o AS Taravao AC);
   - carregar as 2ªs divisões quando entrarem;
   - calcular o `tem_acesso` por edição. Isso fica com ele (TAH2-001, parte do painel): com a marca em todos os promovidos,
     a aba "Subiram" já sai certa.
5. **Decisões:**
   - Do Guilherme (23/12): D-172, D-173 e D-174, pela recomendação.
   - Do agente:
     - a regra do excluído com os resultados anulados, a mesma nas duas ligas;
     - na van-2 de 2022/23, a classificação pela ordem dos pontos, com a tabela publicada como a página;
     - o FIJ2-004 fica como a revisão sugeriu: sem mudança.
6. **Ainda não feito:**
   - **FIJ2-011:** os artilheiros de 2026. Só tenho a plataforma; a lista da Wikipédia de 2026 não está baixada, e o
     artilheiro pede duas fontes (D-75).
   - **VAN2-004:** o 0-1 do ogol no jogo de 2018/19. O ogol põe o jogo em 30/03/2019, e a RSSSF em 09/02/2019: pode ser o
     outro jogo entre os dois. Fica a vitória sem placar.
7. **Ids corrigidos (para a revisão reconferir):**
   - **completos:** TAH2-001, TAH2-002, NCL2-002, NCL2-004, NCL2-005 (como a D-172 manda: separado), VAN2-001, VAN2-002,
     VAN2-003, FIJ2-003, FIJ2-006, FIJ2-010, ASA2-003, ASA2-004, SAM2-005 e TGA2-002;
   - **sem mudança, como a revisão sugeriu:** FIJ2-004;
   - **abertos:** FIJ2-011 e VAN2-004 (o placar do ogol).
8. **Próxima:** as 6 partes do parecer estão feitas. Falta a revisão reconferir os ids das partes 1 a 6, que estão nos
   recados acima, e o agente 1 recarregar o banco.

## Revisão de 24/12: KIR1-001 — 24/12/2026

1. **O que foi feito:** **KIR1-001 (alto, kir-1, 2017).** A disputa do 3º contava como semifinal, e o desempate era pelo
   saldo. Agora o vencedor da disputa do 3º (também por W.O.) fica em 3º antes dos pontos, pela D-02
   (`coleta/kir-1/importar.py`, na ordem da classificação). 2017 passa a Abemama 3º e Butaritari 4º.
2. **Commit:** "Coleta Oceania: KIR1-001 (kir-1, o 3º de 2017)".
3. **Teste de carga:** OK nos dois (`coleta/comum-oceania/testar_carga.py` e `coleta/comum/testar_carga.py`), com o banco
   de teste apagado no fim. 17 edições, 433 jogos.
4. **Pedidos ao banco e ao painel (agente 1):** a kir-1 pode ir para o site junto com as outras, depois da reconferência.
5. **Decisões:** nenhuma nova (D-02).
6. **Ainda não feito:** o resto do parecer de 24/12 (médio e baixo) fica para quando o Guilherme mandar.
7. **Ids corrigidos (para a revisão reconferir):** KIR1-001. Conferido com o pacote anterior: só a linha de 2017 mudou na
   `classificacao_final.csv`; 2006, 2023 e 2025 ficaram iguais.
8. **Próxima:** a revisão reconfere o KIR1-001.

## Revisão de 24/12, parte 1 de 4: código comum nas 1ªs divisões — 24/12/2026

1. **O que foi feito:**
   - **RC5-167 (datas):**
     - o intervalo ("[May 13-17]", "Round 1 (Nov 1-2)", "[Sep 8-10?]") fica com o 1º dia e a nota "data aproximada (RSSSF:
       de 13 a 17/05)". É uma regra só para todas as competições, também a tah-copa, que antes ficava sem data;
     - "[early May]" e "[End of Nov]" ficam sem data, com a nota, e o texto não vai mais para os autores;
     - "[Jun 25; postponed from Mar 25-26]" fica em 25/06 (o intervalo do adiamento não conta);
     - na fij-2, os jogos abandonados guardam a nota da data (Rewa x Rakiraki de 1999).
   - **RC5-140:** "~90" é minuto aproximado. O "~" saiu do nome dos 7 autores (tah-1, fij-1, nzl-1, png-1, sol-1), e 9 gols da
     fij-1 de 2008 que não eram lidos entraram.
   - **RC5-139 (os 8 que faltavam):**
     - as notas em duas colunas ao lado dos autores voltam para o jogo (fij-1 2008 e 2009, ncl-1 2011 Mont-Dore x Magenta,
       agora com "placar em campo 2-4"; de quebra, o Nadi x Suva de 2008);
     - a 2ª linha de nota entre colchetes vai para a observação (fij-1 2008, Labasa x Rewa e Navua x Nasinu, com os autores
       no gols.csv);
     - o "[?] 4-2 Manu Ura" da tah-1 2004/05 sai dos autores do Tefana x Dragon e fica como nota na edição;
     - a nota "[*] Game replayed..." da nzl-1 2000 vai para o Napier City x Dunedin Tech;
     - a fij-1 2001 Nasinu x Lautoka tem a nota inteira e a da data depois.
   - **RC5-168:** png-1 2013, os dois jogos dizem "data do ogol (a da rodada 8 no ogol); a RSSSF não tem a data".
2. **Commit:** "Coleta Oceania: revisão de 24/12, parte 1 (código comum nas 1ªs divisões)".
3. **Teste de carga:** OK nos dois testes, nas 10 que mudaram (nzl-1, fij-1, fij-2, cok-1, tah-1, tah-copa, ncl-1, sol-1,
   png-1, tga-copa). As outras 21 saíram iguais.
4. **Pedidos ao banco e ao painel (agente 1):** recarregar a tah-1 (o "~" do RC5-140 está no ar), a fij-1, a nzl-1, a ncl-1,
   a png-1 e a sol-1, que estão no site.
5. **Decisões:**
   - Do agente: no intervalo, entre as duas opções da revisão, o 1º dia com "data aproximada". Deixar sem data apagaria a data
     de cerca de 160 jogos das ligas que estão no site, quase todos de rodadas de fim de semana ("Nov 1-2").
6. **Ainda não feito:** as partes 2 (nzl-copa), 3 (nzl-2, tga-1, kir-1, fij-2, van-2) e 4 (copas).
7. **Ids corrigidos (para a revisão reconferir):** RC5-139, RC5-140, RC5-167 e RC5-168. A observação repetida do TGAC-001
   (tga-copa 2020) também sai, porque o pacote anterior era de antes do último ajuste.
8. **Próxima:** parte 2, a nzl-copa (RC5-166, NZLC-017, NZLC-003, NZLC-006, NZLC-014, NZLC-015, NZLC-016, RC5-164,
   RC5-165).

## Revisão de 24/12, parte 2 de 4: nzl-copa — 24/12/2026

1. **O que foi feito:**
   - **RC5-166 e NZLC-017 (o grupo regional):** o leitor segue o formato da página. Quando a região vem logo depois do
     título da rodada (1979 a 1989, 1996, 2000, 2002), a rodada seguinte é nacional. Quando as rodadas vêm dentro da região
     (1965 a 1981), tudo é regional até "Competition Proper". Também lê "Quaterfinals" (1989), "1st Round" e "Qualifying
     Round" (2000). Quartas, semifinais e final ficam sem grupo, também em 2002, quando a RSSSF as lista por região.
     Resultado: 3.446 jogos com grupo (eram 2.764). Contra o pacote da 1ª revisão (80eeaa61), só perdem o grupo os herdados
     errados (as quartas de 1989 a 2002, a 4ª fase de 1979 e 1980, a 3ª fase de 2000 com o Albany como "Southern"), e ganham
     as semifinais e finais regionais de 1965 a 1971.
   - **NZLC-003:** "Drury wbd Malthouse Greenhithe City" casa com o jogo (2000-0028, W.O. a favor do Drury United).
   - **NZLC-006, os "prováveis":** juntados Maycenvale = Maycenvale United, South End United = Southend United, Selwyn =
     Selwyn United e Fury = AFC Fury. Os dois nomes não coexistem como clubes diferentes e jogam com os mesmos vizinhos. O
     Kawerau fica à parte do Kawerau Town: o de 2015 é o "Kawerau SC" / "Kawerau Sports Club", e o de 1964 é só da
     Wikipédia.
   - **NZLC-014:** sem a data da Wikipédia, vale a da RSSSF, com a nota "data da RSSSF". São 1.258 jogos a mais com data,
     quase todos de 1998 a 2009 e 2015; a final de 2015 fica em 20/09. Sai a data da RSSSF que põe um clube numa fase antes
     da anterior, com a nota: os 16 jogos de "[Jul 1]" de 2015 (depois da 3ª rodada, de 27/06), 7 de 2003 e 2 de 2004.
   - **NZLC-015:** a linha com cartão e sem {{goal}} nunca é autor, também no lado sem gol (2023: de 401 para 516 gols com
     autor). O autor do lado que não marcou passa para o outro lado se a conta fecha lá (1986, o Ferris do Mount Maunganui,
     como a RSSSF) ou sai, com a nota (2007 Wrathall e mais 6).
   - **RC5-164:** 2005, Royal Navy x Three Kings United na 2ª fase.
   - **RC5-165:** 1965, Wanganui United 1-0 Western Suburbs (Wanganui); 1968, Lower Hutt City 2-1 Northern (Wellington).
2. **Commit:** "Coleta Oceania: revisão de 24/12, parte 2 (nzl-copa)".
3. **Teste de carga:** OK nos dois testes (98 edições, 8.361 jogos); avisos de mata-mata de 47 para 44.
4. **Pedidos ao banco e ao painel (agente 1):** recarregar a nzl-copa.
5. **Decisões:**
   - Do agente:
     - juntar os 4 pares "prováveis" e deixar o Kawerau à parte, como acima;
     - usar a data da RSSSF quando falta a da Wikipédia, conferida por clube.
   - Do Guilherme (25/12): o **NZLC-016** fica como está, "wo". O vencedor fica certo, sem placar inventado, e o placar
     de campo e o motivo ficam na observação. Pelo plano, "awd" sem gols é "derrota para os dois", e nesses jogos há um
     vencedor sem placar oficial.
6. **Ainda não feito:**
   - **NZLC-005** (pede o Papers Past) e **NZL1-004** (sem fonte) ficam abertos.
7. **Ids corrigidos (para a revisão reconferir):** RC5-166, NZLC-017, NZLC-003, NZLC-006, NZLC-014, NZLC-015, RC5-164 e
   RC5-165; o NZLC-016 fica sem mudança, por decisão do Guilherme.
8. **Próxima:** parte 3, as outras ligas (NZL2-005, RC5-169, KIR1-010, FIJ2-011 e VAN2-004).

## Revisão de 24/12, parte 3 de 4: as outras ligas — 25/12/2026

1. **O que foi feito:**
   - **NZL2-005 (nzl-2):**
     - os autores dos playoffs de 2000 a 2002 vão para o gols.csv quando a conta de cada lado fecha com o placar, com o
       leitor da nzl-1: 13 jogos e 51 gols, inclusive o Metro 3-2 Caversham de 03/09/2000, com as duas linhas;
     - 3 jogos ficam só no texto: "A Church x2", "Gary Minshull 2" (número de gols) e um "unknown";
     - os detalhes: o formato do playoff conta o último da liga nacional (4 clubes, de 1971 a 1975 e em 2002), e nas tabelas
       de 2008 e 2017 a correção diz "os jogos dão", porque a RSSSF não tem essas tabelas.
   - **RC5-169 (tga-1 2023):** a observação fala dos 36 jogos da plataforma (o Navutoka com 9 dos 14) e dos W.O. do Fasi moe
     Afi que ficam fora, menos o 3-0 do Lotoha'apai. As fontes ficam "RSSSF + TFA (plataforma Comet)", e o mesmo na asa-1
     de 2025 ("RSSSF + FFAS (plataforma Comet)").
   - **KIR1-010:** a nota da final de 2013 ("result inferred from footage") vai para a observação: "placar tirado do vídeo
     do jogo". De quebra, o "[played later, inferred]" da fij-1 de 2004 sai do gols_texto.
   - **FIJ2-011:** artilheiros com as duas fontes (a lista das zonas da plataforma, sem os playoffs, e a Wikipédia, agora
     em `data/coleta/fij-2/wikipedia/`):
     - 2024: Malakai Tiwa (Tavua), 8;
     - 2026: Henry Rabuka (Dreketi), Lisala Bonatoba (Seaqaqa), Ratu Dau (Tavua) e Sahil Naresh (Lami), 6 cada (grafia da
       plataforma; a Wikipédia escreve "Ranesh");
     - 2020 fica fora, porque a Wikipédia não tem a lista final.
   - **VAN2-004:** o Tupuji Imere 0-1 ABM Galaxy da rodada 14 de 2018/19 ganha o placar e a data do ogol (30/03/2019, jogo
     6893651). O calendário da edição fica em `data/coleta/van-2/ogol/2018-19.json`.
2. **Commit:** "Coleta Oceania: revisão de 24/12, parte 3 (outras ligas)".
3. **Teste de carga:** OK nos dois testes, nas 7 que mudaram (nzl-2, tga-1, asa-1, kir-1, fij-1, fij-2, van-2).
4. **Pedidos ao banco e ao painel (agente 1):** recarregar a tga-1, a asa-1, a kir-1, a fij-1 e a van-2, que estão no site;
   as outras quando entrarem.
5. **Decisões:**
   - Do agente:
     - no gols.csv da nzl-2, só os jogos em que a conta fecha;
     - nos artilheiros, a grafia da plataforma (a da federação).
6. **Ainda não feito:** nada desta parte.
7. **Ids corrigidos (para a revisão reconferir):** NZL2-005, RC5-169, KIR1-010, FIJ2-011 e VAN2-004.
8. **Próxima:** parte 4, as copas (TGAC-002, NCLC-004, RC5-162 e RC5-163).

## Revisão de 24/12, parte 4 de 4: as copas — 25/12/2026

1. **O que foi feito:**
   - **TGAC-002 (tga-copa):** a final de 2011 fica Marist 2-2 Lotoha'apai United depois da prorrogação, com 2-1 nos pênaltis
     para o Marist. A fonte é a notícia da federação (archives-285, 18/07/2011): 2-1 no intervalo, o empate do Lafaele
     Moala, "the dead lock could not be broken even after extra time", "an additional 2 goals to Marist from the penalty
     shoot out... Final score 4-3". As cópias do Wayback (archives-285 e archives-395) ficam em `data/coleta/tga-copa/tfa/`,
     e as fontes da edição ficam "RSSSF + federação".
   - **NCLC-004 (ncl-copa):** o 18º jogo, 2003/04 US Gélima x AS Poum, passa de "awd" para "vit_m" (vitória sem placar
     conhecido), com a nota.
   - **RC5-162 (cok-copa):** a edição só com a final vai para a regra comum (`rsssf_oce.classificacao_minima`): em 2007, a
     final sem placar fica com os gols em branco (eram 0 e 0). Em 1999, 2002, 2003 e 2009 os números são os mesmos; só muda
     o texto da origem ("calculada (só a final)").
   - **RC5-163:** o relatório e a ficha da tuv-copa dizem "vitória sem placar conhecido (`vit_m`/`vit_v`)" nas finais de 2020
     e 2023, e que não há artilheiros de 2020 (D-75); a ficha da tah-copa diz ASPT = AS PTT.
   - **TGAC-001:** a observação repetida já tinha saído na parte 1.
2. **Commit:** "Coleta Oceania: revisão de 24/12, parte 4 (copas)".
3. **Teste de carga:** OK nos dois testes, nas 5 (tga-copa, ncl-copa, cok-copa, tuv-copa, tah-copa).
4. **Pedidos ao banco e ao painel (agente 1):** recarregar a tga-copa, a ncl-copa e a cok-copa.
5. **Decisões:**
   - Do agente: na cok-copa, a mesma regra das outras copas para a edição só com a final.
6. **Ainda não feito:** do parecer de 24/12, só o que não tem fonte: NZL1-004, NZLC-005 (pede o Papers Past), FIJC-002 (pede a
   imprensa de Fiji) e NZL2-009 (nada liga o Papanui Working Mens Club ao Parklands).
7. **Ids corrigidos (para a revisão reconferir):** TGAC-002, NCLC-004, RC5-162 e RC5-163.
8. **Próxima:** as 4 partes do resto do parecer de 24/12 estão feitas. Falta a revisão reconferir (os ids estão nos 4
   recados "Revisão de 24/12, parte N") e o agente 1 recarregar.

## Revisão de 25/12: D-228 e os consertos — 25/12/2026

1. **O que foi feito:**
   - **RC5-167 e RC5-210 (D-228 do Guilherme):** o jogo debaixo de um intervalo de datas fica sem data, com a nota "data
     entre X e Y/MM (a página dá só o intervalo)", em todas as competições da Oceania (`rsssf_oce.intervalo`). Valem
     "[Nov 1-2]", "[Sep 8-10?]", "[May 7/8]" e "[Apr 25,26]", na linha de data, no título da rodada ("Round 1 (Nov 1-2)") e
     no título da fase ("Quarter-finals [Jul 18/19]"). A tah-copa também segue a regra. O "[early May]" continua sem data.
     Jogos com a nota, por competição: nzl-copa 436, fij-1 260, nzl-1 172, tah-1 90, nzl-2 42, ncl-1 34, ncl-2 24, tah-copa
     16, tah-2 5, cok-1 3, tga-1 2, fij-2 2. Ajustes:
     - nzl-1: o leitor não pega mais o 1º dia do intervalo das linhas de cima;
     - nzl-2: os jogos das ligas regionais de 2000-2002 guardam a rodada da RSSSF, sem a data;
     - cok-1 2009: vale a data do ogol, com a nota "data do ogol (a RSSSF dá só o intervalo, entre 4 e 7/11)";
     - ncl-2, tah-2, fij-2, tga-1 e asa-1 separam a nota do intervalo da nota da página.
   - **RC5-209 (nzl-copa):** o título com intervalo ou barra ("Round Two [May 16-23]") não deixa mais os jogos de baixo com
     a data da rodada de cima. Clubes com dois jogos no mesmo dia: de 62 para 0.
   - **RC5-211 (nzl-copa):** sai o 2004-0102 "Whangarei 1-5 Kerikeri" (RSSSF nz04, linha 1384), que repetia o 2004-0069
     Marist Whangarei 1-5 Kerikeri.
   - **NZLC-017 (nzl-copa):** o 1971-0056 Invercargill United 3-1 Caversham fica sem grupo: o título "[*] Additional
     play-off:" fecha a região de Wellington.
   - **RC5-212 (van-2 2018/19):** pelo ogol, o Tupuji Imere 4-1 Ifira é de 23/03/2019 (jogo 6893650) e o Ifira 0-0 ABM
     Galaxy é de 16/03 (jogo 6893645). A RSSSF dava os dois uma semana depois, no dia em que os clubes jogavam o jogo
     seguinte. A conferência explica a diferença de 1 gol da tabela (o 0-1 do ogol da rodada 14). Clubes com dois jogos no
     dia: de 1 para 0.
   - **fij-1 2008 Navua 5-0 Nasinu:** o leitor de autores lê o número de gols entre parênteses ("Esala Ali (2)"). Os 5 gols
     vão para o gols.csv, e mais 73 de outros jogos da fij-1 (2004, 2007, 2008...), 78 no total.
2. **Commit:** "Coleta Oceania: revisão de 25/12 (D-228 e consertos)".
3. **Teste de carga:** OK nos dois testes, nas 13 que mudaram (nzl-1, nzl-2, nzl-copa, tga-1, fij-1, fij-2, cok-1, tah-1,
   tah-2, tah-copa, ncl-1, ncl-2, van-2).
4. **Pedidos ao banco e ao painel (agente 1):** recarregar as que estão no site e mudaram desde 24/12: tah-1, fij-1, nzl-1,
   ncl-1, png-1, sol-1, tga-1, asa-1, kir-1, van-2, cok-1, e as copas (nzl-copa, tah-copa, tga-copa, ncl-copa, cok-copa).
5. **Decisões:**
   - Do Guilherme (25/12): D-228 (intervalo sem data) e D-229 (NZLC-016 fica "wo").
   - Do agente: quando o ogol dá o dia do jogo que a RSSSF põe num intervalo, vale o ogol, com a nota (cok-1 2009).
6. **Ainda não feito:** NZL1-004 (sem fonte), NZLC-005 (pede o Papers Past), FIJC-002 (pede a imprensa de Fiji) e NZL2-009
   (nada liga o Papanui Working Mens Club ao Parklands).
7. **Ids corrigidos (para a revisão reconferir):** RC5-167, RC5-210, RC5-209, RC5-211, NZLC-017, RC5-212 e o fij-1 2008
   Navua 5-0 Nasinu.
8. **Próxima:** a revisão reconfere. A fase 4 só com o aviso do Guilherme.

## Ajustes de 25/12: autores da FTF e artilheiros da nzl-1 — 25/12/2026

Ajustes liberados pelo Guilherme em 25/12 ("pode fazer esses ajustes"), pelo aviso da revisão de 25/12 (só o que tem prova
e fecha com a fonte; nada muda campeão, vice ou títulos).

1. **O que foi feito:**
   - **Autores dos gols do Taiti pela FTF.** Código novo `coleta/comum-oceania/ftf_jogos.py`. A página de cada jogo da FTF
     (tps.ftf.pf/games/<id>/, aberta) traz na cronologia cada gol com o minuto, o placar depois do gol e o autor ("marque
     contre son camp" = gol contra, que fica com o time que ganhou o gol). O lado sai da mudança do placar; se a
     cronologia não fecha com o placar final, o jogo fica sem os autores. O jogo do pacote casa com o da FTF pelo par de
     clubes, o placar e a temporada (mando e data desempatam). Em todos os jogos casados, a soma dos autores de cada lado
     é igual ao placar.
     - tah-copa: +967 gols com autor, 186 jogos, de 2016/17 a 2025.
     - tah-1: +4.316 gols com autor, 835 jogos, de 2015/16 a 2024/25 (`coleta/tah-1/baixar_ftf.py` novo, com os 10
       calendários da Ligue 1). Só onde a RSSSF não dá os autores.
     - tah-2: +4.442 gols com autor, 860 jogos, de 2015/16 a 2025/26 (o jogo vem da FTF; casa pelo número do jogo).
   - **Artilheiro da nzl-1 de 2000:** Commins Menapi (Nelson Suburbs), 15 gols. Duas fontes (RSSSF nz00 e Wikipédia em
     inglês) e a soma dos autores da fase de liga do pacote dão o mesmo (D-75).
2. **Commit:** "Coleta Oceania: ajustes de 25/12 (autores da FTF e artilheiro da nzl-1)".
3. **Teste de carga:** OK nos dois testes, nas 4 que mudaram (tah-1, tah-2, tah-copa, nzl-1).
4. **Pedidos ao banco e ao painel (agente 1):** recarregar tah-1, tah-2, tah-copa e nzl-1 (gols.csv; partidas.csv só no
   fonte_id, com "|ftf:<id>"; nzl-1 só artilheiros.csv).
5. **Decisões do agente:** o gol contra fica com o time que ganhou o gol, com o nome de quem o fez (como nos outros
   pacotes); a cronologia que não fecha com o placar não entra (nada de autores pela metade).
6. **Ainda não feito (com o motivo):**
   - tah-1 2015/16: só 27 das 84 páginas de jogo abriram (as outras dão erro 500 no site da FTF).
   - tah-1 2022/23 e 2023/24: a FTF só tem a 1ª fase (66 jogos); 2025/26: o calendário da Ligue 1 não foi achado.
   - Jogos em que a cronologia da FTF não fecha com o placar: ficam sem autores.
   - Artilheiros da nzl-1: 1996/97 (motivo corrigido em 29/12, RC5-252: a lista da RSSSF e a soma dos autores dão
     T Stevens 14, mas as duas são da RSSSF e não há Wikipédia da temporada), 2001 (a RSSSF não tem a lista da liga nacional) e 2011/12 em diante (só a Wikipédia; a D-75 pede
     duas fontes).
7. **Ligas prontas para a 1ª revisão:** nenhuma nova (as 31 da Oceania já tiveram a 1ª revisão). Para reconferir: os
   autores da FTF nas três do Taiti e o artilheiro de 2000 da nzl-1.
8. **Próxima:** a revisão reconfere. A fase 4 só com o aviso do Guilherme.

## Revisão de 26/12, parte 1: autores da FTF e artilheiros da nzl-1 — 29/12/2026

Ordem do Guilherme (29/12): corrigir os achados com fonte (RC5-209, 210, 224 a 226, 245 a 253), em duas partes. Esta é a
parte 1 (RC5-245 a 253).

1. **O que foi feito:**
   - **RC5-245 (tah-1 2024/25):** o Manu-Ura 0-8 Mira de 21/09 fica sem autores (a página 17478 não fecha) e o Mira 8-0
     Manu-Ura de 21/12 fica com os 8 da página 17524. O `casar()` agora casa contra todos os jogos da FTF (também os de
     cronologia que não fecha, que depois ficam sem os gols) e o de mando trocado só com a data a até 3 dias.
   - **RC5-246 (tah-1, tah-2):** placar "-1" ou gol que não dá para ler = cronologia que não fecha. Saem os 5 jogos da
     revisão e mais 2 com o mesmo defeito (tah-1 2018/19 Arue 0-1 Dragon, página 8002; 2021/22 Temanava 0-3 Dragon,
     12142). Nova 2ª conferência: o resumo dos autores de cada time no topo da página; os 10.477 gols que ficam batem
     com ele (inclusive os 181 gols contra, no time que ganhou o gol); sai o tah-2 2019/20 Tefana B 3-1 Papara (10342).
   - **RC5-247 (tah-1):** na temporada que começa em outubro ou novembro, julho vai para o 2º ano: 2020/21 os 3 jogos da
     rodada 10 em 02-03/07/2021; 2021/22 os 12 das rodadas 21 e 22 em 08-16/07/2022.
   - **RC5-248:** o acréscimo da FTF ("90'+4'") vai para o gols.csv: tah-1 78, tah-2 21, tah-copa 17; acima de 20
     ("56'+93'", "45'+45'") fica só o minuto.
   - **RC5-249:** sem o "(j)", hífen junto ("Tze-Yu"), maiúscula depois do hífen ("Jean-Yves"); na tah-1 o nome da FTF
     igual a um da RSSSF sem acento e sem hífen fica com a grafia da RSSSF (29 gols: "Stéphane Gélima", "Jean-Claude
     Chang Koei Chang").
   - **RC5-250 (tah-1):** "AS OLYMPIC DE MAHINA", "U17" e "TAHITI U19" no tradutor: +93 jogos com autores.
   - **RC5-251:** o jogo casado segue a FTF (a organizadora) no mando e na data, com os da RSSSF na observação ("mando
     da FTF (página do jogo); a RSSSF dá X x Y", "data da FTF (a RSSSF dá dd/mm/aaaa)"): tah-1 7 mandos e 11 datas (1 a
     3 dias), tah-copa 2 mandos (2020 Mahitoa x Central Sport e Pirae x Tiare Tahiti). Nada muda placar ou pontos.
   - **RC5-252 (nzl-1):** o motivo certo no código, no relatório e neste arquivo: 1996/97 a lista da RSSSF tem o S Mack;
     a lista e a soma dos autores dão T Stevens (North Shore United) 14, mas as duas são da RSSSF e não há Wikipédia da
     temporada (falta a 2ª fonte da D-75). 2026: a tabela da Wikipédia copia a do Ultimate NZ Soccer, que ela cita
     (Garbhan Coughlan 12), mas a caixa da mesma página dá 10 e o pacote não tem os autores da fase nacional: fica fora.
   - **RC5-253:** os números de 25/12 corrigidos (tah-1 +4.316, tah-2 +4.442).
   - Números de agora: gols da FTF na tah-1 4.884 (927 jogos), tah-2 4.411 (855), tah-copa 967 (186). Em todos, a soma
     dos autores de cada lado = o placar.
2. **Commit:** "Coleta Oceania: revisão de 26/12, parte 1 (autores da FTF e artilheiros da nzl-1)".
3. **Teste de carga:** OK nos dois testes, nas 4 (tah-1, tah-2, tah-copa, nzl-1); os 12 avisos de mata-mata da tah-copa
   são os de antes.
4. **Pedidos ao banco e ao painel (agente 1):** recarregar tah-1, tah-2 e tah-copa (gols.csv e partidas.csv); a nzl-1 não
   mudou no pacote (só o texto).
5. **Decisões do agente:** o jogo casado com a FTF segue a FTF no mando e na data (é a organizadora; a RSSSF fica na
   observação); a cronologia que o resumo da página contradiz não entra.
6. **Ainda não feito:** 2026 da nzl-1 (a Wikipédia se contradiz) e 1996/97 (falta a 2ª fonte). A parte 2 (datas da D-228:
   RC5-209, 210, 224, 225, 226) vem a seguir.
7. **Ids corrigidos (para a revisão reconferir):** RC5-245, 246, 247, 248, 249, 250, 251, 252 (motivo), 253.
8. **Próxima:** parte 2 (datas).

## Revisão de 26/12, parte 2: as datas da D-228 — 29/12/2026

Ordem do Guilherme (29/12), parte 2 (RC5-209, 210, 224, 225, 226). Regra: intervalo de datas = sem data, com "data entre
... (a página dá só o intervalo)" (D-228).

1. **O que foi feito:**
   - **Leitor comum (`rsssf_oce.py`):** o intervalo de 3 dias ou mais ("Jul 6/7/8": do 1º ao último) e o que atravessa o
     mês ("Jun 28-Jul 5", "Jan 31- Feb 1", "Sep 30, Oct 1", "Jun 30/Jul 1" -> "data entre 28/06 e 05/07"); a linha
     com esses não vale mais como data; "Round 7? [Mar 25, 26]" (o "?" da rodada).
   - **RC5-209 (nzl-copa 2009):** os 8 jogos da 5ª fase com "data entre 28/06 e 05/07" (antes a nota da 4ª fase).
   - **RC5-210:** nzl-copa 2007 5ª fase, 8 jogos sem data com "data entre 30/06 e 01/07"; e 32 jogos de 2008 (2ª fase,
     "[May 31-Jun 2]") que já estavam sem data ganham a nota. Ligas, 62 jogos sem o 1º dia e com a nota: nzl-1 1997/98
     10, tah-1 2002/03 4, ncl-1 2000 4, tga-1 2003 10 e 2019 1, fij-1 2000 4 ("Round 7?"), cok-1 8, sam-1 14, sol-1 2016 3,
     png-1 2009/10 2. A vírgula: o re.sub da data com estádio nos ler.py de asa-1, cok-1, png-1, sam-1, sol-1, tga-1,
     van-1 e van-2 não apaga mais o 2º dia ("[Nov 18,19]" ficava "[Nov 18]"). O ogol: nova regra comum `data_ogol()` nos
     9 importadores das ligas: com o intervalo da RSSSF, a data do ogol só vale dentro dele, com a nota "data do ogol (a
     RSSSF dá só o intervalo, entre ...)" (cok-1 2018, 3 jogos, como o 2009); fora dele o jogo fica sem data e a nota diz
     a do ogol (sol-1 2019/20 Solomon Warriors x FC Guadalcanal e Henderson Eels x Laugu United: RSSSF "[Nov 2,3]", ogol
     16/10/2019).
   - **RC5-224 (nzl-copa):** o intervalo da Wikipédia ("23/24 June", "16–17 August", "11/12 May 2013") deixa o jogo sem
     data, com a nota (162 jogos: 2008 1, 2012 16, 2013 77, 2014 68), menos quando a RSSSF dá o dia (2008-0129 East
     Coast Bays x Nelson Suburbs 16/08; 2014 quartas). Com os dois intervalos (Wikipédia "13/14 June", RSSSF "[Jun
     14-29]"), fica só o da Wikipédia. O 2013-0021 University of Canterbury x FC Twenty 11 (correção NZLC-016) com a nota.
   - **RC5-225 (nzl-2):** o 2001-0219 Western Suburbs 7-2 Tawa volta com a rodada 14, a referência rsssf:nz01:1428 e
     "rodada da RSSSF; data entre 6 e 8/07".
   - **RC5-226 (copas):** a nota do intervalo nos jogos que já estavam sem data: ncl-copa 37 (1999, 2002/03, 2004/05),
     fij-copa 25 (2001 "[May 24-28]"), tah-copa 13 (2003 "[Feb 15,16]", 2004 "Quarterfinals [Mar 20,21]").
   - Clubes com dois jogos no mesmo dia na nzl-copa: 0.
2. **Commit:** "Coleta Oceania: revisão de 26/12, parte 2 (datas da D-228)".
3. **Teste de carga:** OK nos dois testes, nas 14 que mudaram (nzl-1, nzl-2, nzl-copa, tga-1, fij-1, fij-copa, cok-1,
   tah-1, tah-copa, ncl-1, ncl-copa, sam-1, sol-1, png-1); os avisos de mata-mata são os de antes.
4. **Pedidos ao banco e ao painel (agente 1):** recarregar as 14 (só partidas.csv; na nzl-copa também gols.csv, porque
   2 jogos de 2008 trocaram de id com a data nova). Todas estão no site.
5. **Decisões do agente:** a data do ogol fora do intervalo da RSSSF não entra (fica na nota); com os dois intervalos na
   nzl-copa, vale o da Wikipédia, que é o do jogo (a RSSSF dá o da rodada).
6. **Ainda não feito:** nada dos 5 ids. Seguem sem fonte nova: NZL1-004, NZLC-005, FIJC-002, NZL2-009.
7. **Ids corrigidos (para a revisão reconferir):** RC5-209, RC5-210, RC5-224, RC5-225, RC5-226.
8. **Próxima:** a revisão reconfere as partes 1 e 2. A fase 4 só com o aviso do Guilherme.

## Parecer de 29/12: RC5-252 e RC5-383 a 387 — 29/12/2026

Ordem do Guilherme (29/12): o parecer da revisão sobre as partes 1 (22231585) e 2 (16520fc9) da revisão de 26/12.

1. **O que foi feito:**
   - **RC5-252 (nzl-1 1996/97):** o motivo de 29/12 estava errado: a Wikipédia tem a página ("1996–97 National Summer
     Soccer League"; o título que o `baixar_wikipedia.py` não tentava). Cópia em `data/coleta/nzl-1/wikipedia/1996-97.wiki`.
     A lista dela, a da RSSSF (nz97) e a soma dos autores da fase de liga dão Tim Stevens, North Shore United, 14: entra
     no artilheiros.csv (D-75), como 2000. A página também confirma o campeão (Waitakere City) na conferência.
   - **RC5-383 (tah-2):** a ficha desativada da FTF ("Ne Pas Utilisé", "Teiki Ne Pas Utilisé", "Paul Ne Pas Utilisé")
     não é nome: os 4 gols (páginas 3953, 3976, 3990, 3994) ficam sem autor (jogador vazio, como nas outras ligas).
   - **RC5-384 (tah-1, tah-2, tah-copa):** a unificação roda nas três, com a mesma referência: os nomes da RSSSF dos três
     pacotes, comparados sem acento, hífen e espaço; com duas grafias na RSSSF, a mais usada. Mudaram: "Jean-Claude Chang
     Koei Chang" (tah-2 12 gols, tah-copa 3), "Maire Nui Teata" (tah-2, 7 da FTF), "Jean-Claude Paraue" (tah-1 4,
     tah-copa 1; a RSSSF tem "Jean-Claude Paraue", AS Vénus 2008/09, o mesmo clube dos gols da FTF de 2016 a 2023) e
     "Hiashi Kaké" (tah-1, 1 gol que a RSSSF escreve "Kake"; nos outros 2, "Kaké").
   - **RC5-385 (o "or"):** o leitor comum (`rsssf_oce.intervalo()`) lê o "or" como intervalo (D-228), e saiu o ramo que
     dava "data: X ou Y (RSSSF)". nzl-1 2005-06-0089 fica sem data, com "data entre 15 e 16/04"; tah-1 1971-0053 (replay)
     sem data, com "data entre 3 e 4/07" (saiu a correção à mão de 03/12, que dava 03/07); tah-copa 2003-0021, tah-1
     2003-04-0028 e van-2 2017/18 (3 jogos) com o texto da D-228. Iguais e não pedidos: tga-2 2013/14 (7 jogos, "Round 5
     [Oct 26/27]") e tah-2 2007/08 (24 jogos, "Round 14 [Feb 15-17]" e outras 3 rodadas) tinham textos próprios ("data:
     26 ou 27/10/2013 (RSSSF: ...)", "data: entre 15 e 17/02 (RSSSF: ...)"); agora o da D-228. nzl-2 2002-0363 ("[May 11
     or 12]") ganha a rodada 7 e a nota.
   - **RC5-386 (por extenso):** "between ... and ..." e "Played ... to ..." (com o mês repetido) no leitor comum. nzl-copa
     2002 (a "Round 3" da página, 4ª fase do pacote): os 16 jogos da rodada (a página tem 16, não 18) com "data entre 17 e
     19/05"; fij-1 2006-0094 com "data entre 18/09 e 04/10" (antes "data desconhecida").
   - **RC5-387 (ncl-copa 1999-0007):** a nota do W.O. não apaga mais a do intervalo ("data entre 4 e 5/09").
   - **Achado meu (nzl-2):** o `datas_rsssf.py` lia a página da temporada inteira, com a seção da Chatham Cup. Com a nota
     nova do intervalo, os jogos da copa de 2002 passavam a casar com os da liga. Olhando isso: 5 jogos das ligas regionais
     já tinham a data ou a rodada de um jogo da copa (as linhas de origem estão dentro da seção da copa): 2000-0056 e
     2001-0016 perdem a data e a rodada (não há o jogo da liga na página), 2000-0448 perde a rodada e a nota, 2000-0479
     passa à rodada 20 de 12/08/2000 (nz00, linha 2169) e 2002-0061 à rodada 13 de 29/06/2002 (nz02, linha 810). Agora a
     nzl-2 lê a página sem a seção da copa (`rsssf_oce.secao_chatham()`, o mesmo recorte que a nzl-copa usa).
   - **ncl-2 2008/09-0016:** o "between Jan 24 and Feb 21?" vira "data entre 24/01 e 21/02" (a ncl-2 não está no site,
     D-227).
2. **Regras novas de 29/12:** D-258 (intervalo da rodada e dia da semana de cada jogo): nenhum jogo da Oceania com o dia da
   semana na linha ou na data de cima. D-259 (suspenso e completado depois: um jogo, com a data do início e a nota):
   não aplicada, esperando ordem, porque junta dois jogos em um (muda o número de jogos). Candidatos: tah-1 2007-08-0030
   ("remaining 19'"), 2009-10-0068 ("remaining 22'"), 2014-15-0060 ("remaining 33'"); sam-1 2017-0056 ("remaining 20'")
   e 2017-0057 ("second half"); fij-copa 2020-0013 (já é um jogo só, mas com a data do 2º tempo, 05/12; pela D-259, 28/11).
3. **Ligas que mudaram:** nzl-1, nzl-2, nzl-copa, tga-2, fij-1, tah-1, tah-2, tah-copa, ncl-2, ncl-copa, van-2.
4. **Testes de carga:** OK nos dois testes nas 11 (os avisos de mata-mata da tah-copa, 12, e da nzl-copa são os de antes).
5. **Nada muda campeão, vice ou títulos.** Número de jogos e de gols igual em todas.
6. **Ainda não feito:** seguem sem fonte nova NZL1-004, NZL2-009, NZLC-005, FIJC-002; a D-259 espera ordem.
7. **Ids corrigidos (para a revisão reconferir):** RC5-252, RC5-383, RC5-384, RC5-385, RC5-386, RC5-387.
8. **Próxima:** a revisão reconfere. A fase 4 só com o aviso do Guilherme.

## Parecer de 29/12, 2º: D-261 e RC5-423 a 425 — 29/12/2026

Ordem do Guilherme (29/12): a D-261 (aplicar a D-259 nos 6 casos) e os 3 novos do parecer sobre 7d95b2cf.

1. **O que foi feito:**
   - **D-261 (D-259):** os 6 jogos completados do minuto em que pararam ficam num registro só, com o placar final, a data
     do início e a nota "suspenso em ... e completado em ..."; sai "jogo repetido".
     - tah-1 2007-08-0030 (16/11/2007, aos 71', com 4-1; completado em 28/11/2007), 2009-10-0068 (02/02/2010, aos 68',
       com 4-0; completado em 10/02/2010), 2014-15-0060 (23/01/2015, aos 57', com 4-0; completado em data desconhecida).
     - sam-1 2017-0054 (Moaula United 1-5 Vaitele-Uta) e 2017-0055 (Lupe ole Soaga 2-0 Kiwi), 25/11/2017, completados em
       27/11/2017. Saem os 2 registros "abd": 2017 vai de 57 para 55 jogos, a tabela não muda. Os ids 2017-0056 e
       2017-0057 deixam de existir (os dois jogos ficam com os ids 0054 e 0055, os do início).
     - fij-copa 2020-0013 (Rewa 1-2 Nadi): 28/11/2020, "suspenso em 28/11/2020 (no intervalo, com 0-1, pelo gramado
       impraticável) e completado em 05/12/2020".
     - Regra no leitor comum: a 2ª linha com "remaining N'" ou "second half" (e o mesmo confronto acima, abandonado) é a
       continuação do mesmo jogo.
   - **RC5-423 (nzl-2):** o motivo de 29/12 estava em parte errado: os 3 jogos têm data na página. O casamento dos nomes da
     RSSSF aceita agora a abreviação palavra a palavra ("Hamilton W", "Fencibles Utd", "Glenfield Rov", "Otago Uni", "Nelson
     Sub B", "Dunedin T 2nds") e as siglas ("ECB", "PN Marist", "Havelock NW", "Brooklyn NU", "Island BU"), só quando um
     único clube do ano serve. 2000-0056 (rodada 8, 25/04/2000), 2000-0448 (rodada 9, 27/05/2000) e 2001-0016 (rodada 11,
     04/06/2001) ficam com a data e a rodada. Nas ligas regionais de 2000 a 2005: 783 jogos ganham a data e a rodada e 27,
     a rodada e a nota do intervalo (com data: de 1.586 para 2.369 dos 3.000). Conferido: a tabela dos 115 nomes casados
     (todos o mesmo clube; "Southland S" = Southland Spirit, nome do Southland United de 2001 a 2011), nenhum clube com 2
     jogos no mesmo dia. A rodada repetida de um clube (232 casos, 125 antes) vem da página, que põe o jogo remarcado
     debaixo da rodada ("Round 22 ... [Aug 19] East Coast Bays 3-0 Eastern Suburbs").
   - **RC5-424 (nzl-1 2005-06-0089):** 15/04/2006 pela Wikipédia en (Round 3, "April-15th"), com a nota da D-245: "data
     entre 15 e 16/04 (a página dá só o intervalo; dia da Wikipédia)".
   - **RC5-425:** o "?" do intervalo vira a nota da D-246: "data entre 2 e 3/03 (a página dá só o intervalo); data incerta
     (a página: "Mar 2,3?")". van-2 2017/18 (3 jogos; saiu a troca de texto "[Mar 2,3?]" -> "[Mar 2 or 3]") e ncl-2
     2008/09-0016. Mesmo caso, não pedido: tah-1 18 jogos, ncl-copa 13 (2003, "[Apr 19-21?]"), fij-1 2006-0035, fij-2
     2010-0009. "M.Nui Teata" (tah-1 2003-04-0010, AS Pirae) = Maire Nui Teata.
   - **Texto da D-245 na Oceania (não pedido):** a data do ogol dentro do intervalo tinha a nota "data do ogol (a RSSSF dá
     só o intervalo, entre ...)"; agora "data entre ... (a página dá só o intervalo; dia do ogol)" (cok-1, 6 jogos). O
     mesmo para a FTF ("dia da FTF").
2. **Pergunta à revisão:** o dia com "?" ("[May 18?]") tem na Oceania a nota "data aproximada (RSSSF)" (136 jogos em 17
   competições), aceita até aqui. A D-246 escreve "data incerta (a página: 18/05?)". Trocar o texto nos 136 é só forma;
   faço se a revisão pedir.
3. **Ligas que mudaram:** nzl-1, nzl-2, fij-1, fij-2, fij-copa, cok-1, tah-1, ncl-2, ncl-copa, van-2, sam-1.
4. **Testes de carga:** OK nos dois testes nas 11.
5. **Nada muda campeão, vice ou títulos.** Número de jogos e de gols igual, menos a sam-1 2017 (57 -> 55, a D-261).
6. **Ainda não feito:** seguem sem fonte nova NZL1-004, NZL2-009, NZLC-005, FIJC-002.
7. **Ids corrigidos (para a revisão reconferir):** D-261 (6 jogos), RC5-423, RC5-424, RC5-425.
8. **Próxima:** a revisão reconfere. A fase 4 só com o aviso do Guilherme.

## Parecer de 30/12 e busca de fontes dos 4 abertos — 30/12/2026

Ordem do Guilherme (30/12): procurar fontes novas para os 4 abertos (NZL1-004, NZL2-009, NZLC-005, FIJC-002) e registrar o
que servir às outras coletas; e o parecer da revisão de 30/12 (D-246 nos "data aproximada", RC5-451, RC5-452).

1. **O que foi feito (parecer de 30/12):**
   - **D-246:** os 135 "data aproximada (RSSSF)" (dia com "?" na página) passam a "data incerta (a página: 18/05?)", em 16
     competições, e a ncl-1 2001-0012 ("Nov 18?") ganha a mesma nota. A nzl-1 1996-97-0092 ("data aproximada (Wikipédia en)")
     fica como está, como a revisão pediu. Regra no leitor comum (`nota_incerta`, `NOTA_INCERTA`) e nos 9 arquivos que
     escreviam ou procuravam o texto antigo.
   - **RC5-451 (nzl-2):** "Nthn" = Northern e "Nth" = North nas abreviações; a abreviação de um único clube vale antes da
     semelhança (o "Western S" ia para o Western AFC). Ganham data e rodada 34 jogos: Northern Hearts 2000 (4), Western
     Suburbs 2004-2005 (18) e, do mesmo jeito, Havelock North Wanderers 2002 (11, "Havelock Nth Wand"/"Havelock Nth W") e
     Western Suburbs 2002 (1, "Western Sub"). Nenhum clube com 2 jogos no mesmo dia.
   - **RC5-452:** a regra de continuação exige que a 1ª linha seja o jogo abandonado ("abd", sem placar) e que a 2ª tenha
     placar. Os 5 jogos da D-261 seguem iguais.
2. **O que foi feito (busca de fontes):**
   - **NZL2-009: resolvido.** As páginas de clube do Ultimate NZ Soccer provam os dois: DBSouthern/id70 ("Papanui-Redwood
     FORMED 1974 as Papanui Suburbs Working Men's Club. Changed name to Papanui Suburbs in 1983. Changed name to
     Papanui-Redwood in 1985"; e a história do próprio clube, sporty.co.nz/papanuiredwoodafc, "established December 1974
     originally as a section of the Papanui Working Men's Club") e DBSouthern/id71 ("Parklands United FORMED 1967 as North
     Beach United. Changed name to North Beach Parklands in 1984. Changed name to Parklands United in 1996"). Pela D-03 (um
     cadastro, o nome de hoje): na nzl-2, "Papanui Working Mens Club" (1979) = Papanui Redwood e "Parklands" (1996) =
     Parklands United; na nzl-copa, "Papanui Suburbs" (1976-1986) entra no Papanui Redwood e "North Beach United" (1982-83)
     e "North Beach Parklands" (1984-95) no Parklands United (antes, 3 cadastros). Só os nomes mudam nos jogos.
   - **NZL1-004: a data segue sem fonte**, mas entram os autores da final de 1994 (Napier City Rovers 1-3 North Shore
     United: S Nickson 2, M Elrick; gol contra para o Napier) pelo Ultimate NZ Soccer ("National League Grand Finals",
     NZRepSoccer/id154.htm), que a RSSSF não dá (`explicacoes.AUTORES`, fonte "Ultimate NZ Soccer" no gols.csv). A data
     está no The Press de setembro/outubro de 1994 (Papers Past), que só abre no navegador. A Wikipédia fr dá "3 octobre"
     às semifinais, mas é cópia do artigo de 1993: não vale.
   - **NZLC-005: 2 dos 5 resolvidos.**
     - 1999-0076: o adversário do Eastern Suburbs é o West Harbour, não o Otahuhu United (que caiu antes, 5-3 para o West
       Harbour). NZ Herald (Terry Maddaford, "Soccer: Chatham Cup cakewalk for champions Central", maio de 1999): "Suburbs
       should go at least another round after being drawn against non-league West Harbour". As 3 fontes do pacote copiam
       "Otahuhu".
     - 2000-0072: o mandante é o Palmerston North Marist, como na RSSSF (nz00: "Palm Nth Marist 0-2 Wairarapa United"); o
       Ultimate NZ Soccer escreve Palmerston North End, que caiu na fase anterior.
     - Seguem abertos 1964, 1972 e 1989, com o que a busca achou: 1964 (os jogos vêm da Wikipédia, que cita o NZ Herald de
       11 e 25/05/1964 em microfilme; os dois perdedores de 09/05 se enfrentam em 23/05, o que sugere fase errada); 1972 (o
       Mt Albert-Ponsonby virou "Auckland City" em 1972, RSSSF: "got support from Eden and changed name to Auckland City":
       o "Mt Albert-Ponsonby" da 1ª fase seria outra equipe do clube); 1989 (só o Ultimate NZ Soccer, que a RSSSF cita; no
       formato dele o primeiro time é o que vence nos pênaltis, mas quem joga a fase seguinte é o Woodleigh Cosmos). Pedem o
       The Press de 1964, 1972 e 1989 no Papers Past.
     - Avisos de mata-mata da nzl-copa: de 44 para 41.
   - **FIJC-002: a RSSSF está certa.** As semifinais eram de manhã e a final às 15h do mesmo dia, de 2003 a 2012 (torneio
     de 4 dias): Fiji Village 2008-2012 (ex.: 2012, article.php?id=179773: "This morning Ba defeated Lautoka in the first
     semi-final 1-0 while Suva defeated Labasa 2-0 in second semi-final ... The Vodafone Fiji Fact final will kickoff at
     3pm"), fijilive no Internet Archive 2003, 2005 e 2006, o site da Fiji FA em 2004 ("Monday June 14 - Fiji FACT
     Semifinals ... Final 3pm Ba 2-0 Suva") e a Fiji Times 2003 e 2007. As datas do pacote batem nos 10 anos (2007 já com
     a correção de abril para maio). 2000 e 2002 sem fonte; o formato é o mesmo desde 1995 (Fiji Times de 18/04/1995).
     Nada muda nas datas.
     - Entra o placar da semifinal de 2011 Labasa 1-0 Lautoka (a RSSSF dá só "bt"): Fiji Village, 13/06/2011, "Labasa
       defeated host Lautoka 1-0 a few minutes ago in the second semifinal" (gol de Maciu Dunadamu).
     - Para a revisão decidir: em 2004, 3 jogos de grupo com placar diferente no site da Fiji FA (Navua 0-2 Labasa, Lautoka
       1-1 Rewa, Nadi 2-2 Nasinu) e na RSSSF (2-0, 2-2, 1-1). Fica a RSSSF. Em 2001, a Fiji Times de 29/05/2001 diz que o
       Nadroga, depois da semifinal de 28/05, estava "just a game away": a final teria sido depois do "May 24-28" da RSSSF
       (o pacote de 2001 não tem datas).
   - **TGAC-002 (já fechado):** a página da federação de Tonga no Internet Archive (archives-285, "Marist Men and Toa Girls
     Claims Cup") confirma o 2-2 depois da prorrogação e os pênaltis para o Marist ("Final score 4-3" é a soma).
3. **Fontes que servem às outras coletas:**
- **Papers Past** (paperspast.natlib.govt.nz): o jornal The Press (Christchurch) está online de 1861 a 31/12/1995 desde
  13/11/2025 (aviso da Christchurch City Libraries); cobre a Nova Zelândia inteira nos resultados de futebol. Os outros
  jornais param por volta de 1945-1950. O site bloqueia leitura automática (Incapsula): a busca tem de ser feita à mão, no
  navegador, por exemplo `https://paperspast.natlib.govt.nz/newspapers?query=superclub&title=CHP&start_date=01-09-1994&end_date=31-10-1994`
  (CHP = The Press; os resultados de domingo saem na segunda). Não contornar o bloqueio.
- **Ultimate NZ Soccer, banco de clubes** (ultimatenzsoccer.com/Database/, regiões Norte id1221, Centro id1222, Sul id1223 e
  DBSouthern/): cada clube tem uma página que começa com "FORMED [ano] as X. Changed name to Y in [ano]", mais a liga e a
  Chatham Cup ano a ano. É a melhor fonte para troca de nome de clube da NZ. As "Classic Matches" (ultimatenzsoccer.com/Classics/)
  dão a data exata no título. As páginas de temporada e de clube não trazem datas.
- **NZ Herald** (nzherald.co.nz): matérias de 1999-2001 de Auckland (Terry Maddaford), com a data falsa de "30 June 2000" (data
  de migração): datar pelo conteúdo. As matérias de sorteio ("drawn against...") mostram quem passou de fase.
- **Fiji Village** (archive.fijivillage.com): notícias com data e hora, de agosto de 2007 a 2025, por dia
  (`index.php?year=2011&month=6&day=13`) ou por busca (`index.php?q=Fact&year=2010&month=5`); abre com curl.
- **Internet Archive (web.archive.org) de fijilive.com/soccer/** (2003-2007, notícias com a data na URL,
  `/soccer/show/news/AAAA/MM/DD/`) e de **fijifootball.com** (site da Fiji FA, 2000-2005, com a tabela do FACT de 2004). Funciona
  com `web.archive.org/web/<data>id_/<url>` e calma entre os pedidos (senão 429).
- **Fiji Times, "Published in The Fiji Times on ..."** (série republicada em 2025): artigos de 1991 a 2007 com a data original;
  só pela busca da web.
- **Internet Archive do tongafootball.to** (o site está fora do ar): as notícias da federação de Tonga (ex.: archives-285, final
  da copa de 2011).
- **DigitalNZ** (api.digitalnz.org, sem chave): jornais só até ~1945; fotos datadas de museus regionais.
- **Cuidado:** a Wikipédia em francês copia datas de um ano para o outro nos artigos do campeonato da NZ (1993-1995): não usar
  sem fonte. Bloquearam a leitura automática: zerozero (403), worldfootball (402), Trove (pede chave), Pressreader (403).
4. **Ligas que mudaram:** nzl-1, nzl-2, nzl-copa, asa-1, asa-2, fij-1, fij-2, fij-copa, cok-1, tah-1, tah-2, ncl-1, ncl-2,
   ncl-copa, van-1, van-2, sam-1, sol-1, png-1.
5. **Testes de carga:** OK nos dois testes nas 19.
6. **Nada muda campeão, vice ou títulos.** Número de jogos igual em todas. Na nzl-copa 2000, 128 clubes (o Marist Palmerston
   North entra). Os cadastros juntados (Papanui Redwood, Parklands United) não têm título.
7. **Ainda não feito:** NZL1-004 (a data de 1994) e NZLC-005 (1964, 1972, 1989) pedem o The Press no Papers Past, que só abre
   no navegador; FIJC-002 2000 e 2002 sem fonte.
8. **Ids corrigidos (para a revisão reconferir):** D-246 (135), RC5-451, RC5-452, NZL2-009, NZLC-005 (1999 e 2000),
   FIJC-002 (confirmado; e a semifinal de 2011), NZL1-004 (os autores da final de 1994).

## Parecer de 30/12, 2º: RC5-471 a 473 — 30/12/2026

Ordem do Guilherme (30/12): o parecer da revisão sobre e3b124fb (RC5-471, RC5-472, RC5-473).

1. **O que foi feito:**
   - **RC5-471 (nzl-copa 2000):** a nzl-copa lê as grafias da RSSSF nz00 que o casamento não pegava: "Motoroa" (Moturoa),
     "Olympic Wellington" (Wellington Olympic) e "Palm Nth Marist"/"Palm.North Marist" (Marist Palmerston North). Os 3 jogos
     de 2000 ganham a data da RSSSF (Moturoa 5-0 Red Sox Riverside e Marist Palmerston North 0-2 Wairarapa United em 29/04;
     Wellington Olympic 2-0 Wanganui East Athletic em 30/04). Do mesmo jeito, o Marist Palmerston North casa com a RSSSF em
     1999, 2003 e 2005: 2003 (02/06) e 2005 (11/06) ganham a data, 2005 (21-22/05) a nota do intervalo, e todos o grupo
     "Central"; 1999 Marist Palmerston North x Gisborne Thistle passa a 1-3, o placar da RSSSF ("Palm.North Marist 1-3
     Gisborne Thistle"), com o 1-2 do Ultimate NZ Soccer na nota, pela regra que a nzl-copa já usa (o Gisborne Thistle
     passa nos dois). Os ids de 2000 se renumeram pela ordem nova (grupo e data).
   - **RC5-472 (fij-copa 2001):** a semifinal Lautoka 0-1 Nadroga fica em 28/05/2001 com "data entre 24 e 28/05 (a página
     dá só o intervalo; dia da Fiji Times)" (D-245: Fiji Times de 29/05/2001, "Nadroga sent defending champions Lautoka out
     of the Fiji Bitter FACT tournament at Lawaqa Park yesterday"). A final fica sem data, com "data depois de 28/05 (a
     página dá "May 24-28"; a semifinal Nadroga 1-0 Lautoka foi em 28/05, e no dia seguinte a Fiji Times diz que o Nadroga
     estava "just a game away")". A outra semifinal segue com o intervalo.
   - **RC5-473 (fij-copa 2004):** o placar da RSSSF fica e o do site da Fiji FA vai para a nota (D-42, D-55, D-205):
     Navua 2-0 Labasa ("o site da Fiji FA dá Navua 0-2 Labasa"), Lautoka 2-2 Rewa (1-1), Nadi 1-1 Nasinu (2-2). Conferido de
     novo no Internet Archive (fijifootball.com/show/FijiFACT/2004/Fact2004.html).
2. **Ligas que mudaram:** nzl-copa, fij-copa.
3. **Testes de carga:** OK nos dois testes nas 2 (avisos de mata-mata da nzl-copa: 41, os de antes).
4. **Nada muda campeão, vice ou 3º.** Número de jogos igual. Na nzl-copa 1999, +1 gol (o 1-3 da RSSSF).
5. **Ainda não feito:** NZL1-004 (a data de 1994) e NZLC-005 (1964, 1972, 1989) pedem o The Press no Papers Past (só no
   navegador).
6. **Ids corrigidos (para a revisão reconferir):** RC5-471, RC5-472, RC5-473.

## Parecer de 30/12, 3º: o detalhe da fonte de 2004 — 30/12/2026

A revisão (30/12, 3º) conferiu a60abe8e sem achado novo: RC5-471, RC5-472 e RC5-473 corrigidos; abertos só NZL1-004 e
NZLC-005 (pedem o The Press). O detalhe sugerido foi feito: a nota dos 3 jogos de 2004 da fij-copa leva a URL do Internet
Archive do site da Fiji FA (web.archive.org/web/20041029/http://www.fijifootball.com/show/FijiFACT/2004/Fact2004.html, cópia
de 29/10/2004). Só a fij-copa muda (3 notas); carga OK nos dois testes.

## Fechados por falta de prova: NZL1-004 e NZLC-005 — 30/12/2026

Decisão do Guilherme (30/12/2026): pendência que não tem como ser analisada, depois de procurar de verdade, fecha "por falta
de prova". O pacote fica como está (o que as fontes de referência dão, com as notas que já existem) e o motivo fica escrito.
Vale para as próximas pendências do mesmo tipo.

- **NZL1-004 (nzl-1 1994):** as datas das semifinais, da final preliminar e da final ficam vazias. Procurado: RSSSF nz94,
  Wikipédia en, es e fr (a fr copia 1993), Ultimate NZ Soccer (Classics, páginas de clube e de finais), Papers Past (The
  Press de agosto a outubro de 1994, buscado pelo Guilherme no navegador em 30/12), DigitalNZ, Trove, zerozero,
  worldfootball. Nenhuma fonte dá o dia.
- **NZLC-005 (nzl-copa 1964, 1972 e 1989):** os jogos ficam como as fontes dão (1999 e 2000 já corrigidos). Procurado:
  RSSSF, Ultimate NZ Soccer, Wikipédia en, NZ Herald, Papers Past (The Press de maio de 1964 e das buscas de 1972 e 1989,
  pelo Guilherme no navegador em 30/12: em 1964 só os jogos da liga de Auckland de 2 e 16/05, nada da Chatham Cup; as edições
  de 11 e 25/05/1964 bloqueadas pelo site), DigitalNZ, Trove. Nenhuma fonte independente.
- Se uma fonte nova aparecer, o item reabre.

## RC5-545 (D-304): nzl-1 2021 só com a fase regional — 30/12/2026

Ajuste liberado pela revisão (30/12), decisão do Guilherme D-304.

1. **O que foi feito:** a nzl-1 ganha a edição 2021 ("National League 2021"), só com a fase regional e sem campeão, com a nota
   "edição sem campeão: fase nacional cancelada" (RSSSF nzchamp: "2021 cancelled (only South Central Series contested)").
   - A RSSSF não tem as ligas regionais de 2021 (a página nz2021 é a Premiership 2020/21): tabelas e jogos pela Wikipédia en
     ("2021 New Zealand National League", "Qualifying leagues"), como a edição de 2026.
   - Northern League (encurtada; 1º Auckland City), 112 jogos; Central League (1º Wellington Olympic), 90; Southern League
     (turno único; 1º Cashmere Technical), 28. Total 230; as três tabelas fecham com os jogos.
   - 4 casas da matriz da Northern League que não fechavam com a tabela da própria Wikipédia seguem o Ultimate NZ Soccer
     (Northern_2021, no cache da nzl-2), que fecha: Auckland United x Birkenhead United não foi jogado ("DNP"; a Wikipédia
     dava 5-0), Bay Olympic 3-1 Northern Rovers (6-2) e os dois Manukau United x Melville United (0-1 e 5-3; a Wikipédia os
     dava trocados).
   - A South Central Series (6 clubes, sem título) fica de fora. Os jogos ficam sem data (a matriz não dá o dia; o ogol não
     tem 2021 no cache).
   - Entram no cadastro da nzl-1 4 clubes que só a fase regional de 2021 tem (os nomes da nzl-2 e da nzl-copa): Northern
     Rovers, Otago University, Wainuiomata, Wairarapa United.
   - A nzl-2 de 2021 não tem essas três ligas (tem as de baixo): nenhum jogo duplicado.
2. **D-305:** o Championnat des Îles da Nova Caledônia de 2001 a 2011 fica fora (fase classificatória de ilha): nada a fazer.
3. **Ligas que mudaram:** nzl-1.
4. **Testes de carga:** OK nos dois testes (57 edições, 8.079 jogos, nenhum clube novo no banco).
5. **Nada muda campeão, vice ou títulos** das outras edições. A de 2021 fica sem campeão nem vice.
6. **Ainda não feito:** nada.
7. **Ids corrigidos (para a revisão reconferir):** RC5-545 (D-304).
8. **Próxima:** a revisão confere. Campeonato novo segue parado até o Guilherme liberar.
