# Revisão: Campeonato Cambojano (`cam-1`)

Data: 30/12/2026 (1ª revisão). Revisor: grupo CAM1. Revisei o pacote **do commit 8cc9b2b6f** (26/12, "D-228 pela página:
33 jogos de 2005, 2006 e 2008 sem data; 2011 uma data pelo Soccerway"), lido por `git show` e não do disco. O disco é
igual ao commit. A liga não está no site.

Achados com prefixo `CAM1`: 8 no total.
- 2 altos, 3 baixos abertos e 3 `nao-e-erro`.
- Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 41 campeões e os vices;
  - os placares: o transfermarkt bate em 720 de 721 jogos (2019 a 2025/26);
  - a D-228 (33 jogos);
  - a separação Wat Phnom ≠ Chhlam Samuth, que tem prova.
- **Problemas:**
  - faltam rebaixados em 2011 (Prek Pra Keila e Rithy Sen) e em 2019 (Kampong Cham);
  - falta a nota dos rebaixados que ficaram (2008 e 2015);
  - o nome genérico "Royal Navy".

## A. Edições e títulos
- **Campeões:** os 41 (1982 a 1999, 2000, 2002, 2005 a 2025/26) batem com a lista da Wikipédia en.
  https://en.wikipedia.org/wiki/Cambodian_Premier_League
  - Ficam fora 2001 ("not held"), 2003 e 2004. Para 2004, a en dá o Naga Corp; a RSSSF diz que só houve a CFF Cup.
    Escopo opção A de 23/12; não reabro.
- **Vices:** batem com as finais da RSSSF e dos artigos das temporadas da en. A lista da en erra 3 vices, e o pacote está
  certo nos três (CAM1-007, `nao-e-erro`):
  - 2006: a en dá Nagacorp; a final foi Khemara 5-4 Phnom Penh United;
  - 2015: a en repete o Phnom Penh Crown;
  - 2017: a en dá PKR; a final foi Boeung Ket 1-1 National Defense Ministry, 10-9 nos pênaltis.
- **RCAF = Ministry of Defense (1985, 1986, 1993):** a lista da en liga os três títulos ao National Defense Ministry. Está
  certo.

## B. Classificação, rebaixados e acessos
- **Tabela calculada x tabela da RSSSF** (`revisao/CAM1/fecha_tabela.py`): as diferenças são as esperadas:
  - 2005 a 2008 têm jogos incompletos;
  - de 2020 a 2025/26 as tabelas dos grupos somam a fase regular.
- **Rebaixados.** Conferi com as notas da RSSSF, a en e a lista de quem sai e entra de um ano para o outro.
  - **CAM1-001 (alta):** 2011, faltam Prek Pra Keila e Rithy Sen. A en marca R nos dois, e nenhum dos dois está em 2012.
  - **CAM1-002 (alta):** 2019, falta Kampong Cham. RSSSF: "eventually only Kampong Cham were relegated"; en: status R.
  - A causa é a mesma da idn-1: o `importar.py` (l.552) só lê o "Relegated" da linha da tabela e não lê as notas "NB:".
  - **CAM1-003 (baixa):** Phuchung Neak (2008) e Western Phnom Penh (2015) estão "rebaixado" e jogaram a temporada seguinte
    pela desistência de outro clube. Pela D-269 ficam rebaixados, mas falta a nota.
  - O resto está certo:
    - 2005, 2007, 2009, 2010, 2012, 2013 (o Asia Euro escapou pela ampliação), 2015, 2017, 2018, 2020 e 2021 (os 5 do
      grupo do rebaixamento, "eventually all five clubs were relegated");
    - sem rebaixamento em 2014, 2016, 2023/24, 2024/25 e 2025/26.
- **Ordem (D-263/D-268):** não achei erro. Nos playoffs, o 3º e o 4º saem da disputa do 3º lugar, e os eliminados nas
  semifinais estão pela posição na 1ª fase. Os grupos de 2020 a 2025/26 seguem a fase alcançada.

## C. Jogos e datas
- **Varredura** (`varredura_pacote.py`, `datas.py`):
  - 154 "mesmo mando repetido": três turnos em 2022 e 2023/24, e a fonte em 2008, 2009 e 2011, como a coleta explica;
  - 10 "pontos fora de ordem", todos esperados.

  Não há jogo repetido nem datas fora da temporada.
- **Transfermarkt** (`comparar_tm.py`, KHM1; fonte que a coleta não usou): 721 jogos casados em 2019, 2022, 2023/24, 2024/25
  e 2025/26, com placar e data iguais em 720. O outro é 1 mando trocado em 2022, na fase de três turnos. O TM não tem as
  temporadas de 2018 para trás.
- **D-228:** 33 jogos sem data com "data entre ..." (2005 7, 2006 14, 2008 12), todos sob cabeçalho de intervalo. Os
  outros 15 sem data (2005, 2007) estão sob rodadas sem data na página. Está certo.
- **Antes de 2019:** os placares só foram conferidos pela coleta (ogol, Soccerway, globalsportsarchive). Não achei fonte
  independente que cubra 2005 a 2018.

## D. Autores e artilheiros
- Nenhum artilheiro: nenhuma edição chega a 95% dos gols com autor, e isso está certo.
- **CAM1-005 (baixa):** a en dá o artilheiro das temporadas (ex.: 2011 Oiboh Julius 28) e o transfermarkt serve de 2ª fonte
  (D-75).

## E. Clubes
- **Wat Phnom ≠ Chhlam Samuth (CAM1-006, `nao-e-erro`).** A separação tem prova:
  - a RSSSF de 2010 dá o Wat Phnom (ex-Spark) "Relegated", e o Chhlam Samuth aparece em 2011 sem nota de troca de nome;
  - o globalsportsarchive tem dois códigos com histórias diferentes: Wat Phnom 14223, "foundation as Spark FC, 2010 renaming";
    Chhlam Samuth 14220, "2011 foundation";
  - a en dá o Say Piseth no Chhlam Samuth em 2008-2010 e emprestado ao Wat Phnom em 2010: os dois existiam ao mesmo tempo.

  Contra: o ogol e o Soccerway chamam o Wat Phnom de 2010 de "Chhlam Sakmut". Os 18 jogos são os do Wat Phnom, e isso não
  prova a continuidade.
- **CAM1-004 (baixa):** "Royal Navy" é genérico. O banco já tem esse nome de fonte no Royal Navy (Auckland), e a hkg-1 usa
  "Royal Navy (Hong Kong)". Sugiro "Royal Navy (Camboja)", como a coleta fez com o "Military Police de Phnom Penh".
- Nenhum outro nome coincide com um clube de outro país no banco ou nos pacotes.
- **Kampong Cham (2019) = campeão de 1988:** continua "a confirmar" na coleta, sem fonte nova (fica como está, D-266).

## Perguntas ao Guilherme
Nenhuma (`decisoes_CAM1.md`, no scratchpad).

## Arquivos
- Scripts e saídas: `revisao/CAM1/` (`comparar_tm`, `fecha_tabela`, `datas`, `varredura_pacote`, `txt`, `baixar`). Os
  `rsssf_txt.py` e `ordem.py` estão em `revisao/IDN1/` e servem às duas.
- Cache: `data/cache/revisao/CAM1/` (Wikipédia en, transfermarkt, globalsportsarchive).
