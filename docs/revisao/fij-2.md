# Revisão: 2ª Divisão Fijiana (`fij-2`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo FIJ2. Revisei o pacote do commit 0c2fd677 ("Coleta Oceania: fase 3, sete segundas
divisões (fij-2, ncl-2, tah-2, van-2, sam-2, asa-2, tga-2)"). Achados com prefixo `FIJ2`: 11 no total, sendo 0 altos, 0 médios,
5 baixos abertos e 6 `nao-e-erro`.

**A fij-2 não está no banco nem no site.** O db/futebol.db não tem a competição, e
https://clubeanalitico.pages.dev/dados/fij-2.js devolve a página inicial. Nada desta revisão está no ar. O teste de carga passa
(`fij-2: 26 edições, 526 jogos, 9 clubes novos -> OK`).

**Resumo.** A fij-2 está boa:
- **acessos e coerência com a fij-1.** Nenhum clube está nas duas divisões no mesmo ano. Os campeões que subiram e os clubes que
  caíram da fij-1 batem ano a ano. Os nomes e as cidades são os da fij-1;
- **os cinco W.O. tirados da tabela.** Estão certos. A tabela que a própria federação publica, na mesma página dos jogos, conta
  esses jogos como o pacote. Só falta corrigir o texto da observação em dois deles (FIJ2-006);
- **2018, 2021 e a identidade de 2003.** Também estão certos. Uma fonte nova mostra que 2018 teve um triangular (FIJ2-003).

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 26 edições, 526 jogos, 17 gols com autor e 18 clubes.
- Varredura de tela adaptada ao pacote (`revisao/FIJ2/varredura_pacote.py`, cópia do LCA1; saída `varredura.txt`). Não achou clube
  contra ele mesmo, jogo repetido na mesma data nem campeão fora do 1º lugar. Os avisos que deu são todos esperados ou da fonte:
  - "jogou e não está na classificação" e "num_clubes": a classificação é só a da fase final (D-74), e as zonas estão em
    `tabelas_publicadas`;
  - "pódio x final" em 2006, 2007, 2009, 2010 e 2015: é a final de Viti Levu, não a final nacional;
  - "clube com 2 jogos no mesmo dia":
    - 2003: a RSSSF dá as rodadas 1 e 2 do playoff de Viti Levu em [Sep 13];
    - 2007 e 2010: são torneios de um fim de semana;
    - 2013: um dos jogos é o jogo extra;
    - 2023: data com "?" (**FIJ2-010**).

## A. Edições, campeões e acessos
- **Campeões e vices (FIJ2-002).**
  - De 2014 a 2026, os 12 anos com final ou playoff batem com a lista de vencedores das zonas da Wikipédia en ("Fiji Senior League").
    O vice é o outro finalista, e em 2019 é o 2º do quadrangular.
  - De 1985 a 2013, só a RSSSF tem os dados. A Wikipédia não cobre esses anos.
- **2018 (FIJ2-003).** O Nasinu é o campeão certo. A Fiji Village de 13/08 e de 21/08/2018 mostra que houve um triangular em ida e
  volta com o Lami e o Savusavu. Os jogos conhecidos são Nasinu 1-0 Savusavu, Nasinu 1-0 Lami e o 1-1 com o Lami que deu o acesso. A
  observação diz que a final "não é conhecida". Não dá para criar o vice, porque a ordem do Lami e do Savusavu não é conhecida.
- **2021.** O campeão sem final está certo: a nota da RSSSF diz que os times de Vanua Levu abriram mão do mata-mata. O Nasinu também
  subiu, mas fica fora da classificação de uma linha só (D-31), e a aba de participantes não vai mostrá-lo (**FIJ2-004**). A
  recomendação é não mexer até o painel calcular o `tem_acesso` por edição (TAH2-001).
- **Coerência com a fij-1 (FIJ2-001, `revisao/FIJ2/coerencia_divisoes.txt`).**
  - Nenhum clube está nas duas divisões no mesmo ano.
  - De 2014 a 2025, todo campeão está na fij-1 do ano seguinte. De 2003 a 2009 e em 2013 não está, porque perdeu a repescagem ou não
    houve acesso, como diz a observação.
  - Os 12 que caíram da fij-1 aparecem na fij-2 seguinte.
  - O Rewa de 1999 subiu como vice, mas a fij-2 não usa a situação "acesso", e por isso o painel deduz o acesso pela fij-1 do ano
    seguinte.

