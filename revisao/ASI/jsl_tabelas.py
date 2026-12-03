"""Compara a classificação final do banco (JSL 1965-1991/92) com o 年間順位 da Wikipédia ja (que cita o
'日本サッカーリーグ全史', livro oficial). Uso: python -I revisao/ASI/jsl_tabelas.py"""
import sqlite3, sys, os, re, urllib.parse
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.getcwd(), "revisao", "ASI"))
from jpn_nomes import nome
import baixar
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
anos = [str(a) for a in range(1965, 1985)] + ["1985/86", "1986/87", "1987/88", "1988/89", "1989/90", "1990/91", "1991/92"]
ok = 0; ruins = []
for t in anos:
    tit = f"{t}年のJSL" if "/" not in t else f"{t[:4]}年-{int(t[:4])+1}年のJSL"
    if t == "1985/86": tit = "1985年のJSL"
    arq = baixar.pegar("https://ja.wikipedia.org/w/index.php?title=" + urllib.parse.quote(tit) + "&action=raw")
    if not arq: print(t, "sem página"); continue
    s = open(arq, encoding="utf-8").read()
    i = s.find("年間順位"); j = s.find("|}", i)
    w = []
    for row in re.split(r"\n\|-", s[i:j])[1:]:
        cel = [x.strip() for x in re.split(r"\|\||\n\||\n!", row)]
        cl = None; k0 = None
        for k, x in enumerate(cel):
            if "[[" in x or (nome(x) and not re.search(r"\d", x)):
                cl = nome(x); k0 = k; break
        if not cl: continue
        nums = []
        for x in cel[k0+1:]:
            x = re.sub(r"'''|<[^>]*>|\{\{[^}]*\}\}", "", x).replace("−", "-").replace("△", "-").replace("▲", "-").strip()
            m = re.match(r"^[+-]?\d+$", x)
            if m: nums.append(int(x))
        w.append((cl, nums))
    b = c.execute("""select cl.nome, cf.posicao, cf.jogos, cf.vitorias, cf.empates, cf.derrotas, cf.gols_pro, cf.gols_contra, cf.pontos from classificacao_final cf join clube cl using(clube_id)
        join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug='jpn-1' and e.temporada=? order by posicao""", (t,)).fetchall()
    difs = []
    for k, (cl, nums) in enumerate(w):
        bb = b[k] if k < len(b) else None
        if not bb or bb[0] != cl: difs.append(f"pos {k+1}: wiki {cl} x banco {bb[0] if bb else '-'}"); continue
        # números do banco presentes em ordem na lista da wiki?
        alvo = [bb[3], bb[4], bb[5], bb[6], bb[7]]
        if bb[8] is not None and bb[8] not in nums[:1]: difs.append(f"{cl}: pontos wiki {nums[:1]} banco {bb[8]}")
        s_n = " ".join(map(str, nums))
        if " ".join(map(str, alvo)) not in s_n: difs.append(f"{cl}: wiki {nums} banco V-E-D-GP-GC {alvo}")
    if len(w) != len(b): difs.append(f"linhas wiki {len(w)} banco {len(b)}")
    if difs: ruins.append(t); print(t, "DIFERENTE:", *difs, sep="\n   ")
    else: ok += 1
print("JSL: iguais", ok, "de", len(anos), "; diferentes:", ruins)
