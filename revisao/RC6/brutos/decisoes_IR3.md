# Perguntas ao Guilherme: reconferência do inventário, CAF e AFC (grupo IR3, 30/12/2026)

### IR3-D1 ANFA National League do Nepal: parte do nep-1 ou competição própria?

**Hoje:** `nep-nac-anfa-national-league` (2011-atual, divisão 1, intermitente) está na camada 3 da AFC (pos 47), logo depois
do nep-1 (Martyr's Memorial A-Division League), com a marca "aguarda decisão". A observação diz: fase nacional do 1º
nível, sem nível próprio, com os primeiros da A-Division e clubes de fora do vale; 3 edições (2011/12, 2015 e 2026, esta
abandonada); o campeão ia à AFC. O pacote nep-1 não a conta.

**Opções:**
- **A.** Competição própria: tirar a marca e coletar 2011/12 e 2015 (2026 abandonada). Como ela não tem nível próprio e é
  um torneio nacional à parte do campeonato da A-Division, passar para a camada 9 (outros torneios nacionais).
- **B.** Competição própria, mas na camada 3, logo depois do nep-1 (como está, só sem a marca).
- **C.** Parte do nep-1: os títulos de 2011/12 e 2015 passam a contar como campeonato nepalês, o que é um ajuste do
  pacote nep-1, e não coleta nova.

**Prova:** a RSSSF (https://www.rsssf.org/tablesn/nepalchamp.html) tem duas listas separadas, a Martyr's Memorial League
(com campeões em 2011 e em 2012/13) e a National League (2011/12 Nepal Police Club, 2015 Three Star Club, 2026 sem
campeão), e não diz qual delas é o título nacional. A en.wikipedia (https://en.wikipedia.org/wiki/Nepal_National_League)
diz que a "Martyr's Memorial A-Division League is still the highest level league in Nepal" (a infobox dá nível 1) e que
a edição de 2026 foi "Abandoned due to the ANFA-NSC crisis and FIFA suspension".

**Recomendação:** A. Pelas fontes, a C não se sustenta: nenhuma diz que a National League dava o título, e a A-Division
seguiu sendo jogada nos mesmos anos, com campeão próprio (o pacote nep-1 tem 2011 e 2012/13). Ela é um torneio nacional
à parte, com vaga continental, como uma copa. A camada 9 evita que uma linha de 2 edições sem nível próprio fique entre as
1ªs divisões.

**Ids:** nep-nac-anfa-national-league (achado INVA-023).

### IR3-D2 Linha partida com os anos que faltam em dois pedaços

**Hoje:** pela D-271, a linha da lista fica com os anos que faltam, e o guia (§3 e §7.6) diz que o `inicio` e o `fim`
dela já são só esses anos. Em 5 linhas da CAF e da AFC a parte ficou no meio, e a linha da lista continua com o período
inteiro: a Ligue de Football de Bangui (lista 1948-atual, parte 1968-2024 no cta-1), a Dhaka First Division League (lista
1915-2006, parte 1948-1991 no ban-1), a Maekel League (lista 2006-atual, parte 1994-2023 no eri-1), a Lesotho
Independence Cup (lista 1985-2019, parte 1999 no les-1) e os National Games do Laos (parte 2000 no lao-1). Só a
observação diz quais anos coletar, e o `ordem-de-importancia.csv` não tem a observação. Nas outras confederações há o
mesmo desenho (Liga Alef em Israel, Capital Premier e Central Federation na Nova Zelândia, Copa Perú).

**Opções:**
- **A.** Partir o resto em duas linhas da lista, cada uma com anos seguidos e o período no nome (ex.: "Ligue de Football
  de Bangui (1948-1967)", extinta, e a linha de hoje com inicio 2025). Quando o pedaço é de um ano só no meio (Lesoto
  1999, Laos 2000), fica uma linha e o guia diz que a observação dá o ano a pular.
- **B.** Uma coluna nova no `ordem-de-importancia.csv` (ex.: `anos_fora`, com "1968-2024: cta-1") que a coleta respeita.
- **C.** Manter e só corrigir o guia: "a linha partida pode ter um buraco; a observação diz os anos a pular".

**Prova:** `git show e7eb66540:docs/inventario/ordem-de-importancia.csv` (pos 180, 521, 338 e 107 da CAF e da AFC) e as
partes no `competicoes.csv`; os pacotes `data/coleta/cta-1`, `ban-1`, `eri-1`, `les-1` e `lao-1` (`edicoes.csv`: 52, 42,
17, 1 e 1 edições nos anos da parte); o GUIA-PARA-COLETA §3 ("inicio e fim já são só os anos que faltam coletar") e §7.6
("Colete só os anos da linha da lista").

**Recomendação:** A. A lista fica certa sozinha, como pede a D-271, sem depender de a coleta ler a observação (o mesmo
motivo da D-271 para não usar uma coluna nova). Nos casos de um ano só, a frase no guia basta.

**Ids:** cta-bgf-ligue-de-football-de-bangui, ban-dha-dhaka-first-division-league, eri-ma-maekel-league,
les-nac-lesotho-independence-cup, lao-nac-national-games-football-tournament (achados INVF-002, INVF-003, INVF-006,
INVA-008, INVA-011, IR3-N01).
