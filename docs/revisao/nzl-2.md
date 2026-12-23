# Revisão — Ligas regionais da Nova Zelândia, 2º nível (nzl-2)

Data: 23/12/2026 (1ª revisão, rodada RC6, prefixo NZL2). Nada foi corrigido. Pacote revisado: commit `cb2070ad`
(`git log --oneline -1 -- data/coleta/nzl-2/pacote`; os dados vêm de 0403fba9, 4acc7d5d e 7371f691).

**Resumo:** as tabelas do pacote (Ultimate NZ Soccer) batem com a RSSSF em 1.493 de 1.601 linhas (152 grupos de 1970 a 2025;
a coleta não usou essas tabelas) e os jogos rodada a rodada da RSSSF de 2000-2005 batem em 1.288 de 1.342; os 118 campeões
regionais conferem com as listas da Wikipédia en e os times B estão certos em todos os anos. Nenhum achado alto. Médios: 6
(o playoff de 1971, três identidades de clube diferentes da nzl-1 e da nzl-copa, e duas escolhas sem registro: o campeão de
2000 e o vice que é da 1ª divisão); baixos: 6; `nao-e-erro`: 3. Três perguntas ao Guilherme.

## No banco e no site
- Banco local (`db/futebol.db`): a nzl-2 **não está** (tem a nzl-1, 55 edições, e a nzl-copa, 98 edições, 8.360 jogos).
- Site: `https://clubeanalitico.pages.dev/dados/nzl-2.js` devolve a página inicial: **não está no ar**. Sem telas para ver
  (bloco F não se aplica). Dois achados de clube estão no ar por outras competições: o "New Plymouth Rangers" da nzl-1 de
  1990-1992 (NZL2-008, site) e o "AFC Waikato" da nzl-copa (NZL2-007, só no banco).
- Teste de carga: `nzl-2: 57 edições, 20670 jogos, 45 clubes novos -> OK` (nenhum jogo de clube contra ele mesmo).

## O que é o 2º nível em cada época (conferido)
A NZ nunca teve 2ª divisão nacional: as ligas regionais são os grupos de uma edição por ano (escopo aprovado em 22/12). As
épocas da docstring de `coleta/nzl-2/importar.py` batem com a RSSSF ("REGIONAL LEAGUES", "Winter (Regional) Leagues",
"Federation 4/5/6/7 Premier League", "Breakaway Christchurch League" de 1999 = a Mainland do pacote) e com os artigos da
Wikipédia en (Northern League, Central League, Central Federation League, Mainland/Canterbury Premiership, NRFL Championship).
Campeão só em 1970-1975 (playoff de acesso à NSL) e 2000-2002 (série entre os campeões de zona); os outros anos sem campeão,
vice nem classificação (D-31, aplicada: `classificacao_final.csv` só tem os 9 anos com campeão).

## A. Edições, campeões e vices
- **Campeões e vices de 1970-1975 e 2000-2002** x artigos das temporadas da Wikipédia en (`data/coleta/nzl-1/wikipedia/`,
  que citam a RSSSF, mas são outra transcrição): 9/9 campeões; os 22 jogos que a Wikipédia lista (1970, 1972, 2000, 2001,
  2002) iguais. 1970: subiram os dois primeiros (Mount Albert e Caversham), como na Wikipédia ("the two teams which would be
  granted entry"); o Caversham jogou no lugar do Christchurch Technical, campeão da Southern League, que não podia subir
  (RSSSF nz70).
- **2000 (Caversham):** a confirmação do Guilherme citada pela coleta não está em `decisoes-guilherme.md` (NZL2-011,
  pergunta NZL2-D1).
- **Vice = último da 1ª divisão** em 1973-1975 (e 3º em 1971 e 2002), enquanto em 2000 o jogo com o Metro fica fora
  (NZL2-012, pergunta NZL2-D2).
- **Campeões regionais** (1º de cada grupo, na observação) x Wikipédia en: Northern League 1970-2019 (50), Central League
  1992-2020 (24), Central Federation League 2000-2004 e 2021-2024 (9), Mainland 1998-2021 e Canterbury 2022-2026 (29),
  NRFL Championship 2021-2026 (6): **118/118** (NZL2-014). Ressalvas da Wikipédia, não do pacote: liga o "Hamilton" de
  1972/1976/1979/1984 ao Hamilton Wanderers (a nzl-copa tem os dois clubes nos mesmos anos) e o "AFC Waikato" de 1987 ao
  Waikato FC/WaiBOP (fundado em 2004). 2020 Northern "sem título" (certo); 2009 Melville United pelo playoff (certo).
- **1987 "AFC Waikato":** é o Waikato United com o nome de 1986-1987 (Wikipédia en "Waikato United FC": "founded 1986 (as
  AFC Waikato) ... In 1988 the name was changed to Waikato United"; RSSSF nz87 "FC Waikato" e o Waikato United no lugar do
  Dunedin City na NSL de 1988). A nzl-2 está certa; a nzl-copa tem os dois separados (NZL2-007).
