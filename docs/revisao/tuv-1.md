# Revisão: Campeonato Tuvaluano (`tuv-1`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo TUV1. Achados com prefixo `TUV1`: 8 no total, sendo 2 médios e 2 baixos abertos e 4
`nao-e-erro`. Revisei o pacote do commit 47bf8c84 (22/12, "Coleta Oceania: Campeonato Tuvaluano (tuv-1)"). **A tuv-1 não está
no banco nem no site**: https://clubeanalitico.pages.dev/dados/tuv-1.js devolve a página inicial, e não há
`painel/dados/tuv-1.js`. Os países TUV e KIR também não estão no banco. Nada está no ar.

**Resumo.** O pacote segue a RSSSF e fecha com ela:
- as tabelas das 6 edições completas somam os jogos;
- os 35 campeões batem com a lista da RSSSF e com as Wikipédias, mas **todas copiam a RSSSF**: não há fonte independente para
  nenhum ano;
- 2017 e 2018 (Manu Laeva e a seleção de Tuvalu) continuam sem 2ª fonte. A seleção joga mesmo as copas de clubes, o que torna
  a lista possível;
- os dois médios são de forma: o aviso de "jogos incompletos" no lugar errado e o artilheiro de 2019, que tem duas fontes e
  não entrou.

## Pacote
- Números conferidos com os CSVs: 35 edições (23 só com o campeão), 183 jogos, 811 gols, 13 clubes, nenhum artilheiro nem cartão.
- Teste de carga (`coleta/comum-oceania/testar_carga.py`, rodado de novo hoje): "35 edições, 183 jogos, 13 clubes novos -> OK" (log em `SCRATCH/RC6/TUV1/testar_carga.log`).
- Varredura adaptada ao pacote (`revisao/TUV1/varredura_pacote.py`; saída `varredura.txt`). Só os avisos esperados:
  - "na classificação sem jogar" nas 23 edições só com o campeão;
  - "jogou e não está na classificação" em 2006 (só a final) e 2022 (3 jogos).
  Nenhum clube contra ele mesmo, jogo repetido nem clube com 2 jogos no dia.
- Soma dos jogos x tabelas publicadas (`revisao/TUV1/soma_tabelas.py`; saída `soma_tabelas.txt`; **TUV1-008**, `nao-e-erro`):
  fecham em 2011-2014, 2020 e 2023. Em 2005, 2019, 2021 e 2026 a tabela é a da fonte, com parte dos jogos, como diz a
  observação.

## A. Edições e títulos
- As 35 edições são as da lista tuvaluchamp, no escopo de 22/12. 2024 (liga na Nova Zelândia) e 2025 ficam fora, como o
  escopo manda.
- Campeões (**TUV1-006**, `nao-e-erro`):
  - Wikipédia de: 35 de 35;
  - Wikipédia en: 34 de 35 (2018: Manu Laeva);
  - Wikipédia fr: 2001-2017 iguais.
  Todas citam a RSSSF.
- **2017 e 2018** (**TUV1-005**, `nao-e-erro`), o que a coleta pediu para olhar:
  - as páginas da RSSSF não têm liga de 2015 a 2018. Em 2015 há só jogos em Auckland; em 2016, a NBT Cup e os Mini Games; em
    2017, os Tuvalu Games (Manu Laeva 1-0 Nauti); em 2018, a Independence Cup (Manu Laeva);
  - o artigo "2018 Tuvalu A-Division" da Wikipédia en dá o Manu Laeva, mas cita só a RSSSF, e a lista dela dá a seleção;
  - a seleção de Tuvalu joga mesmo competições de clubes: "Tuvalu NFT" está na NBT Cup de 2023 (tuvalu2023);
  - não achei 2ª fonte (federação, imprensa). O escopo aprovado fica.
- Vices: só nas edições com tabela (2005, 2011-2014, 2019-2021, 2023, 2026), todos da RSSSF.

