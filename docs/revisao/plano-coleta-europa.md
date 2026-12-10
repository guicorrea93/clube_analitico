# Plano de correção — coleta Europa

> **Reconferência de 10/12/2026:** este plano foi reconferido no pacote. O que falta, em ordem (regressões e
> código comum antes de voltar a coletar), está em `docs/revisao/recado-rc5-2026-12-10.md`, seção "Agente 3 (coleta Europa)".
> Achados novos: RC5-xxx (e PAR2/HUN1 nas coletas América do Sul e Europa). A nota de cada id está no fim de
> `o_que_a_fonte_diz` do `achados.csv` ("RECONF 10/12: ..."). Ids que esta lista dá como abertos podem já estar
> corrigidos: vale a coluna `situacao` do `achados.csv`.

Para: agente de coleta Europa. Revisão de 03/12/2026 (4ª rodada: reconferência RC4, clubes CL4, painel PN4 e grupos EUA,
EUB, EUC e EUD). Substitui o plano de 22/11.
Competições com id aberto: Italiano (`ita-1`), Alemão (`ger-1`), Francês (`fra-1`), Português (`por-1`), Holanda
(`ned-1`), Escócia (`sco-1`), Bélgica (`bel-1`), Turquia (`tur-1`), Grécia (`gre-1`), Chipre (`cyp-1`), Alemanha
Oriental (`gdr-1`), Tchecoslováquia (`tch-1`), Tchéquia (`cze-1`), Polônia (`pol-1`), Noruega (`nor-1`), Dinamarca
(`den-1`), Suíça (`sui-1`) e Áustria (`aut-1`). Inglês e Espanhol: nada aberto.


## Numeração das decisões

Este plano cita as decisões pelo id provisório do revisor. A numeração final (respostas do Guilherme) está em
`docs/revisao/decisoes-guilherme.md`:

| Id do revisor | Decisão |
|---|---|
| AUT1-007a | D-29 |
| D-CL4-01 | D-64 |
| D-EUB-1 | D-32 |
| D-EUC-01 | D-29 |
| D-EUC-02 | D-64 |
| D-EUC-03 | D-64 |
| D-EUC-04 | D-64 |
| DEN1-006 | D-64 |
| GRE1-001 | D-32 |
| NED-A | D-40 |
| SCO-A | D-62 |
| SUI1-007 | D-64 |

## Como usar

1. Só comece quando o Guilherme mandar corrigir. A exceção é "ANTES DA PRÓXIMA COLETA": faça antes da Hungria. Os
   revisores dizem que a coleta pode seguir depois disso.
2. Corrija na ordem: "ANTES DA PRÓXIMA COLETA", "ERRADO NO AR", depois cada competição de cima para baixo.
3. Cada linha é um resumo. A correção completa de cada id está no `docs/revisao/achados.csv`, coluna
   `o_que_a_fonte_diz`, depois de "SUGESTÃO:". Nos ids antigos (DE, FR, PT, RC4), a nota da reconferência de 03/12 diz o
   que falta (`revisao/rodada4/reconferencia_RC4.csv` e `docs/revisao/reconferencia-2026-12-03.md`).
4. "espera decisão ...": o Guilherme ainda não respondeu. As decisões novas (D-26 em diante) estão sendo montadas em
   `docs/revisao/decisoes-guilherme.md`; o texto de cada uma está em `revisao/rodada4/decisoes_EUA.md` (NED-A, SCO-A),
   `_EUB.md` (D-EUB-1), `_EUC.md` (D-EUC-01 a 05), `_EUD.md` (AUT1-007a/b/c, DEN1-006, SUI1-007) e `_CL4.md` (D-CL4-01).
   "pela D-18", "pela D-24", "pela D-03": decisões já respondidas em 22/11 (corrija pela resposta).
5. Identifique jogos por competição + data + clubes, nunca pelo `partida_id`.
6. Depois de cada liga: `python coleta/<slug>/importar.py`, `python coleta/comum-europa/testar_carga.py <slug> <scratch>`,
   `python coleta/comum-europa/documentar.py` (a ficha em `documentacao/` é gerada: não editar à mão).
7. No fim: escreva os ids corrigidos em `docs/coleta/pedidos-europa.md` e rode as varreduras
   `python -I revisao/tela/varredura.py` e `python -I revisao/tela/datas_repetidas.py` (copie e troque a lista de
   competições). Para os rebaixados: `python -I revisao/EUD/rebaixados.py`. O agente 1 recarrega o banco e publica.

