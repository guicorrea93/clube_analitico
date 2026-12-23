"""Revisão BRMA1/BRSE1 (23/12/2026): junta as diferenças de placar/data do pacote contra o Futebol Nacional e contra a Bola n@
Área (saídas de fn_comparar.py) nos anos que as duas fontes cobrem: quando as duas discordam do pacote no mesmo jogo, é erro
provável do pacote; quando só uma discorda, a outra desempata. Uso (raiz): python -I revisao/BRMA1/tres_fontes.py <PREFIXO>"""
import json, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / 'revisao' / sys.argv[1]
anos_fn = set(next(iter(json.loads((P / 'fn_jogos.json').read_text(encoding='utf-8')).values())).keys())
anos_bola = set(next(iter(json.loads((P / 'bola_jogos.json').read_text(encoding='utf-8')).values())).keys())
comuns = anos_fn & anos_bola


def difs(arq):
    out = {}
    for l in (P / arq).read_text(encoding='utf-8').splitlines():
        c = l.split('\t')
        if len(c) == 4 and c[2] in ('PLACAR', 'DATA') and c[1] in comuns:
            fonte, pac = c[3].split(' | pacote ')
            out.setdefault(pac.replace(' (mando invertido)', ''), []).append((c[2], fonte))
    return out


fn, bola = difs('fn_comparar.txt'), difs('bola_comparar.txt')
print('anos com as duas fontes:', sorted(comuns))
for pac in sorted(set(fn) | set(bola)):
    a, b = fn.get(pac), bola.get(pac)
    tipo = 'AS DUAS DISCORDAM' if a and b else ('só o FN discorda (a Bola = pacote)' if a else 'só a Bola discorda (o FN = pacote)')
    print(f'{tipo}\tpacote {pac}\t' + ' || '.join(f'FN {t}: {f[3:]}' for t, f in (a or [])) + ('\t' if a else '') +
          ' || '.join(f'Bola {t}: {f[3:]}' for t, f in (b or [])))
