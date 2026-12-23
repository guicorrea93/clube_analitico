# Revisão: Segunda Divisão Taitiana (`tah-2`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo TAH2. Revisei o pacote do commit b11b18e3 ("Coleta Oceania: tah-2 2015/16-2016/17 e
Independence Cup de Tuvalu (tuv-copa)"). A base é o 0c2fd677. Achados com prefixo `TAH2`: 5 no total, sendo 1 alto, 1 médio e 3
`nao-e-erro`.

**A tah-2 não está no banco nem no site.** O db/futebol.db não tem a competição, e
https://clubeanalitico.pages.dev/dados/tah-2.js devolve a página inicial. O teste de carga passa (`tah-2: 31 edições, 1995 jogos,
11 clubes novos -> OK`). O TAH2-002 é da tah-1, que já está no ar.

**Resumo.** Os jogos de 2015/16 e 2016/17, as regras de clube e os campeões estão certos. Há dois problemas:
- **jogos da FTF de 2015/16 e 2016/17.** Fecham 100% com a tabela da RSSSF. As 3 regras de clube estão certas;
- **Tefana B campeão.** Segue o escopo aprovado, e os promovidos desses anos batem com a Wikipédia fr;
- **coerência com a tah-1.** Nenhum clube está nas duas divisões na mesma temporada;
- **TAH2-001 (alta):** 17 clubes subiram e não estão marcados como "acesso". Com o painel de hoje, eles não apareceriam em "Subiram
  para a 1ª divisão";
- **TAH2-002 (média, no ar na tah-1):** o AS Pueu da tah-1 é o AS Taravao AC com outro nome, e a tah-1 os separa.

## Pacote (números da ficha)
- Os números conferem com os CSVs: 31 edições, 1.995 jogos, 48 clubes e 169 gols com autor.
- Varredura (`revisao/TAH2/varredura_pacote.py`, saída `varredura.txt`). O aviso "pontos != V*pv+E" vem da pontuação 4-2-1 (o script
  supõe 3-1-0). Refiz a conta com a pontuação de cada edição (`revisao/TAH2/pontos.py`):
  - todas as linhas da classificação fecham;
  - as linhas que não fecham são de tabelas publicadas com W.O. (derrota por W.O. vale 0, não 1).
- Soma dos jogos x tabela (`revisao/TAH2/fecha_tabela.py`): 236 de 248 linhas iguais. As 12 que não batem são casos que a coleta
  explica:
  - 2008/09: derrota dupla do Roniu x Arue e soma de fases;
  - 2021/22 e 2022/23: o jogo que a RSSSF anula e que vale pela FTF.

## A. Edições, campeões e acessos
- **Tefana B campeão em 2014/15, 2015/16, 2022/23 e 2024/25 (TAH2-004, `nao-e-erro`).** É o escopo aprovado.
  - A RSSSF de 2015/16 diz: "Tefana B not eligible for promotion".
  - A Wikipédia en dá o Tefana B em 2015-16. Em 2014-15 ela dá o Temanava, que é de Mooréa e está fora do escopo.
  - Os promovidos de 2014/15, 2015/16 e 2022/23 batem com a Wikipédia fr. Os de 2024/25 conferem pela tah-1 de 2025/26.
- **TAH2-001 (alta).** A classificação marca "acesso" em 10 linhas. Outros 17 clubes que subiram ficaram sem a marca: 16 vices e o
  Mataiea, 4º em 2019/20. A lista está em `revisao/TAH2/acesso_sem_marca.txt`, e todos estão na tah-1 seguinte e na Wikipédia fr.
  - Como há "acesso" na competição, `gerar_dashboard_v2.py` liga o `tem_acesso` para todas as edições e só mostra como promovidos o
    campeão e quem tem "acesso".
  - Assim, esses 17 somem da aba de participantes. Nos 4 anos de Tefana B campeão, a aba não mostra nenhum promovido.
  - Correção: marcar "acesso" (como a bra-sp-2 faz com o 2º que sobe) e, no painel, calcular o `tem_acesso` por edição.
- **Coerência com a tah-1 (TAH2-005, `revisao/TAH2/coerencia_divisoes.txt`, sem as fases mistas).**
  - Nenhum clube está nas duas divisões na mesma temporada.
  - Todo time B da 2ª tem o principal na 1ª, com a mesma cidade.
  - Quem entra na tah-1 vem da tah-2, salvo os clubes de Mooréa, as seleções de base e o AS Pueu.
- **Promovidos contra a Wikipédia fr, de 2014/15 a 2022/23:** 9 de 9 temporadas iguais.

## B. Classificação
- Pontos oficiais com bônus e punições: conferidos acima. A D-02 segue a fase regular e o grupo do rebaixamento ou play-down, como
  diz a ficha.

## C. Jogos
- **2015/16 e 2016/17 (TAH2-003, `nao-e-erro`).** Recalculei as tabelas pelos 192 jogos do calendário da FTF: 17 de 17 linhas iguais à
  da RSSSF, com os 4 W.O. em 3-0.
- **As 3 regras de clube estão certas:**
  - AS PUEU = AS Taravao AC: é o mesmo clube, que trocou de nome (TAH2-002);
  - "TEFANA" e "TAIARAPU FC" de 2016/17 = times B: os principais jogam a Division 1 (RSSSF tahiti2017: AS Tefana em 1º e AS Taiarapu
    FC em 5º), e a tabela da Division 2 escreve "AS Tefana B" e "AS Taiarapu FC B".
- A FTF é a fonte da coleta e não usei a mesma fonte para conferir. A amostra independente de jogos ficou nas tabelas da RSSSF e nos
  promovidos da Wikipédia fr.

## E. Clubes
- **TAH2-002 (média, na tah-1 e na tah-copa).** O "AS Pueu" de 2020/21 em diante é o AS Taravao AC com outro nome:
  - RSSSF tahiti2021: "AS Taravao AC were renamed AS Pueu";
  - a Wikipédia en e a fr de 2020-21 dizem o mesmo.
  A tah-1 e a tah-copa têm os dois como clubes diferentes. A tah-2 já faz a ligação certa (2015/16). O "Pueu" de 1969/70 da copa fica
  à parte, porque não há prova.
- Nomes parecidos com os da tah-1 e da tah-copa (`revisao/TAH2/nomes_parecidos.txt`): só os times B.

## F. Painel
- Não se aplica: a tah-2 não está no site. O TAH2-001 é o que mais afetaria a tela quando ela entrar.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tablest/tahiti2016.html, tahiti2017.html e tahiti2021.html.
- Wikipédia fr (fonte nova): https://fr.wikipedia.org/wiki/Championnat_de_Polyn%C3%A9sie_fran%C3%A7aise_de_football_2020-2021 e as
  temporadas de 2014-2015 a 2022-2023. Cache em `data/cache/revisao/TAH2/`. As páginas de 2023-2024 em diante não existem.
- Wikipédia en: https://en.wikipedia.org/wiki/Tahiti_Ligue_2 (cópia da coleta) e "2020–21 Tahiti Ligue 1" (cópia da tah-1).
