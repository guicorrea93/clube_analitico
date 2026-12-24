# Copa de Tonga (`tga-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/tga-copa/pacote/`, do código `coleta/tga-copa/` e do relatório `docs/coleta/tga-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 18, de 1981 a 2024/25; 8 sem jogos.
- **Jogos:** 55 (47 com placar); **gols:** 292; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 32; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 17 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** ainda não; **último commit do pacote:** f6744817.
- **Observação da competição:** As copas de clubes da federação de Tonga (clubes de Tongatapu), pela lista de copas da RSSSF: Tonga Chronicle Cup (anos 1980), Coca-Cola Trophy (1994), Knock-Out Competition (2002), TFA Cup (2003, 2009) e Challenge Cup (2011, 2020, 2024/25). Quase só campeões e finais.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Copa de Tonga (tga-copa): a série de copas de clubes da federação de Tonga, pela lista de copas da RSSSF (tongacuphist,
a "Tonga Cup" da Wikipédia): Tonga Chronicle Cup nos anos 1980, Coca-Cola Trophy (1994), Knock-Out Competition (2002),
TFA Cup (2003, 2009) e Challenge Cup (2011, 2020, 2024/25); só clubes de Tongatapu, como a liga. Grava o pacote em
data/coleta/tga-copa/pacote/ e o relatório em docs/coleta/tga-copa.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: as 15 edições com campeão na lista; 1989
(Navutoka) e 1999 (Lotoha'apai 3-1 Navutoka) pelas páginas do ano, que a lista dá como "not known"; 2009 sem campeão
(D-31), com a 1ª fase; 1998: a final que a lista escolhe (Veitongo 5-2 Halapili; a "Inter-club Knockout Championship" do
Lotoha'apai fica na observação); 2025: a final pela federação (tongafootball.to) e pela Sofascore. Fase 4: a Friendly
Islands Biscuit Cup (1971-1972). Fora: torneios entre distritos (BP Cup, Independence Trophy) e entre colégios, femininos,
de pré-temporada e de um dia (King's Birthday Trophy, Patron's Cup). Clubes: os da tga-1 (coleta/tga-1/clubes_tga.py).

Fontes: RSSSF (tongacuphist; tonga85, 88, 89, 94, 98, 99, 02, 09, 2011, 2020), federação (2025) e Wikipédia ("Tonga Cup",
cópia da lista da RSSSF). Classificação calculada nas edições com mais de uma fase.

Uso: python coleta/tga-copa/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (18): 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1994, 1998, 1999, 2002, 2003, 2009, 2011, 2020, 2024/25.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 9 | 2 | 50% | 0% | 0% | 0% | 0% | 0% | — | 0.0 |
| 1990s | 3 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 3 | 4 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1 | 10 | 80% | 0% | 70% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 2 | 36 | 100% | 0% | 56% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1981 a 2009: sem a informação (só o campeão ou só a final)
- 2011: 14 clubes
- 2020: 22 clubes
- 2024/25: sem a informação (só o campeão ou só a final)

**Pontos por vitória:**

- 1981 a 2009: não se aplica (mata-mata ou sem tabela)
- 2011 a 2020: 3
- 2024/25: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 1981 a 1989: Tonga Chronicle Cup <ano>
- 1994: Coca-Cola Trophy <ano>
- 1998 a 1999: Cup <ano>
- 2002: Knock-Out Competition <ano>
- 2003 a 2009: TFA Cup <ano>
- 2011 a 2024/25: Challenge Cup <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1981 a 1984: só o campeão
- 1985: só a final
- 1986 a 1987: só o campeão
- 1988: só a final
- 1989: só o campeão
- 1994 a 2002: só a final
- 2003: só o campeão
- 2009: jogos incompletos: mata-mata, a partir de: 1ª fase
- 2011 a 2020: jogos incompletos: grupos e mata-mata, a partir de: fase de grupos
- 2024/25: só a final

**Fases e grupos de cada edição com mais de uma fase:**

- 2011: Fase de grupos (grupos, 4 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020: Fase de grupos (grupos, 2 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 9 edições
- só o campeão: 8 edições

**Observações das edições:**

- 1981: só o campeão (lista da RSSSF)
- 1982: só o campeão (lista da RSSSF)
- 1983: só o campeão (lista da RSSSF)
- 1984: só o campeão (lista da RSSSF; a página do ano a chama de "main (or only) knockout cup for clubs")
- 1985: a RSSSF tem só a final, sem placar
- 1986: só o campeão (lista da RSSSF)
- 1987: só o campeão (lista da RSSSF)
- 1988: final 3-3; taça dada ao Ngele'ia (o Navutoka não quis jogar a prorrogação)
- 1989: a página do ano da RSSSF dá o Navutoka como campeão; a lista de copas diz "not known"
- 1994: a Coca-Cola Trophy ("Tonga's most prestigious competition")
- 1998: houve duas copas: vale a da lista (Veitongo 5-2 Halapili, que eliminou o Houmakelikao Barbarians e o Ha'atafu XI); a "Inter-club Knockout Championship" foi do Lotoha'apai (2-1 depois da prorrogação com o Kolofo'ou, ou 1-1 e pênaltis)
- 1999: a lista de copas da RSSSF diz "not known"; a página do ano tem a final
- 2002: a RSSSF tem só a final, sem placar
- 2003: só o campeão (lista da RSSSF)
- 2009: sem campeão conhecido (D-31): a RSSSF tem só a 1ª fase
- 2011: torneio de preparação para a liga 2011/12: 4 grupos, quartas (sem os resultados), semifinais e final
- 2020: dois grupos de 11 (a RSSSF tem só a 1ª e a 11ª rodadas com placar; as tabelas dão só o saldo), oitavas, quartas, semifinais e final; as disputas de 5º a 8º e de 3º lugar ficam de fora; a RSSSF põe o Nukuhetulu perdendo nas oitavas (para o Lotoha'apai, nos pênaltis) e jogando as quartas (0-1 com o Navutoka)
- 2024/25: só a final, pela federação; a RSSSF conta o Nukuhetulu como campeão da copa e da liga de 2025

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Ngele'ia: 9
- Veitongo: 3
- Navutoka: 2
- Lotoha'apai United: 1
- Marist (Tonga): 1
- Nukuhetulu: 1
- Sem campeão: 2009

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1981 | Ngele'ia | — |
| 1982 | Ngele'ia | — |
| 1983 | Ngele'ia | — |
| 1984 | Veitongo | — |
| 1985 | Ngele'ia | Houmakelikao |
| 1986 | Ngele'ia | — |
| 1987 | Ngele'ia | — |
| 1988 | Ngele'ia | Navutoka |
| 1989 | Navutoka | — |
| 1994 | Navutoka | Ngele'ia |
| 1998 | Veitongo | Halapili |
| 1999 | Lotoha'apai United | Navutoka |
| 2002 | Ngele'ia | Ma'ufanga |
| 2003 | Ngele'ia | — |
| 2009 | — | — |
| 2011 | Marist (Tonga) | Lotoha'apai United |
| 2020 | Veitongo | Lavengatonga |
| 2024/25 | Nukuhetulu | Lavengatonga |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tga-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/tga-1/clubes_tga.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Tonga (tga-1): todos de Tongatapu (a ilha principal); cada grafia da RSSSF vira um clube, com a
vila (cidade) e a ilha (região).

Decisões aprovadas pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol):
- Lotoha'apai: um clube só, com o nome atual "Lotoha'apai United" (SC Lotoha'apai, Loto Ha'apai FC, Lotoha'apai SC,
  "Loto Ha'apai FC (Veitongo)" na lista de campeões: o clube é da vila de Veitongo, fundado em 1970); separado do Veitongo
  FC (os dois jogam a mesma liga em 2019, 2021-2023); o "Lotoha'apai Dragon" (2003) é outro clube;
- times da mesma vila: Kolofo'ou No.1 = Kolofo'ou e Kolofo'ou No.2 = Kolofo'ou B (o Kolofo'ou United, 1984-85, é outro
  clube); Veitongo A, No.1 e I = Veitongo (o II, 1977/78, seria o Veitongo B); Houmakelikao B e Navutoka B (1990) separados;
  Ha'ateiho No.1, Mu'a No.1, Peau Ma'a No.1 e Langi Leka No.1 (1970/71, Divisão A) = o clube (os No.2 jogavam a
  Divisão B, fora);
- Ngele'ia = "Ngele'ia (Kolofou)" = Ngele'ia FC = Ngele'ia Warlords; Navutoka = "Nautoka" (2002, 2003: erro de
  digitação); 'Ahau = Ahi 'o Ulakai = "Ahi 'o Ulakai (Ahau)" = Ahi-'o-Ulakai; Ha'amoko United = Ha'amoko United Youth
  (2013); Marist = Marist FC = Marist Prems ("Marist FC (Ma'ufanga)" na lista de campeões), separado do Folaha (Kauvai,
  "Folaha Marist Kauvai"); Fasi moe Afi = Fasi & Afi; Kolomotu'a = 'Ikale Kolomotu'a; Halafuoleva = Halafualeva;
  Fahefa = Hihifo Gents (2021);
- homônimos ganham o país entre parênteses: "Marist (Tonga)" (há um Marist nas Ilhas Salomão, sol-1) e "Satellite
  (Tonga)" (1985; há um Satellite FC na Costa do Marfim).

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (8): 1981, 1982, 1983, 1984, 1986, 1987, 1989, 2003.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- A série de copas de clubes de Tonga (Tongatapu) pela lista de copas da RSSSF: Tonga Chronicle Cup (anos 1980), Coca-Cola Trophy (1994), Knock-Out Competition (2002), TFA Cup (2003, 2009) e Challenge Cup (2011, 2020, 2024/25); 1989 e 1999 pelas páginas do ano (a lista diz "not known"); 2009 sem campeão (D-31).
- Quase só campeões e finais; 2020 com a 1ª e a 11ª rodadas dos grupos e o mata-mata. Clubes da tga-1 e 11 que só jogam a copa. A Friendly Islands Biscuit Cup (1971-72) fica para a fase 4.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tga-copa.md`):

- TGAC-001 (media) C oitavas (vencedor nos pênaltis) — 2020: RSSSF tonga2020: "Lotoha'apai drw Nukuhetulu [5-4 pen]", mas depois "Navutoka 1-0 Nukuhetulu" (quartas), "Ha'amoko 1-2 Nukuhetulu" (semifinal de 5º-8º) e "Fifth Place Match: Folaha - Nukuhetulu": três linhas dizem que qu
- TGAC-002 (media) C placar da final (pênaltis?) — 2011: TFA (tongafootball.to/archives-285, "Marist Men and Toa Girls Claims Cup"), pelo trecho que a busca mostra: "Maufanga Club, Marist, proved too good at the penalty shoot out, ending Lotohaapai's winning streak", com o 4-3
- TGAC-003 (baixa) C data (final) — 1988: RSSSF tonga88: "1988 Tonga Chronicle Cup / Final /  6- 8-1988 Ngele'ia 3-3 Navutoka": a data está na linha (dd-mm-aaaa); o leitor só lê "[Mon d]" e o TROCA da linha 20 a tira | SUGESTÃO: data 1988-08-06; fonte: https://w
- TGAC-004 (baixa) C W.O. (texto) — 1985; 2002: RSSSF tonga85 "Ngele'ia bt Houmakelikao" e tonga02 "Final [Oct 26] Ngele'ia bt Ma'ufanga": vitória sem placar conhecido, jogo disputado (o "w/o" de 2009, Ha'amoko United 2 x Longoteme, é W.O. de verdade e está certo) | S
- TGAC-005 (baixa) B classificação (edições só com o campeão) — 1981-1984; 1986; 1987; 1989; 2003: regra que o roteiro dá para a Oceania (D-31): edição só com o campeão = uma linha; a tuv-copa faz assim | SUGESTÃO: uma linha (o campeão) nessas 8 edições; fonte: data/coleta/tuv-copa/pacote/classificacao_final.csv; mexe

## 10. Arquivos e comandos

Código em `coleta/tga-copa/`:

| Arquivo | O que faz |
|---|---|
| `importar.py` | Copa de Tonga (tga-copa): a série de copas de clubes da federação de Tonga, pela lista de copas da RSSSF (tongacuphist, |

- Fontes baixadas: `data/coleta/tga-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/tga-copa/pacote/`; relatório: `docs/coleta/tga-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tga-copa/importar.py
python coleta/tga-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py tga-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

