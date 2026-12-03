import json,sys
def carregar(slug):
    t=open(f'data/cache/revisao/RC4/site/{slug}.js',encoding='utf-8').read()
    i=t.index('window.DADOS_COMP = ')+len('window.DADOS_COMP = ')
    s=t[i:].strip()
    if s.endswith(';'): s=s[:-1]
    # may have trailing statements
    dec=json.JSONDecoder()
    obj,_=dec.raw_decode(s)
    return obj
if __name__=='__main__':
    d=carregar(sys.argv[1])
    print(list(d.keys()))
    for k,v in d.items():
        print(k,type(v).__name__, (len(v) if hasattr(v,'__len__') else v))
    print(json.dumps(d['ED'][:3],ensure_ascii=False)[:800])
    e=d['EDS']
    if isinstance(e,list): x=e[0]
    else: k0=list(e)[0]; x=e[k0]; print('key',k0)
    print(json.dumps(x,ensure_ascii=False)[:3000])
