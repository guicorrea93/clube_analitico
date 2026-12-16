# Campeonato Zambiano (`zam-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/zam-1/pacote/`, do código `coleta/zam-1/` e do relatório `docs/coleta/zam-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 65, de 1962 a 2025/26; 21 sem jogos.
- **Jogos:** 7523 (7486 com placar); **gols:** 15418; **gols com autor:** 12745 (83%); **cartões:** 0.
- **Clubes:** 72; **artilheiros:** 20 edições com artilheiro (29 linhas, com empates).
- **Classificação final:** 65 edições; **tabelas publicadas guardadas para conferência:** 619 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional da Zâmbia de 1962 a 2025/26, como a lista de campeões da RSSSF (National Football League, Premier League, Super League): ano civil até 2019, duas metades de 2019/20 em diante. Sem a liga da Rodésia e Niassalândia de 1961 e os campeonatos regionais de antes de 1962.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Zâmbia (zam-1): de 1962 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde 1962 ("Northern Rhodesia National Football League", depois "National Football League",
"Premier League", "Super League"), como a lista da RSSSF (zambchamp.html): 65 títulos, 1962 a 2025/26, todos com
campeão. Ficam de fora a liga da Rodésia e Niassalândia de 1961 (Malawi, Zâmbia e Zimbábue, interrompida), os
campeonatos das federações regionais de antes de 1962, 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.

