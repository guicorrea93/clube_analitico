# Campeonato Timorense (`tls-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/tls-1/pacote/`, do código `coleta/tls-1/` e do relatório `docs/coleta/tls-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 8, de 2016 a 2026; 0 sem jogos.
- **Jogos:** 371 (371 com placar); **gols:** 1115; **gols com autor:** 52 (5%); **cartões:** 0.
- **Clubes:** 16; **artilheiros:** 4 edições com artilheiro (6 linhas, com empates).
- **Classificação final:** 8 edições; **tabelas publicadas guardadas para conferência:** 68 linhas.
- **No banco:** sim; **último commit do pacote:** 85fa62ac.
- **Observação da competição:** Primeira Divisão da Liga Futebol Amadora (LFA, até 2019) e da Liga Futebol Timor-Leste (LFTL, desde 2020), a liga nacional, desde 2016 (8 edições até 2026; 2020, 2022 e 2024 não houve); a Faze Apuramentu de 2015/16, a Copa FFTL (2020 e 2024), os campeonatos da colônia (1973 e 1974), os nacionais sem campeão conhecido (2001 a 2006) e as copas não entram

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 8. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga nacional atual, a Primeira Divisão da Liga Futebol Amadora, a LFA, que virou Liga Futebol Timor-Leste, a LFTL, em agosto de 2020; de 2016 a 2026, as 8 edições da contagem "Number of Wins (8, since 2015)" da lista de campeões da RSSSF e da Wikipédia): 2016, 2017, 2018, 2019, 2021, 2023, 2025 e 2026. Campeão: a lista da RSSSF (`oosttimchamp.html`); vice: a tabela. Títulos: Karketu Dili 4, Benfica Laulara 2, Boavista Timor-Leste 1, Lalenok United 1.

**Fontes:** RSSSF (`data/coleta/tls-1/rsssf/`, pasta `tableso/`: uma página por temporada, `oosttim2016.html` a `oosttim2026.html`; a de 2021 é a `oosttim2022.html`, com o título "East Timor 2021"); ogol (competição "liga-timor-leste", id 2734: as 8 temporadas completas; os rótulos 2006, 2010, 2011 e 2020 não são a liga; `data/coleta/tls-1/ogol/` e `data/cache/ogol-tls-1/`); Wikipédia em inglês (o artigo da Primeira Divisão, com a lista de campeões e os artilheiros; os artigos das temporadas, com a tabela e a matriz de resultados: os de 2017, 2018 e 2019 são "<ano> LFA Primeira"; o de 2023 não existe; os artigos dos clubes; `data/coleta/tls-1/wikipedia/`); Wikipédia de e fr (os artigos das temporadas, `wikipedia/outras_linguas/`: a segunda fonte dos artilheiros e a conferência dos 36 jogos de 2023, todos iguais). A ESPN não tem a liga.

**Clubes:** 16, todos novos no banco, com o país TLS (novo: Timor-Leste, AFC). Nome curto, sem o "FC" (motivos no `coleta/tls-1/clubes_tls.py`); "Benfica Laulara", "Académica de Dili", "Boavista Timor-Leste" e "Santa Cruz de Dili" porque "Benfica", "Académica", "Boavista" e "Santa Cruz" já são de clubes de outros países no banco. Identidade pela regra D-29 a, pelas notas da RSSSF e pelos artigos dos clubes: Boavista Timor-Leste = Carsae FC (trocou de nome em 2018); Coração = Atlético Ultramar (Manatuto) = Atlético Ultramar/Coração (trocas de nome em 2023 e 2025); Benfica Laulara (SLB Laulara) não é o Sport Dili e Benfica, da 2ª divisão; Porto Taibesse = "Porto Taibessi" = "Porto Taibesi". Os nomes de cada época vão na observação do clube (`clubes.csv`).

