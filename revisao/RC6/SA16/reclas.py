import re,sys
for ano in sys.argv[1:]:
    t=open(f'data/coleta/col-2/wikipedia/es_{ano}.txt',encoding='utf-8').read()
    i=t.lower().find('== tabla de reclasificaci')
    if i<0: i=t.lower().find('reclasificaci')
    seg=t[i:i+12000]
    j=seg.find('|}'); seg=seg[:j]
    print('###',ano)
    rows=seg.split('|-')
    for r in rows:
        r=r.replace('\n','')
        m=re.search(r"'''?(\d+)\.?'''?.*?\[\[([^\]|]+)(?:\|([^\]]+))?\]\](.*)",r)
        if m:
            nums=re.findall(r"-?\d+",re.sub(r"style=\"[^\"]*\"|bgcolor=[^|]*","",m.group(4)))
            print(m.group(1), (m.group(3) or m.group(2)), nums[:9])
