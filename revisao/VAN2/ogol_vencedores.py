"""Revisão VAN2 (23/12/2026): vencedor de cada edição na lista de edições do ogol ("Liga Vanuatu", 1748 = liga de Port
Vila), comparado com o campeão do pacote da van-2. Só leitura. Uso (raiz): python -I revisao/VAN2/ogol_vencedores.py"""
import csv, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = open('data/cache/revisao/VAN2/ogol_1748_edicoes.html', encoding='utf-8', errors='replace').read()
og = {}
for m in re.finditer(r'<a href="(/edicao/[^"]+/(\d+))"[^>]*>(.*?)</a>', t, flags=re.S):
    bloco = m.group(3)
    ano = re.search(r'color:#314469;">([^<]+)<', bloco)
    alt = re.search(r'alt="([^"]*)"', bloco)
    if ano:
        og[ano.group(1).strip()] = (alt.group(1) if alt else '', m.group(1))
eds = list(csv.DictReader(open('data/coleta/van-2/pacote/edicoes.csv', encoding='utf-8')))
for e in eds:
    chave = e['ano_fim'] if e['ano_inicio'] != e['ano_fim'] else e['ano_fim']
    cand = [k for k in og if k.startswith(chave)]
    print(f"{e['temporada']:8} pacote: {e['campeao']:20} | ogol {cand}: {[og[k][0] for k in cand]} {[og[k][1] for k in cand]}")
