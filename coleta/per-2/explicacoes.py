"""Correções e explicações da coleta da 2ª divisão peruana (per-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
_DATA_CIDADE = "linha com a data e a cidade antes do jogo (\"Dec 20   Lima   A - B   4-1\"): vai para o formato do leitor"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("peru98", 916): ("Dec 20   Lima     Deportivo Municipal - Hijos de Yurimaguas    4-1  [aet]",
                      "Deportivo Municipal   4-1   Hijos de Yurimaguas  [aet]", _DATA_CIDADE),
    ("peru98", 921): ("Dec 19  Lima      Deportivo Zúñiga - Virgen de Chapi           3-3  [aet, 5-6 pen]",
                      "Deportivo Zúñiga   3-3   Virgen de Chapi  [aet, 5-6 pen]", _DATA_CIDADE),
    # revisão de 23/12/2026 (item 7: linhas que o leitor não lia, agora avisadas pelo leitor comum)
    ("peru99", 1307): ("América Cochahuayco - Deportivo Pesquero    2-2 [aet, 3-4 pen]",
                       "América Cochahuayco   2-2   Deportivo Pesquero  [aet, 3-4 pen]",
                       "Promotion Playoff de 1999 no formato \"A - B   placar\" (como o de 1998): vai para o formato do leitor"),
    ("peru2025", 1598): ("niv. Cesar Vallejo      0-1 Dep. Moquegua", "Cesar Vallejo      0-1 Dep. Moquegua",
                         "PER2-015: ida do \"Second Place definition\" de 2025 [Nov 9] com \"niv.\" antes do mandante "
                         "(lixo da página; a volta, Dep. Moquegua 3-2 Cesar Vallejo, está na linha 1601): o jogo entra"),
    # RC5-398 (revisão de 29/12/2026): a nota do AELU x Somos Aduanas ("[awarded 2-0; abandoned at 1-1 when Somos protested
    # a penalty award to AELU]") quebra em três linhas e cai no meio do jogo seguinte e dos autores dele: a observação do
    # Deportivo Municipal 2-1 Sporting Cristal B saía com o resto da nota e um "]", e os gols dele ficavam sem autor. A nota
    # volta inteira para a linha do AELU
    ("peru05", 1351): ("[awarded 2-0; abandoned at",
                       "[awarded 2-0; abandoned at 1-1 when Somos protested a penalty award to AELU]",
                       "RC5-398: nota do W.O. AELU x Somos Aduanas quebrada em três linhas (1351 a 1353): fica inteira aqui"),
    ("peru05", 1352): ("Sporting Cristal B     1-1 when Somos protested", "Sporting Cristal B",
                       "RC5-398: pedaço da nota do AELU x Somos Aduanas (linha 1351) no fim do jogo seguinte"),
    ("peru05", 1353): ("[Italo Flores, Marco Portilla; Anghelo Vera]     a penalty award to AELU]",
                       "[Italo Flores, Marco Portilla; Anghelo Vera]",
                       "RC5-398: fim da nota do AELU x Somos Aduanas (linha 1351) depois dos autores do Deportivo Municipal 2-1 "
                       "Sporting Cristal B"),
    ("peru95", 540): ("22  16   5   2   37-17   50", "22  15   5   2   37-17   50",
                      "PER2-001: Deportivo Zúñiga com 16+5+2 = 23 jogos em 22 e 16×3+5 = 53 pontos em 50: são 15 vitórias "
                      "(15+5+2 = 22, 15×3+5 = 50); sem a troca a linha do vice some da tabela"),
    ("peru08", 1137): ("27  7  5 16  34-41  26", "27  7  5 15  34-41  26",
                       "América Cochahuayco com 7+5+16 = 28 jogos em 27; os 26 pontos (7×3+5) dão 15 derrotas"),
    ("peru08", 1400): ("27  7  5 16  34-41  26", "27  7  5 15  34-41  26",
                       "a mesma linha da tabela repetida na página (América Cochahuayco: 15 derrotas)"),
    ("peru08", 1140): ("27  4  8 16  16-40  17", "27  3  8 16  16-40  17",
                       "Universidad Técnica Cajamarca com 4+8+16 = 28 jogos em 27; os 17 pontos (3×3+8) dão 3 vitórias"),
    ("peru08", 1403): ("27  4  8 16  16-40  17", "27  3  8 16  16-40  17",
                       "a mesma linha da tabela repetida na página (Universidad Técnica Cajamarca: 3 vitórias)"),
    # parecer de 23/12/2026, parte 2b
    ("peru2011", 882): ("San Marcos    1-5  San Marcos", "San Marcos    1-5  U. America",
                        "PER2-016: a página dá \"San Marcos 1-5 San Marcos\" na fecha 24 (Liguillas); o adversário é o U América "
                        "FC: a tabela cruzada da Liguilla Descenso da Wikipédia em espanhol (\"Segunda División Peruana 2011\") "
                        "dá Univ. San Marcos 1-5 U América FC, e é o único jogo do San Marcos contra o U América que falta na "
                        "página (o outro é U. América 0-0 San Marcos, fecha 19)"),
    ("peru2010", 1202): ("Cobresol             1-1 Deportivo Coopsol", "Deportivo Coopsol    1-1 Cobresol",
                         "PER2-020: no 2º turno (29/08) o mando é do Deportivo Coopsol: o Cobresol já recebeu o Coopsol no 1º turno "
                         "(20/06, Cobresol 1-0 Deportivo Coopsol, mesma página) e ficava com 10 jogos em casa e 8 fora; o "
                         "calendário do transfermarkt (Liga 2, temporada 2009/10) dá 29/08/2010 Deportivo Coopsol 1-1 Cobresol"),
}
# linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o motivo (rsssf_sul.conferir_nao_lidas)
LINHAS_NAO_LIDAS: dict[str, str] = {
    "5.Atlético Minero (Huarochiri)         22 10  6  7  37-28 35  [*5]":
        "peru06: V+E+D (10+6+7 = 23) diferente de J (22) e os pontos (35, com a nota [*5]) não dizem qual número está "
        "errado: a linha fica fora da tabela",
}
CORRIGE: dict[tuple[str, str], dict] = {
    # PER2-019 (parte 2b): o W.O. da rodada 1 de 2024 vem depois do "[Jun 25]" (a data do Santos x Ayacucho adiado, que a
    # página põe no fim da rodada); a rodada 1 foi de 06 a 09/04 e o calendário do transfermarkt (Liga 2, 2023/24) dá
    # 09/04/2024
    ("2024", "peru2024:1017"): {"data": "2024-04-09",
                                "motivo": "PER2-019: W.O. da rodada 1 (06 a 09/04) listado depois do \"[Jun 25]\" do jogo adiado "
                                          "Santos x Ayacucho; data 09/04/2024 pelo calendário do transfermarkt"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_TAB = ("as linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página "
        "(ou de um jogo que falta nela); sem outra fonte com os jogos")
EXPLICACOES: dict[str, list[str]] = {
    "1929": ["A lista da RSSSF dá o Sportivo Uruguay (División Intermedia); a Wikipédia em espanhol dá o Lawn Tennis (\"Primera "
             "División B\"): fica a RSSSF."],
    "1936": ["A lista da RSSSF dá o Telmo Carbajo; a Wikipédia em espanhol dá o Deportivo Municipal: fica a RSSSF."],
    "1940": ["A lista da RSSSF dá o Telmo Carbajo; a Wikipédia em espanhol dá dois campeões (Santiago Barranco, de Lima, e "
             "Telmo Carbajo, do Callao): fica a RSSSF."],
    "1949 I": ["A lista da RSSSF dá dois campeões, Ciclista Lima e Jorge Chávez (a Wikipédia em espanhol dá só o Jorge "
               "Chávez): uma edição por campeão (decisão do Guilherme, 16/12/2026)."],
    "1983": ["Segunda División \"experimental\": só a tabela final da RSSSF."],
    "1984 Intermedia": ["A Intermedia de 1984 (\"Intermedia A Metropolitano\") está na lista da Región IX da RSSSF; a "
                        "Wikipédia em espanhol dá o campeão (Asociación Deportiva San Agustín) como da 2ª divisão."],
    "1986 I": ["A lista da RSSSF dá dois campeões, Deportivo AELU e Internazionale Cantolao (a Wikipédia em espanhol dá só o "
               "Internazionale San Borja): uma edição por campeão."],
    "1987 I": ["A lista da RSSSF dá dois campeões, Deportivo AELU e Guardia Republicana (a Wikipédia em espanhol dá só o "
               "AELU): uma edição por campeão."],
    "1998": ["O playoff da promoção (Deportivo Municipal 4-1 Hijos de Yurimaguas) e o do rebaixamento (Deportivo Zúñiga x "
             "Virgen de Chapi) vêm com a data e a cidade antes do jogo: as linhas foram reescritas no formato do leitor."],
    "2006": ["A \"Liga Distrital de Arequipa\" da página (linha 1298 em diante, a base da Copa Perú) fica de fora."],
    "2009": ["A \"Liga Superior del Departamento de Arequipa\" e a \"Liga Distrital de Callao\" da página (linha 1421 em "
             "diante) ficam de fora."],
    "2012": ["Os jogos do Hijos de Acosvinchos decididos fora de campo contam na tabela da RSSSF de outro jeito (os gols do "
             "W.O.). " + _TAB[0].upper() + _TAB[1:] + "."],
    "2020": ["A \"Liga Distrital de Arequipa\" da página (linha 1137 em diante) fica de fora."],
}
EXPLICACOES["1949 II"] = EXPLICACOES["1949 I"]
EXPLICACOES["1986 II"] = EXPLICACOES["1986 I"]
EXPLICACOES["1987 II"] = EXPLICACOES["1987 I"]
for _t in ("2000", "2001", "2008", "2011", "2013", "2017", "2019", "2021", "2024", "2025", "2026"):
    EXPLICACOES.setdefault(_t, []).append(_TAB[0].upper() + _TAB[1:] + ".")


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS.update({
    "5.Atlético Minero (Huarochiri)         22 10  6  7  37-28 35  [*5]":
        "peru06:901: V+E+D (10+6+7 = 23) diferente de J (22) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
})
