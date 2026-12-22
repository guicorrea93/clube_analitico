# Terceira Divisão Equatoriana (`ecu-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/ecu-3/pacote/`, do código `coleta/ecu-3/` e do relatório `docs/coleta/ecu-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 49, de 1971 a 2026; 24 sem jogos.
- **Jogos:** 3602 (3564 com placar); **gols:** 11152; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 350; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 25 edições; **tabelas publicadas guardadas para conferência:** 296 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** 3º nível equatoriano (Segunda Categoría) nos anos em que ele foi o 3º nível: 1971-1972, 1974-1982 e 1989 a 2026 (nos outros anos a Segunda foi o 2º nível e está na 2ª divisão). Uma edição por título da lista da RSSSF (2025 e 2026 pela Wikipédia). Só a etapa nacional (Zonales, Ascenso Nacional e fases finais), sem os campeonatos provinciais. Jogos de 2002-2026 (2011 só a final); os outros anos com o campeão e o vice.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível equatoriano (ecu-3, Segunda Categoría; escopo A, ok do Guilherme em 22/12/2026): os anos em que a
Segunda Categoría foi o 3º nível, uma edição por título da lista da RSSSF (ecua2champ.html, parte "Segunda División (2nd or
3rd level)", com o vice): 1971-1972, 1974-1982 e 1989-2024; 2025 e 2026 pela ficha da Wikipédia em espanhol (a lista vai até
2024; D-30 em 2026). Nos outros anos (1967-1970, 1973, 1983-1988) ela foi o 2º nível e está na ecu-2.