## ANTES DA PRÓXIMA COLETA (Hungria)

1. **Rebaixado = "não está na temporada seguinte"** — a regra erra em quatro jeitos. Montar `clubes_de` só com a tabela da
   1ª divisão da temporada seguinte (não com as do play-off); contar os clubes de EXCLUIDOS como presentes; fusão e
   retirada não são queda (D-18c); temporadas com grupos também. Conferir com a caixa "relegated" da Wikipédia e as notas
   da RSSSF ao fechar cada liga.
   - `coleta/nor-1/importar.py` (~l. 564), `coleta/sui-1/importar.py` (l. 791), `coleta/aut-1/importar.py` (l. 582),
     `coleta/den-1/importar.py` (l. 636, mesmo código, sem erro hoje): NOR1-002, SUI1-001, AUT1-001.
   - `coleta/bel-1/importar.py` (~l. 865, EXCLUIDOS): BEL1-001.
   - `coleta/cyp-1/importar.py` e `coleta/gre-1/importar.py` (fusões e retiradas): CYP1-004, GRE1-003.
   - `coleta/tur-1/importar.py` (temporadas com grupos): TUR1-002.
2. **Casar tabela publicada pelo nome, nunca pela posição** — como o `casar_rs` do `pol-1`, mas devolvendo None quando
   nada casa, sem gravar apelido em `nomes_fonte`. `coleta/pol-1/importar.py` (`casar_rs`, `melhor_rs`),
   `coleta/cyp-1/importar.py`, `coleta/tch-1/importar.py`. Resolve: POL1-002, CYP1-001, CYP1-002, CYP1-003, TCH1-001.
   Fazer antes das 2ªs divisões também.
3. **Data com ano "0000" do ogol** — `coleta/comum-europa/ogol.py` (data tirada do link) e uma trava no `pacote.py` /
   `testar_carga.py` contra ano 0000. Resolve: SCO1-001.
4. **Punição tirada só da RSSSF** — aceitar só com a Wikipédia junto (ou numa lista PUNICOES com a fonte); diferença de
   pontos da tabela não é punição sem prova. Resolve: SCO1-003, GDR1-002 (e GRE1-004 é parecido).
5. **Datas do ogol dos anos 1960-2000** — conferir com outra fonte (RSSSF, transfermarkt, 90minut) nas ligas que usam o
   ogol como base. Mostra: CZE1-002, POL1-003, SCO1-002, BEL1-004.
6. **Correção pelo football-data pode inverter o mando** — conferir o mando com uma 3ª fonte. Mostra: TUR1-004.

## ERRADO NO AR (altos já visíveis no site)

- CL4-023 (`aut-1`): 1960/61 a 1963/64, "SVS Linz" com 54 jogos por temporada (jogos do LASK).
- RC4-004 (`ita-1`): vices de 1901 (Genoa), 1902 (Milan), 1921/22 CCI (Fortitudo) e 1923/24 (Savoia).
- POL1-001 (`pol-1`): 1952, ordem do 3º ao 12º (Wisła 3º no Pódio).
- TUR1-001 (`tur-1`): 1946 Millî Küme com a tabela do grupo de Istambul (Vefa e Galatasaray com 0 jogos).
- GRE1-002 (`gre-1`): 1932/33, vice certo Aris (AEK 1-2 Aris; Olympiacos x AEK 2-0 awd).
- SCO1-004 (`sco-1`): Rangers 2011/12 marcado "rebaixado" (a faixa aparece na Corrida).
- BEL1-001 (`bel-1`): Lommel 2001/02 e Mouscron 2008/09 marcados "rebaixado".

Esperam decisão (o site mostra a versão atual): GRE1-001 (D-EUB-1, vices de 2007/08 a 2016/17), NED1-001 (NED-A,
títulos de 1888/89 a 1896/97).
Só no banco (a tela não mostra "rebaixado"): AUT1-001, AUT1-002, NOR1-002, SUI1-001, CYP1-004, GRE1-003, TUR1-002.

## Turquia (`tur-1`) — 13 ids

