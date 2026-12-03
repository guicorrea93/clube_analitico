import sys, re, collections; sys.path.insert(0,'revisao/RC4/G2')
from comum import P, B
slug=sys.argv[1]
pat=re.compile(r"\b(awarded|victory|postponed|abandoned|withdrew|match|played|result stands|remaining|minutes|replay|annulled|suspended|ineligible|walkover|extra-time|penalties|after|due to|the|and|from|was|were|not)\b", re.I)
for nome,src in (('P',P(slug)),('B',B(slug))):
    n=0; ex=[]
    for t,lst in src['pa'].items():
        for x in lst:
            o=(x['observacao'] or '')
            if pat.search(o): n+=1; ex.append((t,x['data'],x['mandante'],x['visitante'],o[:120]))
    sd=sum(1 for t,lst in src['pa'].items() for x in lst if not x['data'] or str(x['data']).startswith('0000'))
    st=sum(1 for t,lst in src['pa'].items() for x in lst if (x['observacao'] or '').strip()=='*')
    print(nome,'obs com inglês:',n,'| sem data:',sd,'| obs "*":',st)
    for e in ex[:15]: print('  ',e)
