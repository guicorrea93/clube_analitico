"""RC6 / AS5: conferência dos ids CHN1 no pacote atual (só leitura). Uso: python revisao/RC6/AS5/conferir_chn.py"""
import csv, sys, collections, subprocess, io

sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/chn-1/pacote/"


def ler(a):
    with open(P + a + ".csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ler_git(c, a):
    t = subprocess.run(["git", "show", f"{c}:{P}{a}.csv"], capture_output=True, check=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t)))


cl, pa, ed, ar, go = ler("classificacao_final"), ler("partidas"), ler("edicoes"), ler("artilheiros"), ler("gols")
pa0 = ler_git("eaf5088ad", "partidas")


def linha(t, clube):
    for r in cl:
        if r["temporada"] == t and r["clube"] == clube:
            return r


def mostra(t, clube, cols=("posicao", "pontos", "ajuste_pontos", "gols_pro", "gols_contra", "situacao", "observacao")):
    r = linha(t, clube)
    print(f"  {t} {clube}: " + (" | ".join(f"{c}={r[c][:160]}" for c in cols) if r else "NÃO ACHEI"))


print("CHN1-002 / 003 / 004 / 016 / 017 / 007 / 005")
for t, c in [("2000", "Xiamen Blue Lions"), ("2000", "Yanbian Funde"), ("2003", "Bayi"), ("2003", "Harbin Guoli"),
             ("2021", "Qingdao FC"), ("2020", "Cangzhou Mighty Lions"), ("2003", "Chongqing Liangjiang Athletic"),
             ("2019", "Shenzhen FC"), ("2021", "Dalian Professional"), ("2024", "Meizhou Hakka"),
             ("2003", "Yunnan Hongta"), ("2006", "Shanghai United"), ("2008", "Wuhan Optics Valley"), ("2012", "Dalian Shide"),
             ("2019", "Tianjin Tianhai"), ("2020", "Jiangsu FC"), ("2021", "Chongqing Liangjiang Athletic"),
             ("2022", "Guangzhou City"), ("2022", "Wuhan Yangtze River"), ("2022", "Hebei FC"), ("2023", "Dalian Professional"),
             ("2023", "Shenzhen FC"), ("2024", "Cangzhou Mighty Lions"),
             ("2004", "Dalian Shide"), ("2004", "Beijing Guoan"), ("2009", "Shenzhen FC"), ("2013", "Shanghai Shenhua"),
             ("2013", "Tianjin Jinmen Tiger"), ("2022", "Shanghai Shenhua"),
             ("1999", "Guangzhou City"), ("1999", "Guangzhou Matsunichi"), ("2003", "Sichuan First City"),
             ("2003", "Tianjin Jinmen Tiger"), ("2014", "Zhejiang FC"), ("2014", "Changchun Yatai"),
             ("2005", "Beijing Chengfeng"), ("2010", "Beijing Chengfeng"), ("2013", "Beijing Chengfeng"), ("2019", "Beijing Chengfeng"),
             ("2002", "Harbin Guoli"), ("2016", "Hebei FC"), ("2010", "Shanghai Shenxin"), ("2015", "Cangzhou Mighty Lions"),
             ("2007", "Guangzhou City"), ("2003", "Guangzhou City"), ("1997", "Yanbian Funde"), ("1997", "Bayi")]:
    mostra(t, c)


def jogos(data, a=None, b=None, base=pa):
    out = []
    for j in base:
        if j["data"] == data and (a is None or a in (j["mandante"], j["visitante"])) and (b is None or b in (j["mandante"], j["visitante"])):
            out.append(f"{j['data']} {j['hora']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} [{j['observacao'][:140]}]")
    return out


print("\nCHN1-008 mandos (atual)")
for d, a, b in [("2005-04-30", "Wuhan Optics Valley", "Beijing Chengfeng"), ("2005-08-31", "Wuhan Optics Valley", "Beijing Chengfeng"),
                ("2007-03-11", "Shandong Taishan", "Shanghai Shenhua"), ("2007-03-11", "Zhejiang FC", "Guangzhou City"),
                ("2007-06-16", "Zhejiang FC", "Dalian Shide"), ("2007-11-04", "Zhejiang FC", "Dalian Shide"),
                ("2007-04-11", "Zhejiang FC", "Dalian Shide"),
                ("2009-06-27", "Guangzhou City", "Shandong Taishan"), ("2009-06-28", "Guangzhou City", "Shandong Taishan"),
                ("2009-10-17", "Guangzhou City", "Shandong Taishan"), ("2011-04-02", "Changchun Yatai", "Henan FC"),
                ("2005-05-14", "Sichuan First City", "Beijing Chengfeng")]:
    print(" ", d, a, "x", b, "->", jogos(d, a, b) or "nenhum", "| antes:", jogos(d, a, b, pa0) or "nenhum")

print("\nCHN1-009 datas (atual x antes)")
for d0, d1, a, b in [("1996-09-08", "1996-09-10", "Shenzhen FC", "Shanghai Shenhua"), ("2005-09-11", "2005-09-09", "Shenzhen FC", "Dalian Shide"),
                     ("2008-09-07", "2008-10-26", "Beijing Guoan", "Dalian Shide"), ("2008-10-19", "2008-10-11", "Changchun Yatai", None),
                     ("2008-10-19", "2008-10-11", "Tianjin Jinmen Tiger", None), ("2018-08-26", "2018-08-24", "Beijing Chengfeng", "Guizhou"),
                     ("2018-08-26", "2018-08-24", "Tianjin Tianhai", None),
                     ("2022-11-09", "2022-11-30", "Tianjin Jinmen Tiger", "Guangzhou City"), ("2025-08-30", "2025-10-04", "Dalian Yingbo", None)]:
    print(" ", a, b, d0, "->", d1, "| atual em", d1, ":", jogos(d1, a, b) or "nenhum", "| atual em", d0, ":", jogos(d0, a, b) or "nenhum")
for d in ("2024-07-20", "2024-07-21", "2024-07-27", "2024-08-24", "2024-08-25"):
    print("  2024", d, len(jogos(d)), jogos(d)[:8])

print("\nCHN1-010 2002")
for d in ("2002-09-15", "2002-04-07", "2002-08-28"):
    for x in jogos(d, "Beijing Chengfeng"):
        print(" ", x)
print("  jogos 2002:", sum(1 for j in pa if j["temporada"] == "2002"))

print("\nCHN1-011 1997-11-30:", jogos("1997-11-30", "Yanbian Funde"))

print("\nCHN1-012 artilheiros")
for r in ar:
    print(" ", r)
print("  'Tiago Jorge Honorio' nos gols:", sum(1 for g in go if g["jogador"] == "Tiago Jorge Honorio"),
      "| 'Tiago' 2002:", sum(1 for g in go if g["jogador"] == "Tiago" and g["partida_id"].startswith("2002")))

print("\nCHN1-013 hora: distribuição por temporada (top 4)")
por = collections.defaultdict(collections.Counter)
for j in pa:
    por[j["temporada"]][j["hora"] or "(vazio)"] += 1
for t in sorted(por):
    if t >= "1994":
        print(" ", t, por[t].most_common(4))

print("\nCHN1-014 1999 sem data:", sum(1 for j in pa if j["temporada"] == "1999" and not j["data"]))
for d in ("1999-07-04", "1999-07-18", "1999-08-29", "1999-12-05"):
    print(" ", d, jogos(d))

print("\nCHN1-015")
for d in ("2004-10-02", "2004-10-24", "2022-12-27", "1997-03-23", "2022-06-08"):
    for x in jogos(d):
        if "[]" not in x:
            print(" ", x)
