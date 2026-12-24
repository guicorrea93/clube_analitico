# Campeonato Santomense (`stp-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/stp-1/pacote/`, do código `coleta/stp-1/` e do relatório `docs/coleta/stp-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 40, de 1975/76 a 2026; 13 sem jogos.
- **Jogos:** 41 (41 com placar); **gols:** 129; **gols com autor:** 91 (71%); **cartões:** 0.
- **Clubes:** 17; **artilheiros:** 12 edições com artilheiro (14 linhas, com empates).
- **Classificação final:** 40 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional de São Tomé e Príncipe (a fase nacional, a final entre o campeão da ilha de São Tomé e o de Príncipe) de 1975/76 a 2026, como a lista de campeões da RSSSF depois da independência: 40 campeões, com a edição experimental de 1975/76. A era colonial (1935 a 1974), os anos sem disputa (1982/83, 1986/87, 1991/92, 2002, 2005, 2006, 2008 e 2020) e 1997 (título não entregue) ficam de fora, e também as ligas das ilhas. Em 13 edições só o campeão (e o vice, quando a lista o dá): a RSSSF não tem a final.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de São Tomé e Príncipe (stp-1): de 1975/76 a 2026, como a lista de campeões da RSSSF
depois da independência (tabless/saotomechamp.html, "since independence", "Number of Titles (40)").

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12/2026, opção A em todas as decisões): 40 edições, todas
com campeão.
- A era colonial (Associação de Futebol de São Tomé, 1935 a 1974: 15 títulos conhecidos, só o campeão) fica de fora, como
  em Angola, Moçambique e Cabo Verde.
- Só a fase nacional (a final entre o campeão da ilha de São Tomé e o de Príncipe), como em Cabo Verde e nas Comores. As
  ligas das ilhas, a Taça Nacional, a Supertaça e os torneios ficam de fora.
- 1975/76 ("Championship Experimental Édition", "experimental competition") entra, com o Vitória Riboque campeão e sem
  jogos: a lista da RSSSF a conta entre os 40 títulos ("includes 1975/76"); as Wikipédias en, fr e pt começam em 1977.
- Rótulos como a lista da RSSSF: duas metades de 1975/76 a 1994/95 e em 2002/03, 2006/07, 2009/10 e 2021/22; ano civil no
  resto (1996, 1998 a 2001, 2004, 2011 a 2019, 2023 a 2026). As datas das páginas confirmam as temporadas divididas.
