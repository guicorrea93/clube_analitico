# Revisão: Campeonato Anguilano (`aia-1`)

Data: 24/12/2026 (1ª revisão). Grupo AIA1. Pacote revisado: `56be6d25` (23/12). **Não está no banco local nem no site.**

**Resumo.**
- Os 26 títulos batem com a Wikipédia en, com duas exceções:
  - 1997/98 e 2004 estão com o Spartans International, como no pacote. A Wikipédia en dá esses títulos ao ALHCS Spartans, mas o
    artigo dele diz que o clube é de 2014, e o pacote está certo;
  - 2019, abandonada: a Wikipédia en dá o Kicks United campeão, sem fonte.
- As tabelas de 2020 e 2022 batem.
- São 3 achados, todos baixos: 2 abertos e 1 `nao-e-erro`.

## Pacote
- 27 edições, 653 jogos (652 com placar), 22 clubes, 12 gols com autor e 1 artilheiro: os números da ficha.
- Teste de carga: `aia-1: 27 edições, 653 jogos, 22 clubes novos -> OK`.
- Pontos: as 125 linhas completas fecham, menos 3 de 2000/01. É a pontuação 5-3-0, que o `edicoes.csv` não guarda
  (**AIA1-001**).
- Varredura (`revisao/AIA1/varredura.txt`): só os 14 casos do recado.

## A. Edições e títulos (AIA1-003, `nao-e-erro`)
- Wikipédia en: 24 de 26 com o mesmo nome. Ela cita a imprensa em 2009-10 (press release) e em 2016-17 (The Anguillian).
- 1997/98 e 2004: a en dá o título ao "ALHCS Spartan FC". O artigo desse clube diz que ele é a academia da escola Albena
  Lake-Hodge e está na categoria "fundados em 2014". O campeão é o Spartans International, como no pacote.
- 2019: na lista, a en dá o Kicks United, sem fonte. A página "2019 AFA Senior Male League" não tem campeão. Fica sem campeão,
  sem vice e sem pódio (D-31).
- 2021: o Roaring Lions é o campeão declarado, como na en.

## B. Classificação
- As tabelas de 2020 e 2022 batem com a Wikipédia en em 21 de 21 linhas (`revisao/AIA1/wiki_tabelas.txt`).
- **AIA1-001** (baixa): o `edicoes.csv` não tem `pontos_empate` nem `pontos_derrota`. A pontuação de 2000/01 (5-3-0) e a de
  1998/99 (3-2-1) ficam só na observação.

## C. Jogos
- Não há 2ª fonte de jogos: o ogol não tem a liga. As tabelas da Wikipédia (bloco B) conferem as campanhas de 2020 e 2022.

## D. Artilheiros
- **AIA1-002** (baixa): o artilheiro de 2010/11 (Glenville Allen, 14) vem só da RSSSF. Pela D-75, precisa de duas fontes.

## E. Clubes
- Spartans International e ALHCS Spartans: a separação tem apoio na Wikipédia (bloco A).
- O ALHCS Spartans Int'l, de 2017/18 em diante, é o mesmo cadastro do ALHCS Spartans, e o artigo de 2014 confirma.
- O homônimo do Attackers leva "(Anguila)". "Strikers FC" não colide, porque o de Cayman já leva o sufixo.
- País novo: AIA. Não tem bandeira (é do agente 1).

## F. Painel
- Não se aplica.

## Fontes
- RSSSF: https://www.rsssf.org/tablesa/anguillachamp.html , anguilla01 e anguilla2011.
- Wikipédia, com cache em `data/cache/revisao/AIA1/`:
  - https://en.wikipedia.org/wiki/AFA_Senior_Male_League ;
  - https://en.wikipedia.org/wiki/ALHCS_Spartan_FC ;
  - https://en.wikipedia.org/wiki/2019_AFA_Senior_Male_League ;
  - as páginas de 2020, 2021 e 2022.
