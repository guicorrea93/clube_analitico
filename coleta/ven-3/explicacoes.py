"""Correções e explicações da coleta do 3º nível venezuelano (ven-3), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("venez2023", 542): ("[Tumetemo on pen]", "[Tumeremo on pen]", "erro de digitação da página (o clube é o Tumeremo FC)"),
    # VEN3-005 (24/12/2026)
    ("venez2024", 680): ("Minet FC", "Parcell FC",
                         "VEN3-005: erro da RSSSF; o adversário do Catia FC nas quartas é o Parcell FC (Wikipédia es "
                         "\"Tercera División de Venezuela 2024\", chave da Ronda Final: Catia 0 e 0 x Parcell 2 e 4; o Parcell "
                         "joga a semifinal com o Jesús Yendis, e o Minet não está nas semifinais)"),
    # VEN3-013 (D-197 A): a linha do CHV Aragua no Cuadrangular A sem as colunas de gols ("   - 3")
    ("venez2016", 1350): ("6   1  1  4   - 3    4", "6   1  1  4   6- 9    4",
                          "linha sem os gols na página (\"- 3\"): 6-9 pela soma do grupo (os gols pró dos quatro só igualam os "
                          "gols contra com 6-9) e pela Wikipédia es, que dá 6 gols pró e saldo -3"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_D197 = ("D-197 A (VEN3-013, 24/12/2026): classificação pela D-02 a partir das tabelas dos grupos: campeão e vice, os "
         "outros dos quadrangulares pela tabela deles e depois os eliminados na fase de grupos pela soma das tabelas "
         "publicadas de cada grupo (Apertura e Clausura); os números da fase de grupos são os das tabelas, que têm os jogos "
         "que a página não lista")
_PARCIAL = ("a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros "
            "com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra "
            "fonte com os jogos)")
EXPLICACOES: dict[str, list[str]] = {
    "2000/01": ["O campeão \"Caracas FC B\" é o time B do Caracas FC (\"Caracas FC (reservas)\")."],
    "2004/05": ["Sem campeão único: a fase final teve cinco grupos (por zona) e os cinco vencedores subiram (RSSSF e "
                "Wikipédia). A RSSSF dá a primeira fase (grupos por zona) e a \"Final Phase\" (a segunda fase); os grupos são "
                "numerados dentro de cada zona (\"Central Zone\", \"Group 1\"): no pacote, \"Central 1\", \"Central 2\", "
                "\"Occidental 1\", \"Occidental 2\" e \"Oriental\" (a Eastern Zone é um grupo só), nas duas fases (VEN3-011; "
                "antes os \"Group 1\" das zonas viravam um grupo só).",
                "FA San Cristóbal e Zulia FC: a tabela do Grupo 2 da Zona Ocidental dá 1 gol a mais a um e a menos ao outro "
                "do que os jogos da página (sem nota)."],
    "2005/06": ["O \"Trujillanos FC\" dos Aspirantes é o time B (o Trujillanos jogou a 1ª divisão em 2005/06).",
                "D-196 A (VEN3-001, 24/12/2026): o \"Torneo de Ascenso y Permanencia\" de 2006 (RSSSF venez06, linhas "
                "1295-1511) é a fase final da edição: dois grupos de 6 (Centro Occidental e Centro Oriental), com os "
                "vencedores dos grupos do Aspirantes e os 6 piores do Apertura da 2ª divisão, e a final Zulia FC 1-1 e 2-1 "
                "Iberoamericano (22 e 30/04/2006), que dá o título da lista. Os clubes da 2ª entram só nessa fase (a ven-2 "
                "não tem esses jogos). Classificação pela D-02: campeão e vice, os outros da fase final pela tabela do "
                "grupo e depois os da 1ª fase.",
                "VEN3-009 e VEN3-010: o \"Atl. Zulia\" (Lagunillas) e o \"Dep. Valera\" (Valera; a tabela de 2006/07 o chama "
                "\"Unión Deportivo Valera\") ficam como clubes à parte, \"Atlético Zulia (2005)\" e \"Deportivo Valera\": "
                "nada liga o primeiro ao Atlético Zulia de Maracaibo (1996-1998) nem o segundo à UD Valera vice da 2ª "
                "divisão de 1980."],
    "2006/07": ["VEN3-012 (24/12/2026): o Clausura 2007 é a fase do título (os 3 primeiros de cada grupo do Apertura 2006 com "
                "os 6 piores do Apertura da 2ª divisão); na classificação ele vale como fase final de liga: depois de campeão "
                "e vice vêm os outros do Clausura, pela tabela dos grupos, e só então os que ficaram no Apertura.",
                "VEN3-003: rebaixados pela regra da página (\"bottom-3 of each group relegated to Aspirantes\", venez07:1396), "
                "conferida com a edição seguinte: Club Atlético Táchira e Deportivo Valera. Ficam sem a marca o Deportivo "
                "Táchira (reservas), o Orinoco FC e a Hermandad Gallega (jogam a Segunda B de 2007/08) e o Deportivo Gulima "
                "(jogou o Clausura no lugar do Galicia).",
                "VEN3-015 (D-75): sem artilheiro: a ficha da Wikipédia dá Ricardo Ettari com 16 gols e a RSSSF 10 no Apertura e "
                "15 no Clausura; as duas fontes não se conferem."],
    "2007/08": ["VEN3-003 (24/12/2026): rebaixados pela regra da página (\"5th and 6th of each group relegate to Fourth "
                "Level\", venez08:2201, pela tabela do Clausura), conferida com a edição seguinte: Unión Liga Municipal e "
                "Universitario de Monagas (desistiu no Clausura). A UA Falcón e a UCV Aragua (5ºs) jogaram a Segunda B de "
                "2008/09 e ficam sem a marca."],
    "2009/10": ["O \"Lara FC B\" é o time B do CD Lara (a UCLA FC, que entrou na fusão de 2009, \"pasó a llamarse Lara FC B\": "
                "Wikipédia es da temporada): \"Deportivo Lara (reservas)\", como o \"CD Lara B\" de 2010/11 (VEN3-016).",
                "O Pellícanos FC (Pellicano de Vargas, Maiquetía) aparece entre os que caíram na Wikipédia de 2010-11, mas "
                "ficou na Segunda B de 2010/11 no lugar do Marineros de Margarita: sem a marca."],
    "2011/12": ["O \"Torneo Permanencia 2012\" (2º semestre) decidiu quem ficou na Segunda unificada de 2012/13: entra como "
                "a fase \"Permanencia\" da edição.",
                "A tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol em cinco clubes "
                "(Pellícanos, CALH, Caracas FC B, Estrella Roja, Valencia SC; sem outra fonte com os jogos)."],
    "2012/13": ["Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o \"Clasificatorio 2012\" e o Clausura; " + _PARCIAL + ".",
                "VEN3-008 (24/12/2026): o \"UD Lara\" da Tercera (2012-2018) é a refundação com o nome do clube de 1985, que em "
                "1996 mudou para San Cristóbal como Nacional Táchira (Wikipédia es \"Unión Deportiva Lara\"): cadastro à "
                "parte, \"Unión Deportiva Lara (2012)\" (D-29 a 2)."],
    "2013/14": ["Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o \"Clasificatorio 2013\" (só as tabelas, sem os "
                "jogos) e a \"Nivelación 2014\"; " + _PARCIAL + ". O \"UCV FC\" é o time B da Universidad Central (o time "
                "principal jogou a 2ª divisão em 2013/14).",
                "VEN3-017 (24/12/2026): o clube novo \"Fundación Valencia FC\" (nome da Wikipédia es) leva o nome da fonte; "
                "antes era \"Valencia FC (Venezuela)\", com o sufixo de país, que é para homônimos de outro país."],
    "2010/11": ["RC5-401 (parecer de 29/12/2026): o 3º volta a ser o Deportivo Lara B (40 pontos), depois o Deportivo Táchira "
                "B (38) e o Arroceros de Calabozo (22), pelos pontos da campanha toda. Com as fases na ordem das datas (VEN3-014), "
                "o Arroceros, 2º da fase final do Apertura, tinha passado a 3º; a fase final do Apertura (RSSSF venez2011) e a do "
                "Clausura (Wikipédia es 2010-11) são do mesmo nível, e nenhuma fonte diz qual vale mais para o 3º (a ficha da "
                "Wikipédia deixa o 3º vazio)."],
    "2014/15": ["Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o \"Clasificatorio 2014\" e a \"Nivelación "
                "2015\"; " + _PARCIAL + "."],
    "2015": ["Torneo de Adecuación (semestre de transição): sem campeão único; a página só tem as tabelas dos grupos, sem os "
             "jogos."],
    "2016": ["Fase de grupos (Apertura e Clausura) pela Wikipédia (o Apertura só com as tabelas), quadrangulares só com as "
             "tabelas (RSSSF e Wikipédia), final pela RSSSF. " + _D197 + ".",
             "RC5-402 (parecer de 29/12/2026): o Ureña SC B, vice, está na lista dos que foram para os Torneos Estadales da "
             "Wikipédia es de 2017 (es_2017:190) e não joga a 2017: fica vice, com a nota na classificação."],
    "2017": ["Fase de grupos (Apertura e Clausura) e quadrangulares pela Wikipédia, final pela RSSSF. " + _D197 + ". "
             "Zulia FC, Yaracuy FC, Monagas SC, Deportivo La Guaira, Metropolitanos, Carabobo FC e Deportivo Anzoátegui "
             "sem o \"B\" são os times B (o principal jogou a 1ª ou a 2ª divisão em 2017).",
             "RC5-402 (parecer de 29/12/2026): o EF Profesor Mejía (19º) é rebaixado: a Wikipédia es de 2018 o escreve "
             "\"Escuela Profesor Mejías\" na lista dos que foram para os Torneos Estadales (es_2018:159), grafia que o "
             "cadastro não lia; não joga a 2018."],
    "2018": ["Tudo pela Wikipédia em espanhol: fase de grupos (o Apertura; as tabelas do Clausura estão vazias na página), "
             "quadrangulares e final. " + _D197 + "; o Clausura fica de fora (sem jogos nem tabelas). Zulia FC, Deportivo "
             "La Guaira e Caracas FC sem o \"B\" são os times B.",
             "VEN3-002 (24/12/2026): a final é Alianza Monay 2-1 Ciudad Vinotinto (25/11/2018) e Ciudad Vinotinto 1-2 Alianza "
             "Monay (02/12/2018), pela Wikipédia es (seção Final), com os placares da lista da RSSSF (venez3champ: \"2018 "
             "Alianza Monay 2-1 2-1 Ciudad Vinotinto\"). A página da RSSSF da temporada (venez2018, linhas 876-882) repete a "
             "final de 2017 (Madeira Club Lara x Atlético Furrial) e fica de fora."],
    "2019": ["A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; a RSSSF só dá a final (Fundación Lara Deportiva x "
             "Minervén).",
             "VEN3-007 (24/12/2026): a \"Fundación Lara Deportiva\" campeã é o Barquisimeto SC, o ex-Academia Rey (Wikipédia es "
             "\"Barquisimeto Sport Club\": o time sênior começou em 2019 na Tercera com o nome de Fundación Lara Deportiva e "
             "foi campeão no primeiro ano). A lista da Wikipédia (\"Academia Rey\") e a RSSSF dão o mesmo clube."],
    "2023": ["A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; entram as quartas, as semifinais e a final da "
             "RSSSF."],
    "2024": ["A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; entram as quartas, as semifinais e a final da "
             "RSSSF.",
             "VEN3-005 (24/12/2026): nas quartas, o adversário do Catia FC é o Parcell FC, não o Minet FC (erro da RSSSF; "
             "Wikipédia es da temporada, chave da Ronda Final)."],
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
}
