# Terceira Divisão Colombiana (`col-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/col-3/pacote/`, do código `coleta/col-3/` e do relatório `docs/coleta/col-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 25, de 1991 a 2026; 23 sem jogos.
- **Jogos:** 4 (4 com placar); **gols:** 9; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 41; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 2 edições; **tabelas publicadas guardadas para conferência:** 5 linhas.
- **No banco:** ainda não; **último commit do pacote:** 304140966.
- **Observação da competição:** Categoría Primera C, 3º nível colombiano: 1991-2010 pela lista da RSSSF, com 1992 e 2002 (não disputados para a RSSSF) e o campeão de 2000 pela Wikipédia em espanhol; 2005 fica fora. 1991 sem acesso; de 1992 a 2002 o campeão subia à Primera B (os times B vendiam a vaga); sem acesso de 2003 a 2010. De volta em 2021-2026 como torneio nacional amador sem acesso, pela Wikipédia em espanhol. Quase só o campeão e o vice; jogos só de 2000 e 2007 (parciais); classificação de 2003 e 2007 pelas tabelas finais da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível colombiano (col-3, Categoría Primera C; escopo A, ok do Guilherme em 16/12/2026):

- 1991-2010: uma edição por título da lista da RSSSF (col3champ.html, com o vice), 17 edições, mais 1992 e 2002, "not
  played" na RSSSF, que entram só com o campeão e o vice da Wikipédia em espanhol (D-204 B, 23/12/2026); 2005 fica fora (a
  Wikipédia dá campeão, com um blog local de fonte). 1991 sem acesso; de 1992 a 2002 o campeão subia à Primera B; de 2003 a
  2010, sem acesso. 2000: campeão El Cerrito, sem vice (D-205 B).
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
- **Edições sem tabela para conferir** (24): 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2001, 2002, 2003, 2004, 2006, 2007, 2008, 2009, 2010, 2021, 2022, 2023, 2024, 2025, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 9 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 9 | 4 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1 | 0 | — | — | — | — | — | — | — | — |
| 2020s | 6 | 0 | — | — | — | — | — | — | — | — |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1991 a 1999: 0 clubes
- 2000: 4 clubes
- 2001 a 2002: 0 clubes
- 2003: 4 clubes
- 2004 a 2006: 0 clubes
- 2007: 8 clubes
- 2008 a 2026: 0 clubes

**Pontos por vitória:**

- 1991 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1991 a 2026: Categoría Primera C <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1991 a 1999: sem jogos (só o campeão e o vice)
- 2000: pontos corridos
- 2001 a 2002: sem jogos (só o campeão e o vice)
- 2003: sem jogos (só a tabela final)
- 2004 a 2006: sem jogos (só o campeão e o vice)
- 2007: pontos corridos
- 2008 a 2026: sem jogos (só o campeão e o vice)

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 2 edições

**Observações das edições:**

