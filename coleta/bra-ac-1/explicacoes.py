"""Textos do relatório do Campeonato Acreano (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-ac-1/importar.py`. Pacote em `data/coleta/bra-ac-1/pacote/`. Mesmo código do",
    "Rondoniense (`docs/coleta/bra-ro-1.md`, que veio do Sul-Mato-Grossense e do Sergipano), com as fontes do Acre.",
    "",
    "**Temporadas:** 1919 a 2026, 98 edições em 96 anos (escopo aprovado pelo Guilherme em 22/12/2026). 1919-1988 é a era",
    "amadora (1919 e 1920, o Campeonato Riobranquense, que entra com nota: o Futebol Nacional não o considera oficial; a",
    "RSSSF e a Wikipédia o contam); profissional desde 1989. 1962 tem duas edições, \"1962 Territorial\" (o último",
    "campeonato do Território) e \"1962 Estadual\" (o primeiro do Estado). Ficam de fora 1922-1927 e 1931-1934 (não",
    "disputados), 1929 (só a Wikipédia dá um campeão) e 2027. Nenhum título dividido; 1978 com o Juventus (as três listas;",
    "a página de 1978 da RSSSF, de 2010, dá o Rio Branco por decisão fora de campo). Edições sem jogos em nenhuma fonte",
    "entram só com campeão e vice (42).",
    "",
    "**Fontes:** RSSSF Brasil (`tablesae/ac{ano}.htm`: 1921, 1930, 1946-1949, 1951, 1957, 1973, 1976, 1978, 1980, 1984,",
    "1988-2024 e 2026: jogos, fases, datas, autores e tabelas; o site caiu e voltou várias vezes em 22/12/2026, e as páginas",
    "que não vieram dele são as cópias do Internet Archive, `rsssfbrasil/origem.json`); ogol (calendário de cada edição e o",
    "código de cada clube; jogos de 2002 a 2026: o calendário de 2001 não é o do campeonato e fica de fora, importar.OGOL_FORA);",
    "Futebol Nacional (futebolnacional.com.br; D-60) em 1919, 1920, 1950, 1958 e 2025 (sem página) e em 1978, 1993, 2009,",
    "2016, 2022 e 2024 (a página tem menos de 90% dos jogos dele), as datas que faltam",
    "e o resumo da competição (campeão e vice); Wikipédia em português (artigo \"Campeonato Acriano de Futebol\": campeão",
    "e vice).",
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
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-ac1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