### `coleta/tur-1/antigo.py`
- TUR1-001 (alta): 1946, ignorar a tabela do grupo regional; ordem da RSSSF.
- TUR1-003 (média): 1945, ordem da RSSSF (Beykoz 6º).
- TUR1-011 (baixa): grupos em português (1933, 1957/58).
- TUR1-008 (baixa): artilheiros da era antiga (Wikipédia tr).
- PN4-013 (baixa): fases em inglês ("First round", "Qualification play-off"...).

### `coleta/tur-1/importar.py`
- TUR1-002 (alta, só banco): rebaixados de 1962/63 (Vefa, Karagümrük, Yeşildirek, Şekerspor).
- TUR1-004 (média): CORRECOES 1199753 e 1199908 com o mando certo.
- TUR1-005 (média): 2011/12 rodada 15 em 10 e 11/12/2011.
- TUR1-006 (média): 2002/03 Denizlispor x Gaziantepspor em 2003-02-02.
- TUR1-012 (baixa): 1963/64, observação do Karşıyaka rebaixado pelo tribunal.
- TUR1-007 (baixa): 2011/12 Trabzonspor 4-1: conferir na súmula.
- TUR1-009 (baixa): Hakan Şükür 1998/99, 19 gols depois de conferir.

### `coleta/comum-europa/documentar.py`
- TUR1-013 (baixa): contar só títulos oficiais; observação da competição.

## Grécia (`gre-1`) — 7 ids

### `coleta/gre-1/antigo.py`
- GRE1-002 (alta): 1932/33 pela Wikipédia grega; vice Aris.
- GRE1-007 (média): 1957/58, ordem do 9º ao 11º.
- GRE1-005 (média): datas de 1945/46 (e conferir a era antiga).

### `coleta/gre-1/importar.py`
- GRE1-003 (alta, só banco, pela D-18): Chalkidona 2004/05 sem queda (fusão).
- GRE1-004 (média): 2019/20, punição de Xanthi e Panionios contada uma vez.
- GRE1-006 (média): 2023/24 Aris x Panserraikos em 2023-10-21.
- GRE1-001 (alta, espera decisão D-EUB-1): 2º-5º de 2007/08 a 2016/17 pelo play-off europeu.

## Chipre (`cyp-1`) — 6 ids (mais o CL4-014)

### `coleta/cyp-1/importar.py`
- CYP1-004 (alta, só banco, pela D-18): tirar a queda de 12 clubes que saíram ou se fundiram.
- CYP1-001 (média): 1959/60 casado pelo nome (AEL 4º, Orfeas 9º).
- CYP1-002 (média): 1938/39 (Pezoporikos 4º).
- CYP1-003 (baixa): nomes de fonte trocados (sai com o CYP1-001).
- CYP1-005 (baixa): artilheiros de 2020/21, 2022/23 e 2023/24 (`cyptops.html`).

### `coleta/comum-europa/clubes_cyp.py`
- CL4-024 (média): 1978/79, APOEL x Apollon (não Apollon x Apollon).
- CL4-014 (média): "Omonia" vira "Omonia Nicosia" (o nome que já existia pelo `gre-1`).

## Polônia (`pol-1`) — 6 ids

### `coleta/pol-1/importar.py`
- POL1-001 (alta): 1952, mesma posição de grupo: primeiro o grupo do campeão.
- POL1-002 (média): 1993/94 pela I liga da polhist; tirar os 20 apelidos falsos (item 2 de "ANTES").
- POL1-007 (baixa): 3º dividido em 1922 e 1923.
- POL1-006 (baixa): 4 artilheiros, 3ª fonte (90minut).

### `coleta/pol-1/baixar.py` e `importar.py` (90minut)
- POL1-003 (média): datas de 1962/63 a 2005/06 (conferir uma temporada antes).
- POL1-004 (baixa): data, hora, público e autores de 1927 a 1962.

## Áustria (`aut-1`) — 9 ids

### `coleta/aut-1/importar.py`
- CL4-023 (alta): ler os códigos da matriz pela lista de nomes; 1960/61-1963/64.
- AUT1-001 (alta, só banco): `clubes_de` (item 1 de "ANTES").
- AUT1-004 (média): datas de 1995/96 (transfermarkt); 1926/27 e 1943/44 a conferir.
- AUT1-005 (baixa): artilheiros de 1911/12 a 1919/20 (Wikipédia de).
- AUT1-006 (baixa): texto do formato 1985/86-1987/88 e "pontos divididos ao meio".
- AUT1-002 (alta, só banco, espera decisão AUT1-007a): Innsbruck; Mattersburg 2019/20 pela D-18.

