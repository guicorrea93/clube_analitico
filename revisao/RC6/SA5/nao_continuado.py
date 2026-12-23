"""RC6/SA5: efeito do defeito do leitor comum (coleta/comum-sulamerica/rsssf_sul.py, _continuados): a regex
"continu|resum|complet|finished on|played on" também casa com "not continued", e o jogo suspenso e não continuado é
juntado ao próximo jogo com o MESMO mandante e visitante nas 400 linhas seguintes (o 1º some como "duplicado").
Aqui: cada linha "Suspended ...; not continued" (sem placar oficial na nota) das páginas da RSSSF usadas pela arg-1 e
pela arg-2, e se há um jogo com o mesmo mandante x visitante depois dela na mesma página (o caso em que o leitor erra).
Só leitura. Uso: python -I revisao/RC6/SA5/nao_continuado.py"""
import glob, html, re, sys
sys.stdout.reconfigure(encoding="utf-8")
JOGO = re.compile(r"^\s*(?:\{\d+\}\s*)?(?P<m>[^\t\[{]+?)(?:\t|\s{2,}|\s(?=\d+\s*-\s*\d+\s))\s*(?P<gm>\d+)\s*-\s*(?P<gv>\d+)(?:\t|\s+)\s*(?P<v>[^\t\[{]+?)\s*(?:\{\d+\})?\s*(?P<nota>\[.*)?$")
OFICIAL = re.compile(r"awarded|won the points|points? (?:were )?given|lost points|won points|lost the points|annul", re.I)
casos = 0
nlidas = 0
for pag in sorted(glob.glob("data/coleta/arg-1/rsssf/*.html") + glob.glob("data/coleta/arg-2/rsssf/*.html")):
    txt = open(pag, encoding="latin-1").read()
    txt = re.sub(r"</?pre[^>]*>", "\n", txt, flags=re.I)
    linhas = [html.unescape(re.sub(r"<[^>]+>", "", l)).replace("\xa0", " ") for l in txt.split("\n")]
    jogos = []
    for n, l in enumerate(linhas, 1):
        m = JOGO.match(l)
        if m:
            jogos.append((n, re.sub(r"\s+", " ", m.group("m").strip()), re.sub(r"\s{2,}.*", "", m.group("v").strip()), m.group("gm"), m.group("gv"), m.group("nota") or ""))
    for i, (n, a, b, gm, gv, nota) in enumerate(jogos):
        if re.search(r"not continued|never continued", nota, re.I):
            nlidas += 1
        if re.search(r"not continued|never continued", nota, re.I) and re.search(r"suspend|interrupt|abandon", nota, re.I) \
                and not OFICIAL.search(nota):
            prox = [j for j in jogos[i + 1:i + 400] if j[1] == a and j[2] == b]
            if prox:
                casos += 1
                k = prox[0]
                print(f"{pag.split('/')[-1]}:{n} {a} {gm}-{gv} {b} {nota.strip()[:60]}  ->  próximo igual na linha {k[0]}: "
                      f"{k[1]} {k[3]}-{k[4]} {k[2]} {k[5][:50]}")
print(f"linhas não continuadas lidas: {nlidas}")
print(f"casos em que o leitor junta o jogo não continuado ao seguinte: {casos}")
