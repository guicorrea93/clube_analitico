# Coleta Brasil — comece aqui

Para o agente de coleta Brasil (agente 2) que for continuar este trabalho. Leia antes o guia geral
`docs/agente-coleta-COMECE-AQUI.md`. Ele traz:
- a missão;
- onde você pode mexer;
- o formato do pacote (seção 4);
- a regra 6b dos nomes de clube.

Este arquivo diz o que já foi feito, como foi feito e de onde continuar.

Última atualização: 02/01/2027 (2º parecer de 02/01, a reconferência do 518a58421; seção 6, "2º parecer de 02/01/2027").
Antes: 02/01/2027 (parecer de 02/01, a reconferência do 596e7d9d7). Antes: 30/12/2026 (2º parecer de 30/12, parte 3). Antes: 30/12/2026 (2º parecer de 30/12, parte 2). Antes: 30/12/2026 (2º parecer de 30/12, parte 1). Antes: 30/12/2026 (parecer de 30/12, parte 3). Antes: 30/12/2026 (parecer de 30/12, parte 2). Antes: 30/12/2026 (parecer de 30/12, parte 1). Antes: 30/12/2026 (parte 3 do 2º parecer de 29/12, os baixos). Antes: 30/12/2026 (parte 2, os médios). Antes: 30/12/2026 (parte 1, D-263 e os altos). Antes: 29/12/2026 (parte C: código e cadastro comuns, RC5-380, BRAMG1-009 e BRC-001; seção 6, "Parte C"). Antes: 29/12/2026 (parte B: o parecer de 29/12 e o resto do recado de 26/12; seção 6, "Parte B"). Antes:
29/12/2026 (parte A do resto do recado de 26/12: datas, D-245, D-246; e RC5-360 e 367 do parecer de 29/12;
seção 6, "Datas do recado de 26/12"). Antes: 29/12/2026 (recado da revisão de 26/12, 2º, D-254: RC5-269, 270, 273 e 241; seção 6, "Consertos que estão no
ar"). Antes: 26/12/2026 (médios e baixos da revisão de 23/12, lote 4: AC, ES, TO e AP, com as D-179, D-190, D-191,
D-193 e D-194; seção 6, "Médios e baixos, lote 4"). Antes: 26/12/2026 (lote 3: RR, RO e PI, com a D-177 e a D-189). Antes: 26/12/2026 (lote 2: SE, DF e MS, e os novos da reconferência, RC5-283 a 292).
Antes: 26/12/2026 (lote 1: RN, PB e MA). Antes: 25/12/2026 (revisão de 23/12, item 2: rebaixados pelo texto da página; item 3: punições e bônus
pelas tabelas publicadas; item 5: datas; item 6: junção com o ogol; item 7: fases e classificação; item 8: vice; item 9: outros; D-228; os 17 altos; seção 6, "Rebaixados pelo texto da página",
"Punições e bônus pelas tabelas publicadas", "Datas", "Junção com o ogol", "Fases e classificação", "Vice e linhas que o
leitor engolia" e "Outros"). Antes: 23/12/2026 (Potiguar, `bra-rn-1`; RC5-100; D-67; CL4-022 e amistosos do Catarinense; RC5-009; Paraibano, `bra-pb-1`; Maranhense, `bra-ma-1`; Sergipano, `bra-se-1`; Sul-Mato-Grossense, `bra-ms-1`; Brasiliense, `bra-df-1`; Roraimense, `bra-rr-1`; Rondoniense, `bra-ro-1`; Acreano, `bra-ac-1`; Piauiense, `bra-pi-1`; Tocantinense, `bra-to-1`; Amapaense, `bra-ap-1`; Capixaba, `bra-es-1`; páginas do Internet Archive conferidas com o site; revisão de 23/12, itens 1 e 4 (linhas não lidas, pênaltis e
prorrogação; seção 6, "Linhas que o leitor não lê"); seção 3, item 1).

**Documentação completa:** `coleta/comum/documentacao/`. Tem o índice (`README.md`) e uma ficha por competição, com:
- tudo o que o pacote tem;
- fontes e regras;
- conferência com as tabelas publicadas;
- cobertura de cada campo década a década;
- formato ao longo do tempo;
- campeões, acessos, rebaixados e punições;
- todas as correções e decisões, com o motivo;
- o que não deu para coletar;
- pendências;
- arquivos e comandos para refazer do zero.

A documentação é gerada por `python coleta/comum/documentar.py` a partir dos pacotes, dos módulos de cada competição e do
banco (só leitura). Rode depois de toda importação ou correção e mantenha à mão só a lista `PENDENCIAS`, no começo do
script. Os relatórios `docs/coleta/<slug>.md` continuam com o detalhe temporada a temporada.

## 1. Regras da casa (combinadas com o Guilherme)

- **Uma competição por vez, e só com o ok dele.** Ele decidiu em 20/11/2026: não começar outro campeonato sem ele pedir.
  Ao fim de cada competição:
  - resumo curto;
  - pedido de ok para o commit;
  - recado ao agente do banco (agente 1) no fim de `docs/coleta/pedidos.md`.
- **Mexa só nas suas pastas:**
  - `coleta/<slug>/`, `coleta/comum/` e `data/coleta/<slug>/`;
  - `data/coleta/comum/` (o cadastro comum de nomes de clube);
  - `docs/coleta/<slug>.md` e `docs/coleta/pedidos.md`.

  Nunca toque em `db/`, `futebol/`, `serie_b/`, `historico/`, `gerar_dashboard_v2.py`, `painel/`, `marca/`, nem nas pastas
  dos outros agentes de coleta: `coleta/comum-europa/`, `coleta/comum-sulamerica/` e as ligas deles (`eng-1`, `arg-1`, ...).
- **Mudou `coleta/comum/`?** Rode de novo todas as coletas que usam o arquivo (C, D, Copa, Paulista, A2) e compare os
  totais antes e depois. O leitor da RSSSF e o `ogol.py` servem a todas.
- **Banco só para leitura:** `sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)`. O teste de carga usa uma cópia
  (seção 5).
- **Git:**
  - nunca `git add -A` nem `git add .`;
  - faça o commit com os caminhos na linha de comando: `git commit -F msg -- <caminho> <caminho> ...`. Outro agente
    trabalha na mesma pasta e pode estar preparando os arquivos dele ao mesmo tempo. Em 21/11 um commit meu levou os
    arquivos do Peru e do Paraguai e teve de ser refeito. Confira com `git show --stat HEAD` depois de cada commit;
  - commit e push só com o ok do Guilherme;
  - não troque de ramo;
  - a conta é a pessoal (`guicorrea93`, e-mail noreply), já configurada no repositório;
  - a mensagem de commit termina com `Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>`.
- **Logs e conferências vão para o scratchpad**, nunca soltos no repositório.
- **Nome de clube único (regra 6b):** nunca o nome exato de outro clube, seja do banco, do cadastro comum
  `data/coleta/comum/clubes_ogol.json` ou dos outros pacotes. Homônimo leva a cidade: "Palmeiras (São João da Boa Vista)",
  "Ferroviária (Botucatu)". **Nome já dado não muda mais:** o `registro.py` guarda o nome de cada código no cadastro
  comum, na primeira vez que ele é usado.
- **Clube refundado ou substituto é outro cadastro.** Pesquise caso a caso (Wikipédia, site do clube, federação, CNPJ) e
  use a data de fundação da ficha do ogol: uma ficha fundada depois da edição não vale (CL-005 a CL-012).
- **Critério nas dúvidas:** o mais fiel à história do campeonato. Pesquise na internet quando as fontes divergem e
  registre a decisão com o motivo no código e no relatório.
- **Fale com ele em português, curto e por partes.** O recado ao agente principal vai num bloco, pronto para copiar.

## 2. O que está pronto

| Competição | Temporadas | Jogos | Último commit | No banco | Teste de carga (22/11) |
|---|---|---|---|---|---|
| `bra-serie-c` Série C | 39 (1981–2026; 3 não oficiais: 1987 Azul, 1987 Branco, 2000) | 8.705 | d1a8fbb9; D-10 neste commit (24/11) | sim; recarregar (coluna `oficial`) | OK |
| `bra-serie-d` Série D | 18 (2009–2026) | 6.032 | ecafa9e; plano da revisão neste commit (24/11) | sim; recarregar | OK (Espírito Santo FC = Rive A.C. do banco) |
| `bra-copa-do-brasil` Copa do Brasil | 37 (1989–2025) | 4.010 | c4f83be; plano da revisão neste commit (24/11) | sim; recarregar | OK |
| `bra-sp-1` Paulista (1ª divisão) | 135 (1902–2026) | 21.849 | 046e6e4; Grêmio Catanduvense separado (A2-022) neste commit (24/11) | sim; recarregar | OK (1 clube novo) |
| `bra-sp-2` Paulista Série A2 | 80 (1947–1984, 1985–2026) | 9.214 | ada0940; A2-015 (parte C) neste commit (24/11); plano da A2 concluído | sim; recarregar | OK (1 clube novo) |
| `bra-rj-1` Carioca | 129 (1906–2026; ligas rivais em 1912, 1924, 1933-1937; 1979 e 1979 Especial) | 14.144 | 08d5587, e6e343d; `co_campeao` neste commit (23/11) | sim (agente 1, 23/11) | OK (o banco já tem os clubes) |
| `bra-mg-1` Mineiro | 113 (1915–2026; 1932 LMDT e 1932 AMEG) | 11.521 | be07b131 (25/11) | sim (agente 1) | OK (64 clubes novos) |
| `bra-rs-1` Gaúcho | 107 (1918–2026; 1918 sem jogos, com os campeões honoríficos; sem 1923 e 1924) | 13.393 | 3a0ffbba, a2db8a40; 1918 neste commit (25/11) | sim; recarregar | CONFERIR só pelo `co_campeao` de 1918 (dois clubes) |
| `bra-pr-1` Paranaense | 113 (1915–2026; 2002 e 2002 Supercampeonato, este não oficial) | 14.315 | a2db8a40 (25/11) | sim (agente 1) | OK (104 clubes novos) |
| `bra-ce-1` Cearense | 112 (1915–2026; 17 sem jogos, só com campeão e vice) | 8.501 | 2f5317f1 (25/11) | sim (agente 1) | CONFERIR só pelo `co_campeao` de 1992 (três clubes); 34 clubes novos |
| `bra-go-1` Goiano | 83 (1944–2026; 8 sem jogos, só com campeão e vice) | 8.682 | 70ca4a98 (25/11) | sim (agente 1) | OK (36 clubes novos) |
| `bra-sc-1` Catarinense | 102 (1924–2026, sem 1946; 7 sem jogos) | 8.721 | 0b2ea5b0 (27/11) | sim (agente 1) | OK (87 clubes novos) |
| `bra-ba-1` Baiano | 122 (1905–2026; 23 sem jogos, só com campeão e vice) | 7.359 | 68d73a6e (27/11) | sim (agente 1) | OK (49 clubes novos) |
| `bra-pe-1` Pernambucano | 112 (1915–2026; 1992 e 1993 sem jogos; 1991 só a final) | 8.749 | 2ed5b17f (27/11) | sim (agente 1) | OK (46 clubes novos) |
| `bra-al-1` Alagoano | 105 (1918–2026; 57 sem jogos; 1953 dividido) | 4.029 | 74faf9c0 (27/11) | sim (agente 1) | OK (37 clubes novos) |
| `bra-pa-1` Paraense | 114 (1908–2026; 37 sem jogos) | 4.765 | 3932b8c0 (02/12) | sim (agente 1) | OK (47 clubes novos) |
| `bra-mt-1` Mato-Grossense | 88 (1936–2026; 26 sem jogos, 1944 sem campeão) | 4.024 | 635ba314 (02/12) | sim (agente 1) | OK (47 clubes novos) |
| `bra-am-1` Amazonense | 110 (1914–2026; 43 sem jogos) | 3.756 | neste commit (02/12) | não; carregar | OK (32 clubes novos) |
| `bra-serie-a-artilheiros` | 70 edições da Série A (1937–2025) | — | a65c201 | sim (o agente 1 carregou) | — |

Números por competição, sempre atualizados: `coleta/comum/documentacao/README.md`.

## 3. De onde continuar (pendências, em ordem)

**Plano único de coleta (`docs/coleta/plano-de-coleta.md`, decidido pelo Guilherme em 25/11/2026): vale acima deste
arquivo.** Para o Brasil (seção 1.2 dele):
1. primeiro **todos os estaduais de 1ª divisão** (`bra-<uf>-1`), na ordem do Ranking Nacional das Federações da CBF;
2. depois os estaduais de 2ª divisão, pelo mesmo ranking (o Paulista A3 entra aqui, depois das A2 dos outros estados);
3. depois os torneios regionais (Copa do Nordeste, Copa Verde, Rio-São Paulo, Sul-Minas...);
4. por fim, outros nacionais (Supercopa do Brasil, Copa dos Campeões...).

Uma competição por vez: pesquisa a fundo, proposta de escopo curta ao Guilherme (desde quando, que eras entram, o que a
federação reconhece), só começar com o ok dele e registrar a decisão aqui. Entrega, pacote e git: seção 2 do plano.

