# Revisão: 3º nível argentino (`arg-3`)

Revisor ARG3, 16/12/2026 (1ª revisão). Pacote `data/coleta/arg-3/pacote/` do commit 5a2fdd07 ("Coleta 3º nível argentino
(arg-3): 139 edições, 14.339 jogos"). A liga está no banco local (`db/futebol.db`, competição 160, carregada no afc81f55) e
o banco é igual ao pacote (139 edições, campeões e vices, os 14.339 jogos e a classificação; o banco acrescenta o campeão
nas 96 edições sem jogos e com campeão). Não está no site (`https://clubeanalitico.pages.dev/dados/arg-3.js` devolve a página
inicial; fora da LIBERADAS) nem em `painel/dados/`, então não há telas (bloco F). Nenhum alto está no ar.

**Resumo.** Os campeões de 1986/87 a 2026 batem com a Wikipédia es (fonte que a coleta não usou fora de 2012/13 e 2026) em
39 de 42 edições (2014 e 2019/20 são decisões), os acessos fecham, os homônimos estão certos e 5.114 de 5.120 placares de
2010/11 a 2025 batem com a es. Os erros sérios: 2004/05 com só os 7 clubes do Reducido (sem o campeão Tigre), 29 rebaixados
sem marca (o `REBAIXADOS` vazio do VEN2-004), o vice errado quando o título sai da Final ou do Reducido (1999/00, 2000/01,
2022, 2024) e o título de 1924 num clube fundado em 1925. 29 achados: 4 altos, 12 médios, 9 baixos e 4 `nao-e-erro`; 3
decisões para o Guilherme.

## Fontes usadas (diferentes das da coleta)
- **Wikipédia es "Tercera categoría del fútbol argentino"** (campeão, subcampeón e 3º de 1900 a 2026, com links; e a
  movilidad interdivisional): https://es.wikipedia.org/wiki/Tercera_categor%C3%ADa_del_f%C3%BAtbol_argentino ; e
  "Primera B (Argentina)": https://es.wikipedia.org/wiki/Primera_B_(Argentina) . Leitor `revisao/ARG3/es_tercera.py`.
- **Páginas de temporada da Wikipédia es** ("Campeonato de Primera B <temporada> (Argentina)", 40 páginas, 1986-87 a 2025
  sem 2012-13): ficha (ascendidos, descendidos, subcampeón), tabelas da temporada (1986/87-2015) e os resultados "Fecha N"
  (2010/11 a 2025). Leitores `ficha_es.py`, `tabelas_es.py`, `jogos_es.py`.
- **Páginas es de clubes e de temporadas antigas:** Club Leandro N. Alem, Club Atlético Acassuso, Club Sportivo Dock Sud,
  Club Sportivo Barracas, "Campeonato de Segunda División 1920 (Argentina)".
- **Testados sem resultado:** ogol (busca vazia), Soccerway (página da liga redireciona para a inicial) e transfermarkt
  (ARG3 é o Federal A): nenhuma fonte de jogos antes de 2010 além da RSSSF.

## Bloco A — edições e títulos
- **Conferido:** campeão das 139 edições contra a lista da es; vice de 1986/87 a 2026 contra o subcampeón da es
  (`revisao/ARG3/es_tercera_saida.txt`, `podio_saida.txt`).
- **Campeões:** 1986/87-2026: 39 de 42 iguais; diferem 2014 Grupo A e B (a es: "No hubo"; ARG3-008, pergunta D1) e
  2019/20 (a es: "Cancelado"; o Almirante Brown é o campeão do Transición 2020; ARG3-007, pergunta D2). 1900-1985: o mesmo
  clube em 91 de 97; 1920 Asociación é outro clube (Dock Sud pela AFA, ARG3-009, pergunta D3), 1922 e 1925 a es não sabe,
  1923 é o Acassuso em outro cadastro (ARG3-005) e 1924 é um clube que ainda não existia (ARG3-004). As designações de times
  antigos diferem em 1904, 1905, 1907, 1908 e 1911 (ARG3-018).
- **Vices:** 34 de 39 iguais; errados 1999/00 (Sarmiento), 2000/01 (Temperley), 2022 (Villa San Carlos), 2024 (Los Andes):
  ARG3-003; e 2004/05 (Platense): ARG3-001. Antes de 1986 não há vice no pacote; a es tem cerca de 60 (ARG3-017).
- **Outros:** 1970 tem a nota da D-26 da arg-2 (Ferro campeão) numa edição que o Talleres ganhou (ARG3-016). 1967 sem
  campeão e sem vice (D-31): certo. 2026 entra com o Excursionistas (D-30): certo; falta a volta da final do Reducido.

## Bloco B — classificação, acesso e queda
- **Conferido:** a tabela da temporada das páginas es (22 temporadas, 1986/87-2015; 465 linhas que deu para ler) contra a
  soma dos jogos da fase de liga do pacote (`tabelas_es_saida.txt`, `acha_jogo_saida.txt`); a ficha "ascendidos" e
  "descendidos" de 40 temporadas contra a situação no pacote e a presença na arg-2/arg-3 seguinte (`ficha_es_saida.txt`,
  `sobe_desce_saida.txt`); a varredura do pacote (`varredura_pacote.py`, cópia da da bol-2; `varredura_saida.txt`).
- **Achados:**
  - ARG3-001 (alta) 2004/05: classificação com os 7 clubes do Reducido; o campeão Tigre fora; a tabela "Total" dos 21 clubes
    da arg3-05 não foi lida; Argentino de Rosario rebaixado sem marca.
  - ARG3-002 (alta) 29 rebaixados sem marca em 23 edições (lista em `revisao/ARG3/rebaixados_faltando.txt`):
    `rebaixados_por_temporada()` começa com `return` (copiado da arg-2), o mesmo defeito do VEN2-004/PAR2-002. Os 23
    marcados estão certos.
  - ARG3-003 (alta) vice e ordem quando o título sai do Reducido (1999/00, 2000/01, 2001/02, 2022) ou da Final (2024):
    `NIVEL_FASE` põe todas as fases "Reducido" em 0.
  - ARG3-013 (média) 2023: o Douglas Haig (Federal A) na tabela, pela fase "Desempate do 3º acesso" sem "(contra o Federal A)".
- **Tabelas:** 409 de 465 linhas iguais. As 56 diferentes: 6 são erros da es (1992/93 troca Defensores de Belgrano e
  Cambaceres; 2008/09, 2010/11: a tabela da RSSSF fecha com o pacote; ARG3-029, `nao-e-erro`); as outras 50, em 14
  temporadas, têm a RSSSF e a es iguais contra os jogos: W.O. e abandonados contados errado (ARG3-011), jogos que faltam
  (ARG3-012) e placares sem 3ª fonte (ARG3-025, com os candidatos que fecham as duas linhas).
- **Ok:** acessos de 1986/87 a 2025 (campeão, vencedor do Reducido e da promoção na arg-2 seguinte), fora 2004/05;
  "Desempate da promoção (contra a 2ª divisão)" fora da tabela nas 11 edições e o clube da 2ª fora da classificação
  (RC5-137 não herdado; ARG3-027).

## Bloco C — jogos e datas
- **Amostra por década:**
  - 1980s, 1990s e 2000s: sem fonte independente jogo a jogo (a es só tem as tabelas antes de 2010/11); conferidas pela
    soma: todas as tabelas de 1986/87 a 2009/10 que a es tem (acima).
  - 2010s (2010/11-2018/19, sem 2012/13): 3.396 jogos casados com os "Resultados" da es: 3.390 placares iguais (as 6
    diferenças: 2011/12 Nueva Chicago 2-0 Acassuso que falta, ARG3-012; o W.O. de Lamadrid x Sarmiento e de Español x
    Sacachispas, certos; 2017/18 San Telmo x Atlanta, abandonado com 1-2 e dado 0-2, sem a marca de W.O.; 2010/11 Platense x Estudiantes e 2018/19 San Telmo x UAI Urquiza, onde a RSSSF fecha com o pacote);
    datas: 2.865 iguais ou a 1 dia de 2.935.
  - 2020s (2020-2025): 1.724 casados, 1.703 placares iguais; as diferenças são quase todas o casamento com outro jogo do
    mesmo par (Transición 2020 e Complemento 2021, fora do escopo); 2022 Cañuelas x Ituzaingó e 2024 Armenio x Argentino de
    Quilmes: a RSSSF fecha com o pacote. Datas: 1.648 iguais ou a 1 dia.
- **Achados:** ARG3-006 (média; 2019/20: 102 jogos com o ano errado, Clausura 2020 em 2021 e Transición de dez/2020 em
  2019), ARG3-010 (média; Reducido de 1997/98 em 1997), ARG3-011 (média; "Score allowed to stand" sem valer, "lost points" e
  "against both"), ARG3-012 (média; 1988/89 Morón x Arsenal e 2011/12 Nueva Chicago x Acassuso faltam), ARG3-015 (média;
  grupos de 1988/89 e 2005/06), ARG3-020 (baixa; datas impossíveis copiadas da RSSSF), ARG3-021 (baixa; ordem das fases),
  ARG3-022 (baixa; "Bye", estádio e "Remaining" nos campos do jogo), ARG3-025 (baixa).
- **Varredura:** sem clube contra ele mesmo; "jogo repetido" só em 1998/99 (o abandonado e o resto, ARG3-020); "data fora
  do ano" só em 2019/20 (ARG3-006); "clube com 2 jogos no dia" em 1987/88, 1992/93, 2000/01 e 2009/10 (datas da RSSSF,
  ARG3-020); "Reducido: semifinal" como fase em inglês é falso positivo; "pódio x final" de 2024 é o ARG3-003.

