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
