"""Revisão BRRN1/BRPB1 (23/12/2026; leitura copiada de revisao/BRC/bola.py): baixa as edições do Potiguar e do Paraibano
da Bola n@ Área (as que o site tem) e lê os jogos no formato do fn_jogos.json. Grava revisao/<P>/bola_jogos.json.
Uso (raiz): python -I revisao/BRRN1/bola_jogos.py"""
import glob, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util
import baixar as bx
spec = importlib.util.spec_from_file_location('bolab', str(Path(__file__).resolve().parents[1] / 'BRC' / 'bola.py'))
sys.modules.setdefault('baixar', bx)
bolab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bolab)
RAIZ = Path(__file__).resolve().parents[2]
for uf, P in [('rn', 'BRRN1'), ('pb', 'BRPB1')]:
    bx.CACHE = RAIZ / 'data' / 'cache' / 'revisao' / P
    idx = glob.glob(str(bx.CACHE / f'www.bolanaarea.com_estaduais_{uf}.htm_*'))[0]
    t = open(idx, 'rb').read().decode('cp1252', errors='replace')
    anos = sorted(set(re.findall(r'estaduais_%s_(\d{4})\.htm' % uf, t)))
    saida = {}
    for a in anos:
        url = 'https://www.bolanaarea.com/estaduais_%s_%s.htm' % (uf, a)
        arq, s = bx.baixar(url)
        if not arq:
            print('falhou', url, s); continue
        saida[a] = {'url': url, 'jogos': bolab.ler(arq.read_bytes().decode('cp1252', errors='replace'))}
        print(uf, a, s, len(saida[a]['jogos']), flush=True)
    json.dump(saida, open(RAIZ / 'revisao' / P / 'bola_jogos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