## Bloco D — gols e artilheiros
- **Conferido:** os 167 gols com autor contra o placar (nunca passam) e o texto.
- **Achados:** ARG3-014 (média; 21 "autores" são texto da página: "Bye", "Agg: 2-3", "qualified on better record",
  "Remaining", "Score Allowed to stand"; lista em `revisao/ARG3/gols_lixo.txt`), ARG3-024 (baixa; nenhum artilheiro, mas a
  RSSSF de 1999/00-2009/10 e 31 fichas da es permitem a 2ª fonte da D-75).

## Bloco E — clubes
- **Conferido:** os 107 clubes contra o banco (nome sem acento, D-35; cidade igual à da arg-1/arg-2/arg-copa) e os
  homônimos do recado: Talleres (Remedios de Escalada), Brown de Adrogué, Estudiantes de Buenos Aires, Central Córdoba de
  Rosario e Argentino de Quilmes estão certos em todos os jogos (ARG3-026, `nao-e-erro`); Sportivo Italiano = Deportivo
  Italiano e Social Español = Deportivo Español, certos; "Unión" de 2003/04 = Unión de Santa Fe. Times reservas e terceiros
  times: separados com "(reservas)", "(terceiro time)" e "(time A/B)".
- **Achados:** ARG3-004 (alta; 1924: Leandro N. Alem de General Rodríguez, fundado em 24/05/1925), ARG3-005 (média; Villa
  Acassuso = Acassuso, D-29 a), ARG3-019 (baixa; Nacional e Instituto Americano são de Adrogué).
