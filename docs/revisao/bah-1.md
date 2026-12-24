# Revisão: Campeonato Bahamense (`bah-1`)

Data: 24/12/2026 (1ª revisão). Grupo BAH1. Pacote revisado: `970f7a5d` (22/12). **Não está no banco local nem no site.**

**Resumo.**
- Os 26 campeões batem com a Wikipédia en, que cita a BFA e o Nassau Guardian em três temporadas.
- O ogol, que a coleta usou só para os escudos, confere 255 de 267 jogos (7 dos outros 12 estão adiados no ogol).
- A identidade "apparently" do United FC ganha apoio da Wikipédia.
- Achados: 1 médio (artilheiro de 2000/01 pela contagem dos 3 gols da final, **BAH1-001**), 1 baixo e 2 `nao-e-erro`.

## Pacote
- 27 edições, 916 jogos (884 com placar), 29 clubes, 122 gols com autor: os números da ficha.
- Teste de carga: `bah-1: 27 edições, 916 jogos, 29 clubes novos -> OK`.
- Pontos: as 166 linhas completas fecham.
- Varredura (`revisao/BAH1/varredura.txt`): só os 7 casos do recado, mais "pontos fora de ordem" em 2013/14, 2016/17, 2018/19,
  2024/25 e 2025/26. São a D-02 ou a ordem da página:
  - 2013/14 segue a ordem da página: "teams ranked on points per match ratio";
  - 2024/25 segue a página: primeiro a Division 1 do playoff, depois a Division 2.

## A. Edições e títulos (BAH1-003, `nao-e-erro`)
- Wikipédia en: 26 de 26 iguais. Ela cita bahamasfa.com em 2015-16 e 2016-17 e o Nassau Guardian em 2017-18.
- De 1991/92 a 2002/03 a edição é só a final, como no escopo.
- 2020 está sem campeão e sem vice (D-31).
- 2014/15 e 2016/17 estão sem vice. Mas a classificação de 2014/15 põe o Lyford Cay em 2º sem ele ser o vice: é a ordem das
  tabelas dos grupos.

## C. Jogos (BAH1-004, `nao-e-erro`)
- ogol (saída em `revisao/BAH1/comparar_ogol.txt`):
  - 2017/18: 45 de 45 (o ogol não tem as datas);
  - 2022/23: 90 de 90;
  - 2008/09: 30 de 30, mais os 12 do Caledonia (BAH1-002);
  - 2011: 40 de 42;
  - 2011/12: 46 de 56. São 7 jogos adiados no ogol e 3 que casaram com datas muito distantes.
- Os jogos que faltam em 2009/10, 2015/16 e na 2ª fase de 2016/17 não estão no ogol: as edições do ogol desses anos estão vazias.

## D. Artilheiros
- **BAH1-001** (médio): o artilheiro de 2000/01 são os 3 autores da final (1 gol cada), pela "contagem dos gols com autor" de 1
  jogo. Vai contra o PAN1-007 e a D-75.
- A Wikipédia en tem artilheiros de 2008–09, 2010–11 e 2022–23 a 2024–25, uma fonte só cada.

## E. Clubes
- **United FC = JS Johnson United = Britam United:** a Wikipédia en liga os três nomes ao artigo United F.C., fundado em 1974.
  Isso reforça a identidade que a RSSSF dá como "apparently".
- **UWI:**
  - "University of the West Indies (Bahamas)" fica à parte do UWI de Barbados (brb-1) e do University of the Bahamas FC (ex-COB);
  - nenhum deles colide pela D-35.
- **BAH1-002** (baixa): o "Caledonia Celtic" do ogol (12 jogos de 2008/09) é o Caledonia FC: mesmas datas, adversários e
  placares. O recado dizia que nada os ligava.
- **Sem fonte nova:** IM Cubs x Bears e Future Titans x Future Stars.
- **Homônimos:** Boca FC, Future Stars e UWI levam "(Bahamas)".
- **País novo BAH:** sem bandeira (é do agente 1).

## F. Painel
- Não se aplica.

## Fontes
- RSSSF:
  - https://www.rsssf.org/tablesb/bahamachamp.html ;
  - bahama2014, bahama2025.
- Wikipédia:
  - https://en.wikipedia.org/wiki/BFA_Senior_League ;
  - https://en.wikipedia.org/wiki/United_F.C._(The_Bahamas) .
- ogol: cache da coleta em `data/cache/ogol-bah-1/`.