Temporadas como as páginas da RSSSF: ano civil de 1962 a 2019, duas metades de 2019/20 em diante (o "2020" da lista é a
2019/20; a Wikipédia en usa o mesmo).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão (as
  páginas de 2010 em diante repetem o título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- parcial: a classificação só com a ordem e os pontos ("Top Final Table", "Final Ranking").
Pontos: como as tabelas da RSSSF contam (Edicao.pontos).
```

**Edições:** 65, de 1962 a 2025/26, como a lista de campeões da RSSSF (`zambchamp.html`): ano civil até 2019, duas metades de 2019/20 em diante (o "2020" da lista é a 2019/20). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fontes:** RSSSF (lista de campeões, sem vice; página de cada temporada, fora 1992 e 1996: poucos jogos ou só a tabela até 1998, a temporada inteira de 1999 em diante e em 1972); Wikipédia em inglês (lista de campeões por clube, 2ª fonte). O ogol não tem a liga.

**Clubes:** o nome mais usado (a RSSSF recente). Regras em `coleta/zam-1/clubes_zam.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 24.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2006.
- **Edições sem tabela para conferir** (40): 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001.
- **Edições com menos jogos que o esperado:** 2019/20 (245 de 263).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 8 | 33 | 55% | 0% | 18% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 153 | 99% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 9 | 78% | 0% | 0% | 0% | 0% | 0% | 7% | 0.0 |
| 1990s | 10 | 152 | 92% | 0% | 5% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 2400 | 100% | 0% | 90% | 0% | 0% | 0% | 85% | 0.0 |
| 2010s | 11 | 2932 | 100% | 0% | 100% | 0% | 0% | 0% | 89% | 0.0 |
| 2020s | 6 | 1844 | 100% | 0% | 100% | 0% | 0% | 0% | 96% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1962 a 1964: 3 clubes
- 1965: 2 clubes
- 1966: 4 clubes
- 1967 a 1968: 3 clubes
- 1969: 1 clubes
- 1970 a 1971: 3 clubes
- 1972: 14 clubes
- 1973: 2 clubes
- 1974: 4 clubes
- 1975: 2 clubes
- 1976: 3 clubes
- 1977 a 1978: 1 clubes
- 1979: 14 clubes
- 1980 a 1981: 2 clubes
- 1982: 5 clubes
- 1983: 1 clubes
- 1984 a 1986: 12 clubes
- 1987: 14 clubes
- 1988 a 1990: 1 clubes
- 1991: 14 clubes
- 1992: 1 clubes
- 1993 a 1995: 16 clubes
- 1996: 1 clubes
- 1997: 16 clubes
- 1998: 15 clubes
- 1999 a 2000: 16 clubes
- 2001: 17 clubes
- 2002 a 2015: 16 clubes
- 2016: 18 clubes
- 2017 a 2019: 20 clubes
- 2019/20 a 2025/26: 18 clubes

**Pontos por vitória:**

- 1962 a 1990: 2
- 1991 a 2025/26: 3

**Nome oficial:**

- 1962 a 1971: National Football League
- 1972 a 2009: Premier League
- 2010 a 2025/26: Super League

**Formato** (fases na ordem, do edicoes.csv):

- 1962 a 1968: jogos incompletos (só os resultados que a página traz)
- 1969: sem jogos (só o campeão)
- 1970: sem jogos (só a classificação incompleta)
- 1971 a 1973: jogos incompletos (só os resultados que a página traz)
- 1974: sem jogos (só a classificação incompleta)
- 1975 a 1976: jogos incompletos (só os resultados que a página traz)
- 1977 a 1978: sem jogos (só o campeão)
- 1979: sem jogos (só a tabela final)
- 1980 a 1982: jogos incompletos (só os resultados que a página traz)
- 1983: sem jogos (só o campeão)
- 1984 a 1985: sem jogos (só a tabela final)
- 1986: sem jogos (só a classificação incompleta)
- 1987: sem jogos (só a tabela final)
- 1988 a 1990: sem jogos (só o campeão)
- 1991: sem jogos (só a tabela final)
- 1992: sem jogos (só o campeão)
- 1993 a 1995: sem jogos (só a tabela final)
- 1996: sem jogos (só o campeão)
- 1997: jogos incompletos (só os resultados que a página traz)
- 1998: sem jogos (só a classificação incompleta)
- 1999: jogos incompletos (só os resultados que a página traz; a classificação é a última tabela)
- 2000: jogos incompletos (faltam 2 jogos na página; alguns placares não fecham com a tabela)
- 2001: jogos incompletos (faltam 3 jogos na página; alguns placares não fecham com a tabela)
- 2002 a 2018: pontos corridos
- 2019: pontos corridos + jogos de classificação + mata-mata
- 2019/20: pontos corridos + fase final
- 2020/21 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1981: Primeira fase (liga); Fase final (liga)
- 1997: Primeira fase (liga); Fase final (liga)
- 2019: Primeira fase (liga); Jogos de classificação (liga); Final (mata_mata, jogo_unico)
- 2019/20: Primeira fase (liga); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 48 edições
- lista de campeões da RSSSF: 14 edições
- calculada com os jogos que a página traz: 3 edições

**Observações das edições:**

- 1962: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1965: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1966: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1968: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1969: a RSSSF só traz o campeão
- 1970: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1974: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1977: a RSSSF só traz o campeão
- 1978: a RSSSF só traz o campeão
- 1979: a RSSSF só traz a tabela final
- 1980: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1981: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1983: a RSSSF só traz o campeão
- 1984: a RSSSF só traz a tabela final
- 1985: a RSSSF só traz a tabela final
- 1986: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1987: a RSSSF só traz a tabela final
- 1988: a RSSSF só traz o campeão
- 1989: a RSSSF só traz o campeão
- 1990: a RSSSF só traz o campeão
- 1991: a RSSSF só traz a tabela final
- 1992: a RSSSF só traz o campeão (sem página do ano)
- 1993: a RSSSF só traz a tabela final
- 1994: a RSSSF só traz a tabela final
- 1995: a RSSSF só traz a tabela final
- 1996: a RSSSF só traz o campeão (sem página do ano)
- 1998: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Nkana: 13
- Mufulira Wanderers: 9
- Power Dynamos: 9
- Zesco United: 9
- Zanaco: 7
- Green Buffaloes: 6
- Kabwe Warriors: 5
- Red Arrows: 3
- Nchanga Rangers: 2
- Roan United: 1
- City of Lusaka: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1962 | Roan United | Nchanga Sports |
| 1963 | Mufulira Wanderers | Mufulira Blackpool |
| 1964 | City of Lusaka | Bancroft North End |
| 1965 | Mufulira Wanderers | Broken Hill Warriors |
| 1966 | Mufulira Wanderers | Nkana |
| 1967 | Mufulira Wanderers | City of Lusaka |
| 1968 | Kabwe Warriors | Ndola United |
| 1969 | Mufulira Wanderers | — |
| 1970 | Kabwe Warriors | Mufulira Wanderers |
| 1971 | Kabwe Warriors | Kalulushi Modern Stars |
| 1972 | Kabwe Warriors | Nchanga Rangers |
| 1973 | Green Buffaloes | Lusaka Tigers |
| 1974 | Green Buffaloes | Mufulira Wanderers |
| 1975 | Green Buffaloes | Mufulira Blackpool |
| 1976 | Mufulira Wanderers | Kabwe Warriors |
| 1977 | Green Buffaloes | — |
| 1978 | Mufulira Wanderers | — |
| 1979 | Green Buffaloes | Mufulira Wanderers |
| 1980 | Nchanga Rangers | Kabwe Warriors |
| 1981 | Green Buffaloes | Nkana |
| 1982 | Nkana | Kabwe Warriors |
| 1983 | Nkana | — |
| 1984 | Power Dynamos | Mufulira Wanderers |
| 1985 | Nkana | Mufulira Wanderers |
| 1986 | Nkana | Green Buffaloes |
| 1987 | Kabwe Warriors | Power Dynamos |
| 1988 | Nkana | — |
| 1989 | Nkana | — |
| 1990 | Nkana | — |
| 1991 | Power Dynamos | Nkana |
| 1992 | Nkana | — |
| 1993 | Nkana | Power Dynamos |
| 1994 | Power Dynamos | Zamsure |
| 1995 | Mufulira Wanderers | Power Dynamos |
| 1996 | Mufulira Wanderers | — |
| 1997 | Power Dynamos | City Snipers |
| 1998 | Nchanga Rangers | Kabwe Warriors |
| 1999 | Nkana | Zamsure |
| 2000 | Power Dynamos | Nkana |
| 2001 | Nkana | Zanaco |
| 2002 | Zanaco | Power Dynamos |
| 2003 | Zanaco | Green Buffaloes |
| 2004 | Red Arrows | Green Buffaloes |
| 2005 | Zanaco | Zesco United |
| 2006 | Zanaco | Green Buffaloes |
| 2007 | Zesco United | Green Buffaloes |
| 2008 | Zesco United | Red Arrows |
| 2009 | Zanaco | Zesco United |
| 2010 | Zesco United | Nchanga Rangers |
| 2011 | Power Dynamos | Red Arrows |
| 2012 | Zanaco | Power Dynamos |
| 2013 | Nkana | Zesco United |
| 2014 | Zesco United | Power Dynamos |
| 2015 | Zesco United | Zanaco |
| 2016 | Zanaco | Zesco United |
| 2017 | Zesco United | Zanaco |
| 2018 | Zesco United | Nkana |
| 2019 | Zesco United | Green Eagles |
| 2019/20 | Nkana | Forest Rangers |
| 2020/21 | Zesco United | Zanaco |
| 2021/22 | Red Arrows | Zesco United |
| 2022/23 | Power Dynamos | FC MUZA |
| 2023/24 | Red Arrows | Zesco United |
| 2024/25 | Power Dynamos | Zesco United |
| 2025/26 | Power Dynamos | Red Arrows |

**Rebaixados marcados na classificação:** 119 em 33 edições (só onde a tabela publicada marca a queda); quem mais caiu: Forest Rangers (6), Indeni (6), Nkwazi (6), Konkola Blades (5), National Assembly (5).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1993: Ndola United -10
- 1994: Roan United +1
- 1994: Circuit Chiefs -2
- 1999: Zanaco +3
- 1999: Green Buffaloes +1
- 2001: Power Dynamos -1
- 2001: Green Buffaloes -2
- 2001: Konkola Blades -3
- 2001: Ndola United +2
- 2004: Chambishi -3
- 2004: Forest Rangers -3
- 2019: Lusaka Dynamos -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/zam-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **zamb00 · 35:** «[Mar 11, ppd to Apr 21]» → «[Apr 21, ppd from Mar 11]»: rodada 1 adiada de 11/03 para 21/04
- **zamb00 · 52:** «[Mar 13, ppd to May 6]» → «[May 6, ppd from Mar 13]»: rodada 2 adiada de 13/03 para 06/05

### Tabelas da página que não são da edição (`TABELAS_FORA`, 3)

- **1999 · zamb99:103:** tabela do meio da temporada (depois da rodada 18)
- **1999 · zamb99:233:** tabela do meio da temporada ("Table around this stage")
- **1999 · zamb99:236:** tabela do meio da temporada ("Table around this stage", continuação)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 1)

