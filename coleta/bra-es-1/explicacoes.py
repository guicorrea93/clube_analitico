"""Textos do relatório do Campeonato Capixaba (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-es-1/importar.py`. Pacote em `data/coleta/bra-es-1/pacote/`. Mesmo código do",
    "Acreano (`docs/coleta/bra-ac-1.md`, que veio do Rondoniense, do Sul-Mato-Grossense e do Sergipano), com as fontes do",
    "Espírito Santo.",
    "",
    "**Temporadas:** 1917 a 2026, 110 edições (escopo aprovado pelo Guilherme em 22/12/2026, versão 2). 1917-1929 é a Taça",
    "Cidade de Vitória (só clubes da capital), que a federação reconhece como estadual; de 1930 a 1961, o campeão da capital",
    "(em 1930, 1936, 1944 e 1950-1953, a Taça Estadual, contra o campeão do Sul); campeonato único desde 1962. Fica de fora",
    "só 2027. Nenhum título dividido. Edições sem jogos (ou com 1-2 jogos) em todas as fontes entram só com campeão e vice",
    "(27).",
    "",
    "**Fontes:** RSSSF Brasil (`tablesae/es{ano}.htm`, 69 edições: 1932, 1936, 1940, 1942, 1944, 1945, 1947, 1948, 1950,",
    "1953, 1954, 1958-1960, 1970, 1972-1989 e 1991-2026: jogos, fases, datas, autores e tabelas; as 74 páginas vieram do",
    "site em 22/12/2026); ogol (calendário de cada edição e o código de cada clube, de 2006 em diante); Futebol Nacional",
    "(futebolnacional.com.br) em 1917, 1919, 1921, 1926, 1927, 1929, 1951, 1955, 1956, 1964, 1969 e 1971 (sem página ou com",
    "a página só com a classificação) e em 1957 e 1990 (D-60), os jogos que a página não traz em 1958 e 1975",
    "(importar.JOGOS_DO_FN), as datas que faltam e o resumo da competição (campeão e vice); Wikipédia em português (artigo",
    "\"Campeonato Capixaba de Futebol\": campeão e vice).",
    "",
    "**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,",
    "fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória",
    "sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`",
    "ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).",
]

# temporada -> explicações conferidas à mão (contexto das ocorrências listadas logo abaixo de cada temporada)
EXPLICACOES: dict[str, list[str]] = {}

FIM = [
    "## Identidade dos clubes",
    "",
    "- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.",
    "- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).",
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-es1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