Só a etapa nacional (os Zonales / "Zonal de Ascenso" / "Ascenso Nacional", com os campeões e vices provinciais, e as fases
finais): os campeonatos provinciais das associações (que as páginas trazem antes, 2004 e 2010 na RSSSF; as "fases
provinciais" da Wikipédia) ficam de fora.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção do 3º nível das páginas anuais da ecu-1
  (data/coleta/ecu-1/rsssf/, só leitura): 2002-2010;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/ecu-3/wikipedia/es_<chave>.txt, "Segunda Categoría de Ecuador
  <ano>"): a etapa nacional de 2011 a 2026.
```

**Fontes:** RSSSF (seção do 3º nível das páginas anuais em `data/coleta/ecu-1/rsssf/`): jogos e tabelas da etapa nacional de 2002-2010 e a lista de campeões e vices. Wikipédia em espanhol (`data/coleta/ecu-3/wikipedia/`, "Segunda Categoría de Ecuador <ano>"): jogos e tabelas da etapa nacional de 2011-2026 e segunda fonte do campeão. A ESPN e o ogol não têm a Segunda Categoría.

**Clubes:** os da ecu-1, ecu-copa e ecu-2 (a Copa Ecuador vale em todos os anos) e os novos do 3º nível, pela cidade e província das listas da RSSSF e pelo artigo da Wikipédia em espanhol linkado nas páginas: Cuniburo é o Vinotinto; Independiente José Terán, o Independiente del Valle; Puerto Quito, o Atlético Santo Domingo; Atlético Zamora (2022), o La Castellana; Cimarrón Furia Verde (2023), o 22 de Julio; Independiente de Pindal (2019), o Libertad de Loja; Emanuel (2021), o Brasilia de Quinindé.

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 13.
- **Edições com alguma tabela divergente** (4; motivo no relatório, na edição): 2006, 2012, 2014, 2015.
- **Edições sem tabela para conferir** (32): 1971, 1972, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2007, 2011, 2020, 2021, 2022, 2023, 2024, 2025.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 684 | 99% | 0% | 94% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 1936 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 982 | 31% | 0% | 31% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1971 a 2001: 0 clubes
- 2002: 6 clubes
- 2003 a 2005: 30 clubes
- 2006: 31 clubes
- 2007: 34 clubes
- 2008: 8 clubes
- 2009 a 2010: 36 clubes
- 2011: 2 clubes
- 2012: 38 clubes
- 2013: 42 clubes
- 2014 a 2015: 44 clubes
- 2016: 33 clubes
- 2017 a 2018: 35 clubes
- 2019: 37 clubes
- 2020: 32 clubes
- 2021 a 2024: 64 clubes
- 2025: 63 clubes
- 2026: 47 clubes

**Pontos por vitória:**

- 1971 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1971 a 2026: Segunda Categoría <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1971 a 2001: sem jogos (só a tabela final)
- 2002: mata-mata + pontos corridos
- 2003: 4 grupos + mata-mata + pontos corridos
- 2004: 7 grupos + pontos corridos
- 2005 a 2006: 7 grupos + mata-mata + pontos corridos
- 2007: 8 grupos + mata-mata + pontos corridos
- 2008: mata-mata + pontos corridos
- 2009 a 2010: 6 grupos + pontos corridos
- 2011: mata-mata
- 2012 a 2015: 8 grupos + pontos corridos
- 2016 a 2017: 6 grupos + pontos corridos
- 2018: 8 grupos + 4 grupos + pontos corridos
- 2019: 8 grupos + pontos corridos
- 2020 a 2025: mata-mata
- 2026: 8 grupos + 4 grupos + pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2002: Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2003: Primeira fase (grupos, 4 grupos); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2004: Primeira fase (grupos, 7 grupos); Fase final (liga)
- 2005: Primeira fase (grupos, 7 grupos); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2006: Primeira fase (grupos, 7 grupos); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2007: Primeira fase (grupos, 8 grupos); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2008: Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2009: Primeira fase (grupos, 6 grupos); Fase final (liga)
- 2010: Primeira fase (grupos, 6 grupos); Fase final (liga)
- 2012: Primeira fase (grupos, 8 grupos); Hexagonal final (liga)
- 2013: Primeira fase (grupos, 8 grupos); Hexagonal final (liga)
- 2014: Primeira fase (grupos, 8 grupos); Hexagonal final (liga); Quadrangular final (liga)
- 2015: Primeira fase (grupos, 8 grupos); Hexagonal final (liga); Quadrangular final (liga)
- 2016: Primeira fase (grupos, 6 grupos); Quadrangulares semifinais (liga); Quadrangular final (liga)
- 2017: Primeira fase (grupos, 6 grupos); Quadrangulares semifinais (liga); Quadrangular final (liga)
- 2018: Primeira fase (grupos, 8 grupos); Quadrangulares semifinais (grupos, 4 grupos); Quadrangular final (liga)
- 2019: Primeira fase (grupos, 8 grupos); Quadrangulares semifinais (liga); Quadrangular final (liga)
- 2020: Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2021: Trinta e dois avos de final (mata_mata, ida_volta); Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2022: Trinta e dois avos de final (mata_mata, ida_volta); Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2023: Trinta e dois avos de final (mata_mata, ida_volta); Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2024: Trinta e dois avos de final (mata_mata, ida_volta); Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2025: Trinta e dois avos de final (mata_mata, ida_volta); Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2026: Primeira fase (grupos, 8 grupos); Segunda fase (grupos, 4 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 25 edições

**Observações das edições:**

- 1971: só o campeão e o vice (lista da RSSSF)
- 1972: só o campeão e o vice (lista da RSSSF); sem vice (a lista não diz, ou dá dois nomes)
- 1974: só o campeão e o vice (lista da RSSSF)
- 1975: só o campeão e o vice (lista da RSSSF)
- 1976: só o campeão e o vice (lista da RSSSF)
- 1977: só o campeão e o vice (lista da RSSSF)
- 1978: só o campeão e o vice (lista da RSSSF); sem vice (a lista não diz, ou dá dois nomes)
- 1979: só o campeão e o vice (lista da RSSSF); sem vice (a lista não diz, ou dá dois nomes)
- 1980: só o campeão e o vice (lista da RSSSF); sem vice (a lista não diz, ou dá dois nomes)
- 1981: só o campeão e o vice (lista da RSSSF); sem vice (a lista não diz, ou dá dois nomes)
- 1982: só o campeão e o vice (lista da RSSSF); sem vice (a lista não diz, ou dá dois nomes)
- 1989: só o campeão e o vice (lista da RSSSF)
- 1990: só o campeão e o vice (lista da RSSSF)
- 1991: só o campeão e o vice (lista da RSSSF)
- 1992: só o campeão e o vice (lista da RSSSF)
- 1993: só o campeão e o vice (lista da RSSSF)
- 1994: só o campeão e o vice (lista da RSSSF)
- 1995: só o campeão e o vice (lista da RSSSF)
- 1996: só o campeão e o vice (lista da RSSSF)
- 1997: só o campeão e o vice (lista da RSSSF)
- 1998: só o campeão e o vice (lista da RSSSF)
- 1999: só o campeão e o vice (lista da RSSSF)
- 2000: só o campeão e o vice (lista da RSSSF)
- 2001: só o campeão e o vice (lista da RSSSF)
- 2004: sem os campeonatos provinciais de Guayas e Pichincha que a página traz antes dos Zonales
- 2010: sem a Copa Credife (campeonatos provinciais) que a página traz antes do Zonal de Ascenso
- 2025: campeão pela ficha da Wikipédia em espanhol (a lista da RSSSF vai até 2024)
- 2026: campeão pela ficha da Wikipédia em espanhol (a lista da RSSSF vai até 2024); D-30

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Macará: 3
- Deportivo Quevedo: 3
- Liga Deportiva Estudiantil: 2
- América de Ambato: 1
- Atlético Riobamba: 1
- Técnico Universitario: 1
- Everest: 1
- Deportivo del Valle de Portoviejo: 1
- Milagro SC: 1
- Juvenil de Esmeraldas: 1
- Green Cross: 1
- 2 de Marzo de Atuntaqui: 1
- Audaz Octubrino: 1
- Olmedo: 1
- Imbabura: 1
- Deportivo Quinindé: 1
- Universidad Católica de Quito: 1
- Deportivo Saquisilí: 1
- UD Juvenil: 1
- Manta FC: 1
- LDU de Loja: 1
- Tungurahua SC: 1
- Deportivo Azogues: 1
- Brasilia (Equador): 1
- Independiente del Valle: 1
- Rocafuerte FC: 1
- UT Cotopaxi: 1
- Valle del Chota: 1
- Ferroviarios de Durán: 1
- Aucas: 1
- Delfín: 1
- Gualaceo: 1
- Clan Juvenil: 1
- América de Quito: 1
- Atlético Santo Domingo: 1
- Alianza Cotopaxi: 1
- Chacaritas: 1
- Guayaquil Sport: 1
- Libertad de Loja: 1
- Vinotinto: 1
- Leones de Atuntaqui: 1
- 22 de Julio: 1
- LDU de Portoviejo: 1
- Patria: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1971 | América de Ambato | Guayaquil Sport |
| 1972 | Atlético Riobamba | — |
| 1974 | Técnico Universitario | Libertad de Ambato |
| 1975 | Macará | UD Valdez |
| 1976 | Everest | América de Ambato |
| 1977 | Deportivo Quevedo | Milagro SC |
| 1978 | Liga Deportiva Estudiantil | — |
| 1979 | Macará | — |
| 1980 | Deportivo del Valle de Portoviejo | — |
| 1981 | Liga Deportiva Estudiantil | — |
| 1982 | Milagro SC | — |
| 1989 | Juvenil de Esmeraldas | LDU de Loja |
| 1990 | Green Cross | Espoli |
| 1991 | 2 de Marzo de Atuntaqui | Santos de El Guabo |
| 1992 | Audaz Octubrino | 9 de Octubre |
| 1993 | Olmedo | Panamá |
| 1994 | Deportivo Quevedo | Flamengo de Latacunga |
| 1995 | Imbabura | Santa Rita de Vinces |
| 1996 | Macará | Esmeraldas Petrolero |
| 1997 | Deportivo Quinindé | Audaz Octubrino |
| 1998 | Universidad Católica de Quito | Esmeraldas Petrolero |
| 1999 | Deportivo Saquisilí | Santos de El Guabo |
| 2000 | UD Juvenil | LDU de Loja |
| 2001 | Manta FC | América de Quito |
| 2002 | Deportivo Quevedo | LDU de Loja |
| 2003 | LDU de Loja | LDU de Portoviejo |
| 2004 | Tungurahua SC | Esmeraldas Petrolero |
| 2005 | Deportivo Azogues | Imbabura |
| 2006 | Brasilia (Equador) | Municipal Cañar |
| 2007 | Independiente del Valle | Grecia de Chone |
| 2008 | Rocafuerte FC | Atlético Audaz |
| 2009 | UT Cotopaxi | Guayaquil City |
| 2010 | Valle del Chota | Deportivo Quevedo |
| 2011 | Ferroviarios de Durán | Mushuc Runa |
| 2012 | Aucas | Municipal Cañar |
| 2013 | Delfín | LDU de Portoviejo |
| 2014 | Gualaceo | Fuerza Amarilla |
| 2015 | Clan Juvenil | Colón de Portoviejo |
| 2016 | América de Quito | Santa Rita de Vinces |
| 2017 | Atlético Santo Domingo | Orense |
| 2018 | Alianza Cotopaxi | Duros del Balón |
| 2019 | Chacaritas | 9 de Octubre |
| 2020 | Guayaquil Sport | Cumbayá |
| 2021 | Libertad de Loja | Imbabura |
| 2022 | Vinotinto | Vargas Torres |
| 2023 | Leones de Atuntaqui | San Antonio (Equador) |
| 2024 | 22 de Julio | Atlético Vinotinto |
| 2025 | LDU de Portoviejo | Cuenca Juniors |
| 2026 | Patria | Río Aguarico |

**Rebaixados marcados na classificação:** 1 em 1 edições (só onde a tabela publicada marca a queda); quem mais caiu: Segundo Hoyos Jácome (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ecu-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Divergências entre fontes já explicadas (`EXPLICACOES`, 11)

- **2002:** Os grupos dos Zonales só têm os pontos na RSSSF (sem os jogos): entram a segunda fase (três chaves de ida e volta) e o grupo final.
- **2003:** Os Zonales só têm alguns resultados ("Known results") e as tabelas sem números; os playoffs de zona trazem a volta sem placar em duas zonas (Cumandá x Tungurahua, Huaquillas x LDU de Loja): fica só a ida.
- **2004:** Os Zonales só têm alguns resultados (só o grupo 4E completo, com tabela); os playoffs de zona vêm sem placar ("Atl. Universitario lt Tungurahua SC"): ficam de fora.
- **2006:** Zona 1: a tabela da RSSSF não bate com os jogos da página em um resultado de UT Equinoccial x Deportivo Otavalo (e 1 gol do Sociedad Deportivo Santo Domingo); a página não diz qual. Ficam os jogos.
- **2007:** As tabelas da RSSSF vêm sem o ponto depois da posição ("1 Independ. José Terán") e não entram na conferência; os jogos fecham com elas na leitura à vista.
- **2010:** Falta na página da RSSSF o jogo Gremio x Venecia da 6ª rodada (a linha vem cortada: "necia"); as tabelas dão 9 jogos aos dois.
- **2011:** A página da Wikipédia tem os quadros de resultados dos Zonales e dos hexagonais vazios: entram só os dois jogos da final e as tabelas.
- **2012:** Alianza de Guano, Sporting Bolívar, 3 de Julio, Alianza del Pailón e Anaconda: a tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol (a página não diz qual jogo).
- **2014:** Zonas 1 e 2 (Anaconda, Brasilia, Deportivo Sarayaku, Los Ases, New Star): a tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol (a página não diz qual jogo).
- **2014:** Hexagonal: Anaconda 3-1 Fuerza Amarilla (fecha 7) — a nota da página diz que o Anaconda perdeu os pontos; a tabela tira o jogo dos dois (derrota sem gols para os dois clubes). Fica o placar de campo, com a divergência nos dois clubes.
- **2015:** Cruz del Vado e Deportivo Sucúa: a tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol (a página não diz qual jogo).

### Identidade dos clubes

Regras em `coleta/ecu-3/clubes_ecu3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível equatoriano (ecu-3): os da ecu-2 (coleta/ecu-2/clubes_ecu2.py, que já inclui a ecu-copa e a ecu-1) mais
os que só jogaram a Segunda Categoría. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos.

Identidades: pelo artigo linkado nas páginas da Wikipédia em espanhol (2011-2026) e pela cidade e província das listas de
clubes da RSSSF (2004-2010). Os clubes da Copa Ecuador (ecu-copa) valem aqui em todos os anos (lá, só de 2018 em diante).
Atlético Zamora (2022) é o La Castellana; Cimarrón Furia Verde (2023) é o 22 de Julio; Independiente de Pindal (2019) é o
Libertad FC (Libertad de Loja); Emanuel (2021) é o Brasilia de Quinindé; Cuniburo é o Vinotinto (como na ecu-1);
Independiente José Terán é o Independiente del Valle.

Nome único no mundo (plano de coleta): cidade antes; sem cidade, a província ou "(Equador)"; conferido com todos os pacotes e
o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (24):** 1971-2001 entram com o campeão e o vice da lista (1972 e 1978-1982 sem vice: a lista não diz).
- **Fora do pacote:** os campeonatos provinciais (a etapa de cada associação: os Campeonatos de Guayas e Pichincha de 2004 e a Copa Credife de 2010 na RSSSF, a "Etapa provincial" da Wikipédia); os playoffs de zona sem placar (2004, "lt").
- **Edições sem jogos** (24): 1971, 1972, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível do Equador, a Segunda Categoría nos anos em que ela foi o 3º nível; escopo A: 1971-1972, 1974-1982 e 1989-2026). Ainda não está no banco.
- Sem jogos de 1971 a 2001 (só o campeão e o vice da lista da RSSSF; 1972 e 1978-1982 sem vice). 2002-2004: só parte dos Zonales (a RSSSF dá alguns resultados). 2011: só a final (a página da Wikipédia tem os resultados vazios).
- Só a etapa nacional: os campeonatos provinciais ficam de fora (centenas de clubes amadores por ano).
- Segunda fonte do campeão só de 2011 em diante (ficha da Wikipédia; bate em todos os anos). 2025 e 2026: campeão e vice só pela Wikipédia.
- Identidade a conferir: "Universidad Técnica de Loja" (2004) e "UTP de Loja" juntos como UT Loja; o Águilas de Sangolquí (2007) junto do de Santo Domingo; "Talleres" de 2011-2017 como o de Santo Domingo (2004); Señor Montúfar (2026) separado do Inter de Quito, que a Wikipédia linka.
- 138 clubes sem cidade (quase todos com a província, pela bandeira da Wikipédia).