- Ficam de fora: 1982/83, 1986/87, 1991/92, 2002, 2005, 2006, 2008 e 2020 (sem disputa, "no competition"); 1997 ("not
  awarded": o Praia Cruz ganhou a liga de São Tomé, houve recurso do Vitória e não houve fase nacional nem título).
- 13 edições só com o campeão (e o vice, quando a lista o dá: FC Sundy em 1978/79, FC Porto Real em 1980/81): 1975/76,
  1976/77, 1977/78, 1978/79, 1980/81, 1985/86, 1987/88, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95 e 1996.
- 1998: a final (Sport Operário e Benfica 2-1 Vitória Riboque) só está na lista, sem página nem data: entra à mão
  (explicacoes.EXTRAS), sem data e com o mando desconhecido.
- 2009/10: a final foi abandonada aos 56' a 3-1, quando o Vitória saiu de campo, e o resultado valeu ("result stood"):
  entra com o 3-1 e a nota do abandono.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (saotome80 ... saotome99, saotome00 ... saotome09,
saotome2011 ... saotome2026), recortada no bloco da fase nacional (ler_rsssf.secao: do título "Campeonato Nacional" ou "21st
National Championship", ou da "Final [...]" do topo da página, até o começo da liga de São Tomé, da Taça ou de outro
torneio). O ogol ("Liga São Tomé e Príncipe") tem os jogos da final de 2013 em diante (menos 2014, 2015 e 2017): 2ª fonte
(data e placar), casado em outras_fontes.
```

**Edições:** 40, de 1975/76 a 2026, como a lista de campeões da RSSSF depois da independência (`saotomechamp.html`, "since independence", "Number of Titles (40)"): todas com campeão. Rótulos como a lista: duas metades de 1975/76 a 1994/95 e em 2002/03, 2006/07, 2009/10 e 2021/22; ano civil no resto. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, com o placar da final e o vice; a fase nacional das páginas de temporada, a final, de 1979/80 a 2026; 13 edições sem a final); ogol (Liga São Tomé e Príncipe: os jogos da final de 2013 a 2026, menos 2014, 2015 e 2017, para conferir data e placar); Wikipédia (a lista de campeões do artigo em inglês, de 1977 a 2025, e o palmarès do francês para 2026: 2ª fonte do campeão).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/stp-1/clubes_stp.py`.

**Regras:** o placar é o da RSSSF. A fase nacional não tem tabela: a classificação é calculada com os jogos (o campeão em 1º, o finalista em 2º; 2 pontos por vitória até 1994/95). A final de 2 jogos é decidida pelo agregado, pelo gol fora (2014) ou nos pênaltis (2023).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (40): 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1983/84, 1984/85, 1985/86, 1987/88, 1988/89, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95, 1996, 1998, 1999, 2000, 2001, 2002/03, 2004, 2006/07, 2009/10, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2021/22, 2023, 2024, 2025, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 5 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 100% | 0.0 |
| 1980s | 8 | 4 | 100% | 0% | 0% | 0% | 0% | 0% | 60% | 0.0 |
| 1990s | 7 | 2 | 50% | 0% | 0% | 0% | 0% | 0% | 67% | 0.0 |
| 2000s | 6 | 8 | 100% | 0% | 0% | 0% | 0% | 0% | 51% | 0.0 |
| 2010s | 9 | 16 | 100% | 0% | 0% | 0% | 0% | 0% | 84% | 0.0 |
| 2020s | 5 | 10 | 100% | 0% | 0% | 0% | 0% | 0% | 68% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1975/76 a 1977/78: 1 clubes
- 1978/79 a 1984/85: 2 clubes
- 1985/86 a 1987/88: 1 clubes
- 1988/89: 2 clubes
- 1989/90 a 1996: 1 clubes
- 1998 a 2026: 2 clubes

**Pontos por vitória:**

- 1975/76 a 1994/95: 2
- 1996 a 2026: 3

**Nome oficial:**

- 1975/76 a 2026: Campeonato Nacional

**Formato** (fases na ordem, do edicoes.csv):

- 1975/76 a 1977/78: sem jogos (só o campeão)
- 1978/79: sem jogos (só o campeão e o vice)
- 1979/80: mata-mata
- 1980/81: sem jogos (só o campeão e o vice)
- 1981/82 a 1984/85: mata-mata
- 1985/86 a 1987/88: sem jogos (só o campeão)
- 1988/89: mata-mata
- 1989/90 a 1996: sem jogos (só o campeão)
- 1998 a 2026: mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada com os jogos que a página traz: 27 edições
- lista de campeões da RSSSF: 13 edições

**Observações das edições:**

- 1975/76: edição experimental ("Championship Experimental Édition", "Campeonato Nacional Popular de Futebol"; "experimental competition" na lista), contada pela RSSSF entre os 40 títulos ("includes 1975/76"); a página (saotome76) só traz um jogo da liga de São Tomé e o campeão ("Winners: Vitória Futebol Club de Riboque"): sem jogos
- 1976/77: a RSSSF não tem a página da temporada: só o campeão da lista
- 1977/78: a RSSSF não tem a página da temporada: só o campeão da lista
- 1978/79: a página (saotome79) só traz os campeões das ilhas (Vitória Riboque, de São Tomé, e FC Sundy, de Príncipe) e o campeão nacional; a lista dá só que o Vitória venceu o Sundy ("bt"), sem placar nem data: só o campeão e o vice
- 1980/81: a página (saotome81) só traz os campeões das ilhas (CD Guadalupe e FC Porto Real) e o campeão nacional; a lista dá só que o Guadalupe venceu o Porto Real ("bt"), sem placar nem data: só o campeão e o vice
- 1985/86: a página (saotome86) só traz o campeão de São Tomé, que é o campeão ("Champions Príncipe:" em branco): sem final conhecida
- 1987/88: a página (saotome88) só traz o campeão de São Tomé, que é o campeão ("Champions Príncipe:" em branco): sem final conhecida
- 1989/90: a página (saotome90) só traz a liga de São Tomé e a nota "Operários of Príncipe won the national championship": sem final conhecida
- 1990/91: a RSSSF não tem a página da temporada: só o campeão da lista
- 1992/93: a RSSSF não tem a página da temporada: só o campeão da lista
- 1993/94: a página (saotome94) só traz a liga de São Tomé (vencida pelo Praia Cruz): sem final nacional conhecida
- 1994/95: a página (saotome95) só traz parte da liga de São Tomé (o Guadalupe a abandonou): sem final nacional conhecida
- 1996: a RSSSF não tem a página da temporada: só o campeão da lista
- 1998: a RSSSF não tem a página da temporada: a final (2-1) vem da lista de campeões, sem data e sem o mando (a lista põe o campeão primeiro)
- 2002/03: a final foi em jogo único ("This season only one leg"); o campeonato de 2002 foi cancelado
- 2004: a final foi em jogo único ("This season only one leg"), em 16/04/2005
- 2006/07: a final foi em jogo único ("This season only one leg")
- 2009/10: a final foi abandonada aos 56', com 3-1, quando o Vitória saiu de campo; o resultado valeu ("result stood")
- 2014: o UDRA foi campeão pelo gol fora de casa (2-2 no agregado)
- 2023: o Desportivo 6 de Setembro foi campeão nos pênaltis (6-5), depois de dois empates de 1-1

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Sporting Praia Cruz: 8
- Vitória Riboque: 6
- Sport Operário e Benfica: 6
- Inter Bombom: 3
- UDRA: 3
- CD Guadalupe: 2
- Desportivo 6 de Setembro: 2
- Bairros Unidos FC: 2
- Sporting do Príncipe: 2
- Agrosport: 2
- Andorinha SC: 1
- Santana FC: 1
- GD Sundy: 1
- Desportivo 1º de Maio: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1975/76 | Vitória Riboque | — |
| 1976/77 | Vitória Riboque | — |
| 1977/78 | Vitória Riboque | — |
| 1978/79 | Vitória Riboque | GD Sundy |
| 1979/80 | CD Guadalupe | GD Sundy |
| 1980/81 | CD Guadalupe | FC Porto Real |
| 1981/82 | Sporting Praia Cruz | FC Porto Real |
| 1983/84 | Andorinha SC | FC Porto Real |
| 1984/85 | Sporting Praia Cruz | FC Porto Real |
| 1985/86 | Vitória Riboque | — |
| 1987/88 | Desportivo 6 de Setembro | — |
| 1988/89 | Vitória Riboque | GD Sundy |
| 1989/90 | Sport Operário e Benfica | — |
| 1990/91 | Santana FC | — |
| 1992/93 | Sport Operário e Benfica | — |
| 1993/94 | Sporting Praia Cruz | — |
| 1994/95 | Inter Bombom | — |
| 1996 | Bairros Unidos FC | — |
| 1998 | Sport Operário e Benfica | Vitória Riboque |
| 1999 | Sporting Praia Cruz | FC Porto Real |
| 2000 | Inter Bombom | GD Sundy |
| 2001 | Bairros Unidos FC | GD Sundy |
| 2002/03 | Inter Bombom | Desportivo 1º de Maio |
| 2004 | Sport Operário e Benfica | UDESCAI |
| 2006/07 | Sporting Praia Cruz | UDAPB |
| 2009/10 | GD Sundy | Vitória Riboque |
| 2011 | Sporting do Príncipe | Vitória Riboque |
| 2012 | Sporting do Príncipe | Sporting Praia Cruz |
| 2013 | Sporting Praia Cruz | FC Porto Real |
| 2014 | UDRA | FC Porto Real |
| 2015 | Sporting Praia Cruz | Sporting do Príncipe |
| 2016 | Sporting Praia Cruz | Sporting do Príncipe |
| 2017 | UDRA | Sport Operário e Benfica |
| 2018 | UDRA | FC Porto Real |
| 2019 | Agrosport | Sport Operário e Benfica |
| 2021/22 | Sport Operário e Benfica | Desportivo 6 de Setembro |
| 2023 | Desportivo 6 de Setembro | Sport Operário e Benfica |
| 2024 | Agrosport | FC Porto Real |
| 2025 | Sport Operário e Benfica | Vitória Riboque |
| 2026 | Desportivo 1º de Maio | Desportivo 6 de Setembro |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/stp-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 1)

