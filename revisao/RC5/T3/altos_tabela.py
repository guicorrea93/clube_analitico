"""RC5/T3: monta a tabela do tela_T3.md (um id alto por linha): URL de uma tela, o que a tela mostra (pódio da 1ª edição
citada e o resultado da comparação site x pacote nas edições abertas) e ok/não ok, com as notas da conferência manual.
Uso: python -I revisao/RC5/T3/altos_tabela.py > revisao/RC5/T3/altos_tabela.md"""
import json, re, sys, csv
from urllib.parse import quote
sys.stdout.reconfigure(encoding="utf-8")
SCR = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5"
alvos = json.load(open("revisao/RC5/T3/altos_alvos.json", encoding="utf-8"))
item = {r["id"]: r["item"] for r in csv.DictReader(open(SCR + r"\altos_T3.csv", encoding="utf-8"))}
blocos = {}; cur = None
for l in open("revisao/RC5/T3/altos_comparar.txt", encoding="utf-8"):
    if l.startswith("## "): cur = l.split()[1]; blocos[cur] = []
    elif cur: blocos[cur].append(l.rstrip("\n"))
reb = {l.split()[0]: l.split("|", 1)[1].strip() for l in open("revisao/RC5/T3/altos_rebaixados.txt", encoding="utf-8")}
NOTA = {  # conferência manual (texto das telas e prints)
 "BRARS1-012": ("não ok", "Resumo 1918: aviso da D-27 e título não conta (ok), mas o Pódio e a Classificação mostram só o Brasil de Pelotas; Cruzeiro-RS e 14 de Julho (co-campeões no banco, tabela edicao_co_campeao) não aparecem -> T3-N04"),
 "SDN1-003": ("não ok", "pódios = lista da RSSSF (ok), mas o aviso da D-44 (competicao.observacao: 'a contagem de títulos usada no Sudão difere...') não aparece em tela nenhuma (História, Resumo) -> T3-N05; a nota própria de 1988 também não (Resumo 1988 só com Al-Hilal 1º e Al-Merreikh 2º), como a RECONF já diz"),
 "EC-001": ("ok", "edições do id = pacote; 1972 tem a regressão do RC5-023 (Pódio Emelec 1º, El Nacional 2º, sem 3º; Classificação com Barcelona 1º): fica com o RC5-023"),
 "CO-001": ("ok", "vices = pacote; 1989 sem Pódio, com a nota 'Sem campeão: título não concedido...' (o vice pelo 2º do RC4-025 saiu)"),
 "CO-006": ("ok", "1989: 242 jogos, sem Pódio (sem campeão); 1976, 1986, 1988 = pacote"),
 "MEX1-001": ("ok", "1930/31 e 2020 Clausura sem Pódio (sem campeão nem vice), D-31"),
 "SLV1-001": ("ok", "2020 Clausura sem Pódio e sem campeão, com a nota; Classificação = pacote"),
 "CUW1-002": ("ok", "2023/24: 'Sem campeão: torneio não terminado (abandonado)', sem Pódio, Classificação com os 10 clubes"),
 "BRPA1-001": ("ok", "1971: Pódio Paysandu 1º e Remo 2º, sem jogos (JOGOS —), artilheiro Bené 20"),
 "BRPA1-004": ("ok", "1908 vice Sport Club do Pará, 1924 vice Paysandu, 1971 vice Remo"),
 "MLI1-003": ("ok", "1993/94 só Stade Malien 1º, com a nota da D-45; 1990/91 'Sem campeão: anulado (golpe de Estado de março de 1991)'"),
 "NGA1-001": ("ok", "1985 só New Nigerian Bank 1º ('A RSSSF só traz o campeão'); 1995 e 1998 = pacote"),
 "HAI1-003": ("ok", "2025/26 Clôture: Violette 1º, Baltimore 2º, sem jogos"),
 "TRI1-008": ("ok", "1982 e 1983: Defence Force 1º, Forest Reserve Estate Police 2º, nota 'Campeão da National League (liga da federação; D-41)'"),
 "SUR1-001": ("ok", "1966: só Transvaal 1º (sem vice), nota de jogos incompletos; Robinhood 6º e os 7 clubes sem linha na lista de baixo (D-38)"),
 "UAE1-002": ("ok", "1982/83: Pódio Al-Wasl 1º (25 pontos), Sharjah 2º; 'só a tabela final desta edição'"),
 "NED1-001": ("ok", "1892/93 Koninklijke HFC campeão com a nota da D-40; 1896/97 RAP"),
 "TUR1-001": ("ok", "1946 (Millî Küme): edição não oficial (sem título), tabela Fenerbahçe 1º, Beşiktaş 2º, Kayagücü 3º"),
 "CHICOPA-001": ("ok", "1983 = Copa Polla Gol: 210 jogos, U. Católica 1º, O'Higgins 2º, Palestino 3º, 20 clubes"),
 "VENCOPA-002": ("ok", "1971: vice UD Canarias, com a nota da divergência (D-57 c)"),
 "BRAPR1-001": ("ok", "1923 e 1940: Operário-PR em 2º com a etiqueta 'vice oficial' no Pódio"),
 "CL4-009": ("ok", "1933: São Paulo-RS 1º (5 V), nome sem caractere quebrado"),
 "BRARS1-001": ("ok", "1933: São Paulo-RS 1º, nome sem caractere quebrado"),
 "A2-009": ("ok", "pódios 1950 (Radium, Botafogo-SP), 1979, 2001, 2002 = pacote; 'acesso' não tem marca na tela da A2 (só em Participantes do Paulista); a Corrida de 2001 pinta 15º-16º de rebaixamento, que vem da zona do classificacao_rodada.csv do pacote (o classificacao_final de 2001 não tem rebaixado): ver nota no fim"),
}
print("| id | competição | tela (URL) | o que a tela mostra | ok? |")
print("|---|---|---|---|---|")
tot = ok = 0
for aid, v in alvos.items():
    slug = v["slug"]; eds = v["eds"][:8]
    url = f"https://clubeanalitico.pages.dev/?c={slug}#campeonato/resumo/{quote(eds[0])}" if eds else f"https://clubeanalitico.pages.dev/?c={slug}#historia/podio"
    b = blocos.get(aid, [])
    pods = [l for l in b if "pódio site:" in l]; difp = [l for l in pods if "DIF PÓDIO" in l]
    cls = [l for l in b if "classificação:" in l]
    dc = sum(int(re.search(r"diferenças: (\d+)", l).group(1)) for l in cls)
    p0 = re.search(r"\| pódio site: (.*?) \|", pods[0]).group(1) if pods else "-"
    txt = f"{eds[0] if eds else ''}: Pódio {p0}; {len(eds)} edição(ões) abertas{' (de ' + str(len(v['eds'])) + ')' if len(v['eds']) > 8 else ''}: pódio = pacote em {len(pods) - len(difp)}/{len(pods)}, Classificação (20 primeiras linhas) com {dc} diferença(s) do pacote"
    st = "ok" if not difp and dc == 0 else "ver nota"
    if aid in reb: txt += f"; rebaixados: a tela só marca na faixa da Corrida ({reb[aid][:160]})"
    if aid in NOTA: st, n = NOTA[aid]; txt += f". {n}"
    tot += 1; ok += st == "ok"
    print(f"| {aid} | {slug} | {url} | {txt} | {st} |")
print(f"\n{tot} ids altos conferidos na tela; ok: {ok}; não ok: {tot - ok}", file=sys.stderr)