- **Acessos à NSL** na observação: faltam 1977-1982 e 1987-1990 (a RSSSF dá todos, e batem com os clubes da nzl-1 do ano
  seguinte) (NZL2-010).

## B. Tabelas
- **RSSSF (nzYY.html já baixadas pela coleta da nzl-1) x tabela publicada do pacote**, script
  `revisao/NZL2/rsssf_tabelas.py`: 152 dos 229 grupos com tabela do Ultimate NZ Soccer têm tabela na RSSSF (1970-2007 e
  2023-2025; a RSSSF não tem as ligas regionais de 2008-2022 nem de 2026); 1.601 linhas: **1.493 iguais** (93%), 86
  diferentes, 22 sem par (nomes que o script não casou: "Rangers", "Whangarei", "North Wellington"...).
- As 86 diferentes contra os jogos do pacote (`revisao/NZL2/tres_vias.py`): em 52 o pacote fecha com os jogos e a RSSSF não
  (a RSSSF de 1988-1999 remete à matriz do Ultimate NZ Soccer, mas tem erros de cópia); em 8 a RSSSF fecha e a tabela do
  pacote não (erro de digitação do Ultimate NZ Soccer copiado: NZL2-003); 11 só posição/pontos (pontos dados ao adversário,
  como a coleta explica); 8 nenhuma fecha; 7 grupos sem jogos.
- **Casos fortes do recado:** 1989 Central (troca de nomes Wellington Olympic x Wellington United B): a RSSSF confirma a troca
  (NZL2-015, `nao-e-erro`); 1993 Southern Norte e 1999 Southern Sul: a RSSSF tem a mesma tabela do Ultimate NZ Soccer, então
  o erro está na matriz, sem fonte para achar o jogo (limite da fonte); 1995 Central: o "7" do Tararua é 73 na RSSSF e nos
  jogos (NZL2-003). 1980 Northern (Metro FC): os pontos da tabela são os da decisão por jogador irregular (a RSSSF tem os
  resultados dados), como a coleta explica.
- **Playoffs de 1971 e 1974:** a tabela da RSSSF não fecha com os jogos dela; em 1971, com os jogos o Takapuna seria o 1º no
  saldo, e quem subiu foi o New Brighton (Wikipédia en "1972 New Zealand National Soccer League"): falta observação no
  Takapuna 0-0 Western Suburbs, que a tabela conta como vitória do Western Suburbs por 3 gols (NZL2-001); em 1974, o
  Caversham 1-1 Porirua deve ter sido 1-0 (NZL2-002). A classificação segue a tabela, que bate com quem subiu.
- **Wikipédia en, 2ª fonte onde a RSSSF não tem:** Central Federation League 2021-2024 (artigo "Central Federation League"):
  31/31 linhas iguais (a de 2021 do Havelock tem erro na própria Wikipédia: 13/2/1 com 40 pts); NRFL Championship 2026
  ("2026 NRFL Leagues"): 12/12. Sem 2ª fonte: Northern, Central, Mainland e Football South de 2008-2020 e a Capital e a
  Football South de 2021-2022 (o artigo "Football South Premier League" e "Capital Premier" não existem na Wikipédia en).
- Pontos por vitória (2 até 1983, salvo as zonas da Southern de 1983, que já davam 3; 3 de 1984 em diante) conferem com as
  tabelas da RSSSF (as 1.493 linhas iguais incluem os pontos).

## C. Jogos e datas
- **Jogos rodada a rodada da RSSSF x matriz do pacote** (`revisao/NZL2/rsssf_jogos.py`): 1.342 jogos casados (mesmo ano,
  grupo, mandante e visitante), **1.288 com o mesmo placar** (96%), 53 diferentes, 1 sem par; quase todos de 2000-2005, quando
  a RSSSF dá as ligas das federações rodada a rodada, com data. As diferenças (lista no `.txt`) são, na maioria, erro de cópia
  da RSSSF (a tabela dela bate com o pacote) ou jogo de outra seção. A RSSSF daria **data e rodada** a esses 1.288 jogos; hoje
  nenhum jogo das ligas regionais tem data (NZL2-006).
- Varredura (`revisao/NZL2/varredura_pacote.py`): nenhum clube contra ele mesmo, nenhum jogo repetido na mesma data; 494
  "mesmo mando repetido" são os turnos triplos e quádruplos da Mainland, da Football South e da Central Federation de 2023 (8
  clubes em 21 rodadas), certos; "jogou e não está na classificação" é a D-31; 3 clubes com 2 jogos no mesmo dia na série de
  2001 (data herdada do cabeçalho "[Aug 31]" da RSSSF: NZL2-004).
- Resultados especiais: 2 W.O. (1971, com a nota da fonte), 32 "n/p" (DNP da matriz e da RSSSF); 62 notas de rodapé do
  Ultimate NZ Soccer, todas citando um dos clubes do jogo (nenhuma no jogo errado). 215 jogos de turno único em triângulo com
  o mando "o 1º time é o da linha", anotado.

## D. Gols
- `gols.csv` e `artilheiros.csv` vazios, como diz o relatório (a matriz só tem o placar). Mas a RSSSF dos playoffs de
  2000-2002, que a coleta usou, traz os autores de cerca de 20 jogos (NZL2-005).