### `coleta/comum-europa/clubes_aut.py`
- AUT1-003 (média): Wiener Neustädter SC (1950/51-1966/67) x SC Wiener Neustadt (2009-2015).
- CL4-037 (baixa): tirar os nomes da RSSSF trocados entre LASK e Red Bull Salzburg (2019/20).
- AUT1-007 (baixa, espera decisão AUT1-007a/b/c): Innsbruck, Salzburg e Admira.

## Suíça (`sui-1`) — 8 ids

### `coleta/sui-1/importar.py` e `rsssf_sui.py`
- SUI1-001 (alta, só banco, pela D-18): `clubes_de` (item 1); 2001/02 Lugano, Sion e Lausanne com observação.
- SUI1-002 (média): ano dos jogos de julho (1925/26, 1931/32, 1932/33); replays de 1906/07; W.O. de 1918/19.
- SUI1-008 (baixa): 2011/12, linha do Xamax parcial (números vazios).
- SUI1-003 (baixa): CORRIGE_OGOL com as datas dos adiados (2004/05, 2014/15).
- SUI1-004 (baixa): rodadas duplicadas de 1952/53 a 1958/59, só com RSSSF ou jornal.
- SUI1-005 (baixa): 2º lugar dividido em 1902/03 e 1904/05 (observação).
- SUI1-006 (baixa): artilheiros de 15 temporadas, 3ª fonte antes.

### `coleta/comum-europa/clubes_sui.py`
- SUI1-007 (baixa, espera decisão SUI1-007): FC Neuchâtel (1898-1905) separado do Xamax.

## Noruega (`nor-1`) — 6 ids

### `coleta/nor-1/importar.py`
- NOR1-002 (alta, só banco): `clubes_de` (item 1); Molde 1980, HamKam 1983 e outros.
- NOR1-001 (média): DECIDIDOS, Vålerenga x Kongsvinger 1996 awd; tabela oficial.
- NOR1-003 (baixa): 1971, mando trocado nos 2 Hødd x Fredrikstad.
- NOR1-004 (baixa): 7 datas confirmadas por duas fontes; o resto só com 3ª fonte.
- NOR1-005 (baixa): 1973, ordem Raufoss x Mjøndalen pela NFF.
- NOR1-006 (baixa): artilheiros de 1982, 2012 e 2014, 3ª fonte.

## Dinamarca (`den-1`) — 5 ids

### `coleta/den-1/importar.py` e `baixar.py`
- DEN1-001 (média): DECIDIDOS 1951/52 e 1965 (awd, gols vazios, números oficiais).
- DEN1-002 (média): artilheiros de KB, B 1903, B 93, Frem e AB casados pelo nome sem a cidade (no ar na Artilharia).
- DEN1-003 (baixa): artilheiros de 11 temporadas (Wikipédia da).
- DEN1-004 (baixa): datas de 1945/46 a 1990 (haslund.info, ~46 páginas).

### `coleta/comum-europa/clubes_den.py`
- DEN1-006 (baixa, espera decisão DEN1-006): clubes de base e "overbygninger".

## Escócia (`sco-1`) — 6 ids

### `coleta/sco-1/importar.py` e `coleta/comum-europa/ogol.py`
- SCO1-004 (alta): NAO_REBAIXADOS[(2011, "Rangers")].
- SCO1-001 (média): 674 datas com ano "0000" (item 3 de "ANTES"; fitbastats).
- SCO1-002 (média): ~20 datas do ogol em `data/coleta/sco-1/correcoes/`.
- SCO1-003 (média): tirar as punições só da RSSSF (Celtic 1920/21, Dunfermline 1997/98).
- SCO1-007 (baixa): 3 placares em dúvida, só anotar em EXPLICACOES.
- SCO1-005 (média, espera decisão SCO-A): rebaixados de 1938/39.

## Bélgica (`bel-1`) — 5 ids

### `coleta/bel-1/importar.py`
- BEL1-001 (alta): EXCLUIDOS contam como presentes (item 1).
- BEL1-002 (média): tabela sem os jogos da fase "Desempate" (2008/09, 1899/00, 1901/02, 1902/03).
- BEL1-004 (média): 5 datas (football-data + transfermarkt contra o ogol).
- BEL1-005 (baixa): artilheiros de 1976/77, 2014/15 e antes de 1945/46; 6 números; 4 grafias.

