"""Textos do relatório do Campeonato Piauiense (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-pi-1/importar.py`. Pacote em `data/coleta/bra-pi-1/pacote/`. Mesmo código do Rondoniense",
    "(`docs/coleta/bra-ro-1.md`, que veio do Sul-Mato-Grossense e do Sergipano), com as fontes do Piauí.",
    "",
    "**Temporadas:** 1916 a 2026, 128 edições (escopo aprovado pelo Guilherme em 22/12/2026): as 86 da Federação (1941-2026)",
    "e as 42 das ligas de cidade de 1916-1940, uma edição por liga, com a sigla da liga na temporada (\"1918 LSP\", de",
    "Parnaíba; \"1918 DPET\", de Teresina), só com o campeão. Ficam de fora os anos sem campeão conhecido em Parnaíba (1920,",
    "1923, 1932-1934 e 1936) e 2027. Título dividido em 1975 (River e Tiradentes). Edições sem jogos em nenhuma fonte entram",
    "só com campeão e vice (as 42 das ligas e 28 da Federação, com 1982, só 3 jogos).",
    "",
    "**Fontes:** RSSSF Brasil (`tablesfq/pi{ano}.htm`: jogos, fases, datas, autores e tabelas; o site ficou fora do ar em",
    "22/12/2026 e as páginas vieram do Internet Archive, `rsssfbrasil/origem.json`, iguais às do site); ogol (calendário de cada edição e o código",
    "de cada clube; jogos de 2000 a 2026; 2025 só nele); Futebol Nacional (futebolnacional.com.br; D-60) em 1950 (sem",
    "página) e em 1978, 1980 e 2022 (a página tem menos de 90% dos jogos dele), as datas que faltam e o resumo da competição",
    "(campeão e vice); Wikipédia em português (artigo \"Campeonato Piauiense de Futebol\": campeão, vice e a lista de",
    "artilheiros, a 2ª fonte da lista da RSSSF: só fica o artilheiro que as duas dão, D-75); Campeões do Futebol e Bola n@",
    "Área (vices e placares que a revisão conferiu).",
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
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-pi1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
