# Terceira Divisão Colombiana (`col-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/col-3/pacote/`, do código `coleta/col-3/` e do relatório `docs/coleta/col-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 23, de 1991 a 2026; 21 sem jogos.
- **Jogos:** 4 (4 com placar); **gols:** 9; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 35; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 1 edições; **tabelas publicadas guardadas para conferência:** 5 linhas.
- **No banco:** ainda não; **último commit do pacote:** 304140966.
- **Observação da competição:** Categoría Primera C, 3º nível colombiano: 1991-2010 pela lista da RSSSF (1992, 2002 e 2005 sem torneio na RSSSF; até 2002 o campeão subia à Primera B) e 2021-2026, de volta como torneio nacional amador sem acesso, pela Wikipédia em espanhol. Só o campeão e o vice; jogos só de 2000 e 2007 (parciais).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível colombiano (col-3, Categoría Primera C; escopo A, ok do Guilherme em 16/12/2026):

- 1991-2010: uma edição por título da lista da RSSSF (col3champ.html, com o vice), 17 edições; 1992, 2002 e 2005 "not
  played" na RSSSF (a Wikipédia em espanhol dá campeão nos três anos, com o El Tiempo como fonte: não entram, como na per-2;
  ficam na lista de pendências). Até 2002 o campeão subia à Primera B; de 2003 a 2010, sem acesso.
- 2021-2026: a Primera C de volta, nacional e amadora, sem acesso (cerca de 200 clubes por ano): só o campeão e o vice, pela
  ficha da página de cada temporada da Wikipédia em espanhol (D-30 em 2026). De 2027 em diante vira a Primera C1.
