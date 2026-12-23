# Revisão: Campeonato Tonganês (`tga-1`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo TGA1. Achados com prefixo `TGA1`: 8 no total, sendo 1 médio e 3 baixos abertos
e 4 `nao-e-erro`. Revisei o pacote do commit e955be10 (15/12, "Coleta Oceania: Campeonato Tonganês (tga-1)"). **A tga-1 está no
banco e no site** (publicada em 16/12, antes da revisão): banco e site são iguais ao pacote em edições, 201 jogos, 126 linhas
de classificação e 3 gols com autor. Nada alto.

**Resumo.**
- **Campeões:** os 41 batem com a lista da RSSSF. A Wikipédia de difere só em 1989. A federação (TFA) confirma 2022 (final
  9-1, que a coleta pediu para olhar) e 2025 (Nukuhetulu). A plataforma da TFA confirma a final de 2023.
- **Identidades:** Lotoha'apai e Veitongo são dois clubes, porque jogam a mesma liga em 2018-2023.
- **Liga com pouca fonte:** de 1969/70 a 2013/14 só há a RSSSF (as Wikipédias a copiam), e não há tabela nem jogos para
  conferir fora dela.
- **Pontos abertos:**
  - o título dividido de 1971/72 ficou sem campeão, quando a D-07 manda gravar os co-campeões (pergunta TGA1-D1);
  - a plataforma da TFA tem 35 jogos da fase regular de 2023, que o pacote não tem;
  - nenhum clube tem escudo no site.

## Pacote, banco e site
- Números da ficha conferidos com os CSVs: 43 edições, 201 jogos, 944 gols, 3 com autor, 46 clubes, nenhum rebaixado,
  artilheiro ou cartão.
- Pacote x banco x site (`revisao/TGA1/pacote_banco_site.py`, saída `.txt`): iguais. O `painel/dados/tga-1.js` local é igual ao
  do site. As notas do site são as do pacote, sem o fim "só ... na RSSSF", que o painel corta.
- Varredura adaptada ao pacote (`revisao/TGA1/varredura_pacote.py`; saída `varredura.txt`). Só os avisos esperados:
  - edições só com o campeão, só com a tabela ou com parte dos jogos;
  - "pontos fora de ordem" em 2010/11: é a D-02. O Kolofo'ou ganhou o 3º lugar (2-0 no Longoteme) e o Ha'amoko não passou da
    fase regular.
  Nenhum clube contra ele mesmo, jogo repetido nem clube com 2 jogos no dia.

## A. Edições e títulos
- As 43 edições são as da lista da RSSSF (tongachamp) no escopo de 15/12, mais 1991 (sem campeão, com 10 jogos).
- Campeões (**TGA1-005**, `nao-e-erro`):
  - RSSSF: 41 de 41;
  - Wikipédia de: 40 de 41. Em 1989 ela dá Ngele'ia; a RSSSF e a Wikipédia fr dão Navutoka;
  - Wikipédia fr (até 2022): igual, salvo 1971/72, que dá só ao Veitongo;
  - fontes independentes: a TFA para 2022 e 2025 e a plataforma da TFA para a final de 2023 (Navutoka 1-3 Veitongo, 04/11).
- Vices: 19, quase todos só da RSSSF. Os de 2021-2023 vêm das páginas da RSSSF; o de 2023 também da plataforma.
- **TGA1-001** (médio, decisão TGA1-D1): em 1971/72 o título foi dividido entre Kolofo'ou, Veitongo A e Ngele'ia, e a RSSSF
  conta um título para cada. A D-07 e a coleta Oceania em sam-1 e fij-copa usam co_campeao.
- O que a coleta pediu para olhar:
  - **2022, final 9-1** (**TGA1-006**, `nao-e-erro`): a TFA também dá 9-1, com o gol do Navutoka de Lui Muavesi. A página
    não abriu daqui (DNS); o texto vem do resumo da busca. A data do jogo continua desconhecida;
  - **2025**: a TFA chama de "Senior Men's Division" da Major League e dá o Nukuhetulu campeão (prêmio de 10 mil paʻanga).
    Bate;
  - **1970/71**: as datas de "sábado" que caem numa terça são do jornal. Fica a data da página, como a coleta fez.

