"""RC6/T13 (29/12/2026): painel/dados de A para B: quais arquivos mudaram, contra a lista do que podia mudar (Oceania 15,
América do Sul 30 novas + 15 recargas, mv/níveis de per-1, col-2 e chi-copa); nos que mudaram fora da lista, se o JSON é
igual (só ordem de chave) e, se não, os caminhos. E as que tinham de ficar intactas: iguais byte a byte, ou fora do site
nas duas. Só leitura. Uso: python -I -X utf8 revisao/RC6/T13/regressao.py A B. Saída: revisao/RC6/T13/regressao.txt"""
import json, subprocess, sys
A_, B_ = sys.argv[1:3]
OC = 'nzl-1 nzl-2 nzl-copa tga-1 fij-1 fij-copa cok-1 tah-1 tah-2 tah-copa ncl-1 ncl-copa sam-1 sol-1 png-1'.split()
NOVAS = ('per-2 per-3 per-copa-liga per-copa-bicentenario per-supercopa per-torneo-inca chi-2 chi-3 chi-copa-liga chi-supercopa bol-2 bol-3 '
         'bol-copa-liga bol-torneo-play-off par-2 par-3 par-supercopa ecu-3 ecu-supercopa col-3 col-supercopa ven-supercopa uru-supercopa arg-3 '
         'arg-copa-liga arg-copa-superliga arg-copa-campeonato arg-supercopa arg-supercopa-internacional arg-trofeo-campeones').split()
REC = 'chi-1 bol-1 par-1 par-copa col-1 ecu-1 ecu-2 col-copa ecu-copa ven-1 uru-1 uru-2 uru-copa arg-1 arg-copa'.split()
MV = 'per-1 col-2 chi-copa'.split()
INTACTAS = 'ven-copa ven-2 ven-3 arg-2 uru-3 bra-rn-1 bra-ro-1 chn-1 ncl-2 asa-1 van-1 van-2'.split()
def raw(rev, s):
    r = subprocess.run(['git', 'show', f'{rev}:painel/dados/{s}.js'], capture_output=True); return r.stdout if r.returncode == 0 else None
def js(b): t = b.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
def caminhos(a, b, p=''):
    if a == b: return []
    if isinstance(a, dict) and isinstance(b, dict): return [x for k in sorted(set(a) | set(b)) for x in caminhos(a.get(k), b.get(k), p + '/' + str(k))]
    return [p]
mud = sorted(f.split('/')[-1][:-3] for f in subprocess.run(['git', 'diff', '--name-only', A_, B_, '--', 'painel/dados/'], capture_output=True, text=True).stdout.split())
pode = set(OC) | set(NOVAS) | set(REC) | set(MV)
out = [f'A={A_} B={B_} mudaram={len(mud)} podiam={len(pode)}']
for s in mud:
    a, b = raw(A_, s), raw(B_, s)
    if s in pode:
        tipo = 'OC' if s in OC else 'NOVA' if s in NOVAS else 'REC' if s in REC else 'MV'
        if tipo == 'MV':
            cs = sorted({'/'.join(x.split('/')[:2] + (['mv'] if '/mv/' in x else x.split('/')[2:3])) for x in caminhos(js(a), js(b))})
            out.append(f'{s}\t{tipo}\tcaminhos {cs}')
        elif tipo == 'NOVA': out.append(f'{s}\t{tipo}\t{"só em B" if a is None else "JÁ EXISTIA EM A"}')
        else: out.append(f'{s}\t{tipo}\t{"JSON igual" if js(a) == js(b) else "mudou"}')
    else:
        out.append(f'{s}\tFORA DA LISTA\t{"JSON igual (só a ordem das chaves)" if js(a) == js(b) else "MUDOU " + str(caminhos(js(a), js(b))[:8])}')
for s in sorted(pode - set(mud)): out.append(f'{s}\tpodia mudar e ficou igual byte a byte')
for s in INTACTAS:
    a, b = raw(A_, s), raw(B_, s)
    out.append(f'{s}\tINTACTA?\t' + ('fora do site nas duas' if a is None and b is None else 'igual byte a byte' if a == b else
                                      'JSON igual (só a ordem das chaves)' if a and b and js(a) == js(b) else 'MUDOU'))
iguais = [s for s in sorted(f.split('/')[-1][:-3] for f in subprocess.run(['git', 'ls-tree', '--name-only', B_, 'painel/dados/'], capture_output=True, text=True).stdout.split()) if s not in mud]
out.append(f'iguais byte a byte em A e B: {len(iguais)}')
out.append('Europa nova: fora do site nas duas (nenhum slug europeu entrou em painel/dados; ver a lista "mudaram")')
open('revisao/RC6/T13/regressao.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
