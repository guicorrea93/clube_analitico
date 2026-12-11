"""Escudos: painel de 5d18a9cf (antes da recarga de 10/12) x HEAD. Lista quem perdeu escudo ou trocou de arquivo
nas competições do grupo P2 (procura regressão)."""
import subprocess, json, re, hashlib
from comum import *

ANTES = '5d18a9cf'
SLUGS = ['uru-1', 'arg-1', 'esp-1', 'eng-1', 'ita-1', 'col-1', 'par-1', 'ecu-1', 'per-1', 'chi-1', 'bol-1', 'ven-1', 'tur-1', 'gre-1',
         'cyp-1', 'nor-1', 'den-1', 'sui-1', 'aut-1', 'ned-1', 'sco-1', 'bel-1', 'tch-1', 'pol-1', 'hon-1', 'crc-1', 'gua-1', 'slv-1',
         'egy-1', 'mar-1', 'alg-1', 'tun-1', 'rsa-1', 'nga-1', 'gha-1', 'cmr-1', 'usa-1', 'mex-1', 'nzl-1', 'tah-1', 'ncl-1', 'png-1',
         'sol-1', 'van-1', 'sam-1', 'cok-1', 'fij-1', 'ang-1', 'cod-1', 'sdn-1', 'mli-1', 'jam-1', 'cuw-1', 'tri-1', 'sur-1', 'nor-1']


def git(p):
    return subprocess.run(['git', 'show', f'{ANTES}:{p}'], cwd=RAIZ, capture_output=True).stdout


h = git('painel/index.html').decode('utf-8')
E0 = json.loads(re.search(r'const ESCUDOS = (\{.*?\});\n', h).group(1))
E1 = escudos()


def md5_git(arq):
    b = git('painel/' + arq)
    return hashlib.md5(b).hexdigest()[:8] if b else 'falta'


def md5_now(arq):
    p = os.path.join(RAIZ, 'painel', arq)
    return hashlib.md5(open(p, 'rb').read()).hexdigest()[:8] if os.path.exists(p) else 'falta'


for slug in dict.fromkeys(SLUGS):
    try:
        s = git(f'painel/dados/{slug}.js').decode('utf-8')
        d0 = json.loads(s[s.index('=') + 1:].strip().rstrip(';'))
        cl0 = set(d0['PART'])
    except Exception as ex:
        cl0 = set()
    cl1 = set(clubes_painel(slug))
    sem0 = {c for c in cl0 if c not in E0}
    sem1 = {c for c in cl1 if c not in E1}
    perdeu = sorted(c for c in cl1 & cl0 if c in E0 and c not in E1)
    ganhou = sorted(c for c in cl1 if c not in E0 and c in E1)
    trocou = []
    for c in sorted(cl1 & cl0):
        if c in E0 and c in E1:
            a, b = md5_git(E0[c]), md5_now(E1[c])
            if a != b:
                trocou.append(f'{c} ({a}->{b})')
    print(f'## {slug}: antes sem {len(sem0)}/{len(cl0)}; agora sem {len(sem1)}/{len(cl1)}')
    print('   clubes novos no painel:', sorted(cl1 - cl0)[:30], ' saíram:', sorted(cl0 - cl1)[:30])
    print('   PERDEU escudo:', perdeu)
    print('   ganhou:', ganhou)
    print('   trocou arquivo:', trocou)
