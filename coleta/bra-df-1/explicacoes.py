"""Textos do relatório do Campeonato Brasiliense (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-df-1/importar.py`. Pacote em `data/coleta/bra-df-1/pacote/`. Mesmo código do Sergipano",
    "(`docs/coleta/bra-se-1.md`, que veio do Maranhense e do Paraibano), com as fontes do Distrito Federal.",
    "",
    "**Temporadas:** 1959 a 2026, 71 edições (escopo aprovado pelo Guilherme em 22/12/2026). Em 1964, 1965 e 1966 houve dois",
    "campeonatos, um amador e um profissional: o amador é a edição \"<ano> Amador\", só com campeão e vice. Fica de fora 2027.",
    "Edições sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional entram só com campeão e vice.",
    "",
    "**Fontes:** RSSSF Brasil (`tablesae/df{ano}.htm`: jogos, fases, datas, autores e tabelas); ogol (calendário de cada",
    "edição e o código de cada clube; jogos de 2001 a 2026); Futebol Nacional (futebolnacional.com.br; D-60) em 1959, 2013,",
    "2016 e 2022, em que a página da RSSSF tem menos de 90% dos jogos dele (edicoes.FUTEBOL_NACIONAL), e o resumo da",
    "competição (campeão e vice); Wikipédia em português (artigo \"Campeonato Brasiliense de Futebol\": campeão e vice).",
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
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-df1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
