# Revisão: copa de Tonga (`tga-copa`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo das copas pequenas da Oceania, prefixo `TGAC`. São 6 achados: 2 médios, 3 baixos
abertos e 1 `nao-e-erro`, mais 1 pergunta ao Guilherme (TGAC-D1). Revisei o pacote do commit 5dd5645e (22/12, "Coleta Oceania:
copa de Tonga (tga-copa); fase 2 concluída"), o último em `data/coleta/tga-copa/pacote`.

**A tga-copa não está no banco nem no site.** O `db/futebol.db` não tem a competição. O endereço
https://clubeanalitico.pages.dev/dados/tga-copa.js devolve a página inicial. Nada está no ar.

**Resumo.**
- **Títulos.** Os 17 campeões batem com a lista de copas da RSSSF e com a Wikipédia en, que copia a lista. Ficam de fora 1989 e
  1999, que vêm das páginas do ano, como o escopo aprovou. Fora a federação (2011 e 2024/25), não achei fonte independente.
- **Achados médios.**
  - 2020: o jogo das oitavas dá a vaga ao Lotoha'apai, mas o Nukuhetulu é quem segue no torneio (TGAC-001, pergunta
    TGAC-D1);
  - 2011: o 4-3 da final é, pela federação, a disputa de pênaltis (TGAC-002).
- **Achados baixos.** A data de 1988 está na página e não foi lida (TGAC-003). O "bt" foi gravado como W.O. em duas finais
  (TGAC-004). As edições só com o campeão estão sem linha na classificação (TGAC-005).

## Pacote
- **Números.** Os da ficha batem com os CSVs: 18 edições, 55 jogos, 292 gols e 32 clubes (21 da tga-1 e 11 novos).
- **Teste de carga.** "18 edições, 55 jogos, 11 clubes novos -> OK".
- **Varredura.** Saída em `revisao/TGAC/varredura.txt`. Os avisos:
  - "pontos fora de ordem" em 2020 (Nukuhetulu em 8º com 1 ponto, Lotoha'apai em 9º com 7): é a fase alcançada (D-02), mas
    mostra o TGAC-001;
  - 16º Halafuoleva x 17º Fasi moe Afi: é a fase alcançada. Está certo;
  - as finais únicas sem classificação e 2009 sem campeão (D-31): está certo.

## A. Edições e títulos
- **Campeões.** RSSSF tongacuphist e Wikipédia en "Tonga Cup": 1981-1988, 1994, 1998, 2002, 2003, 2011, 2020 e 2025 iguais.
- **1989 e 1999 (item 7 do recado).** A lista diz "not known" e a Wikipédia diz "not held". O pacote segue as páginas do ano: em
  1989 o Navutoka e, na tonga99, "Cup Final [Oct] Lotoha'apai SC 3-1 Navutoka". É o escopo aprovado. Sem 2ª fonte.
- **1998, duas copas (item 7 do recado).** A tonga98 tem a "Inter-club Knockout Championship" (Lotoha'apai) e a "Cup Final 1998
  Veitango 5-2 Halapili" ("Veitango" = Veitongo). A lista dá o Veitongo. A coleta seguiu a lista, como no escopo. Está certo.
- **2024/25 (item 7 do recado).** Nenhum jogo está também na tga-1, que tem só o campeão de 2025 (**TGAC-006**, `nao-e-erro`).
  A Wikipédia en "Nukuhetulu FC", que cita a TFA, dá ainda a semifinal Nukuhetulu 1-0 Veitongo, fora do pacote.

## B. Classificação e fases
- **Fases.** 2011: grupos (4, só a 1ª rodada), semifinais e final. 2020: grupos (2 de 11; só as rodadas 1 e 11 têm placar),
  oitavas, quartas, semifinais e final; as disputas de 5º a 8º e de 3º lugar ficam de fora, como no escopo. A ordem segue a
  fase alcançada (D-02).
- **TGAC-001** (média): em 2020, as oitavas põem o Lotoha'apai adiante, nos pênaltis por 5-4. Mas o Nukuhetulu joga as quartas,
  a semifinal de 5º a 8º e a disputa do 5º lugar, e a classificação o põe nas quartas. Pergunta TGAC-D1.
- **TGAC-005:** as 8 edições só com o campeão estão sem linha na classificação (a regra da D-31 na Oceania é uma linha).

## C. Jogos, datas, W.O.
- **TGAC-002** (média): a final de 2011 está como Marist 4-3 Lotoha'apai. A TFA (archives-285) diz que o Marist "proved too
  good at the penalty shoot out". A página não abriu hoje (erro de DNS); a coleta já a tinha lido e anotou a dúvida.
- **TGAC-003:** "6- 8-1988" está na tonga88, e a final de 1988 está sem data.
- **TGAC-004:** as finais de 1985 e 2002, que a RSSSF dá como "bt", estão como "wo". O "w/o" de 2009 é W.O. de verdade e está
  certo.
- **1988.** O 3-3 em que a taça foi dada ao Ngele'ia está como "awd", sem placar, e a observação dá o 3-3. Aceitável.
- **Amostra.** Os 35 jogos de 2020 batem com a tonga2020: placar, pênaltis ("drw" como "emp", 3 jogos) e datas. O "awarded
  0-3 loss against both" está como "awd" sem vencedor. Está certo.

## D. Autores e artilheiros
- **Autores.** Só em 1994 (Uame Toluta'u 80') e 2024/25.
- **Artilheiros.** Não há nenhum. Está certo.

## E. Clubes
- **Lista.** São 21 clubes da tga-1 e 11 só da copa: 'Isileli Kapeta, Fua'amotu, Ha'amoko United B, Halatahi, Lapaha,
  Longolongo, Niu'aunofo, Palangi United, Toa ko Va'epopua, Toloa e Va'epopoa. Todos têm a região Tongatapu e a cidade vazia.
- **Times e nomes.** O Ha'amoko United B é time à parte. "Va'epopoa" e "Toa ko Va'epopua" ficaram separados porque jogaram a
  mesma rodada. "Houamkelikao" = Houmakelikao.
- **Homônimos.** Nenhum em outro país; "Marist (Tonga)" já leva o país.

## F. Telas
- A competição não está no site.

## Fontes
- **Já usadas pela coleta:** RSSSF, Wikipédia en e a federação (tongafootball.to).
- **Testada:** o site tongafootball.to não resolveu (DNS) hoje.
- **Sem resultado:** não achei outra fonte para 1981-2009.

## Perguntas ao Guilherme
- **TGAC-D1:** quem passou nas oitavas de 2020, o Lotoha'apai ou o Nukuhetulu? Recomendação: o Nukuhetulu, com os pênaltis
  invertidos e uma nota (detalhe em `decisoes_TGAC.md`).
