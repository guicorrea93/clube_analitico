"""RC6/T10: grava as 3 entregas (reconf_T10.csv, abertos_T10.csv, novos_T10.csv) na pasta SAIDA. Só leitura do resto.
abertos_T10.csv sai do docs/revisao/achados.csv do GitHub (origin/main), como está.
Uso: python -I -X utf8 revisao/RC6/T10/saidas_T10.py SAIDA"""
import csv, io, os, subprocess, sys
S = sys.argv[1]
R = [
    ("THA1-022", "corrigido", "5a862453: painel/bandeiras/th.png = flagcdn w320/th.png (sha256 igual); catálogo do index tha-1 'pn Tailândia' com bandeiras/th.png; no ar igual ao git (revisao/RC6/T10/site_hash.txt, bandeiras.txt); telas tha-1 (Pódio, Resumo, Classificação) com th.png e selo 'Tailândia · 1ª divisão · 1996/97 a 2025/26' (checar_doms.txt)"),
    ("MAS1-020", "corrigido", "my.png = flagcdn w320/my (sha256 igual), no ar; mas-1 com bandeiras/my.png no seletor e no cabeçalho ('Malásia · 1ª divisão · 1982 a 2025/26'). sg.png e bn.png não fazem falta: o painel só mostra a bandeira do país da competição (mas-1.js cita só bandeiras/my.png); SGP e BRU estão no banco (pais 94 e 93)"),
    ("AUS1-030", "corrigido", "au.png no painel/bandeiras = flagcdn w320/au (sha256 igual), no ar; aus-1 com bandeiras/au.png e selo 'Austrália · 1ª divisão · 1977 a 2025/26'"),
    ("UZB1-023", "corrigido", "banco: pais 106 'Uzbequistão' UZB AFC; uz.png = flagcdn w320/uz, no ar; uzb-1 com bandeiras/uz.png e selo 'Uzbequistão · 1ª divisão · 1992 a 2026'"),
    ("CHN1-018", "aberto", "chn-1 fora da LIBERADAS e fora do site (site_hash: fora-LIB/chn-1.js sem JS); painel/bandeiras/cn.png ainda não existe em 5a862453"),
    ("BRMA1-016", "corrigido", "conferido depois da carga: no bra-ma-1 só há um 'Moto Club' (clube 150, São Luís), com 1.118 jogos com placar no painel = 1.118 no banco; o Moto Club de Cobija (9636, 'Moto Club' de 2021-2024 em clube_nome) não tem jogo no banco e a bol-2 está fora do site. A cidade 'São Luis' sem acento do Maranhão não foi olhada"),
    ("RC5-089", "corrigido", "banco: um só 'Brasília' (clube 43, cidade Brasília, DF) em bra-serie-a, bra-serie-b, bra-copa-do-brasil, bra-serie-c, bra-serie-d e bra-df-1; 'Brasília EC' só como nome em clube_nome. Painel 5a862453: 'Brasília' com escudos/brasilia.webp nas seis (nenhum 'Brasília EC'); 'Brasília (T)' (1959) e 'Brasília Palace' à parte no bra-df-1 (BRDF1-016)"),
    ("RC5-103", "corrigido", "site (dump-dom 26/12) bra-rs-1 1918: Pódio 'Brasil de Pelotas 1º | 14 de Julho 1º | Cruzeiro-RS 1º'; Classificação com as 3 linhas em 1º (números '—'); ED 1918 nof=1 e sem campeão (título não conta, D-27); nota 'Edição não oficial: ... campeões honoríficos, reconhecidos pela FGF em dez/2021'"),
    ("RC5-106", "corrigido", "index.html 5a862453 (= site) com a regra /^grupo\\b/i na montagem do subtítulo (cp-subgrupo) e 0 caracteres de controle (< 0x20 fora tab e quebra); 0 'Grupo Grupo' nos 178 dados/*.js e no DOM do site (bra-serie-b 1971 Jogos)"),
    ("RC5-094", "aberto", "parte das notas cortadas: 0 notas com parêntese desbalanceado nas 178 (já 0 em 82cbcee8). Falta a parte dos ids da revisão: 126 notas no ar com 'D-nn' (89 em 82cbcee8; +37 nos estaduais: bra-ac-1 17, bra-pi-1 10, bra-ap-1 4, bra-es-1 4, bra-ma-1 1, bra-rr-1 1; ex. bra-ac-1 1921 '(D-178)', bra-pi-1 1917 '(D-176)') e 31 com 'decisão do Guilherme' ou id de achado (ex. bra-es-1 1929 'decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional'; Série D 2014 dica do W.O. 'revisão SD-013')"),
    ("RC5-299", "aberto", "msr-1 não mudou: site = git 5a862453 = 82cbcee8 (mesmo sha256); index.html só mudou no catálogo e na VERSAO (64422a1976), curiosidades() sem mudança"),
    ("RC5-300", "aberto", "index.html sem mudança de código (só catálogo e VERSAO); revisao/RC6/T10/dica_ano.txt: 15.398 dicas, 0 com ano que não é rótulo, os mesmos 33 anos-com-2-rótulos de 82cbcee8 (swe-1 16, tur-1 19, blz-1 19, col-2 13...); nenhuma das 17 novas entra na lista"),
    ("BRAMG1-009", "aberto", "bra-mg-1 recarregado (dfd9b513): escudos errados seguem fora (Fluminense-BH e Grêmio Calafate sem escudo; 9 de 96 sem escudo); cidades novas de Christovam Colombo, Progresso-BH e Syrio Horizontino (Belo Horizonte); faltam os nomes '13 De Maio', 'Nacional Atl. Muriaé', 'Atl. Três Corações' (no ar) e a cidade de Hellênico-MG e Ipanema"),
    ("BRAPR1-011", "aberto", "bra-pr-1 recarregado: 48 de 144 clubes com escudo no painel 5a862453 (96 sem)"),
    ("BRC-001", "aberto", "jogos sem placar no painel = banco: AL 48, PA 13, MT 35, AM 5 (EDS.sp); Igaci 2025 segue fora da tabela, com 3 W.O. em sp ('CRB x Igaci W.O.' ...) e nota da edição vazia"),
    ("SP-028", "aberto", "bra-sp-1 recarregado: segue 'Red Bull Bragantino II' (clube_nome 'Red Bull Brasil' 2015-2019 existe, mas o painel usa o nome do cadastro); Humberto Primeiro com cidade 'Vila Mariana'; São Caetano EC agora 'São Caetano do Sul' (corrigido); clube_nome ainda com União Barbarense 'União Bandeirante' (2013) e Inter de Limeira 'Internacional-SP' (1980-1991, 2000) e 'Internacional' (1988); Juventus-SP 'Ponte Preta' saiu"),
    ("NZL1-005", "aberto", "nzl-1 recarregada (6f89ec13): 47 de 102 clubes com escudo (55 sem); tah-1 15 de 34"),
    ("A2-029", "aberto", "bra-sp-2 recarregada e painel igual a 82cbcee8: posição repetida segue (1993: 14 clubes em 3º); o pódio de 1993 já não põe a Francana em 3º (ED sem terceiro, certo com o empate)"),
]
N = [
    ["T10-N01", "tha-1; aus-1; uzb-1; mas-1", "E escudos faltando", "todas", "",
     "Site (5a862453): tha-1 0 de 54 clubes com escudo, aus-1 0 de 55, uzb-1 0 de 42, mas-1 1 de 42 (Pódio, Resumo e Classificação só com a bolinha de cor). As outras da Ásia no ar têm quase todos: jpn-1 33/41, ksa-1 35/43, uae-1 22/23, qat-1 18/20, kor-1 21/26, irn-1 48/108",
     "painel/dados/<slug>.js (ESC) do 5a862453 | SUGESTÃO: baixar os escudos das 4 pelo ogol (nomes de fonte 'ogol:' nos clubes.csv dos pacotes: tha-1 44 de 54, aus-1 33 de 55, uzb-1 23 de 42, mas-1 30 de 42), como nas outras da Ásia; fonte: data/coleta/tha-1/pacote/clubes.csv (442788e34) e os das outras 3; mexer em: baixar_escudos.py (PAGINAS) e o mapa ESCUDOS",
     "painel/dados/tha-1.js, aus-1.js, uzb-1.js, mas-1.js (5a862453); revisao/RC6/T10/ids_painel.py", "baixa", "banco-painel", "aberto"],
    ["T10-N02", "bra-ce-1; bra-pb-1", "B 3º lugar com título dividido entre 3 ou mais", "CE 1992; PB 1975", "Guarani de Juazeiro; Auto Esporte",
     "Site (5a862453, dump-dom de bra-ce-1#campeonato/resumo/1992): Pódio 'Fortaleza 1º | Ceará 1º | Icasa 1º | Tiradentes-CE 1º | Guarani de Juazeiro 3º', e na mesma tela os Destaques dizem 'Icasa · 3º colocado'; o Guarani de Juazeiro é o 5º da classificação e conta um 3º lugar no Pódio por clube e na Corrida dos terceiros. PB 1975: Treze, Campinense e Botafogo-PB campeões (1º a 3º da tabela) e 'Auto Esporte 3º' (4º da tabela)",
     "Pacote dfd9b513 (classificacao_final.csv): CE 1992 1º Fortaleza, 2º Ceará, 3º Icasa, 4º Tiradentes-CE (todos 'campeao'), 5º Guarani de Juazeiro; PB 1975 1º Treze, 2º Campinense, 3º Botafogo-PB, 4º Auto Esporte. A regra do gerador (título dividido: 3º = o primeiro da tabela depois dos campeões e do vice, SCO1-006) só acerta com 2 campeões; com 4 campeões não há 3º (o seguinte é o 5º), com 3 também não (o seguinte é o 4º). Com 2 campeões e sem vice (RN 1920, Atlético Potiguar 2º da tabela e '3º' no Pódio) segue a convenção 1-1-3 e está certo | SUGESTÃO: com título dividido, 3º só quando campeões + vice somam 2 (o clube seguinte fica em 3º); com 3 ou mais campeões, sem 3º no ED; fonte: data/coleta/bra-ce-1/pacote/classificacao_final.csv e bra-pb-1 (dfd9b513); mexer em: gerar_dashboard_v2.py (dim_edicao_nacional: e['terceiro'] quando há cos)",
     "https://clubeanalitico.pages.dev/?c=bra-ce-1#campeonato/resumo/1992 ; revisao/RC6/T10/terceiro_dividido.py", "media", "banco-painel", "aberto"],
]
os.makedirs(S, exist_ok=True)
with open(os.path.join(S, "reconf_T10.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"]); w.writerows(R)
txt = subprocess.run(["git", "show", "origin/main:docs/revisao/achados.csv"], capture_output=True).stdout.decode("utf-8")
rd = csv.reader(io.StringIO(txt)); cab = next(rd); linhas = {r[0]: r for r in rd}
with open(os.path.join(S, "abertos_T10.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(cab); w.writerows(linhas[i] for i, _, _ in R)
with open(os.path.join(S, "novos_T10.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(cab); w.writerows(N)
falta = [i for i, _, _ in R if i not in linhas]
print(len(R), "reconf,", len(N), "novos; ids fora do achados.csv:", falta or "nenhum")
