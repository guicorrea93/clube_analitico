# Revisão: Independence Cup de Tuvalu (`tuv-copa`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo das copas pequenas da Oceania, prefixo `TUVC`. São 5 achados: 1 médio, 2 baixos
abertos (1 da coleta, 1 do banco/painel) e 2 `nao-e-erro`. Não há pergunta ao Guilherme. Revisei o pacote do commit b11b18e3
(23/12, "Coleta Oceania: tah-2 2015/16-2016/17 e Independence Cup de Tuvalu (tuv-copa)"), o último em
`data/coleta/tuv-copa/pacote`.

**A tuv-copa não está no banco nem no site, e a tuv-1 também não.** O endereço
https://clubeanalitico.pages.dev/dados/tuv-copa.js devolve a página inicial. Nada está no ar.

**Resumo.** Para Tuvalu não há 2ª fonte independente. As páginas de clube da Wikipédia en citam a mesma lista da RSSSF e
erram em alguns anos (Tofaga: "1988" no lugar de 1998; Tamanuku: "2015" no histórico e 2005 nas honras). Conferi, então, o
pacote contra a lista e as páginas de temporada: está tudo igual. Os 4 pontos que a tarefa pediu:
- **"Vaitupu" de 2015 = Tofaga.** Pode ficar (TUVC-004): a própria RSSSF, na página de 2021, escreve "Vaitupu [Tofaga]".
- **2018 só pela lista.** Está certo e com o aviso (TUVC-005).
- **Mando das 17 finais tiradas da lista.** A coleta não inventou mando: pôs o vencedor à esquerda, como a fonte, e anotou "mando
  desconhecido". Mas o painel não tem como marcar campo neutro e contaria as 17 como vitórias do mandante (TUVC-003, para o
  banco/painel).
- **Artilheiro de 2020.** É de uma fonte só, contra a D-75, e a página se contradiz: os autores dão 6 gols ao Kelesoma
  (TUVC-001).

## Pacote
- **Números.** Os da ficha batem com os CSVs: 28 edições, 86 jogos (84 com placar), 333 gols, 8 clubes e 2 linhas de
  artilheiro.
- **Teste de carga.** "28 edições, 86 jogos, 8 clubes novos -> OK". Os 8 clubes são novos porque a tuv-1 ainda não está no
  banco.
- **Varredura.** Saída em `revisao/TUVC/varredura.txt`. Os avisos:
  - as 17 finais únicas sem classificação e as 4 edições só com o campeão, com 1 linha: é a regra da coleta;
  - 2018 com 1 linha para 8 clubes: o campeão só pela lista;
  - 2022 com 4 linhas para 7 clubes: os grupos sem placar ficaram fora.
  São escolhas do escopo, ditas na observação de cada edição.

## A. Edições e títulos
- **Lista.** Os 28 campeões e os 23 vices batem com a lista da RSSSF (tuvalucuphist). A contagem de títulos que separa as ilhas
  está na observação.
- **Ilha = clube.** O mapa é o do escopo a). A RSSSF tuvalu2021 confirma a correspondência: "Nukulaelae [Manu Laeva]",
  "Vaitupu [Tofaga]", "Nanumaga [Ha'apai United]", "Nukufetau [Tamanuku]", "Funafuti [Nauti]", "Nanumea [Lakena United]" e
  "Nui [Vaoloa]".
- **2015 (TUVC-004, `nao-e-erro`).** A tuvalu2015 da RSSSF não tem a copa. A dúvida do "All White (Vaitupu)" é da NBT Cup e está
  na observação.
- **2018 (TUVC-005, `nao-e-erro`).** A lista dá "Independence Cup 2018 Manu Laeva" e "Overall 2018 Manu Laeva". A tuvalu2018 tem
  só a 1ª rodada. É a lista da fonte com aviso (D-44).
- **2021.** A página dá "Funafuti 2-2 Nanumea [3-4 pen]"; a lista escreve ao contrário ("Nanumea 2-2 Funafuti [4-3 pen]"). É o
  mesmo jogo. O pacote segue a página e está certo.
- **2022.** A final de 2-0 tem o "also reported 1-0" na observação. Está certo.
- **Fora do escopo.** A "Knock-Out Cup" de 1980-2001 da mesma lista, a NBT Cup, a Christmas Cup e as copas de times B, Outer
  Islands e Overall. É o escopo aprovado em 23/12.

## B. Classificação e fases
- **Fases.** Edições com grupos: 2012 (2 de 4), 2013 (2 de 3), 2018 ("Pool A?" e "Pool B?"), 2020 (2 de 4), 2021 (4 + 3) e 2023
  (grupos "Taulaga"). Todas com semifinais e final, na ordem certa.
- **Classificação.** Segue a fase alcançada (D-02).
- **Tabelas.** As 28 linhas de `tabelas_publicadas.csv` (grupos de 2012, 2013, 2020, 2021 e 2023) fecham com os jogos (seção
  de conferência do relatório da coleta). Conferi à mão os grupos de 2020 e 2021: iguais.

## C. Jogos, datas, W.O.
- **Amostra.** Conferi com as páginas tuvalu2012, 2018, 2020 e 2021 os 45 jogos dessas edições: placar, data e mando iguais.
- **Datas.** São só as da página (nada de supor o 1º de outubro). As 16 finais da lista estão sem data, o que está certo.
- **W.O.**
  - os "awd" de 2012 (o Vaoloa e o Ha'apai United não compareceram) estão certos;
  - **TUVC-002:** as finais de 2020 e 2023 ("bt", vitória sem placar) estão como "wo", e o painel escreveria "W.O.".
- **Mando (TUVC-003, banco-painel).** Todas as 86 partidas são em Funafuti, e nas finais tiradas da lista o vencedor fica à
  esquerda. O cartão "Mando de campo" do painel e o "em casa/fora" da página do clube contariam essas finais como vitórias do
  mandante. Falta ao modelo uma marca de campo neutro.

## D. Autores e artilheiros
- **Autores.** Só em 2020, no `gols_texto`, como na tuv-1; eles batem com a página.
- **TUVC-001** (média): os artilheiros de 2020 (Kelesoma e Nathan, 5 cada) têm uma fonte só, contra a D-75. Além disso, os
  autores da mesma página dão 6 ao Kelesoma (19', 33', 48', 54', 47', 62') e 5 ao Nathan. A sugestão é tirar.

## E. Clubes
- **Lista.** Os 8 clubes da copa estão entre os 13 da tuv-1, com o mesmo cadastro.
- **Homônimos.** Nenhum em outro país.
- **Nomes de época.** "Manu Leava" = Manu Laeva; "Nanumanga A" = Ha'apai United.

## F. Telas
- A competição não está no site. TUVC-003 vem da leitura do `painel/index.html`.

## Fontes
- **Testadas:**
  - Wikipédia en: as páginas dos clubes e "Football in Tuvalu" copiam a lista da RSSSF; não servem de 2ª fonte;
  - RSSSF tuvalu2015, 2016, 2017, 2019 e 2024: não têm a copa;
  - Fenui News (un.int): não achei a edição de outubro de 2015.