**Regras:** placar oficial; o jogo dado de 2023 (Benfica Laulara x Karketu Dili, 0-5, W.O.) com o placar dado, e os 3 pontos a menos do Benfica Laulara no `ajuste_pontos`; o jogo abandonado e completado noutro dia (2019 e 2026) é um jogo só, com o placar final, a data do início e "suspenso em ... e completado em ..." (D-259); os clubes que desistiram antes de jogar (Boavista em 2021, Lalenok United em 2023) ficam fora da classificação; a hora de 28 jogos de 2026 onde a Wikipédia pt e o transfermarkt dão a mesma (TLS1-007, como a D-251; 2025 sem hora: o transfermarkt não tem a temporada). Correções com prova em `coleta/tls-1/explicacoes.py` (só o texto da página: uma nota partida em duas linhas e uma data com o mês trocado, "[Jan 21]" por "[Jun 21]"); 2025: o mando de um jogo pelo ogol e pela matriz da Wikipédia, que concordam contra a RSSSF (`importar.mando_ogol_wiki`, a regra do phi-1). Classificação: a tabela final da RSSSF, com o campeão em cima; desempate pelo saldo até 2023 e pelo confronto direto em 2025 e 2026 (as notas da RSSSF). Rebaixado: quem a tabela final da RSSSF marca "Relegated", conferido com a temporada seguinte; em 2026 só o AS Marca e o Aitana (a Wikipédia en e a fr não rebaixam o Coração e o Assalam, que a RSSSF dá; a 2027 decide). Pontos por vitória: 3. Artilheiro: só onde duas fontes se conferem (D-75): o da tabela "Top scorers" do artigo da Primeira Divisão na Wikipédia com a RSSSF (2018), a Wikipédia de (2017) ou a soma dos autores da RSSSF (2021); 2016, 2019, 2023, 2025 e 2026 ficam sem (só a Wikipédia en).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 8.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (0): nenhuma.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2010s | 4 | 224 | 100% | 0% | 100% | 25% | 25% | 0% | 0% | 0.0 |
| 2020s | 4 | 147 | 100% | 19% | 100% | 14% | 14% | 0% | 14% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2016 a 2019: 8 clubes
- 2021: 7 clubes
- 2023: 9 clubes
- 2025 a 2026: 10 clubes

**Pontos por vitória:**

- 2016 a 2026: 3

**Nome oficial:**

- 2016 a 2019: Liga Futebol Amadora Primeira Divisão <ano>
- 2021 a 2026: Liga Futebol Timor-Leste Primeira Divisão <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2016 a 2019: pontos corridos em turno e returno, 8 clubes
- 2021: pontos corridos em turno único, 7 clubes
- 2023: pontos corridos em turno único, 9 clubes
- 2025 a 2026: pontos corridos em turno único, 10 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 8 edições

**Observações das edições:**

