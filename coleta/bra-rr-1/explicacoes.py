"""Textos do relatório do Campeonato Roraimense (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-rr-1/importar.py`. Pacote em `data/coleta/bra-rr-1/pacote/`. Mesmo código do Sergipano",
    "(`docs/coleta/bra-se-1.md`, que veio do Maranhense e do Paraibano), com as fontes de Roraima.",
    "",
    "**Temporadas:** 1946 a 2026, 73 edições (escopo aprovado pelo Guilherme em 22/12/2026): 1946, 1948-1956, 1960-1965,",
    "1967-1970 e 1974-2026. Ficam de fora o campeonato da cidade de Boa Vista (antes de 1943), os anos sem campeão conhecido",
    "ou não disputados (1943-1945, 1947, 1959, 1966, 1973), 1957 e 1958 (não concluído e não realizado), 1971 (cancelado",
    "pelo TJD), 1972 (campeão incerto), o campeonato amador de 1995 e 2027. Edições sem página da RSSSF e sem jogos no ogol",
    "nem no Futebol Nacional (ou com uns poucos jogos soltos) entram só com campeão e vice (29).",
    "",
    "**Fontes:** RSSSF Brasil (`tablesr/rr{ano}.htm` e `rr199597.htm`: jogos, fases, datas, autores e tabelas); ogol",
    "(calendário de cada edição e o código de cada clube; jogos de 2008 a 2026); Futebol Nacional (futebolnacional.com.br;",
    "D-60) em 1954, 1983, 1984, 2021, 2024 e 2025 (edicoes.FUTEBOL_NACIONAL), e o resumo da competição (campeão e vice);",
    "Wikipédia em português (artigo \"Campeonato Roraimense de Futebol\", seção \"O Estadual\": campeão e vice).",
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
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-rr1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