## 10. Arquivos e comandos

Código em `coleta/ecu-3/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas "Segunda Categoría de Ecuador <ano>" de 2011 a 2026 para |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da ecu-3: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_ecu3.py` | Clubes do 3º nível equatoriano (ecu-3): os da ecu-2 (coleta/ecu-2/clubes_ecu2.py, que já inclui a ecu-copa e a ecu-1) mais |
| `conferir.py` | Conferência de cada edição da ecu-3: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do 3º nível equatoriano (ecu-3, Segunda Categoría; escopo A, ok do Guilherme em 22/12/2026): os anos em que a |
| `explicacoes.py` | Correções e explicações da coleta do 3º nível equatoriano (ecu-3, Segunda Categoría), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do 3º nível equatoriano (Segunda Categoría) e grava o pacote em data/coleta/ecu-3/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da ecu-3: trechos da seção do 3º nível (Segunda Categoría) das páginas anuais da RSSSF (data/coleta/ecu-1/rsssf/, |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da ecu-3 (data/coleta/ecu-3/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/ecu-3/wikipedia/es_<chave>.txt, "Segunda Categoría de Ecuador <ano>", só a |

- Fontes baixadas: `data/coleta/ecu-3/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/ecu-3/pacote/`; relatório: `docs/coleta/ecu-3.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ecu-3/baixar_wikipedia.py
python coleta/ecu-3/importar.py
python coleta/ecu-3/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py ecu-3 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