- 2016: a primeira Primeira Divisaun da Liga Futebol Amadora (LFA), em turno e returno com 8 clubes, de fevereiro a julho de 2016, todos os jogos no Estádio Municipal de Dili; a Faze Apuramentu (dezembro de 2015 a janeiro de 2016: 21 clubes em 4 grupos, os 2 primeiros de cada grupo para a Primeira Divisaun e os outros para a Segunda) fica de fora (é a qualificação, como a repescagem); a RSSSF chama a temporada de "2015/16"; o campeão ficou no saldo e nos gols pró (Benfica Laulara 21 pontos, +4, 22 gols; Karketu Dili 21 pontos, +4, 18 gols); a tabela da Wikipédia dá a Académica de Dili com 18-17 nos gols e o Ponta Leste com 16-18; os jogos da RSSSF, que o ogol dá iguais (56 de 56), somam 17-16 e 17-19, como a tabela da RSSSF; a matriz de resultados da Wikipédia tem só 24 dos 56 placares (os 24 iguais à RSSSF); 31 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe em geral os jogos da rodada no dia do primeiro jogo dela, e a RSSSF dá o dia de cada jogo (fica a da RSSSF); sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a Wikipédia en (artigo da Primeira Divisão, "Top scorers") dá Patrich Wanggai (Karketu Dili) com 10 gols; a Wikipédia de dá o Patrich Wanggai sem o número de gols, e a RSSSF não tem a lista
- 2017: turno e returno com 8 clubes (fevereiro a setembro de 2017); a RSSSF e o ogol dão o Carsae (hoje Boavista Timor-Leste) em casa nos dois jogos contra o Cacusan (1-1 em 04/03 e 3-2 em 01/07), e a matriz da Wikipédia dá o segundo como Cacusan 2-3 Carsae; com o mando da Wikipédia, cada clube teria 7 jogos em casa (com o da RSSSF, o Carsae tem 8 e o Cacusan 6); sem prova, fica a RSSSF (a confirmar; os jogos eram em campo neutro: a Wikipédia de dá Maliana e Baucau); a Wikipédia de concorda com a en (Carsae 1:1 Cacusan em 04/03 e Cacusan 2:3 Carsae em 01/07), e a fr põe o mando ao contrário nos dois jogos (Cacusan 1-1 Carsae e Carsae 3-2 Cacusan) (procurado em 30/12/2026); 8 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe em geral os jogos da rodada no dia do primeiro jogo dela, e a RSSSF dá o dia de cada jogo (fica a da RSSSF)
- 2018: turno e returno com 8 clubes (março a julho de 2018); o Carsae passou a se chamar Boavista FC Timor-Leste; a matriz da Wikipédia troca o mando dos dois jogos entre a Académica de Dili e o Ponta Leste (Académica 1-5 Ponta Leste e Ponta Leste 1-2 Académica); a RSSSF e o ogol dão Académica 2-1 Ponta Leste (07/06) e Ponta Leste 5-1 Académica (26/07), e a tabela da Wikipédia é igual à da RSSSF: o erro é da matriz
- 2019: turno e returno com 8 clubes (abril a setembro de 2019); o Boavista x Lalenok United de 11/08 foi abandonado aos 68' (1-1) e os 22' que faltavam foram jogados em 14/08 (2-1, o placar final); em 15/08/2020 a LFA passou a se chamar Liga Futebol Timor-Leste (LFTL); a matriz da Wikipédia dá Ponta Leste 3-1 Karketu Dili; a RSSSF e o ogol dão 1-2 (10/08), e a tabela da Wikipédia é igual à da RSSSF: o erro é da matriz; 18 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe em geral os jogos da rodada no dia do primeiro jogo dela, e a RSSSF dá o dia de cada jogo (fica a da RSSSF); sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a Wikipédia en (artigo da Primeira Divisão, "Top scorers") dá Daniel Adade (Assalam) com 12 gols; a Wikipédia de e a fr não dão o artilheiro, e a RSSSF não tem a lista
- 2021: turno único com 7 clubes (novembro e dezembro de 2021), todos os jogos no Estádio Municipal de Dili; o Boavista Timor-Leste desistiu antes do começo (RSSSF: "withdrew"), e o clube de cada rodada sem jogo folgou; 2020 não teve liga (a Copa FFTL, uma copa, no lugar); Boavista Timor-Leste desistiu antes de jogar (RSSSF: "withdrew"): fora da classificação
- 2023: turno único com 9 clubes (fevereiro a abril de 2023); o Lalenok United desistiu antes do começo (RSSSF: "withdrew"); o Benfica Laulara não foi ao jogo da última rodada contra o Karketu Dili (dado 0-5), perdeu 3 pontos e foi rebaixado como punição a mais, mas o rebaixamento foi revogado depois (o ogol também dá o 0-5); 2022 não teve liga; o artigo da temporada na Wikipédia en não existe; o da Wikipédia de ("Liga Futebol Amadora Primeira Divisão 2023") dá os 36 jogos com a data e o placar iguais aos do pacote (o Benfica Laulara x Karketu Dili em nota: o não comparecimento), conferido em 30/12/2026; Benfica Laulara: -3 pontos (3 pontos a menos por não ir ao jogo da 9ª rodada contra o Karketu Dili (dado 0-5; RSSSF: "Benfica had 3 points deducted for their no show in round 9"); o rebaixamento, punição a mais, foi revogado depois); Lalenok United desistiu antes de jogar (RSSSF: "withdrew"): fora da classificação; sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a Wikipédia en (artigo da Primeira Divisão, "Top scorers") dá Edit Savio (Emmanuel) com 7 gols; a Wikipédia de não dá o artilheiro, e a RSSSF não tem a lista
- 2025: turno único com 10 clubes (maio a agosto de 2025); o desempate dos clubes com os mesmos pontos é o confronto direto (RSSSF: os números entre colchetes da tabela); a Atlético Ultramar/Coração passou a se chamar Coração FC; 2024 não teve liga (a Copa FFTL no lugar); a matriz da Wikipédia dá AS Marca 1-2 Porto Taibesse (o mando ao contrário); a RSSSF e o ogol dão Porto Taibesse 2-1 AS Marca (06/07); o ogol dá o mando ao contrário em dois jogos (Ponta Leste 0-2 Académica de Dili, 14/06, e Benfica Laulara 0-1 Assalam, 15/06), e a RSSSF e a matriz da Wikipédia concordam: fica a RSSSF; a matriz não tem o Porto Taibesse 2-1 Ponta Leste (12/07); 1 jogo(s) com o mando do ogol e da Wikipédia, que concordam contra a RSSSF: 2025-06-28 DIT 1-2 Ponta Leste; sem a hora: a Wikipédia pt dá a hora dos jogos, mas o transfermarkt não tem a temporada, e a hora de uma fonte só não entra (como a D-251; TLS1-007); sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a Wikipédia en (artigo da Primeira Divisão, "Top scorers") dá José Santos (DIT) com 7 gols; a Wikipédia de e a fr não dão o artilheiro, e a RSSSF não tem a lista
- 2026: turno único com 10 clubes (maio a julho de 2026); o Aitana x Porto Taibesse de 23/05 foi interrompido no intervalo pela chuva (0-0) e o 2º tempo foi jogado em 24/05 (0-0, o placar final); o Porto Taibesse e o Coração empataram nos pontos (10) e no confronto direto (2-2; RSSSF: "[2-2]"), e o Porto Taibesse ficou à frente pelo saldo; 1 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe em geral os jogos da rodada no dia do primeiro jogo dela, e a RSSSF dá o dia de cada jogo (fica a da RSSSF); a hora de 28 jogos (na hora de Timor-Leste, UTC+9) onde a Wikipédia pt e o transfermarkt dão a mesma (como a D-251); sem hora nos outros 17 (as duas divergem ou falta uma; TLS1-007)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Karketu Dili: 4
- Benfica Laulara: 2
- Boavista Timor-Leste: 1
- Lalenok United: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2016 | Benfica Laulara | Karketu Dili |
| 2017 | Karketu Dili | Ponta Leste |
| 2018 | Boavista Timor-Leste | Karketu Dili |
| 2019 | Lalenok United | Boavista Timor-Leste |
| 2021 | Karketu Dili | Lalenok United |
| 2023 | Karketu Dili | Emmanuel |
| 2025 | Karketu Dili | Emmanuel |
| 2026 | Benfica Laulara | Santa Cruz de Dili |

