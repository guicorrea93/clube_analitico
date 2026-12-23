# Revisão: Cook Islands Cup (`cok-copa`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo das copas pequenas da Oceania, prefixo `COKC`. São 11 achados: 2 médios, 7
baixos abertos e 2 `nao-e-erro`, mais 1 pergunta ao Guilherme (COKC-D1). Revisei o pacote do commit 960778f4 (16/12, "Coleta
Oceania: Cook Islands Cup (cok-copa); Vanuatu e Papua-Nova Guiné sem copa"), que é o último commit em
`data/coleta/cok-copa/pacote`.

**A cok-copa não está no banco nem no site.** O `db/futebol.db` não tem a competição. O endereço
https://clubeanalitico.pages.dev/dados/cok-copa.js devolve a página inicial. Nada desta revisão está no ar.

**Resumo.** Os títulos estão certos:
- os 45 campeões batem com a Wikipédia de, que a coleta não usou (44 de 44: ela não tem 1950 nem 2026);
- 7 finais e 9 semifinais de 2010 a 2024 batem com o Cook Islands News, fonte nova, em placar e vencedor.

Os problemas:
- **2011.** As duas semifinais estão como "W.O.", mas o jornal dá os placares: 4-0 e 5-1 (COKC-001);
- **1984.** A final da copa é o mesmo jogo da final da Round Cup, que está na cok-1 (COKC-003, pergunta COKC-D1);
- **detalhes.** O "bt" foi gravado como W.O. (COKC-002). Há datas a acertar ou completar (COKC-004, 005 e 007), um autor de gol
  (COKC-006), a classificação das edições sem fases (COKC-008) e a ficha gerada com campos vazios (COKC-009).

## Pacote
- **Números.** Os da ficha batem com os CSVs: 45 edições (17 sem jogos), 104 jogos (95 com placar), 384 gols, 8 clubes, 0
  artilheiros e 0 cartões.
- **Teste de carga.** `testar_carga.py` dá "45 edições, 104 jogos, 0 clubes novos -> OK".
- **Varredura.** Usei a varredura de tela adaptada ao pacote: `revisao/COKC/varredura_pacote.py`, cópia da LCA1, com saída em
  `revisao/COKC/varredura.txt`. Ela não achou clube contra ele mesmo, jogo repetido na mesma data, clube com 2 jogos no dia nem
  campeão fora do 1º lugar. Os avisos que deu:
  - "pontos != V*2+E": a edição não tem `pontos_vitoria`, e a varredura supõe 2 por vitória. A classificação usa 3. Está certo;
  - "pontos fora de ordem" em 2017 e 2023: é a ordem pela fase alcançada (D-02). Está certo;
  - "mesmo mando duas vezes" em 2016: é a final abandonada e o jogo repetido. Está certo;
  - "jogou e não está na classificação" em 2000, 2001 e 2004: ver COKC-008.

## A. Edições e títulos
- **Campeões.** A Wikipédia de ("Cook Islands Cup") dá 44 de 44 iguais. A en, que a coleta usou, também bate. As duas copiam a
  lista da RSSSF; a de soma 2 títulos ao Titikaveka porque começa em 1978.
- **Vices.** Só têm 2ª fonte de 2010 em diante.
  - Cook Islands News, que a coleta não usou: finais de 2010 (2-2, 4-3 pên.), 2011 (1-0), 2016 (abandonada e repetida), 2017
    (2-1), 2020 (2-1, citada em 18/12/2021), 2022 (1-1; o "6-4" do jornal é a soma com os pênaltis, COKC-011) e 2024 (3-3, 4-3
    pên.). Todas iguais;
  - finais anteriores a 2010: só a RSSSF.
- **1984 (item 7 do recado).** A página cook84 tem "Final: Titikaveka 6-1 Arorangi" na Round Cup e, logo abaixo, "Cup Final
  1984: Titikaveka 6-1 Arorangi". É provavelmente um jogo só, e ele já está na cok-1 (**COKC-003**, pergunta COKC-D1).
- **2025 (item 7 do recado).** A Wikipédia en "2025 Cook Islands Cup" está marcada "refimprove" e cita só a RSSSF. Os jogos que
  ela dá são os da copa feminina (RSSSF cook-wom2025). Fica a RSSSF, como a coleta fez (**COKC-010**, `nao-e-erro`).
- **2026.** Só a 1ª fase tem 2ª fonte: a Wikipédia en do Puaikura cita o Cook Islands News de 03/11/2026 com o 3-2 sobre o
  Titikaveka, igual ao pacote.

## B. Classificação e fases
- **Fases.** As fases estão na ordem certa (1ª fase, quartas, semifinal, final). A classificação segue a fase alcançada (D-02).
  O melhor perdedor de 2018 (Titikaveka) está nas semifinais. Está certo.
- **Edições sem fases (COKC-008).** As edições só com a final têm 2 linhas quando vêm da página do ano (1984, 1999, 2002, 2003,
  2007 e 2009). Não têm nenhuma quando vêm da lista (2000, 2001 e 2004). As 17 edições só com o campeão não têm linha.
- **Rebaixados.** Não se aplica a uma copa.

## C. Jogos, datas, prorrogação, pênaltis, W.O.
- **Amostra.** Conferi 16 jogos de 2010 a 2024 com o Cook Islands News: todos os placares e vencedores batem. Datas batem
  em 2011 (final 17/12), 2021 (semifinais 10 e 11/12, final 18/12) e 2022 (final 17/12).
- **Achados.**
  - **COKC-001** (média): semifinais de 2011 sem placar, como "W.O.". O jornal dá Tupapa 5-1 Takuvaine e Nikao 4-0
    Titikaveka;
  - **COKC-002**: o "bt" (vitória sem placar) foi gravado como "wo". O painel escreveria "W.O." nas finais de 1998/99 e 2007 e
    em 3 jogos de 2011. É o defeito comum CIV1-014/LCA1-007;
  - **COKC-004**: a final de 2016 foi abandonada num sábado, 17/12, aos 30 minutos (jornal, 2 matérias). A RSSSF diz 16/12;
  - **COKC-005**: datas que faltam e o jornal dá: semifinais de 2013 (06 e 07/12), final de 2013 (14/12) e final de 2017
    (16/12);
  - **COKC-007**: o jornal diz que a final de 2024 foi numa quarta-feira (18/12). A RSSSF diz 14/12. Falta uma 3ª fonte.
- **Prorrogação e pênaltis.** Estão nos jogos ("sem prorrogação" em 2010; pênaltis em 19 jogos). Os empates sem placar
  ("drw") estão no pacote como "emp", com os pênaltis (2011, 2017 e 2024).
- **Mando.** As finais no CIFA Complex são em campo neutro. O pacote segue a ordem da RSSSF, e o modelo não tem marca de campo
  neutro (ver TUVC-003).

## D. Autores e artilheiros
- **Autores.** Só em 4 finais, no `gols_texto`. Em 2011 o jornal dá o gol a Jonathon Rowe; a RSSSF, a Romeo Keu, que era o
  capitão (**COKC-006**).
- **Artilheiros.** Não há nenhum no pacote. Está certo pela D-75.

## E. Clubes
- **Lista.** Os 8 clubes são os da cok-1, com cidade e região iguais (`revisao/COKC/clubes_x_liga.py`, saída `.txt`).
- **Homônimos.** Nenhum em outro país, em todos os pacotes (`revisao/COKC/homonimos.py`).
- **Nomes de época.** Arorangi = Puaikura (1985 e 1998/99) e "Arorangi B" = Puaikura B. É a regra da cok-1. Está certo.

## F. Telas
- A competição não está no site, então não há tela a conferir.
- Pelo código do painel (`SEM_PLACAR` em `painel/index.html`), o "wo" aparece como "W.O." (COKC-002).
- **COKC-009**: a ficha `coleta/comum-oceania/documentacao/cok-copa.md` sai com o número de clubes e os pontos por vitória
  vazios. O bloco de identidade também sai vazio, porque procura `coleta/cok-copa/clubes_cok.py`, que não existe. Acontece nas
  5 copas deste grupo; o conserto é no `documentar.py`.

## Fontes
- **Novas (testadas):**
  - Cook Islands News (https://cookislandsnews.com/?p=<id>): matérias de 2011 a 2024; as de 2016 e 2017 só com o lead
    (paywall); cache em `data/cache/revisao/COKC/`, leitor `revisao/COKC/cin.py`;
  - Wikipédia de.
- **Já usadas pela coleta:** RSSSF e Wikipédia en.

## Perguntas ao Guilherme
- **COKC-D1:** a final de 1984 da copa é a mesma da Round Cup? Recomendação: a copa fica só com o campeão, sem o jogo (detalhe
  em `decisoes_COKC.md`).
