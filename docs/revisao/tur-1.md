# Revisão — Campeonato Turco (`tur-1`)

4ª rodada, 03/12/2026. Grupo EUB. Ids TUR1-001 a TUR1-014.

**Resumo.** Campeões, vices e terceiros das 97 edições batem com a lista turca (oficiais = TFF: Galatasaray 26,
Fenerbahçe 19, Beşiktaş 16, Trabzonspor 7). Placares muito bons (2.823 de 2.826 contra o transfermarkt; 1.908 de 1.922
contra a Wikipédia turca). Os erros estão na era antiga (classificação de 1946 e 1945 da Millî Küme), em rebaixados
(1962/63), em 2 jogos com mando invertido por uma correção da coleta (2001/02) e em datas de 2002/03 e 2011/12.
Achados: 2 altos, 4 médios, 7 baixos e 1 `nao-e-erro`.

Fontes usadas (diferentes da coleta: ogol, RSSSF, Wikipédia en, football-data, ESPN): Wikipédia turca (lista de
campeões e matrizes das temporadas, que citam TFF e Mackolik), transfermarkt (temporada inteira, com datas), site
publicado. Pacote, banco e site têm os mesmos dados (o `tur-1.js` publicado é idêntico ao local).

## A. Edições e títulos

- **Conferido:** campeão, vice e 3º das 97 edições contra a [lista da Wikipédia turca](https://tr.wikipedia.org/wiki/Türkiye_futbol_şampiyonları_listesi)
  (Şampiyonası, Millî Küme, Federasyon Kupası e liga desde 1959). **97/97 certos.** 2025/26 = Galatasaray (26º título).
- As 27 edições do Şampiyonası e da Millî Küme entram como não oficiais (D-09/D-10): no site aparecem sem campeão,
  com a nota, e não contam no Pódio (conferido na tela `#historia/podio`). As duas Federasyon Kupası contam (Beşiktaş 16).
- 2010/11 (caso de manipulação): a TFF manteve o título do Fenerbahçe; o pacote também. Ok.
- **Kayseri** (pedido da coleta): a linhagem usada (o Kayserispor de 1966-2004 = Kayseri Erciyesspor) é a das
  Wikipédias tr e en → **TUR1-014 `nao-e-erro`**.
- Ficha gerada desatualizada (conta títulos não oficiais e diz que a era antiga "fica de fora"): **TUR1-013**.

## B. Classificação

- **Conferido:** ordem x pontos em todas as 97 edições (varredura), rebaixados de 66 temporadas contra a caixa de
  resumo da Wikipédia, 2011/12 (play-offs, pontos oficiais) e punições.
- **1946 (Millî Küme):** a tabela do grupo de Istambul foi misturada à final; Beşiktaş 1º com menos pontos que o
  Fenerbahçe, Vefa e Galatasaray com 0 jogos. **Alto, no ar: TUR1-001.**
- **1945 (Millî Küme):** Beykoz (23 pts) em 8º, abaixo de Karşıyaka (20) e Altınordu (21) → **TUR1-003**.
- **1962/63:** os 4 rebaixados (Vefa, Karagümrük, Yeşildirek, Şekerspor) sem a marca → **TUR1-002** (só no banco).
- **1963/64:** Karşıyaka (28) cai abaixo do Beykoz (27) sem explicação; motivo achado na Wikipédia turca
  (derrota por manipulação) → **TUR1-012**.
- 65 das 66 temporadas com rebaixados iguais à Wikipédia. Punições de 1988/89 (Samsunspor), 2009/10 (Ankaraspor)
  e 2022/23-2024/25 ok; os 342 jogos de 1988/89 e os 306 de 2009/10 batem com o transfermarkt (os 3-0 dados).
- `avisos-do-painel.md`: nenhum aviso para o `tur-1`.

## C. Jogos

- **Placares por década** (fonte que a coleta não usou):
  - Wikipédia turca (matriz, cita TFF/Mackolik), anos 1960 a 1990: 1960/61, 1965/66, 1970/71, 1975/76, 1980/81,
    1985/86, 1990/91 → **1.908 de 1.922 iguais**; as 14 diferenças são de 1960/61 e já estão explicadas pela coleta (a
    matriz turca copia a inglesa).
  - transfermarkt (temporada inteira): 1988/89, 1995/96, 2001/02, 2002/03, 2005/06, 2009/10, 2011/12, 2015/16, 2024/25
    → **2.823 de 2.826 iguais**.
  - Era antiga (1924-1958): sem fonte independente (só a Wikipédia en e a RSSSF, que a coleta usou). Não conferida.
- **Datas:** 2.785 de 2.826 iguais ao transfermarkt; quase todas as diferenças são de 1 dia. Erros reais (clube com 2
  jogos no mesmo dia): **TUR1-005** (2011/12, rodada 15) e **TUR1-006** (2002/03). Datas antes de 1988 sem fonte
  independente (o transfermarkt tem só alguns jogos dos anos 1960).
- **Correções da coleta (seção 7):** 6 conferidas. As 3 de 2005/06 e a de Kocaelispor x Samsunspor (2001/02) batem
  com o transfermarkt; as outras 2 de 2001/02 inverteram o mando → **TUR1-004**. O 4-1 de 2011/12 (Trabzonspor x
  Gaziantepspor) tem o transfermarkt do lado do 4-0 → **TUR1-007**.
- Varredura: nada de clube contra ele mesmo ou jogo repetido. Fases em inglês já estão no **PN4-013**; nomes de grupo em
  inglês ("Grupo de Black Sea", "Grupo de Red") → **TUR1-011**.

## D. Artilheiros

- 83 edições com artilheiro na lista turca: 65 iguais; 1998/99 Hakan Şükür 18 (RSSSF) x 19 (tr, en) → **TUR1-009**;
  15 edições da era antiga sem artilheiro no pacote, e a lista turca tem → **TUR1-008**.

## E. Clubes e escudos

- 168 clubes; nenhum nome repetido com outro país no banco (279 clubes das 3 ligas comparados com os 100 campeonatos).
- Decisões de identidade da coleta (Ankaraspor/Osmanlıspor, Şeker Hilal/Şekerspor, Kayseri) conferidas pela Wikipédia.
- Escudos: folha de contato com os 75 que existem (todos os clubes com 7+ temporadas, menos os da era antiga). Errados:
  Eskişehirspor (escudo do Eskişehir Demirspor), Adalet (Alibeyköy Spor), Şekerspor (Ankaraspor) → **TUR1-010**.
  93 sem escudo, quase todos da era antiga (Harp Okulu, Eskişehir Demirspor, Muhafızgücü...).

## F. Painel

- Telas no site: Pódio (títulos 26/19/16/7 e Federasyon Kupası hachurada, certos), Classificação 1946 (Millî Küme) (erro
  TUR1-001 visível). Cartões da História: 97 edições, 6 campeões, 20.971 jogos, 54.296 gols (= pacote).

## Perguntas ao Guilherme

- Nenhuma nova. (Títulos de antes de 1959: segue a TFF, decisão já tomada; a TFF ainda não mudou a contagem.)