**Rebaixados marcados na classificação:** 14 em 8 edições (só onde a tabela publicada marca a queda); quem mais caiu: DIT (3), Aitana (3), Académica de Dili (2), Zebra Baucau (1), Porto Taibesse (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2023: Benfica Laulara -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tls-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **2023 · 1:** «Benfica Laulara     awd Karketu             [awarded 0-5, Benfica dns; Benfica
[Apr 23]                                     had 3 points deducted]» → «Benfica Laulara     awd Karketu             [awarded 0-5, Benfica dns; Benfica had 3 points deducted]
[Apr 23]»: a nota do Benfica Laulara x Karketu Dili (dado 0-5) continua na linha da data seguinte, "[Apr 23]"
- **2026 · 1:** «[Jan 21]
DIT                 1-2 Emmanuel» → «[Jun 21]
DIT                 1-2 Emmanuel»: a data da 3ª rodada vem como "[Jan 21]" entre "[Jun 20]" e "[Jun 27]"; a temporada foi de maio a julho de 2026, e o ogol dá o DIT x Emmanuel (1-2) em 21/06/2026

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 5)

- **2016:** a tabela da Wikipédia dá a Académica de Dili com 18-17 nos gols e o Ponta Leste com 16-18; os jogos da RSSSF, que o ogol dá iguais (56 de 56), somam 17-16 e 17-19, como a tabela da RSSSF; a matriz de resultados da Wikipédia tem só 24 dos 56 placares (os 24 iguais à RSSSF)
- **2018:** a matriz da Wikipédia troca o mando dos dois jogos entre a Académica de Dili e o Ponta Leste (Académica 1-5 Ponta Leste e Ponta Leste 1-2 Académica); a RSSSF e o ogol dão Académica 2-1 Ponta Leste (07/06) e Ponta Leste 5-1 Académica (26/07), e a tabela da Wikipédia é igual à da RSSSF: o erro é da matriz
- **2017:** a RSSSF e o ogol dão o Carsae (hoje Boavista Timor-Leste) em casa nos dois jogos contra o Cacusan (1-1 em 04/03 e 3-2 em 01/07), e a matriz da Wikipédia dá o segundo como Cacusan 2-3 Carsae; com o mando da Wikipédia, cada clube teria 7 jogos em casa (com o da RSSSF, o Carsae tem 8 e o Cacusan 6); sem prova, fica a RSSSF (a confirmar; os jogos eram em campo neutro: a Wikipédia de dá Maliana e Baucau); a Wikipédia de concorda com a en (Carsae 1:1 Cacusan em 04/03 e Cacusan 2:3 Carsae em 01/07), e a fr põe o mando ao contrário nos dois jogos (Cacusan 1-1 Carsae e Carsae 3-2 Cacusan) (procurado em 30/12/2026)
- **2019:** a matriz da Wikipédia dá Ponta Leste 3-1 Karketu Dili; a RSSSF e o ogol dão 1-2 (10/08), e a tabela da Wikipédia é igual à da RSSSF: o erro é da matriz
- **2025:** a matriz da Wikipédia dá AS Marca 1-2 Porto Taibesse (o mando ao contrário); a RSSSF e o ogol dão Porto Taibesse 2-1 AS Marca (06/07); o ogol dá o mando ao contrário em dois jogos (Ponta Leste 0-2 Académica de Dili, 14/06, e Benfica Laulara 0-1 Assalam, 15/06), e a RSSSF e a matriz da Wikipédia concordam: fica a RSSSF; a matriz não tem o Porto Taibesse 2-1 Ponta Leste (12/07)

