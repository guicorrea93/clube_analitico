# Revisão: Campeonato Maldívio (`mdv-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS25, prefixo MDV1. Revisei o pacote **do commit 114110dc** (30/12, parte 3 das
pendências de fonte), lido por `git show` e não do disco. O disco é igual ao commit. A liga não está no banco nem no site.

Achados com prefixo `MDV1`: 5 no total.
- 1 alto, 1 médio e 1 baixo abertos; 2 `nao-e-erro`.
- Pergunta ao Guilherme: 1 (MDV1-D1, a pergunta 3 da coleta).

**Resumo.**
- **Certo:**
  - os 24 campeões e 23 dos 24 vices;
  - os 14 rebaixados, edição a edição;
  - placares: 214 de 216 jogos iguais ao Soccerway (fonte nova) em 2018, 2019/20 e 2023. Os 2 diferentes são o TC x Eagles de 2018 e o placar dado de um awd.
- **Errado:**
  - 2018: o TC Sports x Club Eagles foi 4-4, não 3-4, e o vice é o Maziya. Há quatro fontes contra a RSSSF, uma delas o relato
    do jogo;
  - falta o artilheiro de 2025/26 (o transfermarkt é a segunda fonte);
  - 9 mandos de 2023 estão contra o ogol e o Soccerway.
- **Pode subir pelo 114110dc?** Depois da resposta à MDV1-D1. Ela muda o vice de 2018 (alto); o resto é pequeno.

## A. Edições e títulos
- **Campeões (24):** batem com a lista da RSSSF ("Dhivehi League" e "Dhivehi Premier League") e com a Wikipédia en. 2024 e
  2024/25 não houve liga, como o pacote.
- **Vices:** batem com a lista da Wikipédia en de 2015 em diante, menos 2018.
  - **MDV1-001 (alta; decisão MDV1-D1):** o jogo da última rodada foi 4-4:
    - o raajje.mv, no dia seguinte, descreve os 8 gols e dá "Maziya received second place with 38 points and Eagles received
      third with 36";
    - o Soccerway dá 4-4;
    - a caixa da Wikipédia dá 4-4;
    - a lista de vices da Wikipédia dá o Maziya.
    - A RSSSF dá 3-4, e a tabela dela é a soma dos resultados dela, não outra fonte.
    - Recomendo o 4-4 e o vice Maziya.

## B. Classificação e rebaixados
**Rebaixados, edição a edição, contra a página.** **MDV1-005 (`nao-e-erro`):** os 14 batem. Os pontos que pediam cuidado:
- os "Relegated" de 2002 a 2006 nas páginas são da Malé League, o qualificatório, e não da liga;
- 2011: "all clubs remain at former level";
- 2016: o Victory ficou na repescagem;
- 2017 e 2018: a liga é formada pela Malé League e pelo Minivan Championship;
- 2019/20: o Foakaidhoo e o Nilandhoo saíram "even though they survived relegation" (Wikipédia 2020-21);
- 2023: o Valencia e o Green Streets desistiram e voltaram em 2025/26.

**Ordem (D-263, D-268, D-295; RC5-597).** As temporadas com fase do título (2002 a 2008, 2011 a 2014, 2019/20) não têm isento.
Os eliminados só jogaram a 1ª fase. Nada muda.

## C. Jogos
- **Varredura:** `revisao/MDV1/varredura_pacote.py`, saída `varredura.txt`. Só "mesmo mando repetido" (233): os três turnos e
  o estádio único (esperado).
- **Soccerway** (`revisao/MDV1/comparar_soccerway.py`, fonte nova; a coleta achava que o arquivo do Soccerway não existia
  mais):
  - 2018: 73 de 73 iguais no placar, menos o TC x Eagles (MDV1-001). Há 9 mandos diferentes e 4 datas a um dia;
  - 2019/20: 81 de 87 iguais (as diferenças são awd e 2 mandos);
  - 2023: 56 de 56 iguais no placar.
- **MDV1-003 (baixa):** 2023, 9 jogos em que o ogol e o Soccerway dão o outro mando (todos os jogos são em Malé). A lista está
  em `revisao/MDV1/mando_ogol.txt`, saída de `revisao/MNG1/mando_ogol.py`: 525 jogos do ogol, 463 iguais. Em 2018 o ogol troca
  placar e mando juntos e não serve para o mando.
- **MDV1-004 (`nao-e-erro`):** o Eagles x Maziya de 2023 é 0-1, como a RSSSF. O Soccerway também dá 1-0 ao Maziya; o 0-0 do
  ogol está errado. Das "4 caixas de 2018" fechadas pela D-266, 3 ficam com a RSSSF e 1 muda (MDV1-001).

## D. Gols e artilheiros
- 2009 (Ali Ashfaq, 25 pela soma, D-253): certo.
- **MDV1-002 (média):** 2025/26. O transfermarkt (MLD1, 25/26) dá o Sergio Mendigutxia 1º com 12, e a Wikipédia também: são
  duas fontes que se conferem. A soma (96% dos gols) empata o Mohamed Naim com 12, mas ele só tem a Wikipédia.
- 2023 (Ahmed Rizuvan, 22 na soma e 23 na Wikipédia) continua com uma linhagem só. A página do transfermarkt de 2023 mostra a
  temporada atual, não a de 2023.

## E. Clubes
- Nenhum clube das Maldivas no banco, nenhum homônimo nos outros pacotes.
- As identidades "a confirmar" (Thoddoo = Kalhaidhoo ZJ; Mahibadhoo ZG = ZJ) foram fechadas pela D-266. Aceito.

## F. Painel
- Não se aplica: a liga não está no banco nem no site.

## Fechados por falta de prova (D-266)
- **Não aceito** o da parte "Soccerway: o arquivo antigo não existe mais": o Soccerway tem 2018, 2019/20 e 2023 no endereço
  novo (MDV1-001, MDV1-004).
- O Victory de 2014 e o ano 2000 ficam.

## Perguntas ao Guilherme
- **MDV1-D1:** 2018, TC Sports x Club Eagles 3-4 (RSSSF) ou 4-4 (raajje.mv, Soccerway, Wikipédia)? Com o 4-4, o vice passa ao
  Maziya. Recomendação: **B, 4-4 e vice Maziya**. O texto completo está em `decisoes_MDV1.md` no SCRATCH.

## Arquivos
- Scripts em `revisao/MDV1/`: `comparar_soccerway.py`, `mando_ogol.txt`, `varredura_pacote.py` (e `varredura.txt`),
  `baixar.py`.
- Usados também: `revisao/MNG1/tabelas_rsssf.py` e `mando_ogol.py`.
- Cache: `data/cache/revisao/MDV1/` (Soccerway, raajje.mv, transfermarkt).
