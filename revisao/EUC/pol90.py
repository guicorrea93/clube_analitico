"""pol-1: jogos do 90minut.pl (uma página por temporada da I liga / Ekstraklasa) x banco: placar, data, mando.
Uso: python -I -X utf8 revisao/EUC/pol90.py <id_sezon> <temporada_no_banco> [texto do link, ex. 'I liga 1994/1995']"""
import html, re, sys
sys.path.insert(0, "revisao/EUC")
from baixar import get
from comparar import comparar, imprimir

MES = {"stycznia": 1, "lutego": 2, "marca": 3, "kwietnia": 4, "maja": 5, "czerwca": 6, "lipca": 7, "sierpnia": 8,
       "września": 9, "października": 10, "listopada": 11, "grudnia": 12}


def pagina_liga(id_sezon, ano):
    t = get(f"http://www.90minut.pl/archsezon.php?id_sezon={id_sezon}", enc="iso-8859-2")
    links = re.findall(r'<a[^>]+href="(/liga/\d/liga\d+\.html)"[^>]*>(.{0,80}?)</a>', t, re.S)
    for h, txt in links:
        txt = re.sub(r"<[^>]+>", "", txt)
        if ano in txt and re.match(r"\s*(I liga|Liga|Ekstraklasa|Orange Ekstraklasa|T-Mobile Ekstraklasa|PKO|Lotto|Mistrzostwa)", txt) and not re.match(r"\s*(II|III|IV)", txt):
            return "http://www.90minut.pl" + h, txt
    return None, None


def ler(url, a0, a1):
    t = get(url, enc="iso-8859-2")
    jogos, extra = [], []
    for m in re.finditer(r'<td nowrap valign="top" width="180"><b>\s*(.*?)\s*</b></td>\s*<td[^>]*>(.*?)</td>\s*'
                         r'<td nowrap valign="top" width="180"><b>\s*(.*?)\s*</b></td>\s*<td[^>]*>(.*?)</td>', t, re.S):
        h, sc, a, info = (html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in m.groups())
        s = re.search(r"(\d+)\s*-\s*(\d+)", sc)
        if not s:
            continue
        d = re.search(r"(\d{1,2})\s+([a-ząćęłńóśźż]+)", info)
        data = None
        if d and d.group(2) in MES:
            mes = MES[d.group(2)]
            ano = a0 if (a0 == a1 or mes >= 7) else a1
            data = f"{ano}-{mes:02d}-{int(d.group(1)):02d}"
        pub = re.search(r"\((\d+)\)", info)
        jogos.append((data, h, a, int(s.group(1)), int(s.group(2))))
        extra.append((h, a, info, sc))
    return jogos, extra


if __name__ == "__main__":
    ids, temp = sys.argv[1], sys.argv[2]
    a0 = int(temp[:4]); a1 = a0 + 1 if "/" in temp else a0
    url, txt = pagina_liga(ids, f"{a0}/{a1}" if a1 != a0 else str(a0))
    js, ex = ler(url, a0, a1)
    print("página:", url, "|", txt, "| jogos lidos:", len(js), "| com data:", sum(1 for j in js if j[0]),
          "| com público:", sum(1 for e in ex if re.search(r"\(\d+\)", e[2])))
    r = comparar("pol-1", temp, js)
    imprimir(r, 12)
