"""Correções e explicações da coleta da 2ª divisão colombiana (col-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {
    ("2001", "col01:1334"): {"gm": 2, "gv": 0, "esp": "awd",
                             "motivo": "abandonado aos 40' com 2-0 para o Unión Magdalena (5 expulsos do Cúcuta) e dado 2-0 "
                                       "(\"apparently awarded 2-0\", RSSSF); a tabela da página conta a vitória de 2-0"},
}
_RECLAS = "reclassificação (soma da Copa Concasa I e II, com bônus), não é tabela de uma fase"
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1995/96", "col96:1360"): _RECLAS, ("1995/96", "col96:1365"): _RECLAS,
    ("1995", "col95:65"): "é a tabela do hexagonal final, quebrada em duas pela linha \"3 Alianza Llanos\" (sem ponto); a mesma "
                          "tabela está na página da Wikipédia (wiki-es_1995:923), que entra na conferência",
    ("1995", "col95:68"): "segunda metade da tabela do hexagonal final (ver col95:65)",
}
_TAB_WIKI = "a tabela da Wikipédia em espanhol não bate com os resultados da própria página"
EXPLICACOES: dict[str, list[str]] = {
    "1991": [f"Divergências de 1 gol ou de um resultado em 4 linhas: {_TAB_WIKI} (sem outra fonte com os jogos)."],
    "1992": [f"Copa Concasa II: {_TAB_WIKI} (ex.: pelos 12 jogos listados, o Alianza Llanos fez 8-3-1; a tabela dá 6-5-1). "
             "Na Concasa I, diferenças de 1 a 2 gols. Sem outra fonte com os jogos."],
    "1995": [f"Diferenças de gols nos grupos e no hexagonal final: {_TAB_WIKI}; a tabela do hexagonal é a mesma na RSSSF "
             "(col95:65), então o erro está nos placares da Wikipédia. Sem outra fonte com os jogos."],
    "1995/96": ["A página da RSSSF traz 10 das 13 datas da Copa Concasa I (faltam 21 jogos), 23 dos 24 jogos dos "
                "quadrangulares e 4 dos 12 do quadrangular final; a Wikipédia não tem os jogos desta temporada. As linhas "
                "que não fecham vêm desses jogos que faltam."],
    "1996/97": ["Copa Concasa I: a página da RSSSF dá alguns jogos sem placar (\"Unk\", só o resultado: \"draw\", \"home "
                "win\") e eles ficam de fora; a Copa Concasa II e a fase de playoff só têm tabelas, e os playoffs do título "
                "têm só 2 jogos (\"Further results unknown\"). A Wikipédia não tem os jogos desta temporada."],
    "1997": [f"Diferenças de 1 a 3 gols no hexagonal: {_TAB_WIKI}."],
    "1999": ["Quadrangulares semifinais: a página da Wikipédia traz 21 dos 24 jogos (faltam jogos do grupo A); a fase regular "
             "não tem jogos em nenhuma fonte (só os quadrangulares e o quadrangular final)."],
    "2000": ["Girardot FC x El Cóndor (col00:1165): a página da RSSSF diz que a vitória de 0-2 dada ao El Cóndor foi anulada "
             "(\"temporary award ... revoked\") e fica o 1-0 do campo; a tabela da página ainda conta o 0-2."],
    "2002": ["Grupo Sul: a página da RSSSF tem 4 jogos por rodada para 10 clubes (falta um por rodada); a tabela dá 9 jogos ao "
             "Deportivo Pereira B (a página tem 8) e 8 ao El Cerrito (a página tem 9). Grupos Norte e Centro com rodadas "
             "incompletas pelo mesmo motivo. O vice da lista da RSSSF é o Deportes Tolima B (finalista); a Wikipédia dá a "
             "Alianza Petrolera, porque separa o título da Primera B do torneio de reservas: fica a Alianza Petrolera (D-57 a), "
             "com o Tolima B na nota."],
    "2008": ["Copa Premier I, quadrangulares: diferença de 1 gol entre Leones FC (Deportivo Rionegro) e Valledupar FC num "
             "jogo da página da RSSSF."],
    "2011": [f"Apertura: diferença de gols em 3 linhas (Academia, Centauros x Unión Magdalena): {_TAB_WIKI} e da RSSSF "
             "(a tabela col2011 é igual à da Wikipédia).",
             "Datas (D-228 e a coluna \"Día\" da Wikipédia, 25/12/2026): o título de cada rodada dá só o intervalo (\"Fecha 1 - "
             "28 al 30 de enero de 2011\") e a coluna \"Día\" de cada jogo dá o dia da semana (\"vie\", \"sab\", \"dom\", "
             "com rowspan). Dentro do intervalo de uma rodada (2 a 4 dias seguidos), cada dia da semana cai num dia só: o "
             "dia da semana dá a data exata (212 jogos). Quando a coluna traz dia e mês (\"16/3\"), é jogo adiado ou "
             "antecipado e vale essa data, também nas rodadas de data única (13 jogos; antes 6 ficavam sem data e 7 com a data "
             "da rodada). Com mais de um dia possível ou sem o dia na linha, o jogo ficaria sem data, com o intervalo: "
             "nenhum caso em 2011 (ler_rsssf.dia_pela_coluna)."],
    "2012": ["Finalización, quadrangular B: falta na Wikipédia um jogo (Alianza Petrolera x Atlético Bucaramanga); a RSSSF "
             f"só tem as tabelas. Fase regular do Finalización: {_TAB_WIKI} (um resultado)."],
    "2013": [f"Diferenças de 1 ou 2 gols em 5 linhas: {_TAB_WIKI}."],
    "2015": [f"Diferenças de gols em 2 linhas: {_TAB_WIKI}."],
    "2016": ["A linha do Universitario de Popayán na tabela da Wikipédia não soma (14+7+10 = 31 para 32 jogos; no "
             "quadrangular, 0+3+2 = 5 para 6): o erro é da tabela."],
    "2018": ["A linha do Barranquilla FC na tabela da Wikipédia dá 9 vitórias e 10 empates com os mesmos gols dos jogos "
             "(que dão 8 e 11): o erro é da tabela."],
    "2020": ["As linhas do Real San Andrés e do Tigres na tabela da Wikipédia não somam (6+2+8 = 16 e 2+6+10 = 18 para 17 "
             "jogos): o erro é da tabela."],
    "2021-I": ["A Wikipédia dá o título da 2021-I ao Atlético Huila, que ganhou a final extra contra o Deportes Quindío "
               "(campeão do torneio); a lista da RSSSF e o escopo dão o título ao Quindío, e a final extra entra como "
               "\"Desempate do título (final extra)\"."],
    "2025-I": ["D-48 (04/12/2026): 2025 em duas edições, como 2021. A RSSSF (col2champ) dá um título só, do Jaguares, com o "
               "Cúcuta Deportivo de vice; a Dimayor e a Wikipédia dão dois campeões: Jaguares no Apertura (0-0 e 3-0 contra o "
               "Patriotas Boyacá) e Cúcuta no Finalización (contra o Real Cundinamarca). A grande final não foi jogada."],
    "2025-II": ["D-48 (04/12/2026): o Finalización de 2025 é edição à parte; campeão Cúcuta Deportivo (final contra o Real "
                "Cundinamarca, 3-2 nos pênaltis)."],
}


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "4.Deportivo Rionegro   6  1  0  4   5-12   3":
        "col00:1657: V+E+D (1+0+4 = 5) diferente de J (6) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "3       Alianza Llanos   10   5   2   3   15  15    17    1.0    18.0":
        "col95:67: tabela com bônus e total decimais e a posição sem ponto: formato que o leitor não lê; fica "
        "fora da conferência",
    "7.      Bello           14      3       5       5       11      15      14":
        "col96:1341: V+E+D (3+5+5 = 13) diferente de J (14) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "5.      Girardot        28      12      8       6       37      33      44":
        "col96:1364: V+E+D (12+8+6 = 26) diferente de J (28) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "Cordoba       Unk Cartagena     [draw; reported as 2-1]":
        "col97:1256: resultado desconhecido na página (\"Unk\"): fica fora",
    "Pasto         Unk Huila        [draw; reported as 1-0]":
        "col97:1357: resultado desconhecido na página (\"Unk\"): fica fora",
}
