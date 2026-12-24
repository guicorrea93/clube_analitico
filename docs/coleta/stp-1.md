# Campeonato Santomense (1ª divisão) — coleta de dados

Gerado por `python coleta/stp-1/importar.py`. Pacote em `data/coleta/stp-1/pacote/`.

**Edições:** 40, de 1975/76 a 2026, como a lista de campeões da RSSSF depois da independência (`saotomechamp.html`, "since independence", "Number of Titles (40)"): todas com campeão. Rótulos como a lista: duas metades de 1975/76 a 1994/95 e em 2002/03, 2006/07, 2009/10 e 2021/22; ano civil no resto. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Decisões do Guilherme (24/12, opção A em todas):** a era colonial (1935 a 1974) fica de fora; só a fase nacional (a final entre o campeão da ilha de São Tomé e o de Príncipe), sem as ligas das ilhas; 1975/76 (a edição experimental, contada pela RSSSF entre os 40 títulos) entra, sem jogos; 1997 ("not awarded") fica de fora; as 13 edições sem jogo da fase nacional entram só com o campeão (e o vice, quando a lista o dá); rótulos da RSSSF; a final de 2009/10, abandonada aos 56' com 3-1, entra com o 3-1 ("result stood"); a final de 1998, que só está na lista, entra sem data; um clube só para cada grupo de nomes (FC Sundy = GD da Roça Sundy; FC Porto Real = Desportivo Porto Real Nova Geração; Os Operários = Sport Operário e Benfica; Andorinha = Andorinhas SC; Bairros Unidos = Caixão Grande; Desportivo Militar 6 de Setembro = Desportivo 6 de Setembro; Agrosport = Monte Café).

**Fora do pacote:** a era colonial (1935 a 1974), os anos sem disputa (1982/83, 1986/87, 1991/92, 2002, 2005, 2006, 2008 e 2020), 1997 (o Praia Cruz ganhou a liga de São Tomé, houve recurso do Vitória e o título não foi entregue), as ligas das ilhas, a Taça Nacional, a Supertaça e os torneios.