- **1998:** Sport Operário e Benfica 2-1 Vitória Futebol Club de Riboque (Final, rsssf:saotomechamp:73) final só na lista de campeões da RSSSF ("2-1"), sem data; mando desconhecido (a lista põe o campeão primeiro)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 14)

- **1975/76:** Sem 2ª fonte do campeão: as Wikipédias en, fr e pt começam em 1977 (a 1976/77), e a página de 2000 da RSSSF chama a de 2000 de "20th edition", conta que só fecha sem a 1975/76. Fica a lista da RSSSF, que a conta entre os 40 títulos ("includes 1975/76"; decisão 3 do escopo, opção A).
- **1992/93:** A Wikipédia pt põe o Operários campeão em 1992 e em 1993; para a RSSSF, a Wikipédia en e a fr não houve campeonato em 1991/92 (fica de fora). A nota da lista da RSSSF diz que algumas fontes dão o Praia Cruz campeão em 1992 e em 1997 (em 1997 ele ganhou a liga de São Tomé, mas o título não foi entregue).
- **1998:** O campeão (Sport Operário e Benfica) bate com a Wikipédia en e a fr; a final é a da lista da RSSSF.
- **2001:** Na 1ª mão (GD Sundy 0-2 Bairros Unidos FC) a página só dá "[Kabagema]" para os dois gols: o texto fica em gols_texto, sem autor por gol (não se sabe se ele fez os dois).
- **2004:** A final da edição de 2004 foi jogada em 16/04/2005 (o ano está escrito na página); a lista da RSSSF e as Wikipédias a chamam de 2004.
- **2009/10:** A Wikipédia pt rotula esta edição como 2009 (e diz que "2010 não houve"); a en e a fr, 2009-10. O campeão é o mesmo (GD Sundy).
- **2011:** O gol do Vitória Riboque na final vem sem autor ("[Artur (2); ?]").
- **2014:** O ogol tem a edição (76611), mas sem nenhum jogo: só a RSSSF.
- **2014:** O FC Porto Real aparece na página como "Desportivo Porto Real Nova Geração" (campeão de Príncipe); a lista da RSSSF chama o vice de "FC Porto Real": um clube só (decisão 9 do escopo, opção A).
- **2015:** O ogol tem a edição (100672), mas sem nenhum jogo: só a RSSSF.
- **2017:** O ogol tem a edição (130605), mas sem nenhum jogo: só a RSSSF.
- **2023:** O ogol dá a 2ª mão (Sport Operário e Benfica 1-1 Desportivo 6 de Setembro, 6-5 nos pênaltis para o 6 de Setembro) com a data 0000-00-00: casado pelo par de clubes; fica a data da RSSSF (04/11/2023).
- **2024:** 2ª mão da final (Agrosport 2-1 FC Porto Real): a RSSSF dá 23/10 e o ogol, 26/10; fica a da RSSSF. O ogol chama o Agrosport de "Monte Café".
- **2026:** 2ª fonte do campeão: o palmarès do artigo da Wikipédia em francês ("Desportivo Primeiro de Maio"); a lista do artigo em inglês vai até 2025.

