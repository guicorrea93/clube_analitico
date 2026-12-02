"""Textos do relatório do Campeonato Mato-Grossense (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-mt-1/importar.py`. Pacote em `data/coleta/bra-mt-1/pacote/`. Mesmo código do Paraense",
    "(`docs/coleta/bra-pa-1.md`), com as fontes de Mato Grosso.",
    "",
    "**Temporadas:** 1936 a 2026, 88 edições (escopo aprovado pelo Guilherme em 02/12/2026). De 1936 a 1978 o estado ainda",
    "não estava dividido (Operário e Comercial de Campo Grande jogam aqui). Ficam de fora 1929 (não oficial), 1939, 1940 e",
    "1946 (não disputados pela RSSSF Brasil) e 2027 (começa em 2027). 1944 entra sem campeão (jogo decisivo abandonado).",
    "Edições sem página da RSSSF (ou com uns poucos jogos soltos) e sem jogos no ogol entram só com campeão e vice.",
    "",
    "**Fontes:** RSSSF Brasil (`tablesfq/mt{ano}.htm`: jogos, fases, datas, autores e tabelas, do livro \"História do",
    "Campeonato Matogrossense 1936-2018\"; `mtcamp.htm`: campeão de cada ano); ogol (calendário de cada edição, jogos de",
    "2003 em diante, e o código de cada clube); Wikipédia em português (artigo \"Campeonato Mato-Grossense de Futebol\":",
    "campeão e vice de 1943 em diante, segunda fonte do campeão e fonte do vice).",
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
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-mt1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
