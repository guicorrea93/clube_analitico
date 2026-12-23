# Revisão: Promotion d'Honneur da Nova Caledônia (`ncl-2`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo NCL2. Revisei o pacote do commit 0c2fd677 ("Coleta Oceania: fase 3, sete segundas
divisões (fij-2, ncl-2, tah-2, van-2, sam-2, asa-2, tga-2)"). Achados com prefixo `NCL2`: 8 no total, sendo 0 altos, 2 médios,
3 baixos abertos e 3 `nao-e-erro`. Há 3 perguntas ao Guilherme (`decisoes_NCL2.md`).

**A ncl-2 não está no banco nem no site.** O db/futebol.db não tem a competição, e
https://clubeanalitico.pages.dev/dados/ncl-2.js devolve a página inicial. O teste de carga passa (`ncl-2: 21 edições, 1288 jogos,
28 clubes novos -> OK`). O NCL2-001 mexe também em dois clubes da ncl-1 e da ncl-copa: a ncl-1 já está no ar.

**Resumo.** Acessos e barragens estão certos. Os problemas estão nos clubes e em dois jogos:
- **campeão, acessos e barragens.** Nenhuma edição tem campeão, como pede o escopo (D-31). Os promovidos de 8 temporadas e os 7
  jogos de barragem batem com a Wikipédia fr. A coerência com a ncl-1 é boa;
- **AS Wet = AS Wetr (NCL2-001, decisão D1).** O "AS Wetr" da Super Ligue não é de Lifou: é o AS Wet da PH Sud, com outro nome;
- **jogo errado (NCL2-002).** O Thio Sport joga a PH Sud de 2007/08 num jogo marcado "[?]", mas estava na 1ª divisão;
- **vitória sem placar (NCL2-003).** 64 vitórias sem placar ("bt"/"lt") viraram W.O.;
- **identidades (D2 e D3).** O ES Nengone foi juntado ao CS Nengone sem prova. O Thuahaïck deve ficar separado.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 21 edições, 1.288 jogos, 108 clubes, 0 gols com autor, classificação vazia e o 1º de
  cada grupo nas tabelas publicadas.
- Varredura (`revisao/NCL2/varredura_pacote.py`, saída `varredura.txt`). Os avisos que deu:
  - "jogou e não está na classificação": é o esperado, porque a classificação é vazia;
  - "mesmo mando repetido" (62 casos):
    - 2026 (Lifou e Ouvéa): a RSSSF repete o mando, e as tabelas de Ouvéa e Maré fecham;
    - 2002-2009: são o jogo anulado ou adiado e o repetido.
    A lista está em `SCRATCH/RC6/NCL2/mando.txt`;
  - "2 jogos no mesmo dia" (SC Ponérihouen, 29/04/2006): um dos dois é "n/p".

## A. Edições, acessos e coerência com a ncl-1
- **Promovidos contra a Wikipédia fr (NCL2-007, `nao-e-erro`).** São as páginas das temporadas da Super Ligue: 2003/04, 2004/05,
  2016, 2017, 2019, 2020, 2022 e 2023, todas iguais. A 2003/04 da fr também confirma o Gaïtcha (2º da PH Sud em 2002/03) como
  promovido.
- **Coerência com a ncl-1 (NCL2-008, `revisao/NCL2/coerencia_divisoes.py`, sem a barragem).**
  - Só o Thio Sport de 2007/08 está nas duas divisões (**NCL2-002**, média). O jogo "AS Wet 2-0 Thio Sport [?]" não é da PH.
  - Quem entra na ncl-1 vem da PH, salvo os clubes das ilhas.
  - Quem sai da ncl-1 aparece na PH seguinte quando a PH tem tabela.
- 2003/04: a nota "ESN relegated" está na fonte, mas o ESN joga a PH Sud de 2004/05. Isso fica só na observação (não há classificação),
  e não registrei como achado.

## B. Classificação e tabelas
- A classificação é vazia por escopo. As tabelas dos grupos só têm o topo de 2003/04 a 2007/08, como diz a ficha.

## C. Jogos
- **Barragens (NCL2-007):** os 7 jogos de 2016, 2022 e 2023 batem com a Wikipédia fr em placar, mando e pênaltis.
- **NCL2-003 (baixa):** 64 jogos "bt"/"lt" foram gravados como W.O. É o defeito CIV1-014/LCA1-007, que vem do leitor comum.
- Não há outra fonte para os jogos da PH de 2002 a 2010. A amostra por década fica nas barragens (anos 2010 e 2020).

## E. Clubes
- **NCL2-001 (média, decisão D1).** As provas estão na RSSSF:
  - newcal08: "AS Wet [aka AS Wetr]" na PH Sud;
  - newcal2009 e newcal2010: "AS Wetr" na PH Sud, e o "AS Wetr 2" em Nouméa;
  - newcal2013: só o Ne Drehu e o Qanono têm a marca "[Lifou]";
  - newcal2016: "the two clubs des Iles... viz. SC Ne Drehu and Horizon Patho";
  - newcal2026: AS Wetr na PH Sud.
  O AS Wetr é da Grande Terre e é o AS Wet. O "ES Wetr" da liga de Lifou (2007/08-2009) é outro clube. A ncl-copa o põe no AS Wetr.
- **NCL2-004 (baixa, decisão D3).** O "ES Nengone" (PH Maré 2026) foi juntado ao "CS Nengone" da copa. A mesma página escreve os dois
  nomes. A recomendação é separar.
- **NCL2-005 (baixa, decisão D2).** O FC Thuahaïck e o SC Thuahaïck têm um só nome por ano, e a grafia muda de SC para FC em 2005/06,
  mas nenhuma fonte liga os dois. A recomendação é manter separados.
- **NCL2-006 (`nao-e-erro`).** O ESN e o Entente du Sud aparecem os dois na newcal2009, em divisões diferentes.
- Nomes iguais aos da ncl-1 e da ncl-copa (`revisao/NCL2/nomes_parecidos.txt`): nenhum caso novo além dos já decididos pela coleta.

## F. Painel
- Não se aplica: a ncl-2 não está no site.

## Perguntas ao Guilherme
1. **NCL2-D1** O AS Wet (PH Sud 2002/03-2010) e o AS Wetr (2013-2026) são um clube só, da Grande Terre? (rec.: A, sim; NCL2-001)
2. **NCL2-D2** O FC Thuahaïck (2008/09-2010) é o SC Thuahaïck da copa (2004-2005)? (rec.: A, manter separados; NCL2-005)
3. **NCL2-D3** O ES Nengone (PH Maré 2026) é o CS Nengone da copa? (rec.: A, separar; NCL2-004)

## Fontes
- RSSSF (base da coleta; páginas em `data/coleta/ncl-2/rsssf/` e `data/coleta/ncl-1/rsssf/`):
  https://www.rsssf.org/tablesn/newcal08.html, newcal2009, newcal2013, newcal2016 e newcal2026.
- Wikipédia fr (fonte nova):
  https://fr.wikipedia.org/wiki/Championnat_de_Nouvelle-Cal%C3%A9donie_de_football e as temporadas 2003-2004, 2004-2005, 2016,
  2017, 2019, 2021, 2022 e 2023. Cache em `data/cache/revisao/NCL2/`.