### Identidade dos clubes

Regras em `coleta/stp-1/clubes_stp.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de São Tomé e Príncipe: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Vitória Riboque", "Sporting Praia Cruz", "UDRA").
- A RSSSF põe a ilha entre colchetes ou parênteses depois do nome ("Inter Bom-Bom [São Tomé]", "Operários (Príncipe)");
  o ler_rsssf troca os colchetes por parênteses e o clube() tira os parênteses do fim quando a regra não os usa. A região
  é a ilha (São Tomé ou Príncipe).
- Os que mudaram de nome ou têm vários nomes são um só (decisão 9 do escopo, opção A; a lista da RSSSF soma os títulos
  sob um nome só):
  - GD Sundy = Futebol Clube Sundy (1978/79, 1979/80) = Grupo Desportivo da Roça Sundy = Desportivo (de) Sundy = FC
    Sundy ("NB: FC Sundy aka Desportivo da Roça Sundy", 2009/10) = Sundy Futebol Clube;
  - FC Porto Real = Futebol Clube Porto Real = Desportivo Porto Real = Desportivo Porto Real Nova Geração (2014, o
    campeão de Príncipe; a lista chama esse mesmo vice de "FC Porto Real");
  - Sport Operário e Benfica = Os Operários = Grupo Desportivo "Os Operários" = Operários (do Príncipe) = Operário =
    Desportivo Operários (a lista soma os 6 títulos, de 1989/90 a 2025, sob "Sport Operário e Benfica");
  - Andorinha SC = Andorinha Sport Club = Andorinhas Sport Clube (o campeão de 1983/84 na lista; Ponta Mina);
  - Bairros Unidos FC = Bairros Unidos FC (Caixão Grande) = Caixão Grande (a Wikipédia en, 1996);
  - Desportivo 6 de Setembro = Desportivo Militar 6 de Setembro (1987/88, 2026) = 6 de Setembro;
  - Agrosport = Agrosport (Monte-Café) = Agro-Sport = Monte Café (o nome do ogol);
  - Inter Bombom = Inter FC de Bombom = Inter Bom-Bom = Inter FC (Bom Bom);
  - UDRA = União Desportiva Rei Amador; UDESCAI = União Desportiva Sardinha (e) Caça de Água Izé; UDAPB = União
    Desportiva Aeroporto, Picão e Belo Monte.
- O "Grupo Desportivo dos Operários" de São Tomé (a liga da ilha de São Tomé em 1981/82 e 1983/84) é outro clube que o
  Sport Operário e Benfica de Príncipe; não joga a fase nacional.
- Nomes do ogol: "Sp. Praia Cruz", "Sp. do Príncipe", "Monte Café" (o Agrosport), "Operários", "GD 1º de Maio",
  "6 De Setembro".
- Nomes que outro pacote já usa para outro clube ganham uma forma distinta: "CD Guadalupe" (o Guadalupe da Costa Rica,
  crc-1), "Santana FC" (o Santana do Amapá, bra-ap-1), "Desportivo 1º de Maio" (o 1º de Maio de Angola, ang-1).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial (1935 a 1974), os anos sem disputa (1982/83, 1986/87, 1991/92, 2002, 2005, 2006, 2008 e 2020), 1997 (o Praia Cruz ganhou a liga de São Tomé, houve recurso do Vitória e o título não foi entregue), as ligas das ilhas, a Taça Nacional, a Supertaça e os torneios.
- **Edições sem jogos** (13): 1975/76, 1976/77, 1977/78, 1978/79, 1980/81, 1985/86, 1987/88, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95, 1996.
- **Décadas com menos da metade dos gols com autor:** nenhuma.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1975/76 a 1978/79, 1980/81, 1985/86, 1987/88, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95 e 1996 só com o campeão (13 edições; o vice da lista em 1978/79 e 1980/81, só com "bt"): a RSSSF não tem a final (não há página, ou a página só traz os campeões das ilhas ou a liga de São Tomé). 1998 só com a final da lista (2-1), sem data e sem o mando. Fonte que resolveria: o arquivo da Federação Santomense de Futebol ou a imprensa de São Tomé.
- Decisões do Guilherme (24/12, opção A em todas): a era colonial (1935 a 1974) fora; só a fase nacional, sem as ligas das ilhas; 1975/76 (experimental) dentro, sem jogos; 1997 ("not awarded") fora; as 13 edições sem final só com o campeão; rótulos da RSSSF; 2009/10 com o 3-1 da final abandonada ("result stood"); 1998 com a final da lista, sem data; um clube só para os vários nomes de Sundy, Porto Real, Operários, Andorinha, Bairros Unidos, 6 de Setembro e Agrosport.
- Campeões a conferir: 1975/76 só na RSSSF (as Wikipédias en, fr e pt começam em 1977); a Wikipédia pt põe o Operários campeão em 1992 (sem disputa para a RSSSF, a en e a fr); a nota da RSSSF diz que algumas fontes dão o Praia Cruz em 1992 e em 1997.
- Datas e mando: 2004 com a final em 16/04/2005; 2024 com a 2ª mão em 23/10 (RSSSF) ou 26/10 (ogol); 1998 sem data e com o mando desconhecido. O ogol só tem as finais de 2013, 2016, 2018, 2019 e de 2021/22 a 2026 (18 jogos, todos casados).
- Artilheiros pela contagem dos gols com autor (2 gols ou mais, como nas Comores) em 12 anos: são os da final, não os da temporada. Autores dos gols em 91 dos 129 gols (em 2001, "Kabagema" para os dois gols da 1ª mão); cartões, nenhum.

## 10. Arquivos e comandos

Código em `coleta/stp-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato de São Tomé e Príncipe no ogol ("Liga São Tomé e Príncipe") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato de São Tomé e Príncipe para data/coleta/stp-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato de São Tomé e Príncipe, em inglês ("São Tomé and |
| `clubes_stp.py` | Identidade dos clubes de São Tomé e Príncipe: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de São Tomé e Príncipe (stp-1): de 1975/76 a 2026, como a lista de campeões da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional de São Tomé e Príncipe, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de São Tomé e Príncipe e grava o pacote em data/coleta/stp-1/pacote/ e o |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato nacional de São Tomé e Príncipe: o bloco da fase nacional (a final entre o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/cpv-1/outras_fontes.py; o ogol tem os jogos da final de São Tomé e |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia do campeonato de São Tomé e Príncipe: a lista de campeões do artigo da liga em inglês ("São Tomé and Príncipe |

- Fontes baixadas: `data/coleta/stp-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-stp-1/`.
- Pacote: `data/coleta/stp-1/pacote/`; relatório: `docs/coleta/stp-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/stp-1/baixar_ogol.py
python coleta/stp-1/baixar_rsssf.py
python coleta/stp-1/baixar_wikipedia.py
python coleta/stp-1/importar.py
python coleta/stp-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py stp-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