### `coleta/comum-europa/documentar.py`
- BEL1-006 (baixa): seção de punições sem o ajuste dos play-offs.

## Holanda (`ned-1`) — 5 ids

### `coleta/ned-1/importar.py` e `antigo.py`
- NED1-003 (média): datas de PSV x Telstar 1969/70 (trocadas) e Twente x PEC Zwolle 1979/80.
- NED1-006 (baixa): 1957/58, Elinkwijk 16º e GVAV 17º; texto de EXPLICACOES[1957].
- NED1-005 (baixa): nome completo dos artilheiros; "ĳ" vira "ij".
- NED1-001 (alta, espera decisão NED-A): títulos de 1888/89 a 1896/97.

### `coleta/comum-europa/documentar.py`
- NED1-004 (baixa): datas de 1 dia como limite de fonte (LIMITES).

## Alemanha Oriental (`gdr-1`) — 10 ids

### `coleta/gdr-1/rsssf_gdr.py` e `importar.py`
- GDR1-002 (média): pontos de Aue 1967/68, BFC Dynamo 1990/91 e Wismut Gera 1966/67 (ajuste 0; no ar).
- GDR1-001 (média): regex DATA e zerar a data a cada "ROUND N" (~375 jogos).
- GDR1-003 (média): 5 jogos de desempate em fase "Desempate...".
- GDR1-007 (baixa): 2 jogos awd (1949/50, 1953/54); SG Friedrichstadt sem queda.
- GDR1-008 (baixa): Weißenfels artilheiro de 1951/52.
- CL4-036 (baixa): guardar os calendários do ogol (escudos).

### `coleta/comum-europa/clubes_ger.py` e `clubes_gdr.py`
- GDR1-004 (média, espera decisão D-EUC-02): SG Planitz num cadastro só.
- GDR1-005 (baixa, espera decisão D-EUC-03): pré-guerra x sucessores (Dessau).
- GDR1-006 (baixa, espera decisão D-EUC-01): mudanças de cidade por ordem do regime.
- GDR1-009 (baixa, espera decisão D-EUC-04): Chemie Leipzig e SC Lokomotive.

## Tchéquia (`cze-1`) — 4 ids

### `coleta/cze-1/importar.py` e `rsssf_cze.py`
- CZE1-001 (média): `pontos_vitoria` 2 em 1993/94 (linha ~506; no ar no cartão).
- CZE1-002 (média): datas da RSSSF de 1993/94 a 2008/09.
- CZE1-003 (baixa): 4 jogos awd (DECIDIDOS).
- CZE1-004 (baixa): 2 artilheiros, conferir na súmula.

## Tchecoslováquia (`tch-1`) — 2 ids (mais o CL4-015)

### `coleta/tch-1/importar.py`
- TCH1-001 (média): 1961/62, Sparta 2-0 Žilina como "Desempate do rebaixamento"; casar pelos números.
- TCH1-002 (baixa): artilheiros pela Wikipédia cs (uma página).

### `coleta/comum-europa/clubes_tch.py`
- CL4-015 (média): "DFC Prag" vira "DFC Praga" (um cadastro com o `ger-1`).

## Italiano (`ita-1`) — 5 ids

### `coleta/ita-1/antigo.py` e `wiki_antigo.py` (era 1898-1929)
- RC4-004 (alta): vice = 2º do albo d'oro (`montar()`).
- RC4-005 (média): mando trocado no jogo de volta (~2.400 jogos).
- RC4-006 (média): 1912/13, 6 jogos contados duas vezes.
- RC4-007 (baixa): 713 jogos sem data (`calendario()`).
- RC4-008 (baixa): fases em italiano.

## Francês (`fra-1`) — 5 ids

### `coleta/fra-1/importar.py`
- RC4-017 (baixa): 1992/93, observação sem "1 ponto a menos" (caso VA-OM).
- FR-009 (média): os 99 jogos de 1-2 dias; a coleta fechou como limite de fonte: só com jornal.
- FR-017 (baixa): 4 placares em dúvida anotados; falta o jornal (Gallica).

