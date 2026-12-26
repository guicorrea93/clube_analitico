"""RC6/T8 (25/12/2026): escreve SCRATCH/RC6/novos_T8.csv e SCRATCH/RC6/confirmados_T8.csv (conferência de a52259da).
Só leitura do projeto. Uso: python revisao/RC6/T8/saidas_T8.py"""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
S = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6"
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"]
NOVOS = [
    ["T8-N01", "hai-1; arg-2; usa-1; tga-2; cod-1; civ-1; png-1 e mais 30",
     "F Participantes: ano da dica ('Chegou'/'No ano seguinte') como temporada cruzada quando a edição olhada é de ano civil (regressão do RC5-198)",
     "hai-1 2020/21 Ouverture; 2020/21 Clôture; 2025/26 Ouverture; arg-2 1986/87; hai-1 1988/89 e outras", "Violette; Don Bosco; Deportivo Armenio e outros",
     "Site (a52259da, dump-dom): hai-1 2020/21 Ouverture Violette '—' com a dica 'em 2024/25 só tem jogos não disputados' e 3 clubes 'não jogou nenhuma série do banco em 2024/25'; "
     "hai-1 2025/26 Ouverture Violette 'em 2024/25 ...'; arg-2 1986/87: 10 clubes 'não jogou nenhuma série do banco em 1985/86'; hai-1 1988/89: 4 clubes 'em 1990/91'. "
     "rotA() do index.html formata o ano olhado como 'aaaa/aa' sempre que a edição ABERTA cruza o ano (e.t tem '/'). São 257 dicas em 37 competições (revisao/RC6/T8/dica_ano.txt). Antes de a52259da a dica dizia o ano simples.",
     "Banco/painel: hai-1 só tem '2024 Spécial' (ano civil) em 2024, não 2024/25; arg-2 só tem '1985' em 1985; hai-1 só '1990' em 1990 | "
     "SUGESTÃO: a dica usar o rótulo da edição do ano olhado ('2024', '1985'); o gerador pode gravar em mv o rótulo (t) do ano usado, ou o index procurar a EDS daquele ano e usar anoT(); "
     "fonte: painel/dados/hai-1.js e arg-2.js (a52259da); revisao/RC6/T8/dica_ano.py; mexer em: painel/index.html participantes(), rotA/seta() (e gerar_dashboard_v2.py movimentos(), se o rótulo for no mv)",
     "revisao/RC6/T8/dica_ano.txt", "baixa", "banco-painel", "aberto"],
    ["T8-N02", "sur-1; nca-1; crc-1",
     "F texto 'nullº' nas linhas sem posição (efeito do RC5-193)",
     "sur-1 1953, 1964-1968, 1971, 1979/80-1988; nca-1 1988; crc-1 1988/89", "Xilotepelt; Xerxes de Paramaribo; Producers; Ramonense e outros",
     "Site (a52259da, dump-dom): História > Participações, dica do quadradinho 'Xilotepelt: nullº de 3' (nca-1 1988), 'Ramonense: nullº de 9' (crc-1 1988/89), 'Leo Victor: nullº de 9' (sur-1 1971) e mais: "
     "30 quadradinhos (sur-1 28, crc-1 1, nca-1 1). Por clube > Resumo > Destaques: 'Estreia 1988 Nicaraguense nullº colocado de 2' (Xilotepelt); "
     "'Última participação 1953 nullº colocado de 2' (Xerxes de Paramaribo); Producers 'Estreia 1984 ... nullº' e 'Última participação 1986 ... nullº'; 15 clubes com estreia ou última sem posição (sur-1 14, nca-1 1). A trajetória e a melhor colocação já pulam a linha.",
     "Banco: classificacao_final.posicao vazia nessas 30 linhas (RC5-193, D-134) | SUGESTÃO: onde o painel escreve a posição, tratar a vazia: 'posição desconhecida' (ou '—') no lugar de 'nullº'; "
     "na Estreia/Última participação, 'rebaixado, posição desconhecida'; fonte: telas https://clubeanalitico.pages.dev/?c=nca-1#clube/resumo/xilotepelt e ?c=sur-1#clube/resumo/producers; "
     "mexer em: painel/index.html, participações desenhar() (onde.get(i) + 'º de ') e o resumo do clube (cartao('Estreia'/'Última participação', primeira[1] + 'º colocado de '))",
     "https://clubeanalitico.pages.dev/?c=sur-1#clube/resumo/producers", "media", "banco-painel", "aberto"],
    ["T8-N03", "sdn-1", "F seletor de edição com dois rótulos iguais", "1974 (1); 1974 (2)", "—",
     "Site (a52259da, dump-dom): o seletor da aba Por campeonato tem duas opções '1974 · Campeonato Sudanês (Shield)' (ids '1974 (1)' e '1974 (2)'); "
     "temporada_texto() corta a temporada no espaço e o rótulo vira só o ano. O agente 1 escreveu em pedidos-painel.md (25/12) 'Conferido em todas as 131: nenhuma edição repetida no seletor': é a única repetida das 131. "
     "Não é regressão (igual em a52259da^).",
     "Banco: edicao sdn-1 temporada '1974 (1)' e '1974 (2)', ano_inicio 1974 nas duas; EDP comp '(1)' e '(2)' (a aba Jogos já distingue) | "
     "SUGESTÃO: no seletor, rótulo '1974 (1)' e '1974 (2)' (anoT + EDP comp, como nomeEd(), quando o ano se repete); fonte: painel/dados/sdn-1.js (a52259da); "
     "mexer em: painel/index.html (option do seletor, linha ~1150: anoT(e) + ' · ' + e.nome) ou gerar_dashboard_v2.py temporada_texto()",
     "https://clubeanalitico.pages.dev/?c=sdn-1#campeonato/resumo/1974%20(2)", "baixa", "banco-painel", "aberto"],
    ["T8-N04", "sur-1", "B classificação: 'posição desconhecida' de quem não caiu vai para a lista de fora (efeito do RC5-193)", "1971",
     "M.V.V. de Paramaribo; P.V.V.; Leo Victor; Coronie Boys; Jai Hind",
     "Site (a52259da): 1971 com 1º Robinhood, 2º Transvaal, 3º Voorwaarts, 5º Tuna e 'Classificação parcial. Jogaram nesta edição, fora da classificação final: M.V.V. de Paramaribo, P.V.V., Leo Victor, Coronie Boys, Jai Hind'; "
     "cartão '9 clubes, 4 na classificação; 5 fora dela'. Antes (a52259da^): 4º a 9º na ordem da tabela de 01/04 (RC5-157). A carga esvazia toda posição com a nota 'posição desconhecida', não só a do rebaixado; "
     "a lista sai sem a ordem do pacote (pacote: Coronie Boys 4º, M.V.V. 6º, P.V.V. 7º, Jai Hind 8º, Leo Victor 9º).",
     "Pacote cfdf9236 sur-1 classificacao_final 1971: os 5 com obs 'posição desconhecida (a Top Final Table da página só dá 1º, 2º, 3º, 5º); na ordem da tabela de antes do fim', sem 'rebaixado'; "
     "RC5-157 (corrigido) aceitou 'os outros depois, pela tabela de 01/04' | SUGESTÃO: para quem não é rebaixado, manter a ordem do pacote (linhas no fim da tabela, posição '—', ou a lista na ordem do pacote) e o texto 'posição desconhecida' em vez de 'fora da classificação final'; "
     "fonte: https://www.rsssf.org/tabless/suri71.html ; mexer em: futebol/carregar_pacotes.py (regra 'posição desconhecida', linha ~242) e painel/index.html (foraCl, texto da lista e ordem)",
     "https://www.rsssf.org/tabless/suri71.html", "baixa", "banco-painel", "aberto"],
]
CONF = [
    ["RC5-145", "sim", "bra-ce-1: seletor e Pódio '1990/91 · Cearense' (Fortaleza) e '1990 · Cearense' (Ceará). Rótulos mudados de a52259da^ p/ a52259da: 14, todos certos pelo banco: bra-ce-1 1991->1990/91 (jogos 12/08/1990 a 15/12/1991); mex-1 '1986 México 86' -> '1985/86' (pacote ano_inicio 1985, ano_fim 1986, jogos 11/10/1985 a 01/03/1986, nota 'no lugar da temporada 1985/86': certo); cuw-1 1940-42, 1944-46; col-2 2021/2025/2026-I e -II; col-copa 1950-51, 1952-53, 1956-57; sur-1 1947-50 (não citado, certo). Só a regra nova pega bra-ce-1 e mex-1. Mas sdn-1 segue com dois '1974' (T8-N03)"],
    ["RC5-193", "sim", "Banco: 30 linhas sem posição (sur-1 28 em 17 edições, crc-1 1988/89 Ramonense, nca-1 1988 Xilotepelt); só sur-1/crc-1/nca-1 do site têm a nota. Tela: na lista 'fora da classificação final' com '(rebaixado, posição desconhecida)'; sur-1 1953 só 1º e 2º, sem bronze; nca-1 1988 só campeão e vice; crc-1 1988/89 3º Uruguay de Coronado (da tabela); trajetória sem o ponto e sem NaN; atg-1 fora do site. Sobram: 'nullº' em Participações e no Resumo do clube (T8-N02) e sur-1 1971 (T8-N04)"],
    ["RC5-198", "sim", "Dump-dom: bra-serie-c 1992 'jogou a Série B em 1994' (5), 1990 Campinense 'em 1992', tah-2 2009/10 Roniu e Tamarii Punaruu 'em 2011/12'. Mas o formato 'aaaa/aa' da regra nova erra em 257 dicas de 37 competições (T8-N01)"],
    ["RC5-199", "sim", "mv -1 e '—' com a dica 'só tem jogos não disputados': hai-1 2015 Ouverture e Clôture (8), Violette 2025 Spécial e 2025/26 (3), per-1 1930 Alianza Lima, asa-1 2016 Tafuna Jets, hai-1 2013 'foi' (4) e 2020/2020/21 Violette; tudo conferido no banco (só n/p no ano olhado). A dica de Violette em 2020/21 e 2025/26 diz '2024/25' (é 2024 Spécial: T8-N01)"],
    ["RC5-200", "sim", "Sportivo Barracas arg-1 1925 Asociación 'foi' e 1927 'veio' '—'; Fasi moe Afi tga-1 2022 '—'; Acadêmica-PR bra-pr-1 1918 '—' (dica 'em 1919 só tem jogos não disputados'); FBC Aurora per-1 1990 'ficou' e Unión Minas per-1 1992 'já estava' seguem"],
]
GERAL = "banco = pacote cfdf9236 (0 diferenças em edições, fases, jogos, gols, classificação, rebaixados, artilheiros, nomes da fonte e cadastro, revisao/RC6/T8/resumo_carga_cfdf9236.csv e cadastro.py); painel = banco; site = GitHub (a52259da)"
NOTA = {
    "RC5-157": "1964, 1965, 1968, 1980/81 3º Leo Victor e 1981/82 3º Voorwaarts no Pódio; 1971 1º-3º e 5º certos, mas os 5 de 'posição desconhecida' foram para a lista de fora, sem a ordem de 01/04 (T8-N04)",
    "RC5-155": "Moca FC sem 'ogol:Don Bosco' no banco (clube_nome: Moca FC só ogol/rsssf Moca); escudo do Moca FC é o dele",
    "DOM1-018": "Jarabacoa FC só com ogol 'Jarabacoa  FC' 2018-2022; o 'ogol:Don Bosco' não está em nenhum clube (RC5-155 fechado)",
    "DOM1-001": "2005 campeão Don Bosco Jarabacoa; 2012/13 e 2014 vice Don Bosco Jarabacoa",
    "DOM1-005": "1991, 1992, 1994 campeão Barcelona Atlético (Bancredicard é nome de época)",
    "DOM1-007": "2006 vice 'San Cristóbal (seleção provincial)'; 2005 'No ano seguinte' dos 5 clubes virou '—' (certo pela D-84)",
    "PUR1-003": "1915 e 1920 campeão Real San Juan FC", "PUR1-015": "1959 campeão Millonarios FC",
    "PUR1-006": "2023 Apertura Guaynabo Gol na tabela", "PUR1-017": "2001/02 CF Maunabo na tabela",
    "NCA1-001": "rb no painel: 1998/99 Matagalpa FC, 2006/07 Scorpión, 2007/08 América de Managua e San Marcos FC, 2013/14 San Marcos FC",
    "NCA1-002": "rb no painel: 2026 Clausura Real Madriz; o 2026 Apertura está no ar (98 jogos, campeão Real Estelí)",
    "GUA1-001": "vice 2011 Apertura Comunicaciones e 2012 Clausura Municipal no painel",
    "RC5-116": "1956 sem vice no painel", "RC5-114": "1950/51 sem rebaixado no painel", "RC5-108": "1981 sem rebaixado no painel",
    "RC5-109": "1949 sem rebaixado no painel", "RC5-158": "1919/20 Pachuca 1º, Germania 2º, Club México 3º (5 jogos) no painel",
    "CL4-035": "escudos dos 17: nenhum clube perdeu escudo; nca-1 ganhou 16 (arquivos iguais no site)",
    "SLV1-008": "nome do grupo no pacote e no painel certo; a parte de tela ('Grupo Grupo A') é o RC5-106, fora desta conferência",
}
SO_DOCS = {"DOM1-015", "GUY1-013", "PUR1-013"}
L = set("can-1 crc-1 cuw-1 dom-1 gua-1 guy-1 hai-1 hon-1 jam-1 mex-1 pan-1 pur-1 slv-1 sur-1 tri-1 usa-1 nca-1".split())
ach = list(csv.DictReader(open("docs/revisao/achados.csv", encoding="utf-8")))
sel = [r for r in ach if r["quem_corrige"] == "coleta-concacaf" and r["situacao"] == "corrigido" and "falta recarga" in r["o_que_a_fonte_diz"]
       and set(re.split(r";\s*", r["competicao"])) & L]
for r in sel:
    i = r["id"]
    if i in SO_DOCS: CONF.append([i, "sim", "só ficha/relatório da coleta (nada de banco/site); " + GERAL])
    else: CONF.append([i, "sim", (NOTA[i] + "; " if i in NOTA else "") + GERAL])
with open(f"{S}/novos_T8.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(CAB); w.writerows(NOVOS)
with open(f"{S}/confirmados_T8.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "no_banco_e_site", "nota"]); w.writerows(CONF)
print("novos", len(NOVOS), "confirmados", len(CONF), "(concacaf", len(sel), ")")