**Ranking Nacional das Federações (RNF) da CBF para 2026: foto de 25/11/2026, fixa** (não muda depois). Divulgado em
24/12/2025; PDF oficial:
https://stcbfsiteprdimgbrs.blob.core.windows.net/img-site/cdn/RNF_Ranking_Nacional_das_Federacoes_2026_30b87e87a3.pdf
(notícia: https://www.cbf.com.br/a-cbf/noticias/informes-cbf/a/cbf-divulga-ranking-nacional-de-clubes-e-de-federacoes-do-futebol-masculino-para-2026).
As 27 posições foram conferidas no PDF.

| Pos. | UF | Pontos | Estadual de 1ª divisão | Situação |
|---|---|---|---|---|
| 1 | SP | 93.528 | `bra-sp-1` Paulista | **pronto** (no banco) |
| 2 | RJ | 61.308 | `bra-rj-1` Carioca | **pronto** (no banco) |
| 3 | MG | 41.451 | `bra-mg-1` Mineiro | **pronto** (be07b131, 25/11; no banco) |
| 4 | RS | 39.283 | `bra-rs-1` Gaúcho | **pronto** (3a0ffbba, 25/11; no banco) |
| 5 | PR | 31.792 | `bra-pr-1` Paranaense | **pronto** (a2db8a40, 25/11; no banco) |
| 6 | CE | 24.954 | `bra-ce-1` Cearense | **pronto** (2f5317f1, 25/11; no banco) |
| 7 | GO | 24.148 | `bra-go-1` Goiano | **pronto** (70ca4a98, 25/11; no banco) |
| 8 | SC | 23.938 | `bra-sc-1` Catarinense | **pronto** (0b2ea5b0, 27/11; no banco) |
| 9 | BA | 23.642 | `bra-ba-1` Baiano | **pronto** (68d73a6e, 27/11; no banco) |
| 10 | PE | 14.158 | `bra-pe-1` Pernambucano | **pronto** (2ed5b17f, 27/11; no banco) |
| 11 | AL | 12.240 | `bra-al-1` Alagoano | **pronto** (74faf9c0, 27/11; no banco) |
| 12 | PA | 10.710 | `bra-pa-1` Paraense | **pronto** (3932b8c0, 02/12; no banco) |
| 13 | MT | 9.346 | `bra-mt-1` Mato-Grossense | **pronto** (635ba314, 02/12; no banco) |
| 14 | AM | 6.688 | `bra-am-1` Amazonense | **pronto** (02/12; falta o agente 1 carregar) |
| 15 | RN | 6.131 | `bra-rn-1` Potiguar | **pronto** (16/12; falta o agente 1 carregar) |
| 16 | PB | 5.507 | `bra-pb-1` Paraibano | **pronto** (16/12; falta o agente 1 carregar) |
| 17 | MA | 5.451 | `bra-ma-1` Maranhense | **pronto** (16/12; falta o agente 1 carregar) |
| 18 | SE | 5.082 | `bra-se-1` Sergipano | **pronto** (22/12; falta o agente 1 carregar; páginas do Internet Archive, conferidas com o site: iguais) |
| 19 | DF | 3.633 | `bra-df-1` Brasiliense | **pronto** (22/12; falta o agente 1 carregar) |
| 20 | PI | 3.545 | `bra-pi-1` Piauiense | **pronto** (22/12; falta o agente 1 carregar; páginas do Internet Archive, conferidas com o site: iguais) |
| 21 | ES | 2.623 | `bra-es-1` Capixaba | **pronto** (23/12; falta o agente 1 carregar) |
| 22 | TO | 2.435 | `bra-to-1` Tocantinense | **pronto** (23/12; falta o agente 1 carregar) |
| 23 | AC | 2.306 | `bra-ac-1` Acreano | **pronto** (22/12; falta o agente 1 carregar; 42 páginas do Internet Archive, conferidas com o site: iguais) |
| 24 | RO | 1.648 | `bra-ro-1` Rondoniense | **pronto** (22/12; falta o agente 1 carregar) |
| 25 | RR | 1.598 | `bra-rr-1` Roraimense | **pronto** (22/12; falta o agente 1 carregar; páginas do Internet Archive, conferidas com o site: iguais) |
| 26 | MS | 1.450 | `bra-ms-1` Sul-Mato-Grossense | **pronto** (22/12; falta o agente 1 carregar; páginas do Internet Archive, conferidas com o site: iguais) |
| 27 | AP | 1.375 | `bra-ap-1` Amapaense | **pronto** (23/12; falta o agente 1 carregar) |

Já prontos fora dos estaduais de 1ª divisão: Séries C e D, Copa do Brasil e Paulista A2 (`bra-sp-2`, que pela ordem nova
seria da etapa 2). Ao fim de cada campeonato, a seção "Recado de fim de coleta — <slug> — <data>" no fim de
`docs/coleta/pedidos.md`. Autores pela ficha do ogol e jornais da A2: só se o Guilherme pedir.

1. **Mineiro (`bra-mg-1`), Gaúcho (`bra-rs-1`), Paranaense (`bra-pr-1`) e Cearense (`bra-ce-1`) feitos em 25/11.**
   Gaúcho de 1918 incluído como edição sem jogos (25/11). Goiano (`bra-go-1`) feito em 25/11, Catarinense (`bra-sc-1`)
   em 27/11, Baiano (`bra-ba-1`), Pernambucano (`bra-pe-1`) e Alagoano (`bra-al-1`) em 27/11, Paraense (`bra-pa-1`)
   em 02/12, Mato-Grossense (`bra-mt-1`) e Amazonense (`bra-am-1`) em 02/12.
   **Revisão de 03/12 (plano `docs/revisao/plano-coleta-brasil.md`):** o Guilherme mandou parar antes do Potiguar e
   corrigir primeiro. Feitos em 04/12 os blocos "Antes da próxima coleta" e "Errado no ar" (registro no fim de
   `docs/coleta/pedidos.md`); de 04/12 a 08/12 os estaduais do plano, do Carioca ao Mineiro (registro "Correções da
   revisão de 03/12 — coleta Brasil, estaduais" no fim de `pedidos.md`; o que espera o Guilherme ou a 3ª fonte está no
   item 3 dele). CL4-022 feito em 08/12 (registro "CL4-022" no fim de `pedidos.md`). Paulista, A2, Série C e Copa do plano feitos em 09/12,
   e a Copa do Brasil 2026 incluída (registros no fim de `pedidos.md`). D-60 e D-63 feitas em 09/12 (o Guilherme
   aceitou as recomendações; registro "D-60 e D-63" no fim de `pedidos.md`): PE 1990-1993, BA (as edições sem jogos que o
   Futebol Nacional tem e 1991), SC (17 anos de 1964 a 1993), GO 1945 e 1995 e CE 1974 e 1995 vêm do Futebol Nacional
   (`coleta/comum/futebol_nacional.py`, `edicoes.FUTEBOL_NACIONAL`). **Plano da revisão de 03/12 concluído.**
   **Parecer da revisão de 11/12 (`docs/revisao/reconferencia-2026-12-10.md`):** em 15/12, itens 1 a 4 feitos (código
   comum: volta apagada, ordem dos eliminados, título dividido, cancelados; vices sem fonte; 14 de Julho e Guaranis; os
   altos), junto com o aviso 10 do agente 1 (Brasília, W.O. da Série D 2014) e os pênaltis da Série C 1994. Registro
   "Parecer de 11/12 (itens 1 a 4) e aviso 10" no fim de `pedidos.md`. Em 16/12, os outros ids abertos (RJ, RS, MG, PR,
   CE, BA, PE, AL, SC, GO, MT, SP, A2), o RC5-091 e o RC5-021 (registro "Parecer de 11/12 (outros ids abertos)" no fim
   de `pedidos.md`). Peças novas do código comum: `futebol_nacional.datas_que_faltam` (data do Futebol Nacional para o
   jogo sem data, pelos clubes e pelo placar, depois do `datas_corrigidas.csv`; chamada nos importadores de RJ, RS, PR,
   BA, GO e SC), `observacao.separar_notas` e `observacao.penaltis_nomeados` (Paulista e A2) e a coluna
   `nao_houve_jogo` do `placares_corrigidos.csv` (W.O. de verdade, D-59 A). Ficam abertos, com o motivo no registro:
   BRARJ1-009, BRAMG1-003, BRPA1-008, BRAM1-005 (D-13), SP-003, SP-018, SP-021, A2-024. RC5-100 feito em 16/12
   (registro "RC5-100" no fim de `pedidos.md`; 278 datas pelo Futebol Nacional; sobram 264 casos clube-dia sem 2ª
   fonte). D-67 feita em 16/12 (registro "D-67" no fim de `pedidos.md`: 8 anos de RJ, RS e PR pelo Futebol Nacional,
   `edicoes.FUTEBOL_NACIONAL`; os regionais do Gaúcho e os torneios à parte do Mineiro ficam). CL4-022 parte 1 feita em 16/12 (registro
   "CL4-022, parte 1" no fim de `pedidos.md`: 56 cidades pela frase "todos de X" ou "Nome (Cidade)" da página; de 182 para
   120 sem cidade; os sem fonte ficam vazios, decisão do Guilherme; amistosos do Catarinense fora e 1924, 1935 e 1954 pelo
   Futebol Nacional). Parte 2 do CL4-022 e RC5-009 feitos em 16/12 (registro "CL4-022, parte 2, e RC5-009" no
   fim de `pedidos.md`: as separações de 08/12 já estavam resolvidas pela RC5-102 e pela D-60; o Operário de Cambará
   separado do de Ponta Grossa em 1961-1962). **Falta:** o Independente-PR (espera 3ª fonte). **Potiguar (`bra-rn-1`, 15º do
   RNF) feito em 16/12** (o Guilherme deu o ok e aprovou o escopo; registro "Potiguar" no fim de `pedidos.md`). **Paraibano
   (`bra-pb-1`, 16º) feito em 16/12** (registro "Paraibano" no fim de `pedidos.md`). **Maranhense
   (`bra-ma-1`, 17º) feito em 16/12** (registro "Maranhense" no fim de `pedidos.md`). **Sergipano
   (`bra-se-1`, 18º) feito em 22/12** (registro "Sergipano" no fim de `pedidos.md`; as páginas da RSSSF vieram do
   Internet Archive, com o site fora do ar). Os outros 9 estaduais (DF, PI, ES, TO, AC, RO, RR, MS, AP): propostas de
   escopo feitas em paralelo em 22/12 (uma por agente, no scratchpad da sessão), esperando o Guilherme; a construção em
   lotes de 2-3, cada um numa cópia separada, e só com a RSSSF de volta. **Sul-Mato-Grossense (`bra-ms-1`, 26º) feito em
   22/12** numa cópia separada (registro "Sul-Mato-Grossense" no fim de `pedidos.md`; as páginas da RSSSF vieram do
   Internet Archive, com o site fora do ar).
   **Escopo do Sul-Mato-Grossense (`bra-ms-1`, 26º do RNF), aprovado pelo Guilherme em 22/12:**
   - 1979 a 2026, 48 edições (o campeonato começa com a divisão do estado, em 1º/1/1979; antes, os clubes de MS jogavam o
     Mato-Grossense, `bra-mt-1`). Fica de fora 2027. Nenhum título dividido.
   - Campeão: RSSSF (`tablesfq/mscamp.htm`), Wikipédia e Futebol Nacional concordam em 1979-2024; 2025 e 2026 (Operário)
     pela Wikipédia e pelo Futebol Nacional. Vice por duas das três fontes; 1987: Corumbaense (a final da página; a
     Wikipédia dá o Operário; decisão do Guilherme); 1986, 1989, 1990 e 1991 só pela Wikipédia, com nota (decisão do
     Guilherme).
   - Jogos: RSSSF (`tablesfq/ms{ano}.htm`: 1979-1983, 1985, 1987, 1988, 1994-2024 e 2026); ogol de 2008 a 2026; Futebol
     Nacional em 1998, 2020 e 2023 (D-60) e em 2025 (sem página). Sem jogos (só pódio): 1984 (só a campanha do campeão e a final
     jogada de novo em 1985, com nota; decisão do Guilherme), 1986, 1989-1991 (sem página), 1992 e 1993 (só a
     classificação final).
   - Clubes: o Operário de Campo Grande (3374) e o Operário Atlético Clube, de Dourados (o "Operário de Dourados" do
     Mato-Grossense; jogou 2023 em Caarapó: o ogol 110995 vai para o código do cadastro, `CORRIGE_OGOL`); os Comerciais de
     Campo Grande, de Ponta Porã e de Jardim; Novo FC = Novoperário; clubes antigos à parte dos de hoje pela fundação da
     ficha do ogol (EC Aquidauana, Dourados EC, SE Nova Andradina, Naviraiense 1994, os Ivinhemas, Costa Rica 1998).
   - Ficam para a etapa 4: a Série B, o Torneio Início e as taças.
   **Brasiliense (`bra-df-1`, 19º) feito em 22/12** numa cópia separada (registro "Brasiliense" no fim de
   `pedidos.md`; as páginas vieram do site da RSSSF, que voltou no meio da construção).
   **Roraimense (`bra-rr-1`, 25º) feito em 22/12** numa cópia separada (registro "Roraimense" no fim de `pedidos.md`;
   as páginas da RSSSF vieram do Internet Archive, com o site fora do ar).
   **Escopo do Roraimense (`bra-rr-1`, 25º do RNF), aprovado pelo Guilherme em 22/12:**
   - 1946 a 2026, 73 edições: 1946, 1948-1956, 1960-1965, 1967-1970 e 1974-2026. Ficam de fora o campeonato da cidade de
     Boa Vista (1924-1942), 1943-1945, 1947, 1959, 1966 e 1973 (campeão desconhecido ou não disputado), 1957 e 1958 (não
     concluído e não realizado; a RSSSF dá o Baré), 1971 (cancelado pelo TJD), 1972 (campeão incerto), o amador de 1995
     (River, "doubtful") e 2027. 1946 entra com nota (organizado pelos clubes, antes da federação).
   - Campeão: RSSSF (`tablesr/rrcamp.htm`), Wikipédia (seção "O Estadual") e Futebol Nacional; com divergência, duas das
     três: 1954 Baré (com nota), 1960 Baré, 1967 Baré, 1968 Baré, 1976 Atlético Roraima (com nota; a Wikipédia dá o Baré),
     1979 Atlético Roraima; 2025 e 2026 (GAS) pela Wikipédia e pelo Futebol Nacional. Vice por duas das três fontes
     (Wikipédia, Futebol Nacional e a tabela ou a final da página); com uma fonte só, ou nenhuma, indefinido.
   - Jogos: RSSSF (`tablesr/rr{ano}.htm` e `rr199597.htm`: 1953, 1961, 1970, 1974, 1977, 1978, 1981, 1985, 1986 e
     1995-2023 e 2026, as de 2023 e 2026 baixadas do site em 23/12); ogol de 2008 a 2026; Futebol Nacional em 1983 e
     1984 (sem página), 1954, 2021 e 2024 (D-60) e 2025 (sem página). Sem jogos (só pódio): 29 edições (as 27 com 0 a 2 jogos em todas as fontes e 1989 e 1994, com uns
     poucos jogos soltos; decisão do Guilherme).
   - Clubes: o River (15722, fundado em 1973) pelo ogol; Flamengo, Operário, Rio Branco, São Francisco e São Paulo só pela
     RSSSF (`rs-rr1-`), sem casar com os homônimos de outros estados; "Roraima" é o Atlético Roraima e "Sampaio"/"Grêmio"
     é o GAS.
   - Ficam para a etapa 4: a 2ª divisão (amadora), o Torneio Início, os turnos e a seletiva da Série D.
   **Escopo do Brasiliense (`bra-df-1`, 19º do RNF), aprovado pelo Guilherme em 22/12:**
   - 1959 a 2026, 68 anos e 71 edições: em 1964, 1965 e 1966 houve um campeonato amador e um profissional (as três
     fontes dão os dois campeões); o amador é a edição "<ano> Amador", só com campeão e vice (como as duas ligas do
     Paulista de 1913-1926). Fica de fora 2027.
   - Campeão: RSSSF (`tablesae/dfcamp.htm`), Wikipédia e Futebol Nacional concordam em todos os anos; 2025 e 2026 (Gama)
     pela Wikipédia e pelo Futebol Nacional (a lista da RSSSF vai até 2024). Vice por duas das três fontes (Wikipédia,
     Futebol Nacional e a tabela da página); 1976: Grêmio Brasiliense (Futebol Nacional e a página); 1964 amador: Dínamo,
     com nota (o Futebol Nacional divide o vice com o Nacional); 1960: vice dividido entre Guará e Planalto (sem vice
     na coluna, com nota).
   - Jogos: RSSSF (`tablesae/df{ano}.htm`: 1960-1963, 1966, 1967, 1970-1982, 1984, 1986-1989, 1994-2012, 2014, 2015,
     2017-2021, 2023, 2024 e 2026); ogol de 2001 a 2026 (2025 sem página da RSSSF); Futebol Nacional em 1959, 2013, 2016
     e 2022 (D-60). Sem jogos (só pódio): 1964, 1965, 1968, 1969, 1983, 1985, 1990-1993 e os três amadores.
   - Clubes: o Grêmio Esportivo Brasiliense (1959-1977) não é o Brasiliense FC; Pioneira = Taguatinga EC; Campineira =
     Sobradinho EC; o CFZ de Brasília é o "Candango EC" do cadastro comum (3191); o Dom Pedro (3228) e o Real Brasília
     (115301) ficam separados, como no ogol.
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Início e as taças.
   **Rondoniense (`bra-ro-1`, 24º) feito em 22/12** numa cópia separada (registro "Rondoniense" no fim de
   `pedidos.md`; as páginas vieram do site da RSSSF, que voltou no meio da construção, menos a de 1998 e a de 1999, que no
   site são o feminino: ficam as cópias antigas do Internet Archive).
   **Escopo do Rondoniense (`bra-ro-1`, 24º do RNF), aprovado pelo Guilherme em 22/12:**
   - 1945 a 2026, 82 edições. 1945-1990 é a era amadora: até 1981, o campeonato da liga de Porto Velho (a lista de
     campeões rondonienses mais usada, RSSSF; até 1982 não havia estadual oficial); de 1982 a 1990, o estadual amador, com
     1988 (Paulistano) e 1990 (Ferroviário), que a Wikipédia e o Futebol Nacional dão e a RSSSF diz "not disputed".
     Profissional desde 1991. Ficam de fora os títulos de 1923-1926, o Torneio Territorial (1962, 1965, 1967 e 1974 no
     Futebol Nacional; fica para a etapa 4) e 2027.
   - Campeão: RSSSF (`tablesr/rocamp.htm`) e Wikipédia concordam em 1945-1986 e 1989; o Futebol Nacional só diverge nos
     anos do Torneio Territorial (fica a liga de Porto Velho, duas das três). 1987 só o Ferroviário, com nota sobre o São
     Paulo de Ji-Paraná, que a RSSSF também lista; 1991-2024 as três concordam; 2025 (Porto Velho EC) e 2026 (Guaporé) pela
     Wikipédia e pelo Futebol Nacional. Vice por duas das três fontes (Wikipédia, Futebol Nacional e a tabela da página);
     1946 e 1955 sem vice (sem acordo ou só uma fonte); nas 33 edições só com o pódio, nenhum vice tem duas fontes.
   - Jogos: RSSSF (`tablesr/ro{ano}.htm`: 1946, 1951, 1954, 1955, 1973 (só a final), 1975, 1976, 1985, 1986, 1991-2022,
     2024 e 2026); ogol em 1991 e de 2007 a 2026; Futebol Nacional em 1982-1984 e 1987 (sem página; 1987 com os 9 jogos
     com placar), 2023 (D-60) e 2025 (sem página). Sem jogos (só pódio): 33 edições (1945, 1947-1950, 1952, 1953,
     1956-1972, 1974, 1977-1981, 1988-1990).
   - Clubes: os Ariquemes (a SE Ariquemes, 214025, em 1992-2001; o Ariquemes AC em 1996; o Ariquemes FC, 11647, de 2008);
     o Porto Velho FC (1993-2000) à parte do Porto Velho EC (234449, "Gazin Porto Velho" no Futebol Nacional); o Jaru FC à
     parte do Jaruense; o CA Vilhenense e o EC Colorado (Pimenta Bueno) de 1991 no lugar das fichas mais novas do ogol;
     Real Desportivo = Real Ariquemes (62320); Ypiranga = Ipiranga; os clubes de Porto Velho da era amadora pelo nome, com
     "-RO" quando o nome já existe.
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Territorial, o Torneio Início e as taças.
   **Acreano (`bra-ac-1`, 23º) feito em 22/12** numa cópia separada (registro "Acreano" no fim de `pedidos.md`; o site
   da RSSSF caiu e voltou várias vezes: a lista de campeões e as páginas de 1921, 1930, 1946-1949, 1951, 1957 e 2026 vieram
   dele, as de 1973-2024 (42) são as cópias do Internet Archive, `rsssfbrasil/origem.json`).
   **Escopo do Acreano (`bra-ac-1`, 23º do RNF), aprovado pelo Guilherme em 22/12:**
   - 1919 a 2026, 98 edições em 96 anos. 1919-1988 é a era amadora (1919 e 1920, o Campeonato Riobranquense; a Liga
     Acriana de Esportes Terrestres até 1946; a Federação Acriana de Desportos de 1947 a 1988); profissional desde 1989.
     1962 em duas edições: "1962 Territorial" (o último campeonato do Território, Rio Branco) e "1962 Estadual" (o primeiro
     do Estado, Atlético Acreano). Ficam de fora 1922-1927 e 1931-1934 (não disputados; as três fontes concordam), 1929 (só
     a Wikipédia dá o Rio Branco, por um jornal; a RSSSF e o Futebol Nacional dizem que não houve) e 2027. 1919 e 1920
     entram com nota (o Futebol Nacional não os considera oficiais; a RSSSF e a Wikipédia os contam, pela revista da
     federação).
   - Campeão: RSSSF (`tablesae/accamp.htm`), Wikipédia e Futebol Nacional concordam, menos 1930 (A.A. Militar, duas das
     três; o Futebol Nacional dá a A.A. Acreana) e 1962 (o Futebol Nacional troca os rótulos das duas edições); 1978:
     Juventus, com nota (as três listas; a página de 1978 da RSSSF, de 2010, dá o Rio Branco por decisão fora de campo);
     2025 (Independência) e 2026 (Santa Cruz) pela Wikipédia e pelo Futebol Nacional. Vice por duas das três fontes
     (Wikipédia, Futebol Nacional e a tabela da página): 1946 América, 1951 Independência (o Futebol Nacional divide o
     vice); 1940, 1941 e 1943-1945 sem vice.
   - Jogos: RSSSF (`tablesae/ac{ano}.htm`: 1921, 1930, 1946-1949, 1951, 1957, 1973, 1976, 1980, 1984, 1988-1992,
     1994-2008, 2010-2015, 2017-2021, 2023 e 2026; 1949, 1973, 1980 e 1988 com um jogo só, 1992 e 1994 só a campanha do Rio
     Branco); ogol de 2002 a 2026 (o calendário de 2001 não é o do campeonato); Futebol Nacional em 1919, 1920 e 1958 (4 a 6
     jogos, decisão do Guilherme), 1950 e 2025 (sem página) e 1978, 1993, 2009, 2016, 2022 e 2024 (D-60). Sem jogos (só
     pódio): 42 edições (1928, 1935-1945, 1952-1956, 1959-1972 com as duas de 1962, 1974, 1975, 1977, 1979, 1981-1983 e
     1985-1987).
   - Clubes: os de Rio Branco da era amadora só pela RSSSF (`rs-ac1-`, com "-AC" quando o nome já existe): Ypiranga, Acreano
     SC (1919-1921), AA Acreana e AA Militar (1930), o Militar FBC (vice de 1938) à parte da AA Militar, América, Fortaleza,
     Comercial, Duque de Caxias, Grêmio Sampaio (1967); o Grêmio Acreano é de Sena Madureira (1994-1996); "Atlético" é o
     Atlético Acreano (3121) e "S Guiomar"/"Senador Guiomar" é a ADESG (3085); o Santa Cruz (320317, de 2022) entra pelo
     ogol.
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Início e as taças/turnos.
   **Piauiense (`bra-pi-1`, 20º) feito em 22/12** numa cópia separada (registro "Piauiense" no fim de `pedidos.md`; as
   páginas da RSSSF vieram do Internet Archive, com o site fora do ar; 2025 e 2026 do ogol).
   **Escopo do Piauiense (`bra-pi-1`, 20º do RNF), aprovado pelo Guilherme em 22/12:**
   - 1916 a 2026, 128 edições: as 86 da Federação (1941-2026, sem lacuna) e as 42 das ligas de cidade de 1916-1940 (19 de
     Parnaíba, LSP e LPET; 23 de Teresina, DPET, LST, LPSA, LPST e LTET), uma edição por liga, com a sigla na temporada
     ("1918 LSP", "1918 DPET"; nome oficial "Campeonato Piauiense (LSP)"), só com o campeão. Ficam de fora 1936 em Parnaíba
     (o Paysandu, só a Wikipédia; decisão do Guilherme), os outros anos sem campeão conhecido em Parnaíba (1920, 1923,
     1932-1934), 1916-1917 em Teresina (não houve) e 2027.
   - Campeão: RSSSF (`tablesfq/picamp.htm`), Wikipédia e Futebol Nacional concordam, menos 1943: Flamengo (RSSSF e
     Wikipédia; o Futebol Nacional dá o Botafogo, com os jogos de outro torneio, que não entram; decisão do Guilherme).
     1975: título dividido entre River e Tiradentes (as três). 2025 e 2026 (Piauí) pela Wikipédia e pelo Futebol Nacional.
     Vice por duas das três fontes (Wikipédia, Futebol Nacional e a tabela ou a final da página); sem vice em 1943, 1945,
     1947, 1969 (sem acordo), 1975 e nas 42 ligas; 2025: Fluminense (o resumo do Futebol Nacional dá o Altos, por erro).
   - Jogos: RSSSF (`tablesfq/pi{ano}.htm`: 1955, só os do Ríver, 1960-1965, 1970, 1971, 1973-1977, 1981, 1983, 1984,
     1986-1991, 1995-2024, menos 2022, e 2026, baixada do site em 23/12); ogol de 2000 a 2026 (2025 só nele: sem página
     da RSSSF); Futebol Nacional
     em 1950 (sem página) e em 1978, 1980 e 2022 (D-60). Sem jogos (só pódio): 70 edições (as 42 ligas; da Federação,
     1941-1949, 1951-1954, 1956-1959, 1966-1969, 1972, 1979, 1985, 1992-1994 e 1982, com 3 jogos: decisão do Guilherme).
   - Clubes: o Parnahyba SC é o Parnaíba do ogol (3384, de 1913); o Paysandu de Parnaíba é o 62016 do ogol
     ("Paysandu-PI"); os clubes antigos de Teresina (Botafogo, Artístico, Auto Esporte, Militar, Theresinense, Tiradentes AC,
     Palmeiras, Rio Negro, Santa Cruz, Cruzeiro) e de Parnaíba (Belga, International, Piauhy, e Artístico, Fluminense e
     Flamengo "(Parnaíba)") só pela RSSSF, à parte dos de mesmo nome de hoje; o "4 de Julho" das páginas é lido como
     "Quatro de Julho" (o nome que começa por número não era lido nas tabelas).
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Início, a Copa Piauí e as taças de turno.
   **Tocantinense (`bra-to-1`, 22º) feito em 23/12** numa cópia separada (registro "Tocantinense" no fim de
   `pedidos.md`; as páginas da RSSSF vieram do site em 22/12, na pesquisa do escopo; a lista de artilheiros, `totops.htm`,
   é a cópia do Internet Archive, com o site fora do ar em 23/12, `rsssfbrasil/origem.json`).
   **Escopo do Tocantinense (`bra-to-1`, 22º do RNF), aprovado pelo Guilherme em 22/12 (versão 2, refeita com a RSSSF):**
   - 1993 a 2026, 34 edições, as profissionais, que a Federação Tocantinense reconhece. Ficam de fora as 4 amadoras de
     1989-1992 (as três fontes dizem que a federação não as reconhece), o Torneio da Integração do Norte (anos 1970), a
     "Tocantins Cup" de 1997 (outro torneio, na mesma página da RSSSF) e 2027. Nenhum título dividido.
   - Campeão: RSSSF (`tablessz/tocamp.htm`), Wikipédia ("Predefinição:Campeões do Campeonato Tocantinense de Futebol") e
     Futebol Nacional concordam em todos os anos; 2025 (Araguaína) e 2026 (Tocantinópolis) pela Wikipédia e pelo Futebol
     Nacional (a lista da RSSSF vai até 2024; a página de 2026 também dá o Tocantinópolis). Vice por duas das três fontes
     (Wikipédia, Futebol Nacional e a tabela ou a final da página): 1993 Intercap (a página e o Futebol Nacional; a
     Wikipédia dá o Gurupi); nos outros anos as três concordam.
   - Jogos: RSSSF (`tablessz/to{ano}.htm`: 1993-2008, 2010-2023 e 2026); ogol de 2008 a 2026 (2010 vazio); Futebol
     Nacional em 2009 e 2024 (D-60: a página para no fim da 1ª fase e só tem a tabela sem placares) e 2025 (sem página).
     Nenhuma edição só com o pódio. Os resultados dados fora de campo entram como W.O. sem gols (D-15): 1999 (os 4 jogos
     contra o Paraíso excluído), 2009 (os 18 do Ipiranga), 2018 (os 5 do Paraíso) e 2023 (os 7 do Palmas).
   - Clubes: o Intercap (1993-2006) à parte do Paraíso EC do ogol (3293, o "antigo Intercap" de 2007 em diante); o Paraíso
     EC de 1999 é clube próprio, "Paraíso EC (1999)" (decisão do Guilherme); o Clube Atlético Tocantinense (2002-2005) é o
     Tocantins FC de Palmas (15739, troca de nome; a ficha do ogol dá a fundação em 1999, sem contradição; decisão do
     Guilherme); "Tocantins" é o Tocantins EC de Miracema (94479), menos em 2008-2013 (o Tocantins FC); o Miracema EC é
     outro clube; União Araguainense (1993-1996) = União Atlético (276477); Ricanato (2016) = Capital FC e NC Paraíso
     (2021-2022) = Nova Conquista, como no ogol; o Clube dos XXX (Araguaína) e o Miranorte só pela RSSSF (`rs-to1-`).
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Início e as taças de turno.
   **Amapaense (`bra-ap-1`, 27º) feito em 23/12** numa cópia separada (registro "Amapaense" no fim de `pedidos.md`; as
   páginas da RSSSF vieram do site, baixadas pela pesquisa em 22/12; as de 1945, 1955, 1958, 1984 e 1986, ligadas nas
   páginas vizinhas, dão 404).
   **Escopo do Amapaense (`bra-ap-1`, 27º do RNF), aprovado pelo Guilherme em 22/12 (versão 2, com a RSSSF):**
   - 1944 a 2026, 81 edições. 1944-1990 é a era amadora (46 edições); profissional desde 1991 (35). Uma competição só, com
     a era na observação de cada edição. Ficam de fora 1949 (a Wikipédia, pelo site da federação, diz "Não disputado"; a
     RSSSF e o Futebol Nacional dão o Macapá, o Futebol Nacional como "Desconhecido"; decisão do Guilherme), 1996 (não
     disputado nas três fontes) e 2027.
   - Campeão: RSSSF (`tablesae/apcamp.htm`), Wikipédia (tabelas "Fase amadora" e "Fase profissional") e Futebol Nacional
     concordam em 1944-2024, menos 1972: Santana campeão e São José vice (Wikipédia e Futebol Nacional, com a história dos
     3 jogos novos; a RSSSF dá título dividido; decisão do Guilherme, com nota); 2025 (Trem) e 2026 (Santos) pela
     Wikipédia e pelo Futebol Nacional (2026 também pela página da RSSSF). Panair (1944) = Macapá; Trem Beneficente = Trem.
     2015: Santos (a última linha da página da RSSSF diz "Trem are champions", por erro). Vice por duas das três fontes
     (Wikipédia, Futebol Nacional e a tabela ou a final da página): sem vice em 33 edições (16 só com a Wikipédia, 17 sem
     nenhuma lista).
   - Jogos: RSSSF (`tablesae/ap{ano}.htm`: 1944, 1973, 1975, 1976, 1985 (só as finais), 1991-1995, 1997-2009, 2011,
     2013-2020, 2022, 2023 e 2026); ogol de 2012 a 2026 (antes, o calendário do ogol é vazio); Futebol Nacional em 1962,
     1964 e 2025 (sem página) e em 1965, 1974, 2010, 2012, 2021 e 2024 (D-60). Sem jogos (só pódio): 37 edições (as 32 sem
     jogos em nenhuma fonte, 1945-1948, 1950-1961, 1966-1971, 1978-1984, 1986, 1987 e 1990, e as de 3 a 9 jogos no Futebol
     Nacional sem a final: 1963, 1972, 1977, 1988 e 1989; decisão do Guilherme).
   - Clubes: os 10 do cadastro comum (Macapá, Amapá, Cristal, Independente-AP de Santana, Santana, Oratório, Santos-AP,
     Trem, Ypiranga-AP, São José-AP); pelo ogol, o São Paulo-AP (3467, de 1988) e a Portuguesa-AP (270734, de 2014); só pela
     RSSSF ou pelo Futebol Nacional (`rs-ap1-`): Construção e Cumaú (1944), Juventus, CEA Clube, América, Atlético Latitude
     Zero e Municipal (1962-1967), Guarany ("Guarani" nos jogos das páginas), Treze de Setembro, União, Londrina, Aliança
     (Santana), Mazagão e Ruy Barbosa (Ferreira Gomes).
   - Ficam para a etapa 4: a 2ª divisão (`ap2004l2` e outras), o sub-20, o Torneio Início e as taças/turnos.
   **Capixaba (`bra-es-1`, 21º) feito em 23/12** numa cópia separada (registro "Capixaba" no fim de `pedidos.md`; as 74
   páginas da RSSSF vieram do site, baixadas pela pesquisa do escopo em 22/12; o ogol tem jogos de 2006 em diante).
   **Escopo do Capixaba (`bra-es-1`, 21º do RNF), aprovado pelo Guilherme em 22/12 (versão 2, com as páginas da RSSSF):**
   - 1917 a 2026, 110 edições. 1917-1929 é a Taça Cidade de Vitória (só clubes da capital), que a federação (FES)
     reconhece como estadual (as três fontes contam); 1930-1961, o campeão da capital (em 1930, 1936, 1944 e 1950-1953, a
     Taça Estadual, contra o campeão do Sul); campeonato único desde 1962. Fica de fora 2027. Nenhum título dividido.
   - Campeão: RSSSF (`tablesae/escamp.htm`, até 2024), Wikipédia e Futebol Nacional concordam em todos os anos; 2025 (Rio
     Branco) e 2026 (Porto Vitória) pela página da RSSSF, pela Wikipédia e pelo Futebol Nacional. Vice por duas das três
     fontes (Wikipédia, Futebol Nacional e a tabela ou a final da página); 1951: Comercial de Alegre (Futebol Nacional, com os
     jogos da final; decisão do Guilherme); só a Wikipédia dá o vice (1918, 1924, 1928, 1929, 1931, 1937, 1939, 1940, 1946, 1949,
     1954, 1956-1959) ou nenhuma fonte: indefinido (decisão do Guilherme).
   - Jogos: RSSSF (`tablesae/es{ano}.htm`, 69 edições: 1932, 1936, 1940, 1942, 1944, 1945, 1947, 1948, 1950, 1953, 1954,
     1958-1960, 1970, 1972-1989 e 1991-2026; 2014 sem os 18 W.O. do Aracruz, que desistiu depois da divulgação da tabela,
     com nota: decisão do Guilherme); ogol de 2006 a 2026 (completa as páginas de 2015, 2022 e 2024-2026); Futebol Nacional
     em 1921, 1926, 1955 e 1964 (sem página), 1917, 1919, 1927, 1929, 1951, 1956, 1969 e 1971 (3 a 9 jogos; decisão do
     Guilherme) e 1957 e 1990 (D-60), e os jogos que a página não traz em 1958 e 1975 (`importar.JOGOS_DO_FN`). Sem jogos
     (só pódio): 27 edições (1918, 1920, 1922-1925, 1928, 1930, 1931, 1933-1935, 1937-1939, 1941, 1943, 1946, 1949, 1952,
     1961-1963 e 1965-1968).
   - Clubes: o Rio Branco AC (3426; "Rio Branco FC" até 1941, "(Cariacica)" e "Rio Branco/C") e o Rio Branco FC de Venda
     Nova (208784; "/VN", "VNI"); o Linhares EC (20122) em 1991-2002 e o Linhares FC (9783) de 2006 em diante; a AA Colatina
     (18516) em 1978-1996 e o Colatina SE (43251) em 2011-2014; o Vilavelhense dos anos 1940 ("Vilavelhense 1940") à parte do
     de hoje (3534, de 2002); o América de Vitória à parte do de Linhares (1973-1982); os Comerciais de Castelo, Alegre (também o
     de 1951) e Muqui; os Santos de Vitória (1942), de Aribiri (1963-1964) e de Barra de São Francisco; o
     "Nova Venécia" de 2002-2003 é o SE Veneciano (nota das páginas); Conilon = Botafogo de Jaguaré (56557); o Capixaba de
     1997 e de 2025-2026 é o Capixaba Sport Club de Guaçuí (43253, de 1917); os clubes antigos de Vitória (América,
     Americano, Caxias, Santo Antônio, Vale do Rio Doce, Ferroviário...) só pela RSSSF (`rs-es1-`).
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Início, a Copa Espírito Santo, a Taça Cidade de Vitória depois de 1961 e
     os campeonatos do Sul.
   **Escopo do Sergipano (`bra-se-1`, 18º do RNF), aprovado pelo Guilherme em 22/12:**
   - 1918 a 2026, 103 edições. Ficam de fora 1919, 1925, 1926, 1930, 1931 e 1938 (não disputados; as três fontes
     concordam) e 2027.
   - Campeão: RSSSF (`tablessz/secamp.htm`), Wikipédia e Futebol Nacional concordam; 1982 dividido entre Itabaiana e
     Sergipe (as três); 2000: Sergipe, com nota (a Wikipédia dá o título "sub judice" e conta também o Confiança, que o
     pede na Justiça; o Futebol Nacional não dá campeão; decisão do Guilherme). 2025 e 2026 pela Wikipédia e pelo Futebol
     Nacional. Vice por duas das três fontes (Wikipédia, Futebol Nacional e a tabela da página); sem acordo e sem página,
     indefinido (1969).
   - Jogos: RSSSF (`tablessz/se{ano}.htm`: 1918, 1943-1954, 1956-1961, 1972-2026); ogol de 2001 a 2026; Futebol Nacional
     em 1968-1971 (sem página) e onde a RSSSF tiver menos de 90% dos jogos dele (D-60: 1918 entrou na coleta). Sem jogos
     (só pódio): 25 edições do escopo (1920-1924, 1927-1929, 1932-1937, 1939-1942, 1955, 1962-1967); 1990, 1991 e 1997
     entram com os jogos das páginas, baixadas do site em 23/12 (como 2005, 2007, 2010 e 2022, que vinham do ogol).
   - Clubes: três Olímpicos (Aracaju/Pirambu 15728, Itabaianinha 3372); Lagarto EC (241324) até 1998 x Lagarto FC (2009);
     São Cristóvão de Carmópolis até 2003 x o do ogol (2006); o Riachuelo duplicado no ogol (3424 = 39066).
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Início e as taças.
   **Escopo do Maranhense (`bra-ma-1`, 17º do RNF), aprovado pelo Guilherme em 16/12:**
   - 1918 a 2026, 105 edições. Ficam de fora 1929, 1936 e 1939 (não disputados), 1931 (suspenso) e 2027 (as três
     fontes concordam).
   - Campeão: RSSSF (`tablesfq/macamp.htm`), Wikipédia e Futebol Nacional concordam em todos os anos; 2025 (Maranhão) e
     2026 (IAPE) pela Wikipédia e pelo Futebol Nacional (a lista da RSSSF vai até 2024). Vice por duas das três fontes
     (Wikipédia, Futebol Nacional e a tabela da página da RSSSF); sem acordo e sem página, vice indefinido.
   - Jogos: RSSSF (`tablesfq/ma{ano}.htm`: 1919, 1921, 1924-1926, 1934, 1947, 1948, 1962, 1964, 1972-2024 e 2026); ogol
     de 2000 a 2026 (2025 sem página da RSSSF); Futebol Nacional em 1920, 1933 (só 8 jogos, decisão do Guilherme), 1935 e
     1967 e onde a RSSSF tiver menos de 90% dos jogos dele (D-60: 1934 e 1947 entraram na coleta). Sem jogos (só pódio):
     38 edições (1918, 1922, 1923, 1926, 1927, 1928, 1930, 1932, 1937, 1938, 1940-1946, 1949-1961, 1963, 1965, 1966,
     1968-1971 e 1976; 1926 e 1976 entraram na coleta: a página de 1926 só traz a tabela e a de 1976, ligada na lista, não
     existe).
   - Clubes: o Boa Vontade (1980-1999) é o Lago Verde do ogol; o Americano é de Bacabal (`registro.FICHA_COMUM`); o São
     José de São Luís (1972-1985) e o Nacional de São Luís (1962-1964) à parte dos de mesmo nome do ogol.
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Início e as taças.
   **Escopo do Paraibano (`bra-pb-1`, 16º do RNF), aprovado pelo Guilherme em 16/12:**
   - 1919 a 2026, 104 edições. Ficam de fora 1908-1918 (não oficiais pela RSSSF), 1922 (Torneio Centenário da
     Independência, vencido pelo Pytaguares: a RSSSF diz que não houve campeonato e a Wikipédia diz que não há consenso;
     decisão do Guilherme), 1930 (abandonado pela Revolução de 1930), 1951 (não realizado), 1985 (não concluído) e 2027.
   - Campeão: RSSSF (`tablesfq/pbcamp.htm`), Wikipédia e Futebol Nacional concordam em todos os anos. 1975: título
     dividido entre Treze, Campinense e Botafogo (RSSSF e Futebol Nacional; a página conta a decisão do STJD; a Wikipédia
     dá só Botafogo e Treze; decisão do Guilherme). Vice por duas das três fontes (Futebol Nacional, Wikipédia e a
     tabela da página da RSSSF); 2001 sem vice (sem acordo) e 1975 sem vice (título dividido).
   - Clubes: o América, o Santa Cruz e o Internacional de João Pessoa dos anos 1920-1930 são outros clubes que os de mesmo
     nome do ogol (fundados em 1944, 1939 e 1959: regra do Baiano); "Nacional (P)" e "Nacional (C)" de 1984 e 1991 são os
     dois Nacionais (Patos e Cabedelo); o Atlético de Sousa (1975-1977) e o Botafogo de Cajazeiras (1974) à parte.
   - Jogos: RSSSF (`tablesfq/pb{ano}.htm`, 1919-2026, sem página em 1920, 1921, 1924-1927 e 1929); ogol de 2001 a 2026;
     Futebol Nacional em 1929 (25 jogos; nenhum outro ano abaixo de 90% dos jogos dele, D-60) e nas datas que faltam
     (23 anos com o arquivo do Futebol Nacional). Sem jogos (só pódio): 1920, 1921, 1924, 1925, 1926 e 1927.
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Início e as taças.
   **Escopo do Potiguar, aprovado pelo Guilherme em 16/12:**
   - 1919 a 2026, 107 edições (a conta da RSSSF Brasil, do Futebol Nacional e da Wikipédia). Ficam de fora 1918 (não
     terminou), 1942 (cancelado pela Segunda Guerra) e 2027 (ainda não jogado).
   - Campeão pelas três listas, que concordam (1921 Centro Esportivo, 1924 Alecrim, 1928 e 1929 ABC, onde a Wikipédia
     diverge ou duvida). 1925: título dividido entre Alecrim e ABC (D-07). Vice por duas das três listas.
   - Jogos: RSSSF (`tablesr/rn{ano}.htm`, 91 páginas de 1919 a 2024); ogol de 2001 a 2026 (base em 2015, 2016, 2018-2023 e
     2025); Futebol Nacional em 1941 e 1945 (D-60). 12 edições sem jogos, só com campeão e vice.
   - Clubes: o Centro Esportivo Natalense é o Atlético Potiguar; Potiguar (Mossoró), Potiguar de Parnamirim e Potyguar
     Seridoense (Currais Novos) separados; o Santa Cruz de Natal até 1966 e o Força e Luz de 1932-1941 à parte (as fichas
     do ogol são de 1965 e 1966: a pesquisa do escopo supunha o mesmo Santa Cruz, e a ficha mostrou outro); o CAP é o
     Atlético Piranhas.
   - Ficam para a etapa 4: a 2ª divisão, o Torneio Início e as taças.
   **Atenção:** o pacote da Série C tira o acesso e o rebaixamento das Séries B e D do banco (`pacote.serie_b_por_ano`).
   Reimporte a Série C só com o banco completo, ou ela perde os "rebaixado" (aconteceu no commit 1d570c32).
   **Escopo do Amazonense, aprovado pelo Guilherme em 02/12:**
   - 1914 a 2026, 110 edições (a conta da RSSSF Brasil e da Federação Amazonense, pela Wikipédia). O campeão bate entre a
     RSSSF e a Wikipédia em todos os anos.
   - Ficam de fora 1924, 1925 e 1926 (não disputados; o torneio que o Rio Negro venceu em 1926 era secundário e não conta)
     e 2027.
   - Vice pela Wikipédia (a lista da RSSSF não traz); 1930 e 1931 sem vice. Edições sem jogos, só com campeão e vice: uns
     43 anos de 1916 a 1962 (sem página da RSSSF; o ogol tem 1914 e de 1965 em diante).
   - O "Nacional Fast Club" da lista da RSSSF é o Fast Clube (Fast-AM), não o Nacional.
   - Fontes: RSSSF Brasil (`tablesae/am{ano}.htm`; o site ficou fora do ar em 02/12 e voltou no mesmo dia: as páginas do
     pacote são do site), ogol ("campeonato-amazonense") e Wikipédia ("Campeonato Amazonense de Futebol").
   - Ficam para a etapa 4: a Segunda Divisão, as taças e os outros torneios da FAF.
   **Escopo do Mato-Grossense, aprovado pelo Guilherme em 02/12:**
   - 1936 a 2026, 88 edições (a conta da RSSSF Brasil, que segue o livro "História do Campeonato Matogrossense
     1936-2018"). 1936-1942 entram como oficiais (a Wikipédia em português começa em 1943; os 24 títulos do Mixto que a
     Assembleia de MT citou em 2025 só fecham com o de 1937).
   - De 1936 a 1978 o estado não estava dividido: Operário e Comercial de Campo Grande jogam aqui. O Sul-Mato-Grossense
     (`bra-ms-1`) começa em 1979.
   - Ficam de fora 1929 (não oficial), 1939, 1940 e 1946 (não disputados pela RSSSF Brasil; a Wikipédia e a lista antiga da
     RSSSF dão o Atlético em 1946) e 2027.
   - 1944 entra com os jogos e sem campeão (jogo decisivo abandonado; como o Catarinense de 1933).
   - 1950 (Paulistano) e 1960 (Atlético): campeão da RSSSF Brasil, com nota (a Wikipédia põe "ou").
   - Vice pela Wikipédia (a lista da RSSSF não traz). Edições sem jogos, só com campeão e vice: 16 anos sem página da
     RSSSF e 10 páginas com uns poucos jogos soltos (26 edições); o ogol só tem jogos de 2003 em diante (cobre 2024,
     página só com o calendário, e 2025, sem página).
   - Fontes: RSSSF Brasil (`tablesfq/mt{ano}.htm`), ogol ("campeonato-mato-grossense") e Wikipédia ("Campeonato
     Mato-Grossense de Futebol").
   **Escopo do Paraense, aprovado pelo Guilherme em 02/12:**
   - 1908 a 2026, 114 edições (a conta da RSSSF e da Wikipédia). Nenhum título dividido, anulado ou de liga rival.
   - Ficam de fora 1906 (torneio não oficial, sem campeão), 1907, 1909, 1911, 1912, 1935 e 1946 (não disputados) e 2027
     (começa em janeiro de 2027).
   - Campeão e vice de todos os anos pela lista da RSSSF (`pacamp.htm` traz os dois); vices de 1916 e 1933 pela Wikipédia.
   - Edições sem jogos, só com campeão e vice: uns 37 anos de 1910 a 1967 sem página da RSSSF (404 no site); o ogol só tem
     jogos dos anos 2000.
   - Fontes: RSSSF Brasil (`tablesfq/pa{ano}.htm`; 2025 e 2026 existem sem link na lista), ogol ("campeonato-paraense")
     e Wikipédia ("Campeonato Paraense de Futebol Masculino").
   - Ficam para a etapa 4: Taça ACLEP, o "campeão do interior" e as outras competições da FPF.
   **Escopo do Alagoano, aprovado pelo Guilherme em 27/11:**
   - 1918 a 2026, 105 edições (a conta da FAF e da Wikipédia). 1918-1926: os campeonatos da Liga, títulos do CRB
     reconhecidos pela CBF em agosto de 2026 (Resolução da Diretoria nº 01/2026; nota oficial da FAF). A lista da RSSSF
     (`alcamp.htm`) é de antes e começa em 1927.
   - Ficam de fora 1931, 1932 e 1934 (suspensos), 1943 (não terminou; a FAF não conta), o Torneio Centenário de 1922
     (Santa Cruz de Penedo; a FAF não reconhece; 1922 é título do CRB) e a edição 2027 (começa em janeiro de 2027).
   - Título dividido: 1953 (ASA e Ferroviário; lista oficial da FAF e Wikipédia). A RSSSF dá só o ASA (final por W.O.).
   - Edições sem jogos, só com campeão e vice: 1918-1926 (os jogos só no PDF escaneado da FAF, "Campeonatos de Futebol
     das Ligas - 1918 a 1926", fonte para depois) e uns 30 anos de 1928 a 1989 sem página da RSSSF (o ogol só tem jogos
     a partir de 1995). Páginas que só trazem a tabela (1927) ou a final (1953) entram com o que trazem.
   - Fontes: RSSSF Brasil (`tablesae/al{ano}.htm`), ogol ("campeonato-alagoano"; 2026 só nele), Wikipédia
     ("Campeonato Alagoano de Futebol Masculino": campeão, placar, vice e semifinalistas) e a lista de campeões da FAF.
   - Ficam para a etapa 4: Copa Alagoas e as outras competições da FAF.
   **Escopo do Pernambucano, aprovado pelo Guilherme em 27/11:**
   - 1915 a 2026, 112 edições (a conta da FPF, da RSSSF e da Wikipédia; disputado sem interrupção). Nenhum título
     dividido, anulado ou de liga rival. "Super Campeonato" (1915, 1957, 1976, 1981, 1983) é só o nome da decisão.
   - A edição 2026/27 (novo calendário: Turno Forró em 2026, Turno Frevo em 2027) fica de fora até terminar, como faz
     o agente da Europa com as temporadas em andamento. No ogol, "2026" é a edição 210257 (a 225812 é a 2026/27).
   - Edições sem jogos, só com campeão e vice: 1991, 1992 e 1993 (a RSSSF nunca teve a página: 404 no site e no
     Internet Archive; o ogol só tem 2 jogos de 1991). Na coleta, 1991 entrou com esses 2 jogos, que são a final (Sport x
     Náutico): só 1992 e 1993 ficaram sem jogos.
   - Jogos antigos sem placar ("América won", "drew"): a vitória entra como no Mineiro ("awd", sem gols, vencedor na
     observação).
   - Fontes: RSSSF Brasil (`tablesfq/pe{ano}.htm`; lista em `pecamp.htm`; 1915-1970 do livro de Cordeiro e Cordeiro),
     ogol ("campeonato-pernambucano") e Wikipédia ("Campeonato Pernambucano de Futebol Masculino": campeão, vice, 3º e
     4º na tabela do artigo).
   - Ficam para a etapa 4: Copa Pernambuco, as divisões de baixo e as outras competições da FPF.
   **Escopo do Baiano, aprovado pelo Guilherme em 27/11:**
   - 1905 a 2026, 122 edições (a conta da FBF, da RSSSF e da Wikipédia).
   - 1915 e 1916: só o campeonato oficial; os da liga rival (LSB, campeões a AA da Bahia e o SC Palmeiras) ficam fora.
   - Títulos divididos: 1938 (o cisma deu dois campeonatos; Bahia e Botafogo) e 1999 (Bahia e Vitória).
   - Edições sem jogos (sem página da RSSSF nem jogos no ogol): 1938, 1961, 1962, 1963, 1969, 1971 e 1974; só com campeão
     e vice. Na coleta, também 1922-1935, 1970 e 1982: a lista da RSSSF tem o link, mas a página nunca foi criada (404
     no site e no Internet Archive), e o ogol não tem os jogos (a decisão de 25/11 vale para elas).
   - Fontes: RSSSF Brasil (`tablesae/ba{ano}.htm`; lista em `bacamp.htm`), ogol ("campeonato-baiano", jogos a partir de
     1999) e Wikipédia ("Campeonato Baiano de Futebol Masculino", tabela no próprio artigo).
   - Ficam para a etapa 4: Copa Governador do Estado e as outras competições da FBF.
   **Escopo do Catarinense, aprovado pelo Guilherme em 27/11:**
   - 1924 a 2026, 102 edições. Fica fora 1946, que não foi disputado (a federação estava suspensa pela CBD).
   - 1924 entra: a lista da RSSSF o marca como não oficial, mas a FCF homologou como estaduais os campeonatos da capital de
     1924, 1925, 1926, 1934, 1935 e 1936 (RSSSF, página de 1935); a Wikipédia também conta (Avaí com 19 títulos).
   - 1933 não terminou: entra com os jogos, sem campeão e sem vice, com nota.
   - 1935: só o campeonato da FCD (campeão o Figueirense); o paralelo da ACD (Joinville), que a FCF não reconhece, e o
     Torneio Início ficam fora.
   - Se a página de 1924 (planilha convertida em HTML) não for lida, 1924 entra sem jogos, só com o campeão.
   - Fontes: RSSSF Brasil (`tablessz/sc{ano}.htm`; lista em `sccamp.htm`), ogol ("campeonato-catarinense", jogos a partir
     dos anos 2000; 2026 só nele) e Wikipédia ("Campeonato Catarinense de Futebol Masculino").
   - Ficam para a etapa 4: Copa Santa Catarina, Recopa e as outras competições da FCF.
   **Escopo do Goiano, aprovado pelo Guilherme em 25/11:**
   - 1944 a 2026, 83 edições (a conta da FGF e da RSSSF): 1944-1962 é a era amadora (o campeonato de Goiânia, que a FGF
     conta como Goiano), profissional desde 1963. Nenhum título dividido.
   - Ficam fora (a FGF não reconhece): os campeonatos de Goiânia de 1940 e 1943 e o "Campeonato Estadual de Goiás"
     amador (capital x interior, cinco edições de 1947 a 1961; pode entrar depois, à parte, na etapa 4).
   - Edições sem jogos (a decisão do Cearense): 1946, 1950, 1951, 1960, 1963, 1965 e 1966 não têm página na RSSSF;
     entram só com campeão e vice, se outra fonte não tiver os jogos.
   - Fontes: RSSSF Brasil (`tablesfq/go{ano}.htm`; lista em `gocamp.htm`), ogol ("campeonato-goiano", jogos a partir dos
     anos 2000; 2026 só nele) e Wikipédia ("Campeonato Goiano de Futebol Masculino").
   **Escopo do Cearense, aprovado pelo Guilherme em 25/11:**
   - 1915 a 2026, 112 edições (a conta da FCF e da Wikipédia). Ficam fora 1913 (campeão desconhecido) e 1914 (Rio
     Branco; a FCF não reconhece e a RSSSF duvida que tenha existido). 1915-1919 (Liga Metropolitana) entram: a FCF
     reconheceu os títulos em 2008 (Ato nº 11/2008).
   - **Edições sem jogos entram**, só com campeão e vice (decisão do Guilherme, 25/11): 1916-1919 (a página só traz
     participantes e campeão) e 1924-1927, 1929-1932, 1934-1938 (sem página da RSSSF, sem jogos no ogol nem na
     Wikipédia). 1915 só tem a final. Pedir ao agente 1 que o carregador e o painel aceitem edição sem jogos. A mesma
     decisão vale para o Gaúcho de 1918 (campeões honoríficos: Brasil de Pelotas, Cruzeiro e 14 de Julho), a fazer.
   - 1992: título dividido entre Fortaleza, Ceará, Tiradentes e Icasa (`co_campeao` com os três outros; vice pela D-07).
   - 2004: sem final (liminar); o STJD deu o título ao Fortaleza. Vice o Ceará (venceu o 2º turno), com nota.
   - 2025: sem página da RSSSF; jogos do ogol, conferidos com o artigo da Wikipédia.
   - Fontes: RSSSF Brasil (`tablesae/ce{ano}.htm`; lista em `cecamp.htm`); quando o site não responde, a cópia do
     Internet Archive (`web.archive.org/web/2025id_/...`), anotada no relatório; ogol ("campeonato-cearense") e
     Wikipédia pt ("Campeonato Cearense de Futebol Masculino").
   - Ficam para a etapa 4: Torneio Início e Taça/Copa Fares Lopes.
   **Escopo do Paranaense, aprovado pelo Guilherme em 25/11:**
   - 1915 a 2026 (todos os anos disputados; RSSSF `tablesfq/pr{ano}.htm` e ogol "campeonato-paranaense").
   - 1980: título dividido entre Colorado e Cascavel (`co_campeao`; vice = o próximo que não é campeão, D-07).
   - 2002: duas edições. "2002" é o campeonato oficial da FPF (sem os clubes da Copa Sul-Minas; campeão o Iraty) e
     "2002 Supercampeonato" (com os da Sul-Minas; campeão o Atlético) entra com `oficial` = "não" e a nota de que o
     Athletico conta o título (a lista oficial da FPF não foi achada).
   **Escopo do Gaúcho, aprovado pelo Guilherme em 25/11:**
   - 1919 a 2026, 106 edições. Ficam fora 1918, 1923 e 1924, que não foram disputados (o ogol marca 1923 e 1924 como
     "Não Disputada").
   - 1930 entra: foi organizado pela FAGET, no lugar da FRGD, e a RSSSF conta o título.
   - 1919-1960, fase por regiões: entram a fase estadual e as decisões de zona e região que a página da RSSSF traz. Os
     campeonatos das cidades e das ligas locais ficam fora (são outras competições; só davam a vaga).
   - 2026: sem página da RSSSF; os jogos vêm do ogol.
   - Fontes: RSSSF Brasil (`tablesr/rs{ano}.htm`, 1919-2025), ogol ("campeonato-gaucho", 1919-2026) e Wikipédia pt.
   - Ficam fora (etapa 4): Copa FGF, Super Copa Gaúcha e Recopa Gaúcha. O Paulista A3 (`bra-sp-3`) fica para a etapa 2 (depois de todos os estaduais de 1ª divisão e das A2 dos
   estados à frente dele). Pendências do Carioca e do Mineiro: seção 9 de `coleta/comum/documentacao/bra-rj-1.md` e
   `bra-mg-1.md`.
2. **Correções da revisão: siga `docs/revisao/plano-coleta-brasil.md`** (o Guilherme mandou começar em 23/11).
   - Feito em 23/11: o "ERRADO NO AR" do Paulista (SP-011, SP-002, SP-007, SP-008 menos 2024-2025, QS-001, QS-006, SP-010,
     QS-015, SP-013, QS-005, SP-009, SP-012 e SP-001, este com a coluna `co_campeao`). Ids e como em
     `docs/coleta/pedidos.md`, seção "Correções da revisão — bra-sp-1 — 23/11/2026".
   - Feito em 23/11: A2-002 a A2-011 e A2-017 (seção "Correções da revisão — bra-sp-2 — 23/11/2026" de
     `docs/coleta/pedidos.md`).
   - Feito em 23/11: A2-001 (as 17 edições de 1967-1978 e 1980-1984). "ERRADO NO AR" do plano concluído.
   - 24/11: o Guilherme mandou seguir o resto do plano, competição a competição. Paulista em 4 partes:
     1. jogos (feita 24/11: SP-014, QS-013, QS-009, QS-004, QS-007, SP-018, QS-002, QS-003, QS-012, SP-019 e o vice de
        1928 APEA; seção "Correções da revisão — bra-sp-1 — 24/11/2026 (parte 1: jogos)" de `docs/coleta/pedidos.md`);
     2. leitor da API da FPF (feita 24/11: QS-008, SP-008 de 2024-2025, SP-004 com 2026, SP-021 em parte;
        `coleta/bra-sp-1/baixar_fpf.py` e `fpf_sp1.py`; seção "... (parte 2: FPF e 2026)" de `docs/coleta/pedidos.md`);
     3. `pacote.py` (feita 24/11: SP-015, QS-010, SP-023, SP-024, QS-011, SP-022 e o jogo falso de 1933; seção
        "... (parte 3: pacote.py)" de `docs/coleta/pedidos.md`);
     4. pódio (feita 24/11: SP-003, SP-017, SP-026, SP-027, W.O. "dns" de 1905-1910 e 1978 lido inteiro; seção
        "... (parte 4: pódio)" de `docs/coleta/pedidos.md`). Plano do Paulista concluído; sobra só o anotado lá.
   - A2 (`bra-sp-2`), em 3 partes. Feitas 24/11: A (jogos: A2-012 a 014, 016, 019, 020, 026 a 028) e B (pódio, artilheiros,
     clubes: A2-021, 022, 024, 025; 023 fica separado pela D-23 b). Seção "Correções da revisão — bra-sp-2 — 24/11/2026" de
     `docs/coleta/pedidos.md`.
   - Feito 24/11: A2 parte C (A2-015), por correções nas páginas da A2 (`rsssf_sp2.py`), sem mexer no leitor comum. O
     marcador "[unknown]" do leitor comum zera a data (serve para blocos sem data). Plano da A2 concluído.
   - Feito 24/11: Série C (QC-002, QC-009, QC-011, QC-012, SC-016, SC-018, SC-021, CL-028 na parte da C). Datas
     corrigidas por jogo em `data/coleta/<slug>/datas_corrigidas.csv` (aplicador `coleta/comum/datas_corrigidas.py`; o
     mesmo serve à D e à Copa, já com os arquivos gerados); cidade em português por `registro.cidade_pt`.
   - Feito 24/11: Série D (QC-001, SD-011, QC-003, CL-028 na parte da D; D-03 no Espírito Santo FC). Correção de ficha
     comum a todas as coletas em `registro.FICHA_COMUM` / `registro.corrigir_ficha` (Botafogo-DF, AA Araguaia).
   - Feito 24/11: Copa do Brasil (QC-005, QC-004, CB-007 e QC-008 pela D-14 C, CB-005 anotado pela D-13, CL-028).
   - Feito 24/11: "Todas as coletas Brasil" (QC-006: as 100 datas entram nos `datas_corrigidas.csv` da C, D e Copa;
     QC-007: `observacao.TRADUCOES` e `observacao.limpar_gols_texto`, também na A2).
   - Feito 24/11: D-10 (SC-029). Série C de 1987 (Módulos Azul e Branco, duas temporadas: "1987 Azul" e "1987 Branco";
     decisão do Guilherme em 24/11: entram na C, como no Bola) e 2000 (Módulos Verde e Branco), pelo Bola n@ Área
     (`baixar_bola.py`, `bola_c.py`, `importar.montar_bola`); coluna nova `oficial` ("não") em `edicoes.csv`.
   - **Plano da revisão do Brasil (`docs/revisao/plano-coleta-brasil.md`) concluído em 24/11.** Próximo: o que o Guilherme
     mandar (o Mineiro estava na fila, seção 4).
   - Em `coleta/bra-sp-1/importar.py`, as correções por jogo usam o nome de exibição do clube (CLUBES_FORA, JOGOS_FORA,
     PONTOS_FORA_DE_CAMPO, JOGOS_EXTRA_WO, JOGO_CORRIGIDO, JOGOS_EXTRA): se um nome não casar, o importador para com erro
     (não passa calado). `RSSSF_FORA` e `JOGOS_ANULADOS` usam o nome como está na página e tiram o jogo antes do ogol.
   - Os jogos do Futebol Nacional que a revisão baixou estão em `revisao/QS/fn_jogos.json` (só leitura): 3ª opinião
     de placar e data sem baixar de novo.
   - Ao corrigir, cite os ids em `docs/coleta/pedidos.md`; a revisão confere de novo.
3. **Séries C e D e Copa:** os achados SC, SD, CB e CL foram tratados (seções "revisão ... parte 1 a 4" de
   `docs/coleta/pedidos.md`), mas `docs/revisao/achados.csv` ainda marca "aberto". Quem atualiza é a revisão; se ela
   pedir de novo, responda pelo id.
4. **Autores dos gols e cartões pelas fichas de jogo do ogol:** cerca de 8 mil pedidos (~3 h) só na Série C. Prioridade
   baixa, e cartões mais baixa ainda (decisão de 20/11). Só se ele pedir.

5. **Fique de olho em `docs/coleta/pedidos.md`:** respostas do agente 1 e pedidos novos da revisão.

## 4. Como fazer uma competição nova

Copie a competição mais parecida e adapte:
- **estadual com página da RSSSF por ano:** `bra-sp-2`, o mais completo, com edições antigas sem jogos e Wikipédia, ou
  `bra-sp-1`;
- **nacional por grupos:** `bra-serie-c` ou `bra-serie-d`;
- **copa em mata-mata:** `bra-copa-do-brasil`.

Arquivos de cada competição, em `coleta/<slug>/`:

| Arquivo | O que faz |
|---|---|
| `edicoes.py` | `SLUG`, `PASTA_DADOS`, `PACOTE`, `RELATORIO`, `TEMPORADAS`/`ANOS` e o nome oficial de cada época |
| `baixar_rsssf.py`, `baixar_ogol.py`, `baixar_ogol_clubes.py`, `baixar_espn_wiki.py` | uma fonte cada; gravam em `data/coleta/<slug>/<fonte>/`. Educados: espera entre pedidos e cache, sem baixar de novo |
| `rsssf_<x>.py` | configura o leitor comum (`rsssf.PASTA`, `rsssf.MODELO = "sp{ano}l2.htm"`) e registra as correções de cada página em `rsssf.CORRECOES[arquivo]` (regex ou função, com o motivo) |
| `clubes_<x>.py` | identidade: ficha do ogol -> nome de exibição (do banco, do cadastro comum ou novo); `MANUAL_DB`, `MANUAL_NOVO`, `FICHA_CORRIGIDA`, `sem_ogol()` para os clubes que só a RSSSF tem |
| `importar.py` | junta RSSSF e ogol (e ESPN e Wikipédia, quando há), casa os nomes, confere com as tabelas publicadas, monta a classificação e grava o pacote e o relatório. Os dicionários de decisões ficam no topo |
| `pacote.py` | grava os CSV do pacote (formato do guia geral, seção 4) e o relatório |
| `explicacoes.py` | textos do relatório: `INTRO` (temporadas, fontes, regras), `EXPLICACOES` por temporada, `FIM` (identidade e o que não deu) |

Código comum em `coleta/comum/`:

| Arquivo | O que faz |
|---|---|
| `rsssf.py` | leitor das páginas da RSSSF Brasil: jogos, fases, grupos, tabelas e conferência; `texto()` aplica as `CORRECOES` |
| `ogol.py` | `calendario()`, `edicoes()` e fichas de clube; valida o link canônico e espera quando o ogol limita os pedidos |
| `gols.py` | lê os autores dos gols da RSSSF; só entram quando a soma bate com o placar |
| `registro.py` | cadastro comum `data/coleta/comum/clubes_ogol.json`: código -> nome, que não muda mais |
| `observacao.py` | `obs_pt`: tradução das notas da RSSSF |
| `wiki.py`, `wikipedia.py`, `espn.py`, `baixar.py` | Wikipédia (infobox, punições), ESPN e download educado |
| `documentar.py`, `testar_carga.py` | documentação e teste de carga |

Passos:

1. **Ver as fontes:** a lista de campeões e de participantes da RSSSF, as páginas por ano, a competição no ogol (o código
   e desde quando há calendário) e a Wikipédia pt de cada edição.
2. **Escrever** `edicoes.py` e os `baixar_*.py` e baixar tudo, com os logs no scratchpad.
3. **Escrever `rsssf_<x>.py`** e rodar `python coleta/<slug>/rsssf_<x>.py` até cada página dar os jogos certos e "0
   divergências". As correções vão em `CORRECOES`, com o motivo.
4. **Identidade:** pelo ogol, quando há calendário. Sem ele, pela cidade da lista de participantes e pela fundação da
   ficha. Confira a unicidade dos nomes (regra 6b).
5. **`importar.py`:** comece com `python coleta/<slug>/importar.py <ano>` (só mostra) e depois rode sem ano (grava).
   - Toda divergência com a tabela publicada vira correção ou explicação.
   - O campeão é conferido com a lista oficial.
6. **Teste de carga** (seção 5) e recado em `docs/coleta/pedidos.md`.
7. **Documentação:** ponha a competição em `COMPETICOES` e `PENDENCIAS` no `documentar.py`, rode e atualize este arquivo.
8. **Commit:** peça o ok. A documentação vai no mesmo commit da competição.

## 5. Teste de carga

```
python coleta/comum/testar_carga.py <slug> <pasta temporária (o scratchpad)>
```

Deve terminar com `<slug>: N edições, N jogos, N clubes novos -> OK`. O aviso "tabela por rodada ignorada em ... com
mais de uma fase" (Paulista 1996 e 1997, A2 1996 e 2013) é do carregador e já é conhecido.

Antes da carga, as travas do pacote (revisão de 03/12): nome de clube só de dígitos ou com caractere quebrado, ano
"0000", data que não existe, data fora da temporada e jogo em dobro (mesmo confronto, data, placar e pênaltis) terminam
em `-> TRAVADO`. São só aviso: clube sem cidade e dois jogos do mesmo confronto no mesmo dia com placares diferentes (data
herdada do jogo de cima).

## 6. Armadilhas já encontradas

**ogol**
- **Limite de pedidos:** quando o ogol limita, devolve a página de outra competição ou de outro clube, com cara de certa.
  O `ogol.py` só aceita a página cujo `rel="canonical"` é o calendário daquela edição (ou a ficha daquele clube) e espera
  60 s, 120 s... antes de tentar de novo. Calendário com 0 jogos, baixe de novo.
- **Jogo à noite:** às vezes o ogol dá o dia seguinte; vale a data da RSSSF.
- **Mesmo código para clubes diferentes:** o ogol liga um clube antigo ao novo do mesmo nome (Matsubara de 1981 no J.
  Malucelli) ou troca um clube num jogo. Corrija em `CORRIGE_OGOL` e `CORRIGE_OGOL_JOGO`.
- **Fichas:** algumas têm a cidade errada (`FICHA_CORRIGIDA`) ou a fundação de outro clube.
- **Paulista A2:** só tem jogos de 1998 em diante (1948, 1950, 1988 e 1989 têm 1 a 4 jogos soltos).

**RSSSF Brasil**
- **Formatos que variam de página para página:**
  - duas colunas (1998-1999 na A2, jogos do campeão nos anos 1950);
  - jogos em quadros (1997);
  - a data na frente do jogo;
  - nomes quebrados em duas linhas (2014, 2022-2024);
  - letras trocadas por "�" (2000-2003);
  - `<br>` com atributos em outra linha (A2 2021).

  Tudo isso é corrigido em `rsssf_<x>.py`.
- **Páginas que param no meio:** Série C 2019, Série D 2021, Paulista 2025. Use `BASE_OGOL` (o ogol vira a base) ou
  `TABELAS_PARCIAIS` (a tabela não serve de conferência).
- **Erros da própria página:**
  - "Campeão: Lemense" na A2 1991 (o campeão é o Araçatuba);
  - a cidade da Internacional na A2 1948;
  - a tabela calculada dos jogos ao lado da oficial (A2 1954).

  Confira o campeão na lista `*camp.htm` e, na dúvida, na Wikipédia pt.
- **Jogos sem placar:** às vezes vêm só com quem venceu ("venceu", "empatou"): A2 1988, 69 jogos. Ficam fora.
- **Anos com duas ligas:** Paulista 1913-1926, LPF e APEA. São duas edições (`rsssf_sp1.LIGAS`).
- **Edições antigas da A2 (1947-1966):** só os pontos por grupo. A cidade de cada clube vem da própria tabela ou da
  lista de participantes (`sp2list.htm`).

**Wikipédia pt**
- Tem as finais e as fases finais de muitas edições antigas e as edições que a RSSSF não tem (A2 1965 e 1990).
- Jogos só com "V/E/D" ficam fora.
- Data sem ano: é o ano da edição.
- Os jogos transcritos estão em `data/coleta/bra-sp-2/wikipedia/jogos_pt.csv`, cada um conferido no código da página
  (`pt_<ano>.wiki`).

**Carioca (o que valeu aprender)**
- **Tags de bloco:** as páginas do Rio põem o título de cada liga e o primeiro jogo dentro de `<P>`/`<PRE>` sem `<br>`;
  `rsssf.QUEBRA_BLOCOS = True` (opção do leitor comum, desligada nas outras coletas) quebra a linha nessas tags.
- **Súmulas em caixa alta** ("BOTAFOGO 4 x 2 FLUMINENSE", com "Data - / Local - / Árbitro -"): repetem o jogo decisivo da
  lista e saíam em dobro; `rsssf_rj1.sem_sumulas` tira a súmula quando há o mesmo jogo em letra normal.
- **Local do jogo entre parênteses** no fim da linha ("Bangu 0 x 5 América (Rua Ferrer).") entrava no nome do visitante e
  criava clubes falsos; `_linha_de_jogo` vira nota. "Fluminense (Nova Friburgo)" perdia a cidade e virava o Fluminense.
- **W.O. sem vencedor no ogol** (anos antigos): o vencedor sai da tabela publicada (`importar.wo_do_ogol`).
- **ogol lento:** com uma frente só, ~4 min por edição. Rode várias frentes em paralelo, cada uma com as suas temporadas e
  sem sobreposição (`baixar_ogol.py <temporadas> --sem-fichas`), e as fichas dos clubes numa rodada só no fim
  (`baixar_ogol.py clubes`). 8 frentes baixaram ~65 edições em ~30 min. Temporada que volta vazia: rode de novo.
- **Cadastro comum durante os testes:** cada importação grava os nomes novos em `clubes_ogol.json`; limpe as entradas da
  competição antes da rodada final (tirar as que só têm o slug dela) para não fixar nome errado.

**Mineiro (o que valeu aprender)**
- **Fases sem palavra de fase:** "LEAGUE", "Qualification Tournament", "RELEGATION TOURNAMENT" e os desempates ("League
  tiebreak", "Tie-breaking") não viravam título; `rsssf_mg1` acrescenta "tournament", "^league$" e "tie-?break" ao
  `rsssf.FASE` só no Mineiro. O nome em português de cada fase estranha fica em `rsssf_mg1.FASE_ANO` (temporada ->
  nome na página -> fase), e o importador aceita direto o nome que já está em `ORDEM`; fase sem ordem vira AVISO no log.
- **Torneio de classificação** (1921, 1958-1959, 1970-1973): "Fase classificatória" (ordem 0.5). Os pontos dela (e do
  torneio de rebaixamento) não entram no desempate da classificação final (1921: o Luzitano passava o Atlético, vice).
- **W.O.:** nas páginas mineiras o "WO" marca quem faltou ("Atlético 1-WO Calafate" = vitória do Atlético), ao contrário
  do leitor comum; `_wo` vira "awd ... [victory awarded to X]". "A bt B" (1917, 1922) é vitória sem placar conhecido;
  o ogol inventa 1-0 e o importador não pega placar do ogol para W.O. Saída: "awd", sem gols, vencedor na observação.
- **Anulados e cancelados** ("[annulled]", "[cancelled]", 1918-1942): saem na leitura (`rsssf_mg1.ANULADOS`) e o jogo
  igual do ogol (mesma data e placar) sai junto; o mesmo vale para `RSSSF_FORA` e `JOGOS_ANULADOS` (1923, 1936).
- **Repescagem contra o campeão da 2ª divisão:** sai e vai para a observação da edição (D-04 a), automaticamente
  (`importar.repescagem_fora`: clube que só aparece no torneio de rebaixamento).
- **Torneios à parte:** os Torneios Paralelos de 1976 (na página) e o Troféu Inconfidência de 2020-2026 (só no ogol)
  ficam fora (`ANOS_A_PARTE`); a disputa do 3º lugar de 2022 (só no ogol) entra como "Disputa do 3º lugar".
- **Datas:** o leitor comum só vira o ano de dezembro para janeiro-março quando o ano corrente é o da temporada; página
  que começa no ano anterior (1973) precisa da data numérica ("25/03/1973"), que fixa o ano sem a virada.
- **Linha de tabela sem posição** ("  .Renascença", empate) e "Att: 535" (público com A maiúsculo) precisam de
  correção no Mineiro (`_empatados` e a troca para "att:").
- **ogol com duas fichas para o mesmo clube** (Pedro Leopoldo FC/AE Pedro Leopoldo, Flamengo de Varginha):
  `CORRIGE_OGOL` por temporada, conferido na lista de participantes da RSSSF. Fichas com cidade de outro clube:
  `registro.FICHA_COMUM` (Nacional-MG de Nova Serrana, Grêmio Calafate de Belo Horizonte).

**Gaúcho (o que valeu aprender)**
- **Páginas de cada época com um formato:** datas "09 Oct" sem colchete (até 1960), "10-Abr-1960" e "22-Jan-61" com
  vários jogos na mesma linha, "26/02/89-" em duas colunas com placar "1x2", "[Fev 27]São Luiz" colado, "Jan 19"
  sozinho na linha (2013); prorrogação numa linha "Prorrogação: Gaúcho 2-0" (soma no placar, os 90 minutos na nota) e
  pênaltis "Pk: Cruzeiro 5-4". Tudo em `rsssf_rs1.py`, uma função por formato.
- **Texto escaneado (anos 1960-1990):** grafias como "AIIÚIORÉ", "GREMIQ" e "INTERNACfONAL(SM)" em
  `rsssf_rs1.GRAFIAS` / `INTER_SM`.
- **Sem ogol de 1925 a 1976:** a identidade sai de `importar.NOME_CODIGO` (nome -> clube, todas as temporadas) e
  `NOME_ANO` (nome ambíguo por época: "Riograndense" de Rio Grande até 1960 e de Santa Maria depois; "Guarany" de Bagé,
  menos 1943). As duas tabelas valem ANTES do casamento pelo ogol (senão "Grêmio/SL" vira o Grêmio).
- **Código "rs-" de clube só da RSSSF** leva o slug ("rs-rs1-..."): o cadastro comum já tinha "rs-cruzeiro" (um Cruzeiro
  de SP, da A2) e o Gaúcho herdava o nome. Antes de cada rodada de teste, limpe as entradas novas do cadastro.
- **Parênteses de cidade com 3-4 letras ou minúsculas** ("BRASIL(PEL)", "Grêmio(sl)") viram "/PEL", "/SL": o leitor
  comum tira o parêntese do fim do nome e dois clubes viravam um só.
- **Mesmo nome para os dois clubes do jogo** ("Inter 2-3 Inter"): vale o jogo do ogol de mesma data e placar.
- **Nome firme:** nome igual ao de um só clube do calendário não troca por voto de placar e data (1977: datas da página
  uma semana antes das do ogol).
- **Ficha do ogol mais nova que o jogo** (Santo Ângelo de 1989, AE São Borja de 2009): `CORRIGE_OGOL` por temporada
  manda para o clube antigo (AE Santo Ângelo; SE São Borja, 241325).
- **Conferência de nomes antes do commit:** nenhum nome com dois códigos no cadastro comum (achou o "Palmeiras-MG" duplo
  do Mineiro, corrigido em `bra-mg-1/importar.NOME_MANUAL`).

**Paranaense (o que valeu aprender)**
- **Mais formatos de página:** "[12/mai]" e "29-abr" (mês em português), "13.03.1938" na linha, placar "2×1" e
  ", em Curitiba" depois do jogo (fase estadual de 1935-1941), "W-O" sem vencedor, vários jogos por linha com a data
  "[May 22]" (1932), placar depois de cada nome (1994), planilhas de 2026. Tudo em `rsssf_pr1.py` (`_POR_PAGINA`: as
  listas da mesma página se somam).
- **Notas grudadas no nome** ("Londrina Played in Rolândia", "Esperança It did not finish", o estádio na coluna do
  nome): `rsssf_pr1.NOTA_NO_NOME`. Nome quebrado em duas linhas ("Foz do" / "Iguaçu", 1995): correção da página.
- **`FASE_ANO` com "fase|grupo":** as duas ligas de 1916 (APSA e LSP), as zonas de 1963, os grupos de 1977 e 1995.
  Fases em inglês e títulos de rodada ("1ª RODADA - 2ª FASE", 2022) mapeados ano a ano; nenhum AVISO de fase sobrou.
- **Fase estadual depois do campeonato de Curitiba** (1935-1941): turnos da cidade, "Primeira fase - Final" (a final da
  cidade) e depois quartas/semifinal/final com os campeões das ligas do interior. Sem isso o vice saía errado.
- **`NOME_ANO` não pode vazar para outras temporadas:** o nome casado à mão só para uns anos ("Comercial" = Palestra
  Itália em 1943-1945) não entra em `JA_CASADOS`; e o nome-base sem sigla ("Paraná" de "Paraná SC") só entra quando o
  nome não está em `NOME_CODIGO`.
- **Clube de outra coleta que o ogol desta coleta não lista** (Maringá FC 1995, Pinheiros, Colorado, Matsubara, Batel,
  Cascavel EC): `clubes_<x>.DE_OUTRAS_COLETAS` traz a ficha do cadastro comum. Sem isso o nome de exibição saía o código
  ("241325" no Gaúcho; corrigido neste commit).
- **Confira o cadastro comum por UF antes de criar clube "rs-":** o Colorado, o Matsubara, o Batel, o Cascavel EC e o
  EC Pinheiros já estavam lá pela Série C. Homônimos da mesma UF não ganham "-UF": "Cascavel CR", "Galo Maringá 2020" e
  "Foz do Iguaçu EC" vão em `MANUAL_NOVO`.
- **Jogo só do ogol no mata-mata** (2020, 2026): vale o código de fase do ogol (QF, SF, F) antes da "fase em que os dois
  já se cruzaram"; final de turno (2018) é a "F" logo depois da semifinal do turno.
- **Final do Interior** (2015 e 2016): título à parte, fora do pacote (`A_PARTE`), como o Troféu do Interior do Gaúcho.

**Cearense (o que valeu aprender)**
- **Site da RSSSF fora do ar no meio do download:** `baixar_rsssf.py` cai para a cópia do Internet Archive
  (`web.archive.org/web/2026id_/<url>`, sem a barra do Archive) depois da 1ª falha e anota cada página em
  `rsssfbrasil/origem.json`. Use tempo-limite no curl: sem ele o download parou sem erro.
- **Formatos das páginas do livro do Nirez (1939-1999):** "23/04/39 Penarol 5-3 Ferroviário" (data com ano na frente),
  "26.01.69" sozinha na linha com "Ferroviário 1 x 0 Tiradentes" embaixo, "05.03-Ceará 2x1 Ferroviário" em duas colunas
  (1995), "25.fevereiro.1996.domingo", jogo quebrado em duas linhas (1985) e acentos perdidos (1988-1990, o caractere
  "\ufffd"). Um conversor geral por formato em `rsssf_ce1.py`; os de uma página só entram no começo da lista
  (`CORRECOES[...][0:0]`), antes do conversor de data.
- **Edição sem jogos:** `edicoes.SEM_JOGOS` e `importar.PODIO_SEM_JOGOS` (códigos, como em `NOME_CODIGO`); o pacote
  escreve campeão e vice e põe no `clubes.csv` quem só aparece no pódio (o Orion de 1930). O carregador aceita (0 jogos).
- **Nome curto sem calendário do ogol virava clube "rs-" com o mesmo nome de exibição** do clube do ogol ("América" ->
  "América-CE" duas vezes): o carregador para com UNIQUE em `classificacao_final`. O `confere_nomes.py` mostra antes
  ("nomes repetidos no cadastro comum"); a saída é pôr o nome curto em `NOME_CODIGO`.
- **`co_campeao` com mais de um clube** (1992, quatro campeões): o carregador só aceita um; pedido ao agente 1.

**Goiano (o que valeu aprender)**
- **Páginas regulares** (inglês, "[Feb 9]" e placar com traço): quase tudo saiu do leitor comum. Os problemas foram
  pontuais: o grupo no começo da linha do jogo (2000), os jogos sem data depois da tabela (1949; precisam de um título
  de fase e "[unknown]" antes) e o mesmo clube dos dois lados (1978, 1993; o adversário é o confronto que falta).
- **Título de tabela que também é título de jogo** ("Final standings", 2021): tirar só os jogos (`rsssf_go1.JOGO_FORA`);
  pôr em `A_PARTE` tira também as tabelas de classificação geral de todos os anos.
- **"Atlético" curto sem ogol virava clube "rs-"** com o nome de exibição do Atlético-GO: o `confere_nomes.py` acusa; o
  nome curto vai em `NOME_CODIGO`. Clube de outra coleta (Luziânia): `DE_OUTRAS_COLETAS`.
- **Código de fase do ogol "POff"** (2026): é o playoff de rebaixamento (`importar.fase_do_ogol`).

**Catarinense (o que valeu aprender)**
- **A lista de campeões da Wikipédia pode ser uma predefinição** ("Campeões do Campeonato Catarinense de Futebol"), com
  a coluna do placar entre campeão e vice: `baixar_wiki.py` guarda em `pt_campeoes.txt`.
- **Páginas antigas com só uns jogos soltos** (1925-1945): entram como edição sem jogos (`edicoes.SEM_JOGOS`; o leitor
  nem lê a página), para não fazer tabela com um ou dois jogos.
- **Jogo quebrado em duas linhas nos dois sentidos** ("Marcílio Dias 1-0" / "Brasil" e "RIO" / "DO SUL 1-1 JOINVILLE"): o
  primeiro se junta (`_jogo_quebrado`); o segundo deixa nomes partidos, resolvidos por `GRAFIAS` ("DO SUL" -> Rio do Sul,
  "Renaux" -> Carlos Renaux). Siglas: HL, MD.
- **Dois jogos lado a lado com as datas em cima** (anos 1940, `_duas_colunas`); mês em português no colchete
  (`_mes_pt_colchete`).
- **Linhas de tabela e notas lidas como jogo:** `JOGO_FORA` (títulos "Final Classification", "Elenco") e
  `FORA_DO_CAMPEONATO` (clube "(PR)", "Romania", "? Figueirense", "terminando ... para o Avaí").
- **Vice:** quando a página só traz parte da fase final, o vice da soma das fases não é o oficial: `VICES_MANUAIS`.

**Baiano (o que valeu aprender)**
- **Link na lista de campeões não quer dizer página:** 16 anos do Baiano davam 404 no próprio site (o CDX do Internet
  Archive mostra o status: `web.archive.org/cdx/search/cdx?url=rsssfbrasil.com/tablesae/ba19*`). Antes de esperar o site
  voltar, olhar o CDX.
- **Acentos perdidos (o caractere de substituição) em 1951-1994:** `rsssf_ba1._acentos` troca palavra a palavra; a mesma
  troca serve para juntar nomes que o leitor comum partiria ("Vitória (Ilhéus)" -> "Vitória de Ilhéus": o
  `limpar_nome` tira o parêntese do fim e o clube virava o Vitória de Salvador).
- **Turnos com fases dentro (1975-1996):** o leitor fica só com o último título ("First Phase:") e junta os turnos.
  `rsssf_ba1._turno_nos_titulos` põe o turno na frente ("2. Turno - Semifinals") até o título do campeonato, e
  `importar.fase_turno` dá o nome ("2º Turno - Semifinal"). Divergências: de 156 para 122.
- **Público com ponto de milhar no fim da linha do jogo** ("1.968", às vezes "(em Serrinha)"; 2012 e 2016): o leitor
  recusava o jogo; `rsssf_ba1._PUBLICO_NO_FIM` tira o número. 2024 tem outro formato ("Dom, 14/01 16h", estádio e gols
  "02' 1T Cleyton (BF)"): `rsssf_ba1._ficha_2024`, com o lado de cada gol pela sigla do clube.
- **Tabela "Final Standings" pela soma dos pontos** (2013: o Juazeirense em 1º e o vice errado): a classificação geral
  publicada só vale quando começa pelo campeão e pelo vice da final.
- **"Decisão do 3th Lugar"** caía na regra "decisão do 3" (3º turno): a disputa de 3º lugar vem antes.
- **Título dividido numa edição sem jogos** (1938): o `co_campeao` sai depois do pódio de `PODIO_SEM_JOGOS`.

**Pernambucano (o que valeu aprender)**
- **Ano de dois dígitos nas páginas antigas** ("01/08/15"): os conversores herdados supõem 1900 só acima de 30, e 1915
  virava 2015. `rsssf_pe1._seculo` completa o ano pelo século da página; ano fora de página±1 é erro de digitação
  ("29/jan/24" na página de 2022) e fica o ano da página.
- **Data na mesma linha do jogo** ("30/Mai/79 Santa Cruz 1-1 Náutico [extra-time: 0-2]"): o leitor comum perde a nota
  entre colchetes; com a data na linha de cima ela fica (`_data_mes_pt`).
- **Vitória sem placar e W.O. por extenso** ("(America won)", "[Sport won by W.O.]"): viram "awd" com o vencedor na nota
  (`_venceu`), com a data numa linha à parte (o leitor só lê "A awd B" no começo da linha).
- **Frases curtas lidas como fase** ("Náutico champions of 1º Turno", "CENTRAL are stage finalists"): ganham ponto final
  (`_frase_nao_titulo`).
- **Turnos em inglês** ("First Round - First Phase", "FIRST STAGE:"): a correção de turnos do Baiano serve, com "round" e
  "stage" como turno e "STAGE FINAL" como final do turno.
- **Nome com o mesmo nome de exibição de uma ficha do cadastro** (América-PE, Porto-PE, Vitória-PE...): o
  `confere_nomes.py` acusa; o nome curto vai em `NOME_CODIGO` com o código da ficha.
- **O ogol supre página ruim:** datas de 1976 (página do Word com turno e returno misturados), o placar que faltava em
  1915, o fim de 2023 e a final de 2025.

**Alagoano (o que valeu aprender)**
- **A lista oficial pode mudar depois da RSSSF:** a CBF reconheceu em 2026 os títulos de 1918-1926 (a RSSSF começa em
  1927). Na pesquisa, ler a lista da federação (no Alagoano, os nomes dos campeões são imagens: o `title` de cada escudo
  dá o clube, e a imagem vem antes do ano) e o texto atual da Wikipédia.
- **Página que só traz a tabela final** (1933, 1946, 1960-1970): entra como edição sem jogos, com o pódio, e a nota na
  observação; o importador não lê a tabela como classificação (só a A2 faz isso).
- **Jogo só com "won"/"lost"/"drew"** (1988): a vitória vira "awd"; o empate sem placar sai (`rsssf_al1._al1988`).
- **Artilheiro de clube que não está nos jogos** (1954, só a final): o teste de carga dá CONFERIR ("nomes sem clube");
  a linha sai (`pacote.ARTILHEIRO_FORA`).
- **Turnos "1st Stage"/"3th Stage"** e o fim dos turnos em "Super Stage", "Championship..." e "HEXAGONAL": de 90 para 69
  tabelas divergentes.

**Revisão de 03/12 (o que mudou no código comum dos estaduais; vale para toda coleta nova)**
- **`classificacao()`** (uma versão só nos 13 `importar.py`): fase sem lugar em `ORDEM`/`TURNO_ALCANCE`/
  `FORA_DO_ALCANCE` e vice da tabela diferente do da Wikipédia param a importação antes de gravar (`PARAR`). O vice se
  decide em `VICES_MANUAIS` (nome, motivo), `VICE_PELA_WIKI` ou `VICE_PELA_TABELA` (temporada -> motivo); o Futebol
  Nacional (`revisao/BRA`, `BRB`, `BRC`: `fn_resumo.json`) desempata. Na mesma fase, a ordem segue os pontos da última
  fase que o clube jogou (D-02).
- **`pacote.py`:** "vice" só para o vice (o de `VICES_MANUAIS` incluído), "campeao" para os co-campeões; rebaixado pela
  marca "Relegated" (não "Relegation Stage"), pelos nomes e pela regra escritos no texto da página
  (`coleta/comum/rebaixamento.py`; seção 6, "Rebaixados pelo texto da página").
- **`coleta/comum/rsssf.py`:** a virada de ano vale sempre (e volta quando a página recomeça no fim do ano anterior); ano
  de 2 dígitos pelo século mais perto; `conferir_data` corrige o ano fora da temporada e esvazia a data que não existe;
  jogo "(cancelled)"/"(anulado ...)" sai; W.O. "0-WO" sem gols ("awd", D-59); `sem_repetidos` tira o mesmo jogo lido
  duas vezes (os importadores chamam de novo no fim de cada edição). `rsssf.TIRADOS` guarda o que saiu.
- **`ler_ogol`:** "0000-00-00" vira data vazia e o ano errado do ogol ("3003", "0978") vira o da temporada.
- **Correções por jogo, com a fonte, em `data/coleta/<slug>/`** (linha que não acha o jogo para a importação):
  `datas_corrigidas.csv` (o mesmo confronto duas vezes no mesmo dia, ou sem data, casa pelo placar; a linha com placar
  só vale para o jogo de mesmo placar), `placares_corrigidos.csv` (gols com autor só ficam se batem com o placar certo;
  coluna `gols_trocam_de_lado` = "sim" quando a página deu os autores ao outro time, Cearense 2022) e
  `fases_corrigidas.csv` (Carioca 2017-2020).
- **Mineiro:** o importador fica com a data do ogol quando ela passa de 3 dias da página; onde a página e o Futebol
  Nacional concordam contra o ogol, a data vai em `datas_corrigidas.csv` (BRAMG1-002; script de comparação das três
  datas por jogo, página x FN x ogol, a repetir em outro estado; 39 jogos com três datas diferentes ficaram como estavam).
- **Clube anulado pela federação depois do campeonato** (Goiano 2000, Vila Nova): `NO_FIM` (nos 13 `importar.py`) o
  põe no fim da classificação; a linha mostra a campanha em campo e a nota da edição explica.
- **Troca de nome de exibição** (só com o ok do Guilherme; 04/12, nomes com a cidade por extenso): `MANUAL_NOVO` do
  `clubes_*.py` com "troca de nome com o ok do Guilherme" no motivo, e o mesmo nome no cadastro comum
  (`clubes_ogol.json`, que não troca nome sozinho). O banco só muda na recarga (o código fica).
- **Cidade dos clubes só da RSSSF (CL4-022):** `data/coleta/comum/cidades_rsssf.csv` (código, clube, coleta, cidade, anos,
  fonte), lido pelo `registro.py` como parte do `FICHA_COMUM` (a lista à mão vale antes). Os clubes novos dos
  `clubes_*.py` também pegam a cidade do `FICHA_COMUM` (antes só os que já estavam no cadastro). Num estado novo: ler o
  cabeçalho de participantes ("Nome (Cidade)" ou "Nome -- Cidade") só nos anos em que o clube jogou, e o mesmo nome curto
  com cidades diferentes é clube diferente (`NOME_ANO` para "rs:Nome (Cidade)"; o nome inteiro dá o código e a cidade).
  Linha da página quebrada no meio do sufixo ("Juventus \n(RSU)", Catarinense 1976) perde o jogo: `rsssf.CORRECOES`.
  Ler também as frases que dão a cidade de todos ("Participants - all from Belém", "Todos os times são de Cuiabá",
  "Clubs (all from Natal)"; "da capital" sozinho não basta) e a cidade no corpo ("Botafogo (Xaxim)"). Cidade só pelo nome
  do clube ("Videirense") não entra (Guilherme, 16/12). Seção de amistosos da página ("Jogos Amistosos", "Outros Jogos
  (amistosos)", "Friendly") não é do campeonato: conferir se o leitor para nela (Catarinense: `rsssf_sc1.AMISTOSOS`).
- **Na pesquisa de um estado novo:** conferir a página da RSSSF que repete outro ano (Alagoano 1984 = 1983, Paraense
  1971 = 1970) e a que traz a 2ª divisão junto (Gaúcho 1986-1987, "Second Level").
  Paraibano (16/12): a pasta das páginas muda por estado (`tablesfq/` para PB; achar pelo link de `current.htm`); a lista
  de campeões pode não ligar as páginas dos últimos anos (2025 e 2026 existiam); página baixada vazia (0 bytes) tem de
  sair; o mesmo nome com a letra da cidade entre parênteses ("Nacional (P)") perde a letra na leitura; turnos com
  "FIRST STAGE" / "Second Stage" precisam do ano em `rsssf_*.ANOS_TURNOS`; o código da RSSSF criado numa rodada e
  depois casado com o ogol fica no cadastro comum (tirar à mão as entradas `rs-<coleta>-` sem uso).
- **Futebol Nacional no lugar da RSSSF (D-60, 09/12):** `coleta/comum/futebol_nacional.py` copia a edição de
  `revisao/BRB/fn_jogos.json` para `data/coleta/<slug>/futebolnacional/<temporada>.json` (`python
  coleta/comum/futebol_nacional.py <slug> <UF> <temporada>...`) e a lê no formato da RSSSF; o importador usa a edição
  quando ela está em `edicoes.FUTEBOL_NACIONAL` (temporada -> motivo). Critério: a RSSSF tem menos de 90% dos jogos dele.
  O que o leitor já resolve: grupo pelos clubes que jogam entre si (a página erra o rótulo), "__/__/____" (rodada sem
  data, fica na fase de cima), "[Cancelado]" (sai, vai para o relatório), "0-WO" (W.O. do visitante), "X ganhou os
  pontos" (vitória sem gols, placar de campo na nota), data que não existe, autores "[A | B]". Fases que a leitura
  geral não acerta: `edicoes.FASES_FN` (título -> fase, por temporada; Catarinense). Nesses anos o ogol só dá a
  identidade (o calendário parcial dele casou a final do Pernambucano de 1991 com outro jogo) e o `datas_corrigidas.csv`
  não vale (as correções desses anos vieram do próprio Futebol Nacional). As grafias dele mudam ("Victoria", "CF
  Ypiranga", "Juventus(RS)", "Goiaz"): conferir os clubes novos contra o pacote anterior e casar em `NOME_CODIGO`.

**Amazonense (o que valeu aprender)**
- **A RSSSF Brasil pode sair do ar no meio do download** (02/12): o baixador vai para a cópia do Internet Archive e anota
  em `origem.json`. Conferir o conteúdo das cópias: a de `am1963.htm` era uma página de "verificação de robô" (o CDX do
  Archive, `web.archive.org/cdx/search/cdx?url=...`, lista as outras capturas). Quando o site volta, trocar as cópias
  pelas páginas do site (mover as de `origem.json` para fora e rodar o baixador de novo).
- **O ogol, com outros agentes no site, devolve 0 jogos em edições que têm jogos** (limite de pedidos): o arquivo vazio é
  refeito na rodada seguinte do `baixar_ogol.py` (uma frente só).
- **Página com outro torneio antes do campeonato** (1999, Copa Amazonas) e **turno cancelado** (2020, pandemia): corte do
  texto por página (`rsssf_am1._POR_PAGINA`). "Group Stage" não serve de título (o leitor acha que é grupo).
- **Turnos com nomes de fase** ("1st Phase - Semifinal", "First Stage Finals", "First Round - Second Phase"):
  `rsssf_am1.FASE_ANO` no formato "1. Turno - ...", que `importar.fase_turno` entende.
- **A Wikipédia pode se contradizer** (tabela ano a ano x tabela de títulos por clube): fica a ano a ano, com nota.

**Mato-Grossense (o que valeu aprender)**
- **Estado dividido** (1979): de 1936 a 1978 os clubes de Campo Grande e de Dourados jogam aqui, com a ficha do MS
  (`NOME_CODIGO`, `clubes_mt1.DE_OUTRAS_COLETAS`); as páginas marcam a cidade ("Operário/CG", "Operário(VG)",
  "Operario D"): `GRAFIAS` antes do casamento.
- **O mesmo nome curto para clubes que se sucedem** (o Operário de Várzea Grande: CEOV, EC Operário, Operário FC Ltda): a
  lista de participantes de cada página diz qual é; `NOME_ANO` por faixa de anos, de acordo com a revisão (CL-007).
- **O ogol pode trocar um clube por outro num ano com poucos jogos** (2002: 8 jogos, o "Sorriso EC" no lugar do Arsenal
  e o casamento mandou o Dom Bosco para o Sorriso EC): conferir o casamento de todos os anos (`mapa_mt.py`, no scratchpad).
- **Edição com jogos e sem campeão** (1944, jogo abandonado): `importar.SEM_CAMPEAO`; a lista da RSSSF escreve "no
  champion" (o leitor da lista agora pula "no").
- **"Stage final(s)"** é a final de uma fase ou da repescagem, não do campeonato: `rsssf_mt1.FASE_ANO` por ano; "1. TURNO"
  em caixa alta também é turno (`fase_pt` sem caixa).
- **A lista de artilheiros usa sufixos de cidade** ("Operário-VAZ", "Comercial-CPE") e pode errar o clube: as páginas do
  ano desempatam (`pacote.ARTILHEIRO_CLUBE`).

**Paraense (o que valeu aprender)**
- **A lista de campeões da RSSSF pode trazer o vice** ("1908 - União Esportiva (Belém)  Sport Club do Pará (Belém)"):
  o pódio das edições sem jogos sai dela; o leitor da lista fica só com o campeão (`_sem_cidade` corta no 1º parêntese).
- **Páginas que existem sem link na lista** (2025, 2026): testar o endereço antes de dar a edição como sem página.
- **Página que perdeu as letras acentuadas** (não o caractere de substituição: a letra some ou vira espaço, "guia" =
  Águia, "S o Raimundo"): `GRAFIAS` por nome.
- **Nome curto de ficha do cadastro nos anos sem ogol** (Bragantino, São Raimundo, Tiradentes, São Francisco, Vênus):
  o `confere_nomes.py` acusa o nome repetido; vai em `NOME_CODIGO` com o código da ficha.
- **Vice da soma das fases diferente da lista** (1908, 1924, 1971): `VICES_MANUAIS` pela lista da RSSSF.

**Identidade**
- **Nomes curtos ambíguos:** "Corinthians" (Presidente Prudente ou Santo André), "Ferroviária" (Araraquara, Botucatu,
  Assis), "São Bento" (Sorocaba ou Marília), "Paulista" (Jundiaí ou Araraquara). Use a cidade; sem ela, casamento à mão
  (`NOME_MANUAL`, `NOME_WIKI`).
- **Times B e II:** ficam fora do casamento pela cidade.
- **Clubes que o ogol não tem:** viram `rs-<nome>-<cidade>`. Um clube novo homônimo de outro também criado na mesma
  rodada pode ficar com o nome sem cidade: confira os novos no cadastro comum depois de cada rodada e ponha o nome em
  `MANUAL_NOVO`.
- **Sobras no cadastro comum:** rodadas intermediárias podem deixar entradas sem uso em `clubes_ogol.json`. Antes do
  commit, compare com o `clubes.csv` do pacote e tire as que sobraram; nenhum nome já existente pode mudar sem o ok do
  Guilherme (as trocas de 04/12 estão na seção 6, "Revisão de 03/12").

**Linhas que o leitor não lê (revisão de 23/12, itens 1 e 4)**

O leitor comum guarda em `rsssf.NAO_LIDOS` toda linha com cara de jogo que ele não leu: placar, W.O., "won", "bt" ou
"awd". Os 27 `rsssf_<uf>1.ler` chamam `rsssf.parar_se_perdeu`, e a coleta **para** se sobrar alguma. Nos anos de
`FUTEBOL_NACIONAL` a parada não vale, porque ali a página não é a fonte. Há três saídas, e a linha nunca pode sumir calada:
- **ler a linha:** com uma regra comum ou uma correção em `_POR_PAGINA`;
- **marcar a linha:** em `NAO_E_JOGO` de cada `rsssf_<uf>1.py` (`{página: [(padrão, motivo)]}`), com o motivo (súmula
  repetida, frase, torneio à parte, jogo que vem do ogol e foi conferido no pacote);
- **deixar sem marcar:** a linha que repete jogos já lidos e as frases do texto não param.

O que o leitor comum passou a ler, ligado por `rsssf.RESULTADO_SEM_PLACAR = True` em todos os estaduais menos SP e RJ:
- **Resultado sem placar:**
  - "A - B [X won]" e "(X venceu)" viram `awd`, com "score unknown; victory awarded to X" (o modelo do Mineiro).
  - "[X won the points]" e "won by WO" viram o W.O. do X.
  - "[Tie]", "[match was a draw]" e "X drew Y" viram `emp` (empate de placar desconhecido, como na África, RC5-084). Ele
    conta como empate sem gols em `campanha()` e fica `emp` no pacote.
  - "A bt B" vira `awd`.
- **Grafias de W.O.:**
  - "W0-0", "0-W0", "WO x 0" e "WOx0" passam a ser lidas.
  - "X WO Y" e "X wo Y" dão a vitória a X (Potiguar e Baiano).
- **Regra do algarismo:** "1-WO" e "WO-1" dão a vitória ao lado do 1; "0-WO" e "WO-0", ao lado do WO (o RJ tem a regra
  dele, abaixo).
- **Texto depois do visitante:** "Att: preliminary...", "played in...", o estádio ou " - Cidade" vão para a nota. Isso não
  vale quando o texto mexe no resultado (pontos, anulação, W.O., pênaltis) ou traz outro jogo ao lado.
- **Pênaltis e prorrogação entre parênteses:**
  - "(pen. 5-6)", "(pks 6-7)", "(4-2 pen)", "3-5 pen", "P.K.: 2-3" e o "P.K." na linha de baixo viram "[pen 5-6]".
  - "(aet 1-0)" e "(1-0 aet)" viram "[aet 1-0]". Os gols da prorrogação são somados ao placar pelo `_somar_prorrogacao`
    de cada estado: "Ulbra 3-2 Jaruense (aet 2-1)" só fecha assim.
- **Desempate na linha do título:** "Tie-Break Match: CSA 1-0 CRB" vai para a linha de baixo.
- **Resultado marcado como duvidoso:** "[?]" sem pontos dados não vira jogo (PA 1908: a tabela da página não conta).

No Carioca, o "WO" marca quem faltou ("Flamengo 0-WO Bangu" / "O Bangu não compareceu"):
- `_wo_quem_faltou` lê a frase de baixo em 1907 e 1912; nos outros anos, os W.O. vêm do Futebol Nacional (D-59 A).
- `rsssf.NOTA_EM_COLUNA` devolve à linha certa a nota que continua à direita dos jogos de baixo (antes, os jogos sumiam
  dentro dela).
- `rsssf.PONTOS_NA_NOTA` transforma "match awarded as win of X" e "points awarded to X" em vitória sem gols de X (D-15).

**Rebaixados pelo texto da página (revisão de 23/12, item 2)**

Antes, o pacote só marcava "rebaixado" quem tinha "Relegated" na linha da tabela. Agora `coleta/comum/rebaixamento.py`
(`calcular`, chamado no `gravar` dos 26 `pacote.py`; o Paulista tira os rebaixados da A2) decide por edição:
1. **Rebaixamento cancelado:** "Relegation was cancelled", "não houve rebaixamento" na página, ou "1996 Relegation was
   cancelled" na página do ano seguinte. Ninguém cai, nem os marcados "Relegated" (ES 1996, AP 2007). Não vale quando a
   frase é de um clube que desistiu (RO 2013: o cancelamento é só do Moto Clube; o Ji-Paraná cai).
2. **Nomes escritos no texto:** "Picos e Corisabbá rebaixados", "*** São Mateus relegated ***", "X, Y e Z foram
   rebaixados". Caem mesmo que joguem o ano seguinte (fica como a página). O nome não passa de uma linha para outra.
   "Rebaixados para o Grupo B" é troca de grupo da 1ª divisão e não conta (PR 1994).
3. **Regra escrita:** "bottom 2 are relegated", "the last 2 will be relegated", "os dois últimos são rebaixados", "a pior
   equipe é rebaixada". Caem os N últimos da classificação final, só quando as marcas e os nomes não chegam a N, e só os
   que não jogam a edição seguinte (o log diz "não marcado" e o motivo).
4. **Regra por grupo:** "os dois piores de cada grupo". Caem os N últimos de cada grupo da 1ª fase, pela tabela publicada
   do grupo ou, sem ela, pelos jogos do grupo na ordem da classificação final. O filtro do ano seguinte vale aqui também.

O log de cada estado (`docs/coleta/bra-<uf>-1.md`, no ano) diz de onde veio cada rebaixado: "pelo nome escrito", "pela
regra escrita", "rebaixamento cancelado" ou "não marcado". **Cuidado:** o filtro do ano seguinte deixa de fora quem caiu
e voltou logo (a 2ª divisão no fim do mesmo ano, ou a 1ª divisão aumentada). Exemplos: AC 2018 e 2019, TO 2016 e 2024.
Esses casos ficaram para a revisão decidir.

**Punições e bônus pelas tabelas publicadas (revisão de 23/12, item 3)**

Os 27 importadores tinham `ajustes = {}`, e o `ajuste_pontos` saía 0 em todas as linhas. Agora
`coleta/comum/punicoes.py` (`das_tabelas`, chamado em `montar_edicao` logo antes de `classificacao`) lê os ajustes das
tabelas da página:
- **Qual tabela vale:** a última de cada fase e grupo, e só se ela contar os pontos do ano (a maioria das linhas fecha
  Pts = pv × V + E).
- **Quando a linha dá ajuste:** quando J, V, E, D e os gols batem com os jogos lidos da fase e só os pontos diferem. O
  ajuste é Pts − (pv × V + E). Se mais de 2 linhas (ou de um terço da tabela) diferem, é outra regra de pontos, e nada
  entra, a não ser que todas percam pontos e a página fale em pontos perdidos (SE 2010: quatro clubes com −3).
- **Tabelas de grupos sem rótulo** (SE 2012): a "última tabela" é por fase, grupo e conjunto de clubes, para um grupo não
  apagar o outro.
- **Erro de digitação:** a linha cujos pontos saem da ordem da tabela ("06. Galícia 25", entre 16 e 14, BA 1947) não dá
  ajuste; vai para o log.
- **A linha que não fecha com os jogos** (os turnos que viram uma fase só, MA 2012) vale quando a página fala em pontos
  descontados (para os negativos) ou em bônus e pontos extras (para os positivos).
- **A classificação geral** (a linha soma mais jogos que os da fase) dá o total do clube. Ela não se soma às fases; só a
  diferença entra (SE 2009).
- **Na classificação:** o ajuste de cada fase entra nos pontos dessa fase (os pontos da última fase, os sem a fase
  classificatória) e no total. O `ajuste_pontos` do pacote é a soma.

O leitor de tabela (`rsssf.linha_tabela`) também passou a ler a coluna de pontos perdidos entre J e V: "6.Tuntum 14 -6 5 4
5 19- 23 13" (ma2024, pi2023, rn2024, ro2022). Antes, a tabela inteira se perdia.

Os vices que os ajustes mudariam ficaram com a Wikipédia:
- GO 1958: D-56 b;
- PA 1980: a página também dá o Remo;
- BA 1985: o −2 do Bahia no 1º turno não tem nota na página.

A fonte "Wikipédia" do `edicoes.csv` não aparece mais só por haver ajuste (era o resto das punições da Wikipédia, que
nunca chegaram aos estaduais).

O DF 1974 (BRDF1-002) não é punição: os jogos do Unidos de Sobradinho tiveram os pontos revertidos. Ele vai jogo a jogo,
pela D-15, com os altos do DF.

**Datas (revisão de 23/12, item 5)**

O leitor comum (`rsssf.ler`) mudou em quatro pontos:
- **A rodada sem data não herda a de cima.** "Round N" (e "Rodada N") limpa a data. Nenhuma página põe a data antes da
  linha da rodada (conferido nas páginas de todas as coletas do Brasil). O jogo fica sem data, e o ogol ou o Futebol
  Nacional completam quando têm.
- **A data na linha do título dos jogos** vale para os jogos de baixo (`rsssf.TITULO_COM_DATA`): "First Leg [Jul 13]",
  "Leg 1 [Jan 24, 1954]", "Jogo 2 [..]", "Replay [..]", "Desempate [..]".
- **O ano no fim de várias datas vale para todas:** "[Mar 04 and 11, 1951]", "[Apr 12, 19 and 26, 1953]".
- **O dia colado ao mês é lido:** "[Apr13]" (se2006; antes a rodada herdava a data de 09/04).

O `datas_corrigidas.aplicar` aceita as duas consequências:
- a linha que a página agora já resolve (o jogo está com a `data_certa`) vai para o log, como "pode sair do arquivo";
- a linha cujo jogo perdeu a data herdada vale para o único jogo do confronto, com o mesmo placar, que ficou sem data.

Efeito colateral bom: jogos que entravam duas vezes (a versão da página sem data e a do ogol com data) agora se juntam
(BA 1997, semifinal Bahia x São Francisco; RN 2006, Alecrim x São Gonçalo).

**Junção com o ogol (revisão de 23/12, item 6)**

A `juntar_ogol` dos 27 `importar.py` mudou assim:
- **A data do ogol não passa por cima da da página sem 3ª fonte.** Quando as duas diferem mais de 3 dias, fica a da
  página, salvo em três casos:
  - dia e mês trocados na página ("05/03" × "03/05");
  - o Futebol Nacional dá a do ogol, e não a da página, até 40 dias de diferença;
  - a data da página não é a do jogo, porque um dos clubes tem outro jogo nela (a data do turno ou da rodada em todos os
    jogos, Gaúcho 1980).
  A 3ª fonte é `futebol_nacional.confirma`: um jogo na data, com o placar e os clubes parecidos (as 4 primeiras letras),
  no arquivo da coleta ou, sem ele, no da revisão, só para consulta (`revisao/BRB`, `revisao/BRA`, `revisao/BR<UF>1`).
  Ela não vale quando outro jogo da página, do mesmo confronto, já está naquela data (RJ 2000).
- **O ano errado é do ogol quando a página está no ano da temporada** (RN 2001: o ogol põe seis jogos em 2002).
- **O jogo do ogol que é de outro jogo da página não casa:** quando outro jogo do confronto, ainda sem par, com o placar
  do jogo do ogol, está mais perto dele e o tem como melhor candidato (DF 2006, MG 1976). Aí o jogo da página tenta o
  próximo candidato livre (PR 2001).
- **O placar do ogol só corrige o da página a até 7 dias** (AM 1980: o vice mudava por um placar tirado de outro jogo).
- **No voto dos nomes por fase (`mapear_nomes`), o jogo do ogol com o mando invertido também vota** (RJ 2007: o
  "Flamengo" da final do 1º turno virava o Vasco).

Também mudou:
- `datas_corrigidas` e `fases_corrigidas`: a linha feita sobre a data antiga do ogol acha o jogo pelo confronto e o placar
  (quando só um bate). A linha de um jogo com data não se aplica quando outro jogo do confronto já está na data certa (RJ
  2000).
- **Correções que ficaram sem objeto e saíram:** SP 1979 (Ponte Preta x Guarani) e SP 1998 (Portuguesa Santista x
  Juventus). A do SP 1995 (Santos x Ponte Preta) mudou de chave, para a data da página.
- **Páginas:** PB 2002 (a data do jogo refeito na linha da nota) e RS 1989 (o Esportivo 1-1 Inter escrito duas vezes).

**Cuidado:** os importadores regravam o cadastro comum (`data/coleta/comum/clubes_ogol.json`). Rodar um por vez: em
paralelo, um lê o arquivo no meio da gravação do outro (JSONDecodeError).

**Fases e classificação (revisão de 23/12, item 7)**
- **Eliminados no mata-mata pela campanha toda (D-02 A, RC5-014):** os "pontos sem a fase classificatória"
  (`pts_nivel` na `classificacao()` dos 26 `importar.py`) só contam quando há fase de liga da 1ª em diante. Sem ela,
  eram os pontos do mata-mata: MS 2000 e 2011 (a "Fase classificatória" é a 1ª fase de todos, e depois só mata-mata),
  SC 1953 e RS 1928.
- **Título dividido sem vice (D-07; RC5-005/006, BRSE1-003):** nos 26 `pacote.py`, o `vice` de `edicoes.csv` fica vazio e
  ninguém leva "vice" na classificação, salvo `VICES_MANUAIS`. Mudaram SE 1982, CE 1992 e PR 1980. O Paulista 1973 tem o
  vice da decisão (Palmeiras) e fica como está.
- **Fase do ogol que a página não traz:** o jogo só do ogol com o código de hexagonal, quadrangular ou triangular
  ("HXF", "QDF", "TRF") vai para a "Segunda fase", não para a 1ª fase em que os dois clubes já tinham se cruzado (SE
  2016 e 2018: a página só tem a 1ª fase).
- **Maranhense:** 1977 tem cinco turnos ("Fifth Stage"), a fase final à parte e o desempate do grupo A do 2º turno; 1980
  tem a "FINAL STAGE" (triangular dos vencedores dos turnos) à parte do 3º turno, e o vice é o Maranhão
  (`VICE_PELA_TABELA`; BRMA1-001 e BRMA1-002). 1927 e 1928: vice pela Wikipédia e pela linha "(AMEA)" do resumo do
  Futebol Nacional, que tem duas linhas nesses anos (BRMA1-007).

**Vice e linhas que o leitor engolia (revisão de 23/12, item 8)**
- **Quando a página traz a final, ela vence as listas.** O RN 2002 tinha o vice ABC em `VICES_MANUAIS` (lista da RSSSF e
  Futebol Nacional), mas a página dá a final Coríntians x América; a entrada saiu (BRRN1-001). As outras edições em que o
  vice não é o outro finalista têm motivo escrito (GO 2000, MT 2001, PA 1924, PB 2011, RR 2003, SC 1960).
- **A continuação dos autores dos gols (`rsssf.ler`)** só vale com o colchete aberto de fato e para numa linha que abre
  outro bloco (`_abre_bloco`: rodada, grupo, título, tabela, data, linha de tabela, jogo). Antes, todo texto que não
  terminava em "]" puxava as linhas de baixo, e o leitor engolia títulos, rodadas, tabelas e jogos (PR 1992, RS 2008,
  MS 1988, RN 1930, PB 1956, PE 1986, AL 1988, RJ 1924; as punições do MA 1988 e do PR 1992).
- **Linha perdida:** `CARA_DE_JOGO` pega também o placar com marca de nota ("2-1*") e a série de dois ou três jogos
  numa linha. Achou: GO 1998 (três séries das quartas), PI 2006 (final do 2º turno), RN 2002 (semifinal), SE 1951 (final).
- **W.O. do ogol no RJ (`wo_do_ogol`):** o vencedor sai da tabela que tem os clubes dos W.O., não só da maior.

**Outros (revisão de 23/12, item 9) e intervalo de datas (D-228)**
- **Autores (`gols.py`):** "Acrinelson/OG" é gol contra; o "?" do minuto desconhecido sai do nome ("Bararu ?p" =
  pênalti sem minuto, "Azevedo ?f" = falta); o "?" sozinho é autor desconhecido (jogador vazio).
- **Artilheiro por contagem (os 31 `pacote.py`):** só com o calendário inteiro do ogol ou com outra fonte que confere
  (`CONTAGEM_CONFERIDA`, D-75); o autor desconhecido não conta. Saem RR 1953, 1954, 1970, 1977, 1978, AC 1973, DF
  1971-1975, BA 1939; fica o RS 1948 (Wikipédia e Futebol Nacional).
- **Tabelas publicadas (`rsssf.ler`):** sai a tabela igual a outra da mesma fase e a que está toda dentro de outra (a
  página a repete antes e depois dos jogos). Sobram 60 temporadas com a mesma tabela e pequenas diferenças (BA 2007, o
  3º e o 4º trocados).
- **Observação do `competicao.json`:** PB, MA, SE, MS e RR tinham a do Potiguar, copiada.
- **"(Cidade)" x "-UF" (`_no_banco` dos `clubes_*.py`):** o nome sem a cidade casa com o clube do banco da mesma cidade.
  O cadastro comum fixa o nome já dado, então o Santa Cruz (Estância) vai pelo `MANUAL_DB` do SE (Santa Cruz-SE, o da
  Taça Brasil; BRSE1-001); a regra vale para clube novo.
- **D-228 (`rsssf.ler`):** intervalo de datas na página ("[Feb 5-7]", "[Mar 31-Apr 2]") deixa o jogo sem data, com
  "data entre 05/02 e 07/02 (a página dá só o intervalo)" na nota. Se o ogol tem o dia, vale o dia do ogol (como em
  todo jogo sem data na página).

**Altos da revisão de 23/12 nos estaduais novos (25/12)**
- **Decisões aplicadas:** D-176 (PI, divergência das listas na observação de 10 edições das ligas); D-178 (AC 1919-1946
  não oficiais, `NAO_OFICIAIS` em `edicoes.py`, aviso na observação); D-180 (RN 1920, 1921 e 1926 títulos divididos com o
  ABC); D-181 (RN vice 1998 América-RN e 2000 São Gonçalo-RN, `VICES_MANUAIS`).
- **`CLASSIFICACAO_PUBLICADA` (DF):** a classificação final publicada vale com os números dela quando a federação refez a
  contagem e os jogos ficam com o placar de campo (1974, BRDF1-002). A coluna SG da tabela sai em `_POR_PAGINA`.
- **`rebaixamento.calcular(..., mesmo_jogando=...)`:** temporadas em que a regra "os N últimos" vale para quem joga a
  edição seguinte (AC 2018 e 2019, BRAC1-004).
- **Pódio de edição sem jogos com título dividido:** o vice da lista não pode ser um co-campeão (RN 1926). Título
  dividido com vice dado por decisão fica (BA 1938 Galícia, BA 1999 Conquista, SP 1973 Palmeiras).
- **Regra de 25/12:** o que mudar campeão, vice ou títulos sem decisão já dada volta ao Guilherme antes, com as opções e a
  prova.

**Médios e baixos, lote 1: RN, PB e MA (26/12)**
- **Placar de duas fontes:** onde duas fontes de fora (ogol, Bola n@ Área, Futebol Nacional) concordam entre si e
  nenhuma fica com a página, vale o placar delas, em `data/coleta/<slug>/placares_corrigidos.csv`, com a nota. Não vale
  quando a página traz os autores de todos os gols do placar dela (a página fecha sozinha: RN 2004 e 2006, PB 2003), nem
  com as fontes empatadas (duas com a página, duas contra).
- **Turnos com semifinal e final próprias depois de 1996 (RN):** `rsssf_rn1.ANOS_TURNOS` também nos anos de "First
  Stage" / "Second Stage" (1999, 2001, 2003, 2008, 2010-2012, 2021); "Stage finals:" e "Stage semifinals:" dentro do turno
  viram a final e a semifinal dele (`FINAL_DO_TURNO`); "LEAGUE FINALS" e "Championship Finals" fecham os turnos
  (`FIM_TURNOS`). O título com o turno na frente conta só o resto para a regra de "frase tomada por título" (2010: "2.
  Turno - Copa Rio Grande do Norte" tem 8 palavras).
- **Jogo adiado com data no título (leitor comum):** "Postponed Match Round 2 [Jul 1]" e "Moved Matches [May 30]": a data
  vale para os jogos de baixo (antes ficavam com a da rodada de cima).
- **Artilheiro sem confirmação (D-75):** `ARTILHEIRO_SEM_CONFIRMACAO` no `pacote.py` (RN 6 anos, PB 3): a lista da RSSSF e
  o Futebol Nacional dão outro jogador, sem 3ª fonte; a edição fica sem artilheiro, com as duas na observação.
- **`NOTA_ARTILHEIRO` do Baiano copiada:** as notas de 1928 e 1953 do Baiano ("Quarentinha, 13; Juvenal, 16") estavam em
  oito `pacote.py` (DF, MA, MS, PB, RN, RO, RR, SE) e apareciam no MA e no RN. Agora cada estadual tem as suas (o MA:
  1967, 2017 e 2020).
- **Entradas de clubes de fora em `clubes_<uf>1.py`:** J. Malucelli, Novorizontino, Corinthians Prudente, Maringá e
  Linhares vieram do Baiano para os 13 estaduais novos (BRRN1-013); saíram (no ES ficam os dois Linhares).
- **`ano_fim` pelo último jogo (27 estaduais):** `_ano_fim` no `pacote.py`: o ano do último jogo da edição, até o ano
  seguinte (MA 1978 vai até maio de 1979; BRMA1-012). Antes era sempre o ano da temporada.
- **Jogos que a página não traz, pelo Futebol Nacional (MA):** `JOGOS_DO_FN` como no Capixaba, com a chave (data,
  mandante, visitante) do Futebol Nacional (o arquivo da revisão não tem o código do jogo). MA 1975: o triangular final.
- **W.O. com placar dado ("A awd B [awarded 1-0]", MA):** vitória sem gols, com o placar dado na nota (D-59, BRMA1-010).
- **Decisões aplicadas:** D-182 A (RN: Santa Cruz e Força e Luz antigos separados, como estava); D-183 C (PB vices 1976
  Desportiva Borborema, 1989 Nacional de Patos e 2001 Atlético de Cajazeiras; 1936-1958 mantidos, com nota); D-184 A (MA
  vices 1941, 1944, 1946 e 1955 pelo Campeões do Futebol como 2ª fonte); D-185 A (MA: Sírio e Syrio Brasileiro, um clube).

**Médios e baixos, lote 2: SE, DF e MS, e os novos da reconferência de 26/12 (RC5-283 a 292) (26/12)**
- **Pontos ganhos ou perdidos na nota de um jogo com placar (leitor comum, D-15):** "X won the points", "X lost (all)
  (the) points (to Y)", "X purposedly fielded ... and lost the points" (`rsssf.PONTOS_GANHOS`): vitória sem gols de quem
  ficou com os pontos, com o placar de campo na nota. Ficam como estão (a decidir): "apparently", "probably", "Both teams
  lost the points" e o jogo anulado (`PONTOS_EM_DUVIDA`). Mudam RN 1943-1973, SE 1945-1974, PB 1965, CE 1923 e PI 1973.
  O `futebol_nacional.datas_que_faltam` casa esse jogo pelo placar de campo da nota (o PI 1973 perdia a data).
- **Ano depois de uma data com o ano seguinte escrito (leitor comum):** "Leg 1 [Jan 24, 1954]" (final da capital) e,
  depois, as zonas do interior em set-nov: o ano volta ao da temporada (antes a final do interior pulava dois anos e
  voltava ao da temporada: SE 1953 e 1954, RC5-283); e volta ao seguinte quando a página retorna aos primeiros meses
  (o "[sep 14]" no meio do 3º turno de 1955 do Paranaense de 1954).
- **Jogo adiado sem data no título (leitor comum):** fica sem data (antes herdava a do jogo de cima: SE 1997, BRSE1-007).
- **Sinal dos pontos negativos na tabela:** o leitor de tabela perde o "-" ("5.Coritiba 10 0 0 10 5-35 -3"); a correção
  por página põe a punição na coluna entre J e V (`LINHA_TABELA_PUNICAO`): SE 2015. No RN 2021 (ogol de base, a tabela não
  casa com os jogos), `AJUSTE_MANUAL` no `importar.py` (Palmeira -12); no DF 1989, `BONUS_MANUAL` (os três campeões de
  turno +1 na fase final).
- **Datas e placares de duas fontes:** como no lote 1, também nas datas (`datas_corrigidas.csv`): SE 21 jogos (2005,
  2009, 2010, 2015, 2018), DF 4, MS 1; placares SE 2009, DF 2011 e 2012, MS 2005 e 2008. Um `data_certa` vazio deixa o
  jogo sem data (RN 2006, a 9ª rodada: ogol e Bola discordam e a página não dá).
- **Final de 1955 do Sergipano pelo Futebol Nacional:** saiu de `SEM_JOGOS` (24 edições só com o pódio) e entrou em
  `FUTEBOL_NACIONAL` (`futebolnacional/1955.json`, copiado da revisão).
- **Turnos do Brasiliense com outro nome na página:** `_TURNOS_DA_PAGINA` em `rsssf_df1.py` (1982 "1st Stage - 1st
  Phase", "3th Stage"; 1984 "Second Stage Playoff") e `FIM_DOS_TURNOS` de 1982, 1984 e 1988.
- **Clube que vai para o fim (`NO_FIM`, DF):** a anulação vai também na nota de cada jogo dele (CEUB 1976).
- **Artilheiro fora (DF):** `ARTILHEIRO_FORA` agora põe o motivo na observação da edição (1964 e 1967).
- **Ano de fim no Paraibano:** até dois anos depois (a final de 1956 foi em março de 1958).
- **Decisões aplicadas:** D-186 A (SE vices 1962-1967 e 1983 pelo campeoesdofutebol.com.br como 2ª fonte); D-188 A (MS
  1986 Comercial, com a nota das duas listas). D-187 (DF: Dom Pedro = Real Brasília) fica para o lote 5, com a D-192: as
  duas mexem no cadastro comum e nas Séries C e D e na Copa do Brasil, que estão no site.

**Médios e baixos, lote 3: RR, RO e PI (26/12)**
- **Resultado fora de campo na nota entre parênteses (leitor comum, `rsssf.tribunal_parenteses`):** o `limpar_nome` tirava
  a nota "(...)" do nome do visitante e o placar de campo valia. "(awd 1-0)" vira o resultado do tribunal (awd, mandante-
  visitante, o de campo na nota); "(points awarded to X)" e "(awd to X)", vitória sem gols de X (D-15). As outras notas que
  mexem no resultado vão para a nota sem mudar o placar; a de prorrogação fica como era (cada leitor soma a dele: o "(normal
  time 1-1; aet 1-0)" do Goiano 1993 já está no 2-1). Mudam PI 1961-1986, AL 1927, AM 2007, GO 1953 e 2000, MT 1994, PB
  1980, PR 1979, SC 2000 e 2008.
- **"A abd B [... awarded 1-0]" é "awd"** (vale o do tribunal): PI 1995, PB 1995, RJ 1999, SE 2008, SP A2 1986. E "A n/p B
  [points awarded to X]" é W.O. de X (PA 1988, o boicote do Paysandu na fase final).
- **"[Nov 13] A n/p B" e "[...] A abd B"** com a data na frente viram jogo (o n/p virava nota do jogo de cima: PI 1988; AL
  1988).
- **"[unknown date]" e "[unknown dates]"** são data desconhecida: os jogos de baixo ficam sem data (antes herdavam a do jogo
  de cima, e o "[unknown dates]" virava autor: "Toinho;unknown dates", RR 1986). Mudam RR 1986, GO 1958 e 1964, MA 1975, MS
  1983, PB 1928-1958, SE 1947-1961.
- **Pênalti escrito no nome do autor ("Nando/PEN", "Esquerdinha [pen]"):** tipo pênalti (`gols._lado`; PI 2002-2004).
- **Artilheiros do PI conferidos com a Wikipédia (D-75):** `pacote.artilheiros_wiki` lê a tabela "Artilheiros" de
  `wikipedia/pt_lista.txt`; da lista da RSSSF só fica quem as duas dão (76 de 79 temporadas), com nota quando os gols
  diferem. RR e RO: `ARTILHEIRO_FORA` (só uma fonte: RR 1995, RO 1986) e `ARTILHEIRO_MANUAL` (duas fontes: RR 2022, RO
  1992, 1994 e 2023), no `pacote.py`.
- **Ajuste de pontos que é erro de conta da página (`SEM_AJUSTE` no `importar.py` de RR e RO):** o ajuste que
  `punicoes.das_tabelas` tira de uma linha com Pts que não fecham com V e E sai quando outra fonte o desmente ou não há nota
  nem 2ª fonte (RR 2009, RO 2008 e 1976).
- **Bônus sem tabela que a regra comum pegue (`AJUSTE_MANUAL` no PI):** 1965, 1988 e 1995 (a tabela da decisão de 1995 tem
  as três linhas com bônus, e `das_tabelas` toma isso por outra regra de pontos).
- **Fases:** PI 1964 e 1965 "Desempate do rebaixamento", 1971 "Primeira fase - Desempate", 1981 "1º Turno - Desempate"
  ("Play-off match"), 1984 e 1991 semifinal e final de cada turno, 1995 a decisão do campeonato fora do 4º turno, 2026
  "Semifinal" e "Final" (`FASE_ANO` e correções de página em `rsssf_pi1.py`).
- **Era amadora do PI:** até 1962 (o profissionalismo começa em 1963, pela Wikipédia), como no Acreano.
- **Decisões aplicadas:** D-177 A (PI vice 1969 River); D-189 A (RO vice 1996 Cruzeiro, com a nota das três listas).
- **Não é erro:** BRPI1-016 (as datas de 1962: o Campeões do Futebol diz "DATAS INDISPONÍVEIS").
- **Para o lote 5 (código comum):** a ordem dos eliminados pela campanha (RC5-014, BRPI1-018); o rótulo das tabelas pela
  posição na página (BRRR1-007, BRRO1-010, com BRDF1-013 e BRMS1-007); o rótulo "punição de pontos (Wikipédia)" da
  observação de `classificacao_final.csv`, que vem da tabela da página, em todos os pacotes.
- **Pergunta ao Guilherme:** PI 2016, final do 2º turno (o River ganhou os pontos no TJD-PI): W.O. ou fica como está.

**Médios e baixos, lote 4: AC, ES, TO e AP (26/12)**
- **Autores (leitor comum, `gols._lado`):** o "(n)" colado ao nome com o minuto "?" ("Josa(2) ?, 80") sai do nome, e o "?"
  sozinho logo depois ("Andremedes (2) ?p, ?p") é o outro gol dele; "og" e "pen" soltos depois do nome ("Marco Antônio og
  (2)", "Willian pen") são gol contra e pênalti; o parêntese solto no fim ("Marcelo Cabeção)") sai.
- **Acento quebrado do Futebol Nacional (`futebol_nacional._sem_mojibake`):** notas e autores com UTF-8 lido como Latin-1
  ("GessÃ©", "devido Ã s chuvas") voltam ao certo.
- **Letras perdidas nas páginas (`_ACENTOS_PERDIDOS`):** só com fonte (Pitiú pela Wikipédia; Roniê e Yomísio pelo FN) ou
  com uma única letra que cabe (Vanílson, Mássimo, Juscelíneo, Élcio). Os de grafia em dúvida ficam como estão.
- **Artilheiros (D-75):** `ARTILHEIRO_FORA` e `ARTILHEIRO_MANUAL` também no AC, ES, TO e AP; o mesmo jogador com outros gols
  noutra fonte fica, com a nota (`NOTA_ARTILHEIRO`: ES 2013, AP 1975).
- **Classificação geral publicada do TO:** só vale quando segue a fase alcançada (D-02; 2003).
- **Datas:** ES 1998 (intervalo "April 25th and 26th" pela D-228; a data antes do título da rodada; "Scores missing" sem
  data), ES 2024 (a página escreve "Apr" por "Mar"; a final volta à fase "Final"), AP 1973 (jogos sem resultado sem data);
  `datas_corrigidas.csv` de duas fontes no ES (8) e no AP (12 + as finais de 2005, novo). Placares de duas fontes: AC 2008,
  AP 2008 (novo `placares_corrigidos.csv`).
- **Punições:** AC 2004 (`AJUSTE_MANUAL`, novo no AC), AP 1995 (a punição na coluna entre J e V).
- **Decisões aplicadas:** D-179 A (AC 1951, nota), D-190 A (ES 1942: Santos de Aribiri), D-191 A e D-193 A (nada muda),
  D-194 A (AP: 11 vices pela Wikipédia e pelo Bola).
- **Para o lote 5:** D-192 (Intercap da Série C) e a cidade do Paraíso (3293), ambos no cadastro comum e na Série C; o jogo
  de 1975 do AP só no FN (falta o `JOGOS_DO_FN` no AP); RC5-014 (BRAC1-007).

**Consertos que estão no ar (D-254, 29/12)**
- **Classificação geral e punições (`punicoes.das_tabelas`):** o ajuste da classificação geral só vale com desconto ou bônus
  escrito na página (RC5-270: a "Final standings" de SP 2008 repetia os pontos da 1ª fase); sem o texto, ficam os ajustes
  das tabelas das fases.
- **SC 1931 (RC5-269):** vice Caxias-SC por `VICES_MANUAIS` e o Atlético no fim (`NO_FIM`, suspenso); o "Brasil" da
  semifinal é o de Tijucas.
- **PA 2012 (RC5-273):** dois jogos do São Raimundo que a página escreve como São Francisco (correção da página).
- **Série C 1992 (RC5-241):** a final de volta em 13/06 (`datas_corrigidas.csv`).
- **Falta do recado de 26/12:** RC5-242 a 244, 254 a 256, 259, 260, 271, 272, 274 a 282, 293 a 297, D-245 a D-247 (lote 5).

**Datas do recado de 26/12 (parte A, 29/12)**
- **D-245 (`datas_corrigidas.nota_do_intervalo`):** o jogo do intervalo com o dia do ogol fica com o dia e a nota "(a página
  dá só o intervalo; dia do ogol)"; fora do intervalo, a nota diz isso. Roda dentro do `aplicar` (e na A2, à parte).
- **D-246 (leitor comum):** "[Oct 28?]", "[Jun 23 or 25?]": o 1º dia, com a nota "data incerta (a página: ...)".
- **Leitor comum:** "[postponed to Mar 15]" dá a data do jogo (SP 1995); "[1934, Jan 21]" (ano antes do mês); "[date
  unknowed]" é data desconhecida; "W-0" e "0-W" são W.O. (PR 1963 e 1935, BA 1953 e 1960); a nota de intervalo não vale
  quando a linha do jogo traz o dia (Copa 1999).
- **Por estado:** SP passou a usar `datas_corrigidas.csv` (ogol + FN, RC5-275); RJ 1997-1998 a data do fim da linha é o dia
  do jogo (`rsssf_rj1.ler`); AM 2020 o 2º campeonato em 2021; RS 1979 `datas_corrigidas` também no ano do FN.
- **Parecer de 29/12:** RN 1950 ABC +1 (`AJUSTE_MANUAL`, RC5-360) e RO 2003 CFA sem o -3 (`SEM_AJUSTE`, RC5-367). D-256:
  PI 2016 fica o 3-1 de campo, com a nota do TJD-PI.

**Parte B (29/12)**
- **Punições (`punicoes.py`):** o desconto escrito na página só vale para o clube que a linha cita (`_cita`, com o nome
  ou a marca "*", "[" ou "+"); o bônus vale pela regra escrita na página (as regras são gerais: "winners get 1 bonus
  point"); quando a classificação geral fecha sem ajuste, o desconto de fase sem explicação sai.
- **`AJUSTE_MANUAL` e `SEM_AJUSTE`** também em DF (SEM), MS (SEM), SE, BA e RS (com a nota na edição).
- **Rótulo do ajuste** nos 27 `pacote.py`: "bônus/desconto de N pontos (tabela ou nota da página)".
- **W.O. com placar dado (D-59, leitor comum):** sem gols, vitória de quem ganhou, com o placar dado na nota; "(WO)" no
  fim da linha também; o vencedor do "awarded 1-0 to X" é o nome logo depois do "to".
- **Notas:** "points awarded to X in Sep 13" e "X fielded five irregular players" traduzidos (`observacao.py`); a nota da
  prorrogação é refeita quando o placar é corrigido (`placares_corrigidos.py`).
- **Rebaixamento:** a regra "os N últimos no geral" vai pela soma dos pontos (`rebaixamento.py`).
- **A2 e Série C:** `ano_fim` pelo último jogo.
- **Falta (parte C):** D-187, D-192, a cidade do Paraíso, RC5-014 e D-247 (RC5-260), o rótulo das tabelas repetidas
  (BRDF1-013, BRMS1-007, BRRR1-007, BRRO1-010, RC5-242), RC5-146 (SP autores de ida e volta), RC5-142 (PR Toledo e
  Maringá), BRAP1-011 (o jogo de 1975 do FN).

**Parte C (29/12): código e cadastro comuns**
- **Ordem da classificação (RC5-014, D-247, RC5-260), nos 26 `classificacao()` (não no SP):** os pontos da última fase
  só ordenam quem chegou à fase final; quem caiu antes, na mesma fase, fica pela campanha em pontos por jogo, depois o
  saldo e os gols pró por jogo. **O vice calculado (o 2º da tabela) fica pela ordem de antes** (`chave_vice`): com a
  ordem nova mudariam MT 1942, PB 1943, PR 1926 e SE 1999 (pergunta ao Guilherme; até lá, como estão).
- **Cadastro comum (`registro.FICHA_COMUM` e `clubes_ogol.json`):** 3228 "Real Brasília" (D-187; o 115301 vai para o
  3228 pelo `CORRIGE_OGOL` do DF, da Série D e da Copa); 3293 Paraíso do Tocantins (BRTO1-006); 236797 "13 de Maio",
  3127 "Atlético Três Corações", 3361 "Nacional de Muriaé", rs-hellenico e rs-ipanema em Belo Horizonte (BRAMG1-009).
  O banco do agente 1 tem os nomes antigos (1484, 1495, 1532): renomear na recarga.
- **Série C 1995 (D-192):** o Intercap é o `rs-to1-intercap` (`clubes_c.CODIGOS_EXTRA`).
- **Observações (`observacao.obs_pt`, RC5-380):** o ";" de dentro de um parêntese não corta a nota, e o ")" que a página
  perde num parêntese aninhado é fechado: 311 observações com parêntese aberto viraram 0.
- **AL 2025 (BRC-001):** `wo_sem_vencedor`: o W.O. da página sem vencedor ("W-O") vai pela tabela publicada, só com os
  jogos da fase da tabela; a seletiva da Copa do Brasil (só do ogol) é "Torneio extra" (`FASE_OGOL_ID`).
- **Autores:** ida e volta na mesma linha (`rsssf.py`, RC5-146); SP 2022, 2024 e 2025 com "/" entre os lados e "e"
  entre os gols (`_barra` no importar do SP): 117 de 121 jogos com os gols lidos.
- **Não feito:** o rótulo das tabelas repetidas (BRDF1-013, BRMS1-007, BRRR1-007, BRRO1-010, RC5-242): só conferência,
  um formato por página.
- **Vice e D-247 (decisão do Guilherme, 29/12):** a D-247 não vale para o vice (`chave_vice` fica). MT 1942: os 7 jogos
  do 3º Distrito entraram ("3° Distrito" -> "Terceiro Distrito" na correção da página, `_ordinal` devolve "3º");
  vice Dom Bosco pela tabela da página (ok do Guilherme).

**Parte 1 do 2º parecer de 29/12 (30/12): D-263 e os altos**
- **Ordem (D-263):** volta a ordem de antes da parte C; pontos por jogo só no caso da D-247 (mesmo alcance, mesma fase de
  liga, grupos com nome e de tamanhos diferentes; grupo de liga = o clube enfrentou dois ou mais nele). Conferência dos
  terceiros contra o site: 8 mudanças, todas explicadas (pedidos.md).
- **Vices:** PR 1926 Athletico-PR (D-264; 7 jogos da página voltaram, 13-1 anulado fora), SE 1999 Lagartense (D-265; o
  jogo repetido de 02/05 saiu).
- **BA 2022:** `REBAIXADOS_FONTES` (pacote.py): o Vitória da Conquista também cai (Wikipédia pt e Futebol Nacional).
- **Falta:** os médios (RC5-014 CE, 427, 432, 433, 435, 437 a 441, 365, 279, BRAC1-007, BRPI1-018, 371) e os baixos
  (RC5-428 a 431, 434, 436, 442 a 444, BRSE1-013).

**Parte 2 do 2º parecer de 29/12 (30/12): os médios**
- **Ordem:** os pontos da última fase só para quem chegou à fase final; os outros pela campanha (D-02 A); a classificação
  final da página vale mesmo sem fechar com os jogos (`rsssf.Tabela.classificacao_final`, também com o título no lugar
  da fase; D-74, D-263). Comparador dos terceiros contra o site: scratchpad d263/terceiros.py (72 mudanças, lista no pedidos.md).
- **Leitor comum:** `NOTA_EM_COLUNA` ligado também no RN e no PB, e a nota pode abrir numa linha de W.O.
- **Jogos:** RN e PB 1972 interrompidos e refeitos: "abd"; RN 1970 desempate do 4º lugar = "Desempate da vaga".
- **Não feito:** CE 1994 e 1948, PI 1961 e 1963 (sem classificação final na página; o `_turnos` do CE não está ligado).

**Parte 3 do 2º parecer de 29/12 (30/12): os baixos**
- **Leitor comum de autores (`gols.py`):** `_ACENTOS_AUTORES` (letras perdidas, só as de uma leitura) e o "p" sem minuto
  no fim do nome é pênalti.
- **Observações:** "X won the points because Y fielded an irregular player", "originally a-b but ..." e "replayed Mon DD".
- **Rebaixados:** `REBAIXADOS_PAGINA` (pacote do PE, 2020) e `REBAIXADOS_FONTES` (pacote do BA, 2022).
- **SE:** `ARTILHEIRO_MANUAL` no pacote (2022, 2023; BRSE1-013).
- **Não feitos:** SC 2015 (2º rebaixado sem fonte), RN 2018 (datas só do ogol), CE 1994 e 1948, PI 1961 e 1963 (parte 2).
- **Conferências (scratchpad):** d263/terceiros.py (3º e rebaixados contra o site) e d263/ids_site.py (partida_id contra o site).

**Parecer de 30/12, parte 1 (30/12)**
- **Ordem (D-268):** quem caiu numa fase de liga fica pelos pontos da última fase de liga comum do nível (fases da mesma
  ordem somam; sem o torneio de rebaixamento); quem caiu no mata-mata, pela campanha (D-02 A).
- **Ajuste de fase sem jogos** vale em toda conta (`aj`; BA 1997, RC5-488).
- **Rebaixados por decisão:** `REBAIXADOS_DECISAO` no pacote do SC (2015, D-269). TO 2003: tabela da página (D-270).
- **Falta:** RC5-490 (a tabela final da página: campeão e vice no topo, a ordem da página do 3º para baixo), RC5-482 a
  484, 479, 436 (o FN tem o RN 2018) e os baixos (RC5-478, 481, 485, 486, 491, 492, 429, 432).

**Parecer de 30/12, parte 2 (30/12)**
- **Classificação final da página (RC5-490):** vale do 3º para baixo (campeão, co-campeões e vice em cima) com metade dos
  clubes ou mais; `rsssf.Tabela.classificacao_final` também pela linha de cima ("Overall Table" sozinha).
- **Rebaixados da página:** `REBAIXADOS_PAGINA` no pacote do MS (2003).
- **Não feitos:** BA 1949, MG 1989, RS 1989, SE 1947, 1954 e 1989 (a tabela da página se parte na leitura).

**Parecer de 30/12, parte 3 (30/12)**
- **Ordem:** o torneio de rebaixamento comum a todos do nível é a última fase de liga comum (D-268; PE 2020); no caso da
  D-247, desempate por saldo e gols pró por jogo da fase (`desempate_d247`).
- **Leitor comum:** o colchete "dates and results" é nota da página, não autores.
- **Fases:** PE 2020, SE 2017 (FASE_ANO), MG 1956 (os stages são turnos).
- **Sem prova (D-266):** os 20 autores de duas leituras. **Pergunta:** ES 1977, grupo dos perdedores.
- **Conferências (scratchpad d263):** terceiros.py, ids_site.py (contra o site), cv.py e ids_head.py (contra o HEAD).

**2º parecer de 30/12, parte 1 (30/12)**
- **Tabela final da página:** só a da edição (depois do último jogo, campeão entre os dois primeiros, todos os nomes
  ligados); o leitor junta a tabela partida (traços, linha solta) quando a numeração segue.
- **Ordem (D-295):** D-268 só com isento (fase de liga ou grupo pulado antes da última; sem as fases de turno); sem
  isento, a campanha (pontos da última fase só para a fase final e como desempate); disputa do 3º lugar decide o 3º.
- **Terceiros contra o site de hoje:** d263/terceiros.py (f0a64d701 nas ligas recarregadas).

**2º parecer de 30/12, parte 2 (30/12)**
- **Jogos:** SE 2006 (travessão do Windows-1252, colchete sem "]"), CE 1928 (data "--- ? ---"), RO 2005 (colchete fechado
  com ")"). As correções valem sobre o texto limpo, antes do `costurar` (que junta a linha de colchete aberto).
- **ES 1977 (D-294):** o grupo dos perdedores é a Repescagem.
- **RC5-429:** os nomes pelo Futebol Nacional. pedidos.md tem a seção "Fechados por falta de prova" (D-266).

**2º parecer de 30/12, parte 3 (30/12)**
- **Autores:** `rsssf.separar_notas_dos_autores` (notas da página para a nota do jogo; as de "cancelled"/"annulled" ficam,
  senão a regra dos anulados tira o jogo: pergunta à revisão).
- **Placar invertido corrigido pelo ogol** troca o lado dos autores (SE). **SC 2015:** quadrangular = rebaixamento.
- **RJ 2018:** `REBAIXADOS_FONTES` (América).

**Parecer de 02/01/2027 (reconferência do 596e7d9d7)**
- **Tabela da página (os dois ramos do `classificacao()`):** só vale com o campeão (ou co-campeão) em 1º; a do modelo
  "PTS M W D L ... AVG" nunca (`rsssf.Tabela.soma`, D-296); antes do último jogo, só quando os jogos de cada clube são os da
  campanha (80% das linhas). O clube que a tabela não traz e foi mais longe que todos os dela fica acima deles (PR 1941).
- **Isento (D-295):** a marca é só a fase (sem o rótulo de grupo), sem as de turno e sem os desempates. Isento dentro da
  mesma fase pede a fase própria (RS 2000 e 2001: "Fase classificatória" no FASE_ANO).
- **Texto dos autores:** `separar_notas_dos_autores` corta o texto de outro jogo (rodada, data de outro jogo, placar entre
  nomes com maiúscula, rodapé por letra "[a]") com o que vem depois e fecha o colchete aberto; a nota de rodapé "[2]"/"[*]"
  vai para o jogo marcado com o mesmo sinal (no `ler`, antes do filtro). `notas_d307` e `NOTAS_D307` (GO, MG, PB, PE, RN):
  a D-307 caso a caso.
- **Página em texto:** `CLASSIFICACAO_PAGINA` no SC (1951). **Comparações:** scratchpad p0201 (ordem_tudo.py, ids_rev.py,
  gols_cmp.py contra uma revisão; ver.py, jogos.py, pag.py, fases_clubes.py).
- **Não feitos:** RC5-583 (PA 2016, separar os turnos); ES 1980 "Aor?" e RR 2006 "Le?s" (sem 2ª fonte).

**2º parecer de 02/01/2027 (reconferência do 518a58421)**
- **Lista do commit:** `git diff --name-only origin/main` (mais os novos), nunca o `git status` contra o HEAD local (antigo):
  assim a Série C e o PI ficaram de fora do 518a58421.
- **D-321:** `desempate_d321` na chave (com isento, vitórias e saldo nas fases comuns). **Anulados** caso a caso no
  JOGOS_ANULADOS (RJ, PR, PI); a data corrigida de jogo que sai vai junto (datas_corrigidas.csv). **Rótulos** "[not played]",
  "[date non available]" saem; "[cancelled]" por NOTAS_D307 "fora"; `notas_d307` tem também "obs" (chamar depois da regra).
- **Leitor:** `nota_em_coluna` aceita a data à esquerda (e vale também no MT e no PR); a tabela final escolhida: os que ela
  não traz seguem outra tabela final da página só entre si, nas vagas deles. `CLASSIFICACAO_PAGINA` também no RJ (2002).
  `classificacao_rodada` do SE conta o W.O. **Gols:** "[og] Nome", "'og", "-og", "og 7'" = contra; "PK: x-y" sai (Copa).
- **Pergunta aberta:** RC5-642 (PE 2002: D-263 x RC5-480).

**3º parecer de 02/01/2027 (reconferência do dfaa0825b)**
- **D-331:** `estagio(c)` (a última fase é liga só, sem grupos, com os mesmos clubes da anterior): aí os pontos da última
  fase não desempatam. **D-332:** `desempate_d332` só no nível com isento (depois dos pontos das fases comuns, antes da
  D-321); nas ligas um W.O. entre muitos jogos não passa à frente das vitórias (RJ 1938).
- **NAO_ISENTO** (RR 1983) e **CLASSIFICACAO_PAGINA** também no SE (1953). `nota_em_coluna` aceita a linha só com recuo
  (MT 1977); no PR só antes de 2016 (as súmulas de 2024). O W.O. não corta a nota na vírgula. Ida e volta com o público no
  meio (RN, PI 2004). Gols: "/PEN(2)", "Lelé] -" (o lado vazio, "[Cafu, Pael, Ronis;]", não: os autores só entram quando
  fecham com o placar).
- **Não feito:** RC5-732 (o mando do ogol nas 110 edições em que a página escreve o vencedor primeiro): rodada própria.

## 7. Decisões do Guilherme já tomadas

- **Novorizontino:** separado. "GE Novorizontino" (1973-1999) e "Novorizontino" (Grêmio Novorizontino, 2010) (20/11).
- **São Paulo da Floresta:** um clube só com o São Paulo de hoje; o título de 1931 é dele (20/11).
- **Prioridades:** autores dos gols com prioridade baixa; cartões, mais baixa ainda (20/11).
- **Não começar outra competição sem ele pedir** (20/11).
- **Identidade CL-005 a CL-012:** seguir as recomendações da pesquisa; clube refundado é outro cadastro (21/11).
- **Sufixo "-UF" (CL-027):** os nomes ficam como estão (21/11).
- **Edições de 2026 da C, da D e da A2:** entram, pelo ogol (21/11).
- **Prioridade (22/11, pelo agente 1):** coletar Carioca, Mineiro, Gaúcho e A3; revisão só quando ele mandar, seguindo o
  plano da revisão.
- **Carioca 1907 e 1937 (23/11):** valem os títulos que a FERJ reconhece. 1907: Fluminense e Botafogo campeões (título
  dividido, FERJ 1996), o Botafogo em `co_campeao` (D-07). 1937: além da LFRJ (Fluminense), a edição
  "1937 FMD" (torneio inacabado, 26 jogos) com o São Cristóvão campeão (FERJ, dezembro de 2023).
- **São José dos Campos (23/11, D-23c revista):** o "Esporte Clube São José" (1933) só mudou de nome para "São José
  Esporte Clube" em 24/12/1976; é um clube só (São José-SP, 9638), com os títulos da A2 de 1972 e 1980.
- **Título dividido (D-07, formato do agente 1, 23/11):** coluna `co_campeao` em `edicoes.csv`, logo depois de `vice`;
  `campeao` é o 1º da classificação; `vice` vazio (revisão de 23/12, item 7: RC5-005/006 e BRSE1-003; até então era o
  próximo que não é campeão). Paulista 1973 (vice Palmeiras, da decisão), Carioca 1907.
- **Mineiro (24/11):** "se já fez o commit e push, pode seguir" — Mineiro coletado em 25/11, espera o ok do commit.
- **Paulista A2:** incluir tudo o que existir, inclusive as edições sem jogos e as incompletas (21/11). O que só existe em
  jornal escaneado fica de fora.

Detalhes e respostas do agente 1 em `docs/coleta/pedidos.md`.
