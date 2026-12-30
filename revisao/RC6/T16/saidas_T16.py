"""RC6/T16 (30/12/2026; de RC6/T15): grava as 3 entregas em SAIDA: reconf_T16.csv, abertos_T16.csv (as linhas desses ids em
origin/main:docs/revisao/achados.csv, como estão) e novos_T16.csv (cabeçalho de achados.csv). Só leitura do repositório.
Uso: python -I -X utf8 revisao/RC6/T16/saidas_T16.py SAIDA"""
import csv, os, subprocess, sys
S = sys.argv[1]
ach = subprocess.run(['git', 'show', 'origin/main:docs/revisao/achados.csv'], capture_output=True).stdout.decode('utf-8')
linhas = ach.splitlines(keepends=True); cab = linhas[0]
reconf = [
    ('SP-028', 'aberto',
     "ca38f178 recarregou a bra-sp-1 pelo f0a64d701 e o bra-sp-1.js ficou igual byte a byte ao de 9f10f112: o item não foi tratado. No banco seguem "
     "'Red Bull Bragantino II' (clube 1381), Humberto Primeiro com cidade 'Vila Mariana' e, em clube_nome, União Barbarense com 'União Bandeirante' "
     "e Inter de Limeira com 'Internacional'/'Internacional-SP' (no ar)."),
    ('RC-005', 'aberto',
     "ca38f178 recarregou a bra-serie-d pelo f0a64d701; o bra-serie-d.js ficou igual byte a byte ao de 9f10f112. Situação no ar: Série D 2014 com "
     "197 jogos com placar e 506 gols; os 3 W.O. (Itaporã x Villa Nova-MG, Anapolina x Itaporã, Barueri x CEOV Operário) já saíram da soma e estão "
     "sem placar (sp, 'awd'). Contra a Wikipédia pt (199 jogos, 503 gols) sobram 3 gols e a contagem de jogos (197 + 3 W.O. = 200) a explicar."),
    ('BRAPR1-011', 'aberto',
     "ca38f178 recarregou a bra-pr-1 (36 terceiros e o vice de 1926 mudaram), mas os escudos não: 48 de 144 clubes com escudo, 96 sem (ESC +0 -0), "
     "como em 29/12 (no ar)."),
    ('RC5-098', 'aberto',
     "ca38f178 recarregou a bra-sp-2 pelo f0a64d701 e o bra-sp-2.js ficou igual byte a byte ao de 9f10f112. A parte da bra-sp-2 já está feita: "
     "2001 tem o 7º campo (pênaltis) em 61 de 240 jogos (ex.: Juventus-SP 0-0 América-SP, pên. 3-4) e a aba Jogos no ar mostra 'pên. 3 × 2' "
     "(Comercial-RP 3 × 3 Rio Preto). A nor-1 1987 (fora deste commit) tem o 7º campo em 33 de 132 jogos nos dados, mas a rodada aberta na tela "
     "não tinha pênaltis: falta ver a tela para fechar."),
    ('RC5-453', 'aberto',
     "ca38f178 mudou no index.html só a VERSAO (4b2653b470 -> cdbad99664): a função duelo() segue igual; o texto sem adversário comum continua "
     "como no achado (no ar)."),
]
with open(os.path.join(S, 'reconf_T16.csv'), 'w', encoding='utf-8', newline='') as o:
    w = csv.writer(o); w.writerow(['id', 'situacao_nova', 'nota']); w.writerows(reconf)
ids = {r[0] for r in reconf}
with open(os.path.join(S, 'abertos_T16.csv'), 'w', encoding='utf-8', newline='') as o:
    o.write(cab); n = 0
    reg, buf = [], ''
    for l in linhas[1:]:
        buf += l
        if buf.count('"') % 2 == 0: reg.append(buf); buf = ''
    for l in reg:
        if l.split(',', 1)[0] in ids: o.write(l); n += 1
print('abertos', n)
col = next(csv.reader([cab]))
N = [
 ['T16-N01', 'bra-to-1; bra-serie-c', 'E nomes da fonte (clube_nome) apagados pela recarga de outro pacote', '-', 'Paraíso',
  "Banco (ca38f178, carga do f0a64d701): o clube 2112 'Paraíso' (TO) ficou só com 'Paraíso' (rsssf) e 'Intercap' (fn) em clube_nome; faltam "
  "'Paraíso' (ogol, 2008-2018) e 'Intercap' (rsssf, 2010-2012), que estão nos nomes_fonte do pacote da bra-to-1 (f0a64d701). Causa: as duas "
  "linhas tinham sido gravadas pelo pacote antigo da bra-serie-c (6121ddd97: 'Paraíso' com ogol:Paraíso:1995 e rsssf:Intercap:1995), com "
  "pacote='bra-serie-c'; a bra-to-1, carregada depois, não as regravou (INSERT OR IGNORE pela chave nome_chave+fonte+clube) e a recarga da Série C "
  "(que agora dá o Intercap 1995 ao cadastro Intercap) apagou as linhas dela (DELETE FROM clube_nome WHERE pacote = 'bra-serie-c'). Não aparece "
  "na tela (só serve para casar nomes em cargas futuras)",
  "pacote f0a64d701 data/coleta/bra-to-1/pacote/clubes.csv: 'Paraíso,TO,Paraíso do Tocantins,BRA,fn:Intercap:2009|ogol:Paraíso:2008-2018|"
  "rsssf:Intercap:2010-2012|rsssf:Paraíso:2007-2018' | SUGESTÃO: recarregar a bra-to-1 pelo mesmo f0a64d701 (devolve as 2 linhas) e, para não "
  "repetir, a carga passar o pacote da linha ao outro pacote que também dá o nome (ou regravar os nomes dos pacotes que dividem o clube) antes do "
  "DELETE por pacote; mexer em: futebol/carregar_pacotes.py (clube_nome, RC4-020)",
  'data/coleta/bra-to-1/pacote/clubes.csv ; revisao/RC6/T16/pacote_banco_painel.py (banco_clube_nome_falta)', 'baixa', 'banco-painel', 'aberto'],
]
with open(os.path.join(S, 'novos_T16.csv'), 'w', encoding='utf-8', newline='') as o:
    w = csv.writer(o); w.writerow(col); w.writerows(N)
print('novos', len(N), 'colunas', len(col), [len(x) for x in N])