**Fontes:** RSSSF (lista de campeões, com o placar da final e o vice; a fase nacional das páginas de temporada, a final, de 1979/80 a 2026; 13 edições sem a final); ogol (Liga São Tomé e Príncipe: os jogos da final de 2013 a 2026, menos 2014, 2015 e 2017, para conferir data e placar); Wikipédia (a lista de campeões do artigo em inglês, de 1977 a 2025, e o palmarès do francês para 2026: 2ª fonte do campeão).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/stp-1/clubes_stp.py`.

**Regras:** o placar é o da RSSSF. A fase nacional não tem tabela: a classificação é calculada com os jogos (o campeão em 1º, o finalista em 2º; 2 pontos por vitória até 1994/95). A final de 2 jogos é decidida pelo agregado, pelo gol fora (2014) ou nos pênaltis (2023).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1975/76 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vitória Riboque | sem jogos (só o campeão) |
| 1976/77 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vitória Riboque | sem jogos (só o campeão) |
| 1977/78 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vitória Riboque | sem jogos (só o campeão) |
| 1978/79 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Vitória Riboque | sem jogos (só o campeão e o vice) |
| 1979/80 | 2 | 1 (1) | 6 | 6 | 0 / 0 | CD Guadalupe | mata-mata |
| 1980/81 | 2 | 0 (0) | 0 | 0 | 0 / 0 | CD Guadalupe | sem jogos (só o campeão e o vice) |
| 1981/82 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Sporting Praia Cruz | mata-mata |
| 1983/84 | 2 | 1 (1) | 3 | 3 | 0 / 0 | Andorinha SC | mata-mata |
| 1984/85 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Sporting Praia Cruz | mata-mata |
| 1985/86 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vitória Riboque | sem jogos (só o campeão) |
| 1987/88 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Desportivo 6 de Setembro | sem jogos (só o campeão) |
| 1988/89 | 2 | 1 (1) | 3 | 3 | 0 / 0 | Vitória Riboque | mata-mata |
| 1989/90 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sport Operário e Benfica | sem jogos (só o campeão) |
| 1990/91 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Santana FC | sem jogos (só o campeão) |
| 1992/93 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sport Operário e Benfica | sem jogos (só o campeão) |
| 1993/94 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Praia Cruz | sem jogos (só o campeão) |
| 1994/95 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Inter Bombom | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Bairros Unidos FC | sem jogos (só o campeão) |
| 1998 | 2 | 1 (1) | 3 | 0 | 0 / 0 | Sport Operário e Benfica | mata-mata |
| 1999 | 2 | 1 (1) | 6 | 6 | 0 / 0 | Sporting Praia Cruz | mata-mata |
| 2000 | 2 | 2 (2) | 8 | 8 | 0 / 0 | Inter Bombom | mata-mata |
| 2001 | 2 | 2 (2) | 8 | 6 | 0 / 0 | Bairros Unidos FC | mata-mata |
| 2002/03 | 2 | 1 (1) | 5 | 0 | 0 / 0 | Inter Bombom | mata-mata |
| 2004 | 2 | 1 (1) | 4 | 4 | 0 / 0 | Sport Operário e Benfica | mata-mata |
| 2006/07 | 2 | 1 (1) | 6 | 0 | 0 / 0 | Sporting Praia Cruz | mata-mata |
| 2009/10 | 2 | 1 (1) | 4 | 0 | 0 / 0 | GD Sundy | mata-mata |
| 2011 | 2 | 1 (1) | 3 | 2 | 0 / 0 | Sporting do Príncipe | mata-mata |
| 2012 | 2 | 1 (1) | 4 | 4 | 0 / 0 | Sporting do Príncipe | mata-mata |
| 2013 | 2 | 2 (2) | 5 | 5 | 0 / 0 | Sporting Praia Cruz | mata-mata |
| 2014 | 2 | 2 (2) | 4 | 4 | 0 / 0 | UDRA | mata-mata |
| 2015 | 2 | 2 (2) | 9 | 9 | 0 / 0 | Sporting Praia Cruz | mata-mata |
| 2016 | 2 | 2 (2) | 7 | 7 | 0 / 0 | Sporting Praia Cruz | mata-mata |
| 2017 | 2 | 2 (2) | 6 | 6 | 0 / 0 | UDRA | mata-mata |
| 2018 | 2 | 2 (2) | 7 | 0 | 0 / 0 | UDRA | mata-mata |
| 2019 | 2 | 2 (2) | 5 | 5 | 0 / 0 | Agrosport | mata-mata |
| 2021/22 | 2 | 2 (2) | 5 | 5 | 0 / 0 | Sport Operário e Benfica | mata-mata |
| 2023 | 2 | 2 (2) | 4 | 2 | 0 / 0 | Desportivo 6 de Setembro | mata-mata |
| 2024 | 2 | 2 (2) | 4 | 0 | 0 / 0 | Agrosport | mata-mata |
| 2025 | 2 | 2 (2) | 1 | 1 | 0 / 0 | Sport Operário e Benfica | mata-mata |
| 2026 | 2 | 2 (2) | 5 | 5 | 0 / 0 | Desportivo 1º de Maio | mata-mata |

## Conferência e correções, edição a edição

### 1975/76

- Sem 2ª fonte do campeão: as Wikipédias en, fr e pt começam em 1977 (a 1976/77), e a página de 2000 da RSSSF chama a de 2000 de "20th edition", conta que só fecha sem a 1975/76. Fica a lista da RSSSF, que a conta entre os 40 títulos ("includes 1975/76"; decisão 3 do escopo, opção A).
- edição experimental ("Championship Experimental Édition", "Campeonato Nacional Popular de Futebol"; "experimental competition" na lista), contada pela RSSSF entre os 40 títulos ("includes 1975/76"); a página (saotome76) só traz um jogo da liga de São Tomé e o campeão ("Winners: Vitória Futebol Club de Riboque"): sem jogos

### 1976/77

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1977/78

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1978/79

- a página (saotome79) só traz os campeões das ilhas (Vitória Riboque, de São Tomé, e FC Sundy, de Príncipe) e o campeão nacional; a lista dá só que o Vitória venceu o Sundy ("bt"), sem placar nem data: só o campeão e o vice

### 1979/80

- sem ocorrências

### 1980/81

- a página (saotome81) só traz os campeões das ilhas (CD Guadalupe e FC Porto Real) e o campeão nacional; a lista dá só que o Guadalupe venceu o Porto Real ("bt"), sem placar nem data: só o campeão e o vice

### 1981/82

- sem ocorrências

### 1983/84

- sem ocorrências

### 1984/85

- sem ocorrências

### 1985/86

- a página (saotome86) só traz o campeão de São Tomé, que é o campeão ("Champions Príncipe:" em branco): sem final conhecida

### 1987/88

- a página (saotome88) só traz o campeão de São Tomé, que é o campeão ("Champions Príncipe:" em branco): sem final conhecida

### 1988/89

- sem ocorrências

### 1989/90

- a página (saotome90) só traz a liga de São Tomé e a nota "Operários of Príncipe won the national championship": sem final conhecida

### 1990/91

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1992/93

- A Wikipédia pt põe o Operários campeão em 1992 e em 1993; para a RSSSF, a Wikipédia en e a fr não houve campeonato em 1991/92 (fica de fora). A nota da lista da RSSSF diz que algumas fontes dão o Praia Cruz campeão em 1992 e em 1997 (em 1997 ele ganhou a liga de São Tomé, mas o título não foi entregue).
- a RSSSF não tem a página da temporada: só o campeão da lista

### 1993/94

- a página (saotome94) só traz a liga de São Tomé (vencida pelo Praia Cruz): sem final nacional conhecida

### 1994/95

- a página (saotome95) só traz parte da liga de São Tomé (o Guadalupe a abandonou): sem final nacional conhecida

### 1996

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1998

- O campeão (Sport Operário e Benfica) bate com a Wikipédia en e a fr; a final é a da lista da RSSSF.
- a RSSSF não tem a página da temporada: a final (2-1) vem da lista de campeões, sem data e sem o mando (a lista põe o campeão primeiro)
- jogo acrescentado à mão — Sport Operário e Benfica 2-1 Vitória Riboque: final só na lista de campeões da RSSSF ("2-1"), sem data; mando desconhecido (a lista põe o campeão primeiro)

### 1999

- sem ocorrências

### 2000

- sem ocorrências

### 2001

- Na 1ª mão (GD Sundy 0-2 Bairros Unidos FC) a página só dá "[Kabagema]" para os dois gols: o texto fica em gols_texto, sem autor por gol (não se sabe se ele fez os dois).

### 2002/03

- a final foi em jogo único ("This season only one leg"); o campeonato de 2002 foi cancelado

### 2004

- A final da edição de 2004 foi jogada em 16/04/2005 (o ano está escrito na página); a lista da RSSSF e as Wikipédias a chamam de 2004.
- a final foi em jogo único ("This season only one leg"), em 16/04/2005

### 2006/07

- a final foi em jogo único ("This season only one leg")

### 2009/10

- A Wikipédia pt rotula esta edição como 2009 (e diz que "2010 não houve"); a en e a fr, 2009-10. O campeão é o mesmo (GD Sundy).
- a final foi abandonada aos 56', com 3-1, quando o Vitória saiu de campo; o resultado valeu ("result stood")

### 2011

- O gol do Vitória Riboque na final vem sem autor ("[Artur (2); ?]").

### 2012

- sem ocorrências

### 2013

- ogol: 2 jogos casados (edição 70871 do ogol, 2 jogos)

### 2014

- O ogol tem a edição (76611), mas sem nenhum jogo: só a RSSSF.
- O FC Porto Real aparece na página como "Desportivo Porto Real Nova Geração" (campeão de Príncipe); a lista da RSSSF chama o vice de "FC Porto Real": um clube só (decisão 9 do escopo, opção A).
- o UDRA foi campeão pelo gol fora de casa (2-2 no agregado)

### 2015

- O ogol tem a edição (100672), mas sem nenhum jogo: só a RSSSF.

### 2016

- ogol: 2 jogos casados (edição 112464 do ogol, 2 jogos)

### 2017

- O ogol tem a edição (130605), mas sem nenhum jogo: só a RSSSF.

### 2018

- ogol: 2 jogos casados (edição 130604 do ogol, 2 jogos)

### 2019

- ogol: 2 jogos casados (edição 148609 do ogol, 2 jogos)

### 2021/22

- ogol: 2 jogos casados (edição 175346 do ogol, 2 jogos)

### 2023

- O ogol dá a 2ª mão (Sport Operário e Benfica 1-1 Desportivo 6 de Setembro, 6-5 nos pênaltis para o 6 de Setembro) com a data 0000-00-00: casado pelo par de clubes; fica a data da RSSSF (04/11/2023).
- o Desportivo 6 de Setembro foi campeão nos pênaltis (6-5), depois de dois empates de 1-1
- ogol: 2 jogos casados (edição 184244 do ogol, 2 jogos)

### 2024

- 2ª mão da final (Agrosport 2-1 FC Porto Real): a RSSSF dá 23/10 e o ogol, 26/10; fica a da RSSSF. O ogol chama o Agrosport de "Monte Café".
- ogol: 2 jogos casados (edição 187296 do ogol, 194 jogos)

### 2025

- ogol: 2 jogos casados (edição 195754 do ogol, 188 jogos)

### 2026

- 2ª fonte do campeão: o palmarès do artigo da Wikipédia em francês ("Desportivo Primeiro de Maio"); a lista do artigo em inglês vai até 2025.
- ogol: 2 jogos casados (edição 207868 do ogol, 194 jogos)

