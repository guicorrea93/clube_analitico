"""Textos do relatório do Campeonato Tocantinense (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-to-1/importar.py`. Pacote em `data/coleta/bra-to-1/pacote/`. Mesmo código do",
    "Acreano (`docs/coleta/bra-ac-1.md`, que veio do Rondoniense, do Sul-Mato-Grossense e do Sergipano), com as fontes do",
    "Tocantins.",
    "",
    "**Temporadas:** 1993 a 2026, 34 edições (escopo aprovado pelo Guilherme em 22/12/2026, versão 2, com a RSSSF): as",
    "edições profissionais, que a Federação Tocantinense reconhece. Ficam de fora as 4 amadoras de 1989-1992 (as três fontes",
    "dizem que a federação não as reconhece), a \"Tocantins Cup\" de 1997 (outro torneio, na mesma página da RSSSF) e 2027.",
    "Nenhum título dividido; nenhuma edição só com o pódio.",
    "",
    "**Fontes:** RSSSF Brasil (`tablessz/to{ano}.htm`: 1993-2008, 2010-2023 e 2026: jogos, fases, datas, autores e tabelas;",
    "baixadas do site em 22/12/2026, na pesquisa do escopo; a lista de artilheiros, `totops.htm`, é a cópia do Internet",
    "Archive, com o site fora do ar em 23/12, `rsssfbrasil/origem.json`); ogol (calendário de cada edição e o código de cada",
    "clube; jogos de 2008 a 2026); Futebol Nacional (futebolnacional.com.br; D-60) em 2009 e 2024 (a página tem menos de 90%",
    "dos jogos dele) e 2025 (sem página), as datas que faltam e o resumo da competição (campeão e vice); Wikipédia em",
    "português (\"Predefinição:Campeões do Campeonato Tocantinense de Futebol\": campeão e vice).",
    "",
    "**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,",
    "fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória",
    "sem gols (decisão D-15), também os resultados dados fora de campo (1999: os 4 jogos contra o Paraíso excluído). Autores",
    "dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db` ou nos outros pacotes usa o mesmo",
    "nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).",
]

# temporada -> explicações conferidas à mão (contexto das ocorrências listadas logo abaixo de cada temporada)
EXPLICACOES: dict[str, list[str]] = {
    "1993": ["Vice: o Intercap, pela tabela da página (2º, 18 pontos) e pelo Futebol Nacional; a Wikipédia dá o Gurupi, "
             "6º na tabela (importar.VICE_PELA_TABELA)."],
    "1999": ["O Paraíso EC (clube próprio, \"Paraíso EC (1999)\", decisão do Guilherme de 22/12/2026) foi excluído depois de "
             "17/10; os 4 jogos que faltavam, que a página dá como 1-0 para o adversário, entram como W.O. sem gols (D-15): "
             "por isso as duas tabelas da página não fecham nos gols (1 gol a mais para cada adversário e 4 sofridos a mais "
             "para o Paraíso)."],
    "2006": ["O W.O. do Tocantinópolis contra o Colinas (17/06) a página conta como 1-0; aqui é vitória sem gols (D-15). A "
             "\"Overall table\" da página não soma as duas finais (18 jogos para o Araguaína e o Tocantinópolis; as fontes "
             "trazem 20)."],
    "2015": ["O calendário do ogol dá o Tocantins FC (Palmas); a página da RSSSF e o Futebol Nacional dão o Tocantins EC, de "
             "Miracema, que fica (importar.CORRIGE_OGOL)."],
    "2018": ["O Paraíso foi excluído do campeonato: os 5 W.O. a página conta como 3-0; aqui são vitórias sem gols (D-15). As "
             "datas deles são as da página e do Futebol Nacional (o ogol dá outras; datas_corrigidas.csv)."],
    "2023": ["O Palmas desistiu antes do começo: os 7 W.O. a página conta como 3-0; aqui são vitórias sem gols (D-15), por "
             "isso as três tabelas não fecham nos gols."],
}

FIM = [
    "## Identidade dos clubes",
    "",
    "- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.",
    "- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).",
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-to1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