### Identidade dos clubes

Regras em `coleta/tls-1/clubes_tls.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Primeira Divisão de Timor-Leste (tls-1): cada grafia de cada fonte (RSSSF, ogol, Wikipédia,
lista de campeões) aponta para um clube.

Nome de exibição: o nome curto que o clube usa hoje (ou o último que usou na liga), sem o "FC"/"CF"/"AS" e sem
patrocinador ("Karketu Dili FC" -> Karketu Dili; "Atlético Ultramar/Coração FC" -> Coração). Exceções, com o motivo:
- Benfica Laulara: o nome oficial é "Associação Desportiva e Sport Laulara e Benfica"; "Benfica" já é de clubes de
  Portugal, de Angola, da Jamaica e de São Cristóvão no banco. Fica o nome curto da RSSSF e da Wikipédia ("Benfica
  Laulara"), que já leva o lugar (Laulara, município de Aileu) e separa do Sport Dili e Benfica ("Benfica Dili", da 2ª
  divisão, que nunca jogou a 1ª);
- Académica de Dili: "Académica" já é o de Coimbra (Portugal) no banco; leva a cidade, como "Académica do Lobito";
- Boavista Timor-Leste: "Boavista" já é o do Porto (Portugal) no banco; fica o nome do clube ("Boavista Futebol Clube
  Timor Leste", "Boavista Timor" na RSSSF);
- Santa Cruz de Dili: "Santa Cruz" já é o de Recife no banco (e há dezenas de outros); leva a cidade, como o título do
  artigo da Wikipédia ("Santa Cruz Futebol Clube Dili") e a RSSSF ("Santa Cruz FC (Dili)");
- Zebra Baucau: o nome que a Wikipédia ("Clube Futebol Zebra Baucau, also known as Zebra Baucau") e o ogol usam;
- AS Marca: "Marca" sozinho é ambíguo; fica o nome da Wikipédia de 2026 ("AS Marca").

Identidade (regra D-29 a: (1) troca de nome na mesma cidade = mesmo clube; (2) compra ou transferência da vaga e
refundação = outro clube; (3) a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas da RSSSF, pelos artigos dos clubes na Wikipédia em inglês (data/coleta/tls-1/wikipedia/clubes/, consulta de
23/12/2026) e casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia pelos números:
- Boavista Timor-Leste = Carsae FC (2016 e 2017): a RSSSF de 2018 ("[*] Carsae FC were renamed Boavista FC
  Timor-Leste") e o artigo ("In 2018, the club changed it name to Boavista Futebol Clube Timor Leste"; o artigo "Carsae
  FC" redireciona para o do Boavista). O ogol já chama o clube de "Boavista Timor Leste" em 2016 (o nome atual dele) e
  de "Carsae FC" em 2017 e 2018. A Wikipédia põe o "Boavista TL" em 3º em 2017, o lugar do Carsae na RSSSF. Regra 1. O
  clube desistiu antes da temporada de 2021 (RSSSF: "withdrew") e não voltou;
- Coração = Atlético Ultramar (Manatuto, 2018, 2019) = Atlético Ultramar/Coração (2023): a RSSSF ("Atlético Ultramar
  were renamed Atlético Ultramar/Coração FC", 2023; "Atlético Ultramar/Coração FC were renamed Coração FC", 2025) e o
  artigo ("Coração Football Club, formerly known as Atlético Ultramar ... based in Manatuto"). Regra 1;
- Benfica Laulara = AD Sport Laulara e Benfica = SLB Laulara; o Sport Dili e Benfica ("Benfica Dili") é outro clube
  (artigos separados; os dois jogaram a Faze Apuramentu de 2015/16, em grupos diferentes, o A e o D); nas fontes da 1ª divisão, "Benfica" sozinho é sempre o de Laulara (2019: a matriz da Wikipédia; 2023: a nota da
  RSSSF sobre o W.O.);
- Porto Taibesse = "Porto Taibessi" = "Porto Taibesi" (grafias da Wikipédia; o artigo "FC Porto Taibesi" é o mesmo do
  "FC Porto Taibesse");
- Académica de Dili = CF Académica = AS Académica ("Académica e Sporting de Timor", o nome completo do artigo); o
  Sporting Clube de Timor, da 2ª divisão, é outro clube (artigo próprio, fundado em 1938);
- DIT = Dili Institute of Technology FC (RSSSF: "[*] DIT = Dili Institute of Technology");
- Assalam = Assalam FC (Nafatin) = Assalam Sport Club (o artigo: "based in Dili");
- Lalenok United = Lalenok United FC (Dili): desistiu antes da temporada de 2023 (RSSSF: "withdrew") e voltou depois à
  2ª divisão (fora do escopo).

País: todos TLS (o país é novo no banco: Timor-Leste, AFC).
```