## B. Classificação e rebaixados
- Só há tabelas na RSSSF. A soma dos jogos fecha com elas em 2013, 2021 e 2022 (refeito com `revisao/KIR1/soma_tabelas.py tga-1`, saída `revisao/TGA1/soma_tabelas.txt`; 2003 não fecha porque tem parte dos jogos, como diz o formato).
- D-02 conferida nos mata-matas:
  - 2010/11: o 3º lugar sai do jogo do 3º lugar;
  - 2021: o 3º e o 4º sem placar, então valem os pontos (Popua à frente do Lotoha'apai);
  - 2022 e 2023: a "Final Ranking" da RSSSF.
- **TGA1-003** (baixo): em 2022 o Popua, excluído, está em 8º, mas a observação da ordem final diz que ele "fica de fora".
- Rebaixados (**TGA1-008**, `nao-e-erro`): nenhuma página da RSSSF dá "relegated" na 1ª divisão, e nada está marcado.

## C. Jogos e datas
- Não há 2ª fonte para os jogos de 1970 a 2022. O ogol só tem o campeão, e a plataforma da TFA começa em 2021/22. A página
  "TFA Championship 21/22" é de outro formato e o script não a leu.
- **TGA1-002** (baixo): 2023. A plataforma tem a fase regular ("TFA Major League 2023 - Round Robin"): 42 jogos marcados, 35
  com placar. O Navutoka ganha os 9 que tem, como diz a RSSSF ("14 vitórias em 14"). Dá para importar como "jogos
  incompletos".
- Os jogos "bt"/"lt" da RSSSF (semifinais e final de 2021) ficam de fora, como diz o recado. Na tuv-1 e na kir-1 eles viram
  W.O.: ver o parecer no fim.

## D. Artilheiros
- Nenhuma página da RSSSF de Tonga dá artilheiro da liga. Autores só na final de 2010/11 (3 gols), como a página.

## E. Clubes
- 46 clubes. Nenhum colide com clube de outro país (`revisao/KIR1/homonimos.py tga-1`). "Marist (Tonga)" e "Satellite
  (Tonga)" já levam o país.
- Identidades (**TGA1-007**, `nao-e-erro`):
  - Lotoha'apai United e Veitongo são clubes diferentes: os dois estão na mesma liga em 2018, 2019, 2021, 2022 e 2023;
  - Kolofo'ou No.1 = Kolofo'ou: em 1970/71 o No.2 joga a mesma divisão, então o No.1 é o time principal. A RSSSF conta os
    títulos à parte na sua lista;
  - a lista da RSSSF diz "20 Loto Ha'apai" e "15º título em 2008", mas só tem 16 anos com ele. O pacote segue os anos.
- **TGA1-004** (baixo, banco-painel): nenhum dos 46 clubes tem escudo no banco ou no site (print `SCRATCH/RC6/TGA1/podio.png`),
  e falta a bandeira.

## F. Painel
- Prints do site: Pódio (os 41 campeões e as temporadas "1977/78", "10/11" e "13/14" certas) e a Classificação de 2022.
  Nada alto no ar.

## Perguntas ao Guilherme
1. **TGA1-D1** Tonga 1971/72, título dividido entre Kolofo'ou, Veitongo e Ngele'ia: co-campeões, pela D-07, ou sem campeão?
   (rec.: A; TGA1-001)

Detalhes e provas: `SCRATCH/RC6/achados_TGA1.csv`, `SCRATCH/RC6/decisoes_TGA1.md` e `revisao/TGA1/`.

## Fontes
- RSSSF (base): https://www.rsssf.org/tablest/tongachamp.html e tonga<ano> (cópias em `data/coleta/tga-1/rsssf/`).
- TFA (federação):
  - https://www.tongafootball.to/veitongo-football-club-retains-title-in-tfa-major-league-2022 ;
  - https://www.tongafootball.to/polovili-leads-veitongo-to-a-repeat-final-against-navutoka ;
  - https://www.tongafootball.to/clubs-honoured-at-tfa-challenge-cup-prize-giving-as-nukuhetulu-confirmed-for-ofc-champions-league-2026-qualifier.
  Não abriram daqui (DNS); valem pelo resumo da busca.
- Plataforma da TFA (nova):
  - https://www.fijifootball.com.fj/competition-list/tfa-major-league-2023-round-robin-2697594947/ ;
  - https://www.fijifootball.com.fj/competition-list/tfa-major-league-2023-final-match-2700345769/ ;
  - 2022: tfa-major-league-2022-2417353317, só 6 jogos.
  Cache em `data/cache/revisao/TGA1/`.
- Wikipédia: https://de.wikipedia.org/wiki/Tonga_Major_League ; https://fr.wikipedia.org/wiki/Championnat_des_Tonga_de_football.