Os jogos: só os que a RSSSF traz no 3º nível das páginas anuais da col-1 (data/coleta/col-1/rsssf/, só leitura): 2 jogos e
a tabela de um grupo semifinal de 2000 (o outro não tinha começado), a tabela final de 2003 e 2 jogos com as tabelas de 2007.
```

**Clubes:** a identidade segue a col-2 (`coleta/col-3/clubes_col3.py` encadeia o da col-2). Os times de base dos clubes profissionais ("Millonarios B", "América B") entram como "<clube> (reservas)"; o Chicó FC de 2000 é o Boyacá Chicó (como na col-2).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 1.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (22): 1991, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2001, 2003, 2004, 2006, 2007, 2008, 2009, 2010, 2021, 2022, 2023, 2024, 2025, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 8 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 8 | 4 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1 | 0 | — | — | — | — | — | — | — | — |
| 2020s | 6 | 0 | — | — | — | — | — | — | — | — |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1991 a 1999: 0 clubes
- 2000: 4 clubes
- 2001 a 2006: 0 clubes
- 2007: 4 clubes
- 2008 a 2026: 0 clubes

**Pontos por vitória:**

- 1991 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1991 a 2026: Categoría Primera C <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1991 a 1999: sem jogos (só a tabela final)
- 2000: pontos corridos
- 2001 a 2006: sem jogos (só a tabela final)
- 2007: pontos corridos
- 2008 a 2026: sem jogos (só a tabela final)

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 1 edições

**Observações das edições:**

- 1991: só o campeão e o vice (lista da RSSSF)
- 1993: só o campeão e o vice (lista da RSSSF)
- 1994: só o campeão e o vice (lista da RSSSF)
- 1995: só o campeão e o vice (lista da RSSSF)
- 1996: só o campeão e o vice (lista da RSSSF)
- 1997: só o campeão e o vice (lista da RSSSF)
- 1998: só o campeão e o vice (lista da RSSSF)
- 1999: só o campeão e o vice (lista da RSSSF)
- 2000: só o começo do grupo A da semifinal (a página foi feita antes do fim do torneio)
- 2001: só o campeão e o vice (lista da RSSSF)
- 2003: só a tabela do torneio final (em Manizales); sem acesso à Primera B de 2003 em diante
- 2004: só o campeão e o vice (lista da RSSSF)
- 2006: só o campeão e o vice (lista da RSSSF)
- 2007: as tabelas dos grupos e 2 dos 6 jogos do grupo final (em Barranquilla)
- 2008: só o campeão e o vice (lista da RSSSF)
- 2009: só o campeão e o vice (lista da RSSSF)
- 2010: só o campeão e o vice (lista da RSSSF)
- 2021: torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol
- 2022: torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol
- 2023: torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol
- 2024: torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol
- 2025: torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol
- 2026: torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol; D-30: terminou em 2026

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Equipo Azul: 3
- Millonarios (reservas): 2
- América de Cali (reservas): 2
- Total Soccer: 2
- Unión Magdalena (reservas): 1
- Santa Rosa de Cabal FC: 1
- Cooperamos Tolima: 1
- Escuela Carlos Sarmiento Lora: 1
- Deportivo Pereira (reservas): 1
- Boyacá Chicó: 1
- Independiente Medellín (reservas): 1
- Once Caldas (reservas): 1
- Deportivo Cali (reservas): 1
- Paz y Futuro: 1
- Boca Juniors de Soledad: 1
- Palmares FC: 1
- Electrohuila FC: 1
- Filipenses: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1991 | Millonarios (reservas) | Deportes Dinastía |
| 1993 | Unión Magdalena (reservas) | América de Cali (reservas) |
| 1994 | Santa Rosa de Cabal FC | Millonarios (reservas) |
| 1995 | Cooperamos Tolima | Internacional de Bogotá |
| 1996 | América de Cali (reservas) | Milán de Bogotá |
| 1997 | Escuela Carlos Sarmiento Lora | América de Cali (reservas) |
| 1998 | América de Cali (reservas) | Deportivo Junior de Bogotá |
| 1999 | Deportivo Pereira (reservas) | Internacional de Bogotá |
| 2000 | Boyacá Chicó | Real San Jorge |
| 2001 | Independiente Medellín (reservas) | Real San Jorge |
| 2003 | Once Caldas (reservas) | Millonarios (reservas) |
| 2004 | Deportivo Cali (reservas) | Compensar |
| 2006 | Paz y Futuro | Independiente Santa Fe (reservas) |
| 2007 | Boca Juniors de Soledad | Alianza Llanos |
| 2008 | Millonarios (reservas) | Palmares FC |
| 2009 | Palmares FC | Boca Juniors de Sincelejo |
| 2010 | Electrohuila FC | Uniautónoma |
| 2021 | Filipenses | Unión Pacífico Sur |
| 2022 | Total Soccer | Equipo Azul |
| 2023 | Total Soccer | Ciamen FC |
| 2024 | Equipo Azul | Tigres FC (reservas) |
| 2025 | Equipo Azul | La Cantera de Dosquebradas |
| 2026 | Equipo Azul | Uniautónoma |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/col-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2001 · col01:1334:** [decidido fora de campo, gm = 2, gv = 0] abandonado aos 40' com 2-0 para o Unión Magdalena (5 expulsos do Cúcuta) e dado 2-0 ("apparently awarded 2-0", RSSSF); a tabela da página conta a vitória de 2-0

### Tabelas da página que não são da edição (`TABELAS_FORA`, 4)

- **1995/96 · col96:1360:** reclassificação (soma da Copa Concasa I e II, com bônus), não é tabela de uma fase
- **1995/96 · col96:1365:** reclassificação (soma da Copa Concasa I e II, com bônus), não é tabela de uma fase
- **1995 · col95:65:** é a tabela do hexagonal final, quebrada em duas pela linha "3 Alianza Llanos" (sem ponto); a mesma tabela está na página da Wikipédia (wiki-es_1995:923), que entra na conferência
- **1995 · col95:68:** segunda metade da tabela do hexagonal final (ver col95:65)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 20)

- **1991:** Divergências de 1 gol ou de um resultado em 4 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (sem outra fonte com os jogos).
- **1992:** Copa Concasa II: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (ex.: pelos 12 jogos listados, o Alianza Llanos fez 8-3-1; a tabela dá 6-5-1). Na Concasa I, diferenças de 1 a 2 gols. Sem outra fonte com os jogos.
- **1995:** Diferenças de gols nos grupos e no hexagonal final: a tabela da Wikipédia em espanhol não bate com os resultados da própria página; a tabela do hexagonal é a mesma na RSSSF (col95:65), então o erro está nos placares da Wikipédia. Sem outra fonte com os jogos.
- **1995/96:** A página da RSSSF traz 10 das 13 datas da Copa Concasa I (faltam 21 jogos), 23 dos 24 jogos dos quadrangulares e 4 dos 12 do quadrangular final; a Wikipédia não tem os jogos desta temporada. As linhas que não fecham vêm desses jogos que faltam.
- **1996/97:** Copa Concasa I: a página da RSSSF dá alguns jogos sem placar ("Unk", só o resultado: "draw", "home win") e eles ficam de fora; a Copa Concasa II e a fase de playoff só têm tabelas, e os playoffs do título têm só 2 jogos ("Further results unknown"). A Wikipédia não tem os jogos desta temporada.
- **1997:** Diferenças de 1 a 3 gols no hexagonal: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- **1999:** Quadrangulares semifinais: a página da Wikipédia traz 21 dos 24 jogos (faltam jogos do grupo A); a fase regular não tem jogos em nenhuma fonte (só os quadrangulares e o quadrangular final).
- **2000:** Girardot FC x El Cóndor (col00:1165): a página da RSSSF diz que a vitória de 0-2 dada ao El Cóndor foi anulada ("temporary award ... revoked") e fica o 1-0 do campo; a tabela da página ainda conta o 0-2.
- **2002:** Grupo Sul: a página da RSSSF tem 4 jogos por rodada para 10 clubes (falta um por rodada); a tabela dá 9 jogos ao Deportivo Pereira B (a página tem 8) e 8 ao El Cerrito (a página tem 9). Grupos Norte e Centro com rodadas incompletas pelo mesmo motivo. O vice da lista da RSSSF é o Deportes Tolima B (finalista); a Wikipédia dá a Alianza Petrolera, porque separa o título da Primera B do torneio de reservas: fica o da RSSSF.
- **2008:** Copa Premier I, quadrangulares: diferença de 1 gol entre Leones FC (Deportivo Rionegro) e Valledupar FC num jogo da página da RSSSF.
- **2011:** Apertura: diferença de gols em 3 linhas (Academia, Centauros x Unión Magdalena): a tabela da Wikipédia em espanhol não bate com os resultados da própria página e da RSSSF (a tabela col2011 é igual à da Wikipédia).
- **2012:** Finalización, quadrangular B: falta na Wikipédia um jogo (Alianza Petrolera x Atlético Bucaramanga); a RSSSF só tem as tabelas. Fase regular do Finalización: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (um resultado).
- **2013:** Diferenças de 1 ou 2 gols em 5 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- **2015:** Diferenças de gols em 2 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- **2016:** A linha do Universitario de Popayán na tabela da Wikipédia não soma (14+7+10 = 31 para 32 jogos; no quadrangular, 0+3+2 = 5 para 6): o erro é da tabela.
- **2018:** A linha do Barranquilla FC na tabela da Wikipédia dá 9 vitórias e 10 empates com os mesmos gols dos jogos (que dão 8 e 11): o erro é da tabela.
- **2020:** As linhas do Real San Andrés e do Tigres na tabela da Wikipédia não somam (6+2+8 = 16 e 2+6+10 = 18 para 17 jogos): o erro é da tabela.
- **2021-I:** A Wikipédia dá o título da 2021-I ao Atlético Huila, que ganhou a final extra contra o Deportes Quindío (campeão do torneio); a lista da RSSSF e o escopo dão o título ao Quindío, e a final extra entra como "Desempate do título (final extra)".
- **2025-I:** D-48 (04/12/2026): 2025 em duas edições, como 2021. A RSSSF (col2champ) dá um título só, do Jaguares, com o Cúcuta Deportivo de vice; a Dimayor e a Wikipédia dão dois campeões: Jaguares no Apertura (0-0 e 3-0 contra o Patriotas Boyacá) e Cúcuta no Finalización (contra o Real Cundinamarca). A grande final não foi jogada.
- **2025-II:** D-48 (04/12/2026): o Finalización de 2025 é edição à parte; campeão Cúcuta Deportivo (final contra o Real Cundinamarca, 3-2 nos pênaltis).

### Identidade dos clubes

Regras em `coleta/col-3/clubes_col3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível colombiano (col-3): os da col-2 (coleta/col-2/clubes_col2.py, que já inclui a col-copa e a col-1) mais
os que só jogaram a Primera C. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos.

