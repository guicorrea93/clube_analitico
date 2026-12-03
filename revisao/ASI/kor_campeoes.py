import re, sys, sqlite3, glob
sys.stdout.reconfigure(encoding="utf-8")
KO = [("할렐루야","Hallelujah FC"),("부산","Busan IPark"),("대우","Busan IPark"),("제주","Jeju United"),("유공","Jeju United"),("부천","Jeju United"),("FC 서울","FC Seoul"),("럭키","FC Seoul"),("안양","FC Seoul"),
("포항","Pohang Steelers"),("울산","Ulsan Hyundai"),("현대 호랑이","Ulsan Hyundai"),("성남","Seongnam FC"),("일화","Seongnam FC"),("수원 삼성","Suwon Samsung Bluewings"),("전남","Jeonnam Dragons"),("전북","Jeonbuk Hyundai Motors"),
("인천","Incheon United"),("경남","Gyeongnam FC"),("강원","Gangwon FC"),("대전","Daejeon Hana Citizen"),("김천","Gimcheon Sangmu"),("상주","Sangju Sangmu"),("대구","Daegu FC"),("광주","Gwangju FC"),("수원 FC","Suwon FC")]
def ko(x):
    x = x.replace("[[","").replace("]]","")
    for k, v in KO:
        if k in x: return v
    return None
f = glob.glob("data/cache/revisao/ASI/ko.wikipedia.org_w_index.php_title_K_EB_A6_AC_EA_B7_B81*")[0]
s = open(f, encoding="utf-8").read()
i = s.find("=== 시즌별 우승 구단"); j = s.find("|}", i)
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
banco = {r[0]: (r[1], r[2]) for r in c.execute("""select e.temporada, c1.nome, c2.nome from edicao e join competicao co using(competicao_id)
  left join clube c1 on c1.clube_id=e.campeao_id left join clube c2 on c2.clube_id=e.vice_id where co.slug='kor-1'""")}
n = 0; dif = 0
for row in re.split(r"\n\|-", s[i:j])[1:]:
    cel = [x.strip() for x in row.split("\n|")[1:]]
    ano = re.search(r"\|(\d{4})\]\]", row)
    if not ano: continue
    ano = ano.group(1)
    links = re.findall(r"\[\[[^\]]+\]\]", row)
    clubs = [ko(l) for l in links if ko(l)]
    if len(clubs) < 2: print(ano, "?", links); continue
    w = (clubs[0], clubs[1]); b = banco.get(ano)
    n += 1
    if w != b: dif += 1; print(ano, "wiki", w, "banco", b)
print("comparadas", n, "diferentes", dif)