## B. Classificação
- D-31: 2022 tem só o campeão (1 linha) e 3 jogos; as edições só com o campeão têm 1 linha. Certo.
- 2019 é a tabela depois da 8ª rodada, e 2021 a de 11/04 (6ª rodada), como diz a página. 2026 tem a tabela só com o saldo, e
  o pacote grava o saldo na observação.
- Rebaixados: não há. A RSSSF 2020 diz "no relegation to Division B". Certo.
- **TUV1-001** (médio): o formato das edições com parte dos jogos (2005, 2006, 2019, 2021, 2022 e 2026) TERMINA em "(jogos
  incompletos)". O painel só marca a edição como incompleta quando o formato COMEÇA por "jogos incompletos"
  (`gerar_dashboard_v2.py`, coluna `incompleta`). Sem isso, a edição entra sem o aviso.

## C. Jogos e datas
- Não achei 2ª fonte para os jogos: a coleta só tem a RSSSF, a plataforma Comet do site da Fiji FA não tem Tuvalu, e não achei resultados publicados pela federação.
- Datas: as linhas com texto ("[Aug 28?]" em 2006, "[date?]" em 2021 e 2023, "[before Apr 22]" em 2026) ficaram sem data, como
  manda o RC5-047/048.
- **TUV1-003** (baixo): 10 jogos "bt" viraram "wo" sem placar: a final de 2006, 2 de 2022 e 7 de 2026. Não houve W.O.; é o
  CIV1-014. Os 2 "drw" de 2026 entram como "emp", com nota.
- **TUV1-004** (baixo): os 5 W.O. de 2012 dizem "o ? não compareceu". É o Nui (Vaoloa) nos 5.

## D. Artilheiros
- **TUV1-002** (médio, D-75): 2019, James Lepaio (Tofaga), 15 gols, na RSSSF e na Wikipédia en. Não entrou.
- O "2020 Hosea Sente, Nauti, 8" da Wikipédia é o artilheiro da NBT Cup na página da RSSSF, não o da liga: não deve entrar.
- 2011-2013 e 2021 só têm a Wikipédia. Autores só em 2019-2021, como a página.

## E. Clubes
- 13 clubes. Nenhum colide com clube de outro país (`revisao/KIR1/homonimos.py tuv-1`).
- Os A2 (Nauti A2, Tofaga A2, Lakena United A2) estão à parte, e o A1 é o clube. A seleção ("Tuvalu (seleção)") está à parte.
- Atóis de 2005-2006 e o "Destroyer" de 2026 (**TUV1-007**, `nao-e-erro`): a tabela de clubes da Wikipédia en liga cada clube
  à sua ilha. A RSSSF escreve "Destroyer [aka Niutao]", "Lakena [aka Nanumea]" e "Ha'apai [aka Nanumaga]" (2026) e "[Nui]" ao
  lado do Vaoloa (2020). O campeão de 2005 da lista (Nauti) é o "Funafuti A" da página.

## F. Painel
- Não se aplica: a tuv-1 não está no site. Pela regra de 16/12, ela entra depois desta revisão e dos altos consertados (não
  há altos). Para a carga: país novo TUV (falta a bandeira).

## Perguntas ao Guilherme
- Nenhuma. O 2017/2018 é do escopo aprovado e não há prova nova.

Detalhes: `SCRATCH/RC6/achados_TUV1.csv` e `revisao/TUV1/`.

## Fontes
- RSSSF (base): https://www.rsssf.org/tablest/tuvaluchamp.html e tuvalu<ano> (cópias em `data/coleta/tuv-1/rsssf/`).
- Wikipédia:
  - https://en.wikipedia.org/wiki/Tuvalu_A-Division ;
  - https://en.wikipedia.org/wiki/2017_Tuvalu_A-Division e 2018_Tuvalu_A-Division ;
  - https://de.wikipedia.org/wiki/Tuvalu_A-Division ; https://fr.wikipedia.org/wiki/Championnat_des_Tuvalu_de_football.
  Cache em `data/cache/revisao/TUV1/`.
- Sem resultado: buscas por notícias da federação (TIFA/TNFA) sobre 2017 e 2018.
