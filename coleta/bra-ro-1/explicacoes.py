"""Textos do relatório do Campeonato Rondoniense (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-ro-1/importar.py`. Pacote em `data/coleta/bra-ro-1/pacote/`. Mesmo código do",
    "Sul-Mato-Grossense (`docs/coleta/bra-ms-1.md`, que veio do Sergipano e do Maranhense), com as fontes de Rondônia.",
    "",
    "**Temporadas:** 1945 a 2026, 82 edições (escopo aprovado pelo Guilherme em 22/12/2026). 1945-1990 é a era amadora: até",
    "1981, o campeonato da liga de Porto Velho, a lista de campeões rondonienses mais usada (até 1982 não havia estadual",
    "oficial); de 1982 a 1990, o estadual amador (1988 e 1990 entram, decisão do Guilherme; a RSSSF diz \"not disputed\").",
    "Profissional desde 1991. Ficam de fora os títulos de 1923-1926, o Torneio Territorial e 2027. Nenhum título dividido;",
    "1987 só com o Ferroviário (decisão do Guilherme). Edições sem jogos em nenhuma fonte entram só com campeão e vice (33).",
    "",
    "**Fontes:** RSSSF Brasil (`tablesr/ro{ano}.htm`: 1946, 1951, 1954, 1955, 1973, 1975, 1976, 1985, 1986 e 1991-2022:",
    "jogos, fases, datas, autores e tabelas; o site parou de responder em 22/12/2026 e as páginas vieram do Internet Archive,",
    "`rsssfbrasil/origem.json`); ogol (calendário de cada edição e o código de cada clube; jogos de 1991 e de 2007 a 2026);",
    "Futebol Nacional (futebolnacional.com.br; D-60) em 1982-1984, 1987 e 2024-2026 (sem página) e em 2023 (a página tem",
    "menos de 90% dos jogos dele), as datas que faltam em 1999 e 2000, e o resumo da competição (campeão e vice); Wikipédia",
    "em português (artigo \"Campeonato Rondoniense de Futebol\": campeão e vice).",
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
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-ro1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
