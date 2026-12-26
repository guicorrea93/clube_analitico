import re, sys, pathlib
S = pathlib.Path(sys.argv[1]); doc = pathlib.Path(sys.argv[2])
M = [
 ("URS1-D1",230,"URSS (regra da Europa)","A: refundação = outro clube (D-29 a), mesmo com um artigo só na Wikipédia en"),
 ("RUS1-D2",231,"Rússia","A: o Rotor de 2020/21 (Rotor-Volgograd de 2016) com chave própria"),
 ("UKR1-D1",232,"Ucrânia","A: Karpaty (2020), Metalist (2019) e Obolon (2013) refundados à parte"),
 ("KAZ1-D3",233,"Cazaquistão","A: o Elimai de 2024-2026 à parte do Yelimay/Spartak Semey"),
 ("ARM1-D2",234,"Armênia","B: os dissolvidos e 'revividos' à parte (Kilikia, Lori, Impuls, BKMA, Araks)"),
 ("ARM1-D1",235,"Armênia","A: o Pyunik um clube só (o de 2001 assumiu a história), com nota"),
 ("URS1-D2",236,"URSS","A: o Dinamo Odessa de 1938-1939 à parte do Chornomorets"),
 ("RUS1-D1",237,"Rússia","B: Torpedo-ZIL, Torpedo-Metallurg e FC Moscow um clube só (troca de nome)"),
 ("BLR1-D1",238,"Bielorrússia","A: o clube de Mogilev num cadastro só, 'Dnyapro Mogilev' como nome de época em 2019"),
 ("KAZ1-D1",239,"Cazaquistão","A: o time de Shortandy/Stepnogorsk (1997-1999) à parte do Okzhetpes; o de 1999 rebaixado"),
 ("GEO1-D1",240,"Geórgia","A: TSU Tbilisi e Shevardeni-1906 separados, como está"),
 ("GEO1-D2",241,"Geórgia","A: Merani-91/Merani-Olimpi = FC Tbilisi (troca de nome); o Merani de 2006/07 à parte"),
 ("MDA1-D1",242,"Moldávia","B: o Steaua de 2004/05 no Rapid Ghidighici de 1950"),
 ("KAZ1-D2",243,"Cazaquistão","A: 1996, o 4º, o 9º e o 11º sem a marca de rebaixado (saíram da liga), com nota"),
 ("ARM1-D3",244,"Armênia","A: 1995 com os rebaixados da RSSSF, com nota da divergência"),
]
REGRAS = [
 (245,"todas as coletas","Intervalo de datas (D-228) quando uma fonte independente (ogol, Soccerway) dá o dia do jogo dentro do intervalo: fica o dia ou fica sem data?",
  "A: fica o dia da fonte independente, com a nota \"data entre ... (a página dá só o intervalo; dia do <fonte>)\"",
  """- **Hoje:** a coleta África (541ed9fe) deixou 293 jogos com o dia do ogol ou do Soccerway dentro do intervalo (egy 126, nig 54, alg 36, mar 30, mtn 14, ben 10, mli 10, cgo 7, lbr 4, sey 2); a revisão (AF5 a AF8) conferiu que o ogol e o Soccerway dão exatamente aquele dia àquele jogo. A D-228 diz "sem data".
- **Opções:** A) fica o dia da fonte independente, com a nota; B) sem data sempre (os 293 perdem a data); C) só quando duas fontes independentes concordam.
- **Recomendação:** A. A D-228 tira a data quando ninguém sabe o dia; aqui uma fonte que não copia a RSSSF sabe, e a nota guarda o intervalo da página.
- **Ids:** RC5-226, AF5..AF8 (25/12)."""),
 (246,"todas as coletas","Dia marcado como incerto na página (\"[Oct 28?]\", \"[date?]\" com dia): fica o dia ou fica sem data?",
  "A: fica o dia, com a nota \"data incerta (a página: 28/10?)\"",
  """- **Hoje:** o leitor grava o dia com "?" como data certa e sem nota (cgo-1 19 jogos, zam-1 10; um deles faz o Mufulira Wanderers jogar 2 vezes no mesmo dia em 1972); outras coletas já põem a nota (FIJ2-010).
- **Opções:** A) fica o dia, com a nota "data incerta"; B) sem data, com a nota "data provável ..." (como a D-228); C) como está.
- **Recomendação:** A. O dia provável é a melhor informação que existe; a nota avisa. Se o dia cria clube com 2 jogos no mesmo dia, fica sem data.
- **Ids:** RC5-234 (AF6-N03)."""),
 (247,"todas as coletas","D-02 (ordem pela fase alcançada) com grupos de tamanhos diferentes: comparar os eliminados por pontos crus ou por pontos por jogo?",
  "A: pontos por jogo (depois saldo por jogo e gols pró por jogo)",
  """- **Hoje:** a D-02 com os pontos crus põe embaixo quem jogou o grupo menor (alg-1 1963/64: o ES Sétif, 2º do seu grupo, cai de 7º para 34º; cod-1 2016/17: o AS Dauphin Noir de 9º para 15º; sdn-1 2025: o Umm Mughad de 10º para 17º; também cod-1 2008/09, 2010, 2015/16, 2017/18, gha-1 1970, tan-1 2007).
- **Opções:** A) entre os que pararam na mesma fase, pontos por jogo (depois saldo e gols pró por jogo); B) pontos crus, como está; C) a posição dentro do grupo primeiro (todos os 2ºs, depois os 3ºs...), depois pontos por jogo.
- **Recomendação:** A. É a regra mais simples que trata os grupos de tamanhos diferentes com justiça; onde a federação publica uma ordem, a tabela publicada vale (D-74).
- **Ids:** RC5-240 (AF8-N06)."""),
]
blocos = {}
for p in ("URS1","RUS1","UKR1","BLR1","KAZ1","GEO1","ARM1","MDA1"):
    f = S/f"decisoes_{p}.md"
    if not f.exists(): continue
    t = f.read_text(encoding="utf-8")
    for b in re.split(r"(?m)^(?=### )", t):
        if b.startswith("### "): blocos[b[4:].split()[0]] = b.rstrip()+"\n"
