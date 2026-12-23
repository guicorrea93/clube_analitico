"""Textos do relatório do Campeonato Amapaense (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-ap-1/importar.py`. Pacote em `data/coleta/bra-ap-1/pacote/`. Mesmo código do",
    "Acreano (`docs/coleta/bra-ac-1.md`, que veio do Rondoniense, do Sul-Mato-Grossense e do Sergipano), com as fontes do",
    "Amapá.",
    "",
    "**Temporadas:** 1944 a 2026, 81 edições (escopo aprovado pelo Guilherme em 22/12/2026, versão 2, com a RSSSF).",
    "1944-1990 é a era amadora (46 edições); profissional desde 1991 (35). Ficam de fora 1949 (a Wikipédia, pelo site da",
    "federação, diz \"Não disputado\"; a RSSSF e o Futebol Nacional dão o Macapá), 1996 (não disputado nas três fontes) e",
    "2027. 1972: Santana campeão e São José vice (a Wikipédia e o Futebol Nacional; a RSSSF dá título dividido), com nota.",
    "Edições sem jogos em nenhuma fonte entram só com campeão e vice (32), e também as de 3 a 9 jogos no Futebol Nacional",
    "sem a final (1963, 1972, 1977, 1988 e 1989): 37 só com o pódio.",
    "",
    "**Fontes:** RSSSF Brasil (`tablesae/ap{ano}.htm`: 1944, 1973, 1975, 1976, 1985, 1991-1995, 1997-2009, 2011,",
    "2013-2020, 2022, 2023 e 2026: jogos, fases, datas, autores e tabelas; `apcamp.htm` e `aptops.htm`, a lista de",
    "campeões e a de artilheiros; todas do site); ogol (calendário de 2012 a 2026 e o código de cada clube; antes de 2012 o",
    "calendário do ogol é vazio); Futebol Nacional (futebolnacional.com.br; D-60) em 1962, 1964 e 2025 (sem página) e em",
    "1965, 1974, 2010, 2012, 2021 e 2024 (a página tem menos de 90% dos jogos dele) e o resumo da competição (campeão e",
    "vice); Wikipédia em português (artigo \"Campeonato Amapaense de Futebol\", tabelas \"Fase amadora\" e \"Fase",
    "profissional\": campeão e vice).",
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
    "- Clube que o ogol não tem entra pela RSSSF (ou pelo Futebol Nacional), com código \"rs-ap1-<nome>\". Nunca com o nome",
    "  exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