## E. Clubes
- **Times B** (`revisao/NZL2/times_b.py`, contra o pacote da nzl-1 ano a ano): nenhum clube joga as duas no mesmo ano sem ser
  B, salvo o último da liga nacional no playoff (1971, 1973-1975, 2000, 2002) e 1996 (Napier City Rovers e Wellington United:
  a nzl-1 de 1996 foi de janeiro a maio; a RSSSF de 1996 dá os nomes sem B); os 34 times B/C têm o clube principal na nzl-1
  do ano (2021: na Central League; 2023-2025: sufixo da RSSSF); nenhum time B é campeão ou vice da edição (os campeões
  regionais B, como o Dunedin City B de 1987 ou o Christchurch United B da Canterbury de 2025, ficam só na observação)
  (NZL2-013, `nao-e-erro`).
- **Identidades corrigidas em 7371f691:** Woolston (unzs "Woolston Working Mens Club" 1973-1998 e "Woolston WMC" 2002) e
  Woolston B (1999, a RSSSF nz99 escreve "Woolston WMC B"); Tauranga City (com "Tauranga City United" 2000-2016); Courier
  Rangers (Auckland, 1970-1981) x Christchurch Rangers: os mesmos nomes da nzl-1 e da nzl-copa. Coerente.
- **Diferentes da nzl-1 / nzl-copa:**
  - New Plymouth Old Boys (nzl-2, campeão da Central de 1989, subiu) = o "New Plymouth Rangers" da nzl-1 de 1990-1992 (no
    site); a nzl-copa chama de Old Boys até 1993 (NZL2-008, pergunta NZL2-D3 sobre o Rangers de 1993 em diante);
  - AFC Waikato separado do Waikato United na nzl-copa (NZL2-007);
  - Naenae Old Boys, Gisborne City Marist e Rangers AFC Blenheim, que a nzl-copa já tem como Naenae, Gisborne City e Blenheim
    Rangers; prováveis: Papanui Working Mens Club (Papanui Suburbs) e Parklands (North Beach Parklands) (NZL2-009).
- 244 clubes no pacote, 12 que não existem na nzl-1 nem na nzl-copa (todos conferidos acima ou clubes novos: Team Taranaki,
  Otago Youth, Soccersouth Youth, Invercargill City, a fusão de 1972-1974, FC Nelson Karenni, Nelson Suburbs U18). Nenhum
  homônimo de outro país. Nome de exibição "Grant Braes" (a RSSSF e a Wikipédia dizem "Grants Braes"), igual ao da nzl-copa:
  sem achado.

## F. Painel
Não se aplica (a nzl-2 não está no banco nem no site).

## O que não deu para conferir
- Tabelas de 2008-2022 (fora a Central Federation de 2021-2024) e de 2026 (fora a NRFL Championship) e as Southern League
  de 1970-1979 sem os jogos: só o Ultimate NZ Soccer as tem; a 2ª fonte seria a imprensa (Papers Past) ou os sites das
  federações (temporadas recentes).
- Placares de 1970-1999 jogo a jogo (a RSSSF dessas temporadas só tem tabela ou remete à matriz do Ultimate NZ Soccer).
- O jogo errado da matriz em 1993 Southern Norte e 1999 Southern Sul (as duas fontes têm a mesma tabela).

## Perguntas ao Guilherme
- **NZL2-D1** 2000: o Caversham é o campeão (venceu a série, perdeu o acesso para o Metro)? Recomendo sim (só registrar).
- **NZL2-D2** 1973-1975: o último da 1ª divisão que jogou o playoff entra na classificação (hoje é o vice)? Recomendo não
  (vices Christchurch Rangers, Porirua United, Christchurch Rangers; o clube da liga nacional na observação, como em 2000).
- **NZL2-D3** New Plymouth Old Boys (até 1992) e New Plymouth Rangers (desde 1993) são o mesmo clube? Recomendo sim (D-29 a).

Fontes: https://www.rsssf.org/tablesn/nz70.html a nz2025.html (cópias em `data/coleta/nzl-1/rsssf/`);
https://en.wikipedia.org/wiki/Northern_League_(New_Zealand) ; https://en.wikipedia.org/wiki/Central_League_(New_Zealand) ;
https://en.wikipedia.org/wiki/Central_Federation_League ; https://en.wikipedia.org/wiki/Mainland_Premier_League ;
https://en.wikipedia.org/wiki/NRFL_Championship ; https://en.wikipedia.org/wiki/2026_NRFL_Leagues ;
https://en.wikipedia.org/wiki/Waikato_United_FC ; https://en.wikipedia.org/wiki/New_Plymouth_Rangers ; artigos das
temporadas da NSL na Wikipédia en (`data/coleta/nzl-1/wikipedia/`). Scripts em `revisao/NZL2/` (varredura_pacote.py,
rsssf_tabelas.py, tres_vias.py, rsssf_jogos.py, times_b.py, wiki_cfl.py, wiki_2026.py, gera_csv.py); cache em
`data/cache/revisao/NZL2/`.
