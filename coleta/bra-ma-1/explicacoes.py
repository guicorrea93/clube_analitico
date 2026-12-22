"""Textos do relatório do Campeonato Maranhense (1ª divisão) que não saem do código: introdução, explicações de cada
temporada e o fim."""

INTRO = [
    "Gerado por `python coleta/bra-ma-1/importar.py`. Pacote em `data/coleta/bra-ma-1/pacote/`. Mesmo código do Paraibano",
    "(`docs/coleta/bra-pb-1.md`, que veio do Potiguar e do Baiano), com as fontes do Maranhão.",
    "",
    "**Temporadas:** 1918 a 2026, 105 edições (escopo aprovado pelo Guilherme em 16/12/2026). Ficam de fora 1929, 1936 e",
    "1939 (não disputados), 1931 (suspenso) e 2027. Edições sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional",
    "entram só com campeão e vice (36).",
    "",
    "**Fontes:** RSSSF Brasil (`tablesfq/ma{ano}.htm`, 63 páginas de 1919 a 2026: jogos, fases, datas, autores e tabelas);",
    "ogol (calendário de cada edição e o código de cada clube; jogos de 2000 a 2026); Futebol Nacional (futebolnacional.com.br;",
    "D-60) em 1920, 1933, 1935 e 1967, que não têm página na RSSSF (edicoes.FUTEBOL_NACIONAL), e o resumo da competição",
    "(campeão e vice); Wikipédia em português (artigo \"Campeonato Maranhense de Futebol\": campeão e vice, segunda fonte).",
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
    "- Clube que o ogol não tem entra pela RSSSF, com código \"rs-ma1-<nome>\". Nunca com o nome exato de outro clube.",
    "",
    "## O que não deu para coletar",
    "",
    "- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).",
    "- **Autores dos gols:** só entram quando a soma bate com o placar.",
    "- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;",
    "  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.",
]
