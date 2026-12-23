"""Textos do relatório do Campeonato Sul-Mato-Grossense (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-ms-1/importar.py`. Pacote em `data/coleta/bra-ms-1/pacote/`. Mesmo código do Sergipano",
    "(`docs/coleta/bra-se-1.md`, que veio do Maranhense e do Paraibano), com as fontes de Mato Grosso do Sul.",
    "",
    "**Temporadas:** 1979 a 2026, 48 edições (escopo aprovado pelo Guilherme em 22/12/2026). O campeonato começa com a divisão",
    "do estado (1979); antes, os clubes de Mato Grosso do Sul jogavam o Mato-Grossense (`bra-mt-1`). Fica de fora 2027.",
    "Nenhum título dividido. Edições sem jogos em nenhuma fonte entram só com campeão e vice (7: 1984, 1986, 1989-1993).",
    "",
    "**Fontes:** RSSSF Brasil (`tablesfq/ms{ano}.htm`: 1979-1983, 1985, 1987, 1988 e 1994-2024: jogos, fases, datas, autores",
    "e tabelas; o site estava fora do ar em 22/12/2026 e as páginas vieram do Internet Archive, iguais às do site); ogol (calendário de cada",
    "edição e o código de cada clube; jogos de 2008 a 2026); Futebol Nacional (futebolnacional.com.br; D-60) em 1998, 2020 e",
    "2023 (a página tem menos de 90% dos jogos dele) e em 2025 (sem página), e o resumo da competição (campeão e vice);",
    "Wikipédia em português (artigo \"Campeonato Sul-Mato-Grossense de Futebol\": campeão e vice).",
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
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-ms1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
