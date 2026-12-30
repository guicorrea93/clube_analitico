"""RC6/T14 (30/12/2026): grava as 3 entregas em SAIDA: reconf_T14.csv, abertos_T14.csv (as linhas desses ids em
origin/main:docs/revisao/achados.csv, como estão) e novos_T14.csv (cabeçalho de achados.csv). Só leitura do repositório.
Uso: python -I -X utf8 revisao/RC6/T14/saidas_T14.py SAIDA"""
import csv, io, os, subprocess, sys
S = sys.argv[1]
ach = subprocess.run(['git', 'show', 'origin/main:docs/revisao/achados.csv'], capture_output=True).stdout.decode('utf-8')
linhas = ach.splitlines(keepends=True); cab = linhas[0]
reconf = [
    ('RC5-426', 'corrigido',
     "Site no ar (43d7be47, VERSAO 974f7dbf8c; e o mesmo index no 5044675b) = GitHub. Sem pontuação (EDS.pv vazio) o Duelo conta vitórias: "
     "as 339 edições sem pontuação com jogos abertas uma a uma no ar e refeitas a partir dos jogos (revisao/RC6/T14/duelo_T14.py), 339 de 339 certas: "
     "placar (vitórias contra os adversários comuns), N de adversários comuns, 'Vitórias contra os N adversários que os dois enfrentaram (a fonte não dá a pontuação)', "
     "'venceu mais contra' (mA, mB e 'empataram em'), o número de cada barra, o total da dica 'x V · y E · z D' e o nº de jogos da dica, em todas as linhas (Entre eles e cada adversário). "
     "Ex.: fij-copa 1991 Ba FC × Labasa Entre eles '1 V · 0 E · 0 D' / '0 V · 0 E · 1 D'; jpn-1 1993 Tokyo Verdy × Kashima 22 × 21 em 8 adversários, Entre eles '4 V · 1 E · 1 D' em 6 jogos. "
     "Com pontuação, nada mudou: 80 edições (bra-sp-1 2022 e 2024, bra-to-1 2026, jpn-1 1994, eng-1 2020 e 75 sorteadas), 80 de 80 com 'Pontos contra...', 'fez mais pontos' e 'n pontos'. "
     "Nenhum null/NaN/undefined nem erro de JavaScript. Fica o texto quando não há adversário comum (306 das 339): T14-N01 (baixo)."),
    ('SP-028', 'aberto',
     "Recarga de bra-sp-1 pelo fa589a5a9 (43d7be47) não trata o item, como previsto (segue com o agente 1): no banco continuam 'Red Bull Bragantino II' (clube 1381; no site, "
     "sem 'Red Bull Brasil'), Humberto Primeiro com cidade 'Vila Mariana', e em clube_nome União Barbarense com 'uniao bandeirante' e Inter de Limeira com 'internacional'/'internacional sp'. "
     "Saíram: Juventus-SP com 'Ponte Preta' e São Caetano já com 'São Caetano do Sul'."),
]
with open(os.path.join(S, 'reconf_T14.csv'), 'w', encoding='utf-8', newline='') as o:
    w = csv.writer(o); w.writerow(['id', 'situacao_nova', 'nota']); w.writerows(reconf)
ids = {r[0] for r in reconf}
with open(os.path.join(S, 'abertos_T14.csv'), 'w', encoding='utf-8', newline='') as o:
    o.write(cab); n = 0
    reg, buf = [], ''   # junta as linhas de um registro com quebra de linha dentro de aspas (nº par de aspas = registro completo)
    for l in linhas[1:]:
        buf += l
        if buf.count('"') % 2 == 0: reg.append(buf); buf = ''
    for l in reg:
        if l.split(',', 1)[0] in ids: o.write(l); n += 1
    print('registros', len(reg))
print('abertos', n)
col = next(csv.reader([cab]))
novos = [dict(zip(col, [
    'T14-N01', 'nzl-copa; ncl-copa; tah-copa; cok-copa; tuv-copa; fij-copa; kir-1 e outras (sem pontuação); col-copa e outras copas (com pontuação)',
    'F aba Duelo: texto sem adversário comum',
    '306 das 339 edições sem pontuação com jogos (a aba abre num par que só se enfrentou entre eles: finais de copa); com pontuação, 3 de 80 na amostra (col-copa 2013)',
    'Ba FC; Labasa; South Tarawa; Abaiang e outros',
    "Site (no ar, 43d7be47/5044675b): quando os dois não têm adversário em comum, o Duelo mostra o placar '0 × 0' e a nota 'Vitórias contra os 0 adversários que os dois enfrentaram (a fonte não dá a pontuação). Ba FC venceu mais contra 0 adversários, Labasa contra 0 adversários.' (fij-copa 1991, final 1 × 0 do Ba FC; kir-1 1984 igual; com pontuação, col-copa 2013 'Pontos contra os 0 adversários...'). O número grande do topo (0 × 0) parece o placar do jogo entre eles. Com 1 adversário comum sai 'contra os 1 adversário' (30 edições sem pontuação, ex.: cok-copa 2011). Os números estão certos (conferidos 339 de 339); é só o texto",
    "index.html (43d7be47), duelo(): q(comuns.length) e o placar tA × tB sempre, mesmo com comuns vazio | SUGESTÃO: sem adversário comum, trocar a nota por 'Os dois não tiveram adversário em comum; veja o confronto entre eles abaixo' e esconder (ou trocar) o placar do topo; com 1, 'contra o 1 adversário'; mexer em: gerar_dashboard_v2.py (função duelo)",
    'revisao/RC6/T14/duelo_T14.py; https://clubeanalitico.pages.dev/?c=fij-copa#campeonato/duelo/1991',
    'baixa', 'banco-painel', 'aberto']))]
with open(os.path.join(S, 'novos_T14.csv'), 'w', encoding='utf-8', newline='') as o:
    w = csv.DictWriter(o, fieldnames=col); w.writeheader(); w.writerows(novos)
print('novos', len(novos))
