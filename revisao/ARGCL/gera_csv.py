"""Grava os achados da 1ª revisão (23/12/2026) da copa da liga e das supercopas argentinas em SCRATCH/RC6/achados_<PREFIXO>.csv.
Uso: python -I revisao/ARGCL/gera_csv.py <pasta SCRATCH/RC6>"""
import csv
import sys
from pathlib import Path

CAB = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
RSSSF = "https://www.rsssf.org/tablesa/"
ESWIKI = "https://es.wikipedia.org/wiki/"
ENWIKI = "https://en.wikipedia.org/wiki/"

A = {
    "ARGCL": [
        ("arg-copa-liga", "C datas", "2020", "47 jogos (lista em revisao/ARGCL/datas_2020_saida.txt)",
         "Pacote: 47 dos 134 jogos da Copa Maradona com o ano errado: fase de complementação (30 jogos) em 2022-01 e 2022-12, "
         "fase do campeão grupo B (15) em 2021-12 e 2022-01, final de complementação (Vélez 3-1 Rosario Central) em 16/01/2022 e "
         "a FINAL (Banfield 1-1 Boca, pên. 3-5) em 17/01/2022. A edição foi de 30/10/2020 a 17/01/2021. Com a data errada, "
         "San Lorenzo e Talleres ficam com 2 jogos em 12/12/2021 (um da arg-1 do banco). O teste de carga passa (aceita até "
         "ano_fim + 1).",
         "ESPN (cache da arg-1, data/coleta/arg-1/espn/arg1_2020.json e arg1_2021.json): os 47 jogos com o mesmo placar no mesmo "
         "dia e mês de 2020 (dezembro) ou 2021 (janeiro); Wikipédia en: final em 17/01/2021 e final de complementação em "
         "16/01/2021. Causa: rsssf_sul.ler (fixa_data, copa de dois anos com por_mes=False) só vira o ano para a frente, e a "
         "página lista os grupos um depois do outro (Grupo A dez->jan, Grupo B recomeça em dezembro e herda 2021, depois jan "
         "vira 2022) | SUGESTÃO: dezembro em 2020 e janeiro em 2021 em todos os 47; fonte: " + ENWIKI + "2020_Copa_de_la_Liga_Profesional ; "
         "mexer em: coleta/comum-sulamerica/rsssf_sul.py ler()/fixa_data (copa de dois anos: um título de grupo/zona ou fase "
         "nova volta o ano a ano_ini quando o mês é de julho a dezembro; ou o mês >= 7 depois de um mês <= 6 volta a ano_ini, "
         "como na temporada de dois anos) e, como trava, coleta/comum/testar_carga.py (data depois de ano_fim já é trava, não "
         "ano_fim + 1)",
         RSSSF + "arg2020.html ; " + ENWIKI + "2020_Copa_de_la_Liga_Profesional", "media", "coleta-sulamerica", "aberto"),
        ("arg-copa-liga", "C W.O.", "2020 Superliga", "River Plate; Atlético Tucumán",
         "River Plate 0-1 Atlético Tucumán (14/03/2020) gravado como jogo disputado: resultado_especial vazio; a observação "
         "diz 'not played, awarded on 2021 Oct 6'.",
         "RSSSF arg2020 (Copa de la Superliga, Group B): 'not played, awarded on 2021 Oct 6'; Wikipédia es: suspenso porque o "
         "River manteve o estádio fechado; o Tribunal deu o jogo por ganho ao Atlético Tucumán por 1-0 | SUGESTÃO: "
         "resultado_especial 'wo' (vitória do Atlético Tucumán; o placar pela regra do pacote, que hoje grava o dado) e nota em "
         "português; fonte: " + ESWIKI + "Copa_de_la_Superliga_2020 ; mexer em: coleta/comum-sulamerica/copa_rsssf.py (ler "
         "'not played, awarded' como W.O.; o mesmo leitor das ligas já trata 'awarded') ou coleta/arg-copa-liga/importar.py",
         RSSSF + "arg2020.html ; " + ESWIKI + "Copa_de_la_Superliga_2020", "media", "coleta-sulamerica", "aberto"),
        ("arg-copa-liga", "B formato da fase", "2023", "",
         "fases.csv: 2023 'Primeira fase' tipo mata_mata, jogo_unico; edicoes.csv: formato 'mata-mata'. São 196 jogos de dois "
         "grupos de 14 (91 + 91, mais 14 interzonais); 2023 também fica sem tabela publicada.",
         "RSSSF arg2023, 'Table Group A/B (Tie breaks)': dois grupos de 14 clubes, 14 jogos cada; as 28 linhas fecham com os "
         "jogos do pacote (revisao/ARGCL/tabelas_2023_saida.txt). Causa: o copa_rsssf.py só dá 'grupos' à fase que tem tabela "
         "lida, e o leitor não lê a tabela com as colunas de desempate (GD GF FP1 FP2) | SUGESTÃO: 2023 'Primeira fase' tipo "
         "grupos, 2 grupos, pontos_corridos; formato 'fase de grupos e mata-mata'; tabelas no tabelas_publicadas.csv; fonte: "
         + RSSSF + "arg2023.html ; mexer em: coleta/arg-copa-liga/importar.py (_ed_grupos de 2023: pontos=True) e "
         "coleta/comum-sulamerica/rsssf_sul.py linha_tabela (colunas de desempate depois dos pontos)",
         RSSSF + "arg2023.html", "media", "coleta-sulamerica", "aberto"),
        ("arg-copa-liga", "C datas", "2021", "Arsenal de Sarandí; Platense; Racing Club; Argentinos Juniors",
         "Arsenal de Sarandí 0-0 Platense e Racing Club 1-0 Argentinos Juniors em 21/03/2021 (6ª rodada).",
         "ESPN (arg.copa_lpf, data/cache/revisao/ARGCL/espn/) e Wikipédia es (Fecha 6, Zona A): os dois em 22/03/2021 (19:00 e "
         "21:15); a RSSSF põe os dois sob '[Mar 21, Sun]' | SUGESTÃO: 22/03/2021 nos dois; fonte: " + ESWIKI +
         "Copa_de_la_Liga_Profesional_2021 ; mexer em: coleta/arg-copa-liga/importar.py (correção de data por jogo, com as duas "
         "fontes na observação)",
         ESWIKI + "Copa_de_la_Liga_Profesional_2021 ; https://site.api.espn.com/apis/site/v2/sports/soccer/arg.copa_lpf/scoreboard?dates=20210322",
         "media", "coleta-sulamerica", "aberto"),
        ("arg-copa-liga", "C estádio", "todas", "",
         "Os 980 jogos têm estadio e cidade vazios; o local está na observação com a letra da província ('Gigante de "
         "Arroyito, Rosario, S'; 'Mario Alberto Kempes, Córdoba, X'); na final de 2024, 'aet, pso, Único Madre de Ciudades, "
         "Santiago del Estero, G'.",
         "RSSSF arg2019-arg2024: o local é a última coluna da linha do jogo. Mesmo defeito da ARG3-022 (arg-3) | SUGESTÃO: "
         "estádio e cidade nas colunas próprias, sem a letra da província; 'aet'/'pso' como nota em português ('com "
         "prorrogação', 'nos pênaltis'); fonte: as páginas; mexer em: coleta/comum-sulamerica/copa_rsssf.py (local dos jogos "
         "da RSSSF; hoje só os jogos do extras vão para estadio/cidade)",
         RSSSF + "arg2024.html", "baixa", "coleta-sulamerica", "aberto"),
        ("arg-copa-liga", "C jogo suspenso", "2021", "Atlético Tucumán; Huracán",
         "Atlético Tucumán 1-1 Huracán em 01/03/2021, resultado_especial vazio; observação em inglês 'abandoned at 1-1 in "
         "72m, remaining time on Mar 24, ...'.",
         "RSSSF arg2021: suspenso aos 72' com 1-1, o resto jogado em 24/03; ESPN (arg.copa_lpf, 24/03/2021): 1-1 final | "
         "SUGESTÃO: manter 1-1 e 01/03 (data do início) com nota em português 'suspenso aos 72 min (1-1); o restante foi "
         "jogado em 24/03/2021, sem gols'; fonte: " + RSSSF + "arg2021.html ; mexer em: coleta/comum-sulamerica/copa_rsssf.py "
         "(nota dos jogos suspensos, como nas ligas)",
         RSSSF + "arg2021.html", "baixa", "coleta-sulamerica", "aberto"),
        ("arg-copa-liga", "F a conferir na carga", "2020 Superliga; 2021-2024", "",
         "Ainda fora do banco e do site. Dois pontos para a carga: (1) 2020 Superliga sem campeão com classificação "
         "(Boca Juniors 1º): o painel ainda põe '1º colocado' nos Destaques de edição sem campeão (ARGCOPA-002, aberto); "
         "(2) os interzonais de 2021-2024 (13 ou 14 por edição) ficam sem grupo: se o painel montar a tabela do grupo pelos "
         "jogos do grupo, cada clube aparece com 13 jogos em vez de 14.",
         "D-31 (edição sem campeão: sem vice nem pódio); RSSSF arg2021-arg2024: as tabelas dos grupos contam o interzonal "
         "(14 jogos em 2022-2024; conferido em 2023, revisao/ARGCL/tabelas_2023_saida.txt) | SUGESTÃO: na carga, conferir "
         "Destaques/Pódio de 2020 Superliga e a tabela dos grupos (usar a tabela publicada ou somar os interzonais); fonte: "
         + RSSSF + "arg2023.html ; mexer em: gerar_dashboard_v2.py e painel/index.html",
         RSSSF + "arg2023.html", "baixa", "banco-painel", "aberto"),
        ("arg-copa-liga", "A duplicação com a arg-1", "2019-2024", "",
         "A copa da liga não duplica jogos da arg-1: 0 dos 980 jogos com o mesmo par de clubes a até 1 dia na arg-1 (pacote e "
         "banco). A arg-1 deixa as copas da liga de fora (docs/coleta/arg-1.md), não tem edição 2020 e o Torneo 2023 acaba em "
         "30/07, antes da copa (17/08 a 16/12).",
         "Wikipédia es e en: as Copas de la Liga são copas, fora da lista da Primera (como já registrado em docs/revisao/arg-1.md) "
         "| revisao/ARGCL/duplica_arg1_saida.txt",
         ESWIKI + "Copa_de_la_Liga_Profesional ; " + ENWIKI + "Copa_de_la_Liga_Profesional", "baixa", "coleta-sulamerica", "nao-e-erro"),
    ],
    "ARGSC": [
        ("arg-supercopa", "D autores", "2016", "Lanús",
         "gols.csv e artilheiros.csv: jogador 'PK Sand' (88'), tipo normal.",
         "RSSSF arg2016: '88m PK Sand' (PK = pênalti); Wikipédia es: José Sand 87' (pen.) | SUGESTÃO: jogador 'Sand', tipo "
         "penalti; fonte: " + ESWIKI + "Supercopa_Argentina_2016 ; mexer em: coleta/arg-1/autores.py (prefixo 'PK' = pênalti) "
         "ou coleta/arg-supercopa/supercopas.py (troca da linha)",
         RSSSF + "arg2016.html ; " + ESWIKI + "Supercopa_Argentina_2016", "baixa", "coleta-sulamerica", "aberto"),
        ("arg-supercopa", "C estádio", "todas", "",
         "Os 12 jogos têm estadio e cidade vazios; o local está na observação e em formatos diferentes: 'at Bicentenario Cat' "
         "(2012), 'at Provincial Juan Gilberto Funes' (2013, sem a cidade), '(Mario Alberto Kempes, Córdoba, X)' (2015), "
         "'Único Ciudad de La Plata' (2016), 'aet, Julio César Villagra, Córdoba, X' (2025).",
         "Wikipédia es (página de cada edição): 2012 Estadio Bicentenario Ciudad de Catamarca, Catamarca; 2013 Juan Gilberto "
         "Funes, La Punta; 2014 San Juan del Bicentenario, San Juan; 2015 Kempes, Córdoba; 2016 Ciudad de La Plata; 2017 e 2018 "
         "Malvinas Argentinas, Mendoza; 2019 e 2022 Madre de Ciudades, Santiago del Estero; 2023 Kempes; 2024 Gigante de "
         "Arroyito, Rosario; 2025 Julio César Villagra, Córdoba (todos batem com a RSSSF) | SUGESTÃO: estádio e cidade nas "
         "colunas, sem a letra da província; 'aet' como nota 'com prorrogação (2-2 nos 90 min)'; fonte: " + ESWIKI +
         "Supercopa_Argentina ; mexer em: coleta/comum-sulamerica/copa_rsssf.py (local dos jogos da RSSSF) ou "
         "coleta/arg-supercopa/supercopas.py (local de cada edição)",
         ESWIKI + "Supercopa_Argentina", "baixa", "coleta-sulamerica", "aberto"),
        ("arg-supercopa", "D artilheiros (D-75)", "2013; 2014; 2016; 2017", "",
         "artilheiros.csv pela contagem dos gols da RSSSF (fonte única; fonte 'contagem dos gols com autor (RSSSF)').",
         "D-75: artilheiro só onde duas fontes se conferem. A Wikipédia es confere os nomes dos 7 autores (Canteros; Puch; "
         "Acosta, Pasquini, Sand; Martínez, Scocco), com 1 min de diferença em 3 | SUGESTÃO: manter os 7 com a fonte 'RSSSF + "
         "Wikipédia es' (conferidos); fonte: " + ESWIKI + "Supercopa_Argentina_2013 (e 2014, 2016, 2017); mexer em: "
         "coleta/comum-sulamerica/copa_rsssf.py (artilheiros só com a 2ª fonte, como na D-75)",
         ESWIKI + "Supercopa_Argentina_2016", "baixa", "coleta-sulamerica", "aberto"),
    ],
    "ARGSI": [
        ("arg-supercopa-internacional", "C estádio", "todas", "",
         "Os 4 jogos têm estadio e cidade vazios; o local está na observação ('Hazza bin Zayed, Al Ain, UAE'; 'aet, pso, "
         "Estadio Ueno La Nueva Olla, Asunción, PAR'; ...).",
         "Wikipédia es: 2022 Hazza bin Zayed, Al Ain; 2023 Estadio General Pablo Rojas (La Nueva Olla), Assunção, com "
         "prorrogação e pênaltis 2-3; 2024 Libertadores de América, Avellaneda; 2025 Madre de Ciudades, Santiago del Estero "
         "(batem com a RSSSF) | SUGESTÃO: estádio e cidade nas colunas; 'aet, pso' como nota; fonte: " + ESWIKI +
         "Supercopa_Internacional ; mexer em: coleta/comum-sulamerica/copa_rsssf.py (local dos jogos da RSSSF)",
         ESWIKI + "Supercopa_Internacional", "baixa", "coleta-sulamerica", "aberto"),
    ],
    "ARGTC": [
        ("arg-trofeo-campeones", "A participantes", "2020", "Boca Juniors",
         "edicoes.csv: num_clubes 2 (só River Plate e Banfield, os da semifinal).",
         "Wikipédia es: 3 participantes (Boca Juniors, campeão da Superliga 2019/20 e da Copa de la Liga 2020, já na final; "
         "River Plate e Banfield na semifinal); a final Boca x River 'Cancelado' | SUGESTÃO: num_clubes 3 e o Boca Juniors na "
         "observação ('classificado à final, que nunca foi jogada'); fonte: " + ESWIKI +
         "Trofeo_de_Campeones_de_la_Liga_Profesional_2020 ; mexer em: coleta/arg-supercopa/supercopas.py (edição 2020)",
         ESWIKI + "Trofeo_de_Campeones_de_la_Liga_Profesional_2020", "baixa", "coleta-sulamerica", "aberto"),
        ("arg-trofeo-campeones", "F a conferir na carga", "2020", "River Plate; Banfield",
         "Edição sem campeão com classificação River Plate 1º e Banfield 2º (sem situação): o painel ainda escreve '1º "
         "colocado' nos Destaques de edição sem campeão (ARGCOPA-002, aberto).",
         "D-31: edição sem campeão não tem vice nem pódio; Wikipédia es: campeão e vice vazios; Wikipédia en: 'not held' | "
         "SUGESTÃO: na carga, conferir Resumo/Destaques de 2020 (sem 1º); fonte: " + ESWIKI +
         "Trofeo_de_Campeones_de_la_Liga_Profesional_2020 ; mexer em: gerar_dashboard_v2.py e painel/index.html (como na ARGCOPA-002)",
         ESWIKI + "Trofeo_de_Campeones_de_la_Liga_Profesional_2020", "baixa", "banco-painel", "aberto"),
        ("arg-trofeo-campeones", "C estádio", "2019-2025", "",
         "Os 8 jogos da RSSSF têm estadio e cidade vazios (local na observação, com a letra da província e 'aet'); só o de "
         "2026 (Wikipédia) tem as colunas ('Estadio Mario Alberto Kempes', 'Córdoba', certo).",
         "Wikipédia es: Minella, Mar del Plata (2019); Kempes (2020); Madre de Ciudades (2021, 2023, 2024); Ducó e La Pedrera, "
         "Villa Mercedes (2022, as duas com prorrogação); San Nicolás (2025): batem com a RSSSF | SUGESTÃO: estádio e cidade nas "
         "colunas; 'aet' como nota; fonte: " + ESWIKI + "Trofeo_de_Campeones_de_la_Liga_Profesional_2022 ; mexer em: "
         "coleta/comum-sulamerica/copa_rsssf.py (local dos jogos da RSSSF)",
         ESWIKI + "Trofeo_de_Campeones_de_la_Liga_Profesional_2022", "baixa", "coleta-sulamerica", "aberto"),
        ("arg-trofeo-campeones", "A texto da competição", "2026", "",
         "competicao.json: 'entre os campeões da temporada (liga e copa da liga; em 2025, Apertura e Clausura)'.",
         "Liga Profesional (nota do jogo de 19/12/2026) e Wikipédia es: em 2026 também Apertura (Belgrano) x Clausura (River "
         "Plate) | SUGESTÃO: 'em 2025 e 2026, Apertura e Clausura'; fonte: "
         "https://www.ligaprofesional.ar/notas/trofeo-de-campeones/2026/12/19/todo-sobre-el-trofeo-de-campeones-3/ ; mexer em: "
         "coleta/arg-supercopa/supercopas.py (COMPETICAO)",
         "https://www.ligaprofesional.ar/notas/trofeo-de-campeones/2026/12/19/todo-sobre-el-trofeo-de-campeones-3/",
         "baixa", "coleta-sulamerica", "aberto"),
        ("arg-trofeo-campeones", "D artilheiros (D-75)", "2026", "River Plate",
         "artilheiros.csv de 2026 pela contagem dos gols da Wikipédia es (fonte única): Driussi, Almada, Montiel, Correa.",
         "D-75: duas fontes. A ficha da Liga Profesional confere os 4 ('River 4 (Driussi, Almada, Montiel y Correa)'), mas o "
         "texto da mesma página diz 'Andrada' no lugar de Correa | SUGESTÃO: manter os 4 com a fonte 'Wikipédia es + LPF "
         "(ficha)'; fonte: https://www.ligaprofesional.ar/notas/trofeo-de-campeones/2026/12/19/todo-sobre-el-trofeo-de-campeones-3/ ; "
         "mexer em: coleta/comum-sulamerica/copa_rsssf.py (artilheiros com a 2ª fonte)",
         "https://www.ligaprofesional.ar/notas/trofeo-de-campeones/2026/12/19/todo-sobre-el-trofeo-de-campeones-3/",
         "baixa", "coleta-sulamerica", "aberto"),
    ],
    "ARGCC": [
        ("arg-copa-campeonato", "A ano da edição", "2013/14", "",
         "temporada '2013/14', ano_inicio 2013, ano_fim 2014, para o jogo único de 24/05/2014.",
         "Wikipédia es (Copa Campeonato (trofeo), palmarés) e en (Copa Campeonato): a edição é '2014'; a regra das supercopas é "
         "'a edição tem o ano do troféu' | SUGESTÃO: temporada '2014' (2014-2014), ou manter '2013/14' com ano_inicio 2014; "
         "fonte: " + ENWIKI + "Copa_Campeonato ; mexer em: coleta/arg-supercopa/supercopas.py (EDICOES arg-copa-campeonato)",
         ESWIKI + "Copa_Campeonato_(trofeo) ; " + ENWIKI + "Copa_Campeonato", "baixa", "coleta-sulamerica", "aberto"),
        ("arg-copa-campeonato", "C estádio", "2013/14", "",
         "estadio e cidade vazios; observação 'at Provincial Juan Gilberto Funes' (sem a cidade).",
         "Wikipédia es: Estadio Provincial Juan Gilberto Funes, San Luis; ESPN: Juan Gilberto Funes, San Luis | SUGESTÃO: "
         "estadio 'Juan Gilberto Funes', cidade 'La Punta (San Luis)'; fonte: " + ESWIKI + "Copa_Campeonato_(trofeo) ; mexer "
         "em: coleta/comum-sulamerica/copa_rsssf.py (local dos jogos da RSSSF)",
         ESWIKI + "Copa_Campeonato_(trofeo)", "baixa", "coleta-sulamerica", "aberto"),
    ],
}

if __name__ == "__main__":
    pasta = Path(sys.argv[1])
    for pref, linhas in A.items():
        with open(pasta / f"achados_{pref}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(CAB)
            for k, l in enumerate(linhas, 1):
                w.writerow([f"{pref}-{k:03d}", *l])
        print(pref, len(linhas))
