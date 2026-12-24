# Segunda Divisão Tonganesa (`tga-2`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/tga-2/pacote/`, do código `coleta/tga-2/` e do relatório `docs/coleta/tga-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 6, de 2009 a 2023; 0 sem jogos.
- **Jogos:** 61 (57 com placar); **gols:** 228; **gols com autor:** 6 (3%); **cartões:** 0.
- **Clubes:** 35; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 5 edições; **tabelas publicadas guardadas para conferência:** 33 linhas.
- **No banco:** ainda não; **último commit do pacote:** 66d93b53.
- **Observação da competição:** 2º nível da TFA Major League (clubes de Tongatapu), com o nome de cada ano: First Division (2009, 2010/11), Division 1 (2013/14), Division I (2019) e Division II (2021, 2023). Só os anos com acesso documentado e com o campeão ou com jogos: 6 edições, quase todas com parte dos jogos (2013/14 sem campeão). Os segundos times dos clubes da 1ª divisão são clubes à parte ("Longoteme B").

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
2ª divisão de Tonga (tga-2): o 2º nível da TFA Major League, em Tongatapu (a federação só organiza clubes ali), nos anos
com acesso documentado e com o campeão ou com jogos. Grava o pacote em data/coleta/tga-2/pacote/ e o relatório em
docs/coleta/tga-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, escopo A, com as recomendações das decisões menores): 6 edições, uma competição só com o
nome de cada ano:
- 2009: First Division (a RSSSF tem a última rodada e os 3 primeiros; o campeão Longoteme foi ao playoff de acesso com o
  último da Premier, sem resultado);
- 2010/11: Spare-Parts Zone Major League First Division (12 clubes; a 6ª rodada, o 3º lugar e a final); o Veitongo campeão
  é o clube da vila, separado do Lotoha'apai United (como na tga-1), embora a RSSSF ache que é o "Loto Ha'apai";
