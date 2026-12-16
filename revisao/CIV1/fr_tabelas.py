"""Revisão CIV1: lê as tabelas ({{Foot classement |pos|clube|pts|J|G|N|P|bp|bc}}) dos artigos de temporada da Wikipédia fr
(cache data/cache/revisao/CIV1/fr_<rotulo>.json). Devolve {rotulo: [blocos]}, cada bloco = (título da seção, [linhas])."""
import json, re, glob, os

ROW = re.compile(r"\{\{Foot classement\s*\|([^\n]*)")


def limpa_nome(c):
    c = re.sub(r"\{\{[^}]*\}\}", "", c)
    m = re.search(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", c)
    nome = m.group(2) if m else c
    return re.sub(r"''.*?''", "", nome).strip()


def tabelas():
    out = {}
    for f in sorted(glob.glob('data/cache/revisao/CIV1/fr_[12]*.json')):
        rot = os.path.basename(f)[3:-5]
        t = json.load(open(f, encoding='utf-8'))['parse']['wikitext']
        blocos, sec, cur = [], '', None
        for ln in t.split('\n'):
            h = re.match(r"^(=+)\s*(.*?)\s*=+\s*$", ln)
            if h:
                sec = h.group(2)
            if re.search(r"Foot classement d.but", ln):
                cur = (sec, [])
                blocos.append(cur)
                continue
            m = ROW.match(ln.strip())
            if m and cur is not None:
                corpo = m.group(1)
                corpo = re.sub(r"\[\[([^\]|]*)\|([^\]]*)\]\]", r"[[\2]]", corpo)
                corpo = re.sub(r"\}\}\s*$", "", corpo.strip())
                partes, prof, cur_p = [], 0, ''
                for ch in corpo:  # separa nos "|" fora de {{ }}
                    if ch == '{':
                        prof += 1
                    elif ch == '}':
                        prof -= 1
                    if ch == '|' and prof == 0:
                        partes.append(cur_p.strip())
                        cur_p = ''
                    else:
                        cur_p += ch
                partes.append(cur_p.strip())
                pos = partes[0]
                nome = limpa_nome(partes[1]) if len(partes) > 1 else ''
                nums = []
                for p in partes[2:]:
                    if re.fullmatch(r"-?\d+", p):
                        nums.append(int(p))
                    elif p.startswith('bgcolor') or p == '':
                        continue
                    else:
                        break
                cur[1].append({'pos': pos, 'nome': nome, 'nums': nums, 'bruto': ln.strip()[:200]})
        out[rot] = blocos
    return out


if __name__ == '__main__':
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    for rot, bl in tabelas().items():
        for sec, ls in bl:
            print(rot, '|', sec, '|', len(ls), [(r['pos'], r['nome'], r['nums']) for r in ls][:3])