- 1991: só o campeão e o vice (lista da RSSSF); sem acesso: o acesso à Primera B começou em 1992 (Wikipédia em espanhol, Historia). Vice: a RSSSF escreve "Deportivo Dinastia (Riosucio)"; a Wikipédia em espanhol dá o Deportes Dinastía "B", o time reserva (o profissional jogava a Primera B de 1991): entra o Deportes Dinastía (reservas) (COL3-005)
- 1992: a RSSSF dá como não disputado; campeão e vice pela Wikipédia em espanhol, artigo "Categoría Primera C" (Historial de campeones; data/coleta/col-3/wikipedia/es_historial.txt), com o El Tiempo de 05/12/1992 ("En Pereira se jugará") e de 04/03/1993 ("Es increíble!"); final em Pereira; D-204 B (23/12/2026). O Deportes Quindío B não podia subir: a ficha foi vendida à Fiorentina de Florencia (El Tiempo, 21/03/1993), que jogou a Primera B 1993
- 1993: só o campeão e o vice (lista da RSSSF); o Unión Magdalena B não podia subir: a ficha foi cedida ao Deportivo Samarios, que jogou a Primera B 1994 (Wikipédia em espanhol, Historia)
- 1994: só o campeão e o vice (lista da RSSSF)
- 1995: só o campeão e o vice (lista da RSSSF)
- 1996: só o campeão e o vice (lista da RSSSF); o América B não podia subir: a ficha foi comprada pelo Atlético Buenaventura, que jogou a Primera B 1997 (Wikipédia em espanhol, Historia). Vice: a RSSSF dá o Milán FC (Bogotá); a Wikipédia em espanhol, o Milán F. C. do Valle del Cauca; fica o da RSSSF (D-205 B)
- 1997: só o campeão e o vice (lista da RSSSF)
- 1998: só o campeão e o vice (lista da RSSSF); o América B não podia subir: a ficha foi vendida ao Palmira F. C. (Expreso Palmira), que jogou a Primera B 1999 (Wikipédia em espanhol, Historia). Vice: a RSSSF dá o Deportivo Junior (Bogotá); a Wikipédia em espanhol, o Junior "B" (Barranquilla); fica o da RSSSF (D-205 B)
- 1999: só o campeão e o vice (lista da RSSSF)
- 2000: só o começo do grupo A da semifinal (a página foi feita antes do fim do torneio); campeão El Cerrito (D-205 B, 23/12/2026, COL3-003): a Wikipédia em espanhol dá o El Cerrito F. C., que jogou a Primera B 2001 (só o campeão subia; RSSSF col01, "Club Deportivo El Cerrito"). A RSSSF dá o "Chicó FC (Bogotá)" numa nota de uma página feita antes do fim do torneio (col00: só a 1ª rodada do grupo A da semifinal, "Group B did not start yet"); o Chicó entrou na Primera B comprando a ficha de um clube dela (El Tiempo, 02/03/2001, "Unión Meta, fuera de la Primera B"). Sem vice: a RSSSF dá o Real San Jorge (o mesmo vice de 2001) e a Wikipédia, o Atlético Bucaramanga "B". Sem classificação: os 2 jogos são só o começo de um grupo semifinal
- 2001: só o campeão e o vice (lista da RSSSF); vice: a RSSSF dá o Real San Jorge (Montelíbano), o mesmo de 2000; a Wikipédia em espanhol, o Deportivo Pereira "B"; fica o da RSSSF (D-205 B)
- 2002: a RSSSF dá como não disputado; campeão e vice pela Wikipédia em espanhol, artigo "Categoría Primera C" (Historial de campeones; data/coleta/col-3/wikipedia/es_historial.txt), com a página da Difútbol "Definidos los finalistas" (cópia de 11/12/2002 no archive.org); final em Cali; D-204 B (23/12/2026). O Expreso Rojo subiu: está na Primera B 2003; foi o último ano com acesso
- 2003: só a tabela do torneio final (em Manizales); sem acesso à Primera B de 2003 em diante
- 2004: só o campeão e o vice (lista da RSSSF); vice: a RSSSF dá o Compensar (Bogotá); a Wikipédia em espanhol, a Escuela Carlos Sarmiento; fica o da RSSSF (D-205 B)
- 2006: só o campeão e o vice (lista da RSSSF)
- 2007: as tabelas dos grupos e 2 dos 6 jogos do grupo final (em Barranquilla)
- 2008: só o campeão e o vice (lista da RSSSF)
- 2009: só o campeão e o vice (lista da RSSSF)
- 2010: só o campeão e o vice (lista da RSSSF); vice: o Uniautónoma (a RSSSF escreve "Universidad Autónoma del Caribe (Barranquilla)"); a Wikipédia em espanhol conta este vice e o de 2026 para o mesmo artigo (Universidad Autónoma Fútbol Club) (COL3-011)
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
- Deportes Quindío (reservas): 1
- Unión Magdalena (reservas): 1
- Santa Rosa de Cabal FC: 1
- Cooperamos Tolima: 1
- Escuela Carlos Sarmiento Lora: 1
- Deportivo Pereira (reservas): 1
- Deportivo El Cerrito: 1
- Independiente Medellín (reservas): 1
- Expreso Rojo: 1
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
| 1991 | Millonarios (reservas) | Deportes Dinastía (reservas) |
| 1992 | Deportes Quindío (reservas) | Santa Rosa de Cabal FC |
| 1993 | Unión Magdalena (reservas) | América de Cali (reservas) |
| 1994 | Santa Rosa de Cabal FC | Millonarios (reservas) |
| 1995 | Cooperamos Tolima | Internacional de Bogotá |
| 1996 | América de Cali (reservas) | Milán de Bogotá |
| 1997 | Escuela Carlos Sarmiento Lora | América de Cali (reservas) |
| 1998 | América de Cali (reservas) | Deportivo Junior de Bogotá |
| 1999 | Deportivo Pereira (reservas) | Internacional de Bogotá |
| 2000 | Deportivo El Cerrito | — |
| 2001 | Independiente Medellín (reservas) | Real San Jorge |
| 2002 | Expreso Rojo | Once Caldas (reservas) |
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

### Divergências entre fontes já explicadas (`EXPLICACOES`, 3)

- **2000:** A página da RSSSF (col00) foi feita antes do fim do torneio: só a 1ª rodada do grupo A da semifinal (2 jogos) e a nota "Chicó FC (Bogotá) were champions of 3rd level 2000". Pela D-205 B (23/12/2026) o campeão é o El Cerrito (Wikipédia em espanhol; subiu à Primera B 2001), sem vice e sem classificação; os 2 jogos ficam na lista.
- **2003:** Classificação pela tabela do torneio final da RSSSF (col03), que não tem gols: só jogos, vitórias, empates, derrotas e pontos (COL3-007).
- **2007:** Classificação: os 4 do quadrangular final pela tabela final dele e os 4 eliminados do grupo A pela tabela final do grupo (tabelas sem gols da RSSSF, col07; COL3-006). O grupo B só tem uma tabela parcial (28/08): Sampdoria Puerto Boyacá, La Equidad e Millonarios ficam de fora. Dos 6 jogos do quadrangular final, a página só tem os placares da 3ª rodada.

### Identidade dos clubes

Regras em `coleta/col-3/clubes_col3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível colombiano (col-3): os da col-2 (coleta/col-2/clubes_col2.py, que já inclui a col-copa e a col-1) mais
os que só jogaram a Primera C. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos.

Times de base dos clubes profissionais ("Millonarios B", "América B") entram como "<clube> (reservas)", como na col-2.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Colômbia)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (23):** todas menos 2000 (2 jogos e a tabela do começo de um grupo semifinal) e 2007 (2 dos 6 jogos do grupo final, com as tabelas); 2003 tem só a tabela do torneio final. A classificação de 2003 e a de 2007 vêm das tabelas finais da RSSSF, que não têm gols (COL3-006 e COL3-007).
- **Edições sem jogos** (23): 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2001, 2002, 2003, 2004, 2006, 2008, 2009, 2010, 2021, 2022, 2023, 2024, 2025, 2026.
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
| `explicacoes.py` | Correções e explicações da coleta do 3º nível colombiano (col-3, Categoría Primera C), edição a edição (entram no |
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