- 2013/14: Division 1 em dois grupos, sem campeão (D-31), com as tabelas parciais de 26/10 e os jogos da 5ª rodada;
- 2019: Division I (tabela final só com o saldo, quartas, semifinais e final; Nukuhetulu e 'Ahau subiram);
- 2021: Division II da 2ª etapa (Stage II) da TFA Major League (grupo completo e playoff; o Nukuhetulu subiu);
- 2023: Men's Division II, só a final, pelo site da federação (Ha'amoko 4-2 Longoteme; o Ha'amoko subiu).
Ficam fora: 2015 e 2022 (sem campeão e sem jogos), 2006 (não se sabe qual divisão é a 2ª), os anos 1970-2002 (o "B Grade"
e a "Second Division" misturam segundos times e clubes; quase só o campeão), as divisões de baixo (Second Division de
2009, Division III de 2021), a 1ª etapa (Stage I) de 2021 (24 clubes de todas as divisões juntos, para separar as
divisões) e os playoffs de acesso sem resultado.

Clubes: os nomes da tga-1 (coleta/tga-1/clubes_tga.py) e da tga-copa; os segundos times à parte, com "B" (o "(2nd)" da
RSSSF em 2019; em 2010/11, os clubes cujo 1º time jogava a Premier Division na mesma temporada: Kolofo'ou, Manuka,
Longoteme e Ha'amoko); "Navutoka Punjas" = Navutoka (o nome do patrocínio); "Warlord(s)" (2013/14) = Ngele'ia (Ngele'ia
Warlords, como na tga-1); "Houmakelikao Steeler(s)" e "Houmakelikao Zion" (2019), os dois times da vila, separados entre
si e do Houmakelikao; "Hihifo Young Stars" separado do Hihifo Gents (= Fahefa).

Fontes: RSSSF (as páginas da tga-1, data/coleta/tga-1/rsssf/: tonga09, tonga2011, tonga2014, tonga2019, tonga2021),
federação (tongafootball.to, a final de 2023, lida pelo web.archive.org: data/coleta/tga-2/tfa/) e Oceania Football Center
(2019: semifinais e campeão, para conferir). Leitor comum: coleta/comum-oceania/rsssf_oce.py ("bt"/"lt"/"drw"
convertidos antes, como na tuv-1; os apóstrofos dos nomes trocados por um sinal neutro durante a leitura, porque o leitor
comum toma "Fua'amotu" e "Ahau'" por minuto).

Uso: python coleta/tga-2/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 1.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (5): 2009, 2010/11, 2013/14, 2019, 2023.
- **Edições com menos jogos que o esperado:** 2019 (7 de 97), 2021 (35 de 36).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000s | 1 | 2 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 3 | 23 | 35% | 0% | 57% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 2 | 36 | 100% | 0% | 78% | 3% | 0% | 0% | 4% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2009: sem a informação (só o campeão ou só a final)
- 2010/11: 12 clubes
- 2013/14: 15 clubes
- 2019: 10 clubes
- 2021: 8 clubes
- 2023: sem a informação (só o campeão ou só a final)

**Pontos por vitória:**

- 2009 a 2010/11: não se aplica (mata-mata ou sem tabela)
- 2013/14 a 2021: 3
- 2023: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 2009: First Division <ano>
- 2010/11: Spare-Parts Zone Major League First Division <ano>
- 2013/14: TFA Major League Division 1 <ano>
- 2019: Division I <ano>
- 2021: TFA Major League <ano> (Division II)
- 2023: TFA Major League Men's Division II <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2009: jogos incompletos: pontos corridos
- 2010/11: jogos incompletos: fase regular + 3º lugar + final
- 2013/14: jogos incompletos: fase de grupos (2 grupos); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2019 a 2021: jogos incompletos: fase regular + quartas de final + semifinais + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2023: jogos incompletos: só a final

**Fases e grupos de cada edição com mais de uma fase:**

- 2010/11: Fase regular (liga); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Fase regular (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: Fase regular (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 4 edições
- federação: 1 edições

**Observações das edições:**

- 2009: First Division, o 2º nível; a RSSSF tem só a última rodada (20/06: 2 jogos; o jogo adiado Vaolongolongo x Ha'amoko United ficou sem resultado) e os 3 primeiros, sem os números; o campeão Longoteme foi ao playoff de acesso e descenso com o último da Premier Division ('Ahau), sem resultado na RSSSF; a RSSSF só tem parte dos jogos (2, da última rodada) e os 3 primeiros
- 2010/11: 12 clubes; fase regular e mata-mata, com a final e o 3º lugar em 09/04/2011; os times de Kolofo'ou, Manuka, Longoteme e Ha'amoko são os segundos times (os primeiros jogavam a Premier Division na mesma temporada); a RSSSF acha que o Veitongo campeão é o Lotoha'apai ("presumably identical to Loto Ha'apai"), mas o Lotoha'apai jogava a Premier ao mesmo tempo: fica o Veitongo, o clube da vila (decisão da tga-1); a RSSSF só tem parte dos jogos (a 6ª rodada, o 3º lugar e a final; faltam as semifinais)
- 2013/14: Division 1 em dois grupos (Pool A com 8 clubes, Pool B com 7); sem campeão conhecido (D-31): a RSSSF tem só a 5ª rodada (26 ou 27/10/2013), um empate sem placar e as tabelas de 26/10; "Warlord(s)" = Ngele'ia (Ngele'ia Warlords); a RSSSF só tem parte dos jogos (a 5ª rodada e um empate sem placar) e as tabelas de 26/10
- 2019: Division I ("the second tier", Oceania Football Center): 10 clubes, turno e returno, e playoff dos 8 primeiros; o Nukuhetulu e o 'Ahau subiram; a tabela final só com o saldo de gols, e ela não fecha (uma derrota a mais que vitórias, número ímpar de empates, saldo total -6); o playoff sem datas (as semifinais antes de 23/11, pelo Oceania Football Center); a RSSSF só tem a tabela final da fase regular (só com o saldo) e o playoff, sem os jogos da fase regular
- 2021: a Division II da 2ª etapa (Stage II): 8 clubes (os perdedores das oitavas da 1ª etapa, com o Hihifo Young Stars no lugar do Fasi & Afi), turno único e playoff de todos; o Nukuhetulu subiu ("[P]" na RSSSF de 2022); fora a 1ª etapa (24 clubes de todas as divisões, que serviu para separar as divisões); as semifinais e a final só com o vencedor na RSSSF; a disputa do 3º lugar sem resultado (a RSSSF escreve "Marist - Marist")
- 2023: só a final, pelo site da federação (tongafootball.to, "Rising star scores hat-trick to win Ha'amoko the Men's Division II Competition 2023", lido pelo web.archive.org): Ha'amoko 4-2 Longoteme em 21/10/2023 no Loto-Tonga Football Centre; o Ha'amoko subiu para a Premier Division de 2024; a RSSSF não tem a 2ª divisão de 2023

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Nukuhetulu: 2
- Longoteme: 1
- Veitongo: 1
- Ha'amoko United: 1
- Sem campeão: 2013/14

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2009 | Longoteme | Ha'amoko United |
| 2010/11 | Veitongo | Popua |
| 2013/14 | — | — |
| 2019 | Nukuhetulu | 'Ahau |
| 2021 | Nukuhetulu | Ha'amoko United |
| 2023 | Ha'amoko United | Longoteme |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tga-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/tga-1/clubes_tga.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Tonga (tga-1): todos de Tongatapu (a ilha principal); cada grafia da RSSSF vira um clube, com a
vila (cidade) e a ilha (região).

Decisões aprovadas pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol):
- Lotoha'apai: um clube só, com o nome atual "Lotoha'apai United" (SC Lotoha'apai, Loto Ha'apai FC, Lotoha'apai SC,
  "Loto Ha'apai FC (Veitongo)" na lista de campeões: o clube é da vila de Veitongo, fundado em 1970); separado do Veitongo
  FC (os dois jogam a mesma liga em 2019, 2021-2023); o "Lotoha'apai Dragon" (2003) é outro clube;
- times da mesma vila: Kolofo'ou No.1 = Kolofo'ou e Kolofo'ou No.2 = Kolofo'ou B (o Kolofo'ou United, 1984-85, é outro
  clube); Veitongo A, No.1 e I = Veitongo (o II, 1977/78, seria o Veitongo B); Houmakelikao B e Navutoka B (1990) separados;
  Ha'ateiho No.1, Mu'a No.1, Peau Ma'a No.1 e Langi Leka No.1 (1970/71, Divisão A) = o clube (os No.2 jogavam a
  Divisão B, fora);
