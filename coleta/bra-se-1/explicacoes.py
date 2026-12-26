"""Textos do relatório do Campeonato Sergipano (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-se-1/importar.py`. Pacote em `data/coleta/bra-se-1/pacote/`. Mesmo código do Maranhense",
    "(`docs/coleta/bra-ma-1.md`, que veio do Paraibano e do Potiguar), com as fontes de Sergipe.",
    "",
    "**Temporadas:** 1918 a 2026, 103 edições (escopo aprovado pelo Guilherme em 22/12/2026). Ficam de fora 1919, 1925, 1926,",
    "1930, 1931 e 1938 (não disputados) e 2027. Título dividido em 1982 (Itabaiana e Sergipe); 2000: Sergipe, com nota. Edições",
    "sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional entram só com campeão e vice (24).",
    "",
    "**Fontes:** RSSSF Brasil (`tablessz/se{ano}.htm`: 1918, 1943-1954, 1956-1961 e 1972-2026: jogos, fases, datas, autores e",
    "tabelas); ogol (calendário de cada edição e o código de cada clube; jogos de 2001 a 2026); Futebol Nacional",
    "(futebolnacional.com.br; D-60) na final de 1955 e em 1968-1971, que não têm página na RSSSF (edicoes.FUTEBOL_NACIONAL), e o resumo da",
    "competição (campeão e vice); Wikipédia em português (artigo \"Campeonato Sergipano de Futebol\": campeão e vice).",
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
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-se1-<nome>\". Nunca com o nome exato de outro clube.",
    "- **Pirambu (ogol 15728):** um clube só (D-29 a: mudança de cidade = mesmo clube), com as cidades de cada época",
    "  (Wikipédia pt \"Olímpico Pirambu Futebol Clube\"; BRSE1-012): Siqueira Campos FC (1931), Olímpico FC (1939) de",
    "  Aracaju até 1995 e em 2000; Itabi em 1996; Carmópolis e, no meio do torneio, Lagarto em 1997; Pirambu desde 2006.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