- **Escudos:** fora (o pacote não traz escudos; ficam com o agente 1).

## Bloco F — painel e documentação
- Sem telas (fora do site). Banco = pacote (`revisao/ARG3/pacote_x_banco.py`).
- **Achado:** ARG3-023 (baixa; a ficha diz "Ainda não está no banco"; conferência de 2024 "476 de 952" pela tabela lida duas
  vezes; formato "mata-mata" nas 97 edições sem jogos).

## Defeitos conhecidos da coleta América do Sul (adendo de 16/12, tarde)
- `REBAIXADOS` vazio (VEN2-004, PAR2-002): **herdado** (ARG3-002, 29 rebaixados).
- Leitor da Wikipédia (VEN2-001/005), tabela e jogos somados duas vezes (BOL2-001), "{{fecha|d|m|}}" (BOL2-009): não
  herdados (a es só entra em 2012/13 e 2026, com 426 e 475 jogos, todos com data; ARG3-028).
- Fases "Desempate" somadas (RC5-137): não herdado; mas o "Desempate do 3º acesso" de 2023 põe um clube do Federal A na
  tabela (ARG3-013).
- `acerta_grupos()` (PAR2-007): parecido em 1988/89 e 2005/06 (ARG3-015).
- Intervalo de datas (RC5-033): não herdado ("[Dec 17-18]" dá o 1º dia). O ano errado de fases depois do fim da temporada
  (1997/98, 2019/20) é da família do ARG2-004.
- Novo: `NIVEL_FASE` com o Reducido em 0 quando ele decide o título (ARG3-003); pode repetir em ligas com título no playoff.

## O que não deu para conferir
- Jogos de 1986/87 a 2009/10 um a um (sem fonte fora da RSSSF; só pela tabela da es); os 420 jogos da fase regular de
  2004/05 (nem a RSSSF nem a es têm).
- 2012/13 e 2026 (a coleta já usou a es); 2016/17-2025 só pelos jogos (as tabelas da es são moldes que o leitor não leu).
- Os campeões de 1922 e 1925 (Asociación) e as designações II/III/A dos times antigos (sem 3ª fonte).

## Perguntas ao Guilherme
- **ARG3-D1:** 2014 (dois grupos): Chacarita e Los Andes campeões? Recomendação: B, sem campeão, como a D-49 da arg-2.
- **ARG3-D2:** 2019/20 e o Transición 2020: separar como a arg-2 ("2019/20" sem campeão + "2020" com o Almirante Brown, sem
  vice)? Recomendação: A, separar.
- **ARG3-D3:** 1920 (Asociación): Dock Sud (Biblioteca da AFA, pela es) ou Sportivo Avellaneda II (RSSSF)? Recomendação: A,
  Dock Sud (D-09).

Arquivos: achados e decisões no scratchpad da sessão (`RC6/achados_ARG3.csv`, `RC6/decisoes_ARG3.md`); scripts e saídas
em `revisao/ARG3/`; páginas baixadas em `data/cache/revisao/ARG3/`.