## B. Classificação e tabelas
- A classificação é a da última fase (D-74) e as zonas são tabelas publicadas. Os pontos fecham com o V/E/D.
- **Os cinco "awd" (FIJ2-005, `nao-e-erro`).** O script `revisao/FIJ2/tabelas_plataforma.py` lê a tabela que a plataforma da
  federação/OFC publica no mesmo HTML dos jogos.
  - Em 2019 (Vanua Levu), 2020 (Viti Levu) e 2025 (Vanua Levu), a tabela fecha linha a linha com os "awd" e não fecha com o placar
    de campo.
  - Três jogos têm o motivo na plataforma: dois "Forfeit" e o caso dos dois jogadores irregulares do Nadogo x Dreketi.
  - O Seaqaqa x Taveuni de 2025 e o Tailevu Naitasiri x Tailevu North de 2019 não têm motivo. Só a tabela conta 3-0. Em 2019 são a
    tabela da Wikipédia e a da RSSSF contra a matriz.
  - Nesses dois, a observação afirma "decidido fora de campo" (**FIJ2-006**, baixa).
- **2026 (FIJ2-007, `nao-e-erro`).** As 5 linhas que não fecham são uma divergência entre a tabela oficial (plataforma = RSSSF =
  Wikipédia) e os jogos (plataforma = matriz da Wikipédia). Não há uma 3ª fonte, e a escolha da coleta é defensável.
- Os resultados de todos os scripts estão em `revisao/FIJ2/tabelas_plataforma.txt`.

## C. Jogos
- **Matrizes da Wikipédia en de 2020, 2024 e 2026 (FIJ2-009, `revisao/FIJ2/comparar_wiki.py`, saída `.txt`):** 96 de 98 jogos
  iguais. Os 2 que não batem são erros da Wikipédia:
  - 2020 Rakiraki x Tavua: a Wikipédia dá o placar do intervalo;
  - 2020 Savusavu x Seaqaqa: a tabela da plataforma fecha com o 0-1 do pacote.
- **Quadrangular de 2019:** 10 de 12 jogos iguais. Os dois Navua x Lami estão com o mando trocado na Wikipédia, sem uma 3ª fonte.
- **Finais:** as de 2020, 2024, 2025 e 2026 são iguais às da Wikipédia, inclusive o 7-6 nos pênaltis de 2026.
- **Datas (FIJ2-010):** o "[Jun 24?]" de 2023 virou 24/06 e deixa o Taveuni com 2 jogos no mesmo dia.
- **Por década:** anos 1980 e 1990, 2000 e 2010 (15 jogos), só RSSSF; anos 2020, 98 jogos com a 2ª fonte.

## D. Artilheiros e autores
- Não há artilheiros no pacote. Os de 2026 têm duas fontes, a plataforma e a Wikipédia: 4 jogadores com 6 gols (**FIJ2-011**).
- Autores: 17 gols, só nos mata-matas da RSSSF.

## E. Clubes
- Os 18 clubes não colidem com nomes da fij-1 nem da fij-copa (`revisao/FIJ2/nomes_parecidos.txt`). Os 9 que estão na fij-1 têm a
  mesma cidade e a mesma região.
- **Identidade de 2003 (FIJ2-008, `nao-e-erro`).** A mesma página fiji03 tem o "Naitasiri" e o "Tailevu" como dois times da
  McIlwain Cup, e o "Tailevu Naitasiri" no jogo de 12/11 da Senior Division. A leitura da coleta está certa.
- Tailevu North = Northland Tailevu: confere com a Wikipédia ("Tailevu North F.C.", nome "Northland Tailevu").
- Escudos: os 9 clubes novos não têm escudo (pedido da coleta).

## F. Painel
- Não se aplica: a fij-2 não está no site.

## Fontes
- Wikipédia en: https://en.wikipedia.org/wiki/Fiji_Senior_League ; 2019_Fiji_Senior_League ; 2020_, 2024_, 2025_ e
  2026_Fiji_Senior_League. Cache em `data/cache/revisao/FIJ2/`.
- Fiji Village:
  - https://www.fijivillage.com/news/Nasinu-closer-to-getting-back-into-Premier-soccer-competition-5rks92/ (13/08/2018);
  - https://fijivillage.com/sport/Lami-soccer-playing-for-spot-in-Premier-competition-when-they-face-Nasinu-s29kr5 (21/08/2018).
- Plataforma da federação/OFC: a tabela que vem no HTML dos jogos (cache da coleta, `data/coleta/fij-2/plataforma/`).
- RSSSF (base da coleta): https://www.rsssf.org/tablesf/fiji03.html, fiji2021.html e fiji2023.html.
