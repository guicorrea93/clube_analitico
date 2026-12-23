# Revisão: Segunda Divisão Tonganesa (`tga-2`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo TGA2. Achados com prefixo `TGA2`: 7 no total, sendo 1 médio, 1 baixo aberto e
5 `nao-e-erro`. Revisei o pacote do commit 0c2fd677 (23/12, "Coleta Oceania: fase 3, sete segundas divisões").
**A tga-2 não está no banco local nem no site**: https://clubeanalitico.pages.dev/dados/tga-2.js devolve a página inicial, e
não há `painel/dados/tga-2.js`. O teste de carga deu "tga-2: 6 edições, 61 jogos, 18 clubes novos -> OK".

**Resumo.** As identidades que a coleta pediu para olhar têm prova na própria RSSSF:
- os times B de 2010/11;
- Warlords = Ngele'ia;
- os dois Houmakelikao de 2019;
- o Hihifo Young Stars.
A classificação de 2019 segue a D-02. O defeito que importa é outro: na Division II de 2021, a **final** e as semifinais
("bt/lt", placar desconhecido) foram gravadas como W.O., e o título aparece decidido num W.O. que não houve. Fora isso,
faltam as cidades de 2 clubes. Fontes fora da RSSSF quase não há: só a OFC (2019) e a federação (2023), que a coleta já
usou.

## Pacote (números da ficha)
- Os números conferem: 6 edições, 61 jogos, 228 gols (6 com autor, nenhum a mais que o placar) e 35 clubes (18 novos).
- Varredura (`revisao/TGA2/varredura_pacote.py`, saída `varredura.txt`):
  - "jogou e não está na classificação" em 2009, 2010/11 e 2013/14: são as classificações parciais (os 3, os 4 e nenhuma pela
    D-31). É o esperado;
  - 2019, Ahonohou e Lavengatonga B "na classificação sem jogar": a fase regular não tem jogos. Também é o esperado.

## A. Edições e títulos
- Os campeões são Longoteme (2009), Veitongo (2010/11), Nukuhetulu (2019 e 2021) e Ha'amoko United (2023); 2013/14 fica sem
  campeão (D-31).
  - 2ª fonte: 2019 tem a OFC e 2023 a federação, as duas já usadas pela coleta. Busquei 2009, 2010/11 e 2021 e não achei
    nada fora da RSSSF;
  - a Wikipédia en ("Nukuhetulu FC") diz que o clube estreou em 2020, o que está errado (**TGA2-006**).
- **TGA2-007** (`nao-e-erro`), coerência com a tga-1:
  - nenhum clube está nas duas na mesma temporada. O Popua (tga-1 2013 e tga-2 2013/14) joga temporadas seguidas;
  - os 17 clubes em comum têm o nome e a cidade da tga-1;
  - o Nukuhetulu sobe em 2019 e joga a 2ª de novo em 2021 porque a Stage I de 2021 redistribuiu as divisões. Depois está na
    tga-1 de 2022.

## B. Classificação
- **TGA2-006** (`nao-e-erro`), 2019. A tabela da página só tem o saldo e não fecha (81 V x 82 D, empates ímpares). A
  classificação segue a D-02 pelo playoff: campeão e vice da final, os semifinalistas, os eliminados nas quartas e depois os
  2 de fora.
- 2021: segue a D-02 pelo playoff, com os números da fase regular, que fecha com os 28 jogos.
- 2010/11: só os 4 do mata-mata conhecido. 2009: os 3 primeiros da página.

## C. Jogos
- **TGA2-001** (media), 2021. "Final [Dec 18] Nukuhetulu bt Ha'amoko" e as duas semifinais ("lt") foram gravados como "wo". A
  mesma página escreve os W.O. de verdade com "awd" ou "w/o" e "forfeited". É o CIV1-014, aqui no jogo que decide o título.
- O empate sem placar de 2013/14 ("Other known result", Nukuleka x Maamaloa Boys) está no pacote como "emp". Ele não ficou
  de fora, ao contrário do defeito do "drw" de outras coletas.
- Os W.O. "awarded 3-0" entram como "awd" 3-0, como na página.
- Não há 2ª fonte dos jogos: o ogol não tem a 2ª de Tonga. Em 2023, o 4-2 da final é o da federação.

## D. Artilheiros
- Não há. Os 6 autores são os da final de 2023, pela federação.

## E. Clubes
- **TGA2-003** (`nao-e-erro`), os B de 2010/11:
  - Ha'amoko, Kolofo'ou, Longoteme e Manuka estão na Premier e na First Division da mesma temporada;
  - em 2009, Ha'amoko e Longoteme jogaram a First e a Second Division ao mesmo tempo.
  O Veitongo e o Lotoha'apai jogam a mesma rodada da Challenge Cup 2011, em grupos diferentes: são dois clubes.
- **TGA2-004** (`nao-e-erro`), Warlords = Ngele'ia: a RSSSF de 2021 escreve "Ngelei'a Warlords".
- **TGA2-005** (`nao-e-erro`), Houmakelikao e Hihifo:
  - o Steeler e o Zion se enfrentam nas quartas de 2019, então são dois times. Nada diz qual deles continua o Houmakelikao
    antigo, e por isso ficam separados (caso Pas Hamedan);
  - o Hihifo Gents (= Fahefa) e o Hihifo Young Stars jogam a mesma rodada da Stage I de 2021.
- **TGA2-002** (baixa): faltam as cidades do Fua'amotu (Fua'amotu) e do Longolongo (Nuku'alofa), que a tabela de
  participantes da RSSSF de 2019 dá.
- Os 18 clubes novos não colidem com nomes do banco.

## F. Painel
- Não se aplica: não está no banco nem no site.

## O que não deu para conferir
- Os placares das semifinais e da final de 2021, os jogos da fase regular de 2019 e quase toda a temporada de 2009, 2010/11
  e 2013/14: nenhuma fonte tem.
- 2ª fonte do campeão em 2009, 2010/11 e 2021.

## Perguntas ao Guilherme
Nenhuma.

## Fontes
- RSSSF, a base da coleta: https://www.rsssf.org/tablest/tonga09.html, tonga2011.html, tonga2013.html, tonga2014.html,
  tonga2019.html e tonga2021.html (cópias em `data/coleta/tga-1/rsssf/`).
- OFC Center: https://oceaniafootballcenter.org/2019/12/04/tonga-football-season-champions-are-defined/
- Federação: https://www.tongafootball.to/rising-star-scores-hat-trick-to-win-haamoko-the-mens-division-ii-competition-2023%ef%bf%bc
- Wikipédia en: https://en.wikipedia.org/wiki/Nukuhetulu_FC (errada sobre 2019).