### `coleta/comum-europa/clubes_fra.py`
- FR-013 (baixa, pela D-24 b): falta a nota do Lyon OU e do SO Montpellier.
- CL4-017 (média, espera decisão D-CL4-01): FC Nancy (1935) x AS Nancy-Lorraine.

## Português (`por-1`) — 3 ids

### `coleta/por-1/importar.py` e `baixar.py`
- PT-010 (média): faltam 1938/39 Belenenses x Sporting e 1939/40 Académico do Porto.
- PT-019 (baixa): 2001/02 (103 jogos) e 2010/11 (27) sem autor.
- PT-020 (baixa): árbitro pelo transfermarkt ou ogol (0 de 20.978).

## Alemão (`ger-1`) — 2 ids

### `coleta/ger-1/importar.py` e `baixar.py`
- DE-009 (baixa): falta "Ailton" x "Aílton" e o par do Leandro.
- DE-010 (baixa): 18 jogos sem autor (ficha do transfermarkt).

## Várias ligas

### `coleta/comum-europa/nomes_jogadores.py` e `artilheiros()` de por, fra e ger
- RC4-015 (baixa): uma grafia por jogador em todas as fontes (ger, por, fra).
- RC4-016 (baixa): nome usual na lista oficial de artilheiros (Pinga, Matateu, Hulk...).

## Causas comuns

- **Rebaixado = ausente no ano seguinte**: NOR1-002 é o principal; SUI1-001, AUT1-001, BEL1-001, CYP1-004, GRE1-003,
  TUR1-002 e AUT1-002 saem da mesma regra; SCO1-004 é um caso de NAO_REBAIXADOS.
- **Tabela casada pela posição**: POL1-002 é o principal; CYP1-001, CYP1-002, CYP1-003, TCH1-001. Parecidos (matriz
  casada errado): CL4-023, CL4-024, CL4-037.
- **Desempate dentro da tabela**: BEL1-002 é o principal; GDR1-003, TCH1-001, NED1-006.
- **Decidido fora de campo sem "awd"**: DEN1-001 é o principal; NOR1-001, CZE1-003, GDR1-007.
- **Punição ou ajuste inventado**: SCO1-003 é o principal; GDR1-002, GRE1-004, AUT1-006, BEL1-006 (texto).
- **Datas do ogol**: SCO1-001 (ano 0000) é o principal; SCO1-002, CZE1-002, POL1-003, BEL1-004, NED1-003, NED1-004,
  NOR1-004, SUI1-003, AUT1-004, TUR1-005, TUR1-006, GRE1-006.
- **Vice/pódio em edição sem campeão** (painel, agente 1): NED1-002 está no plano do banco e painel; principal lá:
  RC4-018.
- **Duplicados**: SUI1-007 continua o CL4-040 (`nao-e-erro`, só tratou o Xamax); CL4-023 foi confirmado de novo pelo EUD
  (não repetir).
- **Nomes de jogadores**: RC4-015 é o principal; RC4-016, DE-009, NED1-005, BEL1-005 (grafias), CYP1-005.
- **Nomes em língua estrangeira**: PN4-013 é o principal; TUR1-011, RC4-008.
- **Identidade de clube** (decisões): AUT1-007 (AUT1-002 depende), D-EUC-01 a 04 (GDR1-004 a 006, 009), D-CL4-01
  (CL4-017), DEN1-006, SUI1-007.

## Fontes novas a usar

Detalhes em `docs/revisao/fontes.md` e em `revisao/rodada4/fontes_EUA.md`, `_EUB.md`, `_EUC.md`, `_EUD.md` e `_CL4.md`.
- transfermarkt (gesamtspielplan): datas e mandos de quase todas as ligas novas.
- fitbastats.com: datas e tabelas da Escócia (resolve o ano "0000").
- 90minut.pl: datas, hora, público e autores da Polônia.
- rsssf.no e haslund.info: Noruega e Dinamarca (datas, decisões de tribunal).
- Wikipédias de, da, no, it, cs, pl, tr, el, nl, fr: listas de campeões, artilheiros, temporadas antigas.
- Wikipédia en: listas de campeões (Holanda, Bélgica, Escócia) e artilheiros da Bélgica.
- RSSSF (páginas já baixadas pelas coletas): datas da Tchéquia 1993-2009, notas de Chipre, desempates da RDA.

Cobre 111 de 111 ids abertos de `coleta-europa` no `achados.csv` (03/12/2026).
