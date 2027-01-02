# Revisão: Campeonato Timorense (`tls-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS27 (prefixo `TLS1`). Revisei o pacote **do commit ada501ca2** (30/12,
"tls-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show` e não do disco. É o último commit do pacote
no origin/main. A liga não está no banco nem no site.

Achados com prefixo `TLS1`: 7 no total.
- 0 altos, 0 médios, 4 baixos abertos e 3 `nao-e-erro`.
- Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo** (conferido com a Wikipédia pt e o transfermarkt, fontes que a coleta não usou):
  - os 8 campeões, os 8 vices e os 8 terceiros;
  - as 68 linhas de classificação;
  - os 14 rebaixados;
  - os placares e as datas de 2025 e 2026.
- **O que falta:**
  - o artilheiro de 2026 (Ítalo Pimentel, 8) e o de 2021 (Hasan Costa, 5, que hoje está partido em duas grafias);
  - a ficha da coleta, que não foi regerada no commit.
- **Pode subir pelo ada501ca2:** sim. Os achados são baixos e nenhum muda campeão, vice ou rebaixado.

## A. Edições e títulos
- **Campeões, vices e 3º:** os 8 de cada batem com a lista "Campeões" da Wikipédia pt
  (https://pt.wikipedia.org/wiki/Liga_Futebol_Timor-Leste, campeão, vice e 3º de 2015-16 a 2026). TLS1-005.
  - A coleta usou a RSSSF, o ogol e a Wikipédia en/de/fr; a pt é fonte nova.
- **Escopo:** as 8 edições de 2016 a 2026 (sem liga em 2020, 2022 e 2024). A pt numera igual.
- **Desistências antes de jogar:** a pt lista o Boavista (2021) e o Lalenok (2023) em último, "(R)". No pacote eles
  ficam fora da classificação, pela regra da coleta, e isso está certo.

## B. Classificação, rebaixados e acessos
- **Tabelas:** as 68 linhas (V, E, D, GP, GC) batem com as tabelas dos 8 artigos de temporada da pt
  (`revisao/TLS1/comparar_ptwiki.py`).
- **As tabelas fecham com os jogos** em 68 de 68 (`revisao/PAK1/fecha_tabela.py`).
- **Rebaixados:** conferi edição a edição contra o "Relegated" da RSSSF e a lista da temporada seguinte: 2016, 2017,
  2018 e 2019 (2 cada), 2021 (DIT), 2023 (Aitana), 2025 (2) e 2026 (AS Marca e Aitana). Todos certos.
  - **TLS1-004 (`nao-e-erro`), 2026, Coração (7º) e Assalam (8º):** a RSSSF marca do 7º ao 10º; a en, a fr e também a pt
    ("Rebaixados para 2ª Divisão de 2027: Marca FC e Aitana") marcam só dois. Ficam sem a marca, com a nota. A nota pode
    ganhar a pt; reabrir quando sair a temporada 2027.
- **Punição:** 2023 Benfica Laulara -3 (W.O. da 9ª rodada). Está no `ajuste_pontos`.
- **Ordem (D-263/D-268/D-295):** não se aplica: todas as edições são de fase única.

## C. Jogos e datas
- **Varredura** (`varredura_pacote.py`, `revisao/SRI1/datas.py`):
  - só 1 "mesmo mando repetido" (2017 Carsae x Cacusan, que já é pendência da coleta);
  - nenhum jogo repetido, nenhum clube com 2 jogos no dia, nenhuma data fora da temporada.
- **Wikipédia pt, 2025 e 2026** (footballbox dos 90 jogos; `comparar_ptjogos.py`):
  - datas: 90 de 90;
  - placares: 88 de 90. A pt erra 2026-0025 (Assalam 1-2 Emmanuel) e 2026-0043 (Karketu 0-1 DIT), e a tabela da própria
    pt confirma a RSSSF.
- **Transfermarkt** (TLE1, só tem 2026; `comparar_tm.py`):
  - placares: 45 de 45;
  - datas: 41 de 44. 2026-0004 é o jogo suspenso pela chuva e completado no dia seguinte (D-259); 0011 e 0020 diferem
    em 1 e 3 dias, e a pt dá as datas da RSSSF.
- **Mando (TLS1-006, `nao-e-erro`):** a pt põe o outro clube na frente em 6 jogos de 2025 e 9 de 2026 (todos no
  Municipal de Díli).
  - 2025-0008 e 0010: ogol e pt contra RSSSF e a matriz da en.
  - Emmanuel x Aitana (27/06/2026): RSSSF e pt dão o Emmanuel; ogol e transfermarkt, o Aitana.
  - Nada tem prova para virar. Os dois mandos da PENDENCIAS continuam fechados por falta de prova (D-266).
- **TLS1-007 (baixa, fonte nova):** a pt dá a **hora** dos 90 jogos de 2025 e 2026, com o link do relatório da LFTL no
  Facebook, e o transfermarkt também a mostra em 2026. Hoje a hora está vazia em 100% dos jogos.
- **2016 a 2023:** os placares só têm as fontes da coleta (RSSSF e ogol). O transfermarkt não tem essas temporadas. Como
  as tabelas da pt fecham, os placares são coerentes.

## D. Autores e artilheiros
- **TLS1-002 (baixa), 2026:** falta o Ítalo Pimentel (Benfica Laulara), 8 gols.
  - A Rafa FM (imprensa de Timor, 23/07/2026) dá "golu ualu" (8) e lista os 8 gols jogo a jogo.
  - A tabela "Top scorers" da en também dá 8.
  - São duas fontes que se conferem (D-75). A pendência "o artigo da temporada dá 7" fica resolvida.
    https://rafa.tl/italo-soares-pimental-sai-mellor-markador-ho-golu-ualu/
- **TLS1-003 (baixa), 2021:** o "Husen Costa" (2021-0009, Assalam, 72') é o Hasan Costa (Assalam).
  - Com ele, o Hasan Costa soma 5 gols e a soma dos autores da RSSSF (52 de 52 gols) confere com a en nos três
    artilheiros empatados com 5: Adade, Hasan Costa e Kefi. Hoje só entram dois.
  - Também "Augustu da Costa" (2021-0020) = "Augusto da Costa" (2021-0016): mesmo clube e mesma temporada.
- **Sem prova (D-312 não se aplica):** 2016 Wanggai 10, 2019 Adade 12, 2023 Savio 7 e 2025 José Santos 7.
  - A en e a pt dão esses mesmos números, mas batem em todas as temporadas. A D-312 pede que elas divirjam em outra.
  - A matéria da JHD (2023) não abriu: o certificado do site não confere, e não tentei contornar.

## E. Clubes
- Nenhum nome coincide com clube de outro país, no banco ou nos pacotes.
- As identidades (Carsae = Boavista Timor-Leste, Atlético Ultramar = Coração) têm prova na RSSSF.

## F. Documentação
- **TLS1-001 (baixa):** a ficha `coleta/comum-asia/documentacao/tls-1.md` não foi regerada no ada501ca2. Ela ainda
  diz:
  - "último commit 0162574f";
  - "0 rebaixados" (o pacote tem 14);
  - a pendência antiga dos artilheiros.

  As outras 5 ligas do grupo regeraram a ficha. Basta rodar o `documentar.py`.

## Perguntas ao Guilherme
Nenhuma (`decisoes_TLS1.md`, no scratchpad).

## Arquivos
- Scripts e saídas: `revisao/TLS1/`:
  - `comparar_ptwiki`, `comparar_ptjogos` e `comparar_tm`;
  - `txt`, `baixar` e `varredura_pacote`.
- Scripts comuns do grupo: `revisao/SRI1/ordem.py`, `revisao/SRI1/datas.py` e `revisao/PAK1/fecha_tabela.py`.
- Cache: `data/cache/revisao/TLS1/` (Wikipédia pt, transfermarkt, Rafa FM).