## 8. O que não deu para coletar

- **Fora do pacote:** também os nacionais sem campeão conhecido (2001, 2004 e a Superliga de 2005/06), a Taça Digicel (2010 e 2011, seleções distritais), a 2ª e a 3ª divisão, as copas (Taça 12 de Novembro, Supertaça, Taça da Liga) e a temporada seguinte.
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tls-1.md`):

- TLS1-001 (baixa) F documentação — todas: o pacote do ada501ca2 tem 14 rebaixados (2016 a 2026) e 4 artilheiros; o commit não regerou a ficha (as outras 5 ligas do lote regeraram) | SUGESTÃO: rodar python coleta/comum-asia/documentar.py para a tls-1 e pôr a fich
- TLS1-002 (baixa) D artilheiros — 2026: Rafa FM (imprensa de Timor, 23/07/2026): "Italo Soares Pimental sai hanesan mellór markador ho golu ualu" (8 gols), com os 8 gols jogo a jogo (1 Porto Taibesse, 2 DIT, 2 Karketu, 1 Emmanuel, 1 Coração, 1 Aitana); a Wikip
- TLS1-003 (baixa) D artilheiros e grafias — 2021: a Wikipédia en (Top scorers de 2021) dá três com 5 gols: Daniel Adade, Hasan Costa e Francyatma Kefi; com o "Husen Costa" (mesmo clube, mesma temporada, uma letra) o Hasan Costa soma 5, e a soma dos autores da RSSSF (52 
- TLS1-007 (baixa) C hora (fonte nova) — 2025; 2026: a Wikipédia pt dá a hora dos 90 jogos de 2025 e 2026 (ex.: 21/05/2026 Karketu Dili 4-2 Marca, 17:00), com o link do relatório da LFTL no Facebook em cada jogo; o transfermarkt TLE1 também mostra a hora em 2026 | SUGESTÃO

## 10. Arquivos e comandos

Código em `coleta/tls-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga de Timor-Leste ("liga-timor-leste", id 2734) para data/coleta/tls-1/ogol/. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga de Timor-Leste para data/coleta/tls-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/tls-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da Primeira Divisão de Timor-Leste pela lista da RSSSF |
| `clubes_tls.py` | Identidade dos clubes da Primeira Divisão de Timor-Leste (tls-1): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, |
| `explicacoes.py` | Correções e casos especiais da Primeira Divisão de Timor-Leste (tls-1), com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da Primeira Divisão de Timor-Leste, já com o nome de exibição dos clubes |
| `importar.py` | Monta o pacote da Primeira Divisão de Timor-Leste (tls-1) em data/coleta/tls-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da Primeira Divisão de Timor-Leste (data/coleta/tls-1/rsssf/, pasta tableso/ da RSSSF). |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/tls-1.md) a partir do pacote e de data/coleta/tls-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela, matriz de resultados e artilheiros da Primeira Divisão de Timor-Leste na Wikipédia em inglês |

- Fontes baixadas: `data/coleta/tls-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-tls-1/`.
- Pacote: `data/coleta/tls-1/pacote/`; relatório: `docs/coleta/tls-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tls-1/baixar_ogol.py
python coleta/tls-1/baixar_rsssf.py
python coleta/tls-1/baixar_wikipedia.py
python coleta/tls-1/importar.py
python coleta/tls-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py tls-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