- **2006:** Nkwazi não fecha com a tabela por um gol (27-36 x 28-37); sem terceira fonte (o ogol não tem a liga), os placares ficam os da página

### Identidade dos clubes

Regras em `coleta/zam-1/clubes_zam.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Zâmbia: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado (a RSSSF recente: "Nkana", "Zesco United", "Power Dynamos");
- as páginas abreviam e erram a grafia ("Kabwe W", "Power Dyn", "Poer Dynamos", "Nchanga Ranchers", "N Kana Red D",
  "Nkwiza", "Nadola Wanderers", "Roan Unted"): cada grafia na regra do clube; o nome da cidade sozinho é o clube dela
  ("Kabwe" = Kabwe Warriors, "Mufulira" = Mufulira Wanderers, "Ndola" = Ndola United, "Kalulushi" = Kalulushi Modern
  Stars, "Nchanga" = Nchanga Rangers, "Roan" = Roan United);
- o mesmo clube com outro nome é um só (decisão D-29 a): Nkana = Nkana FC = Nkana Red Devils = Rhokana (Rokana) United
  (a lista da RSSSF: "Nkana FC [includes Nkana Red Devils]"); Green Buffaloes = Zambia Army ("[includes Zambia Army]");
  Profund Warriors = Profound Warriors; Railway Express = Rail Express; Green Eagles de Kabwe (2008) e de Choma (2011 em
  diante) = Green Eagles; Kabwe Youth Academy = Kabwe Youth Soccer Academy; FC MUZA = MUZA;
- ficaram separados (sem fonte que os junte): City of Lusaka e Lusaka City Council; Chibuluma Modern Stars e Kalulushi
  Modern Stars; Circuit Chiefs (1994) e Circuit City (2019); Prison Leopards, Nakambala Leopards e FC Leopards.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a liga da Rodésia e Niassalândia de 1961 (interrompida), os campeonatos das federações regionais de antes de 1962, 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.
- **Edições sem jogos** (21): 1969, 1970, 1974, 1977, 1978, 1979, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1998.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1980s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1962 a 1998 (fora 1972): poucos jogos ("Known results"), só a tabela final (1979, 1984, 1985, 1987, 1991, 1993 a 1995) ou só a ordem dos primeiros; 1992 e 1996 sem página (só o campeão). Fonte que resolveria: o Times of Zambia e o Zambia Daily Mail, ou o arquivo da FAZ.
- 1972, 1999, 2000 e 2001: jogos incompletos (1999 com muitos jogos sem resultado; a classificação é a "Last Table Known"). 2006: o Nkwazi não fecha com a tabela por um gol.
- Mando repetido na própria página em 1972 e 1999 (a página lista assim; não muda a tabela).
- Autores dos gols em boa parte dos jogos de 2000 em diante; cartões, nenhum. A lista da RSSSF não tem vice (sai da tabela). O ogol não tem a liga; a Wikipédia en dá os campeões por clube (65 de 65 iguais).
- Identidade a conferir: Nkana = Nkana Red Devils = Rhokana United; Green Buffaloes = Zambia Army; City of Lusaka e Lusaka City Council separados; o "Dynamos" de 1993 é o Power Dynamos (o Lusaka Dynamos subiu para 1994).

## 10. Arquivos e comandos

Código em `coleta/zam-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Líbia para data/coleta/zam-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Libyan Premier League") e o de cada temporada |
| `clubes_zam.py` | Identidade dos clubes da Zâmbia: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Zâmbia (zam-1): de 1962 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Zâmbia, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Zâmbia e grava o pacote em data/coleta/zam-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/zam-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/zam-1/wikipedia/en_<temporada>.txt). A |

- Fontes baixadas: `data/coleta/zam-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/zam-1/pacote/`; relatório: `docs/coleta/zam-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/zam-1/baixar_rsssf.py
python coleta/zam-1/baixar_wikipedia.py
python coleta/zam-1/importar.py
python coleta/zam-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py zam-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