Times de base dos clubes profissionais ("Millonarios B", "América B") entram como "<clube> (reservas)", como na col-2.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Colômbia)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (21):** todas menos 2000 (2 jogos e a tabela do começo de um grupo semifinal) e 2007 (2 dos 6 jogos do grupo final, com as tabelas); 2003 tem só a tabela do torneio final.
- **Edições sem jogos** (21): 1991, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2001, 2003, 2004, 2006, 2008, 2009, 2010, 2021, 2022, 2023, 2024, 2025, 2026.
- **Décadas com menos da metade dos gols com autor:** 2000s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 16/12/2026 (fase 4 do plano único, letra a: 3ª divisão da Colômbia, a Categoría Primera C; escopo A). Ainda não está no banco.
- Quase só campeão e vice: 1991-2010 pela lista da RSSSF, 2021-2026 pela ficha da Wikipédia em espanhol; jogos só de 2000 (o começo de um grupo semifinal) e 2007 (2 jogos do grupo final); 2003 só com a tabela do torneio final.
- Divergências com a Wikipédia em espanhol (fica a RSSSF; terceira fonte pedida): campeões em 1992 (Deportes Quindío B), 2002 (Expreso Rojo) e 2005 (La Tebaida FC), anos "not played" na RSSSF; 2000 (El Cerrito FC x Chicó FC).
- Identidade a conferir: Chicó FC de 2000 = Boyacá Chicó (como na col-2); Corpereira de 1999 = Deportivo Pereira (reservas); Ferroclub = Santa Rosa de Cabal FC e Seguros La Equidad = Internacional de Bogotá (regras da col-2).
- Fora: os jogos de 2021-2026 (cerca de 200 clubes amadores por ano, na Wikipédia).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/col-3.md`):

- COL3-001 (alta) A edições (faltando) — 1992; 2002: O Historial da es dá 1992: Deportes Quindío "B" campeão, Ferro Club vice (final em Pereira; El Tiempo de 05/12/1992 e 04/03/1993), e conta que a ficha do Quindío B foi vendida à Fiorentina (El Tiempo, 21/03/1993); 2002: 
- COL3-002 (media) A edições (faltando) — 2005: O Historial da es dá La Tebaida F.C. campeão e Ipiales F.C. vice (final em Ipiales), com um blog local como fonte (larazonlatebaida.blogspot.com, dez/2005). O La Tebaida FC está no grupo A de 2007 da RSSSF | SUGESTÃO: de
- COL3-003 (alta) A título (divergência de fontes) — 2000: A página da RSSSF de 2000 foi feita antes do fim (só a 1ª rodada da semifinal) e só acrescenta "Chicó FC (Bogotá) were champions". O Historial da es dá El Cerrito F.C. campeão e Atlético Bucaramanga "B" vice, e diz que o
- COL3-004 (media) A vice (divergência de fontes) — 1996; 1998; 2000; 2001; 2004: Historial da es: 1996 Milán F.C. do Valle del Cauca; 1998 Junior "B" (Barranquilla); 2000 Atlético Bucaramanga "B"; 2001 Deportivo Pereira "B"; 2004 Escuela Carlos Sarmiento. A RSSSF repete o Real San Jorge em 2000 e 200
- COL3-005 (media) E clubes (clube errado) — 1991: O Historial da es dá Deportes Dinastía "B" (o time reserva); a RSSSF só diz "Deportivo Dinastia (Riosucio)" | SUGESTÃO: "Deportes Dinastía (reservas)", como os outros times B da coleta; fonte: https://es.wikipedia.org/wi
- COL3-006 (media) B classificação (tabela não lida) — 2007: A página traz a tabela final do "Championship Playoff" (em Barranquilla): Boca Juniors 3 2-1-0 7, Alianza Llanos 3 1-1-1 4, Once Caldas 3 0-2-1 2, Santa Fe 3 0-2-1 2; e as tabelas dos grupos A (6 clubes) e B (5). São tab
- COL3-007 (media) B classificação (tabela não lida) — 2003: "División C Final Tournament (in Manizales)": Once Caldas 3 3-0-0 9, Millonarios 3 1-1-1 4, Esc. Carlos Sarmiento 3 0-2-1 2, Expreso Rojo 3 0-1-2 1 (tabela sem gols) | SUGESTÃO: classificação de 2003 com os 4 clubes dess
- COL3-008 (baixa) A relatório (texto de outra competição) — 1991; 1995; 1997; 1999; 2000; 2008: coleta/col-3/explicacoes.py é cópia do da col-2 (EXPLICACOES, CORRIGE e TABELAS_FORA da 2ª divisão, até com a docstring "col-2"); a Primera C dessas edições não tem jogos | SUGESTÃO: esvaziar EXPLICACOES, CORRIGE e TABEL
- COL3-009 (baixa) A edições (observação do acesso) — 1991-2002: es: em 1991 o torneio não deu acesso ("no otorgó cupos para subir de categoría. Para 1992 se aprobó el sistema de ascenso"); quando o campeão era um time B, a ficha ia para outro clube: 1992 Quindío B para a Fiorentina, 
- COL3-010 (baixa) A edições (formato) — 21 edições: SUGESTÃO: formato "só o campeão e o vice"; mexer em: coleta/col-3/edicoes.py (mesmo texto da ecu-3)
- COL3-011 (baixa) E clubes (identidade a conferir) — 2010; 2026: A es linka artigos diferentes: [[Universidad Autónoma Fútbol Club]] em 2010 e [[Uniautónoma Fútbol Club]] em 2026; o profissional deixou a Dimayor depois de 2015 | SUGESTÃO: conferir a continuidade do clube de 2026 (sem 

## 10. Arquivos e comandos

Código em `coleta/col-3/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas "Primera C <ano> (Colombia)" de 2021 a 2026 para |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da col-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_col3.py` | Clubes do 3º nível colombiano (col-3): os da col-2 (coleta/col-2/clubes_col2.py, que já inclui a col-copa e a col-1) mais |
| `conferir.py` | Conferência de cada edição da col-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do 3º nível colombiano (col-3, Categoría Primera C; escopo A, ok do Guilherme em 16/12/2026): |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão colombiana (col-2), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do 3º nível colombiano (Primera C) e grava o pacote em data/coleta/col-3/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da col-2: trechos da seção "Second Level" das páginas anuais da RSSSF (data/coleta/col-1/rsssf/, |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da col-2 (data/coleta/col-3/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/col-3/wikipedia/es_<chave>.txt): cópia do leitor da col-1 com as fases da |

- Fontes baixadas: `data/coleta/col-3/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/col-3/pacote/`; relatório: `docs/coleta/col-3.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/col-3/baixar_wikipedia.py
python coleta/col-3/importar.py
python coleta/col-3/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py col-3 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

