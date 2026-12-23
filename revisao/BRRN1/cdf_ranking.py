"""Revisão BRRN1/BRPB1 (23/12/2026): lê a lista de campeões do campeoesdofutebol.com.br (rio_grande_do_norte.html,
paraiba.html) do cache e grava revisao/<P>/cdf_ranking.json (ano, campeão, vice). Uso: python -I revisao/BRRN1/cdf_ranking.py <pagina> <P>"""
import glob, html, json, re, sys
pag, P = sys.argv[1], sys.argv[2]
f = glob.glob(f'data/cache/revisao/{P}/www.campeoesdofutebol.com.br_{pag}*')[0]
t = open(f, 'rb').read().decode('utf-8', errors='replace')
linhas = []
txt = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' | ', t)))
txt = re.sub(r'(\| )+', '| ', txt)
for m in re.finditer(r'\| (\d{4})( \(\*+\))? \| ([^|]+?) \| ([^|]+?) (?=\|)', txt):
    linhas.append({'ano': m[1], 'nota': (m[2] or '').strip(), 'campeao': m[3].strip(), 'vice': m[4].strip()})
json.dump(linhas, open(f'revisao/{P}/cdf_ranking.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(linhas), linhas[:3], linhas[-3:])
