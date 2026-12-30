import csv,sys,collections
S=sys.argv[1]
def L(p): return list(csv.DictReader(open(p,encoding='utf-8'),delimiter=';'))
Cf=L(S+'/fc67_competicoes.csv'); Ce=L(S+'/e7eb_competicoes.csv')
Of=L(S+'/fc67_ordem-de-importancia.csv'); Oe=L(S+'/e7eb_ordem-de-importancia.csv')
pc={}
for r in Of+Oe: pc[r['pais']]=r['conf']
uefa=lambda p: pc.get(p)=='UEFA'
F={r['id']:r for r in Cf}; E={r['id']:r for r in Ce}
print('total f',len(F),'e',len(E))
sumiu=[i for i in F if i not in E and uefa(F[i]['pais'])]
novo=[i for i in E if i not in F and uefa(E[i]['pais'])]
print('UEFA sumiu',len(sumiu)); [print('  -',i,F[i]['parte_de'] or '', F[i]['inicio'],F[i]['fim']) for i in sumiu]
print('UEFA novo',len(novo)); [print('  +',i,'| parte_de=',E[i]['parte_de'],'| slug=',E[i]['slug'],E[i]['inicio'],E[i]['fim']) for i in novo]
mud=collections.Counter(); lst=collections.defaultdict(list)
for i in F:
    if i in E and uefa(F[i]['pais']):
        for c in F[i]:
            if F[i][c]!=E[i][c]: mud[c]+=1; lst[c].append(i)
print('UEFA campos mudados',mud)
for c in ('inicio','fim','slug','parte_de','divisao','escopo','tipo','nome','pais'):
    for i in lst[c]: print('  ',c,i,repr(F[i][c]),'->',repr(E[i][c]))