assert {m[0] for m in M} <= set(blocos), {m[0] for m in M} - set(blocos)
out = ["## Decisões novas (26/12/2026, Europa lote 1 e três regras comuns)", "",
 "1ªs revisões das 9 ligas da antiga URSS (urs-1, rus-1, ukr-1, blr-1, kaz-1, geo-1, arm-1, aze-1, mda-1) e três regras comuns",
 "vindas das reconferências da África. A D-230 é a regra geral de identidade na Europa (refundação = outro clube, D-29 a,",
 "mesmo com um artigo só na Wikipédia en); a D-235 é a exceção (o clube novo assumiu a história). **Todas respondidas em 26/12:",
 "recomendação.**", "", "| D | Competição | Pergunta | Recomendação |", "|---|---|---|---|"]
for k,d,c,r in M:
    tit = blocos[k].split("\n",1)[0][4:].split(" ",1)[1].replace("|","/")
    out.append(f"| D-{d} | {c} | {tit} | {r} (**respondida 26/12: recomendação**) |")
for d,c,q,r,_ in REGRAS:
    out.append(f"| D-{d} | {c} | {q.replace('|','/')} | {r} (**respondida 26/12: recomendação**) |")
out.append("")
for k,d,c,r in M:
    head, rest = blocos[k].split("\n",1)
    out.append(f"#### D-{d} ({k}) {head[4:].split(' ',1)[1]}\n{rest}")
for d,c,q,r,txt in REGRAS:
    out.append(f"#### D-{d} (regra comum) {q}\n{txt}\n")
sec = "\n".join(out)+"\n"
t = doc.read_text(encoding="utf-8")
anc = "## Tabela das decisões D-01 a D-25"; assert t.count(anc)==1 and "D-230" not in t
t = t.replace(anc, sec+anc, 1)
lin = "- **Regra nova (processo):**"; assert t.count(lin)==1
nova = ("- **D-230 a D-247 (Europa lote 1 e regras comuns, respondidas em 26/12):** recomendação em todas (D-230: refundação = outro clube"+chr(10)+
        "  na Europa; D-245: o dia do ogol/Soccerway dentro do intervalo fica, com nota; D-246: dia com \"?\" fica, com nota; D-247: D-02 por pontos por jogo).")
t = t.replace(lin, nova+chr(10)+lin, 1)
doc.write_text(t, encoding="utf-8"); print("ok", len(M)+len(REGRAS))