- Ngele'ia = "Ngele'ia (Kolofou)" = Ngele'ia FC = Ngele'ia Warlords; Navutoka = "Nautoka" (2002, 2003: erro de
  digitação); 'Ahau = Ahi 'o Ulakai = "Ahi 'o Ulakai (Ahau)" = Ahi-'o-Ulakai; Ha'amoko United = Ha'amoko United Youth
  (2013); Marist = Marist FC = Marist Prems ("Marist FC (Ma'ufanga)" na lista de campeões), separado do Folaha (Kauvai,
  "Folaha Marist Kauvai"); Fasi moe Afi = Fasi & Afi; Kolomotu'a = 'Ikale Kolomotu'a; Halafuoleva = Halafualeva;
  Fahefa = Hihifo Gents (2021);
- homônimos ganham o país entre parênteses: "Marist (Tonga)" (há um Marist nas Ilhas Salomão, sol-1) e "Satellite
  (Tonga)" (1985; há um Satellite FC na Costa do Marfim).

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 2º nível de Tongatapu nos anos com acesso documentado: 2009, 2010/11, 2013/14 (sem campeão, D-31, só as tabelas parciais de 26/10), 2019, 2021 e 2023 (só a final, pela federação).
- Identidades a confirmar: "Warlords" (2013/14) = Ngele'ia; "Houmakelikao Steelers" e "Houmakelikao Zion" (2019) separados do Houmakelikao; os "B" de 2010/11 (Kolofo'ou, Manuka, Longoteme, Ha'amoko), postos porque o 1º time jogava a Premier.
- A tabela de 2019 só traz o saldo e não fecha.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tga-2.md`):

- TGA2-001 (media) C W.O. (bt/lt) na final — 2021: RSSSF tonga2021 (linhas 354-362): "Longolongo lt Ha'amoko", "Marist lt Nukuhetulu", "Final [Dec 18] Nukuhetulu bt Ha'amoko": jogos disputados com placar desconhecido, não W.O. (os W.O. da mesma página vêm escritos "awd" 
- TGA2-002 (baixa) E cidades que faltam — 2019; 2021: RSSSF tonga2019 (linhas 125-136, tabela de participantes): "Fua'amotu - Fua'amotu - Tatakamotonga - Tongatapu"; "Longolongo - Nuku'alofa (City) - Kolomotu'a". O Ahonohou e os dois Houmakelikao ficam sem vila na própria p

## 10. Arquivos e comandos

Código em `coleta/tga-2/`:

| Arquivo | O que faz |
|---|---|
| `importar.py` | 2ª divisão de Tonga (tga-2): o 2º nível da TFA Major League, em Tongatapu (a federação só organiza clubes ali), nos anos |

- Fontes baixadas: `data/coleta/tga-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/tga-2/pacote/`; relatório: `docs/coleta/tga-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tga-2/importar.py
python coleta/tga-2/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py tga-2 <scratchpad>
python coleta/comum-oceania/documentar.py
```

