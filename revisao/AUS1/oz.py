"""Revisão AUS1: leitor das páginas do ozfootball.net (cache data/cache/revisao/AUS1/oz/).

- jogos(arquivo): as páginas "<ano>NSLResults.html" (1977 a 1993/94): [{data, mandante, visitante, gm, gv, rodada, secao,
  publico, arbitro, gols_m, gols_v}], na ordem da página ("Round One"... e a fase final);
- tabela(arquivo): as páginas "<ano>NSLTable.html": [{grupo, pos, nome, j, v, e, d, gp, gc, pts}];
- texto(arquivo): o texto da página, uma linha por célula.
Só leitura. Uso como biblioteca (python -I)."""
import html
import re
from datetime import date

CACHE = 'data/cache/revisao/AUS1/oz/'
MESES = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September',
                                     'October', 'November', 'December'], 1)}
DATA = re.compile(r'^(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday),?\s+(\w+)\s+(\d{1,2}),?\s+(\d{4})$')


def texto(arq):
    s = open(CACHE + arq, encoding='latin-1').read()
    s = re.sub(r'(?is)<script.*?</script>|<style.*?</style>', '', s)
    s = re.sub(r'(?i)<br\s*/?>|</tr>|</p>|</td>|</th>|</h\d>|</div>', '\n', s)
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\xa0', ' ')
    return [x.strip() for x in s.split('\n') if x.strip()]


NOTA = re.compile(r'(?i)awarded|amended|won|after extra time|abandoned|moved to|ordered|advance|medal|^points|replay|postponed|'
                  r'eliminated|aggregate|penalties|forfeit|annulled|programme')


def limpa(n):
    return re.sub(r'(/B>|Cautions?:.*)$', '', n).strip()


def jogos(arq):
    L = texto(arq)
    out, secao = [], ''
    i = 0
    while i < len(L):
        x = L[i]
        if re.match(r'^(Round \w+|.*Final.*|.*Semi.*|Elimination.*|Qualifying.*|Playoff.*)$', x) and len(x) < 60 \
                and not DATA.match(x) and i + 1 < len(L) and DATA.match(L[i + 1]):
            secao = x
        m = DATA.match(x)
        if not m or m.group(1) not in MESES:
            i += 1
            continue
        d = date(int(m.group(3)), MESES[m.group(1)], int(m.group(2))).isoformat()
        j = i + 1
        cab = {}
        while j < len(L) and (j == i + 1 or re.match(r'^(Referee|Attendance|Venue)', L[j])) and not DATA.match(L[j]):
            k = L[j].split(':', 1)
            if len(k) == 2 and k[0] in ('Referee', 'Attendance'):
                cab[k[0]] = k[1].strip()
            j += 1
        # notas antes do mandante ("South Melbourne won 4-2 on Aggregate", "Match awarded to ...", "After Extra Time")
        notas = []
        while j < len(L) and NOTA.search(L[j]):
            notas.append(L[j])
            j += 1
        # mandante: a primeira linha depois do cabeçalho; placar: "n", "-", "n"
        mand = limpa(L[j]) if j < len(L) else ''
        k = j + 1
        while k + 2 < len(L) and not (re.fullmatch(r'\d+', L[k]) and L[k + 1] == '-' and re.fullmatch(r'\d+', L[k + 2])):
            if DATA.match(L[k]):
                break
            k += 1
        if k + 2 >= len(L) or DATA.match(L[k]):
            i += 1
            continue
        gm, gv = int(L[k]), int(L[k + 2])
        kv = k + 3
        while kv < len(L) and NOTA.search(L[kv]):
            notas.append(L[kv])
            kv += 1
        vis = limpa(L[kv]) if kv < len(L) else ''
        bloco_m = L[j:k]
        fim = k + 4
        while fim < len(L) and not DATA.match(L[fim]) and not re.match(r'^Round \w+$', L[fim]):
            fim += 1
        bloco_v = L[k + 3:fim]
        gl = lambda b: ' '.join(y for y in b if re.match(r'^Goals?:', y))
        rod = re.match(r'Round (\w+)', secao)
        out.append(dict(data=d, mandante=mand, visitante=vis, gm=gm, gv=gv, secao=secao, rodada=rod.group(1) if rod else None,
                        publico=cab.get('Attendance'), arbitro=cab.get('Referee'), gols_m=gl(bloco_m), gols_v=gl(bloco_v),
                        notas=' | '.join(notas)))
        i = k + 3
    return out


def tabela(arq):
    L = texto(arq)
    out, grupo = [], ''
    i = 0
    while i < len(L):
        if re.search(r'(?i)table', L[i]) and len(L[i]) < 60 and not L[i].startswith('Results'):
            grupo = L[i]
        if re.fullmatch(r'\d+', L[i]) and i + 9 < len(L) and not re.fullmatch(r'-?\d+', L[i + 1]) \
                and all(re.fullmatch(r'-?\d+', L[i + k]) for k in range(2, 10)):
            n = [int(L[i + k]) for k in range(2, 10)]
            out.append(dict(grupo=grupo, pos=int(L[i]), nome=L[i + 1], j=n[0], v=n[1], e=n[2], d=n[3], gp=n[4], gc=n[5], pts=n[7]))
            i += 10
            continue
        i += 1
    return out


def rodadas(pasta):
    """As páginas RoundNN.html e Playoff.html de 1994/95 a 2003/04 ("Played (11/10/1996) <estádio>", "Referee : X, Crowd : N",
    mandante, escalação, "Goals : ...", "n", "-", "n", visitante): [{data, mandante, visitante, gm, gv, pagina, publico}]."""
    import glob
    import os
    out = []
    for f in sorted(glob.glob(f'{CACHE}ark_NSL_{pasta}_*.html')):
        pag = os.path.basename(f)[len(f'ark_NSL_{pasta}_'):-5]
        if not re.match(r'Round\d+|Playoff', pag):
            continue
        L = texto(os.path.basename(f))
        i = 0
        while i < len(L):
            m = re.match(r'^Played\s*\((\d{1,2})/(\d{1,2})/(\d{4})\)', L[i])
            if not m:
                i += 1
                continue
            d = date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()
            j = i + 1
            pub = None
            while j < len(L) and re.match(r'^(Referee|Crowd)', L[j]):
                c = re.search(r'Crowd\s*:\s*([\d,]+)', L[j])
                pub = c.group(1) if c else pub
                j += 1
            while j < len(L) and NOTA.search(L[j]):
                j += 1
            mand = limpa(L[j]) if j < len(L) else ''
            k = j + 1
            while k + 2 < len(L) and not (re.fullmatch(r'\d+', L[k]) and L[k + 1] == '-' and re.fullmatch(r'\d+', L[k + 2])):
                if L[k].startswith('Played'):
                    break
                k += 1
            if k + 2 >= len(L) or L[k].startswith('Played'):
                i += 1
                continue
            out.append(dict(data=d, mandante=mand, visitante=limpa(L[k + 3]) if k + 3 < len(L) else '', gm=int(L[k]),
                            gv=int(L[k + 2]), pagina=pag, publico=pub))
            i = k + 3
    return out
