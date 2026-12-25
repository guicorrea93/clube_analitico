"""Correções e explicações da coleta do 3º nível venezuelano (ven-3), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_PARCIAL = ("a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros "
            "com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra "
            "fonte com os jogos)")
EXPLICACOES: dict[str, list[str]] = {
    "2000/01": ["O campeão \"Caracas FC B\" é o time B do Caracas FC (\"Caracas FC (reservas)\")."],
    "2004/05": ["Sem campeão único: a fase final teve cinco grupos (por zona) e os cinco vencedores subiram (RSSSF e "
                "Wikipédia). A RSSSF dá a primeira fase (grupos por zona) e a \"Final Phase\" (a segunda fase); os grupos são "
                "numerados por zona (\"Group 1\", \"Group 2\") e ficam sem nome no pacote.",
                "FA San Cristóbal e Zulia FC: a tabela do Grupo 2 da Zona Ocidental dá 1 gol a mais a um e a menos ao outro "
                "do que os jogos da página (sem nota)."],
    "2005/06": ["O \"Trujillanos FC\" dos Aspirantes é o time B (o Trujillanos jogou a 1ª divisão em 2005/06)."],
    "2011/12": ["O \"Torneo Permanencia 2012\" (2º semestre) decidiu quem ficou na Segunda unificada de 2012/13: entra como "
                "a fase \"Permanencia\" da edição.",
                "A tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol em cinco clubes "
                "(Pellícanos, CALH, Caracas FC B, Estrella Roja, Valencia SC; sem outra fonte com os jogos)."],
    "2012/13": ["Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o \"Clasificatorio 2012\" e o Clausura; " + _PARCIAL + "."],
    "2013/14": ["Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o \"Clasificatorio 2013\" (só as tabelas, sem os "
                "jogos) e a \"Nivelación 2014\"; " + _PARCIAL + ". O \"UCV FC\" é o time B da Universidad Central (o time "
                "principal jogou a 2ª divisão em 2013/14)."],
    "2014/15": ["Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o \"Clasificatorio 2014\" e a \"Nivelación "
                "2015\"; " + _PARCIAL + "."],
    "2015": ["Torneo de Adecuación (semestre de transição): sem campeão único; a página só tem as tabelas dos grupos, sem os "
             "jogos."],
    "2016": ["Fase de grupos (Apertura e Clausura) e quadrangulares pela Wikipédia, final pela RSSSF; " + _PARCIAL + "."],
    "2017": ["Fase de grupos (Apertura e Clausura) e quadrangulares pela Wikipédia, final pela RSSSF; " + _PARCIAL + ". "
             "Zulia FC, Yaracuy FC, Monagas SC, Deportivo La Guaira, Metropolitanos, Carabobo FC e Deportivo Anzoátegui "
             "sem o \"B\" são os times B (o principal jogou a 1ª ou a 2ª divisão em 2017)."],
    "2018": ["Fase de grupos (Apertura) e quadrangulares pela Wikipédia, final pela RSSSF; " + _PARCIAL + ". Zulia FC, "
             "Deportivo La Guaira e Caracas FC sem o \"B\" são os times B."],
    "2019": ["A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; a RSSSF só dá a final (Fundación Lara Deportiva x "
             "Minervén). A lista da Wikipédia dá a Academia Rey campeã; a RSSSF e a página da temporada, a Fundación Lara "
             "Deportiva: fica a RSSSF."],
    "2023": ["A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; entram as quartas, as semifinais e a final da "
             "RSSSF."],
    "2024": ["A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; entram as quartas, as semifinais e a final da "
             "RSSSF."],
    "2026": ["Só o campeão e o vice, pela lista do artigo \"Tercera División de Venezuela\" da Wikipédia em espanhol (sem "
             "página da temporada; a lista da RSSSF vai até 2024). A mesma lista repete em 2025 o campeão e o vice de 2024 "
             "(Parcell e Guárico): 2025 fica de fora."],
}


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "1.Minasoro FC                  14 10  4  2 28-11 32  [El Callao]":
        "venez09:1733: V+E+D (10+4+2 = 16) diferente de J (14) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "4.CHV Aragua                    6   1  1  4   - 3    4":
        "venez2016:1350: linha de tabela sem as colunas V-E-D (só J, gols e pontos): formato que o leitor não "
        "lê",
}
