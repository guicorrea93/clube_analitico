"""Correções e explicações da coleta da 1ª divisão paraguaia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
_NOTA05 = "nota quebrada em três linhas (o fim dela ia para o jogo seguinte e o placar de campo para os autores) (PY-029)"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("para89", 15): ("33-50  (74-35)  19 12  2", "33  19 12 2  74-35  50", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 17): ("33-44  (56-28)  17 10  6", "33  17 10 6  56-28  44", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 18): ("33-40  (52-33)  16  8  9", "33  16 8 9  52-33  40", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 19): ("33-36  (51-49)   9 18  6", "33  9 18 6  51-49  36", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 20): ("33-35  (45-45)  11 13  9", "33  11 13 9  45-45  35", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 21): ("33-34  (49-45)  10 14  9", "33  10 14 9  49-45  34", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 22): ("33-31  (48-46)  10 11 12", "33  10 11 12  48-46  31", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 23): ("33-29  (27-36)   7 15 11", "33  7 15 11  27-36  29", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 24): ("33-28  (42-49)   9 10 14", "33  9 10 14  42-49  28", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 25): ("33-25  (34-48)   6 13 14", "33  6 13 14  34-48  25", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 26): ("33-25  (36-53)   5 15 13", "33  5 15 13  36-53  25", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para89", 28): ("33-19  (38-69)   5  9 19", "33  5 9 19  38-69  19", "tabela final de 1989 no formato J-Pts (GP-GC) V E D: reescrita no formato padrão (PY-004)"),
    ("para2019", 943): ("Independiente  (Nanawa)", "Independiente Nanawa",
                        "Copa Paraguay 2019 (par-copa): os dois espaços antes do parêntese partiam o nome do mandante"),
    ("para05", 572): ("[awarded to Libertad; originally", "[awarded to Libertad; originally 2-1, Gral. Caballero used suspended player]",
                      _NOTA05),
    ("para05", 573): ("]      2-1, Gral. Caballero", "]", _NOTA05),
    ("para05", 574): ("used suspended player]", "", _NOTA05),
}
CORRIGE: dict[tuple[str, str], dict] = {
    **{("1981", f"para81:{n}"): {"fase": f, "motivo": "decisão do 1º turno (dava vaga na final do ano), não a final do "
                                                     "campeonato (PY-008)"}
       for n, f in ((118, "Semifinal do 1º turno"), (119, "Semifinal do 1º turno"), (122, "Final do 1º turno"))},
    ("2005", "para05:572"): {"esp": "wo_v", "gm": 2, "gv": 1, "motivo": "General Caballero 2-1 em campo; pontos para o Libertad "
                                                                  "(jogador suspenso); a tabela conta os gols de campo (PY-029)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1935": ['artilheiro pela lista da RSSSF (paratops); '
             'Pedro Osorio (Cerro Porteño) com 18 gols; a Wikipédia em espanhol dá 17. Sem 3ª fonte: fica a RSSSF (PY-019)'],
    "1962": ['artilheiro pela lista da RSSSF (paratops); '
             'Cecilio Martínez (Nacional) com 19 gols; a página do ano na RSSSF dá 18 e a Wikipédia em espanhol, 17 pelo Libertad (ela troca clube e gols com 1963). Três números diferentes: fica a lista da RSSSF (PY-019)'],
    "1963": ['artilheiro pela lista da RSSSF (paratops); '
             'Juan Cabañas (Libertad) com 17 gols; a Wikipédia em espanhol dá 19 pelo Nacional (troca clube e gols com 1962). Fica a RSSSF (PY-019)'],
    "1967": ['artilheiro pela lista da RSSSF (paratops); '
             'Sebastián Fleitas (Libertad) com 18 gols, como a Wikipédia em espanhol; a página do ano na RSSSF dá 16 (PY-019)'],
    "1970": ['artilheiro pela lista da RSSSF (paratops); '
             'Saturnino Arrúa (Cerro Porteño) com 19 gols; a Wikipédia em espanhol dá 11. Fica a RSSSF (PY-019)'],
    "2003": ['artilheiro pela lista da RSSSF (paratops); '
             'Erwin Ávalos (Cerro Porteño) com 17 gols; a Wikipédia em espanhol dá 16. Sem 3ª fonte: fica a RSSSF (PY-019)'],
}

# PY-012: rebaixados de cada ano pelas notas das páginas da RSSSF ("Relegated: ...", "relegated on points average", tabela de
# promedios); vão para a última edição do ano (o Clausura de 2008 em diante). O importar.py só marca quem jogou o ano e não
# joga a 1ª divisão do ano seguinte (salva quem ganhou o desempate). Sem fonte: 2008 (a página não traz a tabela de promedios)
# e os anos antes de 1981.
REBAIXADOS: dict[int, tuple[list[str], str]] = {
    1981: (["Resistencia"], "para81:281"),
    1984: (["Atlético Tembetary"], "para84:75"),
    1985: (["River Plate de Asunción"], "para85:64"),
    1988: (["Nacional de Asunción"], "para88:99"),
    1990: (["Atlético Tembetary"], "para90:97"),
    1991: (["Sport Colombia"], "para91:98"),
    1994: (["River Plate de Asunción", "Sportivo Trinidense", "Guaraní de Coronel Oviedo", "Deportivo Boquerón", "12 de Octubre",
            "Cerro Porteño PF", "8 de Diciembre", "Pettirossi de Encarnación"],
           "para94:85-100 (os dois piores de Asunción e, pela reestruturação de 1995, mais seis)"),
    1995: (["Cerro Corá"], "para95:72"),
    1996: (["Deportivo Humaitá"], "para96:327"),
    1997: (["Atlético Tembetary", "Sport Colombia"], "para97:402"),
    1998: (["Nacional de Asunción", "Libertad"], "para98:432"),
    1999: (["Presidente Hayes", "Resistencia"], "para99:419"),
    2000: (["Universal de Encarnación"], "para00:754"),
    2002: (["Deportivo Recoleta"], "para02:550"),
    2003: (["Sportivo San Lorenzo"], "para03:575"),
    2004: (["Sport Colombia", "Sol de América"], "para04:626"),
    2005: (["General Caballero"], "para05:655"),
    2006: (["Fernando de la Mora"], "para06:800"),
    2007: (["Sportivo Trinidense"], "para07:745"),
    2009: (["2 de Mayo", "12 de Octubre"], "para09:930-931 (o 12 de Octubre foi ao desempate)"),
    2010: (["Sport Colombia", "Sportivo Trinidense"], "para2010:907-908"),
    2011: (["General Caballero", "3 de Febrero"], "para2011:845-846"),
    2012: (["Tacuary", "Independiente de Campo Grande"], "para2012:844-845"),
    2013: (["Cerro Porteño PF", "Sportivo Carapeguá"], "para2013:851"),
    2014: (["3 de Febrero", "12 de Octubre"], "para2014:866"),
    2015: (["Deportivo Santaní", "Sportivo San Lorenzo"], "para2015:889"),
    2016: (["River Plate de Asunción", "General Caballero"], "para2016:894"),
    2017: (["Sportivo Trinidense", "Independiente de Campo Grande", "Rubio Ñu"], "para2017:863 (Independiente e Rubio Ñu foram ao desempate)"),
    2018: (["Independiente de Campo Grande", "3 de Febrero"], "para2018:893"),
    2019: (["Deportivo Capiatá", "Deportivo Santaní"], "para2019:908"),
    2020: (["Sportivo San Lorenzo", "General Díaz"], "para2020:728"),
    2021: (["River Plate de Asunción"], "para2021:660"),
    2022: (["Sol de América", "12 de Octubre"], "para2022:881"),
    2023: (["Guaireña", "Resistencia"], "para2023:899"),
    2024: (["Sol de América", "Tacuary"], "para2024:851"),
    2025: (["General Caballero JLM", "Atlético Tembetary"], "para2025:858"),
}


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "1.Libertad            12  8  1/1  2  16-14  27":
        "para96:119: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Olimpia             12  9  0/0  3  29-15  27":
        "para96:120: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Guaraní             12  7  2/1  2  30-16  26":
        "para96:121: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Cerro Porteño       12  5  2/2  3  25-14  21":
        "para96:122: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "5.Sportivo Luqueño    12  6  0/3  3  27-21  21":
        "para96:123: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "6.Atlético Tembetary  12  5  2/1  4  20-23  20":
        "para96:124: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "7.Atlético Colegiales 12  4  3/2  3  15-16  20":
        "para96:125: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "8.Sol de América      12  4  2/2  4  16-16  18":
        "para96:126: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "9.Nacional            12  3  1/3  5  16-21  14":
        "para96:127: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "10.Presidente Hayes    12  3  1/2  6  14-24  13":
        "para96:128: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "11.Sport Colombia      12  2  2/1  7  16-23  11":
        "para96:129: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "12.Humaitá             12  1  3/1  7  13-24  10":
        "para96:130: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "13.San Lorenzo         12  1  1/1  9  13-23   6":
        "para96:131: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Olimpia              3  1  2/0  0   8- 2   9,5  (2,5)":
        "para96:162: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Guaraní              3  2  0/1  0   9- 2   9    (2)":
        "para96:163: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Tembetary            3  0  1/0  2   3-13   2,5  (0,5)":
        "para96:165: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Sol de América       3  0  0/2  1   3- 6   2    (0)":
        "para96:166: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Cerro Porteño        3  3  0/0  0   5- 1  10,5  (1,5)":
        "para96:177: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Sportivo Luqueño     3  2  0/0  1   6- 5   7    (1)":
        "para96:178: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Libertad             3  1  0/0  2   5- 5   6    (3)":
        "para96:180: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Atlético Colegiales  3  0  0/0  3   5-10   0    (0)":
        "para96:181: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Olimpia             12  9  3/0  0  34-12   33":
        "para96:316: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Guaraní             12  8  2/2  0  26-13   30":
        "para96:317: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Cerro Porteño       12  7  1/2  2  15- 4   25":
        "para96:318: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Sport Colombia      12  4  5/1  2  15-12   23":
        "para96:319: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "5.Sol de América      12  5  1/2  4  15-11   19":
        "para96:320: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "6.Libertad            12  4  3/1  4  12-16   19":
        "para96:321: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "7.Atlético Colegiales 12  4  2/2  4  14-14   18":
        "para96:322: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "8.Presidente Hayes    12  3  3/3  3  10-10   18":
        "para96:323: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "9.Atlético Tembetary  12  2  2/4  4   9-13   14":
        "para96:325: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "10.Nacional            12  1  2/3  6  13-15   10":
        "para96:326: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "11.Sportivo Luqueño    12  3  0/1  8  13-24   10":
        "para96:327: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "12.San Lorenzo         12  2  2/0  8  11-26   10":
        "para96:328: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "13.Humaitá             12  0  0/5  7  12-29    5   Relegated":
        "para96:329: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Olimpia              3  2  0/0  1   9- 4   9    (3)":
        "para96:365: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Sport Colombia       3  2  0/0  1   2- 1   7,5  (1,5)":
        "para96:366: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Libertad             3  2  0/0  1   7- 5   6,5  (0,5)":
        "para96:368: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Atlético Colegiales  3  0  0/0  3   2-10   0    (0)":
        "para96:369: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Guaraní              3  1  2/0  0   5- 4   9,5  (2,5)":
        "para96:373: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Cerro Porteño        3  0  2/1  0   5- 5   7    (2)":
        "para96:374: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Presidente Hayes     3  1  0/1  1   4- 4   4    (0)":
        "para96:376: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Sol de América       3  0  0/2  1   6- 7   3    (1)":
        "para96:377: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Olimpia                12  7  4/0  1  22- 7  29":
        "para97:17: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Olimpia                 3  2  0/0  1   5- 2   9    (3   BP)":
        "para97:177: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Sportivo Luqueño        3  2  0/0  1   7- 5   6":
        "para97:178: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Libertad                3  1  0/0  2   5- 9   4,5  (1,5 BP)":
        "para97:179: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Cerro Porteño          12  7  1/0  4  23-15  23":
        "para97:18: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Guaraní                 3  1  0/0  2   2- 3   3,5  (0,5 BP)":
        "para97:180: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Cerro Porteño           3  2  1/0  0   7- 4  10,5  (2,5 BP)":
        "para97:184: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Sol de América          3  1  1/0  1   4- 4   7    (2   BP)":
        "para97:185: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.San Lorenzo             3  1  0/1  1   4- 4   5    (1   BP)":
        "para97:186: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Presidente Hayes        3  0  0/1  2   1- 4   1":
        "para97:187: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Sol de América         12  6  0/2  4  11- 8  20":
        "para97:19: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Libertad               12  5  0/5  2  17-13  20":
        "para97:20: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "5.San Lorenzo            12  5  1/2  4  15-17  19":
        "para97:21: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "6.Guaraní                12  5  1/2  4  18-15  19":
        "para97:22: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "7.Presidente Hayes       12  4  3/0  5  13-17  18":
        "para97:23: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "8.Sportivo Luqueño       12  5  0/1  6  15-22  16":
        "para97:24: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Cerro Corá             12  8  1/2  1  22-11  28":
        "para97:243: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Guaraní                12  6  1/4  1  22-16  24":
        "para97:244: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.San Lorenzo            12  5  2/1  4  13-10  20":
        "para97:245: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Sportivo Luqueño       12  4  3/2  3  18-16  20":
        "para97:246: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "5.Olimpia                12  4  4/0  4  18-16  20":
        "para97:247: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "6.Atlético Colegiales    12  4  3/2  3  18-18  20":
        "para97:248: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "7.Cerro Porteño          12  4  1/4  3  15-13  18":
        "para97:249: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "8.Nacional               12  4  1/2  5  14-23  16  [*]":
        "para97:250: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "9.Atlético Tembetary     12  4  1/2  5  31-27  16  [*]":
        "para97:252: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "10.Sport Colombia         12  3  1/3  5  20-19  14":
        "para97:253: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "11.Presidente Hayes       12  3  2/1  6  13-18  14":
        "para97:254: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "12.Sol de América         12  3  1/1  7  11-15  12":
        "para97:255: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "13.Libertad               12  2  3/0  7   8-21  12":
        "para97:256: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "9.Nacional               12  3  2/3  4  16-21  16":
        "para97:26: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "10.Sport Colombia         12  2  3/3  4  17-15  15":
        "para97:27: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "11.Atlético Tembetary     12  4  1/1  6  14-16  15":
        "para97:28: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "12.Atlético Colegiales    12  3  2/0  7   9-15  13":
        "para97:29: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "13.Cerro Corá             12  2  2/1  7  15-24  11":
        "para97:30: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Sportivo Luqueño        3  3  0/0  0   9- 3  10,5  (1,5 BP)":
        "para97:411: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Guaraní                 3  1  1/0  1   5- 6   7,5  (2,5 BP)":
        "para97:412: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Nacional                3  1  0/1  1   7- 7   4    (0   BP)":
        "para97:413: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Cerro Porteño           3  0  0/0  3   6-11   0    (0   BP)":
        "para97:414: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Olimpia                 3  2  0/1  0   6- 2   8    (1   BP)":
        "para97:418: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Cerro Corá              3  1  1/0  1   4- 3   8    (3   BP)":
        "para97:419: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.San Lorenzo             3  1  0/1  1   2- 4   6    (2   BP)":
        "para97:420: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Atlético Colegiales     3  0  1/0  2   1- 4   2,5  (0,5 BP)":
        "para97:421: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
}
