# Revisão transversal: clubes e países (grupo CL4)

Data: 03/12/2026. 100 competições do banco (db/futebol.db, só leitura), painel/dados/*.js e o site
(https://clubeanalitico.pages.dev). Achados CL4-001 a CL4-040 (SCRATCH/achados_CL4.csv).

**Resumo.** Nenhum nome de exibição se repete em dois cadastros, mas o escudo e a cor saem do nome sem acento, e 5 pares de
clubes diferentes dividem escudo no site (o pior: o Olimpia do Paraguai com o escudo do Olímpia-SP). Há 11 clubes com dois
cadastros e 10 cadastros que juntam clubes diferentes; os altos no ar são o campeão gaúcho de 1933 com nome quebrado
("SÃ□O PAULO-RS") e o SVS Linz com 54 jogos por temporada na Áustria 1960/61-1963/64. Países e bandeiras estão certos.

## Como o painel usa o nome do clube

- Cada competição é uma página (`dados/<slug>.js`); tabelas, participações, "Por clube" e o endereço `#clube/.../<slug>`
  usam o nome de exibição. Só há junção na tela se dois cadastros da MESMA competição tiverem o mesmo nome ou o mesmo
  endereço: conferido nas 100, não há nenhum caso.
- O escudo e a cor são globais (`const ESCUDOS` e `const CORES` em `painel/index.html`), pela chave do nome, e o arquivo vem
  de `baixar_escudos.arquivo(nome)`, que tira acento, caixa e pontuação. É aqui que clubes de países diferentes se juntam.
- O painel não mostra o país do clube (só a bandeira da competição no seletor).

## 1. Homônimos (CL4-001 a CL4-006, CL4-038)

Conferido: os 7.508 cadastros (nomes iguais e nomes que dão o mesmo arquivo de escudo); as chaves de PART, CJV e VIT de
cada uma das 100 competições.
- Nomes iguais em dois cadastros: **0** (o caso "Nautico" x "Náutico" saiu com o 63c69c08).
- Mesmo arquivo de escudo: **8 grupos**. Clubes diferentes que dividem escudo e cor no site: Olimpia (PAR) x Olímpia (SP)
  (CL4-002), Hercules (CUW) x Hércules (ESP) (CL4-003), Independencia (URU) x Independência (AC) (CL4-004, causa do UY-021),
  Falcón FC (VEN) x Falcon FC (SE) (CL4-005), Botafogo/BA (Buriti Alegre, GO) x Botafogo-BA (CL4-038). Latente: Nautico
  (SUR) x Náutico (CL4-006). Os outros dois grupos são o mesmo clube em dois cadastros (São Paulo-RS, Évian).
- Causa e correção geral: CL4-001 (chave do escudo por nome + país ou por clube_id; regra das coletas comparando sem
  acento, D-CL4-03).
- Nomes sugeridos pela regra do plano 2.2 (cidade primeiro): "Hercules de Willemstad", "Independencia de Montevideo",
  "Falcón de Coro", "Nautico de Paramaribo", "Botafogo de Buriti Alegre"; o Olimpia já tem a D-25 e ("Olímpia-SP").
- Prova no ar: https://clubeanalitico.pages.dev/?c=par-1#clube/resumo/olimpia

## 2. O mesmo clube com dois cadastros (CL4-007 a CL4-016)

Métodos (scripts em `revisao/CL4/`): códigos de clube nos calendários do ogol guardados (`ogol_ids.py`, `ogol_analise.py`:
37 códigos com mais de um cadastro); nome-núcleo igual no mesmo país e lugar (`duplicados.py`: 128 grupos); o mesmo nome de
fonte em dois cadastros da mesma cidade (`nome_fonte_comum.py`: 18); clubes da mesma cidade ativos no mesmo ano em
competições diferentes (`mesma_cidade.py`: 127 pares). Revisados à mão os que não eram times reservas nem refundações já
decididas; confirmados na Wikipédia ou na RSSSF:

| Id | Clube | Cadastros | Prova |
|---|---|---|---|
| CL4-007 | Ferroviário do Recife | Série B 1971-72 x Pernambucano 1955-98 | Wikipédia pt |
| CL4-008 | Vitória-PE e Paulistano-PE | aparecem como "16927" e "66985" no Pernambucano (no ar) | clubes_pe1.py |
| CL4-009 | São Paulo-RS | "SÃO PAULO-RS" 1927-1975, campeão de 1933 (no ar, alta) | RSSSF rs1933 |
| CL4-010 | AA Cabofriense | Carioca 1987-92 no cadastro da AD Cabofriense (1997) | Wikipédia pt, RSSSF rj1992 |
| CL4-011 | Barra FC (Teresópolis) | "Barra-RJ" no Carioca 1995 | Wikipédia pt |
| CL4-012 | EC Limoeiro | "Esporte Limoeiro" no Cearense 1995-99 | Wikipédia pt, RSSSF ce1998 |
| CL4-013 | Sport Campo Mourão | "Campo Mourão" e "SPORT CAMPO MOURÃO" | RSSSF pr1990, pr1992 |
| CL4-014 | Omonia | "Omonia Nicosia" (grego 1972/73) x "Omonia" (cipriota) | Wikipédia en |
| CL4-015 | DFC Prag | "DFC Praga" (alemão 1902/03) x "DFC Prag" (tch-1) | Wikipédia en |
| CL4-016 | Évian | cadastro órfão "Evian" (resto do FR-021) | banco |

Conferidos e certos (não é erro): Colatina e Guará (o ogol dá dois códigos a um clube só, CL4-039); Cascavel (três clubes
diferentes, como no banco); Uruguay Club x Uruguay Montevideo (a Wikipédia es diz que o Uruguay Montevideo nunca jogou a 1ª);
Toronto Blizzard NASL x CSL e os times reservas da Argentina, Colômbia e Uruguai (separados de propósito).

## 3. Clubes diferentes num cadastro (CL4-017 a CL4-027, CL4-040)

Sinais usados: dois códigos do ogol no mesmo cadastro (48), intervalos grandes entre participações (`intervalos.py`: 299 com
30 anos ou mais; 42 brasileiros sem cidade com 12 ou mais) e jogos de um clube contra ele mesmo.
- **Nancy** (fra-1): FC Nancy (1935-1965) junto com a AS Nancy-Lorraine (1967). CL4-017, decisão D-CL4-01 (rec.: separar,
  como o Toulouse da D-24 a).
- **Brasil, clubes sem cidade**: Botafogo-RS (São Gabriel 1936 x Três de Maio 1986), Bela Vista-PR (Curitiba 1916 x Bela
  Vista do Paraíso 1964), Internacional-PA (Belém 1913 x Alenquer 1977), Independente-GO (Goiânia 1948 x Goiás 1974)
  (CL4-018 a CL4-021). É sistemático: 485 clubes brasileiros sem cidade; amostra de 18 com intervalo grande: 4 juntados,
  1 duplicado, 3 certos, 10 sem como saber (CL4-022; lista em `revisao/CL4/lista_bra_sem_cidade.txt`).
- **Jogos de um clube contra ele mesmo** (15 no banco): SVS Linz x SVS Linz (8, aut-1 1960/61-1963/64, o LASK da matriz
  caiu no SVS Linz, alta, CL4-023); Apollon x Apollon (cyp-1 1978/79, era o APOEL, CL4-024); Universidad Central e Aragua FC
  (ven-copa 2007, 2008 e 2010: UCV Aragua e UA Aragua juntados, CL4-025); Independiente Santa Fe (col-1 1971, CL4-026);
  Bangu (bra-rj-1 1991, CL4-027).
- Neuchâtel Xamax + FC Cantonal: fusão de 1970, um clube só para a Wikipédia e o clube (CL4-040, não é erro).
- Paykan (Teerã x Qazvin x Qods): decisão já pendente; não reaberta.

## 4. Países e bandeiras (CL4-028, CL4-029)

- Tabela `pais`: 76 países, todos com nome, código e confederação; 70 com competição; os 6 só de clubes estrangeiros são
  País de Gales (Cardiff, Swansea), Mônaco (Monaco), Liechtenstein (Vaduz), Eslováquia (15 do tch-1), Ucrânia (Rusj
  Užhorod e 4 de Lwów na pol-1) e Lituânia (5 de Wilno na pol-1). Alemanha Oriental e Tchecoslováquia ficam sem clubes (os
  clubes vão para o país de hoje).
- Bandeiras do seletor: 70 conferidas na folha (SCRATCH/CL4/bandeiras.png), todas certas, inclusive Inglaterra e Escócia,
  Taiti (Polinésia Francesa), Nova Caledônia, Curaçao, Ilhas Cook, Samoa e Alemanha Oriental. Continente do Suriname =
  "América do Norte e Central" (CONCACAF), certo.
- Clubes estrangeiros nas ligas: Cardiff e Swansea no eng-1, Monaco no fra-1, Vaduz no sui-1, Chiasso no ita-1, os cipriotas
  no gre-1, os canadenses no usa-1, Tapachulteca (México) no slv-1: todos com o país certo.
- Único desvio: Mônaco com confederação UEFA (não é membro), CL4-028, baixa.
- Fora do escopo do painel: a coluna `codigo` usa códigos da FIFA (ALG, GER, NED...), e o comentário do esquema diz "ISO
  3166"; não muda nada na tela.

## 5. Escudos (CL4-030 a CL4-036)

- Conferência automática de todos os escudos de fonte externa: 2.814 do ogol contra os calendários da competição do próprio
  clube (`escudo_fora.py`) e 368 da ESPN contra os placares (`escudo_fora_espn.py`): 1 errado em cada (Sanjoanense com o
  escudo da AD Sanjoanense portuguesa, entrada velha do ogol_auto.json, CL4-030; USAC e Universidad com o escudo do UCR da
  Costa Rica, CL4-031). Há 10 + 7 entradas de clubes que não existem mais no banco.
- Mesmo arquivo em clubes diferentes: 37 grupos (lista em `revisao/CL4/lista_escudos_iguais.txt`); errados à vista: Dukla
  Praga com o do Příbram (CL4-032), Green Cross, Bloemfontein Celtic, Bay United, Wa All Stars, SO Montpellier, Rangol,
  Americana (CL4-033, decisão D-CL4-02).
- Folha de contato: 314 clubes (os 4 mais frequentes de cada uma das 80 competições novas) + 38 suspeitos
  (SCRATCH/CL4/folha300_1.png a _6.png e folha_suspeitos_1.png). Nos 314: nenhum escudo de outro clube fora dos já citados,
  nenhum genérico; 38 sem escudo. São Caetano EC com o escudo do São Caetano de futsal (CL4-034).
- Faltando: Haiti, Jamaica, Panamá, Suriname, Trinidad e Tobago 0%, Curaçao 2%, Canadá 4% (não há calendários do ogol
  guardados; CL4-035) e Alemanha Oriental 10% (CL4-036). Nas 80 novas, 2.824 de 6.345 clubes têm escudo (45%).

## Altos no ar

- CL4-009: Gaúcho 1933, campeão "SÃ□O PAULO-RS" (cadastro duplicado do São Paulo-RS):
  https://clubeanalitico.pages.dev/?c=bra-rs-1#campeonato/resumo/1933
- CL4-023: Áustria 1960/61 a 1963/64, SVS Linz com 54 jogos e o LASK com 26: https://clubeanalitico.pages.dev/dados/aut-1.js

## Perguntas ao Guilherme

Detalhes e provas em SCRATCH/decisoes_CL4.md.
- D-CL4-01: FC Nancy (1935-1965) e AS Nancy-Lorraine são dois clubes? (rec.: sim, separar, como o Toulouse).
- D-CL4-02: clube separado por refundação ou compra de vaga fica sem o escudo do sucessor? (rec.: sim; buscar o da época para
  Dukla, Green Cross e Bloemfontein Celtic).
- D-CL4-03: a regra de nome único das coletas passa a comparar sem acento, caixa e pontuação? (rec.: sim).
- D-CL4-04: Atlético Tetuán (Espanha 1951/52) e Moghreb Tétouan ficam separados? (rec.: sim, como hoje).
